<h1>Aljabar Boolean dan Penyederhanaan Fungsi Logika</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas fondasi aljabar penyaklaran dua-nilai (postulat Huntington, teorema Boolean, bentuk kanonik SOP/POS), metode penyederhanaan grafis (peta Karnaugh 2–6 variabel dan Variable-Entered Map), kondisi don't care, metode algoritmik eksak (Quine-McCluskey dan Petrick), minimisasi multi-keluaran dan heuristik Espresso, dekomposisi Shannon dan faktorisasi multi-tingkat, aljabar XOR dan bentuk Reed-Muller, kelas fungsi khusus, analisis dan eliminasi hazard kombinasional, perancangan blok kombinasional standar, serta verifikasi ekuivalensi logika. Buku ini TIDAK membahas perancangan transistor CMOS (Buku 02), mesin keadaan berhingga dan RTL sekuensial (Buku 03), bahasa deskripsi perangkat keras Verilog/VHDL (Buku 04), sintesis dan technology mapping (Buku 05), analisis timing statis (Buku 06), arsitektur FPGA (Buku 07), maupun physical design VLSI (Buku 08).</p>

<h2>Daftar Bab Buku 01</h2>

<details>
<summary><h2>Bab 1: Fondasi Logika Biner dan Postulat Huntington</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kerangka matematis aljabar penyaklaran dua-nilai, mulai dari pemetaan biner ideal, postulat Huntington (1904), prinsip dualitas, model saklar Shannon (1938), hingga enumerasi ruang fungsi 2^(2^n). Implementasi transistor MOSFET dibahas pada Buku 02.</p>

  <details>
  <summary><h3>A. Variabel Biner, Nilai Kebenaran, dan Pemetaan Tegangan Logika Ideal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada representasi variabel biner {0, 1} dan pemetaan pita tegangan logika positif maupun negatif pada level abstraksi digital.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan variabel biner logis dari besaran tegangan kontinu serta menentukan nilai logika positif dan negatif dari suatu pita tegangan terdefinisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan nilai biner B = {0, 1} sebagai abstraksi dua keadaan diskret stabil.</li>
    <li>Konvensi logika positif (H = 1, L = 0) dan logika negatif (L = 1, H = 0).</li>
    <li>Pita tegangan keluaran dan masukan ideal (V_OH, V_OL, V_IH, V_IL) serta margin derau statis sebagai batas validitas biner.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Bab 1–2, ISBN 978-0-13-454989-7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel biner x ∈ {0, 1}; keadaan logika tinggi (High, H) dan rendah (Low, L); margin derau tinggi NM_H = V_OH - V_IH (satuan volt, V) dan margin derau rendah NM_L = V_IL - V_OL (V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan ambang tegangan spesifikasi keluarga logika (misalnya V_OH = 2,4 V, V_IH = 2,0 V, V_IL = 0,8 V, V_OL = 0,4 V). 2) Hitung NM_H = V_OH - V_IH dan NM_L = V_IL - V_OL. 3) Petakan sinyal terukur V_in &gt;= V_IH ke H dan V_in &lt;= V_IL ke L; wilayah V_IL &lt; V_in &lt; V_IH dinyatakan zona tak terdefinisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan sistem 3,3 V dengan V_OH = 2,9 V, V_IH = 2,0 V, V_IL = 0,8 V, dan V_OL = 0,4 V. Maka NM_H = 2,9 - 2,0 = 0,9 V dan NM_L = 0,8 - 0,4 = 0,4 V. Tegangan 2,5 V bernilai logika 1 pada logika positif dan 0 pada logika negatif. Latihan: Tentukan nilai biner sinyal 0,6 V dan 1,5 V pada sistem tersebut serta hitung kedua margin deraunya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pemetaan level logika statis dan tidak membahas kurva transfer tegangan transistor CMOS, disipasi daya dinamis, atau waktu tunda propagasi (dibahas di Buku 02 dan Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi Subbab 1.B tentang struktur aksiomatik himpunan B = {0, 1} dan Bab 3 tentang polaritas simbol gerbang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap daerah tegangan di antara V_IL dan V_IH tetap menghasilkan nilai logika yang sah atau mencampuradukkan konvensi logika positif dengan negatif dalam satu persamaan.</p>

  </details>

  <details>
  <summary><h3>B. Sistem Aksiomatik Aljabar Boolean Dua-Nilai (Postulat Huntington)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada enam postulat Huntington yang mendefinisikan aljabar penyaklaran pada himpunan B = {0, 1} dengan operator biner (+) dan (·).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah suatu struktur aljabar dengan dua operasi biner memenuhi keenam postulat Huntington untuk aljabar Boolean dua-nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat ketertutupan (closure) pada B = {0, 1} terhadap penjumlahan logika (+) dan perkalian logika (·).</li>
    <li>Elemen identitas penjumlahan (0) dan perkalian (1): x + 0 = x dan x · 1 = x.</li>
    <li>Sifat komutatif terhadap (+) dan (·) serta sifat distributif ganda (+) atas (·) dan (·) atas (+).</li>
    <li>Eksistensi elemen komplemen x' sehingga x + x' = 1 dan x · x' = 0.</li>
    <li>Rujukan utama: Huntington, E. V. (1904), Transactions of the AMS, Vol. 5, No. 3, pp. 288–309; Mano &amp; Ciletti (2018), Subbab 2.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur (B, +, ·, ', 0, 1) dengan B = {0, 1}; operator (+) adalah OR logika, (·) adalah AND logika, dan (') adalah komplemen/NOT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi aksioma dilakukan melalui tabel kebenaran lengkap untuk seluruh kombinasi nilai {0, 1}: 1) Uji ketertutupan hasil. 2) Uji identitas x + 0 = x dan x · 1 = x. 3) Uji komutatif x + y = y + x dan x · y = y · x. 4) Uji distributif x · (y + z) = (x · y) + (x · z) dan x + (y · z) = (x + y) · (x + z). 5) Uji komplemen x + x' = 1 dan x · x' = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Buktikan distributif x + (y · z) = (x + y) · (x + z) untuk x = 0, y = 1, z = 0. Ruas kiri: 0 + (1 · 0) = 0 + 0 = 0. Ruas kanan: (0 + 1) · (0 + 0) = 1 · 0 = 0 (cocok). Latihan: Lengkapi tabel 8 baris untuk seluruh kombinasi (x, y, z) ∈ {0, 1}^3 guna membuktikan hukum distributif kedua secara menyeluruh.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada aljabar Boolean dua-nilai (switching algebra); aljabar Boolean ber-elemen 2^k untuk k &gt; 1 dan teori kisi (lattice) abstrak tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar formal bagi Prinsip Dualitas (Subbab 1.C) dan seluruh penurunan teorema di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hukum distributif penjumlahan atas perkalian x + yz = (x + y)(x + z) seolah-olah berlaku pada aritmetika bilangan riil biasa.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip Dualitas dan Pembuktian Aksiomatik Dasar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas sifat simetri struktural antara operasi (+) dan (·) serta konstanta 0 dan 1 yang memungkinkan setiap teorema Boolean menghasilkan teorema pasangannya secara langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk dual dari sembarang identitas Boolean dan menyusun bukti deduktif berbasis postulat Huntington.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pembentukan dual: tukar (+) dengan (·) dan tukar 0 dengan 1 tanpa mengubah variabel maupun komplemen.</li>
    <li>Pembuktian formal bahwa setiap postulat Huntington memiliki pasangan dual di dalam daftar postulat itu sendiri.</li>
    <li>Penerapan prioritas tanda kurung agar struktur pengelompokan tidak berubah saat dualisasi.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Bab 2, ISBN 978-0-07-338054-4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika E adalah ekspresi Boolean, bentuk dualnya dilambangkan E^D; dua ekspresi setara E_1 = E_2 menjamin E_1^D = E_2^D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sisipkan tanda kurung eksplisit sesuai prioritas operator (komplemen tertinggi, lalu ·, lalu +). 2) Ganti seluruh (+) menjadi (·) dan (·) menjadi (+). 3) Ganti seluruh 0 menjadi 1 dan 1 menjadi 0. 4) Pertahankan tanda kurung dan komplemen variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan dual dari identitas penyerapan x + (x · y) = x. Langkah: ubah (+) menjadi (·) dan (·) menjadi (+), menghasilkan x · (x + y) = x. Uji pada x = 1, y = 0: 1 · (1 + 0) = 1 · 1 = 1 = x. Latihan: Tentukan bentuk dual dari a · b' + a' · b + 0 = (a + b) · (a' + b') · 1 dan periksa kebenarannya untuk (a, b) = (1, 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komplemen fungsi (yang juga mengomplemenkan setiap literal); dualitas hanya menukar operator dan konstanta.</p>

  <h4>Keterkaitan</h4>
  <p>Menggandakan efisiensi pembuktian teorema pada Bab 2 dan mendasari kesetaraan antara bentuk SOP (Bab 4) dan POS.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengomplemenkan variabel saat mencari dual (mencampuradukkan dualitas E^D dengan komplemen E').</p>

  </details>

  <details>
  <summary><h3>D. Aljabar Penyaklaran Shannon untuk Jaringan Kontak Seri-Paralel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada formulasi historis Claude Shannon (1938) yang memodelkan rangkaian saklar dan relai dua-terminal menggunakan aljabar Boolean.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan topologi jaringan saklar seri-paralel ke fungsi transmisi atau fungsi hambatan Boolean serta menyederhanakan jumlah kontaknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan kontak normally-open (make) sebagai variabel x dan normally-closed (break) sebagai x'.</li>
    <li>Konvensi fungsi transmisi (1 = terhubung/tertutup, 0 = terbuka) vs konvensi asli fungsi hambatan (hindrance) Shannon 1938.</li>
    <li>Hubungan seri sebagai operasi AND (x · y) dan hubungan paralel sebagai operasi OR (x + y) pada fungsi transmisi.</li>
    <li>Rujukan utama: Shannon, C. E. (1938), 'A Symbolic Analysis of Relay and Switching Circuits', Trans. AIEE, Vol. 57, pp. 713–723.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi transmisi T(a, b) ∈ {0, 1} antara simpul a dan b; saklar seri T = x_1 · x_2; saklar paralel T = x_1 + x_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi cabang paralel utama dan tuliskan sebagai penjumlahan (+). 2) Identifikasi saklar seri di tiap cabang dan tuliskan sebagai perkalian (·). 3) Sederhanakan ekspresi T menggunakan teorema Boolean. 4) Rekonstruksi topologi saklar baru dengan jumlah kontak lebih sedikit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jaringan memiliki dua cabang paralel: cabang 1 berisi kontak seri A dan B; cabang 2 berisi kontak seri A dan B'. Fungsi transmisi T = A·B + A·B' = A·(B + B') = A·1 = A. Jumlah kontak berkurang dari 4 saklar menjadi 1 saklar A. Latihan: Sederhanakan jaringan dengan T = X·Y + X·Y'·Z + X'·Y menjadi bentuk dengan kontak paling sedikit.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas jaringan saklar seri-paralel dua-terminal ideal tanpa waktu tunda relai dan tanpa jaringan jembatan (bridge network) non-seri-paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani postulat abstrak Subbab 1.B dengan konsep implementasi fisik gerbang logika pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara konvensi transmisi modern (1 = tertutup) dan konvensi hambatan Shannon 1938 (0 = tertutup) saat membaca literatur klasik.</p>

  </details>

  <details>
  <summary><h3>E. Ruang Fungsi Boolean 2^(2^n) dan Tabel Kebenaran Lengkap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada pencacahan jumlah total fungsi Boolean yang mungkin terbentuk untuk n variabel masukan beserta sifat dasar tabel kebenarannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah seluruh fungsi Boolean ber-n variabel serta menyusun tabel kebenaran lengkap dari suatu ekspresi logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah baris tabel kebenaran sebanyak 2^n untuk n variabel masukan.</li>
    <li>Kardinalitas ruang fungsi Boolean N_f(n) = 2^(2^n) dan pertumbuhan super-eksponensialnya.</li>
    <li>Enam belas fungsi Boolean untuk n = 2 (konstanta, proyeksi, komplemen, AND, OR, XOR, implikasi, ekuivalensi).</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Unit 2, ISBN 978-1-133-62847-7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n = jumlah variabel masukan; jumlah kombinasi masukan = 2^n; jumlah fungsi Boolean berbeda f: {0,1}^n -&gt; {0,1} adalah 2^(2^n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah baris M = 2^n. 2) Untuk setiap baris, keluaran dapat bernilai 0 atau 1 (2 pilihan). 3) Total fungsi berbeda adalah 2^M = 2^(2^n). 4) Urutkan baris tabel kebenaran dalam urutan biner menaik 0 hingga 2^n - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk n = 2 variabel, M = 2^2 = 4 baris, sehingga terdapat 2^4 = 16 fungsi Boolean berbeda. Untuk n = 3 variabel, M = 2^3 = 8 baris, sehingga terdapat 2^8 = 256 fungsi berbeda. Untuk n = 4, terdapat 2^16 = 65.536 fungsi. Latihan: Susun daftar lengkap ke-16 fungsi untuk n = 2 dan identifikasi fungsi mana yang menyatakan implikasi x -&gt; y (x' + y).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fungsi Boolean terdefinisi penuh (completely specified); fungsi dengan keluaran don't care dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan untuk definisi minterm/maxterm di Bab 4 dan menjelaskan alasan perlunya algoritma heuristik pada n besar di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah fungsi Boolean ber-n variabel sebagai 2^n alih-alih 2^(2^n).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Hukum, Teorema, dan Manipulasi Aljabar Boolean</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pembuktian dan penerapan hukum-hukum aljabar Boolean guna menyederhanakan ekspresi logika secara analitis sebelum menggunakan metode peta atau tabel. Fokus berada pada manipulasi simbolik dan metrik biaya literal.</p>

  <details>
  <summary><h3>A. Hukum Identitas, Dominasi, Idempoten, dan Komplemen Ganda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada empat kelompok hukum satu-variabel yang menjadi langkah reduksi paling mendasar dalam manipulasi aljabar Boolean.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan hukum identitas, dominasi (annulment), idempoten, dan involusi untuk memangkas suku konstan maupun pengulangan variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum identitas: x + 0 = x dan x · 1 = x.</li>
    <li>Hukum dominasi (annulment): x + 1 = 1 dan x · 0 = 0.</li>
    <li>Hukum idempoten: x + x = x dan x · x = x (berbeda dari aljabar biasa yang menghasilkan 2x dan x^2).</li>
    <li>Hukum involusi (komplemen ganda): (x')' = x.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Tabel 2.1, Subbab 2.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x ∈ {0, 1}; konstanta 0 dan 1; komplemen ganda dilambangkan (x')' atau x''.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi konstanta 0 dan 1 melalui hukum identitas dan dominasi. 2) Gabungkan literal identik berulang dengan idempoten (x + x = x, x · x = x). 3) Hilangkan tanda komplemen berpasangan menggunakan involusi (x')' = x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sederhanakan F = (A + A) · 1 + (B · 0) + (C')'. Langkah: A + A = A (idempoten); A · 1 = A (identitas); B · 0 = 0 (dominasi); (C')' = C (involusi). Hasil: F = A + 0 + C = A + C. Latihan: Sederhanakan G = (X · X · 1) + (Y + 1) · Z' menggunakan hukum satu-variabel dan catat setiap hukum yang dipakai.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup hukum satu-variabel; hukum yang melibatkan interaksi dua atau tiga variabel dibahas pada Subbab 2.B hingga 2.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah penyapuan akhir setelah penerapan teorema distributif atau De Morgan pada Subbab 2.B dan 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis x + x = 2x atau x · x = x^2 seperti pada aljabar elementer bilangan riil.</p>

  </details>

  <details>
  <summary><h3>B. Hukum Komutatif, Asosiatif, Distributif, dan Penyerapan (Absorption)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada hukum pengelompokan, pemfaktoran, dan hukum penyerapan x + xy = x beserta pasangan dualnya x(x + y) = x.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan ekspresi logika secara aljabar serta membuktikan dan menerapkan hukum penyerapan dua bentuk untuk mengeliminasi suku redundan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum komutatif dan asosiatif yang menjamin urutan dan pengelompokan suku AND/OR bebas diubah.</li>
    <li>Hukum distributif: x(y + z) = xy + xz dan x + yz = (x + y)(x + z).</li>
    <li>Pembuktian hukum penyerapan: x + xy = x(1 + y) = x · 1 = x dan dualnya x(x + y) = x.</li>
    <li>Varian penyerapan terkomplemen: x + x'y = x + y dan x(x' + y) = xy.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Unit 2–3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku hasil kali (product term) xy; suku jumlah (sum term) x + y; pemfaktoran (factoring) dan perluasan (multiplying out).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan suku berfaktor sama dengan hukum asosiatif dan komutatif. 2) Tarik faktor sekutu keluar dengan distributif. 3) Gunakan x + x' = 1 atau 1 + y = 1 untuk membuang variabel redundan. 4) Terapkan x + x'y = (x + x')(x + y) = x + y bila terdapat komplemen literal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sederhanakan F = A'B + A'BC' + A'BCD + A. Langkah: faktorkan A'B pada tiga suku awal: F = A'B(1 + C' + CD) + A = A'B(1) + A = A'B + A. Terapkan varian penyerapan A + A'B = A + B. Hasil akhir: F = A + B (turun dari 10 literal menjadi 2 literal). Latihan: Buktikan bahwa (X + Y')(X + Y) = X dan sederhanakan H = PQ + P(Q + R) + Q(Q + R).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada manipulasi ekspresi aljabar tanpa memperhitungkan penundaan sinyal atau hazard rangkaian (dibahas pada Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan hukum satu-variabel dari Subbab 2.A dan menjadi modal utama untuk memahami penggabungan sel bertetangga pada Peta Karnaugh (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan penyederhanaan x + x'y = x + y karena tidak menyadari bahwa x dapat didistribusikan ke dalam bentuk (x + x')(x + y).</p>

  </details>

  <details>
  <summary><h3>C. Teorema De Morgan untuk Ekspresi Majemuk dan Komplemen Fungsi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan kajian pada aturan penarikan komplemen terhadap ekspresi majemuk bertingkat menggunakan perluasan Teorema De Morgan untuk n variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan komplemen dari ekspresi Boolean bersarang dengan tepat menggunakan Teorema De Morgan dan memverifikasinya terhadap prinsip dualitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk dua variabel: (x + y)' = x' · y' dan (x · y)' = x' + y'.</li>
    <li>Perluasan n-variabel: (x_1 + x_2 + ... + x_n)' = x_1' · x_2' · ... · x_n'.</li>
    <li>Metode langsung penentuan komplemen fungsi F': ambil bentuk dual F^D lalu komplemenkan setiap literal.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 2.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komplemen ekspresi F dilambangkan F' atau F-bar; bentuk dual F^D; literal adalah variabel atau komplemennya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Beri tanda kurung eksplisit pada seluruh operasi perkalian (·) sebelum menerapkan komplemen. 2) Terapkan (A + B)' = A' · B' dan (A · B)' = A' + B' dari luar ke dalam secara bertahap. 3) Gunakan (x')' = x pada literal ganda. 4) Cara cepat: cari dualnya terlebih dahulu lalu komplemenkan setiap variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan komplemen dari F = A(B'C + D'). Langkah 1: F' = [A(B'C + D')]' = A' + (B'C + D')'. Langkah 2: (B'C + D')' = (B'C)' · (D')' = (B + C') · D. Hasil: F' = A' + (B + C')D = A' + BD + C'D. Uji untuk (A,B,C,D) = (1,0,1,0): F = 1(1·1 + 1) = 1, maka F' = 0 + 0·0 + 0·0 = 0 (cocok). Latihan: Cari komplemen fungsi G = (W' + X)(Y + Z') + WZ.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas penentuan komplemen pada domain aljabar; representasi gerbang gelembung (bubble pushing) dibahas di Subbab 3.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci konversi SOP ke POS, realisasi NAND/NOR (Bab 3), dan pencetakan POS dari Peta Karnaugh melalui sel bernilai 0 (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis (A · B + C)' menjadi A' + B' · C' tanpa mempertahankan tanda kurung pada suku (A · B) saat menukar operator.</p>

  </details>

  <details>
  <summary><h3>D. Teorema Konsensus (Redundancy Theorem) dan Eliminasi Suku Tersamar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada teorema konsensus yang menemukan dan menghapus suku redundan ketika dua suku lain memiliki pasangan literal saling komplemen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali suku konsensus dalam ekspresi SOP maupun POS, membuktikan kebenarannya secara aljabar, dan membuang suku tersebut bila diperlukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk SOP: xy + x'z + yz = xy + x'z (suku yz adalah suku konsensus).</li>
    <li>Bentuk dual POS: (x + y)(x' + z)(y + z) = (x + y)(x' + z).</li>
    <li>Pembuktian aljabar dengan mengalikan suku konsensus yz dengan (x + x').</li>
    <li>Catatan kritis: suku konsensus sengaja dipertahankan saat mengeliminasi static hazard (dibahas di Bab 16).</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Unit 3.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku konsensus dari dua suku produk yang mengandung tepat satu variabel saling berkomplemen (x dan x') adalah hasil kali sisa literal kedua suku tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari dua suku yang mengandung variabel x dan komplemennya x'. 2) Kalikan sisa literal dari kedua suku itu (misal y dan z menghasilkan yz). 3) Jika yz muncul dalam ekspresi, hapus yz karena xy + x'z + yz = xy + x'z + (x + x')yz = xy(1 + z) + x'z(1 + y) = xy + x'z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji fungsi G = AB + A'C + BC + BCD. Suku BC adalah konsensus dari AB dan A'C, dan BCD terserap oleh BC. Maka G = AB + A'C + BC = AB + A'C (turun dari 9 literal menjadi 4 literal). Latihan: Sederhanakan H = W'X + WY + XY + YZ dengan teorema konsensus dan penyerapan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas eliminasi suku konsensus untuk minimisasi ukuran ekspresi; pertimbangan keandalan transien untuk mempertahankan suku konsensus dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani aljabar manual dengan gagasan sel penghubung dua kelompok pada Peta Karnaugh (Bab 5) dan penanganan hazard (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menerapkan teorema konsensus pada pasangan suku yang memiliki dua atau lebih variabel saling berkomplemen (misalnya xy + x'y' + ... tidak menghasilkan suku konsensus tunggal).</p>

  </details>

  <details>
  <summary><h3>E. Penyederhanaan Aljabar Bertahap dan Metrik Jumlah Literal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada strategi terstruktur menyederhanakan ekspresi panjang dengan mengukur biaya menggunakan jumlah literal, jumlah suku, dan masukan gerbang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi Boolean kompleks hingga bentuk minimal terfaktor serta menghitung metrik biaya literal dan masukan gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi metrik biaya: jumlah literal (L), jumlah gerbang (G), dan jumlah masukan gerbang total termasuk atau tanpa komplemen (GN).</li>
    <li>Strategi aljabar terurut: ekspansi De Morgan -&gt; distribusi/pemfaktoran -&gt; penyerapan -&gt; teorema konsensus.</li>
    <li>Perbandingan bentuk SOP dua-tingkat versus bentuk terfaktor multi-tingkat dalam hal biaya literal.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 2.5–2.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Literal = kemunculan variabel terkomplemen atau tidak terkomplemen; L = total kemunculan literal; G = total gerbang logika; GN = total kabel masukan gerbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung L awal, G awal, dan GN awal. 2) Terapkan De Morgan untuk memindahkan komplemen ke tingkat variabel tunggal. 3) Kumpulkan suku berfaktor sekutu. 4) Uji penyerapan dan konsensus. 5) Hitung ulang L, G, GN akhir dan verifikasi ekuivalensi pada minimal 4 titik uji atau tabel kebenaran penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sederhanakan F = (A + B)'(A' + B')' + A'B + AB'. Langkah: (A + B)' = A'B', (A' + B')' = AB, sehingga suku pertama A'B'·AB = 0. Tersisa F = A'B + AB' (L = 4, G = 3 untuk dua AND + satu OR, GN = 6). Jika memakai gerbang XOR, F = A ⊕ B (L = 2, G = 1). Latihan: Sederhanakan K = [(X + Y')Z]' + X'Z + YZ dan hitung selisih L dan GN sebelum dan sesudah penyederhanaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan ke sel pustaka standar ASIC (dibahas pada Buku 05) atau penundaan jalur kritis (Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup materi manipulasi aljabar Bab 2 dan mempersiapkan tolok ukur biaya bagi minimisasi grafis K-Map (Bab 5–8) serta tabular (Bab 9–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti menyederhanakan hanya karena tidak ada lagi faktor yang sama secara kasat mata tanpa memeriksa apakah teorema konsensus masih dapat memangkas suku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Gerbang Logika Dasar, Universalitas NAND/NOR, dan Simbol Standar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada fungsi gerbang logika kombinasional ideal, pembuktian universalitas NAND/NOR, konversi rangkaian dua-tingkat NAND-NAND dan NOR-NOR, serta standar simbol grafis IEEE Std 91/91a. Struktur transistor CMOS tidak dibahas di sini (lihat Buku 02).</p>

  <details>
  <summary><h3>A. Operator AND, OR, NOT serta Fungsi Turunan NAND, NOR, XOR, XNOR</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada tabel kebenaran, persamaan karakteristik, dan sifat aljabar ketujuh fungsi gerbang logika dasar pada sistem biner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan Boolean dan tabel kebenaran untuk gerbang dasar maupun perluasan multi-masukan hingga n variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi operasi dasar AND (·), OR (+), dan NOT (').</li>
    <li>Gerbang majemuk NAND ((xy)') dan NOR ((x+y)') serta sifat non-asosiatif keduanya.</li>
    <li>Gerbang XOR (x ⊕ y = x'y + xy') sebagai penjumlahan modulo-2 dan XNOR (x ⊙ y = xy + x'y') sebagai detektor kesamaan.</li>
    <li>Perluasan XOR n-masukan sebagai fungsi paritas ganjil.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 2.7–2.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NAND(x, y) = (xy)'; NOR(x, y) = (x + y)'; XOR: x ⊕ y; XNOR: (x ⊕ y)'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk XOR 2-masukan: x ⊕ y = x'y + xy'. 2) Untuk n-masukan, XOR bernilai 1 jika jumlah masukan bernilai 1 adalah ganjil. 3) Uji non-asosiatif NAND: bandingkan (x ↑ y) ↑ z dengan x ↑ (y ↑ z) pada (x, y, z) = (0, 0, 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji non-asosiatif NAND untuk (x, y, z) = (0, 0, 1). (0 ↑ 0) ↑ 1 = 1 ↑ 1 = 0, sedangkan 0 ↑ (0 ↑ 1) = 0 ↑ 1 = 1. Hasil berbeda (0 != 1), sehingga NAND tidak asosiatif; gerbang NAND 3-masukan berarti (x·y·z)', bukan (x ↑ y) ↑ z. Latihan: Buktikan apakah NOR 3-variabel bersifat asosiatif pada (x, y, z) = (1, 0, 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas karakteristik arus-tegangan, kapasitansi beban, maupun waktu tunda naik/turun gerbang (dibahas di Buku 02 dan Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langsung bagi pembuktian kelengkapan fungsional NAND/NOR pada Subbab 3.B dan aljabar Reed-Muller pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gerbang NAND dan NOR berjenjang dua-masukan ekuivalen dengan gerbang NAND/NOR tiga-masukan karena keliru mengira keduanya asosiatif.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian Kelengkapan Fungsional (Functional Completeness) Gerbang NAND dan NOR</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada pembuktian teoretis bahwa himpunan {NAND} saja maupun {NOR} saja mampu merealisasikan seluruh fungsi Boolean yang mungkin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi gerbang NOT, AND, dan OR hanya dengan gerbang NAND atau hanya dengan gerbang NOR serta menjelaskan syarat umum himpunan fungsional lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan fungsional lengkap (sufficient set) dan syarat Post (1941) secara ringkas.</li>
    <li>Realisasi NOT, AND, OR menggunakan gerbang NAND 2-masukan.</li>
    <li>Realisasi NOT, OR, AND menggunakan gerbang NOR 2-masukan.</li>
    <li>Penggunaan satu gerbang NAND/NOR untuk membentuk gerbang NOT (mengikat masukan atau memberi konstanta 1/0).</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 2.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator Sheffer stroke (NAND, ↑) dan Peirce arrow (NOR, ↓); himpunan {AND, OR, NOT} sebagai himpunan lengkap acuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk NAND: NOT(x) = x ↑ x = (x·x)' = x'; AND(x, y) = (x ↑ y) ↑ (x ↑ y); OR(x, y) = (x ↑ x) ↑ (y ↑ y). 2) Untuk NOR: NOT(x) = x ↓ x = (x+x)' = x'; OR(x, y) = (x ↓ y) ↓ (x ↓ y); AND(x, y) = (x ↓ x) ↓ (y ↓ y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Realisasikan fungsi F = A + BC hanya menggunakan gerbang NAND 2-masukan. Langkah: ubah OR menjadi NAND lewat De Morgan: F = [A' · (BC)']'. Karena A' = A ↑ A dan (BC)' = B ↑ C, maka F = (A ↑ A) ↑ (B ↑ C), total 3 gerbang NAND. Latihan: Realisasikan G = (A + B)C hanya dengan gerbang NOR 2-masukan dan hitung jumlah gerbangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kelengkapan fungsional secara aljabar tanpa memperhitungkan batasan fan-out atau jumlah tingkat maksimal teknologi ASIC tertentu (Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi konversi otomatis SOP ke NAND-NAND (Subbab 3.C) dan POS ke NOR-NOR (Subbab 3.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai {AND, OR} saja tanpa NOT dan mengira himpunan tersebut fungsional lengkap (padahal fungsi monoton tidak dapat menghasilkan inversi).</p>

  </details>

  <details>
  <summary><h3>C. Konversi Rangkaian SOP ke Implementasi NAND-NAND Dua Tingkat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada teknik grafis dan aljabar untuk mengubah ekspresi Sum of Products (SOP) menjadi jaringan dua tingkat berbasis gerbang NAND.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi sembarang ekspresi SOP minimal menjadi implementasi NAND-NAND dua tingkat beserta penanganan suku literal tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan langsung AND-OR dua tingkat dengan NAND-NAND dua tingkat melalui involusi ganda.</li>
    <li>Penanganan suku produk dengan satu literal (misalnya A) menggunakan inverter atau masukan terkomplemen A'.</li>
    <li>Transformasi bentuk grafis menggunakan prinsip pembatalan gelembung inversi pada jalur yang sama.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Topologi AND-OR; topologi NAND-NAND (tingkat pertama gerbang NAND sebagai pengganti AND, tingkat kedua satu gerbang NAND sebagai pengganti OR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis F dalam bentuk SOP minimal: F = P_1 + P_2 + ... + P_k. 2) Terapkan komplemen ganda: F = [(P_1 + P_2 + ... + P_k)']'. 3) Terapkan De Morgan pada kurung dalam: F = (P_1' · P_2' · ... · P_k')'. 4) Ganti tiap suku P_i dengan gerbang NAND; jika P_i berupa literal tunggal x, ubah menjadi x' pada masukan gerbang NAND tingkat kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Konversikan F = AB + C'D + E ke NAND-NAND. Langkah: F = [(AB)' · (C'D)' · E']'. Implementasi: Gerbang NAND-1 menerima (A, B), Gerbang NAND-2 menerima (C', D), dan Gerbang NAND-3 tingkat kedua menerima keluaran NAND-1, NAND-2, serta E' (diperoleh dari E melalui inverter NAND). Latihan: Ubah F = WXY + W'Z + X'Y' menjadi rangkaian NAND-NAND dan gambarkan daftar koneksi antar-gerbangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada SOP dua tingkat; konversi rangkaian multi-tingkat acak ke NAND murni dibahas melalui teknik bubble pushing (Subbab 3.E).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan konversi POS ke NOR-NOR (Subbab 3.D) dan hasil minimisasi SOP dari K-Map (Bab 5–8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengomplemenkan suku ber-literal tunggal (menghubungkan E alih-alih E' ke gerbang NAND tingkat kedua).</p>

  </details>

  <details>
  <summary><h3>D. Konversi Rangkaian POS ke Implementasi NOR-NOR Dua Tingkat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada teknik aljabar dan grafis untuk merealisasikan ekspresi Product of Sums (POS) menggunakan jaringan dua tingkat berbasis gerbang NOR.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi ekspresi POS minimal menjadi jaringan NOR-NOR dua tingkat serta membandingkan jumlah gerbangnya terhadap implementasi NAND-NAND.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan OR-AND dua tingkat dengan NOR-NOR dua tingkat.</li>
    <li>Penanganan suku jumlah ber-literal tunggal pada gerbang NOR tingkat kedua.</li>
    <li>Kriteria pemilihan antara implementasi NAND-NAND (dari SOP) dan NOR-NOR (dari POS) berdasarkan biaya gerbang.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.6; Roth &amp; Kinney (2014), Unit 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Topologi OR-AND; topologi NOR-NOR (tingkat pertama gerbang NOR pengganti OR, tingkat kedua satu gerbang NOR pengganti AND).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis F dalam bentuk POS minimal: F = S_1 · S_2 · ... · S_k. 2) Terapkan komplemen ganda: F = [(S_1 · S_2 · ... · S_k)']'. 3) Terapkan De Morgan: F = (S_1' + S_2' + ... + S_k')'. 4) Ganti tiap suku S_i dengan gerbang NOR; jika S_i berupa literal tunggal x, berikan x' ke gerbang NOR tingkat kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Konversikan F = (A + B)(C' + D)E ke NOR-NOR. Langkah: F = [(A + B)' + (C' + D)' + E']'. Tingkat 1: NOR-1(A, B), NOR-2(C', D). Tingkat 2: NOR-3 menerima keluaran NOR-1, keluaran NOR-2, dan E'. Total: 3 gerbang NOR ditambah inverter untuk C dan E (jika komplemen belum tersedia). Latihan: Ubah F = (X + Y')(X' + Z)(Y + Z') menjadi NOR-NOR dan hitung jumlah total masukan gerbang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur gate-array fisik atau transistor-level ratio NOR vs NAND (dibahas pada Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan dual dari Subbab 3.C dan memanfaatkan hasil minimisasi POS dari K-Map nol pada Bab 5–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan gerbang NAND untuk implementasi langsung POS tanpa mengonversinya lebih dulu ke SOP atau memakai NOR.</p>

  </details>

  <details>
  <summary><h3>E. Standar Simbol Grafis IEEE Std 91/91a dan Konvensi Polaritas Campuran (Bubble Pushing)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada standar simbol skematik logika (distinctive-shape vs rectangular IEEE Std 91/91a) dan teknik visual bubble pushing untuk membaca rangkaian campuran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca simbol standar IEEE Std 91/91a-1991 serta melakukan transformasi grafis bubble pushing pada skematik kombinasional multi-tingkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan simbol distinctive-shape tradisional dan simbol persegi panjang (rectangular notation) menurut IEEE Std 91/91a-1991 (kualifikator &amp;, &gt;=1, =1).</li>
    <li>Makna indikator negasi (lingkaran kecil/bubble) vs indikator polaritas pada skematik.</li>
    <li>Aturan bubble pushing berbasis Teorema De Morgan: NAND sebagai OR-masukan-terbalik dan NOR sebagai AND-masukan-terbalik.</li>
    <li>Rujukan utama: IEEE Std 91/91a-1991 (IEEE Standard Graphic Symbols for Logic Functions); Katz &amp; Borriello (2005), Contemporary Logic Design (2nd ed.), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol &amp; (AND), &gt;=1 (OR), =1 (XOR/paritas ganjil); bubble (lingkaran inversi); bentuk alternatif De Morgan (invert-OR dan invert-AND).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Geser bubble dari keluaran sebuah gerbang ke semua masukannya sambil menukar jenis gerbang (AND &lt;-&gt; OR). 2) Batalkan dua bubble yang saling berhadapan pada kawat yang sama karena (x')' = x. 3) Baca persamaan langsung dari gerbang tanpa bubble tersisa di jalur internal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Rangkaian terdiri dari NAND(A, B) dan NAND(C, D) yang masuk ke gerbang NAND ketiga. Dengan mengganti gerbang NAND ketiga menjadi simbol invert-OR (gerbang OR dengan bubble di kedua masukan), dua pasang bubble di jalur internal saling meniadakan, sehingga langsung terbaca F = AB + CD. Latihan: Gunakan bubble pushing untuk menyederhanakan pembacaan rangkaian NOR(X, Y) dan NOR(Z, W) yang terhubung ke gerbang NOR keluaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas simbol logika kombinasional statis dalam standar IEEE Std 91/91a; simbol sekuensial (flip-flop, latch) dibahas di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pemahaman aljabar De Morgan (Subbab 2.C) dengan representasi grafis NAND/NOR (Subbab 3.C–3.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan bubble hanya pada satu masukan gerbang saat menukar AND dan OR, padahal De Morgan menuntut seluruh masukan ikut dibalik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Representasi Kanonik: Minterm, Maxterm, SOP, dan POS</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada bentuk standar baku ekspresi Boolean (Sum of Minterms, Product of Maxterms, SOP, dan POS) serta algoritma transformasi antara keempat bentuk tersebut.</p>

  <details>
  <summary><h3>A. Definisi Minterm (m_i), Indeks Biner, dan Ekspansi Sum of Minterms</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada suku produk lengkap n-variabel (minterm) dan cara membaca daftar indeks minterm Sigma m dari tabel kebenaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan minterm m_i untuk sembarang indeks 0 &lt;= i &lt; 2^n serta mengonstruksi ekspansi Sum of Minterms dari tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi minterm: suku AND yang memuat setiap variabel dari n variabel tepat satu kali (normal atau terkomplemen).</li>
    <li>Aturan pengkodean indeks: bit 1 berpadanan dengan variabel tak terkomplemen (x), bit 0 dengan komplemen (x').</li>
    <li>Notasi ringkas F(A, B, C) = Sigma m(i_1, i_2, ...) untuk seluruh baris bernilai 1.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 2.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_i = minterm ke-i; urutan variabel signifikan (MSB ke LSB) wajib konsisten; Sigma m = penjumlahan logika minterm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Konversikan indeks desimal i ke representasi biner n-bit. 2) Untuk setiap bit posisi j: tulis variabel ke-j tanpa aksen jika bit = 1, dan dengan aksen jika bit = 0. 3) Susun F sebagai OR dari semua m_i di mana F = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk 3 variabel (A, B, C), tentukan m_5 dan m_2. Indeks 5 = 101_2 -&gt; m_5 = AB'C. Indeks 2 = 010_2 -&gt; m_2 = A'BC'. Jika F(A,B,C) = Sigma m(2, 5), maka F = A'BC' + AB'C. Latihan: Tuliskan bentuk eksplisit F(W, X, Y, Z) = Sigma m(0, 5, 10, 15).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas minterm untuk fungsi terdefinisi penuh; minterm kondisi don't care dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi definisi maxterm (Subbab 4.B) dan pengisian nilai 1 pada Peta Karnaugh (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik aturan bit (menulis A' untuk bit 1 pada minterm) atau mengacak urutan MSB-LSB variabel.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Maxterm (M_i), Indeks Biner, dan Ekspansi Product of Maxterms</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada suku jumlah lengkap n-variabel (maxterm) yang bernilai 0 pada tepat satu baris tabel kebenaran dan notasi Pi M.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan maxterm M_i untuk sembarang indeks serta membangun ekspansi Product of Maxterms dari baris bernilai 0 pada tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi maxterm: suku OR yang memuat seluruh n variabel tepat satu kali.</li>
    <li>Aturan pengkodean indeks maxterm: bit 0 berpadanan dengan variabel tak terkomplemen (x), bit 1 dengan komplemen (x').</li>
    <li>Bukti identitas m_i' = M_i menggunakan Teorema De Morgan.</li>
    <li>Notasi ringkas F = Pi M(j_1, j_2, ...) dari baris-baris bernilai 0.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 2.6; Roth &amp; Kinney (2014), Unit 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_i = maxterm ke-i; Pi M = perkalian logika maxterm; m_i' = M_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Konversikan indeks desimal i ke biner n-bit. 2) Untuk setiap bit posisi j: tulis variabel tanpa aksen jika bit = 0, dan dengan aksen jika bit = 1. 3) Susun F sebagai AND dari semua M_i di mana F = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk 3 variabel (A, B, C), indeks 5 = 101_2 -&gt; M_5 = A' + B + C' (bernilai 0 hanya saat A=1, B=0, C=1). Periksa: (m_5)' = (AB'C)' = A' + B + C' = M_5. Jika F = 0 pada baris 0, 3, 5, maka F = Pi M(0, 3, 5) = (A + B + C)(A + B' + C')(A' + B + C'). Latihan: Tuliskan bentuk eksplisit G(A, B, C, D) = Pi M(1, 6, 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk kanonik lengkap; bentuk POS non-kanonik dibahas pada Subbab 4.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan dual dari Subbab 4.A dan mendasari pembacaan nol pada K-Map (Subbab 5.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aturan pengkodean minterm (bit 1 = tak terkomplemen) saat menyusun maxterm.</p>

  </details>

  <details>
  <summary><h3>C. Konversi Bentuk Kanonik ke Bentuk Standar SOP dan POS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan perbedaan antara bentuk kanonik (setiap suku lengkap) dan bentuk standar SOP/POS (suku boleh memiliki kurang dari n literal).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bentuk kanonik dari bentuk standar SOP/POS dan mengenali bentuk non-standar yang masih memerlukan ekspansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan bentuk kanonik (Sum of Minterms / Product of Maxterms) dengan bentuk standar (SOP / POS).</li>
    <li>Karakteristik struktur dua tingkat gerbang pada bentuk standar SOP dan POS.</li>
    <li>Identifikasi ekspresi non-standar seperti AB + C(D + E) yang harus didistribusikan sebelum masuk SOP.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 2.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SOP standar: jumlah dari suku hasil kali (setiap suku minimal 1 literal, &lt;= n literal); POS standar: hasil kali dari suku jumlah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa seluruh tanda kurung pada ekspresi; bila masih ada operasi bersarang lebih dari 2 tingkat (selain komplemen literal tunggal), terapkan hukum distributif. 2) Untuk SOP, ubah seluruh suku menjadi bentuk produk murni lalu jumlahkan. 3) Untuk POS, distribusikan penjumlahan atas perkalian memakai x + yz = (x + y)(x + z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ubah ekspresi non-standar F = AB + C(D' + E) ke bentuk standar SOP dan POS. Untuk SOP: distribusikan C -&gt; F = AB + CD' + CE (3 suku, 6 literal). Untuk POS: misal G = AB + C = (A + C)(B + C) (2 suku jumlah, 4 literal). Latihan: Ubah H = (A + BC)(D + E') ke bentuk standar SOP dan hitung jumlah suku produknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyederhanaan optimal (hanya normalisasi menuju bentuk dua-tingkat SOP/POS).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan bentuk kanonik (Subbab 4.A–4.B) dengan target akhir penyederhanaan SOP/POS pada Bab 5 hingga Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ekspresi A(B + CD) sudah merupakan bentuk POS standar padahal masih memiliki perkalian di dalam suku jumlah.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Komplementer antara Daftar Minterm dan Daftar Maxterm</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan sifat partisi himpunan indeks {0, 1, ..., 2^n - 1} antara minterm F, minterm F', maxterm F, dan maxterm F'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan konversi instan antar keempat representasi (Sigma m F, Pi M F, Sigma m F', Pi M F') melalui operasi komplemen himpunan indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi saling lepas antara indeks bernilai 1 (minterm F) dan indeks bernilai 0 (maxterm F).</li>
    <li>Identitas Sigma m(S) = Pi M(U \ S) dengan U = {0, 1, ..., 2^n - 1}.</li>
    <li>Penentuan daftar minterm F' sebagai komplemen himpunan indeks minterm F.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 2.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U = {0, 1, ..., 2^n - 1}; S = himpunan indeks minterm F; S' = U \ S = himpunan indeks maxterm F = himpunan indeks minterm F'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan U berdasarkan jumlah variabel n. 2) Jika diketahui F = Sigma m(S), maka F = Pi M(U \ S), F' = Sigma m(U \ S), dan F' = Pi M(S). 3) Verifikasi jumlah total indeks |S| + |U \ S| = 2^n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diketahui F(A, B, C) = Sigma m(1, 3, 4, 6). Di sini n = 3 sehingga U = {0, 1, 2, 3, 4, 5, 6, 7}. Komplemen himpunan U \ S = {0, 2, 5, 7}. Maka F(A, B, C) = Pi M(0, 2, 5, 7), F' = Sigma m(0, 2, 5, 7), dan F' = Pi M(1, 3, 4, 6). Latihan: Diberikan G(W, X, Y, Z) = Pi M(0, 2, 4, 8, 10, 12, 14), nyatakan G dan G' dalam bentuk Sigma m.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku mutlak untuk fungsi terdefinisi penuh; jika ada indeks don't care D, indeks D tidak ikut masuk ke himpunan bernilai 0 maupun 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teoretis bagi metode pembacaan nol pada Peta Karnaugh untuk memperoleh POS (Subbab 5.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis F' = Pi M(U \ S) alih-alih F' = Pi M(S) ketika mengonversi daftar minterm F menjadi maxterm F'.</p>

  </details>

  <details>
  <summary><h3>E. Transformasi Aljabar dari Ekspresi Sembarang ke Bentuk Kanonik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan teknik ekspansi aljabar sistematis untuk mengubah SOP atau POS non-kanonik menjadi daftar minterm atau maxterm lengkap tanpa menyusun tabel kebenaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspansi setiap suku yang kehilangan variabel menggunakan identitas (x + x') = 1 untuk SOP dan x·x' = 0 untuk POS hingga diperoleh bentuk kanonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi suku produk yang kekurangan k variabel menjadi 2^k minterm menggunakan faktor (x + x').</li>
    <li>Ekspansi suku jumlah yang kekurangan k variabel menjadi 2^k maxterm menggunakan suku (x · x') dan hukum distributif.</li>
    <li>Penghapusan suku duplikat menggunakan hukum idempoten.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Unit 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel hilang (missing variable) dalam suatu suku produk atau suku jumlah; identitas perluasan produk (x + x' = 1) dan perluasan jumlah (x · x' = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk SOP: kalikan setiap suku yang kehilangan variabel v dengan (v + v'), lalu distribusikan hingga seluruh suku memuat semua n variabel. 2) Untuk POS: tambahkan (v · v') pada suku yang kehilangan v, lalu terapkan A + vv' = (A + v)(A + v'). 3) Buang suku kembar dan konversikan ke indeks desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ubah F(A, B, C) = A + B'C ke Sum of Minterms. Suku A hilang B dan C: A(B+B')(C+C') = ABC + ABC' + AB'C + AB'C' = m_7 + m_6 + m_5 + m_4. Suku B'C hilang A: (A+A')B'C = AB'C + A'B'C = m_5 + m_1. Gabungkan dan buang duplikat m_5: F = Sigma m(1, 4, 5, 6, 7). Latihan: Ubah G(A, B, C) = (A + B')(B + C) ke bentuk Product of Maxterms secara aljabar.</p>

  <h4>Batas Cakupan</h4>
  <p>Efektif untuk 2–5 variabel secara manual; untuk jumlah variabel lebih besar diperlukan ekspansi kubus algoritmik (Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani soal-soal aljabar Bab 2 dengan input minterm/maxterm yang dibutuhkan pada Peta Karnaugh (Bab 5) dan Quine-McCluskey (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa penambahan (v · v') pada ekspansi POS diikuti distribusi (A + v)(A + v'), bukan sekadar menjumlahkan v dan v'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Peta Karnaugh Dua dan Tiga Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pengenalan metode grafis Peta Karnaugh (1953) untuk 2 dan 3 variabel, aturan kode Gray, pengelompokan SOP dan POS, serta klasifikasi implikant prima esensial.</p>

  <details>
  <summary><h3>A. Konstruksi Kisi Kode Gray dan Prinsip Ketetanggaan Siklik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan alasan matematis penggunaan urutan kode Gray (00, 01, 11, 10) pada sumbu K-Map agar dua sel bersebelahan selalu berbeda tepat satu bit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tata letak kisi K-Map 2 dan 3 variabel dengan penomoran kode Gray serta membuktikan sifat ketetanggaan geometrisnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan urutan biner biasa (00, 01, 10, 11) dan kode Gray refleksi (00, 01, 11, 10).</li>
    <li>Hubungan ketetanggaan logis sel bersebelahan dengan identitas aljabar xy + xy' = x.</li>
    <li>Sifat siklik (wrap-around) antara kolom paling kiri (00) dan kolom paling kanan (10).</li>
    <li>Rujukan utama: Karnaugh, M. (1953), 'The Map Method for Synthesis of Combinational Logic Circuits', Trans. AIEE, Vol. 72, pp. 593–598.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak Hamming d_H(u, v) = 1 untuk sel bertetangga; urutan kode Gray 2-bit: 00, 01, 11, 10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan variabel baris dan kolom dengan pembagian hampir seimbang. 2) Beri label kode Gray sehingga setiap transisi antar sel bertetangga memiliki d_H = 1. 3) Petakan indeks minterm pada setiap sel sesuai gabungan bit baris dan kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada K-Map 3-variabel F(A, B, C) dengan baris A ∈ {0, 1} dan kolom BC ∈ {00, 01, 11, 10}: baris A=0 memuat m_0(000), m_1(001), m_3(011), m_2(010); baris A=1 memuat m_4(100), m_5(101), m_7(111), m_6(110). Perhatikan m_0 dan m_2 di ujung kiri-kanan memiliki kode 000 dan 010 (d_H = 1 pada B). Latihan: Gambarkan tata letak indeks minterm untuk K-Map 3-variabel dengan baris AB dan kolom C.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas konstruksi kisi 2 dan 3 variabel; pemetaan 4–6 variabel dibahas pada Bab 6 dan Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat mutlak untuk seluruh teknik pengelompokan K-Map pada Bab 5–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan label kolom secara biner berurut (00, 01, 10, 11) yang merusak sifat jarak Hamming = 1 antara kolom tengah (01 dan 10).</p>

  </details>

  <details>
  <summary><h3>B. Pemetaan Fungsi 2-Variabel dan Pengelompokan Subkubus 2^k</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan latihan awal pemetaan K-Map 2-variabel (4 sel) dan aturan pengelompokan pangkat dua (1, 2, 4 sel).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi 2-variabel ke K-Map 2x2 dan membaca ekspresi SOP minimal dari subkubus berukuran 1, 2, atau 4 sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan ukuran kelompok wajib berupa pangkat dua: 2^k (1, 2, 4 sel pada peta 2-variabel).</li>
    <li>Aturan pengeliminasian variabel: setiap penggabungan 2^k sel mengeliminasi tepat k variabel.</li>
    <li>Kasus fungsi papan catur (XOR dan XNOR) yang tidak dapat digabung pada K-Map 2x2.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subkubus berdimensi k (k-subcube) berukuran 2^k sel; jumlah literal tersisa pada satu suku dari subkubus k adalah n - k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masukkan angka 1 pada sel minterm dan 0 pada sel lainnya. 2) Cari kelompok berukuran terbesar (4 -&gt; 2 -&gt; 1). 3) Baca variabel yang nilainya konstan di seluruh sel kelompok tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Petakan F(A, B) = Sigma m(0, 2, 3). Sel (0,0)=1, (1,0)=1, (1,1)=1, (0,1)=0. Kelompok 1: {m_0, m_2} di kolom B=0 menghasilkan B'. Kelompok 2: {m_2, m_3} di baris A=1 menghasilkan A. Hasil SOP minimal: F = A + B'. Latihan: Petakan F(A, B) = Sigma m(1, 2) dan jelaskan mengapa tidak ada kelompok ukuran 2 yang sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup 2 variabel (n = 2); struktur tumpang tindih kompleks mulai muncul pada 3 dan 4 variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkenalkan mekanika pengelompokan pangkat dua yang langsung diperluas ke 3 variabel pada Subbab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan sel secara diagonal (misalnya m_1 dan m_2 pada fungsi XOR) padahal jarak Hamming-nya 2.</p>

  </details>

  <details>
  <summary><h3>C. Peta Karnaugh 3-Variabel untuk Minimisasi Sum of Products (SOP)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan minimisasi fungsi 3-variabel (8 sel) menjadi bentuk SOP minimal menggunakan kelompok berukuran 1, 2, 4, atau 8 sel termasuk pelipatan tepi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan sembarang fungsi 3-variabel menjadi bentuk SOP minimal dengan memanfaatkan ketetanggaan tepi kiri-kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Visualisasi silinder K-Map 3-variabel (kolom 00 bertetangga dengan kolom 10).</li>
    <li>Hubungan ukuran kelompok: 2 sel -&gt; 2 literal, 4 sel -&gt; 1 literal, 8 sel -&gt; konstanta 1.</li>
    <li>Pemanfaatan tumpang tindih (overlapping) sel 1 yang sudah tertutup demi memperbesar ukuran kelompok lain.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Unit 5.2–5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuartet (kelompok 4 sel), pasangan (kelompok 2 sel), sel terisolasi (kelompok 1 sel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi peta 2x4 berdasarkan daftar Sigma m. 2) Identifikasi semua kelompok ukuran 4 (termasuk yang melintasi tepi kiri-kanan). 3) Tutup sisa angka 1 dengan kelompok ukuran 2 terbesar atau ukuran 1. 4) Jumlahkan seluruh suku produk hasil pembacaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sederhanakan F(A, B, C) = Sigma m(0, 2, 4, 5, 6). Kolom BC=00 (m_0, m_4) dan BC=10 (m_2, m_6) membentuk kuartet tepi dengan C=0 konstan -&gt; suku C'. Sisa m_5 (101) digabung dengan m_4 (100) membentuk pasangan {m_4, m_5} -&gt; suku AB'. Jadi F = C' + AB' (2 suku, 3 literal). Latihan: Sederhanakan G(A, B, C) = Sigma m(1, 3, 4, 5, 6, 7) menjadi SOP minimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada 3 variabel dan target bentuk SOP; perolehan bentuk POS dibahas di Subbab 5.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat untuk menentukan POS minimal via nol (Subbab 5.D) dan diperluas ke peta 4-variabel di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melingkari pasangan atau kuartet melintasi tepi kiri-kanan sehingga menyisakan suku terpecah seperti A'C' + AC' alih-alih C'.</p>

  </details>

  <details>
  <summary><h3>D. Peta Karnaugh 3-Variabel untuk Minimisasi Product of Sums (POS) melalui Nol</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan metode langsung memperoleh ekspresi POS minimal dari K-Map 3-variabel dengan mengelompokkan sel bernilai 0 untuk membentuk F', lalu menerapkan De Morgan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh bentuk POS minimal dari K-Map 3-variabel melalui pengelompokan sel 0 dan membandingkan biayanya dengan bentuk SOP minimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan sel bernilai 0 untuk mendapatkan ekspresi SOP minimal dari komplemen fungsi F'.</li>
    <li>Penerapan Teorema De Morgan pada F' untuk mendapatkan bentuk POS minimal F.</li>
    <li>Metode pembacaan langsung suku jumlah dari kelompok nol (0 dibaca x, 1 dibaca x').</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok nol = subkubus sel yang seluruhnya bernilai 0; konversi F' (SOP) -&gt; F (POS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai semua sel bernilai 0 pada K-Map. 2) Kelompokkan sel-sel 0 menjadi bentuk SOP minimal untuk F'. 3) Terapkan Teorema De Morgan pada F' untuk menghasilkan F dalam bentuk POS minimal. 4) Bandingkan jumlah literal dengan versi SOP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk F(A, B, C) = Sigma m(0, 2, 4, 5, 6), sel bernilai 0 adalah m_1, m_3, m_7. Kelompok 1: {m_1, m_3} -&gt; A'C. Kelompok 2: {m_3, m_7} -&gt; BC. Maka F' = A'C + BC. Dengan De Morgan: F = (A + C')(B' + C') (4 literal). Bandingkan dengan SOP pada Subbab 5.C yaitu C' + AB' (3 literal); untuk kasus ini SOP lebih murah 1 literal. Latihan: Cari bentuk SOP dan POS minimal dari G(A, B, C) = Sigma m(0, 1, 2, 5, 7) lalu tentukan mana yang lebih hemat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kondisi don't care pada pengelompokan nol (dibahas pada Subbab 8.C).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hubungan komplemen Subbab 4.D secara grafis dan menjadi dasar perbandingan biaya SOP vs POS pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca kelompok nol langsung sebagai suku produk F atau keliru membalik tanda aksen saat mengonversi F' ke POS.</p>

  </details>

  <details>
  <summary><h3>E. Identifikasi Implikant, Implikant Prima (PI), dan Implikant Prima Esensial (EPI)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan definisi formal dan prosedur identifikasi implikant, implikant prima (PI), serta implikant prima esensial (EPI) sebagai jembatan menuju metode algoritmik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan seluruh subkubus sah pada K-Map ke dalam himpunan PI dan menentukan mana saja yang merupakan EPI wajib pilih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi implikant: setiap subkubus sah yang hanya menutupi sel 1 (dan don't care).</li>
    <li>Definisi implikant prima (PI): implikant yang tidak dapat diperluas lagi ke subkubus lebih besar.</li>
    <li>Definisi implikant prima esensial (EPI): PI yang mencakup minimal satu minterm yang tidak dicakup oleh PI lain mana pun.</li>
    <li>Strategi pemilihan wajib seluruh EPI terlebih dahulu sebelum menutup sisa sel.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 4.1–4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PI = Prime Implicant; EPI = Essential Prime Implicant; distinguished minterm = minterm yang hanya ditutupi tepat satu PI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar semua PI (kelompok terbesar yang tidak termuat utuh dalam kelompok lain). 2) Untuk setiap sel bernilai 1, periksa berapa banyak PI yang menutupinya. 3) Jika suatu sel 1 hanya ditutupi oleh 1 PI, tandai PI tersebut sebagai EPI. 4) Pilih seluruh EPI, lalu tutup sisa sel 1 dengan PI non-esensial sesedikit mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan F(A, B, C) = Sigma m(0, 2, 3, 5, 7). Daftar seluruh PI: PI_1={0,2}(A'C'), PI_2={2,3}(A'B), PI_3={3,7}(BC), PI_4={5,7}(AC). Periksa cakupan unik: m_0 hanya di PI_1 -&gt; PI_1 (A'C') adalah EPI; m_5 hanya di PI_4 -&gt; PI_4 (AC) adalah EPI. Kedua EPI ini sudah menutup {0,2,5,7}, tersisa m_3 yang bisa ditutup oleh PI_2 atau PI_3. Jadi ada dua solusi minimal: A'C' + AC + A'B dan A'C' + AC + BC. Latihan: Tentukan seluruh PI dan EPI dari G(A, B, C) = Sigma m(0, 1, 2, 5, 6, 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas identifikasi PI dan EPI secara visual pada 3 variabel; algoritma pencarian sistematis dibahas di Bab 9 dan Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci untuk memahami solusi ganda pada K-Map 4-variabel (Subbab 6.C) dan tabel penutup Quine-McCluskey (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan kelompok kecil yang sudah termuat utuh dalam kelompok lebih besar sebagai PI atau melewatkan EPI sehingga menghasilkan solusi non-minimal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Peta Karnaugh Empat Variabel dan Variasi Solusi Minimal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perluasan pemetaan Karnaugh ke ruang 16-sel empat variabel, identifikasi implikant prima esensial, munculnya solusi minimal jamak pada fungsi siklik, serta strategi pengelompokan nol untuk memperoleh bentuk POS optimal.</p>

  <details>
  <summary><h3>A. Topologi Torus Peta Karnaugh 4-Variabel dan Pengelompokan 8-Sel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan tata letak kisi 4x4 berurutan kode Gray pada baris AB dan kolom CD beserta sifat keterhubungan melingkar (torus) antar tepi dan keempat sudut peta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi 16-minterm ke kisi 4x4 secara akurat dan mengenali grup oktet, kuartet, serta pasangan yang melintasi batas tepi peta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengkodean baris AB ∈ {00, 01, 11, 10} dan kolom CD ∈ {00, 01, 11, 10} untuk menjaga jarak Hamming 1 antar sel bertetangga.</li>
    <li>Ketetanggaan melingkar: baris pertama (00) bertetangga dengan baris keempat (10), kolom pertama dengan kolom keempat, serta keempat sel sudut membentuk satu grup kuartet.</li>
    <li>Aturan reduksi variabel: grup 2^k sel pada peta 4-variabel menghasilkan suku produk beranggotakan (4 - k) literal.</li>
    <li>Rujukan utama: Karnaugh, M. (1953), Trans. AIEE, Vol. 72, pp. 593–598; Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi F(A, B, C, D) pada ruang B^4 memiliki 16 minterm m_0 hingga m_15; oktet (8 sel) menyisakan 1 literal, kuartet (4 sel) menyisakan 2 literal, dan pasangan (2 sel) menyisakan 3 literal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun kisi 4x4 dengan label baris AB (00, 01, 11, 10) dan kolom CD (00, 01, 11, 10). 2) Isi angka 1 pada sel minterm aktif. 3) Cari pengelompokan berukuran 8, 4, 2, lalu 1 sel yang bersifat persegi panjang dan berpangkat dua, termasuk pembungkusan tepi dan empat sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sederhanakan F(A, B, C, D) = Σm(0, 2, 5, 7, 8, 10, 13, 15). Keempat sudut (m_0, m_2, m_8, m_10) membentuk satu kuartet dengan B = 0 dan D = 0 sehingga menghasilkan B'D'. Empat sel pusat (m_5, m_7, m_13, m_15) membentuk kuartet kedua dengan B = 1 dan D = 1 sehingga menghasilkan BD. Diperoleh F = B'D' + BD. Latihan: Petakan F(A, B, C, D) = Σm(0, 1, 2, 3, 8, 9, 10, 11) dan buktikan bahwa delapan sel tersebut tereduksi menjadi satu literal B'.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas fungsi 4-variabel yang terspesifikasi penuh tanpa kondisi don't care; kondisi don't care dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep K-Map 2 dan 3 variabel dari Bab 5 dan menjadi landasan klasifikasi implikant pada Subbab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengelompokan empat sel sudut (m_0, m_2, m_8, m_10) karena mengira keempatnya terpisah secara geometris.</p>

  </details>

  <details>
  <summary><h3>B. Strategi Pengelompokan Berprioritas Ukuran dan Pemecahan Tumpang-Tindih 4-Variabel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan pembahasan pada teknik praktis mengurai peta 4-variabel yang padat tumpang-tindih dengan memprioritaskan sel berderajat tetangga paling sedikit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi urutan penarikan grup pada K-Map 4-variabel yang memiliki banyak kuartet dan pasangan bertumpuk tanpa menghasilkan suku berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Heuristik pencarian dari sel terisolasi (derajat ketetanggaan 0 atau 1) sebelum menarik grup dari sel yang bertetangga banyak.</li>
    <li>Penghindaran jebakan 'grup tengah yang serakah': mengambil kuartet di tengah peta lebih dulu sering memaksa munculnya pasangan tambahan yang sebenarnya tidak perlu.</li>
    <li>Pemilihan penutup sisa minimum setelah seluruh EPI 4-variabel diamankan.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Unit 5, ISBN 978-1-133-62847-7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat ketetanggaan sel d(m_i) pada K-Map 4-variabel adalah banyaknya tetangga bernilai 1 yang berjarak Hamming 1 dari m_i (0 &lt;= d(m_i) &lt;= 4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai semua sel dengan d(m_i) = 0 (minterm terisolasi) dan d(m_i) = 1 (ujung pasangan/kuartet tunggal), lalu bentuk grup maksimalnya terlebih dahulu. 2) Coret sementara sel-sel yang sudah tertutup. 3) Untuk sel sisa, pilih grup berukuran terbesar (oktet lalu kuartet) yang menutup paling banyak sel belum-tertutup sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau F(A, B, C, D) = Σm(0, 1, 2, 5, 8, 9, 10). Sel m_5(0101) hanya bertetangga dengan m_1(0001), membentuk pasangan A'C'D (wajib). Sel m_2(0010) hanya bergabung ke kuartet sudut (0,2,8,10) = B'D' (wajib). Sel m_9(1001) hanya bergabung ke kuartet (0,1,8,9) = B'C' (wajib). Ketiga grup langsung menutup seluruh peta menjadi F = B'C' + B'D' + A'C'D tanpa perlu menguji kombinasi lain. Latihan: Terapkan prioritas derajat ketetanggaan pada F(A, B, C, D) = Σm(0, 2, 3, 5, 7, 8, 9, 11) dan tunjukkan mengapa mengambil kuartet (5,7,13,15) lebih awal pada fungsi padat dapat memicu suku berlebih.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengasumsikan konsep dasar PI dan EPI sudah dipahami dari Subbab 5.E dan tidak mengulang definisi formalnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan definisi PI dan EPI dari Subbab 5.E ke skenario peta 4-variabel bertumpuk, serta menjadi prasyarat analisis inti siklik pada Subbab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melingkari kuartet besar di pusat peta terlebih dahulu sebelum memeriksa sel-sel tepi yang ternyata sudah membentuk kuartet melingkar penutup sel pusat tersebut.</p>

  </details>

  <details>
  <summary><h3>C. Solusi Minimal Jamak dan Fungsi Siklik pada K-Map 4-Variabel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji kasus ketika ketiadaan EPI atau adanya sisa minterm simetris menghasilkan lebih dari satu ekspresi SOP minimal dengan biaya literal identik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola inti siklik pada K-Map dan menurunkan seluruh variasi solusi minimal yang ekuivalen secara logis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik inti siklik (cyclic core): setiap minterm dalam siklus tercakup oleh minimal dua PI berbeda sehingga tidak ada EPI.</li>
    <li>Strategi pemecahan simetri dengan memilih satu PI sembarang lalu melacak penutupan berantai searah dan berlawanan arah jarum jam.</li>
    <li>Verifikasi bahwa seluruh variasi solusi memiliki jumlah suku dan jumlah literal yang sama persis.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua ekspresi SOP minimal E_1 dan E_2 disebut isokos apabila |suku(E_1)| = |suku(E_2)| dan |literal(E_1)| = |literal(E_2)| serta f(E_1) ≡ f(E_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekstrak seluruh EPI terlebih dahulu. 2) Jika tersisa minterm tanpa EPI, pilih satu minterm sisa m_s dan daftarkan semua PI yang menutupnya. 3) Bangun cabang solusi untuk tiap PI pilihan hingga seluruh minterm sisa tertutup. 4) Bandingkan biaya tiap cabang dan pertahankan semua cabang berbiaya minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan F(A, B, C, D) = Σm(0, 1, 3, 4, 6, 7). Semua sel berada pada setengah peta A = 0 dan membentuk cincin enam pasangan tanpa kuartet: (0,1)=A'B'C', (1,3)=A'B'D, (3,7)=A'CD, (7,6)=A'BC, (6,4)=A'BD', (4,0)=A'C'D'. Tidak ada EPI. Memilih kelompok selang-seling menghasilkan dua solusi minimal berbiaya 3 suku dan 9 literal: F_1 = A'B'C' + A'CD + A'BD' serta F_2 = A'C'D' + A'B'D + A'BC. Latihan: Cari dua solusi SOP minimal untuk F(A, B, C, D) = Σm(0, 2, 4, 5, 6, 8, 10, 11, 14, 15).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan di antara solusi isokos berdasarkan kriteria waktu tunda sinyal atau konsumsi daya transistor (dibahas di Buku 06 dan Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi visual sebelum mempelajari metode Petrick untuk enumerasi sistematis solusi jamak di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada solusi pertama yang ditemukan tanpa menyadari keberadaan bentuk minimal alternatif yang mungkin menghindari hazard statis (Bab 16).</p>

  </details>

  <details>
  <summary><h3>D. Penyederhanaan Bentuk POS Minimal melalui Pengelompokan Sel Nol</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas teknik menurunkan Product-of-Sums (POS) minimal secara langsung dengan mengelompokkan angka 0 pada K-Map lalu menerapkan hukum De Morgan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk POS minimal dari suatu K-Map 4-variabel dengan mengelompokkan sel nol secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan sel bernilai 0 pada K-Map secara matematis menghasilkan bentuk SOP minimal untuk fungsi komplemen F'.</li>
    <li>Transformasi F' ke bentuk POS minimal F menggunakan teorema De Morgan: setiap suku produk di F' berubah menjadi suku jumlah dengan literal terkomplemen.</li>
    <li>Interpretasi langsung: pada grup sel nol, variabel bernilai 0 ditulis tak terkomplemen dan variabel bernilai 1 ditulis terkomplemen dalam suku jumlah.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika F' = P_1 + P_2 + ... + P_k adalah bentuk SOP minimal hasil pengelompokan sel 0, maka bentuk POS minimal adalah F = P_1' · P_2' · ... · P_k'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai seluruh sel maxterm bernilai 0 pada K-Map. 2) Kelompokkan sel 0 menggunakan aturan PI dan EPI yang identik untuk memperoleh ekspresi minimal F'. 3) Terapkan komplemen di kedua sisi dengan hukum De Morgan guna mendapatkan ekspresi POS bagi F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk F(A, B, C, D) = Σm(0, 1, 2, 5, 8, 9, 10), sel bernilai 0 adalah ΠM(3, 4, 6, 7, 11, 12, 13, 14, 15). Pengelompokan 0 menghasilkan tiga kuartet: (12,13,14,15) = AB, (4,6,12,14) = BD', dan (3,7,11,15) = CD. Maka F' = AB + BD' + CD. Melalui De Morgan diperoleh F = (A' + B')(B' + D)(C' + D'). Latihan: Turunkan bentuk POS minimal dari F(A, B, C, D) = Σm(0, 2, 4, 6, 8, 10, 12) dengan mengelompokkan sel nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada realisasi dua-tingkat OR-AND standar; konversi ke gerbang seragam NOR-NOR dibahas terpisah pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 6.B dan menjadi pasangan analisis komparatif biaya pada Subbab 6.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik polaritas literal saat mengonversi F' menjadi suku jumlah POS sehingga fungsi yang dihasilkan justru menjadi komplemen dari F.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Komparatif Biaya Gerbang SOP Minimal versus POS Minimal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan metrik biaya implementasi logika dua-tingkat antara solusi SOP minimal dan POS minimal untuk menentukan representasi paling hemat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah literal, jumlah gerbang, dan total masukan gerbang untuk memilih bentuk SOP atau POS yang lebih ekonomis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi metrik biaya G (jumlah gerbang tingkat pertama dan kedua) serta metrik GI (total masukan seluruh gerbang, dengan atau tanpa penghitungan inverter).</li>
    <li>Kasus ketika jumlah 0 jauh lebih sedikit daripada jumlah 1 cenderung menghasilkan POS yang lebih hemat daripada SOP, dan sebaliknya.</li>
    <li>Peran jumlah literal tunggal sebagai perkiraan awal luas rangkaian sebelum tahap technology mapping.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 2.8 dan 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya literal L = jumlah kemunculan variabel (asli maupun terkomplemen); Biaya gerbang-masukan (Gate-Input Cost) = jumlah literal + jumlah suku multi-literal + 1 (jika suku &gt; 1), atau + jumlah inverter bila komplemen tidak tersedia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Turunkan SOP minimal dan POS minimal dari fungsi yang sama. 2) Hitung L_SOP dan L_POS. 3) Hitung jumlah gerbang tingkat-1 dan tingkat-2 beserta total pin masukan masing-masing bentuk. 4) Pilih bentuk dengan nilai biaya terendah sesuai kendala asumsi ketersediaan input terkomplemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan hasil Subbab 6.B dan 6.D untuk F(A, B, C, D) = Σm(0, 1, 2, 5, 8, 9, 10). SOP minimal B'C' + B'D' + A'C'D membutuhkan 7 literal, 4 gerbang (3 AND + 1 OR), dan 7 + 3 = 10 masukan (asumsi komplemen tersedia). POS minimal (A' + B')(B' + D)(C' + D') membutuhkan 6 literal, 4 gerbang (3 OR + 1 AND), dan 6 + 3 = 9 masukan. Jadi POS lebih hemat 1 masukan. Latihan: Bandingkan biaya SOP vs POS dari F(A, B, C, D) = Σm(1, 3, 4, 5, 6, 7, 12, 13, 14, 15).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi biaya dibatasi pada metrik abstrak dua-tingkat; penundaan fan-in dan beban kapasitif CMOS dibahas di Buku 02 dan Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan K-Map 4-variabel sebelum melangkah ke dimensi 5 dan 6 variabel pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung suku 1-literal sebagai gerbang tingkat pertama sehingga menggelembungkan hitungan gerbang dan total masukan.</p>

  </details>

  <details>
  <summary><h3>F. Dampak Batasan Fan-In Maksimum terhadap Hasil Minimisasi Dua-Tingkat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji penyesuaian solusi SOP dan POS minimal ketika teknologi target membatasi jumlah masukan maksimum per gerbang (misal maksimal 3 atau 4 input).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi atau memecah suku produk dan jumlah hasil K-Map agar memenuhi kendala fan-in tanpa mengubah kebenaran logis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala fan-in fisik: gerbang dengan terlalu banyak masukan seri mengalami penurunan kecepatan drastis sehingga dibatasi oleh pustaka sel standar.</li>
    <li>Pemecahan gerbang ber-fan-in besar memakai sifat asosiatif (A·B·C·D = (A·B)·(C·D)) atau pengelompokan parsial berbiaya seimbang.</li>
    <li>Perbandingan biaya total ketika faktorisasi ringan diizinkan untuk memenuhi batas fan-in maksimum 3 masukan.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 4.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas fan-in K_max menetapkan jumlah maksimal literal dalam satu suku produk/jumlah atau jumlah suku dalam satu gerbang tingkat-kedua tanpa dekomposisi pohon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi semua suku dengan jumlah literal &gt; K_max atau gerbang OR akhir dengan jumlah suku &gt; K_max. 2) Pecah suku berlebih menjadi pohon gerbang ber-fan-in &lt;= K_max memakai hukum asosiatif. 3) Evaluasi ulang apakah bentuk alternatif (misal POS atau faktorisasi) menghasilkan kedalaman pohon lebih dangkal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diketahui F(A, B, C, D) = A'B'C'D' + ABCD + A'BCD' + AB'C'D + A'BC'D (5 suku masing-masing 4 literal). Jika target membatasi fan-in gerbang maksimal 3 masukan: setiap gerbang AND 4-input dipecah menjadi 2 tingkat gerbang 2-input/3-input, dan gerbang OR 5-input dipecah menjadi pohon 2 tingkat (3-input OR + 2-input OR + 2-input OR). Total kedalaman naik dari 2 menjadi 4 tingkat gerbang. Latihan: Pecah ekspresi SOP F = ABCDE + A'BC'D' + AB'CD + A'B'C'E menjadi jaringan gerbang yang hanya memakai masukan maksimal 2-input.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghitungan dampak kapasitansi parasitik per penambahan fan-in dibahas pada Buku 02 dan Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan konsep dekomposisi pohon pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan gerbang OR 12-masukan di atas kertas dapat langsung direalisasikan sebagai satu tingkat gerbang fisik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Peta Karnaugh Lima dan Enam Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik visualisasi fungsi 32-sel dan 64-sel menggunakan lapisan K-Map bertumpuk maupun metode Variable-Entered Map (VEM), serta menandai batas praktis metode grafis.</p>

  <details>
  <summary><h3>A. Arsitektur Peta Karnaugh 5-Variabel Model Lapisan Ganda (32 Sel)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan cara merepresentasikan 32 minterm ke dalam dua bidang K-Map 4x4 berdampingan yang dipisahkan oleh variabel paling signifikan A.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi 5-variabel ke dua sub-peta A = 0 dan A = 1 serta mengidentifikasi pengelompokan lintas lapisan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian ruang 32 sel menjadi lapisan kiri A = 0 (m_0..m_15) dan lapisan kanan A = 1 (m_16..m_31).</li>
    <li>Ketetanggaan vertikal antar lapisan: sel (B,C,D,E) pada A = 0 bertetangga tepat dengan sel berkoordinat (B,C,D,E) yang sama pada A = 1.</li>
    <li>Aturan reduksi: grup yang hanya berada pada satu lapisan tetap mempertahankan literal A' atau A, sedangkan grup simetris pada kedua lapisan mengeliminasi variabel A.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi F(A, B, C, D, E) dipetakan sebagai dua peta 4-variabel P_0 = F(0, B, C, D, E) dan P_1 = F(1, B, C, D, E); pasangan sel berindeks m_i dan m_{i+16} saling bertetangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar dua kisi 4x4 untuk A = 0 dan A = 1 dengan label baris BC dan kolom DE identik. 2) Isi minterm 0..15 di kiri dan 16..31 di kanan. 3) Bentuk grup maksimal di masing-masing lapisan, lalu periksa apakah grup yang sama persis muncul di kedua lapisan untuk digabung menjadi grup berukuran ganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sederhanakan F(A, B, C, D, E) = Σm(0, 2, 4, 6, 16, 18, 20, 22, 25, 27). Pada lapisan A = 0, sel m_0, m_2, m_4, m_6 membentuk kuartet B'E' dengan A' (A'B'E'). Pada lapisan A = 1, sel m_16, m_18, m_20, m_22 membentuk kuartet B'E' yang tepat berkorespondensi sehingga A tereliminasi menjadi oktet B'E'. Sisa sel m_25(11001) dan m_27(11011) di lapisan A = 1 membentuk pasangan ABC'E. Hasil akhir: F = B'E' + ABC'E. Latihan: Sederhanakan F(A, B, C, D, E) = Σm(1, 5, 9, 13, 17, 21, 25, 29, 30, 31).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan 5-variabel model cermin (reflected map) yang menyatukan sumbu lipat tengah.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas K-Map 4-variabel dari Bab 6 dan menjadi prasyarat struktur 4-lapisan pada Subbab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua sel pada posisi berbeda di lapisan A = 0 dan A = 1; ketetanggaan antar lapisan hanya berlaku untuk koordinat (B,C,D,E) yang identik.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur Peta Karnaugh 6-Variabel Model Empat Kuadran (64 Sel)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan perluasan K-Map ke 64 minterm dengan menyusun empat peta 4x4 dalam tata letak kuadran kode Gray berdasarkan pasangan variabel (A, B).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi 6-variabel ke matriks 2x2 dari peta 4x4 dan mendeteksi ketetanggaan antar kuadran yang berjarak Hamming 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penataan empat kuadran: kiri-atas AB = 00, kanan-atas AB = 01, kanan-bawah AB = 11, dan kiri-bawah AB = 10.</li>
    <li>Setiap kuadran bertetangga dengan dua kuadran tetangga horizontal dan vertikalnya (misal AB = 00 bertetangga dengan AB = 01 dan AB = 10, tetapi tidak dengan AB = 11).</li>
    <li>Pembentukan grup berukuran hingga 32 sel apabila pola berulang di keempat kuadran sekaligus.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Unit 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi F(A, B, C, D, E, F_var) berindeks m_0..m_63 dipecah menurut (A, B): m_0..m_15 (00), m_16..m_31 (01), m_32..m_47 (10), m_48..m_63 (11).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun 4 peta 4x4 sesuai urutan Gray untuk (A, B): (00, 01) di baris atas dan (10, 11) di baris bawah. 2) Periksa pola berulang pada koordinat (C, D, E, F_var) yang sama di 2 kuadran bersebelahan (menghilangkan 1 dari A atau B) atau di seluruh 4 kuadran (menghilangkan A dan B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau F(A, B, C, D, E, X) = Σm(0, 1, 16, 17, 32, 33, 48, 49). Pasangan (m_0, m_1) berada di kuadran AB = 00 pada posisi C'D'E'. Pasangan identik muncul di AB = 01 (m_16, m_17), AB = 10 (m_32, m_33), dan AB = 11 (m_48, m_49). Karena muncul di keempat kuadran, A dan B tereliminasi sehingga 8 sel ini tereduksi menjadi satu suku C'D'E'. Latihan: Sederhanakan F(A, B, C, D, E, X) = Σm(4, 5, 6, 7, 20, 21, 22, 23, 52, 53, 54, 55) dengan memperhatikan bahwa kuadran 00, 01, dan 11 tidak membentuk blok pangkat dua penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>K-Map 6-variabel merupakan batas atas efektif metode visual manual; fungsi &gt;= 7 variabel tidak dibahas secara grafis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pendekatan lapisan Subbab 7.A dan memotivasi teknik kompresi peta pada Subbab 7.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan pola identik hanya pada kuadran AB = 00 dan AB = 11 (diagonal) karena jarak Hamming keduanya adalah 2.</p>

  </details>

  <details>
  <summary><h3>C. Variable-Entered Map (VEM): Kompresi Variabel ke dalam Sel K-Map</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan teknik Variable-Entered Map (VEM) yang memasukkan variabel masukan berprioritas rendah ke dalam sel peta sehingga fungsi 5 atau 6 variabel cukup digambar pada kisi 4x4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi VEM dari tabel kebenaran dan menarik ekspresi SOP minimal melalui aturan penutup variabel sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan variabel menjadi variabel sumbu peta (misal A, B, C, D) dan variabel pengisi sel (misal E).</li>
    <li>Aturan pengisian sel dari pasangan baris tabel kebenaran: 0 jika F = 0 untuk E = 0,1; 1 jika F = 1 untuk E = 0,1; E jika F = E; dan E' jika F = E'.</li>
    <li>Aturan pengelompokan VEM: tahap 1 kelompokkan semua sel bernilai 1 untuk menutup 1; tahap 2 kelompokkan sel berisi E (boleh meminjam sel 1 sebagai don't care) lalu kalikan suku dengan E; tahap 3 lakukan hal serupa untuk E'.</li>
    <li>Rujukan utama: Fletcher, W. I. (1980), An Engineering Approach to Digital Design, Prentice-Hall, Bab 3; Roth &amp; Kinney (2014), Unit 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada VEM bervariabel-sel v, tiap sel kisi memuat elemen dari himpunan {0, 1, v, v', d}; ekspresi akhir adalah jumlah suku penutup konstanta 1, suku penutup v (dikalikan v), dan suku penutup v' (dikalikan v').</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan tiap dua baris tabel kebenaran yang berkoordinat sumbu sama, lalu tentukan entri sel ∈ {0, 1, E, E'}. 2) Tutup seluruh sel 1 murni. 3) Tutup seluruh sel E dengan memperlakukan sel 1 sebagai don't care dan sel E' sebagai 0, kemudian kalikan hasil dengan E. 4) Tutup seluruh sel E' dengan memperlakukan sel 1 sebagai don't care dan sel E sebagai 0, kemudian kalikan hasil dengan E'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diketahui F(A, B, C, E) dengan VEM 3-variabel (sumbu A, B, C; variabel masuk E) memiliki sel m_0 = 1, m_1 = E, m_2 = 1, m_3 = 0, dan sisanya 0. Tahap 1: tutup sel 1 pada (m_0, m_2) → A'C'. Tahap 2: tutup sel E pada m_1 dengan meminjam m_0 = 1 sebagai don't care → pasangan (m_0, m_1) memberi A'B', dikalikan E menjadi A'B'E. Hasil akhir: F = A'C' + A'B'E. Latihan: Susun VEM 4-variabel untuk F(A, B, C, D, E) = Σm(0, 1, 2, 4, 5, 16, 17, 20, 21) dengan E sebagai variabel sel.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan VEM dibatasi pada satu hingga dua variabel masuk agar tetap mudah diverifikasi secara manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan K-Map klasik dengan ekspansi Shannon (Bab 13) karena tiap sel VEM sebenarnya merupakan kofaktor fungsi terhadap sumbu peta.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan sel berisi E' sebagai don't care saat mengelompokkan sel berisi E, yang menyebabkan munculnya suku irisan E·E' atau salah nilai pada E = 0.</p>

  </details>

  <details>
  <summary><h3>D. Penghindaran Redundansi dan Kesalahan Geometris pada Peta Berdimensi Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah pola kegagalan umum ketika insinyur melakukan minimisasi visual pada 32 hingga 64 sel serta metode audit cepat untuk meniadakan suku redundan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit hasil K-Map berdimensi tinggi untuk mendeteksi grup ilegal, grup sub-optimal, serta suku konsensus redundan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan ulang ukuran grup dan keabsahan koordinat Gray pada setiap pasangan sel antar lapisan atau kuadran.</li>
    <li>Deteksi implikant redundan: menguji apakah setiap PI terpilih masih memiliki minimal satu sel 1 yang belum tercakup oleh gabungan PI lainnya.</li>
    <li>Penggunaan teorema konsensus XY + X'Z + YZ = XY + X'Z untuk memangkas suku berlebih pada hasil bacaan peta yang padat.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Subbab 5.4–5.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Implikant P_k bersifat redundan terhadap himpunan S = {P_1, ..., P_m} apabila setiap minterm di dalam P_k sudah menjadi anggota ⋃_{j≠k} P_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ulang bobot biner tiap sel dalam grup untuk memastikan tepat k bit berubah bagi grup berukuran 2^k. 2) Untuk setiap PI dalam solusi sementara, tutup sementara grup tersebut; jika semua angka 1 di dalamnya tertutup grup lain, hapus PI tersebut. 3) Cek pasangan suku berbentuk X·Y dan X'·Z; jika muncul suku Y·Z dalam solusi, evaluasi apakah Y·Z dapat dihilangkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Seorang perancang membaca K-Map 5-variabel (A, B, C, D, E) dan memperoleh ekspresi sementara F = B'CE + BDE + CDE. Setiap suku mewakili kuartet lintas-lapisan (A=0 dan A=1): B'CE mencakup {m_5, m_7, m_21, m_23}, BDE mencakup {m_11, m_15, m_27, m_31}, dan CDE mencakup {m_7, m_15, m_23, m_31}. Dengan menutup sementara suku CDE, terlihat bahwa m_7 dan m_23 sudah tertutup oleh B'CE, sedangkan m_15 dan m_31 sudah tertutup oleh BDE. Secara aljabar, CDE adalah suku konsensus dari B'CE dan BDE sehingga bersifat redundan dan F cukup ditulis F = B'CE + BDE. Latihan: Audit ekspresi 5-variabel G(A,B,C,D,E) = A'B'C + A'BD + A'CD + AB'CE untuk menemukan suku yang redundan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas audit aljabar dan geometris pasca-pemetaan, bukan verifikasi formal berbasis SAT atau BDD (dibahas pada Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian manual sebelum beralih ke metode algoritmik yang bebas kesalahan visual pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua sel yang berjarak satu kotak pada dua lapisan berbeda tetap bertetangga meski koordinat dalam lapisannya bergeser.</p>

  </details>

  <details>
  <summary><h3>E. Batas Skalabilitas Metode Grafis dan Transisi Menuju Algoritma Tabular</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis kompleksitas kognitif dan eksponensial K-Map pada n &gt;= 7 variabel serta mendasari perlunya metode komputasional Quine-McCluskey dan Espresso.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan K-Map tidak lagi layak dipakai dan memilih pendekatan tabular atau heuristik berdasarkan jumlah variabel input.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan jumlah sel 2^n dan jumlah kemungkinan bentuk grup pada n &gt;= 7 membuat inspeksi visual rentan human error.</li>
    <li>Ketidakmampuan K-Map menangani fungsi multi-keluaran (multi-output sharing) secara terpadu tanpa menggambar banyak peta terpisah.</li>
    <li>Kebutuhan representasi berbasis vektor biner/kubus agar dapat dieksekusi oleh komputer secara deterministik.</li>
    <li>Rujukan utama: McCluskey, E. J. (1956), Bell System Technical Journal, Vol. 35, No. 6, pp. 1417–1444; Brayton et al. (1984), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas ruang sel K-Map adalah O(2^n); untuk n = 4 terdapat 16 sel, n = 6 terdapat 64 sel, n = 8 terdapat 256 sel, dan n = 10 mencapai 1.024 sel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan metode berdasarkan n dan m (jumlah keluaran): 1) n &lt;= 4, m = 1: K-Map standar optimal. 2) n = 5..6, m = 1: K-Map berlapis atau VEM masih layak. 3) n = 5..10 atau m &gt;= 2 dengan kebutuhan solusi eksak: Quine-McCluskey (Bab 9–11). 4) n &gt; 10 atau fungsi industri besar: Espresso / representasi kubus (Bab 12).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah blok dekoder instruksi memiliki n = 8 masukan dan m = 4 keluaran. Jika digambar dengan K-Map 4x4 terpecah, dibutuhkan 2^(8-4) = 16 buah peta 4x4 per satu keluaran, atau total 64 buah peta untuk 4 keluaran—sekitar 1.024 sel. Dengan representasi kubus dan algoritma Quine-McCluskey atau Espresso, seluruh 4 keluaran dapat diproses sekaligus dalam satu tabel insidensi. Latihan: Hitung jumlah peta 4x4 yang diperlukan untuk merepresentasikan satu fungsi 7-variabel dan bandingkan jumlah selnya dengan n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis skalabilitas di sini berfokus pada penyederhanaan dua-tingkat; kompleksitas sintesis multi-tingkat dan FPGA LUT dibahas di Buku 05 dan Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup Bagian II (K-Map) menuju Bagian III (Metode Algoritmik di Bab 9–12).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan penggunaan K-Map manual untuk rangkaian bervariabel input banyak sehingga menghasilkan rangkaian suboptimal dan rawan salah baca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kondisi Don't Care dan Fungsi Tak Terspesifikasi Penuh</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sumber fisis kondisi don't care dalam sistem digital, aturan pemanfaatannya pada SOP maupun POS, jebakan ketidakkonsistenan antara bentuk SOP dan POS yang dihasilkan, serta penanganan fungsi parsial dalam desain kode.</p>

  <details>
  <summary><h3>A. Sumber Kondisi Don't Care: Kombinasi Masukan Ilegal dan Keluaran Tak Terpakai</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan dua asal fisis kondisi don't care (X atau d) dalam spesifikasi perangkat keras: kombinasi input yang mustahil muncul dan kondisi ketika output diabaikan oleh blok hilir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan spesifikasi sistem digital ke dalam himpunan ON-set, OFF-set, dan DC-set (don't care) secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Input don't care: kombinasi bit yang tidak pernah terjadi secara fisis, seperti kode 1010–1111 pada sistem Binary-Coded Decimal (BCD) 4-bit.</li>
    <li>Output don't care: situasi ketika modul penerima tidak membaca nilai keluaran (misalnya sinyal keluaran ALU saat mode NOP atau saat sinyal enable = 0).</li>
    <li>Pemodelan formal fungsi tak terspesifikasi penuh (incompletely specified function) f : B^n -&gt; {0, 1, d}.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.6; Brown &amp; Vranesic (2014), Subbab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tak terspesifikasi penuh F dinyatakan sebagai pasangan himpunan saling lepas (ON-set, OFF-set, DC-set) yang memenuhi ON ∪ OFF ∪ DC = B^n, atau ditulis F = Σm(...) + Σd(...).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi seluruh kombinasi masukan valid dan nilai keluaran yang diwajibkan -&gt; masukkan ke ON-set (1) atau OFF-set (0). 2) Identifikasi kombinasi masukan terlarang atau kondisi keluaran tak terpakai -&gt; masukkan ke DC-set (d atau X). 3) Verifikasi tidak ada indeks minterm yang muncul ganda di lebih dari satu himpunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Rancang pendeteksi angka BCD &gt;= 5 pada masukan 4-bit (A, B, C, D). Angka BCD valid adalah 0..9. Nilai 5..9 menjadi ON-set: Σm(5, 6, 7, 8, 9). Nilai 0..4 menjadi OFF-set: m_0..m_4. Kode 10..15 tidak pernah muncul dalam BCD valid sehingga menjadi DC-set: Σd(10, 11, 12, 13, 14, 15). Latihan: Tentukan ON-set, OFF-set, dan DC-set untuk rangkaian pendeteksi angka BCD kelipatan 3 (termasuk 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kondisi don't care observabilitas yang muncul akibat struktur jaringan multi-tingkat (dibahas pada sintesis lanjutan di Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi aturan penyederhanaan SOP/POS pada Subbab 8.B dan analisis inkonsistensi pada Subbab 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan kombinasi input yang sebenarnya masih bisa terjadi saat start-up atau gangguan derau ke dalam DC-set tanpa perlindungan.</p>

  </details>

  <details>
  <summary><h3>B. Aturan Pemanfaatan Don't Care pada Penyederhanaan SOP dan POS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan prinsip pemanfaatan sel X secara selektif: sel X boleh diikutsertakan untuk memperbesar grup 1 (pada SOP) atau grup 0 (pada POS), tetapi tidak wajib ditutup seluruhnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan sel don't care secara efisien untuk memperkecil jumlah suku dan literal tanpa menyertakan grup yang seluruhnya berisi X.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sel X boleh dianggap bernilai 1 untuk memperluas ukuran grup 1 pada minimisasi SOP, atau dianggap 0 jika tidak membantu.</li>
    <li>Sel X tidak pernah wajib ditutup; grup yang seluruh anggotanya adalah X wajib dihindari karena menambah suku tanpa menutup minterm wajib mana pun.</li>
    <li>Pada minimisasi POS, sel X boleh dianggap 0 untuk memperluas grup 0, dan tetap tidak wajib ditutup.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Implikant prima dengan don't care adalah grup terbesar yang hanya berisi elemen ON ∪ DC; EPI dengan don't care adalah PI yang memiliki setidaknya satu elemen ON yang tidak tercakup PI lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan 1 (ON), 0 (OFF), dan X (DC) pada K-Map. 2) Untuk SOP: bentuk PI dari sel (1 atau X), tetapi hanya cari EPI dan penutup untuk sel bernilai 1 saja. 3) Abaikan X yang tersisa. 4) Untuk POS: bentuk PI dari sel (0 atau X) untuk menutup seluruh sel bernilai 0 saja, lalu komplemenkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan spesifikasi pendeteksi BCD &gt;= 5 dari Subbab 8.A: F = Σm(5, 6, 7, 8, 9) + Σd(10, 11, 12, 13, 14, 15). Pada K-Map, m_8, m_9 bergabung dengan X(10..15) membentuk oktet A. Sel m_6, m_7 bergabung dengan X(14, 15) membentuk kuartet BC. Sel m_5, m_7 bergabung dengan X(13, 15) membentuk kuartet BD. Seluruh ON-set {5,6,7,8,9} tertutup oleh F_SOP = A + BC + BD (hanya 5 literal!). Latihan: Dari fungsi yang sama, cari bentuk POS minimalnya dengan mengelompokkan sel 0 bersama sel X.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas implementasi dua-tingkat tunggal; implikasi penggunaan bersama don't care antar banyak fungsi dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik K-Map Bab 6 pada fungsi parsial dan memunculkan fenomena penting pada Subbab 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh sel X harus masuk ke dalam pengelompokan sehingga memunculkan suku tambahan yang tidak perlu.</p>

  </details>

  <details>
  <summary><h3>C. Inkonsistensi Fungsional antara Solusi SOP dan POS pada Daerah Don't Care</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa ekspresi SOP minimal dan POS minimal yang diturunkan dari satu tabel kebenaran ber-don't-care yang sama dapat menghasilkan nilai berbeda pada input DC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa perbedaan nilai antara SOP dan POS pada sel X tetap sah secara fisis namun harus diwaspadai saat debugging atau verifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada minimisasi SOP, sel X yang masuk grup 1 direalisasikan menjadi bernilai 1, sedangkan X yang ditinggalkan menjadi bernilai 0.</li>
    <li>Pada minimisasi POS, sel X yang masuk grup 0 direalisasikan menjadi bernilai 0, sedangkan X yang ditinggalkan menjadi bernilai 1.</li>
    <li>Akibatnya, realisasi gerbang F_SOP dan F_POS identik di seluruh ON-set dan OFF-set, tetapi bisa berlainan pada DC-set.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Subbab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua implementasi F_1 dan F_2 dikatakan ekuivalen parsial pada domain valid (ON ∪ OFF) jika ∀v ∈ ON ∪ OFF berlaku F_1(v) = F_2(v), meski ∃x ∈ DC dengan F_1(x) ≠ F_2(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi F_SOP(x) dan F_POS(x) untuk setiap indeks x ∈ DC-set. 2) Bandingkan hasilnya; perbedaan pada x ∈ DC bukan bug desain selama input x benar-benar mustahil terjadi. 3) Jika sistem perlu perilaku deterministik saat keadaan ilegal terjadi (fail-safe), pindahkan x tersebut dari DC-set ke OFF-set atau ON-set.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau F(A, B, C) = Σm(1, 2, 6) + Σd(0, 5), sehingga ON = {1, 2, 6}, OFF = {3, 4, 7}, dan DC = {0, 5}. SOP minimal: kelompok {m_1, d_5} = B'C dan {m_2, m_6} = BC' menghasilkan F_SOP = B'C + BC' (4 literal, optimal karena tidak ada kuartet pada ON ∪ DC). POS minimal: pengelompokan nol pada {m_3, m_7} = BC dan {m_4, d_5} = AB' menghasilkan F' = BC + AB', lalu melalui hukum De Morgan diperoleh F_POS = (B' + C')(A' + B) (4 literal, optimal karena tidak ada kuartet pada OFF ∪ DC). Uji pada d_0(000): F_SOP(000) = 0, sedangkan F_POS(000) = (1 + 1)(1 + 0) = 1! Uji pada d_5(101): F_SOP(101) = 1, sedangkan F_POS(101) = (1 + 0)(0 + 0) = 0! Keduanya sama-sama memenuhi seluruh ON dan OFF secara optimal namun bernilai berlawanan di kedua posisi don't care. Latihan: Bandingkan keluaran F_SOP dan F_POS pada seluruh d_10..d_15 untuk pendeteksi BCD &gt;= 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyisipan logika proteksi kesalahan (error-trapping) pada mesin keadaan berhingga (dibahas di Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan kritis saat melakukan pengujian ekuivalensi fungsi parsial di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji ekuivalensi penuh F_SOP ⊕ F_POS ≡ 0 secara buta pada fungsi ber-don't-care lalu mengira desain salah karena keluaran berbeda pada kombinasi DC.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus Perancangan: Pengubah Kode BCD ke Excess-3 dan Dekoder 7-Segmen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mempraktikkan penyederhanaan serentak beberapa fungsi tak terspesifikasi penuh pada aplikasi klasik sistem digital nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel kebenaran dengan don't care untuk sistem multi-keluaran sederhana dan menurunkan persamaan minimal tiap keluarannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perancangan konverter BCD (W, X, Y, Z) ke Excess-3 (E_3, E_2, E_1, E_0) dengan 6 kombinasi ilegal d(10..15).</li>
    <li>Perancangan segmen a hingga g pada penampil 7-segmen berbasis input BCD 0..9 dengan memanfaatkan d(10..15).</li>
    <li>Analisis pola aljabar pada bit terbawah Excess-3 (E_0 = Z') dan penyederhanaan bit lainnya.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Bab 4 (Subbab 4.4 Code Conversion).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode Excess-3 untuk digit desimal N ∈ {0..9} adalah representasi biner 4-bit dari (N + 3); untuk input 10..15 nilai setiap bit keluaran bernilai d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun tabel kebenaran 16 baris dengan 4 input BCD dan kolom keluaran. 2) Isi nilai keluaran untuk baris 0..9 dan tanda X untuk baris 10..15. 3) Petakan tiap bit keluaran ke K-Map 4-variabel terpisah. 4) Tarik ekspresi SOP minimal masing-masing bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada konverter BCD (A, B, C, D) ke Excess-3 (E_3, E_2, E_1, E_0), perhatikan bit E_1 = Σm(0, 3, 4, 7, 8) + Σd(10..15). Pada K-Map: m_0, m_4 tidak penuh, tetapi (0, 4, 8, d_12) -&gt; C'D'! Dan (3, 7, d_11, d_15) -&gt; CD! Jadi E_1 = C'D' + CD = (C ⊕ D)'. Selanjutnya E_0 = D' karena setiap angka genap + 3 menjadi ganjil dan ganjil + 3 menjadi genap. Latihan: Turunkan persamaan minimal untuk segmen 'a' dan 'g' pada dekoder 7-segmen common-cathode dengan input BCD.</p>

  <h4>Batas Cakupan</h4>
  <p>Masih meminimalkan tiap keluaran secara independen; teknik berbagi suku antar keluaran (shared product terms) dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori kondisi don't care dengan implementasi komponen kombinasional standar pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menentukan polaritas segmen (common-cathode aktif-HIGH vs common-anode aktif-LOW) saat menyusun tabel kebenaran 7-segmen.</p>

  </details>

  <details>
  <summary><h3>E. Dampak Don't Care terhadap Keandalan Rangkaian (Fail-Safe dan Glitches)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas risiko keandalan apabila masukan ilegal tetap muncul saat start-up atau gangguan fisis sehingga hasil realisasi pada sel X memicu kondisi tak terduga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi trade-off antara penghematan gerbang lewat don't care dan kebutuhan perilaku deterministik pada kondisi gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku sistem saat menerima input ilegal (misal kode BCD 1010..1111) bergantung pada apakah sel X tersebut tertutup grup SOP atau tidak.</li>
    <li>Konsep desain fail-safe: menetapkan nilai aman eksplisit (0 atau status error) pada sebagian atau seluruh kombinasi ilegal apabila keselamatan sistem menuntutnya.</li>
    <li>Potensi kemunculan hazard atau perubahan keluaran tak diinginkan ketika dua input DC bertetangga memiliki nilai realisasi berbeda.</li>
    <li>Rujukan utama: Wakerly, J. F. (2006), Digital Design: Principles and Practices (4th ed.), Prentice-Hall, Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Desain fail-safe menggantikan himpunan DC_kritis ⊆ DC menjadi bagian dari OFF-set (atau sinyal bendera kesalahan E_err) sehingga tidak ada keluaran aktif berbahaya saat input ilegal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa nilai realisasi F(x) pada setiap x ∈ DC dari persamaan hasil minimisasi. 2) Evaluasi apakah nilai F(x) = 1 dapat mengaktifkan aktuator atau memicu keadaan berbahaya. 3) Jika berbahaya, pindahkan x tersebut ke OFF-set dan ulangi minimisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dari contoh pendeteksi BCD &gt;= 5 pada Subbab 8.B, F_SOP = A + BC + BD. Apabila terjadi gangguan dan masuk kode ilegal 1010 (desimal 10, A = 1), maka F_SOP(1010) = 1 (mengaktifkan sinyal &gt;= 5). Jika aktuator hanya boleh aktif pada angka 5..9 valid, perilaku pada 1010 berbahaya. Solusi: pindahkan kode ilegal 10..15 ke dalam OFF-set sehingga hanya indeks 5..9 yang bernilai 1. Kelompok {8, 9} menghasilkan AB'C', sedangkan kelompok {5, 6, 7} menghasilkan A'BC + A'BD, sehingga persamaan aman menjadi F_aman = AB'C' + A'BC + A'BD yang menjamin keluaran 0 pada seluruh kode ilegal 10..15. Latihan: Periksa keluaran konverter Excess-3 saat menerima input 1111 dan tentukan apakah hasil desimalnya merusak sistem hilir.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik koreksi kesalahan Hamming atau proteksi redundansi modular rangkap tiga (TMR).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan Bab 8 dan mempersiapkan pemahaman tentang analisis hazard di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan don't care secara agresif pada sirkuit kendali keselamatan (safety-critical) tanpa menguji respons sistem saat register mengalami bit-flip.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Metode Tabular Quine-McCluskey (Pembangkitan Implikant Prima)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan bagian pertama algoritma eksak Quine-McCluskey (1952, 1956), mulai dari representasi biner dan pengelompokan bobot Hamming hingga penggabungan iteratif menuju himpunan lengkap Implikant Prima.</p>

  <details>
  <summary><h3>A. Representasi Biner Minterm dan Pengelompokan Berdasarkan Bobot Hamming</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan langkah inisialisasi metode Quine-McCluskey dengan menyusun seluruh minterm aktif (dan don't care) berdasarkan jumlah bit 1 (bobot Hamming).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi daftar indeks minterm beserta don't care ke representasi biner dan mengelompokkannya menurut bobot Hamming.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan teoritis: dua minterm hanya dapat digabung menjadi satu suku lebih sederhana jika jarak Hamming keduanya tepat sama dengan 1.</li>
    <li>Syarat perlu jarak Hamming 1: jumlah bit 1 kedua minterm harus berselisih tepat 1 (kelompok w hanya perlu dibandingkan dengan kelompok w + 1).</li>
    <li>Penyertaan minterm don't care sejak awal tahap pembangkitan implikant prima.</li>
    <li>Rujukan utama: Quine, W. V. (1952), Am. Math. Monthly, Vol. 59, No. 8, pp. 521–531; McCluskey, E. J. (1956), BSTJ, Vol. 35, No. 6, pp. 1417–1444.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bobot Hamming w(x) adalah banyaknya bit bernilai 1 pada vektor biner x ∈ B^n; kelompok G_k berisi semua minterm dengan w(m_i) = k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah seluruh indeks minterm pada ON-set ∪ DC-set ke representasi biner n-bit. 2) Hitung bobot Hamming masing-masing vektor. 3) Susun tabel Kolom I yang dikelompokkan berurutan dari w = 0 hingga w = n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan F(A, B, C, D) = Σm(0, 1, 2, 5, 6, 7, 8, 9, 10, 14). Pengelompokan Kolom I: w = 0: m_0(0000); w = 1: m_1(0001), m_2(0010), m_8(1000); w = 2: m_5(0101), m_6(0110), m_9(1001), m_10(1010); w = 3: m_7(0111), m_14(1110). Perhatikan w = 4 kosong. Latihan: Susun Kolom I Quine-McCluskey untuk F(A, B, C, D) = Σm(1, 3, 4, 5, 9, 11, 12, 13, 15) + Σd(2, 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum melakukan proses penggabungan antar kelompok; fokus pada inisialisasi dan penghematan ruang pencarian.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti batas skalabilitas K-Map dari Bab 7 dan menjadi input langsung bagi Subbab 9.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan minterm don't care pada Kolom I atau lupa memisahkan minterm berdasarkan bobot Hamming sehingga membandingkan seluruh pasangan secara brute-force.</p>

  </details>

  <details>
  <summary><h3>B. Operasi Penggabungan Iteratif dan Penandaan Tanda Centang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merinci mekanisme perbandingan berpasangan antar kelompok bobot berurutan (w dan w + 1) secara berulang untuk membentuk implikant berdimensi lebih tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi penggabungan iteratif dari Kolom I ke Kolom II, III, dan seterusnya dengan notasi tanda hubung '-' secara bebas kesalahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penggabungan: dua vektor dapat digabung jika posisi tanda '-' identik dan hanya ada tepat satu posisi bit berbeda (0 vs 1).</li>
    <li>Bit yang berbeda diganti dengan simbol '-' (variabel tereliminasi); pasangan indeks minterm digabung (misal 0,1 menjadi 000-).</li>
    <li>Setiap entri yang berhasil digabung minimal satu kali diberi tanda centang (✓); entri yang gagal bergabung hingga akhir putaran merupakan Implikant Prima.</li>
    <li>Rujukan utama: McCluskey, E. J. (1956), Bell System Technical Journal, Vol. 35, No. 6, pp. 1417–1444.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor tersier/kubus c ∈ {0, 1, -}^n merepresentasikan implikant; indeks penggabungan dicatat sebagai tuple terurut, sedangkan simbol '-' menandai variabel terhapus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan tiap entri di G_k pada Kolom t dengan tiap entri di G_{k+1} pada Kolom t. 2) Jika selisih tepat 1 bit (dengan posisi '-' sama), tulis vektor baru ber-tanda '-' ke Kolom (t + 1) pada kelompok k, lalu beri tanda ✓ pada kedua entri induk. 3) Ulangi untuk kolom berikutnya hingga tidak ada lagi pasangan yang dapat digabung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Melanjutkan Kolom I dari Subbab 9.A: G_0 dengan G_1 menghasilkan (0,1)=000-, (0,2)=00-0, (0,8)=-000. G_1 dengan G_2 menghasilkan (1,5)=0-01, (1,9)=-001, (2,6)=0-10, (2,10)=-010, (8,9)=100-, (8,10)=10-0. G_2 dengan G_3 menghasilkan (5,7)=01-1, (6,7)=011-, (6,14)=-110, (10,14)=1-10. Semua entri Kolom I tercentang. Pada Kolom II, penggabungan lanjutan: (0,1) dan (8,9) menghasilkan (0,1,8,9)=-00-; (0,2) dan (8,10) menghasilkan (0,2,8,10)=-0-0; (2,6) dan (10,14) menghasilkan (2,6,10,14)=--10. Latihan: Melanjutkan fungsi latihan Subbab 9.A F(A, B, C, D) = Σm(1, 3, 4, 5, 9, 11, 12, 13, 15) + Σd(2, 6), lakukan iterasi Kolom II dan Kolom III hingga penggabungan berhenti (kunci Kolom III menghasilkan 4 kuartet: -0-1, --01, -10-, dan 1--1, serta 3 pasangan tak tercentang di Kolom II: 001-, 0-10, 01-0).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas cara efisien menghapus entri duplikat di dalam kolom yang sama (dibahas pada Subbab 9.C).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Kolom I (Subbab 9.A) dengan penanganan duplikat dan ekstraksi PI (Subbab 9.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua vektor yang memiliki tanda '-' di posisi berbeda atau lupa memberi tanda ✓ pada entri yang sudah berpartisipasi dalam penggabungan.</p>

  </details>

  <details>
  <summary><h3>C. Eliminasi Duplikat Kombinasi dan Ekstraksi Himpunan Implikant Prima</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa satu kuartet dapat terbentuk lewat dua jalur pasangan yang berbeda dan bagaimana membuang duplikat agar himpunan PI bersih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeliminasi entri duplikat di setiap kolom hasil penggabungan dan mendaftar seluruh Implikant Prima lengkap beserta ekspresi literalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu grup berukuran 4 sel memiliki dua jalur pembentukan pasangan, misalnya (0,1)+(8,9) dan (0,8)+(1,9) keduanya menghasilkan -00-.</li>
    <li>Penghapusan entri duplikat wajib dilakukan pada akhir setiap kolom agar tidak memicu ledakan komputasi di kolom selanjutnya.</li>
    <li>Semua baris di setiap kolom yang tidak memperoleh tanda ✓ merupakan Implikant Prima (PI) final fungsi.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua entri kolom berindeks identik atau bervektor tersier {0, 1, -}^n identik dianggap duplikat; hanya satu salinan yang dipertahankan pada himpunan aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setelah membentuk seluruh entri Kolom (t + 1), periksa vektor {0, 1, -}^n yang identik dan hapus salinan berlebih. 2) Jangan pernah menghentikan penandaan ✓ pada kolom induk sebelum semua pasangan dicek. 3) Kumpulkan seluruh entri tak tercentang dari Kolom I hingga Kolom terakhir, lalu terjemahkan ke literal (1 -&gt; variabel, 0 -&gt; komplemen, - -&gt; diabaikan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dari Subbab 9.B untuk F(A, B, C, D) = Σm(0, 1, 2, 5, 6, 7, 8, 9, 10, 14), jalur (0,1)+(8,9) dan (0,8)+(1,9) sama-sama menghasilkan -00- (B'C'), sehingga satu salinan dihapus. Entri yang gagal bergabung ke Kolom III pada Kolom II adalah (1,5)=0-01 (A'C'D), (5,7)=01-1 (A'BD), dan (6,7)=011- (A'BC). Pada Kolom III terbentuk -00- (B'C'), -0-0 (B'D'), dan --10 (CD'). Total terdapat 6 PI: A'C'D, A'BD, A'BC, B'C', B'D', CD'. Latihan: Verifikasi bahwa jumlah jalur pembentukan untuk grup 8 sel adalah 3 kali lipat dan temukan semua PI dari Σm(0, 1, 4, 5, 8, 9, 12, 13, 15).</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraksi PI belum memilih solusi minimal akhir; pemilihan subset PI dilakukan pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan fase pertama algoritma Quine-McCluskey sebelum masuk ke fase tabel penutup di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira entri duplikat yang dibuang berarti salah satu grup induknya tidak berhak mendapat tanda ✓, sehingga entri induk salah ikut tercatat sebagai PI.</p>

  </details>

  <details>
  <summary><h3>D. Akselerasi Komputasional: Pengkodean Desimal-Selisih Pangkat Dua</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan teknik percepatan Quine-McCluskey di atas kertas maupun program dengan memakai selisih indeks desimal yang merupakan pangkat dua (1, 2, 4, 8, ...).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan penggabungan Quine-McCluskey dalam notasi desimal ringkas tanpa menulis untai biner panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua minterm i dan j (dengan j &gt; i) pada kelompok w dan w + 1 dapat digabung jika dan hanya jika (j - i) adalah bilangan pangkat dua (2^k).</li>
    <li>Representasi ringkas ditulis sebagai i, j (selisih) — misalnya 0, 1 (1) dan 8, 9 (1) dapat digabung jika selisih dalam kurungnya sama dan selisih basis (8 - 0 = 8) juga pangkat dua.</li>
    <li>Pengurangan kebutuhan memori dan perbandingan string bit pada implementasi perangkat lunak.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Bab 6 (Subbab 6.1–6.2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Entri tingkat-t ditulis dalam bentuk tuple basis + himpunan selisih terurut: (m_a, m_b)(Δ_1) atau untuk tingkat-2: (m_a, m_b, m_c, m_d)(Δ_1, Δ_2) dengan Δ_i = 2^{k_i}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan angka desimal berdasarkan bobot Hamming bit 1-nya. 2) Bandingkan i ∈ G_w dengan j ∈ G_{w+1}; syarat gabung: j &gt; i dan (j - i) = 2^k, tulis i, j (2^k). 3) Pada kolom berikutnya, bandingkan dua entri yang himpunan selisihnya (Δ) sama persis; syarat gabung: basis_2 &gt; basis_1 dan (basis_2 - basis_1) = 2^m, tulis basis gabungan dengan himpunan selisih (Δ, 2^m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji pasangan m_2(w=1) dan m_6(w=2): 6 &gt; 2 dan 6 - 2 = 4 (pangkat dua!), ditulis 2, 6 (4). Uji m_10(w=2) dan m_14(w=3): 14 - 10 = 4, ditulis 10, 14 (4). Karena kedua entri memiliki selisih (4) yang sama dan basis 10 - 2 = 8 (pangkat dua!), keduanya digabung menjadi 2, 6, 10, 14 (4, 8). Artinya bit berbobot 4 dan 8 dihilangkan (variabel A dan B hilang), tersisa posisi 2^1=1 dan 2^0=0: karena basis 2 = 0010, hasil literal adalah CD'. Latihan: Ubah daftar minterm Σm(1, 3, 5, 7, 9, 11, 13, 15) menjadi satu entri tunggal menggunakan aturan selisih desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas percepatan notasi tahap pembangkitan PI; optimasi tabel penutup dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan eksekusi Subbab 9.B dan 9.C serta mendasari representasi bitmask di Subbab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan j ∈ G_{w+1} dengan i ∈ G_w saat j &lt; i hanya karena |j - i| bernilai pangkat dua (contoh: 5 dan 1 selisih 4 tetapi 1 &lt; 5).</p>

  </details>

  <details>
  <summary><h3>E. Kompleksitas Pembangkitan Implikant Prima dan Kasus Terburuk</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis batas komputasional algoritma Quine-McCluskey, khususnya pertumbuhan eksponensial jumlah PI pada fungsi simetris tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan jumlah maksimal PI pada fungsi n-variabel dan memahami mengapa metode eksak melambat drastis untuk n &gt; 12.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah maksimum Implikant Prima pada fungsi Boolean n-variabel memiliki batas bawah konstruksi simetris Ω(3^n / n) dan batas atas teoritis O(3^n / sqrt(n)) menurut Chandra &amp; Markowsky (1978).</li>
    <li>Fungsi pembangkit PI terbanyak adalah fungsi simetris bernilai 1 pada bobot Hamming di sekitar n/2.</li>
    <li>Implementasi praktis memakai operasi bitwise integer (mask dan value) untuk mempercepat pengecekan jarak Hamming 1 dengan (v1 ^ v2) &amp; ((v1 ^ v2) - 1) == 0.</li>
    <li>Rujukan utama: Chandra, A. K., &amp; Markowsky, G. (1978), Discrete Mathematics, Vol. 24, No. 1, pp. 7–11; Brayton et al. (1984), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas teoritis jumlah PI untuk n variabel, g(n), memenuhi g(n) = O(3^n / sqrt(n)) (dengan batas atas analitis jumlah kubus tingkat tunggal &lt;= C(n, floor(2n/3)) * 2^floor(2n/3), Chandra &amp; Markowsky, 1978), sedangkan batas bawah konstruksi simetris tertentu adalah Ω(3^n / n); operasi bitwise uji pangkat-dua adalah (d != 0) and ((d &amp; (d - 1)) == 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji dua kubus berkode pasangan bit integer (val_1, mask_1) dan (val_2, mask_2). 2) Syarat penggabungan: mask_1 == mask_2 dan d = (val_1 ^ val_2) memenuhi d != 0 serta (d &amp; (d - 1)) == 0. 3) Kubus baru memiliki mask_baru = mask_1 | d dan val_baru = val_1 &amp; ~d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk n = 4, nilai maksimum PI suatu fungsi mencapai 13 PI (misalnya pada fungsi simetris S_{1,2,4}), sedangkan pada n = 12 batas atas teoritis Chandra–Markowsky melampaui 100.000 PI. Dengan rumus bitwise: uji m_2 (val=0010, mask=0000) dan m_6 (val=0110, mask=0000). Mask sama; d = 0010 ^ 0110 = 0100. Cek d &amp; (d - 1) = 0100 &amp; 0011 = 0000 (valid!). Hasil: mask_baru = 0100, val_baru = 0010 &amp; 1011 = 0010 (yakni 0-10). Latihan: Gunakan operasi bitwise (val, mask) untuk menggabungkan kubus 0-10 dengan 1-10.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangkitan PI secara implisit memakai Binary Decision Diagram (ZDD/BDD) pada perangkat lunak EDA modern (dibahas di Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan memberi latar teknis sebelum menyelesaikan masalah pemilihan himpunan penutup di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan waktu eksekusi Quine-McCluskey berbanding lurus dengan jumlah minterm (2^n), padahal ledakan sebenarnya terjadi pada jumlah PI (~3^n / sqrt(n)).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel Penutup Quine-McCluskey dan Metode Petrick</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan bagian kedua algoritma Quine-McCluskey: menyusun tabel penutup (Prime Implicant Chart), mereduksi kolom dan baris dominan, hingga memecahkan inti siklik secara eksak dengan Metode Petrick.</p>

  <details>
  <summary><h3>A. Konstruksi Tabel Penutup (Prime Implicant Chart) dan Ekstraksi EPI</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara menyusun matriks insidensi antara Implikant Prima (baris) dan minterm ON-set wajib (kolom) tanpa memasukkan minterm don't care sebagai kolom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel penutup PI yang benar serta mengekstrak seluruh Implikant Prima Esensial secara langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom tabel hanya memuat minterm dari ON-set (minterm don't care tidak dijadikan kolom karena tidak wajib ditutup).</li>
    <li>Baris tabel memuat seluruh PI hasil Bab 9, dengan tanda silang 'X' pada kolom minterm yang dicakupnya.</li>
    <li>Identifikasi EPI: setiap kolom yang hanya memiliki tepat satu tanda 'X' menjadikan baris PI tersebut sebagai EPI wajib.</li>
    <li>Rujukan utama: McCluskey, E. J. (1956), BSTJ, Vol. 35, No. 6; Mano &amp; Ciletti (2018), Subbab 3.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks penutup M berukuran |Π(F)| x |ON(F)| dengan M_{i,j} = 1 jika PI_i mencakup minterm m_j, dan 0 jika tidak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan semua PI sebagai baris dan semua minterm ON-set sebagai kolom. 2) Tandai 'X' pada setiap perpotongan (PI_i, m_j). 3) Pindai kolom yang hanya berisi satu 'X'; pilih baris PI terkait sebagai EPI. 4) Coret baris EPI tersebut beserta seluruh kolom minterm yang ikut tertutup olehnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Melanjutkan 6 PI dari Bab 9 (F = Σm(0,1,2,5,6,7,8,9,10,14)): P_1=B'C'(0,1,8,9), P_2=B'D'(0,2,8,10), P_3=CD'(2,6,10,14), P_4=A'C'D(1,5), P_5=A'BD(5,7), P_6=A'BC(6,7). Pindai kolom: m_9 hanya punya satu 'X' di P_1 (EPI!), m_14 hanya punya satu 'X' di P_3 (EPI!). Coret P_1 (menutup 0,1,8,9) dan P_3 (menutup 2,6,10,14). Kolom tersisa yang belum tertutup hanyalah m_5 dan m_7! Latihan: Susun tabel penutup untuk F(A, B, C, D) = Σm(0, 2, 3, 5, 7, 8, 10) + Σd(1, 9) dan pastikan minterm 1 serta 9 tidak dimasukkan sebagai kolom.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas pemilihan berbiaya seragam (jumlah suku minimum); pembobotan jumlah literal antar PI dibahas pada Subbab 10.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menerima keluaran langsung dari Subbab 9.C dan menghasilkan tabel tereduksi untuk Subbab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan minterm don't care ke dalam kolom tabel penutup sehingga memunculkan suku tambahan yang tidak perlu untuk menutup sel X.</p>

  </details>

  <details>
  <summary><h3>B. Reduksi Tabel via Dominasi Baris (Row Dominance) dan Dominasi Kolom (Column Dominance)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan dua aturan pemangkasan matriks penutup agar ukuran masalah menyusut sebelum memasuki pencarian cabang atau Petrick.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan dominasi baris dan dominasi kolom secara tepat untuk menyederhanakan tabel penutup sisa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi Baris (pada biaya seragam): jika baris P_i menutup seluruh kolom sisa yang ditutup P_j (dan masih menutup kolom lain), maka P_i mendominasi P_j dan baris P_j dapat dihapus.</li>
    <li>Dominasi Kolom: jika kolom m_a memiliki tanda 'X' pada himpunan baris yang merupakan superset dari tanda 'X' pada kolom m_b, maka menutup m_b otomatis menutup m_a, sehingga kolom m_a (yang lebih banyak 'X'-nya) dapat dihapus.</li>
    <li>Iterasi silang antara ekstraksi EPI sekunder, dominasi baris, dan dominasi kolom hingga tabel menjadi kosong atau mencapai inti siklik.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Subbab 6.2; McCluskey (1956).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baris P_i mendominasi P_j (P_i ⊇ P_j) apabila himpunan kolom sisa yang ditutup P_j adalah subset dari P_i (dan biaya(P_i) &lt;= biaya(P_j)). Kolom m_a mendominasi m_b apabila baris penutup m_b adalah subset dari baris penutup m_a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Coret semua baris dan kolom yang tertutup EPI. 2) Cari kolom m_a yang himpunan baris penutupnya ⊇ kolom m_b; hapus kolom m_a (superset). 3) Cari baris P_i yang himpunan kolom sisanya ⊇ baris P_j (dengan jumlah literal P_i &lt;= P_j); hapus baris P_j (subset). 4) Periksa apakah muncul kolom ber-'X' tunggal baru (EPI sekunder); ulangi hingga konvergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada tabel sisa Subbab 10.A (kolom sisa m_5, m_7), baris sisa yang masih memiliki 'X' adalah: P_4=A'C'D (menutup m_5), P_5=A'BD (menutup m_5, m_7), P_6=A'BC (menutup m_7). Terlihat baris P_5 menutup {5, 7}, yang merupakan superset dari P_4 ({5}) dan P_6 ({7}) dengan jumlah literal sama-sama 3! Maka P_5 mendominasi P_4 dan P_6. Hapus P_4 dan P_6; tersisa hanya P_5 sebagai EPI sekunder yang menutup m_5 dan m_7. Hasil minimal: F = B'C' + CD' + A'BD. Latihan: Terapkan reduksi dominasi baris dan kolom pada tabel sisa dengan P_A={m_2, m_3}, P_B={m_3}, P_C={m_2, m_6}, P_D={m_6, m_7}.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan dominasi baris standar mensyaratkan biaya(P_i) &lt;= biaya(P_j); kasus ketika P_i lebih banyak literalnya dibahas pada Subbab 10.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani tabel awal Subbab 10.A menuju pemecahan inti siklik pada Subbab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Terbalik menghapus kolom pada dominasi kolom (menghapus kolom yang lebih sedikit tanda 'X'-nya malah melonggarkan syarat penutupan dan membuat minterm tertinggal).</p>

  </details>

  <details>
  <summary><h3>C. Metode Petrick untuk Pemecahan Eksak Inti Siklik (Cyclic Core)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan metode aljabar Petrick (1956) untuk menemukan seluruh penutup minimal pada tabel penutup siklik yang kebal terhadap reduksi EPI maupun dominasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformulasikan tabel penutup siklik menjadi fungsi POS Petrick, mengekspansi ke bentuk SOP, dan memilih solusi berbiaya terendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap PI pada inti siklik diberi variabel biner simbolik P_1, P_2, ..., P_k (bernilai 1 jika dipilih, 0 jika tidak).</li>
    <li>Setiap kolom minterm sisa m_j direpresentasikan sebagai suku jumlah OR dari variabel PI yang menutupnya; seluruh syarat penutupan digabung dengan AND membentuk fungsi Petrick P.</li>
    <li>Ekspansi fungsi P ke bentuk SOP menggunakan hukum distributif, idempoten (X·X = X), dan penyerapan (X + X·Y = X) menghasilkan daftar lengkap semua penutup irredun.</li>
    <li>Rujukan utama: Petrick, S. R. (1956), AFCRC-TR-56-110, Air Force Cambridge Research Center; Roth &amp; Kinney (2014), Subbab 6.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi penutup Petrick P = ∏_{m_j ∈ sisa} (∑_{PI_i covers m_j} P_i); setiap suku produk dalam ekspansi SOP dari P mewakili satu kombinasi valid himpunan PI penutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun ekspresi POS fungsi Petrick P dari semua kolom sisa. 2) Sederhanakan perkalian dua suku bertahap memakai identitas (X + Y)(X + Z) = X + YZ serta hukum penyerapan X + XY = X. 3) Setelah seluruh perkalian selesai menjadi bentuk SOP, pilih suku dengan jumlah variabel P_i paling sedikit (dan total literal terkecil jika seri).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau tabel siklik 3 kolom sisa {m_1, m_2, m_3} dengan P_1 menutup {m_1, m_2}, P_2 menutup {m_2, m_3}, dan P_3 menutup {m_1, m_3}. Fungsi Petrick: P = (P_1 + P_3)(P_1 + P_2)(P_2 + P_3). Langkah 1: (P_1 + P_3)(P_1 + P_2) = P_1 + P_2 P_3. Langkah 2: (P_1 + P_2 P_3)(P_2 + P_3) = P_1 P_2 + P_1 P_3 + P_2 P_3 + P_2 P_3 = P_1 P_2 + P_1 P_3 + P_2 P_3. Ketiga suku masing-masing beranggotakan 2 PI, sehingga terdapat 3 solusi minimal setara: {P_1, P_2}, {P_1, P_3}, dan {P_2, P_3}. Latihan: Selesaikan fungsi Petrick untuk tabel siklik 4 kolom P = (P_1+P_2)(P_2+P_3)(P_3+P_4)(P_4+P_1) dan tentukan dua solusi minimalnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi aljabar Petrick dapat meledak secara eksponensial pada inti siklik raksasa sehingga pada kasus besar digantikan oleh cabang-dan-batas (branch-and-bound).</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan kebuntuan inti siklik dari Subbab 10.B dan melengkapi pembahasan variasi solusi pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menerapkan hukum penyerapan X + XY = X selama perkalian bertahap sehingga jumlah suku membengkak dan memunculkan solusi non-minimal.</p>

  </details>

  <details>
  <summary><h3>D. Minimisasi Berbobot: Jumlah Suku Minimal vs Jumlah Literal dan Gerbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pemecahan seri dan penyesuaian dominasi baris ketika Implikant Prima memiliki ukuran sel berbeda sehingga jumlah literalnya tidak seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan fungsi biaya eksplisit (jumlah literal atau pin gerbang) saat mengevaluasi hasil Metode Petrick maupun dominasi baris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan objektif: meminimalkan jumlah gerbang (jumlah PI) vs meminimalkan total masukan gerbang (total literal + fan-in OR).</li>
    <li>Syarat ketat dominasi baris berbobot: P_i boleh menghapus P_j hanya jika kolom(P_i) ⊇ kolom(P_j) DAN biaya_literal(P_i) &lt;= biaya_literal(P_j).</li>
    <li>Pemilihan pemenang dari hasil SOP Petrick dilakukan dengan menjumlahkan bobot literal tiap PI pada masing-masing suku solusi.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Subbab 6.2; Brayton et al. (1984), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya total suatu solusi S = {P_{i1}, ..., P_{ik}} dinyatakan sebagai Cost(S) = α·|S| + β·∑_{P ∈ S} lit(P), dengan lit(P) = jumlah literal dalam PI tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat jumlah literal lit(P_i) di samping setiap baris PI pada tabel penutup. 2) Saat melakukan dominasi baris, tolak penghapusan jika P_i memiliki lebih banyak literal daripada P_j. 3) Pada hasil SOP Petrick, hitung total suku dan total literal untuk tiap suku kandidat, lalu pilih pemenang sesuai prioritas biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan fungsi Petrick menghasilkan dua solusi 2-suku: S_1 = {P_1, P_4} dan S_2 = {P_2, P_3}, dengan lit(P_1)=2, lit(P_4)=4, lit(P_2)=3, lit(P_3)=3. Total literal S_1 adalah 2 + 4 = 6, sama dengan S_2 (3 + 3 = 6). Namun jika lit(P_4)=3, maka S_1 (5 literal) mengalahkan S_2 (6 literal) meski sama-sama butuh 2 gerbang AND tingkat pertama. Latihan: Evaluasi ulang fungsi Petrick P = (P_1+P_2)(P_2+P_3)(P_3+P_1) bila lit(P_1)=2, lit(P_2)=3, dan lit(P_3)=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi biaya di sini bersifat aditif sederhana terhadap dua-tingkat gerbang; biaya penempatan fisik kabel (routing) dibahas di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan akurasi Metode Petrick (Subbab 10.C) dan mengantisipasi masalah branch-and-bound pada Subbab 10.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus baris ber-3 literal oleh baris ber-4 literal pada dominasi baris hanya karena baris ber-4 literal kebetulan mencakup kolom sisa lebih banyak.</p>

  </details>

  <details>
  <summary><h3>E. Ekstensi Branch-and-Bound untuk Masalah Penutup Binate/Unate Besar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan prinsip algoritma cabang-dan-batas (branch-and-bound) sebagai alternatif modern pengganti ekspansi Petrick penuh ketika menghadapi tabel penutup berdimensi besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami logika cabang-dan-batas beserta perhitungan batas bawah (lower bound) untuk memangkas ruang pencarian solusi eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan masalah pemilihan PI sebagai Unate Covering Problem (UCP): minimalkan ∑ c_i x_i dengan syarat A·x &gt;= 1, x_i ∈ {0, 1}.</li>
    <li>Strategi branching: pilih kolom dengan tanda 'X' paling sedikit, lalu pecah pohon pencarian dengan menguji tiap PI penutupnya.</li>
    <li>Pemangkasan (pruning) cabang apabila biaya parsial ditambah batas bawah himpunan independen maksimal (Maximum Independent Set / MIS) &gt;= solusi terbaik sejauh ini.</li>
    <li>Rujukan utama: Rudell, R. (1989), Logic Synthesis for VLSI Design (PhD Thesis, UC Berkeley), Bab 2; Hachtel &amp; Somenzi (2006), Logic Synthesis and Verification Algorithms.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan kolom independen I adalah kumpulan minterm sisa yang tidak ada duanya tertutup oleh satu baris PI yang sama; |I| menjadi batas bawah mutlak jumlah PI tambahan yang diperlukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Reduksi tabel dengan EPI, dominasi baris, dan dominasi kolom. 2) Hitung batas bawah LB = biaya_saat_ini + MIS(kolom_sisa). 3) Jika LB &gt;= BestCost, pangkas cabang ini. 4) Jika belum, pilih kolom ber-bobot terendah, cabang ke x_i = 1 (pilih PI) dan x_i = 0 (hapus PI), lalu ulangi secara rekursif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada tabel siklik 4 kolom {m_1, m_2, m_3, m_4} dengan P_1={1,2}, P_2={2,3}, P_3={3,4}, P_4={4,1}. Perhatikan kolom m_1 dan m_3 tidak berbagi satu pun baris PI yang sama! Artinya {m_1, m_3} adalah himpunan independen berukuran 2, sehingga LB = 2 suku. Cabang memilih P_1 (menutup 1,2) menyisakan {3,4} yang langsung ditutup P_3, menghasilkan solusi total 2 suku (BestCost = 2). Karena LB di akar pohon = 2, cabang lain dengan LB &gt;= 2 dapat langsung dipangkas setelah satu solusi ditemukan! Latihan: Tentukan ukuran MIS untuk tabel siklik 5 kolom {1,2}, {2,3}, {3,4}, {4,5}, {5,1} dan buktikan bahwa solusi minimalnya butuh minimal 3 suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas konsep dasar UCP dan batas bawah MIS; rincian struktur data matriks jarang (sparse matrix) dan Binate Covering Problem dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan metode eksak dua-keluaran tunggal (Bab 9–10) dan membuka jalan ke optimasi multi-keluaran (Bab 11) dan heuristik (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih dua minterm yang masih memiliki baris penutup bersama ke dalam himpunan MIS sehingga menghasilkan batas bawah yang terlalu optimis dan memotong solusi optimal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Minimisasi Fungsi Multi-Keluaran (Multi-Output Minimization)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas optimasi serentak beberapa fungsi Boolean yang berbagi variabel masukan yang sama agar jumlah total gerbang AND dan suku produk unik dapat ditekan untuk implementasi PLA maupun jaringan logika dua-tingkat.</p>

  <details>
  <summary><h3>A. Prinsip Berbagi Suku Produk Antar Keluaran vs Minimisasi Terpisah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa meminimalkan setiap keluaran secara terpisah sering gagal menemukan solusi global terbaik karena mengabaikan suku produk non-prima yang dapat dipakai bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendemonstrasikan mengapa suku bukan-implikant-prima pada fungsi tunggal justru dapat menghasilkan total gerbang lebih sedikit bila dibagikan ke fungsi lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan objektif minimisasi fungsi tunggal vs sistem m-keluaran: meminimalkan kardinalitas gabungan himpunan suku produk unik.</li>
    <li>Fenomena sharing: memilih suku yang lebih sempit (lebih banyak literal) pada F_1 dan F_2 dapat menghilangkan kebutuhan gerbang AND terpisah.</li>
    <li>Visualisasi tumpang-tindih sel 1 pada K-Map terpisah dengan menandai irisan F_1 · F_2.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Subbab 7.2; Mano &amp; Ciletti (2018), Subbab 7.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem m keluaran (F_1, ..., F_m), biaya implementasi dua-tingkat berfokus pada |⋃_{k=1}^m Terms(F_k)| sebagai jumlah gerbang AND tingkat pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Minimalkan F_1 dan F_2 secara terpisah untuk memperoleh baseline jumlah suku unik. 2) Identifikasi minterm irisan pada F_1 · F_2. 3) Uji apakah memecah PI tunggal menjadi suku irisan di F_1 · F_2 menurunkan total suku unik keseluruhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan F_1(A, B, C) = Σm(0, 1, 3, 5) dan F_2(A, B, C) = Σm(2, 3, 5, 6). Minimisasi terpisah menghasilkan F_1 = A'B' + A'C + B'C (3 suku) dan F_2 = A'B + BC' + AB'C (3 suku), dengan total 6 gerbang AND berbeda. Perhatikan keduanya berbagi m_3 (A'BC) dan m_5 (AB'C). Jika F_1 ditulis A'B' + A'BC + AB'C dan F_2 ditulis BC' + A'BC + AB'C, seluruh 2 fungsi hanya memakai 4 gerbang AND unik: A'B', BC', A'BC, dan AB'C! Latihan: Tunjukkan penghematan suku produk bersama untuk G_1(A,B,C) = Σm(0, 1, 2, 5) dan G_2(A,B,C) = Σm(1, 3, 4, 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas logika dua-tingkat AND-OR; pemakaian ulang sub-ekspresi multi-tingkat dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas minimisasi tunggal dari Bab 6 dan Bab 10 menjadi optimasi sistem multi-fungsi pada Subbab 11.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencari suku yang menjadi PI di kedua fungsi sekaligus, sehingga melewatkan suku milik irisan F_1 · F_2 yang lebih kecil namun bisa dipakai bersama.</p>

  </details>

  <details>
  <summary><h3>B. Implikant Prima Multi-Keluaran (MOPI) melalui Penandaan Tag Keluaran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memformalkan versi perluasan Quine-McCluskey menggunakan tag biner m-bit pada setiap kubus untuk membangkitkan seluruh Multi-Output Prime Implicant (MOPI).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangkitkan himpunan lengkap MOPI dari tabel fungsi multi-keluaran menggunakan aturan penggabungan tag keluaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tag keluaran (output tag) sepanjang m bit: bit ke-k bernilai 1 jika minterm atau kubus aktif pada keluaran F_k.</li>
    <li>Aturan penggabungan bertag: dua entri berjarak Hamming 1 digabung dan tag keluarannya di-AND-kan bitwise (tag_baru = tag_1 &amp; tag_2); hanya entri dengan tag_baru ≠ 0 yang disimpan.</li>
    <li>Aturan tanda centang bertag: entri induk hanya dicentang (✓) apabila tag_baru sama persis dengan tag induk tersebut.</li>
    <li>Rujukan utama: McCluskey, E. J., &amp; Schorr, H. (1962), Mathematical Theory of Automata; Bartee, T. C. (1961), IRE Trans. Electronic Computers.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (c, t) dengan c ∈ {0, 1, -}^n dan t ∈ {0, 1}^m adalah MOPI apabila tidak dapat digabung menghasilkan kubus lebih besar dengan tag t yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada Kolom I, daftarkan setiap minterm aktif di minimal satu fungsi beserta tag m-bitnya (misal 10 untuk F_1 saja, 01 untuk F_2 saja, 11 untuk keduanya). 2) Gabungkan pasangan berjarak Hamming 1 dengan tag_hasil = tag_1 &amp; tag_2 ≠ 0. 3) Beri tanda ✓ pada induk hanya jika tag_hasil == tag_induk. 4) Seluruh entri tanpa ✓ di semua kolom adalah MOPI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk F_1 = Σm(0,1,3,5) dan F_2 = Σm(2,3,5,6), Kolom I memuat: m_0(000, tag 10), m_1(001, 10), m_2(010, 01), m_3(011, 11), m_5(101, 11), m_6(110, 01). Penggabungan m_1(001, 10) dan m_3(011, 11) menghasilkan 0-1 dengan tag (10 &amp; 11) = 10. Karena tag hasil (10) sama dengan tag m_1 (10), m_1 dicentang; tetapi m_3 bertag (11) ≠ (10) sehingga m_3 TIDAK dicentang dan tetap bertahan sebagai kandidat MOPI A'BC bertag 11! Latihan: Lanjutkan penggabungan bertag hingga Kolom III untuk menemukan seluruh MOPI sistem (F_1, F_2) tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma bertag ini dirancang untuk jumlah keluaran m &lt;= 6 secara manual; sistem dengan puluhan keluaran menggunakan metode matriks kubus di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan mekanisme Quine-McCluskey Bab 9 pada dimensi keluaran ganda dan menghasilkan baris untuk Subbab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencentang m_3 bertag 11 saat digabung dengan m_1 bertag 10, yang menghilangkan kandidat suku bersama A'BC dari daftar MOPI.</p>

  </details>

  <details>
  <summary><h3>C. Tabel Penutup Multi-Keluaran dan Aturan Dominasi Terpadu</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penyusunan satu tabel penutup tunggal di mana kolomnya dibagi menjadi beberapa blok sesuai masing-masing fungsi keluaran F_1, F_2, ..., F_m.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan tabel penutup multi-keluaran dengan mengekstrak EPI multi-keluaran dan menerapkan dominasi terpadu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur kolom tabel terpartisi: blok kolom untuk ON(F_1) diikuti blok kolom untuk ON(F_2), dan seterusnya.</li>
    <li>Setiap MOPI (c, t) hanya menandai 'X' pada blok kolom F_k yang bit tag ke-k nya bernilai 1.</li>
    <li>Penyesuaian aturan dominasi baris: baris R_1 mendominasi R_2 hanya jika R_1 menutup superset kolom di SELURUH blok keluaran sekaligus dengan biaya tidak lebih besar.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Subbab 7.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom tabel penutup multi-keluaran adalah gabungan terurut {(F_k, m_j) | k ∈ {1..m}, m_j ∈ ON(F_k)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun kolom untuk tiap (F_k, m_j) dan baris untuk tiap MOPI. 2) Ekstrak EPI (kolom ber-'X' tunggal) dan coret semua kolom yang ditutupnya di seluruh blok sesuai tag MOPI tersebut. 3) Terapkan dominasi baris lintas-blok dan dominasi kolom. 4) Gunakan Metode Petrick bila tersisa inti siklik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada tabel penutup (F_1, F_2) dari Subbab 11.B, kolomnya adalah F_1:{0,1,3,5} dan F_2:{2,3,5,6}. Baris A'B' (tag 10) hanya menutup F_1:{0,1}; kolom (F_1, 0) hanya tertutup A'B' sehingga A'B' adalah EPI. Baris BC' (tag 01) hanya menutup F_2:{2,6}; kolom (F_2, 6) hanya tertutup BC' sehingga BC' adalah EPI. Setelah dicoret, kolom sisa adalah F_1:{3,5} dan F_2:{3,5}. Baris A'BC (tag 11) menutup {(F_1,3), (F_2,3)} sekaligus, dan AB'C (tag 11) menutup {(F_1,5), (F_2,5)} sekaligus—keduanya mendominasi suku bertag tunggal dan langsung menutup sisa tabel! Latihan: Selesaikan tabel penutup multi-keluaran untuk G_1 = Σm(0,1,2,5) dan G_2 = Σm(1,3,4,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh gerbang OR tingkat kedua tersedia tanpa batas jumlah masukan (fan-in tidak dibatasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi tabel penutup Bab 10 untuk sistem multi-fungsi dan menjadi dasar pemrograman PLA pada Subbab 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret seluruh kolom minterm m_3 pada F_2 ketika m_3 baru ditutup oleh MOPI yang tag keluarannya hanya aktif untuk F_1 (tag 10).</p>

  </details>

  <details>
  <summary><h3>D. Perancangan Programmable Logic Array (PLA) dan Polaritas Keluaran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengaitkan hasil minimisasi multi-keluaran langsung dengan struktur matriks AND-OR pada Programmable Logic Array (PLA) serta optimasi pembalikan polaritas keluaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan persamaan multi-keluaran minimal ke tabel program PLA dan menguji apakah membalik polaritas satu keluaran (F_k vs F_k') mengurangi baris PLA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur PLA: bidang AND (product lines) yang dapat diprogram dan bidang OR (output lines) yang mengonsumsi suku produk secara bersama.</li>
    <li>Keunggulan memilih polaritas keluaran aktif-HIGH (F_k) atau aktif-LOW (F_k') menggunakan gerbang inverter/XOR keluaran guna memaksimalkan berbagi suku.</li>
    <li>Penyusunan tabel program PLA berisi kolom Input (0, 1, -) dan kolom Output (1, -).</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 7.4; Brown &amp; Vranesic (2014), Subbab 3.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran PLA ditentukan oleh (n masukan x p suku produk x m keluaran); optimasi polaritas memilih vektor p_k ∈ {0, 1} untuk meminimalkan p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji 2^m kemungkinan kombinasi polaritas keluaran (untuk m kecil, misal m &lt;= 4). 2) Untuk setiap kombinasi polaritas, jalankan minimisasi multi-keluaran. 3) Pilih kombinasi yang menghasilkan jumlah baris suku produk unik p paling sedikit, lalu tuliskan tabel program PLA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau PLA 3-masukan 2-keluaran dengan F_1(A,B,C) = Σm(0, 1, 2, 4, 6) dan F_2(A,B,C) = Σm(3, 5, 7). F_1 disederhanakan menjadi C' + A'B' (2 suku) dan F_2 = AC + BC (2 suku). Total 4 suku. Kini uji membalik F_1 menjadi F_1' = Σm(3, 5, 7)! Terlihat F_1' identik dengan F_2, yaitu AC + BC! Dengan menginversi keluaran F_1 (tanda T/C pada inverter keluaran PLA), seluruh PLA hanya membutuhkan 2 baris suku produk (AC dan BC), menghemat 50% ukuran matriks AND! Latihan: Susun tabel program PLA untuk F_1 = Σm(0,1,3,5) dan F_2 = Σm(2,3,5,6) serta cek apakah membalik F_2 menurunkan jumlah suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Programmable Array Logic (PAL) yang bidang OR-nya tetap maupun CPLD berbasis macrocell (dibahas di Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi langsung MOPI dari Subbab 11.C ke perangkat keras terprogram klasik.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan inverter atau menyetel bit polaritas aktif-LOW pada tahap keluaran PLA setelah meminimalkan F_k' alih-alih F_k.</p>

  </details>

  <details>
  <summary><h3>E. Pemanfaatan Don't Care Bersama dan Pertimbangan Fan-Out Suku Berbagi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas penanganan kondisi don't care yang berbeda-beda antar keluaran dalam sistem multi-keluaran serta batasan praktis pembebanan fan-out suku produk bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyertakan don't care spesifik per keluaran ke dalam tag MOPI dan mengevaluasi batas fan-out suku yang dipakai banyak keluaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penanganan DC-set berbeda per fungsi: tag awal sebuah minterm pada Kolom I menyetel bit 1 pada F_k baik jika minterm itu ∈ ON(F_k) maupun ∈ DC(F_k).</li>
    <li>Pada tabel penutup, kolom hanya dibuat untuk (F_k, m_j) dengan m_j ∈ ON(F_k), tidak untuk m_j ∈ DC(F_k).</li>
    <li>Implikasi fisik fan-out tinggi: satu suku produk yang dipakai bersama oleh banyak keluaran menambah beban kapasitif pada jalur internal.</li>
    <li>Rujukan utama: Brayton et al. (1984), Logic Minimization Algorithms for VLSI Synthesis, Bab 3; Wakerly (2006), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tag inisialisasi minterm m_j pada sistem dengan don't care per keluaran memiliki bit t_k = 1 iff m_j ∈ ON(F_k) ∪ DC(F_k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk Kolom I dari gabungan ⋃_k (ON(F_k) ∪ DC(F_k)) dengan tag bit ke-k = 1 jika aktif atau don't care di F_k. 2) Jalankan pembangkitan MOPI seperti Subbab 11.B. 3) Pada tabel penutup, buat kolom HANYA untuk minterm ON-set murni tiap fungsi. 4) Audit fan-out maksimum tiap baris suku produk terpilih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diketahui F_1 = Σm(1, 3) + Σd(5, 7) dan F_2 = Σm(5, 7) + Σd(1, 3). Tag Kolom I untuk m_1, m_3, m_5, m_7 semuanya bernilai 11 (karena aktif di satu fungsi dan DC di fungsi lain). Keempatnya bergabung menjadi kubus --1 (literal C) bertag 11! Pada tabel penutup, kolom ON-set hanyalah (F_1,1), (F_1,3), (F_2,5), (F_2,7), dan semuanya tertutup oleh satu MOPI C. Latihan: Tentukan MOPI dan penutup minimal untuk H_1 = Σm(0, 2) + Σd(6) dan H_2 = Σm(4, 6) + Σd(2).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis penundaan akibat beban kapasitif fan-out tidak dihitung dalam pikodetik di sini (dibahas pada Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan metode eksak multi-keluaran dan mempersiapkan transisi ke algoritma heuristik Espresso pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan bit tag = 0 untuk minterm don't care pada Kolom I sehingga peluang berbagi suku dengan fungsi lain tertutup sejak awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Representasi Kubus dan Dasar Algoritma Heuristik Espresso</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan representasi aljabar kubus untuk himpunan fungsi berdimensi besar serta cara kerja loop heuristik EXPAND, IRREDUNDANT, dan REDUCE pada algoritma Espresso yang menjadi standar industri EDA.</p>

  <details>
  <summary><h3>A. Ruang Kubus Biner, Notasi Kubus {0, 1, x}, dan Kofaktor Kubus</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan fondasi aljabar kubus (cubical algebra) sebagai struktur data utama perangkat lunak minimisasi logika modern.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan fungsi Boolean sebagai daftar kubus (cover) serta menghitung kofaktor dan irisan dua kubus secara aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi posisi kubus: '0' untuk literal terkomplemen, '1' untuk literal tak terkomplemen, dan 'x' (atau '2'/'-') untuk variabel tereliminasi.</li>
    <li>Konsep cover F sebagai himpunan kubus {c_1, c_2, ..., c_k} yang gabungannya merepresentasikan fungsi ON-set.</li>
    <li>Operasi dasar kubus: irisan (intersection), jarak kubus (distance), superkubus (supercube), dan kofaktor c_x terhadap kubus p.</li>
    <li>Rujukan utama: Brayton, R. K. et al. (1984), Logic Minimization Algorithms for VLSI Synthesis, Kluwer, Bab 2–3, ISBN 978-0-89838-164-1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kubus c ∈ {0, 1, x}^n memiliki dimensi d sama dengan banyaknya simbol 'x' di dalamnya (mencakup 2^d verteks); irisan c ∩ d kosong (∅) jika ada posisi koordinat i di mana c_i = 0 dan d_i = 1 (atau sebaliknya).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Irisan c ∩ d: posisi-per-posisi (0∩0=0, 1∩1=1, x∩a=a, 0∩1=∅). 2) Jarak dist(c, d): jumlah koordinat di mana c_i dan d_i saling berlawanan (0 vs 1). 3) Kofaktor fungsi F terhadap kubus p (F_p): buang setiap kubus c ∈ F yang berjarak &gt;= 1 dengan p; untuk kubus tersisa, ubah posisi di mana p_i ∈ {0, 1} menjadi 'x'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan kubus c_1 = 01x0 (mewakili A'BD') dan c_2 = 0x10 (mewakili A'CD'). Koordinat ke-1 sama (0), ke-2 (1∩x=1), ke-3 (x∩1=1), ke-4 (0∩0=0). Jadi c_1 ∩ c_2 = 0110 (minterm m_6). Jarak dist(c_1, c_2) = 0 karena tidak ada posisi berlawanan 0 vs 1. Untuk kofaktor c_1 terhadap p = 0xxx (A'): posisi ke-1 (0) bersinggungan cocok sehingga diubah menjadi 'x', menghasilkan (c_1)_p = x1x0 (BD'). Latihan: Hitung irisan, jarak, dan superkubus antara kubus 10x1 dan 11x0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas aljabar kubus dua-nilai biner; pengkodean multi-nilai (positional cube notation) untuk variabel ber-nilai &gt; 2 disinggung ringkas pada Subbab 12.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa dasar bagi seluruh operasi algoritma Espresso pada Subbab 12.C hingga 12.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan superkubus (smallest cube containing c_1 and c_2) dengan gabungan himpunan biasa (c_1 ∪ c_2); superkubus dapat ikut mencakup verteks di luar c_1 ∪ c_2.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Heuristik Diperlukan: Kompleksitas Eksak vs Minimisasi Iteratif Cepat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan kompromi antara jaminan optimalitas mutlak Quine-McCluskey dan kecepatan polinomial praktis algoritma Espresso pada fungsi dengan puluhan variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kendala komputasi metode eksak serta mendefinisikan arti solusi irredun dan minimal lokal pada pendekatan heuristik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghindaran pembangkitan seluruh PI secara eksplisit: Espresso langsung bekerja memodifikasi cover awal F menuju cover yang lebih kecil.</li>
    <li>Penggunaan uji tautologi rekursif berbasis kofaktor Shannon (unate recursive paradigm) untuk memeriksa apakah suatu kubus masih sah berada di dalam ON ∪ DC tanpa membentuk seluruh tabel kebenaran.</li>
    <li>Kinerja Espresso di dunia nyata: umumnya menghasilkan ukuran suku 0–2% di atas optimum eksak dalam waktu sepersekian detik.</li>
    <li>Rujukan utama: Brayton et al. (1984), Bab 1 &amp; 3; Rudell, R., &amp; Sangiovanni-Vincentelli, A. (1987), IEEE Trans. CAD, Vol. 6, No. 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cover F disebut prime jika setiap kubus c ∈ F adalah implikant prima; F disebut irredundant jika tidak ada kubus c ∈ F yang dapat dihapus tanpa mengubah nilai fungsi pada ON-set.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keabsahan perluasan kubus c tanpa memicu OFF-set dilakukan lewat uji tautologi kofaktor: c ⊆ (ON ∪ DC) iff (ON ∪ DC)_c ≡ 1 (tautologi) — dievaluasi secara rekursif lewat ekspansi Shannon hingga mencapai cover unate.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk fungsi 16-variabel dengan 50 kubus awal, pembangkitan semua PI oleh Quine-McCluskey dapat menghasilkan &gt; 500.000 PI sehingga gagal kehabisan memori. Sebaliknya, Espresso cukup memproses daftar 50 kubus tersebut menggunakan ON-set dan DC-set (atau komplemen OFF-set R) dengan kompleksitas proporsional terhadap jumlah kubus aktif, bukan 2^16 = 65.536 baris tabel kebenaran. Latihan: Jelaskan perbedaan antara cover yang prime tetapi belum irredundant dengan cover yang irredundant tetapi belum prime.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian implementasi struktur data hash-table atau ZDD pada sintesis modern (dibahas di Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung analisis kompleksitas Subbab 9.E dan menjadi alasan desain tiga operator utama pada Subbab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira algoritma heuristik Espresso menghasilkan jawaban acak atau tidak pasti kebenarannya; kebenaran fungsional tetap 100% dijamin, hanya optimalitas jumlah suku minimum mutlak yang ditukar demi kecepatan.</p>

  </details>

  <details>
  <summary><h3>C. Tiga Operator Inti Espresso: EXPAND, IRREDUNDANT, dan REDUCE</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah mekanisme matematis tiga langkah transformasi utama dalam satu iterasi algoritma Espresso.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri langkah kerja EXPAND, IRREDUNDANT, dan REDUCE pada contoh cover kecil secara manual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>EXPAND: memperluas setiap kubus c ∈ F dengan mengubah sebanyak mungkin '0'/'1' menjadi 'x' selama tidak memotong OFF-set (c ∩ R = ∅), sekaligus menghapus kubus lain yang menjadi tertutup oleh kubus hasil perluasan.</li>
    <li>IRREDUNDANT: menghapus kubus redundan dari cover prime hasil EXPAND dengan mencari penutup minimal dari kubus-kubus yang ada (setara masalah penutup mini).</li>
    <li>REDUCE: mengecilkan setiap kubus c ∈ F ke ukuran terkecil yang masih menjaga agar F tidak berubah, sehingga membuka arah perluasan baru di iterasi berikutnya.</li>
    <li>Rujukan utama: Brayton et al. (1984), Logic Minimization Algorithms for VLSI Synthesis, Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada operator EXPAND, himpunan pemblokir (blocking matrix B) untuk kubus c terhadap OFF-set R mencatat posisi literal yang wajib dipertahankan agar c tidak beririsan dengan R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) EXPAND(F, R): untuk tiap kubus c, hilangkan literal yang tidak berkonflik dengan kubus mana pun di R hingga c menjadi implikant prima maksimal; hapus kubus lain c_j ⊆ c_baru. 2) IRREDUNDANT(F, D): klasifikasikan kubus sebagai esensial (E), redundan total (R_t), dan redundan parsial (R_p), lalu buang kubus tak perlu. 3) REDUCE(F, D): ganti tiap c dengan c ∩ supercube((ON_set_saja) - (F - {c})).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau F(A,B,C) = Σm(0, 1, 2, 3, 7) dengan cover awal 3 kubus: c_1 = 00x (A'B'), c_2 = 01x (A'B), c_3 = x11 (BC), dan OFF-set R = {100, 101, 110}. EXPAND c_1 (00x): cek hapus bit ke-2 ('0'-&gt;'x' jadi 0xx): apakah 0xx beririsan dengan R={100,101,110}? Tidak ada elemen R yang diawali '0'! Maka c_1 meluas menjadi 0xx (A'). Sekarang c_2 (01x) seluruhnya berada di dalam 0xx sehingga c_2 langsung terhapus! Tersisa F = {0xx, x11} (A' + BC). IRREDUNDANT menyatakan keduanya esensial. REDUCE mengecilkan x11 menjadi 111 (ABC) karena 011 sudah tertutup 0xx, lalu loop berhenti karena biaya tak lagi turun. Latihan: Jalankan satu siklus EXPAND dan IRREDUNDANT pada cover awal {000, 001, 010, 110} dengan R = {011, 100, 101, 111}.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh manual di sini menggunakan OFF-set R secara eksplisit; teknik menghindari komputasi R penuh pada fungsi besar tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti mekanisme bab ini sebelum membahas orkestrasi loop pada Subbab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira langkah REDUCE merusak hasil optimasi karena memperbesar jumlah literal sementara, padahal REDUCE justru merupakan mekanisme untuk keluar dari jebakan minimum lokal.</p>

  </details>

  <details>
  <summary><h3>D. Siklus Iteratif Espresso dan Strategi Keluar dari Minimum Lokal (LAST_GASP)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan alur kendali eksekusi Espresso mulai dari ekstraksi kubus esensial, loop utama REDUCE-EXPAND-IRREDUNDANT, hingga fase penyempurnaan LAST_GASP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan urutan eksekusi lengkap algoritma Espresso serta memahami fungsi heuristik LAST_GASP dan MAKE_SPARSE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap pra-pemrosesan: jalankan EXPAND dan IRREDUNDANT sekali, lalu ekstrak seluruh kubus esensial (ESSENTIALS) agar tidak ikut diganggu selama loop.</li>
    <li>Loop utama: ulangi REDUCE -&gt; EXPAND -&gt; IRREDUNDANT selama jumlah kubus atau biaya literal terus berkurang.</li>
    <li>LAST_GASP: bila loop utama macet di minimum lokal, setiap kubus direduksi secara independen ke bagian uniknya lalu diperluas lagi untuk mencari kombinasi penggabungan dua kubus menjadi satu.</li>
    <li>Rujukan utama: Brayton et al. (1984), Bab 3 (Algoritma ESPRESSO-II); Rudell (1989), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik minimum lokal tercapai ketika satu putaran penuh REDUCE -&gt; EXPAND -&gt; IRREDUNDANT tidak mengurangi |F| maupun biaya total literal ∑ lit(c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur ESPRESSO-II: F := EXPAND(F, R); F := IRREDUNDANT(F, D); E := ESSENTIALS(F, D); F := F - E; D := D ∪ E; do { F := REDUCE(F, D); F := EXPAND(F, R); F := IRREDUNDANT(F, D); } while (cost(F) membaik); F := F ∪ E; jalankan LAST_GASP dan MAKE_SPARSE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Mengapa ESSENTIALS dipindahkan sementara ke D (don't care set)? Misalkan pada suatu fungsi, kubus e_1 = A'B' adalah kubus esensial yang menutup m_0 dan m_1, sementara kubus lain c_2 hanya menutup m_2. Dengan memasukkan e_1 ke D, saat EXPAND memproses c_2, c_2 boleh meminjam m_0 atau m_1 dari e_1 sebagai don't care agar c_2 meluas menjadi lebih kecil literalnya (MAKE_SPARSE akan memangkas atau merapikan redundansi literal akhir). Latihan: Jelaskan urutan yang terjadi apabila langkah REDUCE dipanggil pada cover hasil loop yang sudah terkonvergensi dan mengapa LAST_GASP menguji pasangan kubus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian ESPRESSO-EXACT yang mengganti bagian akhir dengan pemecah Unate Covering eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi operator tunggal Subbab 12.C dan menjadi dasar aplikasi multi-keluaran pada Subbab 12.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tahap pemindahan kubus esensial ke don't care set sehingga kubus non-esensial gagal meluas melewati batas kubus esensial.</p>

  </details>

  <details>
  <summary><h3>E. Format Berkas PLA Espresso dan Optimasi Multi-Keluaran dengan Personality Matrix</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan cara Espresso merepresentasikan fungsi multi-keluaran dalam satu matriks terpadu (input plane + output personality matrix) sekaligus pengenalan format standar `.pla`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menulis spesifikasi fungsi multi-keluaran ke dalam format `.pla` Espresso serta menafsirkan kolom keluarannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur berkas `.pla`: direktif `.i` (jumlah input), `.o` (jumlah output), `.ilb` (nama input), `.ob` (nama output), `.type fd/fdr`, matriks kubus, dan `.e`.</li>
    <li>Representasi kubus multi-keluaran: bagian input memakai {0, 1, -}, sedangkan bagian output memakai {0, 1, -} (1 = aktif ON, 0 = tidak aktif/OFF, - = don't care pada keluaran tersebut).</li>
    <li>Peran bagian output sebagai variabel multi-nilai berkarakter khusus sehingga ekspansi pada bagian output berarti berbagi suku ke keluaran lain.</li>
    <li>Rujukan utama: Berkeley OCTTOOLS / Espresso Manual (Rudell, 1986); Brayton et al. (1984), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baris `.pla` berbentuk `&lt;vektor_input&gt; &lt;vektor_output&gt;`, misalnya `01-1 101` artinya suku A'BD menjadi masukan gerbang OR untuk F_1 dan F_3, tetapi tidak untuk F_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan `.i n` dan `.o m`. 2) Tulis setiap kubus ON-set (atau tabel kebenaran) dengan bagian output bernilai `1` pada fungsi yang aktif, `0` pada yang nol, dan `-` untuk don't care. 3) Akhiri dengan `.e`. 4) Pada proses EXPAND Espresso, mengubah `0` menjadi `1` di kolom output berarti membagikan suku produk tersebut ke keluaran tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sistem dari Subbab 11.A (F_1 = Σm(0,1,3,5), F_2 = Σm(2,3,5,6)) ditulis dalam format `.pla` awal:</p>
  <pre>.i 3
.o 2
000 10
001 10
010 01
011 11
101 11
110 01
.e</pre>
  <p>Setelah dijalankan Espresso, keluaran `.pla` terkompresi menjadi 4 baris:</p>
  <pre>00- 10
-10 01
011 11
101 11
.e</pre>
  <p>Latihan: Tuliskan berkas `.pla` untuk konverter BCD ke Excess-3 (4 input, 4 output) termasuk 6 baris don't care menggunakan `----` pada kolom outputnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada optimasi dua-tingkat `.pla`; alur sintesis multi-tingkat di ABC/SIS dibahas pada Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep multi-keluaran Bab 11 dan format standar perangkat lunak EDA sebelum memasuki logika multi-tingkat di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol `-` di bagian output berkas `.pla` tanpa menyetel `.type fd` atau mengira `0` di bagian output berarti don't care (padahal `0` di bagian output pada `.type f` berarti suku tidak terhubung ke gerbang OR keluaran itu).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Dekomposisi Shannon, Faktorisasi, dan Optimasi Multi-Tingkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas transisi dari penyederhanaan dua-tingkat (SOP/POS) menuju optimasi logika multi-tingkat melalui ekspansi Shannon, pemetaan ke multiplexer, pembagian aljabar, ekstraksi kernel, serta dekomposisi fungsional Ashenhurst-Curtis.</p>

  <details>
  <summary><h3>A. Teorema Ekspansi Shannon dan Kofaktor Positif serta Negatif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memformalkan teorema ekspansi Shannon (1949) sebagai dasar pemecahan fungsi berdimensi besar menjadi sub-fungsi berdimensi lebih kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kofaktor positif dan negatif suatu fungsi terhadap satu atau lebih variabel serta membuktikan identitas Boolean dengan ekspansi Shannon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kofaktor positif F_{x_i} = F(..., x_i=1, ...) dan kofaktor negatif F_{x_i'} = F(..., x_i=0, ...).</li>
    <li>Persamaan ekspansi SOP: F = x_i · F_{x_i} + x_i' · F_{x_i'} dan bentuk dual ekspansi POS: F = (x_i + F_{x_i'}) · (x_i' + F_{x_i}).</li>
    <li>Sifat penyebaran operator Boolean pada kofaktor: (F + G)_x = F_x + G_x, (F · G)_x = F_x · G_x, dan (F')_x = (F_x)'.</li>
    <li>Rujukan utama: Shannon, C. E. (1949), Bell System Technical Journal, Vol. 28, No. 1, pp. 59–98; Brown &amp; Vranesic (2014), Subbab 4.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kofaktor F_x terhadap literal x diperoleh dengan mensubstitusi x = 1 ke dalam F; kofaktor F_{x'} diperoleh dengan mensubstitusi x = 0 ke dalam F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih variabel pemecah x_i. 2) Hitung F_{x_i} dengan mengganti kemunculan x_i = 1 dan x_i' = 0. 3) Hitung F_{x_i'} dengan mengganti x_i = 0 dan x_i' = 1. 4) Susun kembali sebagai x_i · F_{x_i} + x_i' · F_{x_i'}. Untuk ekspansi terhadap 2 variabel (x, y), terbentuk 4 kofaktor: F_{xy}, F_{xy'}, F_{x'y}, F_{x'y'}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ekspansi F(A, B, C) = A'B'C + AB' + BC terhadap variabel A. Kofaktor positif F_A = (1)'B'C + (1)B' + BC = B' + BC = B' + C (hukum penyerapan). Kofaktor negatif F_{A'} = (0)'B'C + (0)B' + BC = B'C + BC = C. Dengan ekspansi Shannon: F = A·(B' + C) + A'·(C) = AB' + AC + A'C = AB' + C. Latihan: Ekspansikan G(A, B, C, D) = A'CD + ABD' + BC'D terhadap pasangan variabel (A, B) untuk memperoleh keempat kofaktornya.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas representasi grafis Binary Decision Diagram (BDD) berbasis reduksi pohon Shannon (dibahas pada Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan landasan matematis VEM (Subbab 7.C) dan menjadi inti perancangan berbasis multiplexer pada Subbab 13.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar menempatkan F_{x_i'} dan F_{x_i} pada bentuk dual POS: pada POS, suku pertama adalah (x_i + F_{x_i'}), bukan (x_i + F_{x_i}).</p>

  </details>

  <details>
  <summary><h3>B. Pohon Ekspansi Shannon dan Implementasi Berbasis Multiplexer</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menerjemahkan ekspansi Shannon langsung ke rangkaian multiplexer 2:1 dan 4:1 tanpa memerlukan gerbang AND-OR diskret.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merealisasikan sembarang fungsi Boolean n-variabel menggunakan multiplexer 2^(n-1):1 maupun multiplexer berjenjang berukuran lebih kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korespondensi 1-ke-1 antara persamaan F = s · F_s + s' · F_{s'} dengan multiplexer 2:1 bersinyal pemilih (select) s.</li>
    <li>Implementasi fungsi n-variabel pada MUX 2^(n-1):1 dengan menjadikan (n - 1) variabel sebagai jalur pemilih dan mengisi pin data dengan {0, 1, x_n, x_n'}.</li>
    <li>Ekspansi bertingkat (pohon MUX 2:1) sebagai konsep dasar blok Look-Up Table (LUT) pada arsitektur FPGA.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 4.11; Brown &amp; Vranesic (2014), Subbab 4.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MUX 2^k:1 dengan vektor pemilih S = (v_1, ..., v_k), masukan data ke-j (D_j) menerima nilai kofaktor F terhadap minterm ke-j dari S, yang hanya bergantung pada (n - k) variabel sisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih k variabel sebagai pin select MUX 2^k:1. 2) Untuk setiap kombinasi nilai S ∈ {0, 1}^k (indeks j = 0..2^k - 1), evaluasi fungsi sisa F(S, variabel_sisa). 3) Hubungkan pin data D_j ke 0, 1, variabel sisa, atau implementasi sub-rangkaiannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Implementasikan fungsi mayoritas 3-variabel F(A, B, C) = Σm(3, 5, 6, 7) menggunakan satu MUX 4:1 dengan pemilih (A, B). Cek empat kasus (A, B): saat AB = 00 (m_0=0, m_1=0) -&gt; D_0 = 0; saat AB = 01 (m_2=0, m_3=1) -&gt; D_1 = C; saat AB = 10 (m_4=0, m_5=1) -&gt; D_2 = C; saat AB = 11 (m_6=1, m_7=1) -&gt; D_3 = 1. Jadi cukup hubungkan D_0=0, D_1=C, D_2=C, D_3=1! Latihan: Implementasikan F(A, B, C, D) = Σm(0, 1, 3, 4, 8, 9, 15) menggunakan satu MUX 8:1 dengan pemilih (A, B, C) dan tentukan masukan D_0 hingga D_7 dalam {0, 1, D, D'}.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas pemetaan fungsi ke MUX ideal; struktur internal switch-level atau LUT FPGA komersial dibahas di Buku 02 dan Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan ekspansi Shannon Subbab 13.A dan menghubungkan teori fungsi Boolean dengan komponen standar di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah urutan bit MSB/LSB pada pin select MUX (misalnya menukar A dan B pada S_1, S_0) sehingga indeks pin D_j terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Faktorisasi Aljabar (Algebraic Division) dan Ekstraksi Kernel/Co-Kernel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan teknik optimasi logika multi-tingkat dengan mengekstrak faktor persekutuan antar suku dan antar fungsi secara aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pembagian aljabar (WEAK_DIV) serta menentukan himpunan kernel dan co-kernel untuk meminimalkan jumlah literal berfaktor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ekspresi bebas-kubus (cube-free) dan pembagian aljabar F / G = Q dengan sisa R (F = Q · G + R) di mana Q dan G tidak berbagi variabel yang sama.</li>
    <li>Definisi kernel: ekspresi bebas-kubus K yang diperoleh dengan membagi F oleh suatu kubus c (disebut co-kernel), yaitu K = F / c.</li>
    <li>Ekstraksi faktor bersama di antara beberapa fungsi dengan mencari irisan kernel dari masing-masing fungsi.</li>
    <li>Rujukan utama: Brayton, R. K., &amp; McMullen, C. T. (1982), ISCAS Proc., pp. 49–54; Hachtel &amp; Somenzi (2006), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi P bersifat cube-free apabila tidak ada satu pun literal tunggal yang muncul di seluruh suku P; co-kernel c adalah kubus pembagi yang menghasilkan kernel K = F / c (dengan syarat K memiliki &gt;= 2 suku dan bebas-kubus).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk setiap literal v yang muncul &gt;= 2 kali di F, hitung hasil bagi aljabar F / v. 2) Buang literal yang masih muncul di semua suku hasil bagi untuk membuatnya cube-free (sekaligus menggabungkan literal tersebut ke co-kernel c). 3) Ulangi secara rekursif hingga mencapai kernel level-0. 4) Pilih faktor bersama yang memberikan penghematan literal maksimum: (|suku(Q)| - 1)(|lit(G)| - 1) - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Faktorkan F = ace + ade + bce + bde + c'e' (14 literal). Cari pembagi literal yang muncul &gt;= 2 kali: bagi dengan e -&gt; ac + ad + bc + bd (masih berfaktor!). Bagi hasil dengan a -&gt; c + d (cube-free! Jadi kernel K_1 = c + d dengan co-kernel e·a). Pembagian F oleh (c + d) memberi hasil bagi ae + be (yang berfaktor e(a + b)) dan sisa c'e'. Sehingga F terfaktor menjadi F = e(a + b)(c + d) + c'e' — hanya 7 literal (turun tepat 50% dari 14 literal)! Latihan: Tentukan seluruh kernel dan co-kernel dari G = abcd + abce + abf + g.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian aljabar di sini memperlakukan variabel dan komplemennya (misal a dan a') sebagai simbol terpisah, tidak menggunakan pembagian Boolean penuh (Boolean division).</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan biaya literal melampaui batas SOP dua-tingkat (Bab 10–12) dan melengkapi dekomposisi fungsional pada Subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pembagian aljabar dengan membiarkan literal yang sama muncul di pembagi G dan hasil bagi Q (misalnya menulis (a+b)(a+c) pada langkah aljabar murni tanpa aturan Boolean).</p>

  </details>

  <details>
  <summary><h3>D. Dekomposisi Fungsional Ashenhurst-Curtis (Disjoint &amp; Non-Disjoint)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan teori dekomposisi Ashenhurst (1957) dan Curtis (1962) untuk memecah fungsi F(X) menjadi komposisi berjenjang F(X) = H(g_1(X_B), ..., g_r(X_B), X_F).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks dekomposisi (chart) dan menentukan jumlah multiplikator kolom (column multiplicity) guna menguji keterpisahan suatu partisi variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi variabel X = X_B ∪ X_F menjadi himpunan terikat (bound set X_B) sebagai kolom dan himpunan bebas (free set X_F) sebagai baris tabel dekomposisi.</li>
    <li>Kriteria Ashenhurst: dekomposisi sederhana tak-beririsan F = H(g(X_B), X_F) eksis jika dan hanya jika jumlah pola kolom berbeda (column multiplicity μ) &lt;= 2.</li>
    <li>Perluasan Curtis: jika jumlah pola kolom berbeda μ memenuhi 2^(r-1) &lt; μ &lt;= 2^r, fungsi masih dapat didekomposisi memakai r fungsi perantara g_1, ..., g_r.</li>
    <li>Rujukan utama: Ashenhurst, R. L. (1957), Proc. Int. Symp. Theory of Switching; Curtis, H. A. (1962), A New Approach to the Design of Switching Circuits.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagan dekomposisi D(X_F | X_B) memiliki 2^|X_F| baris dan 2^|X_B| kolom; column multiplicity μ adalah banyaknya vektor kolom yang unik di dalam bagan tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih partisi (X_F | X_B). 2) Isi matriks D dengan nilai F(X_F, X_B) ∈ {0, 1}. 3) Hitung banyaknya kolom unik μ. 4) Jika μ &lt;= 2, cukup 1 fungsi g(X_B) (dekomposisi Ashenhurst); secara umum dibutuhkan r = ⌈log_2(μ)⌉ bit keluaran fungsi g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau fungsi 4-variabel F(A, B, C, D) = (A ⊕ B) · (C + D). Buat bagan dengan baris X_F = (A, B) dan kolom X_B = (C, D). Kolom CD=00 bernilai (0,0,0,0)^T; kolom CD=01, 10, 11 semuanya bernilai (0,1,1,0)^T! Hanya ada μ = 2 pola kolom berbeda! Artinya fungsi g(C, D) = C + D langsung terpisah dan F = H(g, A, B) = (A ⊕ B) · g. Latihan: Susun bagan dekomposisi untuk F(A, B, C, D) = Σm(0, 3, 5, 6, 9, 10, 12, 15) dengan X_B = (C, D) dan hitung nilai μ-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas dekomposisi fungsi terspesifikasi penuh; perluasan kompatibilitas kolom pada fungsi ber-don't-care dibahas di literatur sintesis FPGA.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik faktorisasi sintaktik (Subbab 13.C) dengan analisis semantik tabel kebenaran dan menjadi dasar analisis trade-off di Subbab 13.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar definisi baris dan kolom pada bagan dekomposisi sehingga menghitung jumlah baris unik alih-alih column multiplicity μ untuk himpunan X_B.</p>

  </details>

  <details>
  <summary><h3>E. Trade-off Luas Rangkaian versus Kedalaman Logika (Area-Delay Trade-off)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan implikasi arsitektural antara rangkaian dua-tingkat yang cepat namun boros fan-in dengan rangkaian multi-tingkat hasil faktorisasi yang hemat luas namun lebih dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedalaman logika (logic depth) dan estimasi luas (jumlah literal) serta menyeimbangkan keduanya untuk memenuhi target desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik dua-tingkat (SOP/POS): kedalaman logika minimum (2 tingkat gerbang), namun dapat membutuhkan fan-in sangat besar dan jumlah literal berlebih.</li>
    <li>Karakteristik multi-tingkat hasil faktorisasi/dekomposisi: mengurangi literal dan fan-in gerbang, namun menambah jumlah tingkat gerbang yang dilalui sinyal (critical path).</li>
    <li>Dekomposisi pohon (tree decomposition) pada gerbang ber-fan-in besar untuk menjaga batas maksimum fan-in fisik (misal 4-input AND menjadi pohon 2-input AND).</li>
    <li>Rujukan utama: Brayton, R. K., Rudell, R., Sangiovanni-Vincentelli, A., &amp; Wang, A. R. (1987), IEEE Trans. CAD, Vol. 6, No. 6; Brown &amp; Vranesic (2014), Subbab 4.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman logika (depth) D_L adalah jumlah maksimum gerbang pada lintasan dari masukan primer ke keluaran primer; faktor penghematan luas diukur dari ΔLiteral = L_2level - L_multilevel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah literal dan kedalaman logika untuk bentuk SOP dua-tingkat (depth = 2, jika fan-in tak terbatas) serta setelah dipecah ke gerbang maks 2-input (depth = ⌈log_2(fan_in_AND)⌉ + ⌈log_2(fan_in_OR)⌉). 2) Hitung hal yang sama untuk ekspresi berfaktor. 3) Bandingkan penghematan literal vs kenaikan depth.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan F_SOP = ace + ade + bce + bde + c'e' (dari Subbab 13.C) vs F_faktor = e(a + b)(c + d) + c'e'. Pada implementasi gerbang 2-masukan: F_SOP punya 14 literal, 4 gerbang AND 3-input (masing-masing butuh 2 tingkat 2-input AND -&gt; depth 2) serta 1 gerbang AND 2-input (depth 1), dan 1 gerbang OR 5-input (pohon 3 tingkat -&gt; total depth = 5 tingkat gerbang). Sebaliknya F_faktor hanya memakai 7 literal dengan pohon: (a+b) [depth 1], (c+d) [depth 1], e·(a+b) [depth 2], ·(c+d) [depth 3], + c'e' [depth 4]! F_faktor justru lebih hemat literal (7 vs 14) DAN lebih dangkal (depth 4 vs 5) jika dibatasi gerbang 2-input! Latihan: Hitung kedalaman gerbang 2-input untuk fungsi 8-variabel P = x_1x_2x_3x_4 + x_5x_6x_7x_8 dalam bentuk SOP vs faktorisasi berjenjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi di sini menggunakan model unit-delay (jumlah tingkat gerbang), bukan perhitungan waktu tunda RC transistor nyata (dibahas pada Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan optimasi multi-tingkat di Bab 13 dan memberi perspektif biaya sebelum mempelajari aljabar XOR pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bentuk dua-tingkat selalu lebih cepat daripada multi-tingkat tanpa memperhitungkan batasan fan-in fisik gerbang (misal gerbang AND 10-input mustahil dibuat satu tingkat di CMOS).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aljabar XOR, Bentuk Kanonik Reed-Muller, dan Fungsi Paritas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah struktur aljabar lapangan hingga GF(2) menggunakan operator XOR dan AND, ekspansi kanonik Reed-Muller (PPRM dan FPRM), pengenalan pola papan catur di K-Map, hingga aplikasi praktis pada paritas dan CRC.</p>

  <details>
  <summary><h3>A. Aksioma Aljabar Ring (GF(2)) untuk Operasi XOR (⊕) dan AND (·)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan perumusan alternatif aljabar penyaklaran sebagai medan Galois GF(2) (Ring Polinomial Boolean) di mana penjumlahan diganti dengan XOR (⊕).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanipulasi ekspresi XOR-AND menggunakan sifat aljabar GF(2) termasuk sifat eliminasi x ⊕ x = 0 dan komplemen x' = x ⊕ 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan sifat operator XOR (⊕): komutatif, asosiatif, identitas nol (x ⊕ 0 = x), dan invers penjumlahan diri sendiri (x ⊕ x = 0).</li>
    <li>Hubungan komplemen dan OR ke bentuk XOR-AND: x' = x ⊕ 1 dan x + y = x ⊕ y ⊕ xy.</li>
    <li>Hukum distributif tunggal: perkalian AND (·) terdistribusi atas penjumlahan XOR (⊕), yaitu x · (y ⊕ z) = (x · y) ⊕ (x · z), tetapi XOR TIDAK terdistribusi atas AND.</li>
    <li>Rujukan utama: Sasao, T. (1999), Switching Theory for Logic Synthesis, Kluwer, Bab 4; Brown &amp; Vranesic (2014), Subbab 2.9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur (B, ⊕, ·, 0, 1) membentuk lapangan hingga GF(2) (juga disebut aljabar Zhegalkin), di mana a ⊕ b ≡ (a + b) mod 2 dan a · b ≡ (a · b) mod 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan setiap x' menjadi (x ⊕ 1). 2) Substitusikan setiap operasi OR menggunakan A + B = A ⊕ B ⊕ A·B (atau untuk minterm yang saling lepas, A + B = A ⊕ B secara langsung!). 3) Kalikan keluar dengan sifat distributif x·(y ⊕ z) = xy ⊕ xz, lalu hapus setiap pasangan suku kembar memakai S ⊕ S = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ubah F = A'B + AB' + A'B' ke dalam bentuk aljabar GF(2). Karena ketiga minterm saling lepas (A'B · AB' = 0, dst.), OR dapat langsung diubah menjadi XOR: F = A'B ⊕ AB' ⊕ A'B'. Substitusi A' = A ⊕ 1 dan B' = B ⊕ 1: F = (A⊕1)B ⊕ A(B⊕1) ⊕ (A⊕1)(B⊕1) = (AB ⊕ B) ⊕ (AB ⊕ A) ⊕ (AB ⊕ A ⊕ B ⊕ 1). Gabung suku kembar (AB⊕AB⊕AB = AB, B⊕B = 0, A⊕A = 0): tersisa F = 1 ⊕ AB! (Verifikasi: A'B + AB' + A'B' adalah NAND = (AB)' = 1 ⊕ AB!). Latihan: Buktikan bahwa (x ⊕ y) ⊕ (y ⊕ z) = x ⊕ z dan sederhanakan (A ⊕ B)(A ⊕ 1) dalam GF(2).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada medan biner GF(2); perancangan aritmetika polinomial GF(2^m) untuk kriptografi lanjutan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi aksiomatik bagi bentuk kanonik Reed-Muller pada Subbab 14.B dan transformasi FPRM pada Subbab 14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat idempoten x ⊕ x = x (milik OR) ke operasi XOR yang sebenarnya menghasilkan 0 (x ⊕ x = 0).</p>

  </details>

  <details>
  <summary><h3>B. Bentuk Kanonik Positive Polarity Reed-Muller (PPRM / Algebraic Normal Form)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan representasi kanonik unik berbasis XOR yang hanya memuat variabel tak terkomplemen (polaritas positif) beserta konstanta 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk PPRM (Zhegalkin polynomial) yang unik dari sembarang tabel kebenaran atau daftar minterm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi PPRM: penjumlahan modulo-2 (⊕) dari himpunan suku AND yang hanya mengandung variabel positif (tanpa komplemen) dan suku konstanta a_0 ∈ {0, 1}.</li>
    <li>Keunikan kanonik: setiap fungsi Boolean n-variabel memiliki tepat satu ekspresi PPRM dengan 2^n koefisien biner a_i ∈ {0, 1}.</li>
    <li>Ekspansi Davio Positif (Positive Davio Expansion): F = F_{x'} ⊕ x · (F_x ⊕ F_{x'}), sebagai padanan ekspansi Shannon pada ranah XOR.</li>
    <li>Rujukan utama: Reed, I. S. (1954), IRE Trans. Info. Theory; Muller, D. E. (1954), IRE Trans. Electronic Computers; Sasao (1999), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk PPRM fungsi n-variabel adalah F(x_1, ..., x_n) = a_0 ⊕ ∑_{i} a_i x_i ⊕ ∑_{i&lt;j} a_{ij} x_i x_j ⊕ ... ⊕ a_{1..n} x_1...x_n (dengan ∑ bermakna XOR ⊕).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Metode 1 (Substitusi Minterm): Tulis F sebagai XOR dari seluruh minterm aktifnya (karena minterm saling lepas), ganti tiap x_i' dengan (x_i ⊕ 1), ekspansi, dan batalkan suku ganda. Metode 2 (Transformasi Kupu-kupu / Reed-Muller Transform): terapkan matriks T_n secara rekursif atau gunakan ekspansi Davio Positif F = F_{x'} ⊕ x·(F_x ⊕ F_{x'}) berturut-turut untuk tiap variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cari bentuk PPRM dari F(A, B, C) = Σm(1, 2, 4, 7) (fungsi jumlah Full Adder). Tulis sebagai XOR minterm: F = A'B'C ⊕ A'BC' ⊕ AB'C' ⊕ ABC. Ganti x' = x ⊕ 1: A'B'C = (A⊕1)(B⊕1)C = ABC ⊕ AC ⊕ BC ⊕ C; A'BC' = ABC ⊕ AB ⊕ BC ⊕ B; AB'C' = ABC ⊕ AB ⊕ AC ⊕ A; keempat adalah ABC. Jumlahkan (⊕) keempatnya: ABC muncul 4 kali (genap -&gt; 0!), AB muncul 2 kali (-&gt; 0), AC muncul 2 kali (-&gt; 0), BC muncul 2 kali (-&gt; 0). Tersisa F_PPRM = A ⊕ B ⊕ C! Latihan: Tentukan bentuk PPRM dari fungsi Carry Full Adder C_out(A, B, C) = Σm(3, 5, 6, 7).</p>

  <h4>Batas Cakupan</h4>
  <p>PPRM memaksa semua variabel berpolaritas positif, sehingga terkadang menghasilkan lebih banyak suku daripada bentuk Reed-Muller berpolaritas campuran (dibahas pada Subbab 14.C).</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan ekspansi Davio dari aksioma GF(2) (Subbab 14.A) dan menjadi titik awal optimasi polaritas di Subbab 14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan minterm yang tidak saling lepas (misal suku implikant prima yang tumpang-tindih) langsung dengan operator XOR tanpa mengonversi A + B = A ⊕ B ⊕ AB.</p>

  </details>

  <details>
  <summary><h3>C. Transformasi FPRM (Fixed Polarity Reed-Muller) dan Pencarian Polaritas Optimal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan generalisasi PPRM ke Fixed Polarity Reed-Muller (FPRM) di mana setiap variabel boleh dipilih tetap dalam polaritas positif (x_i) atau negatif (x_i') guna meminimalkan jumlah suku AND.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah bentuk FPRM yang mungkin serta menghitung ekspresi FPRM untuk vektor polaritas tertentu dan memilih yang paling ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep polaritas tetap: dalam satu ekspresi FPRM, variabel x_i konsisten muncul hanya sebagai x_i ATAU hanya sebagai x_i' (terdapat 2^n vektor polaritas berbeda).</li>
    <li>Ekspansi Davio Negatif (Negative Davio Expansion): F = F_x ⊕ x' · (F_x ⊕ F_{x'}), digunakan saat variabel x dipilih berpolaritas negatif.</li>
    <li>Metode konversi cepat antara vektor polaritas yang berjarak Hamming 1 untuk mencari FPRM bersuku paling sedikit.</li>
    <li>Rujukan utama: Sasao, T. (1999), Switching Theory for Logic Synthesis, Bab 4; Green, D. H. (1991), IEE Proc. E.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor polaritas p = (p_1, ..., p_n) ∈ {0, 1}^n menetapkan bahwa x_i digunakan sebagai literal positif jika p_i = 0, dan sebagai literal negatif x_i' jika p_i = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk tiap variabel x_i, pilih ekspansi Davio Positif (F = F_{x'} ⊕ x·(F_x ⊕ F_{x'})) jika p_i = 0, atau Davio Negatif (F = F_x ⊕ x'·(F_x ⊕ F_{x'})) jika p_i = 1. 2) Hitung jumlah suku AND non-nol pada hasil ekspansi. 3) Bandingkan antar vektor polaritas untuk memperoleh FPRM dengan suku paling sedikit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau F(A, B) = A'B' (hanya m_0). Pada PPRM (polaritas 00, positif semua): F = (A⊕1)(B⊕1) = 1 ⊕ A ⊕ B ⊕ AB (membutuhkan 4 suku!). Sekarang uji FPRM dengan polaritas 11 (A', B' negatif semua): F langsung tertulis sebagai satu suku tunggal A'B' (1 suku saja, menghemat 3 suku dan 3 gerbang XOR!). Uji juga polaritas 10 (A', B): F = A'(B⊕1) = A' ⊕ A'B (2 suku). Jelas polaritas (11) paling optimal. Latihan: Cari bentuk FPRM paling ringkas di antara 8 kemungkinan polaritas untuk F(A, B, C) = A'B'C' + A'BC'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelas ESOP (Exclusive-OR Sum-of-Products) yang lebih umum di mana x_i dan x_i' boleh muncul bersamaan dalam satu ekspresi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas PPRM Subbab 14.B dan mendasari perancangan logika berbasis sel MUX/XOR.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan x_i dan x_i' untuk variabel yang sama di dalam satu ekspresi FPRM (itu termasuk kelas ESOP, bukan FPRM).</p>

  </details>

  <details>
  <summary><h3>D. Pola Papan Catur pada K-Map dan Deteksi Fungsi Paritas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih intuisi visual untuk mengenali fungsi berunsur XOR/XNOR pada K-Map melalui pola diagonal atau papan catur yang gagal disederhanakan oleh grup AND-OR biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola diagonal dan papan catur pada K-Map 3 hingga 4 variabel serta menerjemahkannya menjadi ekspresi XOR ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola papan catur penuh (checkerboard): angka 1 hanya muncul di sel dengan paritas jumlah bit 1 ganjil (A ⊕ B ⊕ C ⊕ D) atau genap ((A ⊕ B ⊕ C ⊕ D)').</li>
    <li>Pola papan catur parsial (offset/berblok): dua atau empat sel diagonal yang dapat difaktorkan menjadi bentuk P · (X ⊕ Y) atau P · (X ⊕ Y)'.</li>
    <li>Mengapa K-Map SOP biasa gagal pada fungsi paritas: tidak ada dua sel 1 yang bertetangga sehingga menghasilkan 2^(n-1) suku beranggotakan n literal.</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Subbab 5.3; Mano &amp; Ciletti (2018), Subbab 3.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi paritas ganjil n-variabel bernilai 1 iff bobot Hamming w(x) ganjil, yaitu F_odd = x_1 ⊕ x_2 ⊕ ... ⊕ x_n; dalam bentuk SOP ia membutuhkan 2^(n-1) minterm tanpa satu pun pasangan berjarak Hamming 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati K-Map apakah terdapat sel 1 yang tersusun diagonal (tidak bertetangga ortogonal). 2) Periksa apakah pola diagonal tersebut konstan di seluruh baris/kolom tertentu (memberikan suku faktor AND P). 3) Identifikasi dua variabel yang berganti nilai berlawanan pada sel diagonal tersebut untuk ditulis sebagai (X ⊕ Y) atau (X ⊕ Y)'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: 1) Pola papan catur penuh: fungsi paritas ganjil 4-variabel P(A, B, C, D) = Σm(1, 2, 4, 7, 8, 11, 13, 14) mengisi 8 sel secara berselang-seling tanpa dua sel pun yang bertetangga ortogonal, sehingga langsung teridentifikasi sebagai A ⊕ B ⊕ C ⊕ D. 2) Pola papan catur parsial: G(A, B, C, D) = Σm(5, 6, 13, 14) hanya aktif pada B=1 dengan C=1, D=0 (m_6, m_14) dan C=0, D=1 (m_5, m_13). Seluruh sel berada pada blok B=1 dengan (C ⊕ D) = 1, sehingga diperoleh G = B · (C ⊕ D) (cukup 1 gerbang AND + 1 XOR alih-alih 2 AND 3-masukan + 1 OR). Latihan: Sederhanakan fungsi paritas genap H(A, B, C, D) = Σm(0, 3, 5, 6, 9, 10, 12, 15) ke dalam bentuk ekspresi XOR-XNOR (kunci: (A ⊕ B ⊕ C ⊕ D)').</p>

  <h4>Batas Cakupan</h4>
  <p>Deteksi pola papan catur difokuskan pada K-Map hingga 4 variabel; deteksi paritas pada dimensi tinggi menggunakan transformasi spektral atau Walsh tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keterbatasan K-Map SOP dari Bab 6 dengan efisiensi aljabar XOR (Subbab 14.A–C) dan aplikasi paritas (Subbab 14.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan ekspresi SOP 8-minterm untuk fungsi paritas 4-variabel tanpa mengenali pola papan caturnya, sehingga memboroskan 8 gerbang AND 4-input.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi Aljabar XOR: Pembangkit Paritas, CRC, dan Komparator Bit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mempraktikkan penerapan langsung fungsi XOR dan aljabar GF(2) pada blok logika berorientasi komunikasi data, deteksi kesalahan, dan aritmetika biner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pembangkit dan pemeriksa bit paritas, komparator kesamaan multi-bit, serta memahami pembagian polinomial GF(2) pada CRC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangkit bit paritas genap P_even = D_{n-1} ⊕ ... ⊕ D_0 dan pemeriksa kesalahan paritas E = P_even ⊕ D_{n-1} ⊕ ... ⊕ D_0.</li>
    <li>Komparator kesamaan n-bit: Eq(A, B) = ∏_{i=0}^{n-1} (A_i ⊕ B_i)' = (∑_{i=0}^{n-1} (A_i ⊕ B_i))'.</li>
    <li>Konsep dasar Cyclic Redundancy Check (CRC): data biner diperlakukan sebagai polinomial di GF(2)[x] dan sisa pembagian modulo-2 terhadap polinomial generator G(x) dihitung menggunakan jaringan XOR.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 3.7 &amp; 4.7; Wakerly (2006), Bab 2 &amp; 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial data M(x) = ∑ m_i x^i ∈ GF(2)[x]; bit CRC R(x) = (M(x) · x^r) mod G(x) menggunakan penjumlahan tanpa carry (XOR) sebagai pengganti pengurangan biner.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Paritas genap: hitung XOR seluruh bit data; jumlah bit 1 total (data + bit paritas) selalu genap. 2) Kesamaan bit: bandingkan tiap pasangan (A_i, B_i) dengan XNOR (A_i ⊕ B_i)', lalu gabung semua hasil dengan gerbang AND. 3) CRC: geser data sebanyak derajat r dari G(x), lakukan XOR dengan G(x) setiap kali bit terdepan bernilai 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung bit CRC 3-bit untuk data 4-bit M = 1101 dengan polinomial generator G(x) = x^3 + x + 1 (biner 1011, derajat r = 3). Tambah 3 nol di kanan: 1101000. Langkah pembagian XOR: (1) 1101 ^ 1011 = 0110, turunkan 0 -&gt; 1100; (2) 1100 ^ 1011 = 0111, turunkan 0 -&gt; 1110; (3) 1110 ^ 1011 = 0101, turunkan 0 -&gt; 1010; (4) 1010 ^ 1011 = 0001. Sisa 3-bit akhir adalah R = 001, sehingga kata kode terkirim adalah 1101001. Latihan: Verifikasi di sisi penerima dengan membagi 1101001 oleh 1011 secara XOR dan buktikan sisanya bernilai 000.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas dasar aljabar kombinasional XOR pada CRC; implementasi sekuensial berbasis Linear Feedback Shift Register (LFSR) dibahas di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan menyediakan blok pembangun aritmetika/komparator bagi komponen standar di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan peminjaman (borrow) layaknya pengurangan aritmetika biasa saat menghitung sisa pembagian CRC, alih-alih operasi XOR bit-per-bit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Fungsi Khusus: Unate, Monoton, Simetris, dan Threshold</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengklasifikasikan kelas-kelas fungsi Boolean khusus beserta sifat struktural uniknya yang memungkinkan pemangkasan ruang pencarian dan penyederhanaan langsung tanpa tabel penutup umum.</p>

  <details>
  <summary><h3>A. Fungsi Unate (Positif Unate, Negatif Unate, dan Binate) serta Sifat Minimal Uniknya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mendefinisikan sifat unateness berdasarkan polaritas kemunculan variabel dan membuktikan mengapa fungsi unate memiliki bentuk SOP minimal yang tunggal dan bebas redundansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu fungsi bersifat positif unate, negatif unate, atau binate terhadap setiap variabel masukannya serta menurunkan implikasi minimisasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi positif unate pada variabel x_i: F_{x_i'} &lt;= F_{x_i} (F tidak pernah turun dari 1 ke 0 saat x_i naik dari 0 ke 1).</li>
    <li>Definisi negatif unate pada variabel x_i: F_{x_i} &lt;= F_{x_i'} (F tidak pernah naik dari 0 ke 1 saat x_i naik dari 0 ke 1).</li>
    <li>Sifat emas fungsi unate: seluruh implikant prima (PI) suatu fungsi unate adalah esensial (EPI) sehingga hanya ada tepat satu ekspresi SOP minimal unik.</li>
    <li>Rujukan utama: Brayton et al. (1984), Logic Minimization Algorithms for VLSI Synthesis, Bab 2; Hachtel &amp; Somenzi (2006), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi F disebut unate apabila untuk setiap variabel x_i ∈ {x_1, ..., x_n}, F bersifat positif unate atau negatif unate terhadap x_i; jika F bukan keduanya terhadap minimal satu x_i, F disebut binate.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung kofaktor F_{x_i} dan F_{x_i'} untuk tiap variabel x_i. 2) Cek apakah (F_{x_i'} · F_{x_i}') = 0 (artinya F_{x_i'} &lt;= F_{x_i} -&gt; positif unate) atau (F_{x_i} · F_{x_i'}') = 0 (negatif unate). 3) Alternatif sintaktik: jika fungsi dapat ditulis dalam SOP tanpa ada variabel yang muncul dalam bentuk asli dan komplemen sekaligus, fungsi pasti unate.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji fungsi H(A, B, C) = A'B + A'C + BC. Variabel A hanya muncul sebagai A' (negatif unate), B hanya muncul sebagai B (positif unate), dan C hanya muncul sebagai C (positif unate). Maka H adalah fungsi unate! Implikant primanya adalah A'B (menutup m_2 secara unik), A'C (menutup m_1 secara unik), dan BC (menutup m_7 secara unik)—ketiganya EPI dan solusi SOP minimalnya tunggal. Sebaliknya pada F(A,B,C) = AB + A'C, A muncul sebagai A dan A' sehingga F binate terhadap A. Latihan: Tentukan status unate atau binate pada tiap variabel untuk G(A, B, C) = A'B' + BC' + AC.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas sifat unate untuk fungsi terspesifikasi penuh; perluasan definisi unate pada fungsi parsial ber-don't-care tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan mengapa fungsi unate menjadi kasus basis (termination leaf) pada algoritma tautologi Espresso di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu fungsi binate hanya karena satu ekspresi SOP tidak minimalnya kebetulan memuat x dan x' (misal x + x'y = x + y sebenarnya positif unate dalam x).</p>

  </details>

  <details>
  <summary><h3>B. Fungsi Monoton (Positive Boolean Functions) dan Realisasi Bebas-Inverter</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah subkelas khusus fungsi unate, yakni fungsi monoton naik (positif unate di semua variabel), yang dapat dibangun hanya memakai gerbang AND dan OR tanpa inverter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kemonotonan suatu tabel kebenaran dan menghitung batas pertumbuhan fungsi monoton (bilangan Dedekind).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi monoton: ∀u, v ∈ B^n, jika u &lt;= v (setiap bit u_i &lt;= v_i), maka F(u) &lt;= F(v).</li>
    <li>Ekuivalensi struktural: F monoton jika dan hanya jika F dapat direpresentasikan tanpa operator komplemen (hanya AND, OR, 0, dan 1).</li>
    <li>Enumerasi jumlah fungsi monoton n-variabel mengikuti bilangan Dedekind M(n): M(1)=3, M(2)=6, M(3)=20, M(4)=168.</li>
    <li>Rujukan utama: Crama, Y., &amp; Hammer, P. L. (2011), Boolean Functions: Theory, Algorithms, and Applications, Cambridge Univ. Press, Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan parsial vektor biner u &lt;= v berarti u_i &lt;= v_i untuk semua i = 1..n; himpunan vektor minimal dari ON(F) membentuk antichain yang berkorespondensi langsung dengan semua PI dari F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun tabel kebenaran berurutan naik menurut bobot Hamming. 2) Untuk setiap pasangan u &lt; v berjarak Hamming 1, pastikan F(u) = 1 memaksa F(v) = 1. 3) Jika ditemukan F(u) = 1 dan F(v) = 0 dengan u &lt; v, fungsi TIDAK monoton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji fungsi mayoritas 3-variabel F(A, B, C) = AB + BC + AC. Ekspresi ini hanya memuat literal positif tanpa komplemen, sehingga pasti monoton. Verifikasi pada kubus: F(0,1,1) = 1 dan semua vektor di atasnya seperti (1,1,1) juga bernilai 1. Bandingkan dengan fungsi F_2 = A + B': pada u = (0,0) bernilai 1, sedangkan pada v = (0,1) &gt; u bernilai 0, sehingga F_2 bukan fungsi monoton (melainkan negatif unate di B). Latihan: Daftarkan seluruh 6 fungsi monoton 2-variabel F(A, B) dan nyatakan masing-masing tanpa tanda komplemen.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas sirkuit monoton asimtotik (Razborov's theorem) untuk fungsi klik graf.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan spesialisasi dari fungsi unate Subbab 15.A dan menjadi landasan bagi fungsi threshold pada Subbab 15.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi yang memiliki satu suku negatif saja (misal A'B) masih monoton asalkan hasilnya cenderung naik; fungsi monoton wajib positif unate di SELURUH variabel.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi Simetris Penuh dan Parsial serta Notasi Bobot S_{a,b,...}(X)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan fungsi Boolean yang nilai keluarannya tidak berubah meskipun urutan variabel masukannya ditukar-tukar (invarian permutasi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi simetris dari tabel kebenaran, menuliskannya dalam notasi S_A(X), serta menggabungkan fungsi simetris secara aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi simetris penuh: nilai F(x_1, ..., x_n) hanya bergantung pada bobot Hamming w(x) = ∑ x_i, bukan pada posisi bitnya.</li>
    <li>Notasi kompak S_{a_1, a_2, ...}(x_1, ..., x_n): bernilai 1 jika dan hanya jika tepat a_1, a_2, ... variabel masukan bernilai 1.</li>
    <li>Aljabar himpunan indeks simetri: S_A + S_B = S_{A ∪ B}, S_A · S_B = S_{A ∩ B}, dan (S_A)' = S_{{0..n} - A}.</li>
    <li>Rujukan utama: Kohavi, Z., &amp; Jha, N. K. (2010), Switching and Finite Automata Theory (3rd ed.), Cambridge Univ. Press, Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi simetris S_A(x_1, ..., x_n) dengan A ⊆ {0, 1, ..., n} aktif iff ∑_{i=1}^n x_i ∈ A; terdapat tepat 2^(n+1) fungsi simetris penuh untuk n variabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan minterm fungsi menurut bobot Hamming w ∈ {0..n}. 2) Untuk tiap bobot w, periksa apakah seluruh C(n, w) minterm berbobot w semuanya bernilai 1 atau semuanya bernilai 0. 3) Jika seluruh tingkat bobot homogen, fungsi simetris penuh dengan himpunan indeks A = {w | semua minterm berbobot w bernilai 1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau F(A, B, C) = Σm(1, 2, 3, 4, 5, 6). Cek bobot Hamming: w=0 (m_0) -&gt; 0; w=1 (m_1, m_2, m_4) -&gt; semua 1; w=2 (m_3, m_5, m_6) -&gt; semua 1; w=3 (m_7) -&gt; 0. Karena homogen di tiap tingkat bobot, F adalah fungsi simetris S_{1,2}(A, B, C). Bentuk komplemennya adalah S_{0,3}(A, B, C) = A'B'C' + ABC, sehingga POS minimalnya langsung diperoleh: F = (A + B + C)(A' + B' + C'). Latihan: Nyatakan fungsi Sum dan Carry-out pada Full Adder 3-masukan menggunakan notasi fungsi simetris S_A(A, B, C).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada simetri positif standar; simetri terhadap variabel terkomplemen (mixed-polarity symmetry) hanya disinggung sebagai identifikasi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan sifat kelas paritas dari Bab 14 (S_{1,3,5,...}) dan menjadi kasus uji utama pembangkitan PI terburuk pada Subbab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suatu fungsi sudah simetris hanya karena jumlah mintermnya sama dengan C(n, w), tanpa mengecek apakah minterm tersebut benar-benar mengisi seluruh kombinasi pada bobot w yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi Self-Dual dan Fungsi Threshold (Linearly Separable Functions)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas dua kelas simetri dan geometri penting: fungsi self-dual (yang sama dengan bentuk dualnya) dan fungsi threshold (yang dapat dipisahkan secara linear oleh satu hyperplane).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji sifat self-duality suatu fungsi serta menentukan bobot dan nilai ambang (w_i, T) untuk fungsi threshold sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi self-dual: F^D = F, yang ekuivalen dengan F(x') = (F(x))' untuk setiap vektor masukan x (memaksa tepat separuh tabel kebenaran bernilai 1).</li>
    <li>Definisi fungsi threshold (linearly separable): F(x) = 1 iff ∑_{i=1}^n w_i x_i &gt;= T, dengan w_i bobot riil dan T nilai ambang.</li>
    <li>Teorema keterbatasan: setiap fungsi threshold pasti unate, tetapi tidak semua fungsi unate bersifat threshold (misal F = AB + CD).</li>
    <li>Rujukan utama: Muroga, S. (1971), Threshold Logic and Its Applications, Wiley; Kohavi &amp; Jha (2010), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang threshold dilambangkan [w_1, w_2, ..., w_n; T] dengan fungsi aktivasi langkah Heaviside: y = 1 jika ∑ w_i x_i &gt;= T, dan y = 0 jika ∑ w_i x_i &lt; T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji self-dual: untuk setiap pasangan minterm saling komplemen (m_i, m_{2^n - 1 - i}), pastikan F(m_i) ≠ F(m_{2^n - 1 - i}). 2) Uji threshold: susun sistem pertidaksamaan linear ∑ w_i x_i &gt;= T untuk semua x ∈ ON(F) dan ∑ w_i x_i &lt;= T - 1 untuk semua x ∈ OFF(F), lalu cek konsistensinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: 1) Fungsi mayoritas F(A, B, C) = AB + BC + AC bersifat self-dual karena F(m_0)=0, F(m_7)=1; F(m_1)=0, F(m_6)=1; F(m_2)=0, F(m_5)=1; F(m_3)=1, F(m_4)=0. Ia juga merupakan gerbang threshold [1, 1, 1; 2] karena A + B + C &gt;= 2 bernilai benar tepat saat minimal 2 masukan bernilai 1. 2) Buktikan G(A, B, C, D) = AB + CD (jelas unate dan monoton!) BUKAN fungsi threshold: syarat ON(1100) -&gt; w_1 + w_2 &gt;= T dan ON(0011) -&gt; w_3 + w_4 &gt;= T menghasilkan w_1+w_2+w_3+w_4 &gt;= 2T. Namun OFF(1010) -&gt; w_1 + w_3 &lt; T dan OFF(0101) -&gt; w_2 + w_4 &lt; T menghasilkan w_1+w_2+w_3+w_4 &lt; 2T—kontradiksi! Latihan: Tentukan vektor bobot dan ambang [w_1, w_2, w_3; T] untuk F(A, B, C) = A + BC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelatihan bobot jaringan saraf tiruan modern maupun implementasi rangkaian analog gerbang threshold CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep dualitas dari Bab 1 dengan sifat unate Subbab 15.A dalam satu kerangka klasifikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi monoton otomatis dapat diimplementasikan dengan satu gerbang threshold tunggal (terbantahkan oleh AB + CD).</p>

  </details>

  <details>
  <summary><h3>E. Strategi Identifikasi Cepat Kelas Khusus untuk Pemangkasan Ruang Optimasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum alur keputusan praktis bagi perancang logika dan perangkat lunak sintesis untuk mengenali sifat khusus fungsi sebelum menjalankan minimisasi umum yang mahal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa deteksi cepat (unate, monoton, simetris, paritas, self-dual) untuk memilih metode implementasi paling efisien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur triage pra-minimisasi: cek paritas/XOR (pola papan catur), cek unate (kofaktor atau polaritas tunggal), cek simetri bobot, dan cek self-dual.</li>
    <li>Keuntungan komputasional: jika terdeteksi unate, algoritma tidak perlu menjalankan tabel penutup Petrick karena semua PI dijamin esensial.</li>
    <li>Jika terdeteksi simetris atau paritas, perancangan langsung diarahkan ke jaringan XOR atau pohon penjumlah bobot daripada SOP dua-tingkat.</li>
    <li>Rujukan utama: Sasao (1999), Switching Theory for Logic Synthesis, Bab 2–4; Brayton et al. (1984), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks tanda tangan fungsi (functional signature) mencakup vektor bobot minterm |ON(F)|, vektor unateness tiap variabel U ∈ {+, -, B}^n, dan indeks simetri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung bobot Hamming minterm untuk deteksi simetri (O(2^n)). 2) Uji polaritas kofaktor per variabel untuk deteksi unate. 3) Cek pasangan komplemen m_i vs m_{2^n-1-i} untuk self-dual. 4) Rutekan ke: generator Reed-Muller (jika padat XOR), generator SOP langsung tanpa Petrick (jika unate), atau Espresso/QM umum (jika binate).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan fungsi 4-variabel F(A, B, C, D) = Σm(3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15). Hitung jumlah 1 per bobot Hamming: w=0 (0 buah), w=1 (0 buah), w=2 (m_3,5,6,9,10,12 -&gt; 6 dari 6 buah = semua 1!), w=3 (4 dari 4 buah = semua 1!), w=4 (1 dari 1 = 1). Langsung teridentifikasi sebagai fungsi simetris S_{2,3,4} sekaligus monoton dan threshold [1, 1, 1, 1; 2] ('minimal 2 bit bernilai 1') tanpa perlu menggambar K-Map atau menjalankan Quine-McCluskey! Latihan: Klasifikasikan fungsi F(A, B, C) = Σm(1, 2, 4, 7) ke dalam seluruh kelas khusus yang relevan (unate/binate, monoton, simetris, self-dual, threshold).</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik deteksi difokuskan pada fungsi berukuran kecil hingga menengah yang dapat dievaluasi vektor kebenaran atau kubusnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sekaligus menyatukan seluruh sifat aljabar Bab 1–14 sebelum membahas fenomena waktu nyata (hazard) pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan Quine-McCluskey dan Petrick pada fungsi simetris penuh atau paritas besar padahal sifat strukturalnya sudah memberikan solusi tertutup instan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis dan Eliminasi Hazard pada Rangkaian Kombinasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani aljabar Boolean statis dengan perilaku fisis dinamis akibat penundaan propagasi gerbang yang tak nol, mencakup analisis serta pencegahan hazard statis, hazard dinamis, dan batas function hazard.</p>

  <details>
  <summary><h3>A. Model Tunda Propagasi Gerbang dan Penyebab Fisik Hazard Statis-1 dan Statis-0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa dua ekspresi Boolean yang setara secara aljabar ideal dapat berperilaku berbeda saat transisi sinyal berlangsung karena perbedaan panjang lintasan tunda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan tunda propagasi unit pada gerbang logika serta membedakan glitch sesaat berupa hazard statis-1 dan hazard statis-0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan model aljabar ideal: asumsi x + x' = 1 dan x · x' = 0 berlaku statis, tetapi saat x berubah dari 1 ke 0 terdapat jeda tunda Δt pada inverter sehingga sesaat x = 0 dan x' = 0 (atau x = 1 dan x' = 1).</li>
    <li>Definisi hazard statis-1 (static-1 hazard): keluaran yang seharusnya tetap bernilai 1 mengalami denyut jatuh sesaat ke 0 (1 -&gt; 0 -&gt; 1) saat satu masukan berubah.</li>
    <li>Definisi hazard statis-0 (static-0 hazard): keluaran yang seharusnya tetap bernilai 0 mengalami denyut naik sesaat ke 1 (0 -&gt; 1 -&gt; 0) saat satu masukan berubah.</li>
    <li>Rujukan utama: Huffman, D. A. (1957), Journal of the ACM, Vol. 4, No. 1, pp. 47–62; Mano &amp; Ciletti (2018), Subbab 9.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk transisi masukan tunggal x_i : a -&gt; a' dengan variabel lain konstan sehingga F_awal = F_akhir = c ∈ {0, 1}, munculnya transien c' pada keluaran akibat beda tunda jalur sinyal disebut static-c hazard.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan kondisi stabil variabel lainnya. 2) Terapkan tunda propagasi δ &gt; 0 pada setiap gerbang (termasuk inverter). 3) Lacak gelombang perubahan nilai pada setiap simpul internal dari waktu t = 0, δ, 2δ, 3δ hingga mantap; catat jika keluaran menyimpang sementara dari nilai awal-akhirnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau rangkaian sederhana F = A + A' (secara statis selalu 1) dengan asumsi tunda inverter = 1 ns dan tunda gerbang OR = 1 ns. Pada t = 0, A = 1 sehingga masukan OR adalah (1, 0) dan F = 1. Pada t = 1 ns, A turun menjadi 0; seketika masukan atas OR menjadi 0, sedangkan keluaran inverter A' baru naik menjadi 1 pada t = 2 ns. Selama selang t = 1 ns hingga t = 2 ns, kedua masukan OR adalah (0, 0), sehingga keluaran OR jatuh menjadi 0 selama 1 ns (t = 2..3 ns) sebelum kembali ke 1—inilah static-1 hazard! Latihan: Lacak bentuk gelombang F = A · A' ketika A berubah dari 0 ke 1 dengan tunda inverter 2 ns dan tunda AND 1 ns untuk membuktikan terjadinya static-0 hazard.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis menggunakan model tunda terpusat (lumped gate delay); analisis integritas sinyal kabel dan crosstalk parasitik dibahas di Buku 06 dan Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan fenomena fisik yang mendasari teknik deteksi grafis pada Subbab 16.B dan 16.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan A + A' = 1 di atas kertas lalu mengabaikan efek tunda inverter ketika sinyal yang sama bercabang ke dua lintasan dengan jumlah gerbang berbeda (reconvergent fan-out).</p>

  </details>

  <details>
  <summary><h3>B. Deteksi dan Eliminasi Hazard Statis-1 pada Realisasi SOP via Konsensus K-Map</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan cara mendeteksi seluruh potensi hazard statis-1 secara langsung pada K-Map dan menutupnya dengan menambahkan Implikant Prima redundan berbasis teorema konsensus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi pasangan minterm 1 bertetangga yang tidak tercakup dalam satu grup bersama pada K-Map SOP dan menambahkan suku jembatan bebas-hazard.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan grafis K-Map: setiap pasangan sel bernilai 1 yang bertetangga (jarak Hamming 1) tetapi tidak berada dalam satu grup produk yang sama berpotensi menghasilkan hazard statis-1.</li>
    <li>Metode eliminasi SOP: tambahkan suku konsensus (implikant prima tambahan) yang melingkupi kedua sel bertetangga tersebut sekaligus, sehingga satu suku tetap aktif bernilai 1 selama transisi berlangsung.</li>
    <li>Paradoks optimasi: suku konsensus yang sebelumnya dibuang demi minimisasi gerbang (Bab 2 &amp; 6) justru wajib dimasukkan kembali apabila rangkaian harus bebas hazard.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 9.8; Roth &amp; Kinney (2014), Subbab 8.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi SOP bebas hazard statis-1 mensyaratkan bahwa untuk setiap dua minterm m_a, m_b ∈ ON(F) dengan dist(m_a, m_b) = 1, terdapat setidaknya satu suku produk P dalam ekspresi sehingga m_a ∈ P dan m_b ∈ P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan seluruh suku produk dari ekspresi SOP ke K-Map. 2) Periksa semua pasangan sel 1 yang bertetangga (horizontal, vertikal, atau melingkar tepi); tandai setiap pasangan yang belum pernah berada di dalam satu loop yang sama. 3) Tambahkan loop minimal baru untuk menjembatani setiap pasangan bertanda tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau ekspresi minimal MUX 2:1, F(A, B, C) = AB + A'C. Pada K-Map, AB mencakup (m_6=110, m_7=111) dan A'C mencakup (m_1=001, m_3=011). Perhatikan m_7(111) dan m_3(011) bertetangga (hanya A berubah), tetapi m_7 hanya di grup AB dan m_3 hanya di grup A'C! Saat B = 1, C = 1 dan A berubah 1 -&gt; 0, terjadi static-1 hazard. Untuk menghilangkannya, tambahkan suku jembatan (konsensus dari AB dan A'C) yaitu BC (melingkupi m_3 dan m_7 sekaligus): F_bebas_hazard = AB + A'C + BC. Latihan: Temukan potensi hazard statis-1 pada F(A, B, C, D) = A'B'C' + A'BD + BCD' dan tuliskan persamaan SOP bebas-hazardnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Penambahan suku konsensus pada SOP dua-tingkat hanya menjamin bebas hazard untuk perubahan SATU variabel masukan pada satu waktu (Single-Input Change / SIC).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan sisi lain dari teorema konsensus Bab 2 dan berpasangan langsung dengan Subbab 16.C untuk bentuk POS.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penambahan suku konsensus hanya perlu dilakukan untuk satu pasangan sel yang paling sering berubah tanpa memeriksa seluruh pasangan sel 1 bertetangga pada K-Map.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi dan Eliminasi Hazard Statis-0 pada Realisasi POS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan prinsip dual dari Subbab 16.B: bagaimana mendeteksi hazard statis-0 pada rangkaian Product-of-Sums (POS) dan menghilangkannya melalui pengelompokan nol pada K-Map.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan pasangan sel bernilai 0 bertetangga yang terpisah grupnya pada bentuk POS dan menambahkan suku jumlah jembatan untuk mencegah hazard statis-0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada rangkaian dua-tingkat OR-AND (POS), hazard statis-1 mustahil terjadi pada perubahan input tunggal, namun hazard statis-0 dapat terjadi jika dua sel 0 bertetangga tidak dicakup suku jumlah yang sama.</li>
    <li>Prosedur eliminasi POS: gambar loop 0 pada K-Map, temukan pasangan sel 0 bertetangga yang terpisah, dan tambahkan suku jumlah konsensus penutup keduanya.</li>
    <li>Perluasan ke realisasi NAND-NAND (ekivalen dengan SOP, berisiko static-1 hazard) dan NOR-NOR (ekivalen dengan POS, berisiko static-0 hazard).</li>
    <li>Rujukan utama: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.), Subbab 8.3; Wakerly (2006), Subbab 4.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi POS bebas hazard statis-0 mensyaratkan bahwa untuk setiap dua maxterm M_a, M_b ∈ OFF(F) dengan dist(M_a, M_b) = 1, terdapat setidaknya satu suku jumlah S dalam ekspresi sehingga M_a ∈ S' dan M_b ∈ S'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan setiap suku jumlah S_k dari bentuk POS sebagai grup sel 0 pada K-Map (atau petakan F' dalam bentuk SOP). 2) Identifikasi setiap pasangan sel 0 bertetangga yang tidak terhubung dalam satu grup 0 yang sama. 3) Tambahkan grup 0 baru yang menjembatani keduanya, lalu konversi menjadi suku jumlah tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau bentuk POS minimal dari contoh sebelumnya: F(A, B, C) = (A + B)(A' + C). Komplemennya F' = A'B' + AC' (mencakup m_0, m_2 oleh A'B' dan m_4, m_5 oleh AC'). Perhatikan sel 0 pada m_0(000) dan m_4(100) bertetangga! Saat B = 0, C = 0 dan A berubah 0 -&gt; 1, (A + B) berubah 0 -&gt; 1 lebih cepat daripada (A' + C) yang berubah 1 -&gt; 0, memicu pulsa sesaat 1 (static-0 hazard). Tambahkan grup jembatan (m_0, m_4) pada F' yaitu B'C', yang dalam bentuk POS menjadi suku jumlah (B + C). Hasil bebas hazard: F_POS_aman = (A + B)(A' + C)(B + C). Latihan: Periksa dan hilangkan hazard statis-0 pada F(A, B, C, D) = (A + B + C')(A' + D)(B' + C + D').</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas realisasi dua-tingkat OR-AND dan NOR-NOR pada transisi masukan tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 16.B dan menjadi syarat awal sebelum menganalisis hazard dinamis multi-tingkat di Subbab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku produk (AND) untuk mencoba memperbaiki hazard statis-0 pada gerbang POS, alih-alih menambahkan suku jumlah (OR) yang mengunci keluaran gerbang AND akhir ke 0.</p>

  </details>

  <details>
  <summary><h3>D. Hazard Dinamis pada Rangkaian Multi-Tingkat dan Kondisi Bebas Hazard</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji fenomena hazard dinamis (osilasi 0 -&gt; 1 -&gt; 0 -&gt; 1 atau 1 -&gt; 0 -&gt; 1 -&gt; 0) yang hanya muncul pada jaringan logika berjenjang tiga tingkat atau lebih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat kemunculan hazard dinamis dari hazard statis serta merancang transformasi multi-tingkat yang menjaga sifat bebas-hazard.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi hazard dinamis: keluaran seharusnya berubah tepat satu kali (0 -&gt; 1 atau 1 -&gt; 0), namun berosilasi minimal tiga kali sebelum mantap akibat perbedaan tunda tiga lintasan paralel atau lebih.</li>
    <li>Teorema fundamental: rangkaian dua-tingkat (AND-OR atau OR-AND) yang tidak memiliki literal komplementer (x dan x') di dalam satu gerbang yang sama TIDAK PERNAH memiliki hazard dinamis.</li>
    <li>Cara menghilangkan hazard dinamis: pastikan rangkaian bebas dari semua hazard statis pada sub-jaringannya dan hindari faktorisasi yang memecah jalur sinyal tunggal menjadi tiga cabang dengan kedalaman berbeda.</li>
    <li>Rujukan utama: Unger, S. H. (1969), Asynchronous Sequential Switching Circuits, Wiley; Kohavi &amp; Jha (2010), Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hazard dinamis terjadi pada transisi x_i : a -&gt; a' dengan F(awal) ≠ F(akhir) apabila lintasan sinyal menghasilkan urutan transisi &gt;= 3 perubahan (misal 0 -&gt; 1 -&gt; 0 -&gt; 1) untuk satu perubahan input tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan tidak ada suku redundan berbentuk x · x' atau x + x' yang muncul akibat pemfaktoran keliru. 2) Untuk rangkaian multi-tingkat, ekspansikan ke bentuk SOP dua-tingkat ekuivalen (tanpa memakai komplemen x · x' = 0 saat ekspansi aljabar—disebut Eichelberger's ternary simulation / algebraic expansion) guna melihat apakah seluruh pasangan 1 bertetangga tertutup oleh satu kubus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau rangkaian 3-tingkat F = (A · B + A' · C) · A (secara statis sama dengan AB). Misalkan B = 1, C = 1, dan A berubah 1 -&gt; 0: sub-rangkaian dalam (AB + A'C) memiliki static-1 hazard (1 -&gt; 0 -&gt; 1). Ketika sinyal A yang masuk ke gerbang AND terakhir turun (1 -&gt; 0) lebih lambat daripada kembalinya pulsa hazard dari dalam, keluaran akhir F dapat bertransisi 1 -&gt; 0 -&gt; 1 -&gt; 0 (hazard dinamis!). Jika (AB + A'C) dibuat bebas hazard statis menjadi (AB + A'C + BC) dan gerbang AND luar dihilangkan dengan menyederhanakan ke bentuk 2-tingkat AB, hazard dinamis hilang total. Latihan: Jelaskan mengapa rangkaian 2-tingkat SOP bebas dari hazard dinamis meskipun masih berpotensi memiliki hazard statis-1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi aljabar bernilai-tiga (ternary simulation Eichelberger) secara penuh untuk rangkaian sekuensial asinkron (dibahas di Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan faktorisasi multi-tingkat Bab 13 dengan risiko keandalan dinamis serta mempersiapkan pemahaman batas fundamental pada Subbab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktorisasi aljabar Bab 13 secara agresif pada jalur sinyal asinkron tanpa mengecek apakah faktorisasi tersebut memecah jembatan bebas-hazard.</p>

  </details>

  <details>
  <summary><h3>E. Function Hazard pada Transisi Multi-Bit dan Batas Eliminasi Logika</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan logic hazard (yang dapat dihilangkan dengan menambah gerbang redundan) dari function hazard (yang melekat pada fungsi Boolean itu sendiri ketika dua atau lebih masukan berubah serentak).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keberadaan function hazard pada transisi multi-bit dan memahami mengapa solusinya memerlukan sinkronisasi clock atau pengkodean Gray, bukan penambahan gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi function hazard: terjadi saat &gt;= 2 variabel masukan berubah bersamaan (Multiple-Input Change / MIC) sehingga lintasan sementara melintasi minterm perantara dengan nilai fungsi berlawanan.</li>
    <li>Mustahilnya eliminasi dengan gerbang kombinasional: tidak ada penataan gerbang kombinasional mana pun yang dapat menjamin bebas glitch jika dua sinyal datang dengan skew acak melewati sel berlawanan.</li>
    <li>Mitigasi arsitektural: membatasi transisi masukan agar selalu berjarak Hamming 1 (Gray code) atau menangkap keluaran setelah waktu stabil menggunakan register sinkron (flip-flop).</li>
    <li>Rujukan utama: Eichelberger, E. B. (1965), IBM Journal of Research and Development, Vol. 9, No. 2, pp. 90–99; Wakerly (2006), Subbab 4.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi F memiliki static function hazard antara dua vektor input u dan v (dengan dist(u, v) &gt;= 2 dan F(u) = F(v)) apabila terdapat vektor perantara w dalam subkubus span(u, v) yang memenuhi F(w) ≠ F(u).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan subkubus terkecil yang memuat vektor awal u dan vektor akhir v. 2) Periksa seluruh minterm di dalam subkubus tersebut. 3) Jika F(u) = F(v) = c namun ada minimal satu sel w di dalam subkubus dengan F(w) = c', maka fungsi tersebut mutlak memiliki function hazard pada transisi u -&gt; v.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau transisi multi-bit dari (0, 1) ke (1, 0) pada gerbang OR 2-masukan F(A, B) = A + B, di mana F(0, 1) = 1 dan F(1, 0) = 1. Subkubus span((0,1), (1,0)) memuat seluruh 4 sel {(0,0), (0,1), (1,0), (1,1)}. Karena di dalamnya terdapat sel (0, 0) dengan F(0, 0) = 0 ≠ 1, maka gerbang OR 2-input sekalipun memiliki static-1 function hazard apabila A naik dan B turun bersamaan namun A terlambat sedikit sehingga keduanya sempat bernilai (0, 0)! Latihan: Periksa apakah fungsi MUX F(S, A, B) = S'A + SB memiliki function hazard ketika S dan A berubah bersamaan dari (0, 1, 1) ke (1, 0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi sinkronisasi register dan analisis clock skew dibahas tuntas pada Buku 03 dan Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menjelaskan mengapa rangkaian kombinasional standar (Bab 17) pada sistem nyata selalu disinkronkan oleh clock.</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha menghilangkan function hazard dengan menambahkan suku konsensus pada K-Map, padahal penyebabnya adalah transisi multi-bit melewati sel bernilai berlawanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Komponen Kombinasional Standar sebagai Aplikasi Penyederhanaan Logika</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana seluruh teknik penyederhanaan Boolean—K-Map, don't care, faktorisasi, aljabar XOR, dan ekspansi Shannon—bermuara pada perancangan blok kombinasional standar yang menjadi komponen dasar sistem digital.</p>

  <details>
  <summary><h3>A. Half Adder, Full Adder, dan Optimasi Carry-Lookahead (Propagate/Generate)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah perancangan penjumlah biner dari persamaan aljabar dasar hingga transformasi faktorisasi untuk mempercepat perambatan carry.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan optimal Half Adder dan Full Adder serta memformulasikan sinyal Carry Generate (G_i) dan Carry Propagate (P_i) untuk Carry-Lookahead Adder (CLA).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Half Adder: S = A ⊕ B, C = A · B; Full Adder: S = A ⊕ B ⊕ C_in, C_out = AB + BC_in + AC_in = AB + C_in(A ⊕ B).</li>
    <li>Keterbatasan Ripple-Carry Adder (RCA): penundaan berbanding lurus O(n) akibat ketergantungan berantai C_{i+1} terhadap C_i.</li>
    <li>Faktorisasi Carry-Lookahead: definisikan G_i = A_i · B_i dan P_i = A_i ⊕ B_i (atau A_i + B_i), lalu ekspansikan C_1, C_2, C_3, C_4 secara langsung ke bentuk dua-tingkat SOP.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 4.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tingkat bit ke-i: Carry Generate G_i = A_i B_i (menghasilkan carry tanpa peduli C_i); Carry Propagate P_i = A_i ⊕ B_i (meneruskan C_i ke C_{i+1}); sehingga C_{i+1} = G_i + P_i C_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan C_{i+1} = G_i + P_i C_i secara rekursif: C_1 = G_0 + P_0 C_0; C_2 = G_1 + P_1 G_0 + P_1 P_0 C_0; C_3 = G_2 + P_2 G_1 + P_2 P_1 G_0 + P_2 P_1 P_0 C_0; C_4 = G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0 + P_3 P_2 P_1 P_0 C_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung hasil penjumlahan dan seluruh sinyal P_i, G_i, C_i pada CLA 4-bit untuk A = 1011_2 (11), B = 0111_2 (7), dan C_0 = 0. Bit 0: A_0=1, B_0=1 -&gt; G_0=1, P_0=0 -&gt; C_1 = 1 + 0 = 1. Bit 1: A_1=1, B_1=1 -&gt; G_1=1, P_1=0 -&gt; C_2 = 1 + 0 = 1. Bit 2: A_2=0, B_2=1 -&gt; G_2=0, P_2=1 -&gt; C_3 = 0 + 1·1 = 1. Bit 3: A_3=1, B_3=0 -&gt; G_3=0, P_3=1 -&gt; C_4 = 0 + 1·1 = 1. Bit hasil Sum (S_i = P_i ⊕ C_i): S_0 = 0⊕0=0, S_1 = 0⊕1=1, S_2 = 1⊕1=0, S_3 = 1⊕1=0, C_4=1 -&gt; 10010_2 = 18. Latihan: Turunkan persamaan dua-tingkat untuk C_4 dan hitung jumlah literal serta kedalaman gerbangnya dibandingkan RCA 4-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjumlah paralel-prefiks lanjutan seperti Kogge-Stone atau Brent-Kung (dibahas pada arsitektur VLSI Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik aljabar XOR (Bab 14) dan faktorisasi/trade-off depth (Bab 13) pada blok aritmetika inti.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bentuk C_out = AB + BC_in + AC_in dan AB + C_in(A ⊕ B) memiliki biaya gerbang yang sama; bentuk kedua memungkinkan sinyal (A ⊕ B) dipakai ulang untuk menghitung S sekaligus C_out.</p>

  </details>

  <details>
  <summary><h3>B. Dekoder (2-to-4, 3-to-8), Demultiplexer, dan Ekspansi Bertingkat dengan Enable</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan dekoder biner sebagai generator seluruh minterm secara fisik serta cara membentuk dekoder berukuran besar melalui pohon dekoder kecil bersinyal Enable.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dekoder n-to-2^n menggunakan gerbang AND/NAND, mengimplementasikan fungsi Boolean sembarang dengan dekoder + OR, dan menyusun dekoder bertingkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekoder n-to-2^n aktif-HIGH menghasilkan seluruh 2^n minterm m_0..m_{2^n-1} secara paralel; versi aktif-LOW (NAND) menghasilkan komplemen minterm.</li>
    <li>Fungsi Enable (E): mengubah dekoder 2-to-4 menjadi Demultiplexer 1-to-4 dengan memperlakukan pin E sebagai jalur data masukan.</li>
    <li>Konstruksi hierarkis: membangun dekoder 4-to-16 memakai empat dekoder 2-to-4 (atau dua 3-to-8) ditambah satu dekoder pemilih Enable.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 4.9; Brown &amp; Vranesic (2014), Subbab 6.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekoder n-to-2^n dengan Enable E memenuhi persamaan keluaran Y_i = E · m_i (aktif-HIGH) atau Y_i' = (E · m_i)' (aktif-LOW) untuk i = 0..2^n - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk realisasi F = Σm(S) memakai dekoder aktif-HIGH, hubungkan semua pin Y_i dengan i ∈ S ke satu gerbang OR (atau jika dekoder aktif-LOW, hubungkan pin Y_i' dengan i ∈ S ke satu gerbang NAND, sesuai teorema De Morgan!). 2) Jika |ON(F)| &gt; 2^(n-1), lebih hemat menggabung minterm OFF(F) memakai gerbang NOR (untuk dekoder aktif-HIGH).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Implementasikan Full Adder S(A, B, C) = Σm(1, 2, 4, 7) dan C_out(A, B, C) = Σm(3, 5, 6, 7) menggunakan satu dekoder 3-to-8 aktif-LOW (seperti 74LS138) dan dua gerbang NAND. Karena pin keluaran 74LS138 menghasilkan m_i', gerbang NAND pada pin (Y_1', Y_2', Y_4', Y_7') menghitung (m_1' · m_2' · m_4' · m_7')' = m_1 + m_2 + m_4 + m_7 = S. Demikian pula NAND pada (Y_3', Y_5', Y_6', Y_7') menghasilkan C_out. Latihan: Rancang dekoder 4-to-16 aktif-HIGH hanya menggunakan lima buah dekoder 2-to-4 ber-Enable aktif-HIGH.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas dekoder biner standar; dekoder penampil 7-segmen sudah dibahas pada studi kasus Subbab 8.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan bentuk kanonik SOP Bab 4 secara langsung ke implementasi perangkat keras terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang gerbang OR biasa pada keluaran dekoder aktif-LOW (NAND), yang justru menghasilkan fungsi komplemen dari yang diinginkan (atau hampir selalu bernilai 1).</p>

  </details>

  <details>
  <summary><h3>C. Enkoder Biner dan Priority Encoder (4-to-2 dan 8-to-3) Menggunakan Don't Care</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perancangan enkoder konvensional beserta kelemahannya ketika dua input aktif bersamaan, lalu menyelesaikannya melalui Priority Encoder berbasis kondisi don't care.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel kebenaran ber-don't-care untuk Priority Encoder 4-to-2 dan menurunkan persamaan minimal keluaran serta sinyal Valid (V).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan enkoder biner polos (2^n-to-n): mengasumsikan tepat satu bit input aktif (one-hot); jika dua input aktif bersamaan, keluaran menjadi rusak.</li>
    <li>Priority Encoder: menetapkan prioritas tetap (misalnya I_3 tertinggi hingga I_0 terendah) sehingga setiap baris tabel kebenaran diringkas dengan notasi don't care 'X' pada bit berprioritas lebih rendah.</li>
    <li>Sinyal Valid (V): bernilai 1 jika minimal satu masukan aktif, untuk membedakan kondisi input I_0 = 1 dari kondisi semua input = 0.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 4.10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Priority Encoder 4-to-2 (I_3 &gt; I_2 &gt; I_1 &gt; I_0), keluaran (Y_1, Y_0, V) dikodekan: 0000 -&gt; XX0; 0001 -&gt; 001; 001X -&gt; 011; 01XX -&gt; 101; 1XXX -&gt; 111.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun tabel kebenaran ringkas dengan tanda X pada bit input berprioritas di bawah bit 1 tertinggi. 2) Ekspansikan baris ber-X ke K-Map 4-variabel (16 sel) untuk masing-masing Y_1, Y_0, dan V (perlakukan baris 0000 pada Y_1, Y_0 sebagai don't care karena V = 0!). 3) Tarik persamaan SOP minimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dari tabel Priority Encoder 4-to-2: baris 1XXX mencakup 8 minterm (m_8..m_{15}) -&gt; Y_1=1, Y_0=1. Baris 01XX mencakup 4 minterm (m_4..m_7) -&gt; Y_1=1, Y_0=0. Baris 001X mencakup 2 minterm (m_2, m_3) -&gt; Y_1=0, Y_0=1. Baris 0001 (m_1) -&gt; Y_1=0, Y_0=0. Baris 0000 (m_0) -&gt; don't care untuk Y_1, Y_0, dan V = 0. Dari K-Map diperoleh: V = I_3 + I_2 + I_1 + I_0; Y_1 = I_3 + I_2; dan Y_0 = I_3 + I_2' I_1. Latihan: Periksa nilai keluaran (Y_1, Y_0, V) ketika masukan adalah (I_3, I_2, I_1, I_0) = (0, 1, 1, 0) dan buktikan bahwa bit I_1 diabaikan sesuai prioritas.</p>

  <h4>Batas Cakupan</h4>
  <p>Enkoder prioritas berjenjang (cascading 8-to-3 seperti 74148 dengan sinyal GS dan EO) hanya disinggung sebagai perluasan latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi langsung dari teknik ringkasan kondisi don't care pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan sinyal Valid (V) sehingga sistem hilir tidak dapat membedakan apakah masukan yang aktif adalah I_0 = 1 atau tidak ada masukan yang aktif sama sekali (0000).</p>

  </details>

  <details>
  <summary><h3>D. Multiplexer (MUX) 2:1, 4:1, 8:1 dan Komparator Magnitudo 4-Bit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perancangan internal Multiplexer berbasis gerbang AND-OR serta penurunan logika komparator magnitudo (A &gt; B, A = B, A &lt; B) dengan prinsip faktorisasi terstruktur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang komparator magnitudo multi-bit dari persamaan kesamaan bit XNOR dan menyusun pohon MUX untuk ekspansi lebar masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dasar MUX 2^k:1: Y = ∑_{i=0}^{2^k-1} D_i · m_i(S_{k-1}, ..., S_0).</li>
    <li>Komparator magnitudo 4-bit A = (A_3 A_2 A_1 A_0) vs B = (B_3 B_2 B_1 B_0): definisikan sinyal kesamaan per bit x_i = (A_i ⊕ B_i)' = A_i B_i + A_i' B_i'.</li>
    <li>Persamaan berfaktor komparator: (A = B) = x_3 x_2 x_1 x_0; (A &gt; B) = A_3 B_3' + x_3 A_2 B_2' + x_3 x_2 A_1 B_1' + x_3 x_2 x_1 A_0 B_0'.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 4.8 &amp; 4.11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal kesamaan bit ke-i didefinisikan x_i = (A_i ⊕ B_i)'; komparator penuh 4-bit memiliki 3 keluaran saling lepas: G (A &gt; B), E (A = B), dan L (A &lt; B) dengan G + E + L = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung x_i = (A_i ⊕ B_i)' untuk setiap bit i = n-1..0. 2) Evaluasi kesamaan: E = ∏ x_i. 3) Evaluasi lebih besar dari MSB ke LSB: G = ∑_{i=0}^{n-1} (∏_{j=i+1}^{n-1} x_j) · A_i · B_i'. 4) Keluaran lebih kecil cukup dihitung dengan L = (G + E)' atau simetris dengan mengganti A_i B_i' menjadi A_i' B_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan A = 1010_2 (10) dan B = 1001_2 (9) menggunakan persamaan komparator 4-bit. Bit 3: A_3=1, B_3=1 -&gt; x_3 = 1, A_3 B_3' = 0. Bit 2: A_2=0, B_2=0 -&gt; x_2 = 1, A_2 B_2' = 0. Bit 1: A_1=1, B_1=0 -&gt; x_1 = 0, A_1 B_1' = 1. Bit 0: A_0=0, B_0=1 -&gt; x_0 = 0. Evaluasi: E = 1·1·0·0 = 0; G = 0 + 1·0 + 1·1·1 + 1·1·0·0 = 1; L = 0. Hasil: A &gt; B! Latihan: Rancang MUX 8:1 hanya memakai dua buah MUX 4:1 dan satu buah MUX 2:1, lalu tunjukkan jalur kabel ketiga pin pemilihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komparator paralel berkecepatan tinggi berbasis struktur Carry-Lookahead untuk lebar 32/64-bit.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemanfaatan MUX berbasis ekspansi Shannon (Subbab 13.B) dan komparator paritas (Subbab 14.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyusun tabel kebenaran langsung untuk komparator 4-bit (8 variabel = 256 baris) alih-alih memanfaatkan keteraturan struktur bit dari MSB ke LSB.</p>

  </details>

  <details>
  <summary><h3>E. Barrel Shifter dan Unit Logika Aritmetika (ALU) Kombinasional Dasar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memadukan komponen penjumlah, multiplexer, dan gerbang logika ke dalam arsitektur Barrel Shifter logaritmik dan ALU kombinasional 4-fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang Barrel Shifter n-bit berbasis tahapan MUX 2:1 berjenjang (log_2 n tingkat) serta merancang satu irisan bit (bit-slice) ALU sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Barrel Shifter logaritmik n-bit: menggeser data sejauh k ∈ {0..n-1} bit dalam satu siklus kombinasional memakai log_2(n) tingkat MUX 2:1 (geser 1, 2, 4, ... bit).</li>
    <li>Arsitektur bit-slice ALU 1-bit: memadukan unit aritmetika (Full Adder dengan pemilih input B, B', 0, 1) dan unit logika (AND, OR, XOR, NOT) melalui MUX keluaran.</li>
    <li>Penggunaan komplemen-2 untuk operasi pengurangan A - B = A + B' + 1 menggunakan satu Full Adder yang sama.</li>
    <li>Rujukan utama: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.), Bab 5; Harris &amp; Harris (2013), Digital Design and Computer Architecture, Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Barrel Shifter 4-bit geser-kiri logis dengan kendali S = (S_1, S_0): tingkat-0 menggeser 2^0 = 1 bit jika S_0 = 1; tingkat-1 menggeser 2^1 = 2 bit jika S_1 = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk Barrel Shifter 2^m-bit dengan jumlah geser S = ∑_{k=0}^{m-1} S_k 2^k: pada tingkat k, tiap bit ke-j menerima keluaran MUX 2:1 antara bit j (jika S_k=0) dan bit j - 2^k (jika S_k=1, diisi 0 bila indeks &lt; 0). 2) Untuk ALU 1-bit dengan selektor (M, S_1, S_0): M memilih mode Logika vs Aritmetika, sedangkan S_1, S_0 memanipulasi masukan B_in ∈ {B, B', 0, 1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Lacak data D = 1011 pada Barrel Shifter geser-kiri logis 4-bit saat kendali geser S = (S_1, S_0) = 11_2 (geser 3 bit). Tingkat 0 (S_0 = 1, geser kiri 1 bit, isi 0 di kanan): D = 1011 menjadi T = 0110. Tingkat 1 (S_1 = 1, geser kiri 2 bit, isi 00 di kanan): T = 0110 menjadi Y = 1000! Verifikasi: menggeser kiri 1011 sejauh 3 bit memang menghasilkan 1000 hanya dalam 2 tingkat MUX 2:1 (8 buah MUX 2:1 total, bukan 4 buah MUX 4:1 ber-16 jalur). Latihan: Rancang tabel kendali 2-bit (S_1, S_0) untuk blok pengolah masukan B_in pada ALU agar mendukung A + B, A + B' + 1 (kurang), A + 1 (inkremen), dan A - 1 (dekremen).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas ALU dan Barrel Shifter murni kombinasional; unit pipa (pipeline), flag overflow register, dan kontrol CPU dibahas pada Buku 03 dan Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak aplikasi seluruh teknik minimisasi dan komposisi logika kombinasional sebelum memasuki verifikasi ekuivalensi di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat Barrel Shifter n-bit memakai n buah MUX n:1 satu tingkat yang menyebabkan fan-in raksasa dan pengkabelan kuadratik O(n^2), alih-alih tahapan logaritmik O(n log n).</p>

  </details>

  <details>
  <summary><h3>F. Konverter Kode Biner ke Kode Gray dan BCD Adder Kombinasional</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan dua rangkaian kombinasional terapan lainnya yang memanfaatkan sifat aljabar XOR dan koreksi aritmetika berbasis K-Map.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rangkaian konversi biner-ke-Gray dan Gray-ke-biner menggunakan gerbang XOR serta merancang penjumlah BCD 1-digit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi biner B_{n-1}..B_0 ke Gray G_{n-1}..G_0: G_{n-1} = B_{n-1}, dan G_i = B_{i+1} ⊕ B_i untuk i &lt; n - 1.</li>
    <li>Konversi balik Gray ke biner: B_{n-1} = G_{n-1}, dan B_i = B_{i+1} ⊕ G_i secara berjenjang.</li>
    <li>BCD Adder 1-digit: menjumlahkan dua digit BCD dengan adder biner 4-bit, lalu menambahkan koreksi +6 (0110) apabila hasil &gt; 9 atau terjadi carry-out.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 4.6 &amp; 4.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal deteksi koreksi BCD Adder K = C_out + Z_3·Z_2 + Z_3·Z_1 (bernilai 1 saat jumlah biner 5-bit Z &gt;= 10, yaitu 10..19).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Biner-&gt;Gray: hubungkan tiap pasang bit berdekatan ke gerbang XOR paralel (depth 1). 2) BCD Adder: jumlahkan A + B + C_in di Adder-1 -&gt; (C_out, Z_3..Z_0); hitung K = C_out + Z_3·Z_2 + Z_3·Z_1; tambahkan (0, K, K, 0) ke Z_3..Z_0 di Adder-2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jumlahkan dua digit BCD A = 0111 (7) dan B = 0101 (5) dengan C_in = 0. Adder-1 menghasilkan Z = 1100 (12) dan C_out = 0. Evaluasi sinyal koreksi: K = 0 + (1·1) + (1·0) = 1. Karena K = 1, Adder-2 menambahkan 0110 (6) ke 1100 (12): 1100 + 0110 = 10010_2, menghasilkan Carry BCD = 1 dan digit BCD = 0010 (2) -&gt; terbaca 12 desimal! Latihan: Konversikan kata biner 10110 ke kode Gray dan verifikasi dengan mengonversi balik hasilnya ke biner.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi kode Gray ke biner secara paralel-prefiks untuk lebar bus &gt;= 32 bit.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konverter BCD ke Excess-3 pada Subbab 8.D serta penerapan aljabar XOR Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kondisi koreksi Z_3 = 1 saja pada BCD Adder sehingga angka 8 (1000) dan 9 (1001) ikut terkoreksi +6 padahal masih merupakan digit BCD valid.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Verifikasi Ekuivalensi Logika dan Pengujian Fungsi Boolean</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup keseluruhan buku dengan membahas teknik memverifikasi secara matematis bahwa hasil penyederhanaan (SOP, POS, berfaktor, atau Reed-Muller) 100% setara dengan spesifikasi aslinya, mulai dari metode klasik hingga pengenalan ROBDD dan SAT miter.</p>

  <details>
  <summary><h3>A. Verifikasi Ekuivalensi via Tabel Kebenaran, Bentuk Kanonik, dan Manipulasi Aljabar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan metode dasar membuktikan F_spesifikasi ≡ F_minimisasi melalui perbandingan bentuk kanonik unik atau reduksi aljabar dua arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan atau menyangkal kesetaraan dua ekspresi Boolean menggunakan ekspansi kanonik minterm, tabel kebenaran, dan manipulasi postulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tabel kebenaran lengkap (exhaustive simulation): mengecek F_1(x) == F_2(x) untuk seluruh 2^n vektor masukan (akurat mutlak namun terbatas hingga n &lt;= 15).</li>
    <li>Uji kesamaan bentuk kanonik: mengekspansi F_1 dan F_2 menjadi daftar indeks minterm (atau PPRM) karena bentuk kanonik bersifat unik.</li>
    <li>Metode penyangkalan (counterexample): cukup menemukan satu vektor x_0 di mana F_1(x_0) ≠ F_2(x_0) untuk membuktikan ketidakekuivalenan.</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Subbab 2.5; Hachtel &amp; Somenzi (2006), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua fungsi terspesifikasi penuh F_1 dan F_2 ekuivalen (F_1 ≡ F_2) iff F_1 ⊕ F_2 ≡ 0 (atau XNOR F_1 ⊙ F_2 ≡ 1 tautologi) pada seluruh B^n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk ekspresi &lt;= 5 variabel: ekspansikan setiap suku produk F_1 dan F_2 ke dalam minterm kanonik dengan menyisipkan (v + v') untuk setiap variabel yang hilang, lalu bandingkan kedua himpunan indeks Σm(...). 2) Alternatif cepat: susun dua K-Map lalu periksa apakah posisi sel 1-nya identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Buktikan apakah F_1 = A'C + BC' + AB' ekuivalen dengan F_2 = A'B + B'C + AC'. Ekspansi F_1: A'C(B+B') = m_1 + m_3; BC'(A+A') = m_2 + m_6; AB'(C+C') = m_4 + m_5 -&gt; F_1 = Σm(1, 2, 3, 4, 5, 6). Ekspansi F_2: A'B(C+C') = m_2 + m_3; B'C(A+A') = m_1 + m_5; AC'(B+B') = m_4 + m_6 -&gt; F_2 = Σm(1, 2, 3, 4, 5, 6). Keduanya memiliki himpunan minterm identik sehingga terbukti F_1 ≡ F_2! Latihan: Uji apakah G_1 = (A + B')(B + C')(C + A') ekuivalen dengan G_2 = A'B'C' + ABC dengan mengubah keduanya ke daftar minterm.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode eksplisit minterm dan tabel kebenaran mengalami ledakan memori O(2^n) sehingga tidak dapat dipakai pada rangkaian bervariabel puluhan ke atas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung sifat bentuk kanonik dari Bab 4 dan memotivasi struktur data kanonik ringkas ROBDD pada Subbab 18.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji ekuivalensi hanya dengan beberapa sampel vektor acak (simulasi parsial) lalu mengklaim kedua rangkaian terbukti setara 100%.</p>

  </details>

  <details>
  <summary><h3>B. Pengenalan Binary Decision Diagram (BDD) dan Ordered Reduced BDD (ROBDD)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan struktur graf berarah tak-bersiklus berbasis ekspansi Shannon yang bersifat kanonik namun jauh lebih ringkas daripada tabel kebenaran untuk banyak fungsi praktis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun Reduced Ordered Binary Decision Diagram (ROBDD) dari suatu ekspresi Boolean pada urutan variabel tertentu melalui dua aturan reduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon Keputusan Biner (Binary Decision Tree): tiap simpul non-terminal mewakili variabel x_i dengan cabang putus-putus (low, x_i=0) menuju F_{x_i'} dan cabang penuh (high, x_i=1) menuju F_{x_i}.</li>
    <li>Syarat Ordered (OBDD): seluruh lintasan dari akar ke daun (terminal 0 dan 1) wajib mengunjungi variabel dalam urutan tetap yang sama.</li>
    <li>Dua aturan reduksi Bryant (ROBDD): (1) Merge Isomorphic Subgraphs (gabung dua simpul berlabel sama yang anak low dan high-nya identik); (2) Eliminate Redundant Nodes (hapus simpul jika cabang low dan high menuju ke simpul yang sama).</li>
    <li>Rujukan utama: Bryant, R. E. (1986), IEEE Trans. Computers, Vol. C-35, No. 8, pp. 677–691; Hachtel &amp; Somenzi (2006), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk urutan variabel π = (x_1 &lt; x_2 &lt; ... &lt; x_n) yang tetap, ROBDD suatu fungsi Boolean adalah graf kanonik UNIK: F_1 ≡ F_2 iff ROBDD_π(F_1) isomorfik (identik penunjuk akarnya) dengan ROBDD_π(F_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan urutan variabel π. 2) Bangun pohon ekspansi Shannon dari akar x_1 hingga daun {0, 1}. 3) Dari bawah ke atas (bottom-up), hapus simpul yang low(v) == high(v), lalu gabungkan simpul bervariabel sama yang memiliki pasangan (low(v), high(v)) identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bangun ROBDD untuk F(A, B, C) = AB + C dengan urutan A &lt; B &lt; C. Pada A = 0, F_{A'} = C (langsung ke simpul C yang low-&gt;0, high-&gt;1). Pada A = 1, F_A = B + C: untuk B = 0, nilainya C (simpul C yang sama!); untuk B = 1, nilainya langsung terminal 1 (karena 1 + C = 1). Hasil ROBDD hanya memiliki 3 simpul internal (akar A, simpul B, simpul C bersama) dan 2 terminal (0, 1), jauh lebih ringkas dari 7 simpul pohon penuh! Latihan: Bangun ROBDD untuk fungsi F = (A ⊕ B) · C dengan urutan A &lt; B &lt; C, lalu bandingkan jumlah simpulnya untuk fungsi AB + CD pada urutan A &lt; B &lt; C &lt; D vs urutan A &lt; C &lt; B &lt; D.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma heuristik pengurutan variabel dinamis (dynamic sifting) maupun fungsi pengali biner yang ukuran ROBDD-nya tetap eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan ekspansi Shannon Subbab 13.A ke struktur graf kanonik untuk equivalence checking otomatis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan urutan variabel yang berbeda saat membandingkan dua ROBDD, atau lupa membuang simpul redundan ketika anak kiri dan anak kanannya sama.</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi Rangkaian Miter dan Pendekatan SAT untuk Equivalence Checking</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan metode standar industri Combinational Equivalence Checking (CEC) menggunakan rangkaian miter dan pemecah Boolean Satisfiability (SAT) tanpa memerlukan bentuk kanonik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rangkaian miter dari dua implementasi logika dan memahami bagaimana transformasi Tseitin mengubahnya menjadi bentuk Conjunctive Normal Form (CNF) bagi SAT solver.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi Miter: hubungkan masukan primer yang sama ke kedua rangkaian F_1 dan F_2, lalu gabungkan kedua keluarannya ke gerbang XOR tunggal (M = F_1 ⊕ F_2; untuk multi-keluaran, OR-kan seluruh XOR per keluaran).</li>
    <li>Makna keputusan SAT: jika M = 1 TIDAK DAPAT dipenuhi (UNSATISFIABLE / UNSAT), maka F_1 dan F_2 terbukti 100% ekuivalen; jika SAT, penugasan variabelnya langsung menjadi counterexample bug!</li>
    <li>Transformasi Tseitin: mengubah setiap gerbang internal menjadi klausa CNF berbiaya linear terhadap jumlah gerbang tanpa ledakan eksponensial.</li>
    <li>Rujukan utama: Kuehlmann, A., &amp; Krohm, F. (1997), DAC Proc.; Tseitin, G. S. (1968), On the Complexity of Derivation in Propositional Calculus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian Miter M(X) = ⋁_{k=1}^m (F_{1,k}(X) ⊕ F_{2,k}(X)); F_1 ≡ F_2 iff rumus CNF dari (M(X) = 1) bersifat UNSAT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sambungkan vektor input X yang identik ke F_1 dan F_2. 2) Tambahkan gerbang XOR pada keluaran F_1 dan F_2 untuk membentuk M. 3) Terapkan Tseitin encoding tiap gerbang (misal y = a · b menjadi klausa (a' + b' + y)(a + y')(b + y')) ditambah klausa unit (M). 4) Jalankan SAT solver (DPLL/CDCL) pada CNF gabungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Terapkan Tseitin encoding pada rangkaian Miter kecil untuk menguji F_1 = A · B dan F_2 = (A' + B')'. Definisikan: x_1 = A' -&gt; (A + x_1)(A' + x_1'); x_2 = B' -&gt; (B + x_2)(B' + x_2'); x_3 = x_1 + x_2 -&gt; (x_1' + x_3)(x_2' + x_3)(x_1 + x_2 + x_3'); F_2 = x_3' -&gt; (x_3 + F_2)(x_3' + F_2'); F_1 = A · B -&gt; (A' + B' + F_1)(A + F_1')(B + F_1'); dan M = F_1 ⊕ F_2 -&gt; (F_1 + F_2 + M')(F_1' + F_2' + M')(F_1 + F_2' + M)(F_1' + F_2 + M) serta klausa unit (M). Ketika SAT solver menguji M = 1, ia menemukan kontradiksi mutlak (UNSAT) sehingga F_1 ≡ F_2 terbukti! Latihan: Tuliskan klausa Tseitin untuk gerbang y = (a ⊕ b) dan gunakan untuk menguji F_1 = A ⊕ B vs F_2 = A'B + AB'.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan algoritma internal CDCL (Conflict-Driven Clause Learning) tingkat lanjut dan equivalence checking rangkaian sekuensial dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan batasan skalabilitas Subbab 18.A dan melengkapi ROBDD Subbab 18.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran F_1 dan F_2 ke gerbang XNOR lalu mencari UNSAT; jika memakai XNOR, kondisi UNSAT pada (XNOR = 0) adalah buktinya, sedangkan pada XOR kondisinya adalah (XOR = 1) bersifat UNSAT.</p>

  </details>

  <details>
  <summary><h3>D. Pengujian Fungsi Terspesifikasi Parsial dan Verifikasi Implikant Prima</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan cara menguji kebenaran dan keoptimalan hasil penyederhanaan ketika fungsi memiliki kondisi don't care serta cara mengaudit apakah suatu ekspresi SOP benar-benar prima dan irredun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi solusi fungsi ber-don't-care terhadap himpunan ON-set dan OFF-set serta melakukan uji tautologi keprimalan dan keredundanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kebenaran fungsi parsial (ON, OFF, DC): implementasi F_imp sah jika dan hanya jika ON ⊆ F_imp (tidak ada 1 terlewat) DAN F_imp ∩ OFF = ∅ (tidak ada 0 yang bocor).</li>
    <li>Penggunaan Care-Set C = ON ∪ OFF dalam Miter parsial: M_parsial = (F_imp ⊕ F_spec) · C = 0, sehingga perbedaan pada DC-set diabaikan.</li>
    <li>Uji keprimalan satu kubus c: menghapus salah satu literal dari c harus beririsan dengan OFF-set; uji keredundanan c: apakah c ⊆ (F_imp - {c}) ∪ DC.</li>
    <li>Rujukan utama: Brayton et al. (1984), Bab 2–3; Hachtel &amp; Somenzi (2006), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Implementasi F_imp valid terhadap spesifikasi (ON, OFF, DC) iff (ON · F_imp') ≡ 0 dan (OFF · F_imp) ≡ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun ekspresi Care-Set C = (DC_set)'. 2) Cek dua syarat independen: (a) Setiap minterm ON-set harus dievaluasi = 1 oleh F_imp; (b) Setiap minterm OFF-set harus dievaluasi = 0 oleh F_imp. 3) Untuk mengaudit sebuah suku P_k ∈ F_imp, uji apakah menghapus 1 literal dari P_k masih menghasilkan 0 di seluruh OFF-set (jika ya, P_k belum prima!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Spesifikasi BCD &gt;= 5 (Bab 8) memiliki ON = {5..9}, OFF = {0..4}, DC = {10..15}. Diberikan kandidat solusi F_imp = A + BC + BD. Uji 1 (ON): untuk 5(0101)-&gt;BD=1, 6(0110)-&gt;BC=1, 7(0111)-&gt;BC=1, 8(1000)-&gt;A=1, 9(1001)-&gt;A=1 (semua ON=1!). Uji 2 (OFF): untuk 0..4, A=0 dan paling banyak satu dari B,C,D bernilai 1? Cek 4(0100): B=1, C=0, D=0 -&gt; F_imp=0; 3(0011): B=0 -&gt; F_imp=0 (semua OFF=0!). Uji keprimalan suku BC: jika B dihapus menjadi C, pada m_2(0010 ∈ OFF) nilainya 1 (bocor ke OFF!); jika C dihapus menjadi B, pada m_4(0100 ∈ OFF) nilainya 1 (bocor!). Maka BC terbukti Implikant Prima sejati. Latihan: Audit ekspresi F_uji = A + A'BC + A'BD + A'B'D untuk mendeteksi kebocoran OFF-set atau suku non-prima pada spesifikasi BCD &gt;= 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas verifikasi fungsional logika kombinasional; pembangkitan pola uji cacat fisik (stuck-at fault ATPG) dibahas pada pengujian IC lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah inkonsistensi SOP vs POS pada daerah don't care yang diangkat pada Subbab 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji ekuivalensi F_imp ⊕ F_SOP ≡ 0 tanpa mengalikan Care-Set C, sehingga solusi POS yang sah namun berbeda nilai di sel DC dianggap salah.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan Menuju Gerbang Fisik CMOS dan Deskripsi Perangkat Keras (HDL)</h3></summary>

  <p><strong>Catatan:</strong> Subbab penutup ini menautkan seluruh persamaan Boolean optimal yang telah diverifikasi dengan langkah implementasi nyata di tingkat transistor CMOS (Buku 02), desain sekuensial RTL (Buku 03), dan bahasa HDL (Buku 04).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan persamaan Boolean bebas-hazard hasil minimisasi menjadi struktur jaringan pull-up/pull-down CMOS konseptual maupun ekspresi dataflow HDL tanpa mencampur cakupan buku lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian alamiah gerbang pembalik (NAND, NOR, AOI, OAI) dengan bentuk POS/SOP pada teknologi CMOS statis.</li>
    <li>Pentingnya memberikan persamaan Boolean yang sudah terfaktor dan bebas-redundansi sebagai referensi sebelum sintesis logika otomatis.</li>
    <li>Peta jalan estafet ke Buku 02 (implementasi transistor CMOS), Buku 03 (FSM &amp; RTL dengan elemen memori), Buku 04 (coding Verilog/VHDL), dan Buku 05 (sintesis &amp; technology mapping).</li>
    <li>Rujukan utama: Mano &amp; Ciletti (2018), Digital Design (6th ed.), Bab 3–4; Brown &amp; Vranesic (2014), Bab 2–4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi dataflow HDL merupakan translasi langsung persamaan Boolean (misal `assign F = (A &amp; B) | (~A &amp; C);`), sedangkan pemetaan ke sel standar (standard cell library) dan transistor merupakan tahap hilir berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan ekspresi akhir telah lolos uji ekuivalensi (Subbab 18.A–D) dan syarat bebas-hazard jika bekerja pada jalur asinkron (Bab 16). 2) Konversikan bentuk SOP/POS ke gerbang pembalik (NAND/NOR) bila target membutuhkan keluarga gerbang tunggal (Bab 3). 3) Dokumentasikan asumsi don't care dan polaritas aktif sebelum menyerahkan spesifikasi ke perancang RTL atau fisik CMOS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan persamaan terverifikasi bebas-hazard F = AB + A'C + BC (dari Bab 16). Sebelum diimplementasikan ke gerbang fisik CMOS statis, persamaan dapat diubah menjadi bentuk NAND-NAND dua tingkat: F = ((AB)' · (A'C)' · (BC)')' (3 gerbang NAND 2-input + 1 gerbang NAND 3-input) atau diekspresikan dalam satu baris persamaan dataflow siap uji. Penutupan ini memastikan seluruh properti aljabar Boolean dari Bab 1 hingga Bab 18 terjaga utuh menuju tahap implementasi perangkat keras. Latihan: Ubah fungsi mayoritas 3-variabel F = AB + BC + AC ke dalam bentuk persamaan NAND-NAND murni dan bentuk NOR-NOR murni sebagai persiapan implementasi fisik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran transistor (W/L sizing), penundaan RC, sintaks testbench HDL lengkap, maupun algoritma technology mapping (dibahas masing-masing di Buku 02, 04, dan 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan rangkaian 18 bab Buku 01 dan menjadi pintu gerbang langsung menuju Buku 02 (Gerbang Logika CMOS) dan Buku 03 (FSM &amp; Desain RTL).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan penyederhanaan gerbang fisik di level HDL tanpa memahami bahwa alat sintesis dapat menghapus suku redundan bebas-hazard kecuali diberi atribut proteksi.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Ashenhurst, R. L. (1957). "The Decomposition of Switching Functions." Proceedings of an International Symposium on the Theory of Switching, Harvard University Press, pp. 74–116.</li>
  <li>Bartee, T. C. (1961). "Computer Design of Multiple-Output Logical Networks." IRE Transactions on Electronic Computers, Vol. EC-10, No. 1, pp. 21–30.</li>
  <li>Brayton, R. K., &amp; McMullen, C. T. (1982). "The Decomposition and Factorization of Boolean Expressions." Proceedings of the IEEE International Symposium on Circuits and Systems (ISCAS), pp. 49–54.</li>
  <li>Brayton, R. K., Hachtel, G. D., McMullen, C. T., &amp; Sangiovanni-Vincentelli, A. L. (1984). Logic Minimization Algorithms for VLSI Synthesis. Kluwer Academic Publishers. ISBN 978-0-89838-164-1.</li>
  <li>Brayton, R. K., Rudell, R., Sangiovanni-Vincentelli, A., &amp; Wang, A. R. (1987). "MIS: A Multiple-Level Logic Optimization System." IEEE Transactions on Computer-Aided Design, Vol. 6, No. 6, pp. 1062–1081.</li>
  <li>Brown, S. D., &amp; Vranesic, Z. G. (2014). Fundamentals of Digital Logic with Verilog Design (3rd ed.). McGraw-Hill Education. ISBN 978-0-07-338054-4.</li>
  <li>Bryant, R. E. (1986). "Graph-Based Algorithms for Boolean Function Manipulation." IEEE Transactions on Computers, Vol. C-35, No. 8, pp. 677–691.</li>
  <li>Chandra, A. K., &amp; Markowsky, G. (1978). "On the Number of Prime Implicants." Discrete Mathematics, Vol. 24, No. 1, pp. 7–11.</li>
  <li>Crama, Y., &amp; Hammer, P. L. (2011). Boolean Functions: Theory, Algorithms, and Applications. Cambridge University Press. ISBN 978-0-521-84751-3.</li>
  <li>Curtis, H. A. (1962). A New Approach to the Design of Switching Circuits. D. Van Nostrand Company.</li>
  <li>Eichelberger, E. B. (1965). "Hazard Detection in Combinational and Sequential Switching Circuits." IBM Journal of Research and Development, Vol. 9, No. 2, pp. 90–99.</li>
  <li>Fletcher, W. I. (1980). An Engineering Approach to Digital Design. Prentice-Hall. ISBN 978-0-13-277699-8.</li>
  <li>Green, D. H. (1991). "Families of Reed-Muller Canonical Forms." International Journal of Electronics, Vol. 70, No. 2, pp. 259–280.</li>
  <li>Hachtel, G. D., &amp; Somenzi, F. (2006). Logic Synthesis and Verification Algorithms. Springer. ISBN 978-0-387-31004-6.</li>
  <li>Harris, D. M., &amp; Harris, S. L. (2013). Digital Design and Computer Architecture (2nd ed.). Morgan Kaufmann. ISBN 978-0-12-394424-5.</li>
  <li>Huffman, D. A. (1957). "The Design and Use of Hazard-Free Switching Networks." Journal of the ACM, Vol. 4, No. 1, pp. 47–62.</li>
  <li>Huntington, E. V. (1904). "Sets of Independent Postulates for the Algebra of Logic." Transactions of the American Mathematical Society, Vol. 5, No. 3, pp. 288–309.</li>
  <li>IEEE Std 91/91a-1991. IEEE Standard Graphic Symbols for Logic Functions. Institute of Electrical and Electronics Engineers.</li>
  <li>Karnaugh, M. (1953). "The Map Method for Synthesis of Combinational Logic Circuits." Transactions of the AIEE, Part I, Vol. 72, No. 5, pp. 593–598.</li>
  <li>Katz, R. H., &amp; Borriello, G. (2005). Contemporary Logic Design (2nd ed.). Pearson Prentice Hall. ISBN 978-0-201-30857-0.</li>
  <li>Kohavi, Z., &amp; Jha, N. K. (2010). Switching and Finite Automata Theory (3rd ed.). Cambridge University Press. ISBN 978-0-521-85748-2.</li>
  <li>Kuehlmann, A., &amp; Krohm, F. (1997). "Equivalence Checking Using Cuts and Heaps." Proceedings of the 34th Design Automation Conference (DAC), pp. 263–268.</li>
  <li>Mano, M. M., &amp; Ciletti, M. D. (2018). Digital Design: With an Introduction to the Verilog HDL, VHDL, and SystemVerilog (6th ed.). Pearson Education. ISBN 978-0-13-454989-7.</li>
  <li>McCluskey, E. J. Jr. (1956). "Minimization of Boolean Functions." Bell System Technical Journal, Vol. 35, No. 6, pp. 1417–1444.</li>
  <li>McCluskey, E. J., &amp; Schorr, H. (1962). "Essential Multiple-Output Prime Implicants." Proceedings of the Symposium on Mathematical Theory of Automata, Polytechnic Press, pp. 437–457.</li>
  <li>Muller, D. E. (1954). "Application of Boolean Algebra to Switching Circuit Design and to Error Detection." IRE Transactions on Electronic Computers, Vol. EC-3, No. 3, pp. 6–12.</li>
  <li>Muroga, S. (1971). Threshold Logic and Its Applications. Wiley-Interscience. ISBN 978-0-471-62530-8.</li>
  <li>Petrick, S. R. (1956). "A Direct Determination of the Irredundant Forms of a Boolean Function from the Set of Prime Implicants." Technical Report AFCRC-TR-56-110, Air Force Cambridge Research Center.</li>
  <li>Post, E. L. (1941). "The Two-Valued Iterative Systems of Mathematical Logic." Annals of Mathematics Studies, No. 5, Princeton University Press.</li>
  <li>Quine, W. V. (1952). "The Problem of Simplifying Truth Functions." The American Mathematical Monthly, Vol. 59, No. 8, pp. 521–531. DOI: 10.1080/00029890.1952.11988183.</li>
  <li>Reed, I. S. (1954). "A Class of Multiple-Error-Correcting Codes and the Decoding Scheme." Transactions of the IRE Professional Group on Information Theory, Vol. 4, pp. 38–49.</li>
  <li>Roth, C. H. Jr., &amp; Kinney, L. L. (2014). Fundamentals of Logic Design (7th ed.). Cengage Learning. ISBN 978-1-133-62847-7.</li>
  <li>Rudell, R. (1986). Espresso-IIC: Logic Minimization Program Manual (Berkeley OCTTOOLS). University of California, Berkeley.</li>
  <li>Rudell, R. (1989). Logic Synthesis for VLSI Design. Ph.D. Dissertation, University of California, Berkeley.</li>
  <li>Rudell, R., &amp; Sangiovanni-Vincentelli, A. (1987). "Multiple-Valued Minimization for PLA Optimization." IEEE Transactions on Computer-Aided Design, Vol. 6, No. 5, pp. 727–750.</li>
  <li>Sasao, T. (1999). Switching Theory for Logic Synthesis. Kluwer Academic Publishers. ISBN 978-0-7923-8456-4.</li>
  <li>Shannon, C. E. (1938). "A Symbolic Analysis of Relay and Switching Circuits." Transactions of the AIEE, Vol. 57, No. 12, pp. 713–723.</li>
  <li>Shannon, C. E. (1949). "The Synthesis of Two-Terminal Switching Circuits." Bell System Technical Journal, Vol. 28, No. 1, pp. 59–98.</li>
  <li>Tseitin, G. S. (1968). "On the Complexity of Derivation in Propositional Calculus." Studies in Constructive Mathematics and Mathematical Logic, Part II, pp. 115–125.</li>
  <li>Unger, S. H. (1969). Asynchronous Sequential Switching Circuits. Wiley-Interscience. ISBN 978-0-471-89632-6.</li>
  <li>Wakerly, J. F. (2006). Digital Design: Principles and Practices (4th ed.). Prentice-Hall. ISBN 978-0-13-186389-7.</li>
</ul>
