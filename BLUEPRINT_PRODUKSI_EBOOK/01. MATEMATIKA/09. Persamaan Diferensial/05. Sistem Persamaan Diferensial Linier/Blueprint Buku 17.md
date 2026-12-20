<h1>Formulasi Matriks dan Fungsi Fundamental Sistem Linier</h1>
<p>Cetak biru ini merancang buku <strong>Formulasi Matriks dan Fungsi Fundamental Sistem Linier</strong> (Buku 17, Rumpun 05 Sistem Persamaan Diferensial Linier) yang berfokus pada konversi sistem PDB orde satu ke bentuk matriks, struktur ruang solusi, matriks fundamental, rumus Abel–Liouville, eksponensial matriks dasar, penyelesaian MNA, sistem berkoefisien berubah, serta pemodelan terapan.</p>
<h2>Daftar Bab Buku 17</h2>
<ol>
<li>Bab 1: Gagasan sistem linier</li>
<li>Bab 2: Bentuk matriks sistem</li>
<li>Bab 3: Sistem homogen dan syarat awal</li>
<li>Bab 4: Ruang solusi sistem</li>
<li>Bab 5: Matriks fundamental</li>
<li>Bab 6: Membangun matriks fundamental</li>
<li>Bab 7: Determinan matriks fundamental</li>
<li>Bab 8: Rumus solusi masalah nilai awal</li>
<li>Bab 9: Sistem dengan koefisien berubah</li>
<li>Bab 10: Menafsirkan solusi sistem</li>
<li>Bab 11: Tabel fungsi fundamental</li>
<li>Bab 12: Kesalahan umum formulasi matriks</li>
<li>Bab 13: Latihan sistem dua peubah</li>
<li>Bab 14: Latihan sistem tiga peubah</li>
<li>Bab 15: Soal cerita dua kolam terhubung</li>
<li>Bab 16: Menaksir perilaku solusi</li>
<li>Bab 17: Sistem linier dan model terapan</li>
<li>Bab 18: Kajian kasus aliran antar ruang</li>
</ol>
<details>
<summary><h2>Bab 1: Gagasan sistem linier</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan sistem persamaan diferensial biasa (PDB) orde satu berpeubah banyak, alasan perlunya formulasi terpadu, serta batas pemisahan dari PDB skalar.</p>
<details>
<summary><h3>A. Banyak peubah saling terkait dalam satu sistem</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan situasi fisis ketika laju perubahan satu besaran bergantung langsung pada besaran lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi peubah keadaan yang saling bergantung dan membedakan sistem terkopel dari persamaan skalar terpisah.</p>
<h4>Poin bahasan</h4><p>Pengertian sistem PDB orde satu; perbedaan sistem terkopel dan tak terkopel; peran parameter konstanta dan fungsi waktu; pemetaan besaran masukan, keadaan, dan keluaran.</p>
<h4>Definisi &amp; notasi</h4><p>Peubah bebas t menyatakan waktu; fungsi tak diketahui x₁(t), …, xₙ(t) membentuk vektor keadaan x(t) ∈ ℝⁿ. Sistem disebut terkopel jika minimal satu persamaan memuat peubah selain peubah yang diturunkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) daftarkan seluruh besaran yang berubah terhadap t; (2) tuliskan laju perubahan xᵢ′ untuk tiap i; (3) periksa apakah ruas kanan persamaan ke-i memuat xⱼ dengan j ≠ i; (4) pisahkan komponen homogen dari suku pemaksa.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x₁′ = 3x₁ − x₂ dan x₂′ = 2x₁ + 4x₂ adalah sistem terkopel dua peubah karena x₁′ bergantung pada x₂ dan x₂′ bergantung pada x₁. Latihan: klasifikasikan u′ = −5u dan v′ = 2v − u sebagai tak terkopel atau terkopel satu arah, lalu identifikasi komponen koplingnya.</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup sistem PDB orde satu yang linier terhadap x₁, …, xₙ beserta turunannya; analisis kestabilan nonlinier dibahas di Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Menjadi pintu masuk menuju penulisan matriks pada Bab 2 serta prasyarat seluruh pembahasan Rumpun 05 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira dua persamaan yang berada dalam satu soal selalu membentuk sistem terkopel, padahal jika tidak ada peubah silang keduanya dapat diselesaikan terpisah.</p>
</details>
<details>
<summary><h3>B. Model awal dua tangki pencampuran</h3></summary>
<p><strong>Catatan:</strong> Menyusun persamaan neraca massa garam untuk dua tangki berpengaduk yang saling bertukar cairan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan sistem dua persamaan linier dari hukum kekekalan massa dan memeriksa konsistensi satuan.</p>
<h4>Poin bahasan</h4><p>Asumsi pencampuran sempurna; laju aliran masuk, keluar, dan resirkulasi; neraca massa laju masuk dikurangi laju keluar; pengamatan tanda koefisien diagonal dan luar diagonal.</p>
<h4>Definisi &amp; notasi</h4><p>Q₁(t), Q₂(t) adalah massa garam (kg) pada tangki 1 dan 2 bervolume konstan V₁, V₂ (L). Laju alir qᵢⱼ (L/menit) mengalir dari tangki j ke tangki i; konsentrasi sesaat adalah Qᵢ(t)/Vᵢ (kg/L).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiap tangki i: Qᵢ′ = Σ(qᵢⱼ/Vⱼ)Qⱼ − (q_keluar,i/Vᵢ)Qᵢ + r_masuk,i·c_masuk,i. Pastikan satuan setiap suku adalah kg/menit dan total debit masuk sama dengan total debit keluar bila volume konstan.</p>
<h4>Contoh &amp; latihan</h4><p>Dua tangki masing-masing V₁ = 50 L dan V₂ = 50 L bertukar air tawar: masuk ke tangki 1 sebesar 3 L/menit air murni, dari tangki 1 ke tangki 2 sebesar 4 L/menit, dari tangki 2 ke tangki 1 sebesar 1 L/menit, dan keluar dari tangki 2 sebesar 3 L/menit. Sistemnya Q₁′ = −0,08Q₁ + 0,02Q₂ dan Q₂′ = 0,08Q₁ − 0,08Q₂. Latihan: periksa kesetimbangan debit kedua tangki dan ubah sistem bila tangki 1 menerima larutan 2 kg/L.</p>
<h4>Batas Cakupan</h4><p>Volume tangki diasumsikan konstan selama pengamatan; kasus volume berubah menghasilkan koefisien tak konstan dan dirujuk ke Bab 9.</p>
<h4>Keterkaitan</h4><p>Model ini diselesaikan penuh dengan matriks fundamental pada Bab 15 dan dibandingkan dengan sistem tak homogen di Buku 19 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menukar indeks tangki asal dan tujuan pada rasio qᵢⱼ/Vⱼ sehingga tanda atau penyebut volume terbalik.</p>
</details>
<details>
<summary><h3>C. Reduksi PDB linier orde tinggi ke sistem orde satu</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa setiap PDB skalar linier orde n dapat ditulis ulang sebagai sistem orde satu berdimensi n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih peubah keadaan berjenjang dan mengonversi PDB orde dua atau tiga menjadi sistem orde satu setara.</p>
<h4>Poin bahasan</h4><p>Pemilihan peubah posisi, kecepatan, percepatan; pembentukan persamaan rantai xₖ′ = xₖ₊₁; kesetaraan solusi dan syarat awal antara bentuk skalar dan bentuk sistem.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk aₙ(t)y⁽ⁿ⁾ + … + a₀(t)y = g(t) dengan aₙ(t) ≠ 0, tetapkan x₁ = y, x₂ = y′, …, xₙ = y⁽ⁿ⁻¹⁾. Vektor keadaan awal menjadi x(t₀) = [y(t₀), y′(t₀), …, y⁽ⁿ⁻¹⁾(t₀)]ᵀ.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) bagi seluruh persamaan dengan aₙ(t) agar turunan tertinggi berkoefisien 1; (2) definisikan x₁, …, xₙ secara berurutan; (3) tulis x₁′ = x₂, …, xₙ₋₁′ = xₙ; (4) tulis xₙ′ dari suku sisanya.</p>
<h4>Contoh &amp; latihan</h4><p>Persamaan pegas teredam y″ + 6y′ + 8y = 0 dengan y(0) = 1, y′(0) = −2 menjadi x₁′ = x₂ dan x₂′ = −8x₁ − 6x₂ dengan x(0) = [1, −2]ᵀ. Latihan: ubah z‴ − 2z″ + 5z′ − 4z = 3t menjadi sistem orde satu tiga peubah.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada konversi aljabar ke sistem; penyelesaian langsung PDB orde tinggi telah tuntas di Rumpun 02 (Teschl, 2012).</p>
<h4>Keterkaitan</h4><p>Menghubungkan pengetahuan PDB orde tinggi di Rumpun 02 dengan kerangka matriks Bab 2–8 buku ini.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi koefisien dengan aₙ(t) sehingga suku xₙ′ kehilangan pembagi dan mengubah nilai karakteristik sistem.</p>
</details>
<details>
<summary><h3>D. Superposisi pada sistem linier homogen</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan prinsip superposisi sebagai sifat pembeda utama antara sistem linier homogen dan nonlinier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara langsung bahwa kombinasi linier dua solusi sistem homogen juga merupakan solusi.</p>
<h4>Poin bahasan</h4><p>Sifat kelinearan operator turunan D = d/dt; kombinasi linier c₁x⁽¹⁾ + c₂x⁽²⁾; kegagalan superposisi pada sistem tak homogen atau nonlinier.</p>
<h4>Definisi &amp; notasi</h4><p>Operator L[x] = x′ − A(t)x bersifat linier karena L[c₁u + c₂v] = c₁L[u] + c₂L[v] untuk skalar c₁, c₂ dan fungsi terdiferensialkan u, v pada interval I.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan superposisi: (1) asumsikan u′ = A(t)u dan v′ = A(t)v; (2) hitung (c₁u + c₂v)′ = c₁u′ + c₂v′; (3) substitusi u′ dan v′ lalu faktorkan A(t) untuk memperoleh A(t)(c₁u + c₂v).</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem x₁′ = 2x₁, x₂′ = −3x₂, solusi u(t) = [e²ᵗ, 0]ᵀ dan v(t) = [0, e⁻³ᵗ]ᵀ memberi kombinasi c₁[e²ᵗ, 0]ᵀ + c₂[0, e⁻³ᵗ]ᵀ yang memenuhi sistem untuk semua c₁, c₂ ∈ ℝ. Latihan: uji apakah x₁′ = x₁² memenuhi superposisi dengan u(t) = 1/(1−t).</p>
<h4>Batas Cakupan</h4><p>Superposisi homogen hanya berlaku untuk g(t) = 0; untuk g(t) ≠ 0 digunakan penjumlahan solusi homogen dan partikular di Buku 19.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi teoritis pembentukan ruang solusi berdimensi n pada Bab 4 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menerapkan superposisi homogen langsung pada sistem tak homogen sehingga suku pemaksa g(t) ikut terkalikan konstanta c₁ + c₂.</p>
</details>
<details>
<summary><h3>E. Prasyarat eksistensi dan keunikan solusi sistem</h3></summary>
<p><strong>Catatan:</strong> Merumuskan syarat keterjaminan solusi unik bagi masalah nilai awal sistem linier pada suatu interval terbuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan interval keberadaan terbesar I bagi solusi sistem linier berdasarkan kontinuitas entri A(t) dan g(t).</p>
<h4>Poin bahasan</h4><p>Teorema eksistensi–keunikan Picard–Lindelöf versi linier; kontinuitas matriks A(t) dan vektor g(t); ketiadaan ledakan waktu hingga (blow-up) pada sistem linier.</p>
<h4>Definisi &amp; notasi</h4><p>Sistem x′ = A(t)x + g(t), x(t₀) = x₀ memiliki seluruh entri aᵢⱼ(t) dan gᵢ(t) kontinu pada interval terbuka I yang memuat t₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah penentuan interval I: (1) daftarkan semua titik singular (pembagi nol, logaritma argumen tak positif, titik tak kontinu) dari setiap aᵢⱼ(t) dan gᵢ(t); (2) bentuk semua interval terbuka kontinu; (3) pilih satu interval yang memuat t₀.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x₁′ = x₂/(t − 2) dan x₂′ = (ln t)x₁ + eᵗ dengan t₀ = 1, titik singular adalah t = 2 dan t ≤ 0. Interval kontinu yang memuat t₀ = 1 adalah I = (0, 2). Latihan: tentukan interval terbesar untuk x′ = [[tan t, 1], [0, 1/(t+3)]]x dengan t₀ = 0.</p>
<h4>Batas Cakupan</h4><p>Bukti analitik iterasi Picard lengkap dibahas pada Buku 02; di sini teorema dipakai sebagai jaminan kerja bagi sistem linier (Trench, 2013).</p>
<h4>Keterkaitan</h4><p>Memastikan setiap masalah nilai awal pada Bab 3–8 selalu memiliki tepat satu solusi pada interval I yang valid.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan dua interval terpisah yang dipisahkan titik singular, misalnya (−∞, 2) ∪ (2, ∞), padahal solusi MNA hanya didefinisikan pada satu komponen terhubung.</p>
</details>
<details>
<summary><h3>F. Ringkasan prasyarat aljabar linier dan notasi buku</h3></summary>
<p><strong>Catatan:</strong> Subbab penutup bab ini menyelaraskan notasi matriks, vektor kolom, determinan, dan invers agar pembaca siap memasuki Bab 2 hingga Bab 18.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan kesiapan operasi aljabar linier dasar yang akan dipakai berulang sepanjang buku.</p>
<h4>Poin bahasan</h4><p>Penulisan vektor kolom x ∈ ℝⁿ; perkalian matriks–vektor Ax; determinan 2×2 dan 3×3; matriks identitas I; syarat matriks inversibel det M ≠ 0; pembedaan skalar dan vektor nol.</p>
<h4>Definisi &amp; notasi</h4><p>Huruf tebal atau huruf kecil biasa dipakai untuk vektor kolom x = [x₁, …, xₙ]ᵀ, huruf kapital untuk matriks A, Φ, Ψ, I, dan notasi turunan aksen ′ menyatakan d/dt.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah vektor v berada dalam rentang kolom matriks M = [m₁ | m₂], selesaikan sistem aljabar Mc = v dan periksa apakah solusi c tunggal saat det M ≠ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan M = [[2, 1], [1, 2]] dan v = [5, 4]ᵀ, karena det M = 3 ≠ 0 diperoleh M⁻¹ = (1/3)[[2, −1], [−1, 2]] sehingga c = [2, 1]ᵀ. Latihan: hitung determinan dan invers bagi [[3, 2], [1, 1]], lalu selesaikan Mc = [7, 3]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas ulang seluruh teori ruang vektor abstrak atau pembuktian eliminasi Gauss yang telah dicakup dalam mata kuliah Aljabar Linier.</p>
<h4>Keterkaitan</h4><p>Menjadi panduan notasi baku bagi Bab 2 hingga Bab 18 serta konsisten dengan Buku 18 dan Buku 19 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menyamakan notasi baris [x₁, x₂] dengan vektor kolom [x₁, x₂]ᵀ saat melakukan perkalian matriks Ax dari sebelah kiri.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Bentuk matriks sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan penulisan sistem PDB orde satu ke notasi matriks–vektor agar struktur kopling, sifat aljabar, dan manipulasi orde tinggi menjadi ringkas dan bebas galat.</p>
<details>
<summary><h3>A. Vektor peubah dan matriks koefisien</h3></summary>
<p><strong>Catatan:</strong> Mengonversi persamaan terurai menjadi notasi ringkas x′(t) = A(t)x(t) + g(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan matriks A(t) dan vektor g(t) secara presisi dari sistem tertulis maupun sebaliknya.</p>
<h4>Poin bahasan</h4><p>Konvensi vektor kolom; urutan baris sesuai persamaan dan kolom sesuai peubah; matriks koefisien konstan vs bergantung waktu.</p>
<h4>Definisi &amp; notasi</h4><p>x(t) = [x₁(t), …, xₙ(t)]ᵀ, A(t) = [aᵢⱼ(t)] berukuran n×n, g(t) = [g₁(t), …, gₙ(t)]ᵀ. Entri aᵢⱼ adalah koefisien xⱼ pada persamaan xᵢ′.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan urutan peubah tetap (mis. x₁, x₂, x₃); (2) susun ulang tiap persamaan agar suku xⱼ terurut dari kiri ke kanan dan suku bebas t di kanan; (3) salin koefisien ke baris ke-i matriks A; (4) tempatkan suku tanpa xⱼ ke gᵢ(t).</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x′ = 4y − x + sin t dan y′ = 2x + 3y − 5 dengan urutan [x, y]ᵀ ditulis A = [[−1, 4], [2, 3]] dan g(t) = [sin t, −5]ᵀ. Latihan: uraikan kembali u′ = [[0, 7, −1], [2, 0, 4], [−3, 1, 5]]u + [t, 0, e⁻ᵗ]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian numerik sistem besar atau penyimpanan matriks jarang (sparse matrix).</p>
<h4>Keterkaitan</h4><p>Menjadi format standar bagi seluruh bab berikutnya serta Buku 18 dan 19 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Memasukkan koefisien dalam urutan baca tanpa menyelaraskan kolom peubah sehingga baris tertukar atau matriks menjadi transposnya.</p>
</details>
<details>
<summary><h3>B. Operasi dasar kalkulus pada matriks dan vektor</h3></summary>
<p><strong>Catatan:</strong> Menyediakan aturan turunan dan integral entri-per-entri bagi fungsi bernilai matriks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan, mengintegralkan, dan menerapkan aturan hasil kali turunan pada perkalian dua matriks fungsi.</p>
<h4>Poin bahasan</h4><p>Turunan entri-demi-entri A′(t); integral tentu matriks; aturan hasil kali (AB)′ = A′B + AB′ tanpa mengubah urutan perkalian.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A(t) = [aᵢⱼ(t)] dan B(t) = [bᵢⱼ(t)] dapat diturunkan, maka A′(t) = [aᵢⱼ′(t)] dan ∫ₐᵇ A(t) dt = [∫ₐᵇ aᵢⱼ(t) dt].</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ukuran matriks sebelum mengalikan. Saat menurunkan A(t)B(t), selalu pertahankan posisi kiri-kanan: (AB)′ = A′B + AB′ (umumnya A′B ≠ BA′).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A(t) = [[eᵗ, t], [0, 1]] dan B(t) = [[2, 0], [t², e⁻ᵗ]], diperoleh A′(t) = [[eᵗ, 1], [0, 0]] dan B′(t) = [[0, 0], [2t, −e⁻ᵗ]]. Suku (1,2) dari (AB)′ adalah d/dt(te⁻ᵗ) = (1−t)e⁻ᵗ. Latihan: verifikasi entri (1,1) dari (AB)′ menggunakan A′B + AB′.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kalkulus matriks manifold atau diferensiasi terhadap argumen matriks.</p>
<h4>Keterkaitan</h4><p>Dipakai langsung untuk membuktikan identitas turunan matriks fundamental Φ′(t) = A(t)Φ(t) di Bab 5 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis d/dt(A(t)²) = 2A(t)A′(t), padahal yang benar adalah A′(t)A(t) + A(t)A′(t) karena matriks belum tentu komutatif.</p>
</details>
<details>
<summary><h3>C. Bentuk blok diagonal dan dekomposisi sistem</h3></summary>
<p><strong>Catatan:</strong> Mengenali sistem yang dapat dipecah menjadi subsistem bebas berukuran lebih kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun ulang urutan peubah untuk menampakkan struktur blok diagonal dan menyelesaikan tiap blok terpisah.</p>
<h4>Poin bahasan</h4><p>Matriks blok diagonal diag(A₁, A₂); matriks blok segitiga; permutasi indeks peubah; penghematan perhitungan.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks A berbentuk blok diagonal jika A = [[A₁, 0], [0, A₂]] dengan A₁ berukuran k×k dan A₂ berukuran (n−k)×(n−k).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gambar graf ketergantungan antar-peubah; (2) kelompokkan komponen terhubung; (3) urutkan vektor keadaan menurut kelompok tersebut; (4) selesaikan masing-masing subsistem independen.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem dengan A = [[−2, 0, 1], [0, 5, 0], [3, 0, 0]] jika diurutkan sebagai [x₁, x₃, x₂]ᵀ menjadi blok diagonal dengan A₁ = [[−2, 1], [3, 0]] dan A₂ = [5]. Latihan: pecah sistem 4×4 yang hanya menghubungkan (x₁, x₄) dan (x₂, x₃).</p>
<h4>Batas Cakupan</h4><p>Bentuk kanonik Jordan lanjutan bagi matriks yang tidak dapat didekomposisi penuh dibahas pada Buku 18.</p>
<h4>Keterkaitan</h4><p>Membantu menyederhanakan latihan sistem tiga peubah Bab 14 dan analisis kompartemen Bab 18 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Langsung menganggap sistem 3×3 tidak terpecahkan hanya karena entri nol tidak tampak berdampingan sebelum permutasi.</p>
</details>
<details>
<summary><h3>D. Transformasi linier koordinat x = Py</h3></summary>
<p><strong>Catatan:</strong> Mengubah sistem ke basis koordinat baru untuk menyederhanakan matriks koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan baru y′ = P⁻¹APy + P⁻¹g menggunakan matriks transformasi konstan tak singular P.</p>
<h4>Poin bahasan</h4><p>Perubahan basis x(t) = Py(t); keserupaan matriks B = P⁻¹AP; kekekalan determinan dan jejak (trace); syarat det P ≠ 0.</p>
<h4>Definisi &amp; notasi</h4><p>P adalah matriks konstanta n×n tak singular (invertibel), sehingga y(t) = P⁻¹x(t) dan syarat awal berubah menjadi y(t₀) = P⁻¹x₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi x = Py ke x′ = Ax + g menghasilkan Py′ = APy + g. Kalikan dari kiri dengan P⁻¹ sehingga y′ = (P⁻¹AP)y + P⁻¹g. Untuk kembali ke peubah asli, hitung x(t) = Py(t).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[1, 3], [0, 2]] dan P = [[1, 3], [0, 1]], P⁻¹ = [[1, −3], [0, 1]] sehingga P⁻¹AP = [[1, 0], [0, 2]] (diagonal!). Latihan: transformasikan syarat awal x(0) = [4, 1]ᵀ ke y(0) lalu selesaikan dan kembalikan ke x(t).</p>
<h4>Batas Cakupan</h4><p>Pemilihan sistematis matriks P melalui vektor eigen dibahas khusus di Buku 18; di sini P diberikan atau diketahui.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sistem kopling dengan bentuk sederhana yang mudah dibangun matriks fundamentalnya di Bab 6 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menulis B = PAP⁻¹ atau lupa mengalikan P⁻¹ ke vektor pemaksa g(t) dan syarat awal x₀.</p>
</details>
<details>
<summary><h3>E. Matriks transpos dan sistem adjoin</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan sistem adjoin y′ = −Aᵀ(t)y beserta sifat kekekalan hasil kali dalamnya terhadap sistem asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan sistem adjoin dan membuktikan bahwa d/dt(yᵀx) = 0 untuk solusi homogen kedua sistem.</p>
<h4>Poin bahasan</h4><p>Sistem adjoin; hasil kali dalam yᵀ(t)x(t); hubungan matriks fundamental sistem asli dan invers transposnya.</p>
<h4>Definisi &amp; notasi</h4><p>Sistem adjoin homogen bagi x′ = A(t)x didefinisikan sebagai y′ = −Aᵀ(t)y dengan Aᵀ adalah transpos matriks A.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (yᵀx)′ = (y′)ᵀx + yᵀx′ = (−Aᵀy)ᵀx + yᵀAx = −yᵀAx + yᵀAx = 0. Maka yᵀ(t)x(t) konstan sepanjang interval keberadaan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika A = [[2, −1], [4, 3]], sistem adjoinnya adalah y′ = [[−2, −4], [1, −3]]y. Periksa bahwa x₁y₁ + x₂y₂ tidak berubah terhadap t bila x solusi asli dan y solusi adjoin. Latihan: tuliskan sistem adjoin untuk x′ = [[t, 1], [−t², 0]]x.</p>
<h4>Batas Cakupan</h4><p>Penerapan teori adjoin pada alternatif Fredholm dan masalah nilai batas dibahas pada Rumpun 07.</p>
<h4>Keterkaitan</h4><p>Menyiapkan wawasan simetri matriks fundamental dan konjugasi untuk studi lanjut di Buku 18 dan Rumpun 07 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa tanda minus atau lupa mentranspos matriks A saat menulis sistem adjoin.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Sistem homogen dan syarat awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan struktur sistem homogen x′ = A(t)x, sifat solusi trivial, dan bagaimana syarat awal mengunci tepat satu lintasan solusi.</p>
<details>
<summary><h3>A. Pengertian sistem homogen dan solusi trivial</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan peran solusi nol x(t) ≡ 0 sebagai titik keseimbangan universal sistem homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu sistem bersifat homogen dan menjelaskan implikasi solusi trivial terhadap lintasan lain.</p>
<h4>Poin bahasan</h4><p>Definisi sistem homogen g(t) ≡ 0; solusi trivial x(t) ≡ 0; konsekuensi keunikan: solusi tak trivial tidak pernah menyentuh titik asal pada waktu berhingga.</p>
<h4>Definisi &amp; notasi</h4><p>Vektor nol 0 = [0, …, 0]ᵀ memenuhi 0′ = A(t)·0 untuk semua t ∈ I. Akibat teorema keunikan, jika x(t₁) = 0 untuk suatu t₁ ∈ I, maka x(t) ≡ 0 pada seluruh I.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji homogenitas: setel x = 0 pada setiap persamaan; jika seluruh persamaan menjadi 0 = 0 tanpa sisa fungsi waktu t, maka sistem homogen.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x₁′ = 2tx₁ − x₂, x₂′ = sin(t)x₁ bersifat homogen karena menyetel x₁ = x₂ = 0 menghasilkan 0 = 0. Sistem x₁′ = x₂ + 1 tak homogen. Latihan: buktikan bahwa jika x(0) = [1, 0]ᵀ pada sistem homogen, maka x(t) tidak mungkin nol secara serentak untuk t mana pun.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi jenis titik keseimbangan (simpul, pelana, spiral) yang dibahas pada Buku 18 dan Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar uji kebebasan linier dan dimensi ruang solusi di Bab 4 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira komponen x₁(t₁) = 0 berarti seluruh vektor x(t₁) = 0, padahal x₂(t₁) masih bisa tak nol.</p>
</details>
<details>
<summary><h3>B. Memeriksa apakah vektor fungsi merupakan solusi</h3></summary>
<p><strong>Catatan:</strong> Melatih verifikasi langsung kandidat solusi dengan substitusi ke ruas kiri dan kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji secara eksak apakah suatu vektor fungsi x(t) memenuhi sistem x′ = A(t)x sekaligus syarat awal x(t₀) = x₀.</p>
<h4>Poin bahasan</h4><p>Evaluasi turunan vektor fungsi x′(t); perkalian matriks–vektor A(t)x(t); verifikasi kesamaan identitas untuk seluruh t ∈ I; pemeriksaan syarat awal x(t₀) = x₀.</p>
<h4>Definisi &amp; notasi</h4><p>x(t) adalah solusi pada I jika x(t) terdiferensialkan pada I dan x′(t) = A(t)x(t) berlaku untuk setiap t ∈ I.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) hitung x′(t) entri per entri; (2) hitung A(t)x(t); (3) bandingkan tiap komponen untuk semua t; (4) jika ada MNA, evaluasi x(t₀) dan cocokkan dengan x₀.</p>
<h4>Contoh &amp; latihan</h4><p>Uji x(t) = [e<sup>3t</sup>, 2e<sup>3t</sup>]<sup>T</sup> pada A = [[1, 1], [4, 2]]. Diperoleh x′(t) = [3e<sup>3t</sup>, 6e<sup>3t</sup>]<sup>T</sup> dan Ax = [3e<sup>3t</sup>, 8e<sup>3t</sup>]<sup>T</sup>. Karena 6e<sup>3t</sup> ≠ 8e<sup>3t</sup>, x(t) bukan solusi. Latihan: uji x(t) = [e<sup>3t</sup>, 2e<sup>3t</sup>]<sup>T</sup> pada A = [[1, 1], [2, 2]] dan buktikan bahwa vektor tersebut merupakan solusi untuk seluruh t ∈ ℝ.</p>
<h4>Batas Cakupan</h4><p>Tidak mengajarkan cara menemukan vektor solusi dari nol; itu ditangani di Bab 6 dan Buku 18.</p>
<h4>Keterkaitan</h4><p>Keterampilan wajib untuk memverifikasi setiap contoh latihan di Bab 13 dan 14 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek kecocokan pada t = 0 tanpa memverifikasi kesamaan identitas untuk seluruh t.</p>
</details>
<details>
<summary><h3>C. Masalah nilai awal (MNA) sistem linier</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan peran syarat awal x(t₀) = x₀ dalam menentukan konstanta integrasi secara tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merumuskan sistem persamaan linier aljabar untuk mencari konstanta c₁, …, cₙ dari solusi umum.</p>
<h4>Poin bahasan</h4><p>Vektor syarat awal x₀; penulisan solusi umum sebagai kombinasi linier c₁x⁽¹⁾(t) + … + cₙx⁽ⁿ⁾(t); sistem linier aljabar untuk konstanta c.</p>
<h4>Definisi &amp; notasi</h4><p>Diberikan n solusi bebas linier x⁽¹⁾, …, x⁽ⁿ⁾ dan syarat awal x(t₀) = x₀ pada t₀ ∈ I, dicari vektor c = [c₁, …, cₙ]ᵀ sehingga Σ cᵢx⁽ⁱ⁾(t₀) = x₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) susun matriks evaluasi pada t₀; (2) tulis persamaan matriks Φ(t₀)c = x₀; (3) selesaikan dengan eliminasi Gauss atau invers matriks Φ(t₀)⁻¹; (4) substitusikan c ke solusi umum.</p>
<h4>Contoh &amp; latihan</h4><p>Jika x(t) = c₁[eᵗ, eᵗ]ᵀ + c₂[e⁻ᵗ, −e⁻ᵗ]ᵀ dan x(0) = [5, 1]ᵀ, sistem aljabarnya c₁ + c₂ = 5 dan c₁ − c₂ = 1 memberi c₁ = 3, c₂ = 2, sehingga x(t) = [3eᵗ + 2e⁻ᵗ, 3eᵗ − 2e⁻ᵗ]ᵀ. Latihan: selesaikan bila x(0) = [0, 4]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Syarat batas dua titik (seperti x₁(0) = a, x₂(1) = b) bukan MNA dan dibahas pada Rumpun 07.</p>
<h4>Keterkaitan</h4><p>Menjadi cikal bakal rumus kompak x(t) = Φ(t)Φ(t₀)⁻¹x₀ pada Bab 8 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengganti nilai t₀ ke t secara keliru saat mencari c₁, c₂ atau menukar nilai x₁(t₀) dan x₂(t₀).</p>
</details>
<details>
<summary><h3>D. Pergeseran waktu pada sistem otonom</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat invarian waktu bagi sistem berkoefisien konstan x′ = Ax.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereduksi MNA dengan waktu awal t₀ ≠ 0 menjadi MNA pada τ = 0 melalui substitusi τ = t − t₀.</p>
<h4>Poin bahasan</h4><p>Sistem otonom (A konstan); translasi waktu τ = t − t₀; kesetaraan Φ(t)Φ(t₀)⁻¹ = Φ(t − t₀) bila Φ(0) = I.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A konstan dan x(t) solusi x′ = Ax, maka u(t) = x(t − t₀) juga solusi dengan nilai awal u(t₀) = x(0).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) selesaikan sistem dengan syarat awal u(0) = x₀ untuk memperoleh u(τ); (2) substitusi kembali τ = t − t₀ sehingga x(t) = u(t − t₀).</p>
<h4>Contoh &amp; latihan</h4><p>Pada x₁′ = −2x₁, x₂′ = 3x₂ dengan x(4) = [7, −1]ᵀ, solusi langsungnya adalah x₁(t) = 7e⁻²⁽ᵗ⁻⁴⁾ dan x₂(t) = −e³⁽ᵗ⁻⁴⁾ tanpa perlu menghitung e⁸ dan e⁻¹². Latihan: terapkan pergeseran waktu pada MNA x(2) = [3, 5]ᵀ untuk x₁′ = x₂, x₂′ = −x₁.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku untuk sistem tak otonom A(t) yang bergantung eksplisit pada waktu t.</p>
<h4>Keterkaitan</h4><p>Mempercepat perhitungan MNA dengan t₀ ≠ 0 pada Bab 8 dan Bab 15 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan pergeseran waktu pada sistem berkoefisien waktu t atau menulis t + t₀ alih-alih t − t₀.</p>
</details>
<details>
<summary><h3>E. Memeriksa ketergantungan kontinu pada syarat awal</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan kepekaan solusi sistem linier terhadap galat kecil pengukuran data awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membatasi selisih dua solusi sistem berkoefisien konstan menggunakan norma matriks dan batas Grönwall.</p>
<h4>Poin bahasan</h4><p>Norma vektor ‖x‖ dan norma matriks ‖A‖; ketaksamaan Grönwall untuk sistem; kestabilan selang waktu berhingga.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk δx(t) = x(t) − y(t) dengan x(t₀) = x₀ dan y(t₀) = y₀, berlaku ‖δx(t)‖ ≤ ‖x₀ − y₀‖e<sup>‖A‖|t − t₀|</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi: (1) tentukan norma matriks (mis. norma-1 jumlah kolom maksimum atau norma-∞ jumlah baris maksimum); (2) hitung faktor penguatan e<sup>‖A‖T</sup>; (3) kalikan dengan galat awal ‖x₀ − y₀‖.</p>
<h4>Contoh &amp; latihan</h4><p>Jika A = [[0, 1], [−1, 0]], norma-∞ adalah ‖A‖∞ = 1. Untuk ‖x₀ − y₀‖∞ ≤ 0,01 dan T = 2, batas Grönwall memberi ‖δx(2)‖∞ ≤ 0,01e² ≈ 0,0739 (lebih longgar dari nilai eksak 0,01 karena rotasi mempertahankan norma-2). Latihan: hitung batas serupa untuk A = [[2, 1], [0, 2]] dan T = 1.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan analisis stabilitas asimtotik t → ∞ pada Buku 18 dan Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Membangun jembatan praktis antara teori Buku 02 dan sistem dimensi n (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menganggap batas Grönwall merupakan selisih eksak, padahal hanya batas atas yang sering konservatif.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Ruang solusi sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan struktur aljabar linear himpunan semua solusi sistem homogen sebagai ruang vektor berdimensi n.</p>
<details>
<summary><h3>A. Himpunan solusi sebagai ruang vektor</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa seluruh solusi homogen x′ = A(t)x membentuk ruang vektor atas ℝ (atau ℂ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi aksioma subruang vektor bagi himpunan solusi S pada interval I.</p>
<h4>Poin bahasan</h4><p>Ruang fungsi C¹(I, ℝⁿ); subruang vektor; sifat tertutup terhadap penjumlahan dan perkalian skalar; vektor nol dalam S.</p>
<h4>Definisi &amp; notasi</h4><p>S = { x ∈ C¹(I, ℝⁿ) : x′(t) = A(t)x(t) untuk semua t ∈ I }. S ≠ ∅ karena 0 ∈ S.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji subruang: (1) pastikan 0 ∈ S; (2) ambil u, v ∈ S dan c ∈ ℝ; (3) tunjukkan u + v ∈ S dan cu ∈ S menggunakan sifat linearitas turunan dan perkalian matriks.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sistem x₁′ = x₂, x₂′ = 0, semua solusi berbentuk x(t) = [a + bt, b]ᵀ dengan a, b ∈ ℝ. Penjumlahan dua fungsi berbentuk demikian tetap berbentuk sama. Latihan: uji apakah himpunan solusi sistem tak homogen x₁′ = x₂, x₂′ = 1 membentuk subruang vektor.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas ruang solusi homogen; himpunan solusi tak homogen adalah ruang afin (geseran dari subruang S).</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi teorema dimensi n dan konsep basis solusi di subbab B–D (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira himpunan solusi sistem tak homogen merupakan ruang vektor, padahal tidak memuat vektor nol.</p>
</details>
<details>
<summary><h3>B. Kebebasan linear fungsi vektor pada interval I</h3></summary>
<p><strong>Catatan:</strong> Membedakan kebebasan linear vektor fungsi di seluruh interval I dari kebebasan linear titik demi titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji kebebasan linear dua atau tiga fungsi vektor langsung dari definisi kombinasi nol.</p>
<h4>Poin bahasan</h4><p>Definisi kebebasan linear pada I; kombinasi trivial c₁ = … = cₙ = 0; perbedaan fungsi vektor vs vektor angka tetap.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi vektor x⁽¹⁾, …, x⁽ᵏ⁾ bebas linear pada I jika c₁x⁽¹⁾(t) + … + cₖx⁽ᵏ⁾(t) = 0 untuk semua t ∈ I mengimplikasikan c₁ = … = cₖ = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) tulis Σ cᵢx⁽ⁱ⁾(t) = 0; (2) evaluasi pada beberapa titik t strategis di I untuk membentuk sistem aljabar bagi cᵢ; (3) jika hanya ada solusi c = 0, fungsi-fungsi tersebut bebas linear.</p>
<h4>Contoh &amp; latihan</h4><p>Fungsi u(t) = [t, 1]ᵀ dan v(t) = [t², t]ᵀ bebas linear di ℝ karena evaluasi komponen kedua (c₁ + c₂t = 0) pada t = 1 dan t = 2 menghasilkan sistem dengan matriks koefisien [[1, 1], [1, 2]] berdeterminan 1 ≠ 0, yang memaksa c₁ = c₂ = 0. Menariknya pada t = 0 keduanya sejajar ([0, 1]ᵀ dan [0, 0]ᵀ). Latihan: uji kebebasan linear [eᵗ, eᵗ]ᵀ dan [teᵗ, (t+1)eᵗ]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Pernyataan kebebasan linear berlaku untuk fungsi sebarang; sifat khusus solusi PDB (Wronskian tak pernah nol sebagian) dibahas di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menyiapkan syarat wajib kolom-kolom matriks fundamental pada Bab 5 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan fungsi vektor bergantung linear hanya karena mereka sejajar pada satu titik t₀ tertentu.</p>
</details>
<details>
<summary><h3>C. Teorema dimensi ruang solusi sama dengan n</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa dimensi ruang solusi sistem orde satu berdimensi n tepat sama dengan n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bukti isomorfisma antara ruang solusi S dan ruang vektor awal ℝⁿ.</p>
<h4>Poin bahasan</h4><p>Pemetaan evaluasi E<sub>t₀</sub>(x) = x(t₀); bijeksi linear (isomorfisma); basis kanonik e₁, …, eₙ di ℝⁿ.</p>
<h4>Definisi &amp; notasi</h4><p>Pemetaan E<sub>t₀</sub>: S → ℝⁿ mengirim setiap solusi x ke nilai awalnya x(t₀). Berdasarkan teorema eksistensi–keunikan, E<sub>t₀</sub> injektif sekaligus surjektif.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti ringkas: (1) pilih n solusi x⁽¹⁾, …, x⁽ⁿ⁾ dengan syarat awal x⁽ⁱ⁾(t₀) = eᵢ; (2) buktikan mereka bebas linear; (3) untuk solusi x sembarang, tetapkan c = x(t₀) dan tunjukkan x = Σ cᵢx⁽ⁱ⁾ oleh keunikan MNA.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x₁′ = 0, x₂′ = 0, x₃′ = 0 berdimensi 3 dengan basis kanonik e₁, e₂, e₃. Setiap solusi konstan x(t) = [c₁, c₂, c₃]ᵀ unik ditentukan oleh x(0). Latihan: jelaskan mengapa sistem 2×2 tidak mungkin memiliki 3 solusi bebas linear.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk sistem linier homogen normal x′ = A(t)x dengan A(t) kontinu pada I.</p>
<h4>Keterkaitan</h4><p>Menjamin jumlah kolom yang dibutuhkan untuk membangun matriks fundamental di Bab 5 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira ruang solusi bisa berdimensi lebih besar dari n bila koefisien matriks bergantung pada waktu t.</p>
</details>
<details>
<summary><h3>D. Basis solusi dan solusi umum sistem</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan himpunan n solusi bebas linear dengan penulisan solusi umum sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyatakan setiap solusi MNA secara tunggal menggunakan basis solusi yang dipilih.</p>
<h4>Poin bahasan</h4><p>Basis atau himpunan fundamental solusi; solusi umum x(t) = c₁x⁽¹⁾(t) + … + cₙx⁽ⁿ⁾(t); keunikan koordinat cᵢ.</p>
<h4>Definisi &amp; notasi</h4><p>Himpunan {x⁽¹⁾, …, x⁽ⁿ⁾} adalah himpunan fundamental solusi pada I bila setiap anggota merupakan solusi dan mereka bebas linear pada I.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika {x⁽¹⁾, …, x⁽ⁿ⁾} basis S, setiap solusi sistem dapat ditulis secara unik sebagai kombinasi linearnya dengan skalar konstanta c₁, …, cₙ.</p>
<h4>Contoh &amp; latihan</h4><p>Basis {[eᵗ, 0]ᵀ, [0, e²ᵗ]ᵀ} dan basis {[eᵗ, e²ᵗ]ᵀ, [eᵗ, −e²ᵗ]ᵀ} keduanya sah untuk x₁′ = x₁, x₂′ = 2x₂ karena masing-masing bebas linear dan merentang ruang yang sama. Latihan: nyatakan solusi dengan x(0) = [2, 6]ᵀ dalam kedua basis tersebut.</p>
<h4>Batas Cakupan</h4><p>Pemilihan basis terkanonik (basis eigen/Jordan) dibahas di Buku 18.</p>
<h4>Keterkaitan</h4><p>Mempersiapkan penataan kolom-kolom basis ke dalam satu matriks persegi pada Bab 5 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira basis solusi sistem bersifat tunggal, padahal setiap transformasi inversibel menghasilkan basis baru yang sama sahnya.</p>
</details>
<details>
<summary><h3>E. Hubungan kebebasan linear di satu titik vs seluruh interval</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa khusus untuk solusi sistem homogen linier, kebebasan linear di satu titik t₀ setara dengan di seluruh interval I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan implikasi timbal balik antara kebebasan linear {x⁽ⁱ⁾(t₀)} di ℝⁿ dan kebebasan linear fungsi {x⁽ⁱ⁾} pada I.</p>
<h4>Poin bahasan</h4><p>Sifat dikotomi solusi sistem homogen; kontradiksi via solusi trivial x(t) ≡ 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x⁽¹⁾, …, x⁽ⁿ⁾ solusi x′ = A(t)x pada I, maka det[x⁽¹⁾(t), …, x⁽ⁿ⁾(t)] bernilai nol di satu titik jika dan hanya jika nol di seluruh I.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembuktian: andaikan Σ cᵢx⁽ⁱ⁾(t₀) = 0 dengan tidak semua cᵢ nol. Definisikan y(t) = Σ cᵢx⁽ⁱ⁾(t). Maka y solusi dengan y(t₀) = 0, sehingga oleh keunikan y(t) ≡ 0 pada seluruh I.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk u(t) = [t, 1]ᵀ dan v(t) = [t², t]ᵀ dari Subbab B, det[u(t), v(t)] = t² − t² = 0 di seluruh ℝ (bahkan pada t = 1 keduanya identik), padahal secara fungsi pada ℝ keduanya bebas linear. Oleh sebab itu, u dan v tidak mungkin keduanya menjadi solusi satu sistem homogen normal x′ = A(t)x dengan A(t) kontinu di ℝ (bila demikian, W(t) ≡ 0 wajib memaksa ketergantungan linear fungsi pada ℝ). Latihan: periksa hal serupa untuk [t², 2t]ᵀ dan [t³, 3t²]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku di titik singular tempat entri A(t) tidak kontinu.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi Teorema Abel dan uji Wronskian pada Bab 7 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan contoh fungsi sembarang yang bukan solusi PDB untuk menyangkal sifat dikotomi Wronskian.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Matriks fundamental</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengemas basis solusi ke dalam satu matriks persegi Φ(t) dan mengkaji seluruh sifat aljabarnya.</p>
<details>
<summary><h3>A. Definisi matriks fundamental Φ(t)</h3></summary>
<p><strong>Catatan:</strong> Menyusun n kolom solusi bebas linear ke dalam matriks n×n Φ(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa dua syarat utama agar suatu matriks Ψ(t) layak disebut matriks fundamental bagi x′ = A(t)x.</p>
<h4>Poin bahasan</h4><p>Matriks solusi Ψ(t); persamaan diferensial matriks Ψ′(t) = A(t)Ψ(t); syarat tak singular det Ψ(t) ≠ 0.</p>
<h4>Definisi &amp; notasi</h4><p>Φ(t) = [x⁽¹⁾(t) | x⁽²⁾(t) | … | x⁽ⁿ⁾(t)] berukuran n×n disebut matriks fundamental pada I bila Φ′(t) = A(t)Φ(t) dan kolom-kolomnya bebas linear pada I.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) turunkan Φ(t) entri per entri; (2) kalikan A(t)Φ(t) dan pastikan identik; (3) hitung det Φ(t) pada satu titik t₀ ∈ I dan pastikan ≠ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[0, 1], [−1, 0]], matriks Φ(t) = [[cos t, sin t], [−sin t, cos t]] memenuhi Φ′ = AΦ dan det Φ(t) = cos²t + sin²t = 1 ≠ 0, sehingga Φ(t) fundamental pada ℝ. Latihan: uji apakah [[eᵗ, eᵗ], [eᵗ, eᵗ]] matriks fundamental untuk A = [[0, 1], [1, 0]].</p>
<h4>Batas Cakupan</h4><p>Tidak mensyaratkan Φ(0) = I; normalisasi matriks fundamental khusus dibahas di Subbab D.</p>
<h4>Keterkaitan</h4><p>Menjadi objek utama kalkulasi solusi pada Bab 6, 7, 8, dan Buku 19 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa det Φ(t₀) ≠ 0 sehingga menerima dua kolom solusi yang saling berkelipatan sebagai matriks fundamental.</p>
</details>
<details>
<summary><h3>B. Hubungan antar matriks fundamental Φ₂(t) = Φ₁(t)C</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa dua matriks fundamental dari sistem yang sama selalu dihubungkan oleh perkalian kanan matriks konstanta tak singular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari matriks transisi C sehingga Φ₂(t) = Φ₁(t)C dan menjelaskan mengapa C harus dikalikan di sebelah kanan.</p>
<h4>Poin bahasan</h4><p>Matriks konstanta tak singular C; perkalian kanan vs perkalian kiri; kekekalan sifat Φ′ = AΦ.</p>
<h4>Definisi &amp; notasi</h4><p>Jika Φ₁ dan Φ₂ keduanya matriks fundamental untuk x′ = A(t)x pada I, maka ada matriks konstanta unik C tak singular sehingga Φ₂(t) = Φ₁(t)C.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan: Φ₁′C = A(Φ₁C) sehingga Φ₁C tetap solusi. Dari evaluasi di t₀ ∈ I, diperoleh C = Φ₁(t₀)⁻¹Φ₂(t₀), yang tak singular karena kedua determinan tak nol.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[1, 0], [0, 2]], Φ₁(t) = [[eᵗ, 0], [0, e²ᵗ]] dan Φ₂(t) = [[2eᵗ, eᵗ], [e²ᵗ, −e²ᵗ]] dihubungkan oleh C = [[2, 1], [1, −1]] di sisi kanan. Latihan: verifikasi bahwa CΦ₁(t) gagal menjadi solusi sistem.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku bagi dua matriks fundamental milik sistem homogen yang sama.</p>
<h4>Keterkaitan</h4><p>Memungkinkan konversi cepat dari matriks fundamental sembarang ke matriks fundamental ternormalisasi di Subbab D (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengalikan matriks konstanta C dari sebelah kiri (CΦ₁), yang umumnya merusak persamaan A(CΦ₁) ≠ C(AΦ₁).</p>
</details>
<details>
<summary><h3>C. Solusi umum dalam bentuk x(t) = Φ(t)c</h3></summary>
<p><strong>Catatan:</strong> Menuliskan seluruh keluarga solusi sistem secara ringkas sebagai hasil kali matriks dan vektor konstanta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi bentuk vektor c₁x⁽¹⁾(t) + … + cₙx⁽ⁿ⁾(t) ke bentuk Φ(t)c dan sebaliknya.</p>
<h4>Poin bahasan</h4><p>Vektor konstanta c ∈ ℝⁿ; interpretasi kombinasi linear kolom matriks.</p>
<h4>Definisi &amp; notasi</h4><p>Perkalian matriks–vektor Φ(t)c tepat sama dengan c₁x⁽¹⁾(t) + … + cₙx⁽ⁿ⁾(t), dengan cᵢ sebagai entri ke-i vektor c.</p>
<h4>Rumus &amp; prosedur</h4><p>Letakkan tiap solusi basis sebagai kolom Φ(t), lalu kalikan dengan c = [c₁, …, cₙ]ᵀ. Setiap pilihan c menghasilkan satu solusi unik.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Φ(t) = [[e²ᵗ, e⁻ᵗ], [e²ᵗ, −2e⁻ᵗ]] dan c = [3, −1]ᵀ, diperoleh x(t) = [3e²ᵗ − e⁻ᵗ, 3e²ᵗ + 2e⁻ᵗ]ᵀ. Latihan: nyatakan x(t) = [(2a+b)eᵗ, (a−3b)e⁻ᵗ]ᵀ dalam bentuk Φ(t)c.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk sistem homogen; sistem tak homogen memerlukan suku integral tambahan Φ(t)∫Φ⁻¹(s)g(s)ds (Buku 19).</p>
<h4>Keterkaitan</h4><p>Bentuk standar untuk menurunkan rumus MNA di Bab 8 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Meletakkan solusi basis sebagai baris alih-alih kolom matriks Φ(t), sehingga Φ(t)c tidak lagi memenuhi x′ = Ax.</p>
</details>
<details>
<summary><h3>D. Matriks fundamental utama (ternormalisasi) Ψ(t₀) = I</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan matriks fundamental khusus yang bernilai matriks identitas pada waktu awal t₀.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonstruksi matriks fundamental utama dari matriks fundamental sembarang Φ(t).</p>
<h4>Poin bahasan</h4><p>Matriks identitas I; normalisasi Ψ(t, t₀) = Φ(t)Φ(t₀)⁻¹; keunikan Ψ(t, t₀) untuk setiap pasangan sistem dan t₀.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks fundamental utama (principal fundamental matrix) pada t₀ memenuhi Ψ′(t) = A(t)Ψ(t) dan Ψ(t₀) = I.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil sembarang matriks fundamental Φ(t). Hitung Φ(t₀)⁻¹ lalu kalikan di sebelah kanan: Ψ(t) = Φ(t)Φ(t₀)⁻¹. Verifikasi Ψ(t₀) = I.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[0, 1], [−1, 0]] dan Φ(t) = [[cos t, sin t], [−sin t, cos t]], pada t₀ = 0 sudah berlaku Φ(0) = I. Pada t₀ = π/2, Φ(π/2) = [[0, 1], [−1, 0]] dan inversnya [[0, −1], [1, 0]], memberi Ψ(t) = [[sin t, −cos t], [cos t, sin t]] = [[cos(t−π/2), sin(t−π/2)], [−sin(t−π/2), cos(t−π/2)]]. Latihan: normalisasi [[eᵗ, e²ᵗ], [eᵗ, 2e²ᵗ]] pada t₀ = 0.</p>
<h4>Batas Cakupan</h4><p>Jika A konstan, Ψ(t, 0) tepat sama dengan matriks eksponensial e<sup>At</sup> (dibahas pada Bab 6).</p>
<h4>Keterkaitan</h4><p>Sangat penting bagi rumus MNA ringkas x(t) = Ψ(t)x₀ di Bab 8 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira setiap matriks fundamental yang ditemukan memiliki nilai I di t = 0 tanpa melakukan normalisasi Φ(t)Φ(t₀)⁻¹.</p>
</details>
<details>
<summary><h3>E. Sifat invers matriks fundamental dan sistem adjoin</h3></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan diferensial bagi invers matriks fundamental Φ⁻¹(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan (Φ⁻¹)′ = −Φ⁻¹A dan menghubungkannya dengan matriks fundamental sistem adjoin.</p>
<h4>Poin bahasan</h4><p>Identitas Φ(t)Φ⁻¹(t) = I; turunan invers matriks; hubungan dengan sistem adjoin y′ = −Aᵀy.</p>
<h4>Definisi &amp; notasi</h4><p>Karena det Φ(t) ≠ 0 di seluruh I, matriks invers Φ⁻¹(t) ada dan terdiferensialkan pada seluruh I.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan ΦΦ⁻¹ = I: diperoleh Φ′Φ⁻¹ + Φ(Φ⁻¹)′ = 0. Substitusi Φ′ = AΦ memberi A + Φ(Φ⁻¹)′ = 0, sehingga (Φ⁻¹)′ = −Φ⁻¹A. Mentransposnya memberi [(Φ⁻¹)ᵀ]′ = −Aᵀ(Φ⁻¹)ᵀ.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Φ(t) = [[e²ᵗ, 0], [0, e⁻³ᵗ]], Φ⁻¹(t) = [[e⁻²ᵗ, 0], [0, e³ᵗ]] dengan turunan [[−2e⁻²ᵗ, 0], [0, 3e³ᵗ]] = −Φ⁻¹A. Latihan: verifikasi identitas (Φ⁻¹)′ = −Φ⁻¹A untuk Φ(t) = [[1, t], [0, 1]] dengan A = [[0, 1], [0, 0]].</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perhitungan invers numerik matriks berdimensi besar.</p>
<h4>Keterkaitan</h4><p>Menjadi rumus kunci dalam pembuktian variasi parameter matriks di Buku 19 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menulis (Φ⁻¹)′ = −AΦ⁻¹ (urutan terbalik), yang salah jika A tidak komutatif dengan Φ⁻¹.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Membangun matriks fundamental</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan teknik praktis menyusun matriks fundamental Φ(t) untuk kasus-kasus utama sebelum metode eigen penuh dibahas di Buku 18.</p>
<details>
<summary><h3>A. Kasus sistem diagonal dan segitiga</h3></summary>
<p><strong>Catatan:</strong> Menyusun matriks fundamental dengan integrasi skalar langsung untuk matriks diagonal dan segitiga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem 2×2 dan 3×3 berbentuk diagonal atau segitiga atas/bawah dengan substitusi berantai.</p>
<h4>Poin bahasan</h4><p>Matriks diagonal; matriks segitiga atas dan bawah; faktor integrasi skalar; penyusunan kolom dari syarat awal eᵢ.</p>
<h4>Definisi &amp; notasi</h4><p>Pada matriks segitiga atas, persamaan terakhir xₙ′ = aₙₙxₙ tidak memuat peubah lain sehingga dapat diselesaikan pertama kali, lalu disubstitusikan ke atas.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) selesaikan komponen yang terisolasi untuk MNA e₁, …, eₙ; (2) lakukan substitusi mundur (segitiga atas) atau maju (segitiga bawah); (3) susun hasilnya sebagai kolom Φ(t).</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x₁′ = 2x₁ + x₂, x₂′ = 3x₂ dengan x(0) = e₁ memberi x₂ = 0, x₁ = e²ᵗ. Dengan x(0) = e₂ memberi x₂ = e³ᵗ dan x₁′ − 2x₁ = e³ᵗ ⇒ x₁ = e³ᵗ − e²ᵗ. Jadi Φ(t) = [[e²ᵗ, e³ᵗ − e²ᵗ], [0, e³ᵗ]]. Latihan: bangun Φ(t) untuk [[−1, 0], [4, −1]] dengan Φ(0) = I.</p>
<h4>Batas Cakupan</h4><p>Hanya efektif secara langsung bila matriks sudah diagonal atau segitiga.</p>
<h4>Keterkaitan</h4><p>Memberikan intuisi langsung tentang suku campuran te<sup>λt</sup> dan e<sup>λ₂t</sup> − e<sup>λ₁t</sup> sebelum metode eigen Buku 18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa faktor konstanta saat mengintegralkan syarat awal kedua sehingga Φ(0) tidak sama dengan I.</p>
</details>
<details>
<summary><h3>B. Konstruksi dari PDB orde tinggi setara</h3></summary>
<p><strong>Catatan:</strong> Mengubah basis solusi PDB skalar orde tinggi menjadi kolom-kolom matriks fundamental sistem pendamping.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membentuk Φ(t) sistem matriks pendamping (companion matrix) dari n solusi bebas linear PDB orde n.</p>
<h4>Poin bahasan</h4><p>Matriks pendamping (companion matrix); vektor kolom [yᵢ, yᵢ′, …, yᵢ⁽ⁿ⁻¹⁾]ᵀ; kesetaraan Wronskian skalar dan determinan Φ.</p>
<h4>Definisi &amp; notasi</h4><p>Jika y₁, …, yₙ solusi bebas linear dari y⁽ⁿ⁾ + pₙ₋₁(t)y⁽ⁿ⁻¹⁾ + … + p₀(t)y = 0, maka kolom ke-k dari Φ(t) adalah [yₖ(t), yₖ′(t), …, yₖ⁽ⁿ⁻¹⁾(t)]ᵀ.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) selesaikan PDB skalar orde n untuk memperoleh y₁, …, yₙ; (2) hitung turunan hingga orde n − 1; (3) susun setiap solusi dan turunannya menjadi satu kolom Φ(t).</p>
<h4>Contoh &amp; latihan</h4><p>PDB y″ − y = 0 memiliki basis y₁ = eᵗ, y₂ = e⁻ᵗ. Matriks fundamental sistem pendampingnya Φ(t) = [[eᵗ, e⁻ᵗ], [eᵗ, −e⁻ᵗ]] dengan det Φ(t) = −2 ≠ 0. Latihan: bangun Φ(t) untuk sistem pendamping dari y″ + 4y = 0.</p>
<h4>Batas Cakupan</h4><p>Metode penyelesaian PDB skalar sendiri telah dikuasai pada Rumpun 02.</p>
<h4>Keterkaitan</h4><p>Menunjukkan bahwa determinan matriks fundamental merupakan generalisasi langsung dari Wronskian PDB skalar di Bab 7 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis y₁, y₂ pada kolom 1 dan y₁′, y₂′ pada kolom 2 (tertranspos), sehingga bukan lagi solusi sistem.</p>
</details>
<details>
<summary><h3>C. Deret eksponensial matriks e<sup>At</sup> untuk matriks sederhana</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan definisi deret pangkat eksponensial matriks dan menghitungnya untuk matriks diagonal serta nilpoten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjumlahkan deret e<sup>At</sup> = Σ (At)ᵏ/k! secara tertutup untuk matriks diagonal, nilpoten, dan jumlah komutatif.</p>
<h4>Poin bahasan</h4><p>Definisi deret eksponensial matriks; matriks nilpoten (Nᵐ = 0); sifat e<sup>(B+C)t</sup> = e<sup>Bt</sup>e<sup>Ct</sup> bila BC = CB.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk matriks konstan A ∈ ℝⁿˣⁿ, e<sup>At</sup> = I + At + A²t²/2! + A³t³/3! + … yang konvergen mutlak untuk semua t ∈ ℝ.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur untuk A = λI + N dengan N nilpoten: (1) pastikan λI dan N komutatif; (2) tulis e<sup>At</sup> = e<sup>λt</sup>e<sup>Nt</sup>; (3) potong deret e<sup>Nt</sup> pada pangkat sebelum Nᵐ = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[3, 1], [0, 3]] = 3I + N dengan N = [[0, 1], [0, 0]], berlaku N² = 0. Maka e<sup>At</sup> = e³ᵗ(I + Nt) = [[e³ᵗ, te³ᵗ], [0, e³ᵗ]]. Latihan: hitung e<sup>At</sup> untuk matriks nilpoten orde tiga N = [[0, 1, 0], [0, 0, 1], [0, 0, 0]].</p>
<h4>Batas Cakupan</h4><p>Perhitungan umum e<sup>At</sup> untuk matriks sembarang via dekomposisi Jordan atau Putzer dibahas pada Buku 18.</p>
<h4>Keterkaitan</h4><p>Membuktikan secara langsung bahwa e<sup>At</sup> adalah matriks fundamental utama pada t₀ = 0 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis e<sup>(B+C)t</sup> = e<sup>Bt</sup>e<sup>Ct</sup> untuk dua matriks B dan C yang tidak komutatif (BC ≠ CB).</p>
</details>
<details>
<summary><h3>D. Metode eliminasi aljabar untuk sistem 2×2</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem 2×2 berkoefisien konstan melalui eliminasi satu peubah tanpa memerlukan nilai eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeliminasi satu peubah memakai operator D = d/dt dan menjaga jumlah konstanta bebas tepat dua.</p>
<h4>Poin bahasan</h4><p>Operator diferensial D = d/dt; determinan operator; substitusi balik untuk mencegah konstanta berlebih.</p>
<h4>Definisi &amp; notasi</h4><p>Sistem (D − a)x − by = 0 dan −cx + (D − d)y = 0 dapat direduksi menjadi [(D − a)(D − d) − bc]x = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis sistem dalam notasi D; (2) eliminasi y untuk memperoleh PDB orde dua bagi x; (3) selesaikan x(t); (4) substitusi x(t) ke salah satu persamaan awal yang memuat y tanpa turunan untuk menentukan y(t).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x′ = x + 2y dan y′ = 2x + y, eliminasi memberi x″ − 2x′ − 3x = 0 ⇒ x(t) = c₁e³ᵗ + c₂e⁻ᵗ. Dari y = (x′ − x)/2 diperoleh y(t) = c₁e³ᵗ − c₂e⁻ᵗ, sehingga Φ(t) = [[e³ᵗ, e⁻ᵗ], [e³ᵗ, −e⁻ᵗ]]. Latihan: selesaikan x′ = 4x − y, y′ = 2x + y dengan eliminasi.</p>
<h4>Batas Cakupan</h4><p>Kurang efisien untuk sistem berukuran n ≥ 3; metode eigen pada Buku 18 jauh lebih sistematis.</p>
<h4>Keterkaitan</h4><p>Menjadi alat cek cepat solusi sistem 2×2 pada latihan Bab 13 dan studi kasus Bab 15 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menyelesaikan PDB orde dua untuk x dan y secara terpisah sehingga muncul empat konstanta alih-alih dua konstanta terikat.</p>
</details>
<details>
<summary><h3>E. Sifat e<sup>A(t+s)</sup> dan pembalik e<sup>−At</sup></h3></summary>
<p><strong>Catatan:</strong> Membuktikan sifat grup satu-parameter bagi eksponensial matriks konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan sifat (e<sup>At</sup>)⁻¹ = e<sup>−At</sup> dan e<sup>A(t+s)</sup> = e<sup>At</sup>e<sup>As</sup> untuk menyederhanakan analisis.</p>
<h4>Poin bahasan</h4><p>Grup satu-parameter; invers eksponensial matriks; sifat komutatif Ae<sup>At</sup> = e<sup>At</sup>A.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap matriks konstan A dan bilangan real t, s: e<sup>A(t+s)</sup> = e<sup>At</sup>e<sup>As</sup>, e<sup>A·0</sup> = I, dan (e<sup>At</sup>)⁻¹ = e<sup>−At</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena At dan As selalu komutatif, sifat penjumlahan pangkat berlaku. Akibatnya matriks fundamental utama pada t₀ adalah e<sup>A(t−t₀)</sup> = e<sup>At</sup>e<sup>−At₀</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[0, 1], [−1, 0]], e<sup>At</sup> = [[cos t, sin t], [−sin t, cos t]] adalah matriks rotasi. Maka (e<sup>At</sup>)⁻¹ = e<sup>−At</sup> = [[cos t, −sin t], [sin t, cos t]] = (e<sup>At</sup>)ᵀ. Latihan: verifikasi e<sup>At</sup>e<sup>−At</sup> = I untuk A = [[3, 1], [0, 3]].</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku pada matriks koefisien konstan A; tidak berlaku untuk ∫A(t)dt pada sistem tak otonom kecuali A(t) komutatif dengan integralnya.</p>
<h4>Keterkaitan</h4><p>Langsung digunakan pada rumus solusi MNA Bab 8 dan variasi parameter Buku 19 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menggeneralisasi Φ(t) = e<sup>∫A(s)ds</sup> untuk sistem A(t) sembarang tanpa memeriksa sifat komutatif A(t) dan ∫A(s)ds.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Determinan matriks fundamental</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari Wronskian sistem linier, rumus Abel, dan pengujian kebebasan linear solusi secara cepat.</p>
<details>
<summary><h3>A. Wronskian sistem W(t) = det Φ(t)</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan determinan matriks fundamental sebagai ukuran volume solusi yang dibentuk basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung W(t) untuk sistem 2×2 dan 3×3 serta menafsirkan maknanya secara aljabar.</p>
<h4>Poin bahasan</h4><p>Wronskian sistem W(x⁽¹⁾, …, x⁽ⁿ⁾)(t); determinan matriks n×n; makna tak nol sebagai kebebasan linear.</p>
<h4>Definisi &amp; notasi</h4><p>Diberikan n vektor fungsi x⁽¹⁾, …, x⁽ⁿ⁾, W(t) = det[x⁽¹⁾(t), …, x⁽ⁿ⁾(t)]. Khusus solusi x′ = A(t)x, W(t) ≠ 0 setara dengan kebebasan linear.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) susun solusi sebagai kolom matriks; (2) hitung determinan dengan rumus ad − bc (2×2) atau ekspansi kofaktor (3×3); (3) periksa apakah W(t₀) ≠ 0 pada satu titik t₀ ∈ I.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Φ(t) = [[eᵗ, e⁻²ᵗ], [2eᵗ, −e⁻²ᵗ]], W(t) = −e⁻ᵗ − 2e⁻ᵗ = −3e⁻ᵗ ≠ 0 untuk semua t ∈ ℝ. Latihan: hitung W(t) bagi tiga solusi [[eᵗ, 0, 0], [0, e²ᵗ, e²ᵗ], [0, 0, te²ᵗ]].</p>
<h4>Batas Cakupan</h4><p>Tidak membahas interpretasi geometris volume ruang fase berdimensi tinggi secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menguji validitas setiap matriks fundamental dari Bab 5–6 dan menentukan syarat keunikan solusi (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menganggap W(t) yang bergantung pada t berarti solusi berubah sifat bebas/bergantung linear seiring waktu.</p>
</details>
<details>
<summary><h3>B. Rumus Abel–Liouville untuk sistem</h3></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan diferensial skalar bagi W(t) yang hanya melibatkan jejak (trace) matriks A(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung W(t) pada sembarang titik t tanpa perlu mengetahui solusi eksplisit sistem.</p>
<h4>Poin bahasan</h4><p>Jejak matriks tr A(t) = Σ aᵢᵢ(t); persamaan Abel W′(t) = tr(A(t))W(t); rumus tertutup eksponensial.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus Abel–Liouville: W(t) = W(t₀) exp(∫<sub>t₀</sub><sup>t</sup> tr(A(s)) ds) untuk setiap t, t₀ ∈ I.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jumlahkan seluruh entri diagonal utama A(t) untuk memperoleh tr A(t); (2) integralkan tr A(t) dari t₀ ke t; (3) kalikan eksponensialnya dengan W(t₀).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A(t) = [[t, eᵗ], [sin t, −3t]], tr A(t) = −2t. Bila W(0) = 4, maka W(t) = 4e<sup>−t²</sup> untuk seluruh t ∈ ℝ tanpa pernah menyelesaikan sistemnya! Latihan: cari W(t) untuk A(t) = [[1/t, 2], [−1, 3]] dengan t₀ = 1 dan W(1) = 5.</p>
<h4>Batas Cakupan</h4><p>Hanya menentukan determinan (volume); tidak memberi bentuk individual kolom-kolom Φ(t).</p>
<h4>Keterkaitan</h4><p>Menjadi alat verifikasi otomatis bagi perhitungan Φ(t) di Bab 11, 13, dan 14 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Memakai determinan det A(t) alih-alih jejak tr A(t) di dalam eksponensial rumus Abel.</p>
</details>
<details>
<summary><h3>C. Uji kebebasan linear via evaluasi titik tunggal</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan rumus Abel untuk mempercepat uji kebebasan linear di satu titik t₀ saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa n solusi bebas linear di seluruh I hanya dengan mengecek det Φ(t₀) ≠ 0 di satu titik mudah (biasanya t₀ = 0).</p>
<h4>Poin bahasan</h4><p>Dikotomi W(t) ≡ 0 vs W(t) ≠ 0 di semua t ∈ I; pemilihan titik evaluasi t₀ ∈ I paling sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Karena fungsi eksponensial exp(∫ tr A) tidak pernah bernilai nol, tanda dan kenolan W(t) identik dengan W(t₀).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan A(t) kontinu pada I; (2) pilih t₀ ∈ I termudah (mis. 0 atau 1); (3) hitung W(t₀); (4) jika W(t₀) ≠ 0 maka bebas linear di seluruh I; jika W(t₀) = 0 maka bergantung linear di seluruh I.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sistem dengan A(t) kontinu pada ℝ dan kolom x⁽¹⁾(0) = [1, 2]ᵀ, x⁽²⁾(0) = [3, 5]ᵀ, diperoleh W(0) = 5 − 6 = −1 ≠ 0, sehingga langsung dijamin bebas linear di seluruh ℝ. Latihan: uji apakah x⁽¹⁾(1) = [2, −1, 0]ᵀ, x⁽²⁾(1) = [0, 3, 1]ᵀ, x⁽³⁾(1) = [4, 1, 1]ᵀ bebas linear.</p>
<h4>Batas Cakupan</h4><p>Tidak boleh digunakan pada himpunan vektor fungsi yang belum diverifikasi sebagai solusi sistem homogen x′ = A(t)x.</p>
<h4>Keterkaitan</h4><p>Meringkas langkah pemeriksaan basis solusi pada Bab 13 dan Bab 14 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi W(t₀) di titik singular t₀ ∉ I tempat A(t) tidak kontinu.</p>
</details>
<details>
<summary><h3>D. Hubungan tr A dengan perubahan volume ruang fase</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan tanda tr A(t) dengan apakah paket syarat awal mengembang, menyusut, atau mempertahankan luas/volume.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimpulkan kecenderungan luas/volume solusi dari tanda jejak matriks koefisien.</p>
<h4>Poin bahasan</h4><p>Interpretasi geometris determinan |W(t)|; sistem konservatif (tr A = 0); sistem disipatif (tr A < 0).</p>
<h4>Definisi &amp; notasi</h4><p>Pada sistem 2×2, |W(t)| menyatakan luas jajaran genjang yang direntang oleh dua vektor solusi; pada ℝ³, volume paralelepipedum.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda tr A: jika tr A < 0 maka volume menyusut eksponensial menuju 0; jika tr A = 0 maka volume konstan (aliran tak termampatkan); jika tr A > 0 maka volume mengembang.</p>
<h4>Contoh &amp; latihan</h4><p>Osilator harmonik x₁′ = x₂, x₂′ = −x₁ memiliki tr A = 0 sehingga luas jajaran genjang solusi tetap konstan. Osilator teredam x₁′ = x₂, x₂′ = −x₁ − 0,5x₂ memiliki tr A = −0,5 sehingga luas menyusut sebanding e<sup>−0,5t</sup>. Latihan: tentukan laju penyusutan volume bagi model dua tangki Bab 1.B.</p>
<h4>Batas Cakupan</h4><p>Penyusutan volume tidak otomatis menjamin setiap solusi menuju 0 (mis. satu arah bisa tetap mengembang bila arah lain menyusut lebih cepat).</p>
<h4>Keterkaitan</h4><p>Memberikan jembatan intuitif menuju diagram fase di Buku 18 dan Rumpun 06 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan sistem stabil asimtotik hanya karena tr A < 0 tanpa memeriksa determinan (mis. titik pelana dengan akar 1 dan −5 punya tr = −4 < 0 tetapi tidak stabil!).</p>
</details>
<details>
<summary><h3>E. Verifikasi silang matriks fundamental menggunakan Abel</h3></summary>
<p><strong>Catatan:</strong> Menerapkan rumus Abel sebagai uji integritas hitung saat membangun Φ(t) sistem berkoefisien konstan maupun berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi galat tanda atau koefisien eksponensial dalam Φ(t) dengan membandingkan det Φ(t) dan W(0)e<sup>tr(A)t</sup>.</p>
<h4>Poin bahasan</h4><p>Audit konsistensi determinan; deteksi galat pangkat eksponensial.</p>
<h4>Definisi &amp; notasi</h4><p>Jika Φ(t) dibangun benar untuk A konstan, rasio det Φ(t) / e<sup>tr(A)t</sup> wajib bernilai konstanta tak nol untuk semua t.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) hitung det Φ(t) secara langsung; (2) hitung tr A; (3) bandingkan bentuk eksponensial det Φ(t) terhadap e<sup>tr(A)t</sup>; (4) jika berbeda, cari komponen eksponensial yang salah pada kolom Φ(t).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah draf Φ(t) untuk A = [[2, 1], [3, 0]] (tr A = 2) menghasilkan det Φ(t) = 4eᵗ. Karena eᵗ ≠ e²ᵗ, langsung terdeteksi ada kesalahan nilai eksponensial pada minimal satu kolom! Latihan: audit kandidat Φ(t) = [[e³ᵗ, e⁻ᵗ], [e³ᵗ, −2e⁻ᵗ]] terhadap A = [[2, 1], [2, 1]] (tr A = 3).</p>
<h4>Batas Cakupan</h4><p>Jika det Φ(t) cocok dengan Abel, hal itu adalah syarat perlu tetapi belum syarat cukup (tetap harus cek Φ′ = AΦ).</p>
<h4>Keterkaitan</h4><p>Menjadi langkah kontrol kualitas rutin pada Bab 12, 13, dan 14 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Langsung menyatakan Φ(t) pasti benar hanya karena det Φ(t) cocok dengan rumus Abel tanpa memverifikasi Φ′ = AΦ.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Rumus solusi masalah nilai awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum penyelesaian MNA ke dalam satu rumus matriks universal dan melatih penerapannya pada kasus dengan t₀ = 0 maupun t₀ ≠ 0.</p>
<details>
<summary><h3>A. Penurunan rumus x(t) = Φ(t)Φ(t₀)⁻¹x₀</h3></summary>
<p><strong>Catatan:</strong> Menurunkan rumus tertutup MNA homogen langsung dari solusi umum x(t) = Φ(t)c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menerapkan rumus MNA menggunakan sembarang matriks fundamental Φ(t).</p>
<h4>Poin bahasan</h4><p>Matriks invers pada waktu awal Φ(t₀)⁻¹; sifat komutatif skalar vs tak komutatif matriks.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi unik dari x′ = A(t)x, x(t₀) = x₀ diberikan oleh x(t) = Φ(t)Φ(t₀)⁻¹x₀ untuk setiap matriks fundamental Φ(t) pada I.</p>
<h4>Rumus &amp; prosedur</h4><p>Penurunan: (1) substitusi t = t₀ ke x(t) = Φ(t)c ⇒ x₀ = Φ(t₀)c; (2) kalikan dari kiri dengan Φ(t₀)⁻¹ ⇒ c = Φ(t₀)⁻¹x₀; (3) substitusi kembali ke x(t) = Φ(t)c.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan Φ(t) = [[eᵗ, e⁻ᵗ], [eᵗ, −e⁻ᵗ]] dan x(0) = [4, 2]ᵀ. Maka Φ(0) = [[1, 1], [1, −1]], Φ(0)⁻¹ = ½[[1, 1], [1, −1]], sehingga c = [3, 1]ᵀ dan x(t) = [3eᵗ + e⁻ᵗ, 3eᵗ − e⁻ᵗ]ᵀ. Latihan: hitung solusi bila x(0) = [0, 6]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk sistem homogen; suku tak homogen ditambahkan pada Buku 19.</p>
<h4>Keterkaitan</h4><p>Menjadi bentuk standar yang langsung dipakai dalam perancangan solusi Bab 15 dan Buku 19 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menulis Φ(t₀)⁻¹Φ(t)x₀ (urutan perkalian matriks salah), yang gagal memenuhi persamaan diferensial.</p>
</details>
<details>
<summary><h3>B. Bentuk khusus menggunakan matriks fundamental utama Ψ(t)</h3></summary>
<p><strong>Catatan:</strong> Menyederhanakan rumus MNA menjadi satu kali perkalian x(t) = Ψ(t)x₀ bila Ψ(t₀) = I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan sifat kolom matriks utama sebagai respon terhadap syarat awal satuan.</p>
<h4>Poin bahasan</h4><p>Matriks propagator / operator evolusi Ψ(t, t₀) = Φ(t)Φ(t₀)⁻¹; sifat komposisi Ψ(t₂, t₁)Ψ(t₁, t₀) = Ψ(t₂, t₀).</p>
<h4>Definisi &amp; notasi</h4><p>Kolom ke-j dari Ψ(t, t₀) adalah solusi sistem dengan syarat awal x(t₀) = eⱼ (1 pada komponen ke-j, 0 lainnya).</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah Ψ(t, t₀) tersedia, setiap perubahan data awal x₀ cukup dikalikan langsung: x(t) = Ψ(t, t₀)x₀ tanpa perlu mengulang invers matriks.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk osilator harmonik dengan Ψ(t, 0) = [[cos t, sin t], [−sin t, cos t]] dan x(0) = [3, −4]ᵀ, langsung diperoleh x(t) = [3 cos t − 4 sin t, −3 sin t − 4 cos t]ᵀ. Latihan: gunakan sifat komposisi untuk menghitung x(π) dari x(π/2) = [−4, −3]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak menyimpan keuntungan bila matriks fundamental utama belum pernah dihitung sebelumnya.</p>
<h4>Keterkaitan</h4><p>Digunakan untuk menganalisis sensitivitas terhadap perubahan x₀ di Bab 16 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira Ψ(t, t₀) tetap bernilai I bila t₀ diubah menjadi nilai lain tanpa menggeser atau menormalisasi ulang.</p>
</details>
<details>
<summary><h3>C. Invers matriks 2×2 dan 3×3 dalam penyelesaian MNA</h3></summary>
<p><strong>Catatan:</strong> Menyajikan trik perhitungan invers cepat dan bebas galat untuk sistem berukuran kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Φ(t₀)⁻¹ untuk n = 2 dengan rumus langsung dan n = 3 dengan eliminasi Gauss–Jordan atau kofaktor.</p>
<h4>Poin bahasan</h4><p>Rumus invers 2×2: (1/(ad−bc))[[d, −b], [−c, a]]; metode [Φ(t₀) | I] → [I | Φ(t₀)⁻¹].</p>
<h4>Definisi &amp; notasi</h4><p>Untuk matriks 2×2 M = [[a, b], [c, d]] dengan Δ = ad − bc ≠ 0, inversnya M⁻¹ = (1/Δ)[[d, −b], [−c, a]].</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi hasil invers dengan menghitung M·M⁻¹ = I sebelum mengalikannya dengan x₀. Untuk 3×3, gunakan reduksi baris pada matriks diperbesar.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Φ(0) = [[1, 2, 0], [0, 1, 1], [1, 0, 2]], det = 1(2) − 2(−1) = 4. Baris eliminasi memberi Φ(0)⁻¹ = ¼[[2, −4, 2], [1, 2, −1], [−1, 2, 1]]. Verifikasi: baris 1 × kolom 1 = (2+2+0)/4 = 1. Latihan: hitung invers Φ(0) = [[2, 1], [5, 3]] dan verifikasi hasilnya.</p>
<h4>Batas Cakupan</h4><p>Untuk n ≥ 4 dianjurkan perangkat lunak numerik (NumPy/SciPy/MATLAB) dengan faktorisasi LU.</p>
<h4>Keterkaitan</h4><p>Mengurangi kesalahan aritmatika pada latihan sistem dua dan tiga peubah di Bab 13 dan 14 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi dengan determinan Δ atau lupa menukar tanda entri luar diagonal b dan c.</p>
</details>
<details>
<summary><h3>D. Penyelesaian MNA untuk t₀ ≠ 0 pada sistem tak otonom</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara menghitung Φ(t)Φ(t₀)⁻¹ saat waktu awal bukan nol dan koefisien bergantung pada t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi Φ(t₀) pada t₀ ≠ 0 secara akurat dan menghindari jebakan pergeseran waktu ilegal.</p>
<h4>Poin bahasan</h4><p>Sistem tak otonom; evaluasi numerik/simbolik di t₀; verifikasi syarat awal x(t₀) = x₀.</p>
<h4>Definisi &amp; notasi</h4><p>Ketika A = A(t), sifat Ψ(t, t₀) = Ψ(t − t₀, 0) umumnya tidak berlaku. Wajib menghitung Φ(t)Φ(t₀)⁻¹ secara langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan t₀ berada di interval I tempat semua entri A(t) kontinu; (2) hitung Φ(t₀) dan inversnya; (3) kalikan Φ(t)Φ(t₀)⁻¹x₀; (4) cek ulang x(t₀) = x₀.</p>
<h4>Contoh &amp; latihan</h4><p>Misal Φ(t) = [[t, t²], [1, 2t]] (valid pada t > 0) dengan t₀ = 1 dan x(1) = [3, 4]ᵀ. Maka Φ(1) = [[1, 1], [1, 2]], Φ(1)⁻¹ = [[2, −1], [−1, 1]], sehingga c = [2, 1]ᵀ dan x(t) = [2t + t², 2 + 2t]ᵀ. Cek: x(1) = [3, 4]ᵀ. Latihan: ulangi untuk t₀ = 2 dan x(2) = [6, 5]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup masalah nilai awal yang melibatkan distribusi Dirac (dibahas di Rumpun 04).</p>
<h4>Keterkaitan</h4><p>Diperlukan langsung untuk menyelesaikan sistem koefisien berubah pada Bab 9 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Memakai Φ(t − t₀) untuk sistem tak otonom A(t), padahal pergeseran waktu hanya sah bagi sistem berkoefisien konstan.</p>
</details>
<details>
<summary><h3>E. Daftar periksa validasi solusi akhir MNA</h3></summary>
<p><strong>Catatan:</strong> Menetapkan protokol tiga langkah untuk menjamin solusi MNA bebas kesalahan aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi solusi x(t) secara independen tanpa bergantung pada kunci jawaban.</p>
<h4>Poin bahasan</h4><p>Uji syarat awal x(t₀) = x₀; uji persamaan diferensial x′(t) = A(t)x(t); uji batas domain I.</p>
<h4>Definisi &amp; notasi</h4><p>Sebuah solusi MNA sah jika dan hanya jika ketiga uji terpenuhi serentak pada interval I yang memuat t₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Protokol 3 uji: (1) substitusi t = t₀ dan cocokkan dengan x₀; (2) hitung turunan x′(t) lalu bandingkan dengan A(t)x(t); (3) periksa kontinuitas pada I dan pastikan tidak ada pembagian nol tersembunyi.</p>
<h4>Contoh &amp; latihan</h4><p>Kandidat x(t) = [e²ᵗ + e⁻ᵗ, e²ᵗ − e⁻ᵗ]ᵀ untuk A = [[1, 1], [1, 1]] dan x(0) = [2, 0]ᵀ lolos uji syarat awal, tetapi x′ = [2e²ᵗ − e⁻ᵗ, 2e²ᵗ + e⁻ᵗ]ᵀ ≠ Ax = [2e²ᵗ, 2e²ᵗ]ᵀ — gagal! Latihan: periksa kandidat x(t) = [e²ᵗ + 1, e²ᵗ − 1]ᵀ terhadap sistem dan syarat awal yang sama.</p>
<h4>Batas Cakupan</h4><p>Untuk sistem besar, uji dapat dilakukan secara numerik pada beberapa titik t ∈ I.</p>
<h4>Keterkaitan</h4><p>Menjadi standar pemeriksaan di seluruh latihan Bab 13, 14, 15, dan 18 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Berhenti memverifikasi setelah uji syarat awal cocok, padahal banyak jawaban salah tetap memenuhi x(t₀) = x₀.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Sistem dengan koefisien berubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kerangka matriks fundamental ke sistem x′ = A(t)x yang entri matriksnya bergantung pada waktu t.</p>
<details>
<summary><h3>A. Ciri khusus dan titik singular sistem A(t)</h3></summary>
<p><strong>Catatan:</strong> Membedakan perilaku sistem tak otonom dari sistem konstan dan memetakan titik singularnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi interval eksistensi maksimum dan menjelaskan mengapa eksponensial ∫A(s)ds umumnya gagal.</p>
<h4>Poin bahasan</h4><p>Sistem tak otonom; matriks A(t) kontinu pada I; sifat tak komutatif A(t)A(s) ≠ A(s)A(t).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk sistem x′ = A(t)x dengan A(t) kontinu pada interval terbuka I, seluruh teori ruang solusi dimensi n, Φ(t), dan Abel tetap berlaku penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) temukan seluruh titik diskontinu setiap aᵢⱼ(t); (2) pecah ℝ menjadi interval terbuka kontinu; (3) periksa apakah A(t) dapat ditulis sebagai f(t)·C (konstan dikali skalar) atau matriks segitiga.</p>
<h4>Contoh &amp; latihan</h4><p>Matriks A(t) = [[1/t, 2], [0, −3/(t−1)]] kontinu pada (−∞, 0), (0, 1), dan (1, ∞). Pada t₀ = 0,5, interval solusi hanya (0, 1). Latihan: tentukan apakah A(t) = [[t, 1], [0, 1]] komutatif dengan ∫₀ᵗ A(s)ds.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi titik singular reguler dan deret Frobenius (dibahas pada Rumpun 03).</p>
<h4>Keterkaitan</h4><p>Menunjukkan bahwa konsep Bab 4–8 tetap berlaku utuh meskipun A bergantung pada t (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira fungsi e<sup>∫A(s)ds</sup> selalu menjadi matriks fundamental sistem tak otonom tanpa menguji komutativitas.</p>
</details>
<details>
<summary><h3>B. Sistem Cauchy–Euler orde satu (t·x′ = Ax)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem equidimensional tx′ = Ax melalui substitusi t = eˢ yang mengubahnya menjadi sistem konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi sistem tx′ = Ax menjadi sistem berkoefisien konstan pada variabel baru s = ln t (t > 0).</p>
<h4>Poin bahasan</h4><p>Transformasi logaritmik s = ln t (t > 0); aturan rantai t(dx/dt) = dx/ds; batas domain t > 0 atau t < 0.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk t > 0, definisikan s = ln t dan X(s) = x(eˢ). Karena dX/ds = t·dx/dt, sistem tx′ = Ax berubah menjadi dX/ds = AX.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) batasi domain t > 0 (atau t = −eˢ untuk t < 0); (2) ganti tx′ menjadi dX/ds; (3) bangun matriks fundamental Ψ(s) bagi sistem konstan; (4) kembalikan s = ln t.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem tx′ = [[2, 0], [1, 3]]x berubah menjadi dX/ds = [[2, 0], [1, 3]]X. Kolom pertama (X(0)=e₁): X₁=e²ˢ, X₂=e³ˢ−e²ˢ. Kolom kedua (X(0)=e₂): X₁=0, X₂=e³ˢ. Kembali ke t > 0 memberi Φ(t) = [[t², 0], [t³−t², t³]]. Latihan: verifikasi Φ′(t) = (1/t)AΦ(t) dan hitung Φ(t) untuk t < 0.</p>
<h4>Batas Cakupan</h4><p>Sistem Cauchy–Euler skalar orde tinggi telah tuntas di Buku 06; di sini difokuskan versi sistem matriks.</p>
<h4>Keterkaitan</h4><p>Memperlihatkan cara mengubah kelas sistem koefisien berubah tertentu menjadi sistem konstan (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa syarat t > 0 saat menulis ln t, padahal untuk t < 0 harus menggunakan ln|t|.</p>
</details>
<details>
<summary><h3>C. Kapan Φ(t) = exp(∫A(s)ds) benar-benar berlaku?</h3></summary>
<p><strong>Catatan:</strong> Menetapkan syarat komutativitas yang menjamin rumus eksponensial integral menghasilkan solusi sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji secara langsung apakah A(t) komutatif dengan B(t) = ∫<sub>t₀</sub><sup>t</sup> A(s)ds dan menggunakan rumus eksponensial bila sah.</p>
<h4>Poin bahasan</h4><p>Komutator [A, B] = AB − BA; matriks diagonal dan kombinasi f(t)·A₀; kasus kegagalan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A(t)·B(t) = B(t)·A(t) untuk setiap t ∈ I dengan B(t) = ∫<sub>t₀</sub><sup>t</sup> A(s)ds, maka d/dt(e<sup>B(t)</sup>) = A(t)e<sup>B(t)</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung B(t) = ∫<sub>t₀</sub><sup>t</sup> A(s)ds; (2) hitung AB − BA; (3) jika nol di seluruh I, terapkan Φ(t) = e<sup>B(t)</sup>; (4) jika tidak nol, gunakan metode lain (reduksi, segitiga, atau numerik).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A(t) = f(t)·[[0, 1], [−1, 0]], B(t) = F(t)·[[0, 1], [−1, 0]] dengan F′ = f. Jelas AB = BA, sehingga Φ(t) = [[cos F(t), sin F(t)], [−sin F(t), cos F(t)]]. Latihan: tunjukkan bahwa A(t) = [[1, t], [0, 1]] gagal komutatif dengan B(t) pada t₀ = 0.</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup kondisi cukup klasik; ekspansi Magnus umum berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menjawab tuntas kesalahan umum paling sering pada sistem tak otonom (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Langsung memakai e<sup>B(t)</sup> untuk matriks segitiga atas berkoefisien t tanpa mengecek AB − BA = 0.</p>
</details>
<details>
<summary><h3>D. Menyelesaikan sistem segitiga berkoefisien waktu</h3></summary>
<p><strong>Catatan:</strong> Menerapkan faktor integrasi skalar berurutan pada sistem segitiga dengan entri fungsi t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh matriks fundamental eksak bagi sistem 2×2 segitiga atas atau bawah berkoefisien t.</p>
<h4>Poin bahasan</h4><p>Faktor integrasi μ(t) = exp(∫p(t)dt); penyelesaian mundur dari persamaan terisolasi.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x₂′ = a₂₂(t)x₂ dan x₁′ = a₁₁(t)x₁ + a₁₂(t)x₂, keduanya dapat diintegralkan secara eksak dengan rumus PDB orde satu linier.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) selesaikan x₂(t) untuk syarat awal [1, 0]ᵀ dan [0, 1]ᵀ; (2) substitusikan masing-masing x₂(t) ke persamaan x₁′; (3) selesaikan dengan faktor integrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x₁′ = −x₁ + tx₂ dan x₂′ = x₂ dengan t₀ = 0: kolom 1 (x(0)=e₁) memberi x₂ = 0, x₁ = e⁻ᵗ. Kolom 2 (x(0)=e₂) memberi x₂ = eᵗ, lalu (eᵗx₁)′ = te²ᵗ ⇒ eᵗx₁ = (2t−1)e²ᵗ/4 + 1/4, sehingga x₁ = (2t−1)eᵗ/4 + e⁻ᵗ/4. Latihan: verifikasi x₁(0) = 0 dan x₁′(t) = −x₁ + tx₂.</p>
<h4>Batas Cakupan</h4><p>Solusi dapat memuat integral tak elementer bila entri matriksnya rumit (mis. e<sup>t²</sup>).</p>
<h4>Keterkaitan</h4><p>Menghubungkan keterampilan PDB orde satu linier (Rumpun 01) dengan sistem matriks Bab 5–8 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira koefisien t pada entri luar diagonal tidak dapat diselesaikan eksak hanya karena A(t) tidak komutatif.</p>
</details>
<details>
<summary><h3>E. Pengantar teori Floquet untuk sistem periodik</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan konsep matriks monodromi pada sistem berkoefisien periodik A(t + T) = A(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami definisi matriks monodromi M = Φ(0)⁻¹Φ(T) dan menafsirkan pengali Floquet dasar.</p>
<h4>Poin bahasan</h4><p>Periode T > 0; matriks monodromi M; sifat Φ(t + T) = Φ(t)M; kaitan solusi periodik dengan nilai eigen M = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A(t + T) = A(t), maka setiap solusi bergeser x(t + T) juga merupakan solusi sistem yang sama. Dengan demikian Φ(t + T) = Φ(t)M untuk matriks konstanta tak singular M.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: (1) tentukan periode terkecil T > 0 sehingga A(t + T) = A(t); (2) definisikan M = Φ(0)⁻¹Φ(T); (3) amati bahwa x(t + kT) = Φ(t)MᵏΦ(0)⁻¹x₀.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem skalar x′ = (cos t)x (periode T = 2π), Φ(t) = e<sup>sin t</sup>. Maka M = Φ(0)⁻¹Φ(2π) = e⁰/e⁰ = 1, sehingga seluruh solusi periodik berperiode 2π. Latihan: hitung matriks monodromi bagi x₁′ = (1 + cos t)x₁, x₂′ = −x₂ pada T = 2π.</p>
<h4>Batas Cakupan</h4><p>Teorema dekomposisi penuh Floquet dan perhitungan logaritma matriks M berada di luar cakupan buku pengantar ini.</p>
<h4>Keterkaitan</h4><p>Menjadi wawasan lanjutan yang menjembatani sistem tak otonom dengan sistem dinamik periodik di Rumpun 06 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira matriks A(t) yang periodik selalu menghasilkan solusi x(t) yang periodik; padahal M ≠ I dapat menyebabkan pertumbuhan eksponensial.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Menafsirkan solusi sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan ekspresi aljabar vektor x(t) menjadi perilaku fisis setiap peubah, keseimbangan, dan perbandingan skala waktu.</p>
<details>
<summary><h3>A. Membaca komponen x₁(t) dan x₂(t) sebagai kurva waktu</h3></summary>
<p><strong>Catatan:</strong> Memisahkan setiap baris vektor solusi x(t) untuk membaca perilaku masing-masing peubah terhadap waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguraikan solusi matriks ke dalam fungsi skalar dan mengidentifikasi titik potong, ekstrem lokal, serta arah asimtotik.</p>
<h4>Poin bahasan</h4><p>Pembacaan per baris; laju pertumbuhan/peluruhan tiap suku eksponensial; titik puncak lokal via xᵢ′(t) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x(t) = [x₁(t), x₂(t)]ᵀ, grafik waktu memplot masing-masing komponen terhadap sumbu horizontal t pada domain yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis eksplisit x₁(t) dan x₂(t); (2) hitung nilai awal pada t = 0; (3) tentukan tanda turunan awal xᵢ′(0) dari sistem; (4) periksa perilaku limit saat t → ∞.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x₁(t) = 10e<sup>−0,1t</sup> − 10e<sup>−0,5t</sup>, nilai awal x₁(0) = 0, laju awal x₁′(0) = 4 > 0, dan puncak tercapai saat e<sup>−0,1t</sup> = 5e<sup>−0,5t</sup> ⇒ t = (ln 5)/0,4 ≈ 4,02 satuan waktu dengan nilai puncak ≈ 5,35. Latihan: cari waktu dan nilai maksimum untuk x₂(t) = 20(e<sup>−0,2t</sup> − e<sup>−0,6t</sup>).</p>
<h4>Batas Cakupan</h4><p>Kurva lintasan pada bidang fase (x₁ vs x₂) dibahas lebih dalam pada Buku 18 dan Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Membekali interpretasi fisis bagi soal tangki Bab 15 dan aliran antar ruang Bab 18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira waktu puncak x₁(t) dan x₂(t) selalu terjadi bersamaan, padahal keduanya biasanya bergeser fase.</p>
</details>
<details>
<summary><h3>B. Menentukan konstanta waktu dan laju dominan</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi suku eksponensial yang bertahan paling lama saat t membesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan konstanta waktu τᵢ = 1/|λᵢ| dari setiap suku eksponensial negatif dalam solusi homogen.</p>
<h4>Poin bahasan</h4><p>Konstanta waktu τ; mode cepat vs mode lambat; perilaku transien vs jangka panjang.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk suku e<sup>−αt</sup> dengan α > 0, konstanta waktu adalah τ = 1/α, yaitu waktu hingga amplitudo menyusut menjadi 1/e ≈ 36,8% dari nilai awalnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) daftar seluruh eksponensial negatif e<sup>−αᵢt</sup>; (2) hitung τᵢ = 1/αᵢ; (3) mode dengan α terkecil (τ terbesar) mendominasi saat t > 3τ_cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x(t) = 5e<sup>−0,05t</sup> + 20e<sup>−2t</sup>, mode cepat memiliki τ₁ = 0,5 dan mode lambat τ₂ = 20. Pada t = 5, mode cepat tinggal 20e<sup>−10</sup> ≈ 0,0009, sedangkan mode lambat masih 5e<sup>−0,25</sup> ≈ 3,89. Latihan: bandingkan τ untuk x₁(t) = 8e<sup>−0,1t</sup> − 3e<sup>−0,4t</sup> pada t = 10.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem berkoefisien konstan dengan eksponensial real negatif.</p>
<h4>Keterkaitan</h4><p>Digunakan dalam Bab 16 untuk menaksir kecepatan konvergensi menuju keseimbangan (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira suku dengan koefisien awal paling besar (20) selalu mendominasi pada waktu besar, padahal laju peluruhannyalah yang menentukan.</p>
</details>
<details>
<summary><h3>C. Besaran kekal dan kombinasi invarian linear</h3></summary>
<p><strong>Catatan:</strong> Mencari kombinasi linear vᵀx(t) yang bernilai konstan sepanjang seluruh lintasan solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa syarat kekekalan vᵀA = 0 dan memakainya untuk mereduksi dimensi sistem atau memeriksa hasil.</p>
<h4>Poin bahasan</h4><p>Hukum kekekalan linear; vektor kiri nol vᵀA = 0; jumlah massa atau energi total konstan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika terdapat vektor konstanta tak nol v sehingga vᵀA = 0ᵀ, maka d/dt(vᵀx) = vᵀAx = 0, sehingga vᵀx(t) = vᵀx₀ untuk semua t.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa jumlah kolom matriks A atau cari vektor v yang menyelesaikan Aᵀv = 0; (2) bentuk besaran total H(t) = vᵀx(t); (3) gunakan H(t) = H(0) untuk mengecek konsistensi solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem tertutup A = [[−0,2, 0,1], [0,2, −0,1]] memiliki jumlah tiap kolom sama dengan 0, sehingga v = [1, 1]ᵀ memenuhi vᵀA = 0ᵀ dan total zat x₁(t) + x₂(t) = x₁(0) + x₂(0) konstan selamanya! Latihan: cari besaran kekal untuk A = [[−3, 1, 2], [2, −1, −1], [1, 0, −1]].</p>
<h4>Batas Cakupan</h4><p>Besaran kekal kuadratik (seperti energi mekanik ½mv² + ½kx²) dibahas pada kajian sistem konservatif Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Sangat berguna untuk memvalidasi neraca massa sistem tertutup pada Bab 15 dan 18 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan entri baris (Av = 0) alih-alih entri kolom (Aᵀv = 0) saat mencari hukum kekekalan total zat.</p>
</details>
<details>
<summary><h3>D. Menafsirkan perilaku jangka panjang saat t → ∞</h3></summary>
<p><strong>Catatan:</strong> Menentukan apakah solusi meluruh ke nol, mendekati keseimbangan konstan, berosilasi, atau tumbuh tak terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan perilaku limit x(t) untuk t → ∞ berdasarkan suku-suku dalam matriks fundamental.</p>
<h4>Poin bahasan</h4><p>Limit per komponen; stabilitas praktis; divergensi eksponensial; osilasi harmonik murni.</p>
<h4>Definisi &amp; notasi</h4><p>Limit vektor lim<sub>t→∞</sub> x(t) = L berarti setiap komponen memenuhi lim<sub>t→∞</sub> xᵢ(t) = Lᵢ.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda bagian real setiap eksponensial: semua negatif → menuju 0; ada nol sederhana dan sisanya negatif → menuju keseimbangan konstan; ada positif dengan koefisien tak nol → divergen.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x₁(t) = 3 + 2e<sup>−t</sup> dan x₂(t) = 6 − 4e<sup>−t</sup> (dari sistem tertutup dengan jumlah tetap 9), saat t → ∞ diperoleh keseimbangan [3, 6]ᵀ. Latihan: tentukan limit t → ∞ bagi x(t) = [4e<sup>−2t</sup> cos 3t, −4e<sup>−2t</sup> sin 3t]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Klasifikasi lengkap titik setimbang berdasarkan nilai eigen disajikan pada Buku 18.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pengambilan keputusan praktis pada studi kasus Bab 16–18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan koefisien nol pada mode tak stabil, atau mengira cos 3t memiliki limit tunggal saat t → ∞.</p>
</details>
<details>
<summary><h3>E. Memeriksa konsistensi tanda fisis dan nonnegativitas</h3></summary>
<p><strong>Catatan:</strong> Memastikan solusi model besaran fisis (massa, konsentrasi, populasi) tidak menghasilkan nilai negatif yang mustahil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan struktur matriks Metzler (entri luar diagonal ≥ 0) untuk memverifikasi nonnegativitas solusi.</p>
<h4>Poin bahasan</h4><p>Matriks Metzler (aᵢⱼ ≥ 0 untuk i ≠ j); syarat awal nonnegatif x₀ ≥ 0; daerah invariansi kuadran positif.</p>
<h4>Definisi &amp; notasi</h4><p>Pada model kompartemen yang valid secara fisis, seluruh laju transfer dari kompartemen j ke i (i ≠ j) bersifat nonnegatif (aᵢⱼ ≥ 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) pastikan seluruh aᵢⱼ ≥ 0 untuk i ≠ j; (2) pastikan x₀ ≥ 0; (3) periksa apakah pada batas xᵢ = 0 berlaku xᵢ′ ≥ 0 sehingga lintasan tak pernah menembus ke nilai negatif.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem Q₁′ = −0,05Q₁ + 0,02Q₂ dan Q₂′ = 0,02Q₁ − 0,05Q₂, jika Q₁ = 0 dan Q₂ ≥ 0 maka Q₁′ = 0,02Q₂ ≥ 0. Jadi massa garam tidak pernah menjadi negatif! Latihan: temukan kesalahan tanda fisis pada model yang menulis Q₁′ = −0,05Q₁ − 0,02Q₂.</p>
<h4>Batas Cakupan</h4><p>Osilator mekanik atau arus listrik bolak-balik memang boleh bertanda negatif; uji ini khusus bagi besaran tak negatif.</p>
<h4>Keterkaitan</h4><p>Menjadi pagar mutu utama saat membangun model tangki Bab 15 dan aliran antar ruang Bab 18 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Langsung menerima solusi numerik negatif untuk massa atau konsentrasi tanpa memeriksa kembali tanda matriks kopling.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Tabel fungsi fundamental</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola matriks fundamental utama Φ(t) dan e<sup>At</sup> sebagai referensi cepat saat menyelesaikan sistem baku.</p>
<details>
<summary><h3>A. Tabel matriks fundamental sistem diagonal dan skalar</h3></summary>
<p><strong>Catatan:</strong> Menyusun referensi cepat untuk sistem tak terkopel dan sistem kelipatan identitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan langsung e<sup>At</sup> untuk matriks skalar aI dan matriks diagonal diag(λ₁, …, λₙ).</p>
<h4>Poin bahasan</h4><p>Matriks skalar; matriks diagonal; determinan e<sup>(λ₁+…+λₙ)t</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A = diag(λ₁, …, λₙ), berlaku e<sup>At</sup> = diag(e<sup>λ₁t</sup>, …, e<sup>λₙt</sup>) dengan Φ(0) = I.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan setiap entri diagonal dengan t lalu eksponensialkan; seluruh entri luar diagonal tetap nol.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = diag(−3, 0, 2), e<sup>At</sup> = diag(e<sup>−3t</sup>, 1, e<sup>2t</sup>) dan W(t) = e<sup>−t</sup>. Latihan: tuliskan matriks fundamental utama untuk A = diag(4, −4, −1) pada t₀ = 1.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku bila seluruh entri luar diagonal nol.</p>
<h4>Keterkaitan</h4><p>Menjadi baris dasar tabel fungsi fundamental yang dirujuk Bab 13 dan 14 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengisi entri luar diagonal e<sup>At</sup> dengan e<sup>0</sup> = 1 alih-alih angka 0.</p>
</details>
<details>
<summary><h3>B. Tabel matriks fundamental sistem rotasi dan spiral</h3></summary>
<p><strong>Catatan:</strong> Merangkum e<sup>At</sup> bagi matriks blok 2×2 berbentuk [[α, β], [−β, α]].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca langsung parameter laju peluruhan α dan frekuensi sudut β dari matriks blok 2×2.</p>
<h4>Poin bahasan</h4><p>Matriks rotasi-skala; fungsi trigonometri cos βt dan sin βt; faktor amplop e<sup>αt</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A = [[α, β], [−β, α]] dengan β ≠ 0, berlaku e<sup>At</sup> = e<sup>αt</sup>[[cos βt, sin βt], [−sin βt, cos βt]].</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi tanda: entri (1,2) positif (+β) berpadanan dengan +sin βt; entri (2,1) negatif (−β) berpadanan dengan −sin βt. Determinannya e<sup>2αt</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−1, 3], [−3, −1]], e<sup>At</sup> = e<sup>−t</sup>[[cos 3t, sin 3t], [−sin 3t, cos 3t]]. Pada t = π/6, e<sup>Aπ/6</sup> = e<sup>−π/6</sup>[[0, 1], [−1, 0]]. Latihan: tuliskan e<sup>At</sup> untuk A = [[0, −2], [2, 0]].</p>
<h4>Batas Cakupan</h4><p>Pembahasan akar kompleks umum non-kanonik dibahas pada Buku 18.</p>
<h4>Keterkaitan</h4><p>Mempercepat penyelesaian osilator listrik dan mekanik di Bab 13 dan 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menukar tanda sin βt pada posisi (1,2) dan (2,1) sehingga turunan Φ′(0) tidak sama dengan A.</p>
</details>
<details>
<summary><h3>C. Tabel matriks fundamental sistem nilpoten dan blok geser</h3></summary>
<p><strong>Catatan:</strong> Merangkum e<sup>At</sup> untuk matriks berstruktur Jordan 2×2 dan 3×3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan e<sup>At</sup> secara langsung untuk blok Jordan [[λ, 1], [0, λ]] dan ukuran 3×3.</p>
<h4>Poin bahasan</h4><p>Blok geser Jordan; deret terpotong; suku polinomial t dan t²/2.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A = [[λ, 1], [0, λ]], e<sup>At</sup> = e<sup>λt</sup>[[1, t], [0, 1]]. Untuk 3×3 [[λ, 1, 0], [0, λ, 1], [0, 0, λ]], e<sup>At</sup> = e<sup>λt</sup>[[1, t, t²/2], [0, 1, t], [0, 0, 1]].</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan sifat A = λI + N dengan N superdiagonal bernilai 1, lalu kalikan e<sup>λt</sup> dengan Σ (Nt)ᵏ/k!.</p>
<h4>Contoh &amp; latihan</h4><p>Jika A = [[−2, 3], [0, −2]], maka N = [[0, 3], [0, 0]] sehingga e<sup>At</sup> = e<sup>−2t</sup>[[1, 3t], [0, 1]]. Latihan: hitung e<sup>At</sup> untuk matriks 3×3 dengan λ = 1 dan entri superdiagonal 2.</p>
<h4>Batas Cakupan</h4><p>Konstruksi vektor eigen tergeneralisasi untuk mengubah matriks umum menjadi blok Jordan dibahas di Buku 18.</p>
<h4>Keterkaitan</h4><p>Melengkapi tabel referensi Bab 11 dan mempercepat verifikasi Bab 14 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa faktor 1/2! pada entri sudut kanan atas (1,3) blok Jordan 3×3.</p>
</details>
<details>
<summary><h3>D. Tabel matriks fundamental sistem segitiga atas 2×2 berbeda diagonal</h3></summary>
<p><strong>Catatan:</strong> Menyediakan rumus tertutup cepat bagi [[a, c], [0, b]] dengan a ≠ b.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai rumus tertutup matriks segitiga atas untuk mengecek solusi tanpa integrasi ulang.</p>
<h4>Poin bahasan</h4><p>Fungsi beda eksponensial (e<sup>bt</sup> − e<sup>at</sup>)/(b − a); limit saat b → a.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A = [[a, c], [0, b]] dengan a ≠ b, berlaku e<sup>At</sup> = [[e<sup>at</sup>, c(e<sup>bt</sup> − e<sup>at</sup>)/(b − a)], [0, e<sup>bt</sup>]].</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan a, b, c ke entri (1,2). Periksa bahwa saat t = 0 entri (1,2) = 0 dan turunannya di t = 0 tepat sama dengan c.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[1, 6], [0, 4]], e<sup>At</sup> = [[e<sup>t</sup>, 2(e<sup>4t</sup> − e<sup>t</sup>)], [0, e<sup>4t</sup>]]. Verifikasi: entri (1,2)′ = 8e<sup>4t</sup> − 2e<sup>t</sup> = 1·2(e<sup>4t</sup> − e<sup>t</sup>) + 6e<sup>4t</sup>. Latihan: gunakan rumus untuk A = [[−1, 5], [0, −3]].</p>
<h4>Batas Cakupan</h4><p>Saat a = b penyebut menjadi nol; gunakan rumus blok geser pada Subbab C.</p>
<h4>Keterkaitan</h4><p>Mempercepat pemeriksaan soal-soal latihan sistem segitiga Bab 13 dan 15 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Membalik tanda pembilang menjadi e<sup>at</sup> − e<sup>bt</sup> tanpa membalik penyebut menjadi a − b.</p>
</details>
<details>
<summary><h3>E. Ringkasan entri nilai awal dan verifikasi tabel</h3></summary>
<p><strong>Catatan:</strong> Mengikat keempat subbab tabel dengan protokol verifikasi cepat pada t = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan setiap baris tabel memenuhi Φ(0) = I, Φ′(0) = A, dan det Φ(t) = e<sup>tr(A)t</sup>.</p>
<h4>Poin bahasan</h4><p>Tiga cek cepat matriks fundamental utama: nilai di 0, turunan di 0, dan rumus Abel.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap entri tabel dalam bab ini adalah matriks fundamental utama pada t₀ = 0, yaitu e<sup>At</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) substitusi t = 0 dan pastikan hasilnya I; (2) hitung Φ′(0) dan pastikan hasilnya A; (3) hitung det Φ(t) dan pastikan sama dengan e<sup>tr(A)t</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 3], [−3, −1]] (Subbab B), Φ(0) = I, Φ′(0) = [[−1, 3], [−3, −1]] = A, dan det Φ(t) = e<sup>−2t</sup> = e<sup>tr(A)t</sup>. Latihan: jalankan tiga cek cepat pada hasil latihan Subbab D.</p>
<h4>Batas Cakupan</h4><p>Tiga cek cepat adalah syarat perlu praktis; untuk verifikasi mutlak tetap periksa Φ′(t) = AΦ(t) untuk semua t.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 sekaligus menjadi pedoman audit pribadi pada Bab 12 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menghafal rumus tabel tanpa menguji Φ′(0) = A sehingga salah tanda di entri luar diagonal luput terdeteksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum formulasi matriks</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis jebakan paling sering terjadi saat menyusun matriks koefisien, syarat awal, dan manipulasi matriks fundamental beserta cara memperbaikinya.</p>
<details>
<summary><h3>A. Salah menyusun urutan peubah pada matriks A</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan dampak penukaran urutan suku terhadap entri matriks dan cara mencegahnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki kesalahan akibat ketidakselarasan kolom peubah saat menulis A.</p>
<h4>Poin bahasan</h4><p>Tabel penjajaran peubah; pemeriksaan baris demi baris; kasus matriks transpos tak sengaja.</p>
<h4>Definisi &amp; notasi</h4><p>Pada xᵢ′ = Σ aᵢⱼxⱼ, indeks baris i menyatakan persamaan dan indeks kolom j menyatakan peubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi: (1) buat header kolom x₁, x₂, …, xₙ di atas draf matriks; (2) tulis koefisien eksplisit 0 untuk peubah yang tidak muncul; (3) uraikan kembali Ax untuk memeriksa kecocokan dengan soal asli.</p>
<h4>Contoh &amp; latihan</h4><p>Persamaan x₁′ = 3x₂ − x₁ dan x₂′ = 4x₁ + 2x₂ sering salah ditulis sebagai [[3, −1], [4, 2]] (baris pertama tertukar!). Bentuk benar adalah [[−1, 3], [4, 2]]. Latihan: temukan dan perbaiki kesalahan serupa pada u′ = 5w − u, v′ = 2u + v, w′ = −3v.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas kesalahan penulisan matriks; bukan kesalahan aljabar eliminasi.</p>
<h4>Keterkaitan</h4><p>Berlaku preventif bagi seluruh latihan Bab 13–15 dan 18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Membaca koefisien dari kiri ke kanan tanpa memperhatikan nama peubah yang melekat pada koefisien tersebut.</p>
</details>
<details>
<summary><h3>B. Lupa menerapkan syarat awal atau salah posisi waktu t₀</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kesalahan ketika konstanta integrasi dibiarkan tak ditentukan atau t₀ dianggap selalu nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi ketidaksesuaian MNA dan memperbaiki vektor konstanta c = Φ(t₀)⁻¹x₀.</p>
<h4>Poin bahasan</h4><p>Waktu awal t₀ ≠ 0; pencocokan vektor x(t₀) = x₀; sisa konstanta bebas cᵢ.</p>
<h4>Definisi &amp; notasi</h4><p>Jawaban akhir MNA tidak boleh lagi memuat parameter bebas c₁, …, cₙ.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi: (1) pastikan tidak ada huruf cᵢ tersisa; (2) evaluasi jawaban pada t₀ persis sebagaimana tertulis di soal; (3) jika tidak sama dengan x₀, hitung ulang c = Φ(t₀)⁻¹x₀.</p>
<h4>Contoh &amp; latihan</h4><p>Pada MNA dengan x(2) = [1, 0]ᵀ, substitusi t = 0 memberi konstanta keliru dan x(2) meleset jauh. Bentuk wajib ialah c = Φ(2)⁻¹[1, 0]ᵀ. Latihan: perbaiki jawaban x(t) = [eᵗ + e⁻ᵗ, eᵗ − e⁻ᵗ]ᵀ yang seharusnya memenuhi x(1) = [2, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Bila soal hanya meminta solusi umum, konstanta cᵢ justru wajib dipertahankan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan langsung dengan protokol verifikasi Bab 8.E (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan setiap masalah nilai awal selalu dimulai pada t₀ = 0.</p>
</details>
<details>
<summary><h3>C. Salah tanda koefisien dan arah aliran</h3></summary>
<p><strong>Catatan:</strong> Menangani kesalahan tanda minus pada persamaan neraca massa, pegas–massa, atau sistem adjoin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit tanda setiap suku diagonal (keluar/redaman) dan luar diagonal (masuk/kopling).</p>
<h4>Poin bahasan</h4><p>Konvensi tanda masuk (+) vs keluar (−); pemeriksaan kesetimbangan debit; tanda gaya pemulih.</p>
<h4>Definisi &amp; notasi</h4><p>Pada model kompartemen, laju keluar dari tangki i selalu menyumbang tanda negatif pada aᵢᵢ, sedangkan aliran masuk dari tangki j ke i menyumbang tanda positif pada aᵢⱼ.</p>
<h4>Rumus &amp; prosedur</h4><p>Audit tanda: (1) periksa seluruh entri diagonal model peluruhan (harus ≤ 0); (2) periksa seluruh entri luar diagonal model kompartemen (harus ≥ 0); (3) periksa jumlah kolom untuk sistem tertutup (harus 0).</p>
<h4>Contoh &amp; latihan</h4><p>Jika 3 L/menit mengalir dari tangki 1 (V₁ = 50 L) ke tangki 2 (V₂ = 100 L), suku tangki 1 adalah −(3/50)Q₁ = −0,06Q₁ dan suku masuk tangki 2 adalah +0,06Q₁ (tetap memakai V₁ = 50, bukan V₂ = 100!). Latihan: audit tanda sistem Q₁′ = −0,04Q₁ + 0,04Q₂, Q₂′ = 0,04Q₁ − 0,08Q₂.</p>
<h4>Batas Cakupan</h4><p>Pada sistem mekanik/listrik, koefisien luar diagonal dapat bernilai negatif secara alami.</p>
<h4>Keterkaitan</h4><p>Sangat penting sebelum menyelesaikan Bab 15 dan Bab 18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Membagi aliran keluar tangki 1 dengan volume tangki tujuan V₂ alih-alih volume tangki asal V₁.</p>
</details>
<details>
<summary><h3>D. Kesalahan urutan perkalian matriks tak komutatif</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki kekeliruan saat mengalikan invers matriks atau matriks konstanta dari sisi yang salah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan perkalian kiri vs kanan pada rumus x = Φ(t)Φ(t₀)⁻¹x₀, y′ = P⁻¹APy, dan Φ₂ = Φ₁C.</p>
<h4>Poin bahasan</h4><p>Ketakkomutatifan matriks AB ≠ BA; urutan asosiatif; pembatalan sisi kiri vs kanan.</p>
<h4>Definisi &amp; notasi</h4><p>Pada aljabar matriks, A⁻¹(AB) = B tetapi A⁻¹(BA) umumnya ≠ B.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan aturan sisi: untuk membatalkan faktor di sisi kiri kalikan inversnya di sisi kiri; untuk membatalkan faktor di sisi kanan kalikan inversnya di sisi kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Dari x₀ = Φ(t₀)c, Φ(t₀) ada di sebelah kiri c, sehingga Φ(t₀)⁻¹ harus dikalikan di sebelah kiri x₀: c = Φ(t₀)⁻¹x₀. Latihan: tunjukkan mengapa e<sup>At</sup>e<sup>Bt</sup> ≠ e<sup>Bt</sup>e<sup>At</sup> untuk A = [[1, 0], [0, 0]] dan B = [[0, 1], [0, 0]].</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku perkalian matriks berdimensi sama; perkalian skalar tetap komutatif.</p>
<h4>Keterkaitan</h4><p>Memperkuat akurasi aljabar pada Bab 2.D, 5.B, 5.E, dan 8.A (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Memindahkan matriks melewati tanda sama dengan layaknya bilangan skalar biasa.</p>
</details>
<details>
<summary><h3>E. Prosedur perbaikan terstruktur ketika audit gagal</h3></summary>
<p><strong>Catatan:</strong> Menyusun alur diagnosa lima langkah untuk melokalisasi kesalahan dalam satu penyelesaian sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak sumber kesalahan secara sistematis mulai dari formulasi A hingga verifikasi x(t).</p>
<h4>Poin bahasan</h4><p>Urutan audit balik: MNA → Abel → Φ′ = AΦ → invers Φ(t₀)⁻¹ → model fisis.</p>
<h4>Definisi &amp; notasi</h4><p>Pengujian berlapis mempercepat deteksi tanpa mengulang seluruh perhitungan dari awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan 5 langkah: (1) uji apakah jawaban cocok dengan x(t₀) = x₀; (2) uji x′ = Ax secara komponen; (3) uji W(t) terhadap rumus Abel; (4) periksa invers Φ(t₀)Φ(t₀)⁻¹ = I; (5) periksa kembali penulisan A dari soal.</p>
<h4>Contoh &amp; latihan</h4><p>Jika x(0) = x₀ gagal tetapi x′ = Ax benar, kesalahan pasti ada pada langkah perhitungan c = Φ(0)⁻¹x₀, bukan pada pembentukan Φ(t)! Latihan: identifikasi langkah yang salah bila W(t) = 2e³ᵗ padahal tr A = 4.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian analitik untuk teorema umum.</p>
<h4>Keterkaitan</h4><p>Menjadi penutup diagnostik sebelum masuk ke blok latihan penuh Bab 13 dan 14 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menghapus seluruh pekerjaan dan mengulang dari nol padahal hanya terjadi satu kesalahan tanda pada perkalian akhir.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Latihan sistem dua peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan terstruktur khusus sistem 2×2 mulai dari homogen, MNA, campuran, hingga pembahasan audit penuh.</p>
<details>
<summary><h3>A. Latihan sistem homogen diagonal dan segitiga 2×2</h3></summary>
<p><strong>Catatan:</strong> Melatih pembentukan matriks fundamental Φ(t) tanpa memerlukan teori eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dan memverifikasi empat variasi sistem homogen 2×2 dasar.</p>
<h4>Poin bahasan</h4><p>Substitusi mundur; kombinasi linear basis; cek Wronskian.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap sistem 2×2 memiliki tepat dua solusi bebas linear yang membentuk Φ(t) berukuran 2×2.</p>
<h4>Rumus &amp; prosedur</h4><p>Bangun dua kolom solusi dari syarat awal e₁ dan e₂, cek det Φ(t) = e<sup>tr(A)t</sup>, lalu nyatakan solusi umum Φ(t)c.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: x₁′ = −2x₁, x₂′ = 5x₂ memberi Φ(t) = [[e<sup>−2t</sup>, 0], [0, e<sup>5t</sup>]], W(t) = e<sup>3t</sup>. Soal 2: x₁′ = 3x₁ + 2x₂, x₂′ = x₂ memberi Φ(t) = [[e<sup>3t</sup>, e<sup>3t</sup> − e<sup>t</sup>], [0, e<sup>t</sup>]], W(t) = e<sup>4t</sup>. Latihan mandiri: selesaikan x₁′ = −x₁, x₂′ = 4x₁ − x₂.</p>
<h4>Batas Cakupan</h4><p>Sistem non-segitiga dengan nilai eigen kompleks dibahas penuh di Buku 18.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung materi Bab 5–7 pada ukuran terkecil (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa memverifikasi apakah Φ′(0) = A setelah menuliskan matriks fundamental.</p>
</details>
<details>
<summary><h3>B. Latihan masalah nilai awal 2×2 dengan t₀ = 0 dan t₀ ≠ 0</h3></summary>
<p><strong>Catatan:</strong> Melatih penggunaan rumus x(t) = Φ(t)Φ(t₀)⁻¹x₀ pada variasi waktu awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan solusi unik MNA 2×2 secara cepat dan tepat.</p>
<h4>Poin bahasan</h4><p>Evaluasi Φ(t₀); invers 2×2; verifikasi dua syarat awal.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi unik x(t) memenuhi x(t₀) = x₀ sekaligus x′(t) = Ax(t).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung c = Φ(t₀)⁻¹x₀ atau gunakan pergeseran waktu τ = t − t₀ bila A konstan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[0, 1], [−4, 0]] dengan x(0) = [2, −4]ᵀ, Ψ(t) = [[cos 2t, ½ sin 2t], [−2 sin 2t, cos 2t]] sehingga x(t) = [2 cos 2t − 2 sin 2t, −4 sin 2t − 4 cos 2t]ᵀ. Latihan: selesaikan MNA x(π/4) = [1, 2]ᵀ untuk sistem yang sama.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup sistem dengan gaya pemaksa luar g(t) ≠ 0.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan seluruh prosedur Bab 8 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa faktor ½ pada entri (1,2) dan faktor −2 pada entri (2,1) ketika frekuensi osilasi β = 2.</p>
</details>
<details>
<summary><h3>C. Latihan campuran: eliminasi, Abel, dan koordinat baru</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan tiga teknik berbeda dalam satu rangkaian soal 2×2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih teknik tercepat sesuai struktur matriks yang diberikan.</p>
<h4>Poin bahasan</h4><p>Pemilihan strategi: eliminasi operator D, transformasi x = Py, dan cek Abel.</p>
<h4>Definisi &amp; notasi</h4><p>Semua metode yang sah harus menghasilkan ruang solusi dan MNA yang identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Amati struktur A: diagonal/segitiga → integrasi langsung; rotasi → tabel Bab 11.B; P diberikan → x = Py; lainnya → eliminasi D.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x₁′ = 2x₁ + x₂, x₂′ = x₁ + 2x₂ memiliki tr A = 4. Dengan eliminasi: x₁″ − 4x₁′ + 3x₁ = 0 ⇒ x₁ = c₁e<sup>3t</sup> + c₂e<sup>t</sup>, x₂ = x₁′ − 2x₁ = c₁e<sup>3t</sup> − c₂e<sup>t</sup>. Cek Abel: W(t) = −2e<sup>4t</sup>, cocok! Latihan: selesaikan dengan substitusi u = x₁ + x₂, v = x₁ − x₂.</p>
<h4>Batas Cakupan</h4><p>Metode eigen formal sebagai standar umum diselesaikan pada Buku 18.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kesetaraan praktis berbagai metode dalam Bab 2–7 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan eliminasi pada sistem diagonal yang seharusnya selesai dalam satu baris.</p>
</details>
<details>
<summary><h3>D. Latihan sistem 2×2 berkoefisien waktu</h3></summary>
<p><strong>Catatan:</strong> Menerapkan teknik Bab 9 pada soal 2×2 konkret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan domain valid dan membangun solusi eksak bagi sistem Cauchy–Euler dan segitiga bergantung t.</p>
<h4>Poin bahasan</h4><p>Transformasi s = ln t; faktor integrasi μ(t); domain t > 0.</p>
<h4>Definisi &amp; notasi</h4><p>Interval keberadaan ditentukan oleh titik singular koefisien matriks A(t).</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi domain dahulu, baru pilih transformasi s = ln t atau faktor integrasi skalar.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk tx₁′ = x₁ + 2x₂, tx₂′ = −x₂ (t > 0), substitusi s = ln t memberi X₁′ = X₁ + 2X₂, X₂′ = −X₂. Dari X₂ = c₂e<sup>−s</sup> diperoleh X₁ = c₁e<sup>s</sup> − c₂e<sup>−s</sup>, sehingga x₁(t) = c₁t − c₂t<sup>−1</sup> dan x₂(t) = c₂t<sup>−1</sup>. Latihan: selesaikan MNA x(1) = [3, 1]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup sistem tak otonom umum yang memerlukan deret daya atau metode numerik.</p>
<h4>Keterkaitan</h4><p>Memperdalam penguasaan Bab 9.B dan 9.D (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi 2 dengan koefisien (1 − (−1)) = 2 saat mencari suku khusus X₁.</p>
</details>
<details>
<summary><h3>E. Pembahasan audit menyeluruh untuk soal 2×2</h3></summary>
<p><strong>Catatan:</strong> Menyediakan rubrik penilaian diri dan contoh koreksi jawaban keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa solusi 2×2 menggunakan empat kriteria: domain, Φ′ = AΦ, Abel, dan MNA.</p>
<h4>Poin bahasan</h4><p>Rubrik 4 cek; analisis galat umum; perbandingan dua solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Kunci sah: keempat uji menghasilkan selisih tepat nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat hasil tiap uji secara berurutan pada lembar kerja sebelum menutup soal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x₁′ = 2x₁ + x₂, x₂′ = x₁ + 2x₂ dengan x(0) = [4, 2]ᵀ, jawaban x₁(t) = 3e<sup>3t</sup> + e<sup>t</sup>, x₂(t) = 3e<sup>3t</sup> − e<sup>t</sup> lulus: x(0) = [4, 2]ᵀ, x₁′ = 9e<sup>3t</sup> + e<sup>t</sup> = 2x₁ + x₂, x₂′ = 9e<sup>3t</sup> − e<sup>t</sup> = x₁ + 2x₂. Latihan: audit jawaban usulan x₁ = 2e<sup>3t</sup> + 2e<sup>t</sup>, x₂ = 2e<sup>3t</sup> − 2e<sup>t</sup>.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem 2×2; sistem 3×3 dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4><p>Menjadi tolok ukur kesiapan sebelum melangkah ke sistem berdimensi tiga (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Melewatkan cek persamaan kedua (x₂′) setelah persamaan pertama (x₁′) cocok.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan sistem tiga peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas ketangkasan komputasi matriks ke sistem 3×3 homogen, blok diagonal, dan matriks pendamping orde tiga.</p>
<details>
<summary><h3>A. Latihan sistem homogen 3×3 diagonal dan segitiga</h3></summary>
<p><strong>Catatan:</strong> Menyusun matriks fundamental 3×3 dengan substitusi berantai tiga tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun Φ(t) berukuran 3×3 bagi sistem segitiga atas dan bawah.</p>
<h4>Poin bahasan</h4><p>Substitusi mundur 3 tahap; faktor eksponensial kembar; cek W(t) = e<sup>tr(A)t</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Kolom pertama, kedua, dan ketiga Φ(t) berasal dari syarat awal e₁, e₂, dan e₃.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan paling terisolasi terlebih dahulu, lalu substitusikan hasilnya ke dua persamaan berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x₁′ = x₁ + x₂, x₂′ = x₂ + x₃, x₃′ = x₃ adalah blok Jordan 3×3 (λ = 1). Dari Bab 11.C langsung diperoleh e<sup>At</sup> = e<sup>t</sup>[[1, t, t²/2], [0, 1, t], [0, 0, 1]]. Latihan: bangun e<sup>At</sup> untuk sistem segitiga bawah x₁′ = −x₁, x₂′ = x₁ − x₂, x₃′ = x₂ − x₃.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas matriks 3×3 umum tak segitiga yang membutuhkan polinomial kubik eigen (Buku 18).</p>
<h4>Keterkaitan</h4><p>Memperluas langsung latihan Bab 13 ke dimensi 3 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa menyertakan suku t²/2 saat mengintegralkan t dari persamaan kedua ke persamaan pertama.</p>
</details>
<details>
<summary><h3>B. Latihan masalah nilai awal 3×3</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan x(t) = Ψ(t)x₀ dan sistem aljabar 3×3 untuk menentukan konstanta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA 3×3 secara rapi dan memverifikasi ketiga komponennya.</p>
<h4>Poin bahasan</h4><p>Perkalian matriks–vektor 3×3; eliminasi Gauss untuk c₁, c₂, c₃.</p>
<h4>Definisi &amp; notasi</h4><p>Vektor c ∈ ℝ³ ditentukan secara tunggal oleh Φ(t₀)c = x₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila Ψ(t₀) = I sudah tersedia, cukup kalikan Ψ(t) dengan x₀. Bila belum, selesaikan Φ(t₀)c = x₀ dengan eliminasi baris.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk blok Jordan 3×3 (λ = 1) di Subbab A dengan x(0) = [2, −1, 4]ᵀ, langsung diperoleh x₁(t) = (2 − t + 2t²)e<sup>t</sup>, x₂(t) = (−1 + 4t)e<sup>t</sup>, x₃(t) = 4e<sup>t</sup>. Cek: x(0) = [2, −1, 4]ᵀ. Latihan: hitung solusi bila x(0) = [0, 2, −2]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Perhitungan matriks 3×3 padat disarankan dibantu perangkat lunak aljabar komputer.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kekuatan praktis matriks fundamental utama dibanding eliminasi berulang (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengalikan komponen c₃ = 4 dengan t² alih-alih 4·(t²/2) = 2t².</p>
</details>
<details>
<summary><h3>C. Latihan sistem 3×3 blok diagonal</h3></summary>
<p><strong>Catatan:</strong> Melatih pemecahan satu sistem 3×3 menjadi satu blok 2×2 dan satu blok 1×1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali dekomposisi blok lewat permutasi indeks peubah dan menyusun ulang vektor solusi.</p>
<h4>Poin bahasan</h4><p>Dekomposisi blok diag(A₁, A₂); penggabungan solusi ke urutan peubah asli.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x₂ tidak terhubung dengan x₁ dan x₃, maka matriks dapat dipecah menjadi blok 2×2 (x₁, x₃) dan 1×1 (x₂).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi peubah terisolasi; (2) selesaikan blok 1×1 dan blok 2×2 terpisah; (3) kembalikan hasil ke urutan [x₁, x₂, x₃]ᵀ.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x₁′ = x₃, x₂′ = −3x₂, x₃′ = −x₁ dengan x(0) = [1, 5, 0]ᵀ, blok 1×1 memberi x₂(t) = 5e<sup>−3t</sup>, dan blok rotasi 2×2 memberi x₁(t) = cos t, x₃(t) = −sin t. Latihan: selesaikan x₁′ = 2x₁ + x₂, x₂′ = 2x₂, x₃′ = −4x₃.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup sistem dengan kopling satu arah antar-blok (segitiga blok) secara umum.</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep Bab 2.C pada kasus nyata 3×3 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Salah memetakan tanda −sin t ke x₃(t) saat menuliskan ulang urutan [x₁, x₂, x₃]ᵀ.</p>
</details>
<details>
<summary><h3>D. Latihan matriks pendamping dari PDB orde tiga</h3></summary>
<p><strong>Catatan:</strong> Mengubah PDB skalar orde tiga ke sistem 3×3 dan mengecek Wronskian matriks fundamentalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi y‴ + a₂y″ + a₁y′ + a₀y = 0 menjadi sistem 3×3 lalu membentuk Φ(t).</p>
<h4>Poin bahasan</h4><p>Matriks pendamping 3×3; kolom [yₖ, yₖ′, yₖ″]ᵀ; Wronskian orde tiga.</p>
<h4>Definisi &amp; notasi</h4><p>Basis {y₁, y₂, y₃} PDB orde tiga selalu memberi det Φ(t) = W(y₁, y₂, y₃)(t) ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis y₁, y₂, y₃ dari persamaan karakteristik skalar, hitung turunan pertama dan kedua masing-masing, lalu susun sebagai kolom Φ(t).</p>
<h4>Contoh &amp; latihan</h4><p>PDB y‴ − y′ = 0 memiliki basis {1, e<sup>t</sup>, e<sup>−t</sup>}. Matriks fundamental sistem pendampingnya [[1, e<sup>t</sup>, e<sup>−t</sup>], [0, e<sup>t</sup>, −e<sup>−t</sup>], [0, e<sup>t</sup>, e<sup>−t</sup>]] dengan det Φ(t) = 2 ≠ 0 (sesuai tr A = 0). Latihan: bangun Φ(t) dari y‴ − 6y″ + 11y′ − 6y = 0.</p>
<h4>Batas Cakupan</h4><p>Penyelesaian persamaan karakteristik kubik sendiri telah dibahas di Rumpun 02.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 1.C, Bab 6.B, dan Bab 7.A (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Meletakkan turunan pada urutan terbalik (y″ di baris 1, y di baris 3) sehingga tidak cocok dengan matriks pendamping.</p>
</details>
<details>
<summary><h3>E. Pembahasan dan audit Wronskian 3×3</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi matriks fundamental 3×3 memakai ekspansi kofaktor dan rumus Abel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung determinan 3×3 secara akurat dan mengauditnya terhadap e<sup>tr(A)t</sup>.</p>
<h4>Poin bahasan</h4><p>Ekspansi kofaktor baris/kolom paling banyak nol; rumus Abel 3×3.</p>
<h4>Definisi &amp; notasi</h4><p>tr A = a₁₁ + a₂₂ + a₃₃.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih baris atau kolom dengan entri nol terbanyak saat menghitung det Φ(t), lalu bandingkan faktor eksponensialnya dengan e<sup>tr(A)t</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Φ(t) pada Subbab D, ekspansi sepanjang kolom 1 memberi 1·(e<sup>t</sup>·e<sup>−t</sup> − (−e<sup>−t</sup>)·e<sup>t</sup>) = 1 + 1 = 2. Karena tr A = 0, e<sup>0·t</sup> = 1 sehingga det Φ(t) konstan cocok! Latihan: audit W(t) dari latihan Subbab A.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perhitungan determinan untuk n ≥ 4 tanpa bantuan komputasi.</p>
<h4>Keterkaitan</h4><p>Menutup blok latihan murni sebelum masuk ke studi pemodelan Bab 15 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Salah tanda kofaktor posisi (1,2) atau (2,3) saat melakukan ekspansi determinan 3×3.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita dua kolam terhubung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan formulasi matriks dan fungsi fundamental secara menyeluruh pada masalah neraca massa dua kolam/tangki terhubung.</p>
<details>
<summary><h3>A. Membaca skenario fisik dan asumsi model</h3></summary>
<p><strong>Catatan:</strong> Mengubah uraian cerita aliran air dan garam menjadi diagram skema lengkap beserta satuan SI.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekstrak seluruh laju alir, volume, konsentrasi masuk, dan kondisi awal dari soal cerita.</p>
<h4>Poin bahasan</h4><p>Asumsi volume konstan; pencampuran seketika; konsentrasi sesaat cᵢ = Qᵢ/Vᵢ.</p>
<h4>Definisi &amp; notasi</h4><p>Dua kolam bervolume V₁ = 100 L dan V₂ = 100 L. Air tawar masuk ke tiap kolam sebesar 3 L/menit; pertukaran antar kolam 2 L/menit dua arah; larutan tercampur keluar dari tiap kolam 3 L/menit.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar kotak untuk kolam 1 dan 2, beri panah berlabel debit (L/menit) dan konsentrasi (kg/L), lalu cek kesetimbangan volume tiap kolam: Σ q_masuk = Σ q_keluar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada skenario di atas, kolam 1 menerima 3 + 2 = 5 L/menit dan membuang 3 + 2 = 5 L/menit (seimbang). Kolam 2 juga 5 masuk dan 5 keluar. Latihan: periksa kesetimbangan volume bila pertukaran dua arah dinaikkan menjadi 4 L/menit.</p>
<h4>Batas Cakupan</h4><p>Penguapan dan kebocoran dinding kolam diabaikan; kasus volume berubah dirujuk ke Bab 9.</p>
<h4>Keterkaitan</h4><p>Mengembangkan model awal Bab 1.B ke penyelesaian lengkap (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa memasukkan debit resirkulasi dari kolam tetangga saat memeriksa keseimbangan volume total.</p>
</details>
<details>
<summary><h3>B. Menyusun sistem matriks dan memeriksa sifat Metzler</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan diagram skema menjadi x′ = Ax beserta vektor syarat awal x₀.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan koefisien matriks A dan memverifikasi tanda fisisnya.</p>
<h4>Poin bahasan</h4><p>Neraca massa Qᵢ′ = laju masuk − laju keluar; pemeriksaan matriks Metzler.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan Q₁(t) dan Q₂(t) dalam kg, Q₁′ = −(5/100)Q₁ + (2/100)Q₂ dan Q₂′ = (2/100)Q₁ − (5/100)Q₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis matriks A = [[−0,05, 0,02], [0,02, −0,05]]. Periksa: diagonal negatif (−0,05), luar diagonal positif (+0,02), tr A = −0,10.</p>
<h4>Contoh &amp; latihan</h4><p>Jika kondisi awal Q₁(0) = 20 kg dan Q₂(0) = 0 kg, maka x(0) = [20, 0]ᵀ. Latihan: susun ulang matriks A jika volume kolam 2 digandakan menjadi V₂ = 200 L.</p>
<h4>Batas Cakupan</h4><p>Model bersifat homogen karena air yang masuk dari luar adalah air tawar (c_masuk = 0); kasus c_masuk > 0 dibahas di Buku 19.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 2.A, 10.E, dan 12.C secara terpadu (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis koefisien masuk ke kolam 2 dari kolam 1 menggunakan volume V₂ alih-alih V₁.</p>
</details>
<details>
<summary><h3>C. Menyelesaikan sistem dengan transformasi koordinat</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem dua kolam simetris menggunakan jumlah u = Q₁ + Q₂ dan selisih v = Q₁ − Q₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendapatkan solusi eksak Q₁(t) dan Q₂(t) serta membangun matriks fundamental utama Ψ(t).</p>
<h4>Poin bahasan</h4><p>Transformasi u = Q₁ + Q₂, v = Q₁ − Q₂; dekomposisi ke dua PDB skalar terpisah.</p>
<h4>Definisi &amp; notasi</h4><p>Diperoleh u′ = −0,03u dan v′ = −0,07v, sehingga u(t) = u(0)e<sup>−0,03t</sup> dan v(t) = v(0)e<sup>−0,07t</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kembalikan ke peubah asli: Q₁(t) = (u + v)/2 dan Q₂(t) = (u − v)/2. Substitusikan Q₁(0) = 20, Q₂(0) = 0 (u₀ = 20, v₀ = 20).</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh Q₁(t) = 10e<sup>−0,03t</sup> + 10e<sup>−0,07t</sup> dan Q₂(t) = 10e<sup>−0,03t</sup> − 10e<sup>−0,07t</sup>. Cek: Q₁(0) = 20, Q₂(0) = 0, Wronskian matriks utama = e<sup>−0,10t</sup> (cocok dengan tr A = −0,10!). Latihan: selesaikan bila Q₁(0) = 12 kg dan Q₂(0) = 8 kg.</p>
<h4>Batas Cakupan</h4><p>Trik jumlah–selisih memanfaatkan simetri A; kasus tak simetris diselesaikan dengan metode eigen Buku 18.</p>
<h4>Keterkaitan</h4><p>Menerapkan transformasi koordinat Bab 2.D dan uji Abel Bab 7.B (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi dengan 2 saat mengembalikan Q₁ = (u + v)/2 dan Q₂ = (u − v)/2.</p>
</details>
<details>
<summary><h3>D. Menafsirkan waktu puncak garam kolam kedua</h3></summary>
<p><strong>Catatan:</strong> Menghitung kapan konsentrasi kolam 2 mencapai maksimum dan berapa nilainya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memaknai kurva Q₁(t) yang meluruh monoton serta Q₂(t) yang naik lalu meluruh.</p>
<h4>Poin bahasan</h4><p>Turunan Q₂′(t) = 0; nilai maksimum lokal; perbandingan jangka panjang.</p>
<h4>Definisi &amp; notasi</h4><p>Saat Q₂′(t*) = 0, laju garam masuk dari kolam 1 tepat sama dengan laju garam keluar dari kolam 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan −0,3e<sup>−0,03t</sup> + 0,7e<sup>−0,07t</sup> = 0 ⇒ e<sup>0,04t</sup> = 7/3 ⇒ t* = (ln(7/3))/0,04.</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh t* ≈ 0,8473/0,04 ≈ 21,2 menit. Pada saat itu Q₂(21,2) = 10(e<sup>−0,636</sup> − e<sup>−1,484</sup>) ≈ 10(0,529 − 0,227) ≈ 3,03 kg. Latihan: hitung nilai Q₁(21,2) dan periksa bahwa Q₁(21,2)/Q₂(21,2) = 5/2 = 2,5.</p>
<h4>Batas Cakupan</h4><p>Waktu pengosongan praktis (mis. tersisa 1% dari awal) dihitung menggunakan mode lambat τ = 1/0,03 ≈ 33,3 menit.</p>
<h4>Keterkaitan</h4><p>Menerapkan interpretasi fisis Bab 10.A dan 10.B (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira Q₂ maksimum terjadi ketika Q₁ = Q₂, padahal Q₁ terus menurun setelah puncak Q₂ terlewati.</p>
</details>
<details>
<summary><h3>E. Ringkasan laporan numerik dan uji batas fisik</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel evaluasi pada beberapa titik waktu dan memeriksa kewajaran fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan ringkasan solusi model dalam format yang mudah diperiksa pengambil keputusan.</p>
<h4>Poin bahasan</h4><p>Tabel nilai Q₁(t), Q₂(t), dan total Q₁(t) + Q₂(t); pemeriksaan peluruhan total.</p>
<h4>Definisi &amp; notasi</h4><p>Total garam di kedua kolam adalah u(t) = 20e<sup>−0,03t</sup> kg yang selalu meluruh menuju 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi pada t = 0, 10, 21,2, 50, dan 100 menit; pastikan Q₁ ≥ 0, Q₂ ≥ 0, dan Q₁ + Q₂ ≤ 20.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 0: (20,0; 0,0; total 20,0). Pada t = 10: (12,37; 2,44; total 14,82). Pada t = 50: (2,53; 1,93; total 4,46). Pada t = 100: (0,51; 0,49; total 1,00). Latihan: taksir kapan total garam tersisa di bawah 0,2 kg.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas ketidakpastian parameter pengukuran debit (dibahas pada pemodelan lanjut).</p>
<h4>Keterkaitan</h4><p>Menjadi template pelaporan studi kasus Bab 18 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Melaporkan nilai total garam yang meningkat seiring waktu pada model air tawar tanpa sumber garam luar.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Menaksir perilaku solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat orde besar, batas atas norma, dan perilaku jangka panjang tanpa selalu menghitung solusi tertutup penuh.</p>
<details>
<summary><h3>A. Pembanding langsung dengan sistem diagonal</h3></summary>
<p><strong>Catatan:</strong> Menaksir rentang laju pertumbuhan atau peluruhan dengan membandingkan terhadap sistem diagonal terdekat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperkirakan skala waktu respons sistem terkopel lemah dari entri diagonalnya.</p>
<h4>Poin bahasan</h4><p>Dominasi diagonal; gangguan kecil (kopling lemah); perbandingan mode.</p>
<h4>Definisi &amp; notasi</h4><p>Bila |aᵢⱼ| jauh lebih kecil dari |aᵢᵢ| untuk i ≠ j, solusi awal berperilaku dekat dengan e<sup>aᵢᵢt</sup>xᵢ(0).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio kopling ε = max|aᵢⱼ|/min|aᵢᵢ|; jika ε ≪ 1, gunakan entri diagonal sebagai taksiran orde pertama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 0,05], [−0,04, −2]], rasio kopling kecil sehingga x₁(t) kira-kira meluruh seperti e<sup>−t</sup> dan x₂(t) seperti e<sup>−2t</sup>. Latihan: taksir laju awal sistem A = [[−0,5, 0,02], [0,03, −0,8]].</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku untuk kopling kuat atau sistem tepat di dekat batas kestabilan (aᵢᵢ ≈ 0).</p>
<h4>Keterkaitan</h4><p>Memberikan intuisi cepat sebelum perhitungan eksak Bab 17–18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menggunakan taksiran diagonal ketika entri diagonal nol (seperti osilator murni [[0, 1], [−1, 0]]).</p>
</details>
<details>
<summary><h3>B. Batas atas norma solusi dengan logaritma/norma matriks</h3></summary>
<p><strong>Catatan:</strong> Menggunakan ‖x(t)‖ ≤ ‖x₀‖e<sup>‖A‖t</sup> untuk membatasi pertumbuhan maksimum solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung batas pertumbuhan aman pada selang [0, T] memakai norma-1 atau norma-∞.</p>
<h4>Poin bahasan</h4><p>Norma vektor ‖x‖∞, ‖x‖₁; norma matriks terinduksi; batas atas eksponensial.</p>
<h4>Definisi &amp; notasi</h4><p>‖A‖₁ = max_j Σ_i |aᵢⱼ| (jumlah kolom terbesar); ‖A‖∞ = max_i Σ_j |aᵢⱼ| (jumlah baris terbesar).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ‖A‖∞ dan ‖x₀‖∞, lalu tulis ‖x(t)‖∞ ≤ ‖x₀‖∞e<sup>‖A‖∞t</sup> untuk t ≥ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−2, 1], [3, −1]] dan x₀ = [1, 2]ᵀ, ‖A‖∞ = max(3, 4) = 4 dan ‖x₀‖∞ = 2, sehingga ‖x(t)‖∞ ≤ 2e<sup>4t</sup>. Latihan: hitung batas memakai norma-1 untuk matriks yang sama.</p>
<h4>Batas Cakupan</h4><p>Batas norma standar selalu bertumbuh eksponensial karena mengabaikan tanda minus entri diagonal.</p>
<h4>Keterkaitan</h4><p>Memperluas estimasi ketergantungan kontinu Bab 3.E (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira batas 2e<sup>4t</sup> menunjukkan solusi pasti divergen, padahal sistem tersebut bisa saja meluruh.</p>
</details>
<details>
<summary><h3>C. Uji kestabilan cepat 2×2 memakai tr A dan det A</h3></summary>
<p><strong>Catatan:</strong> Menilai apakah sistem 2×2 meluruh ke 0 hanya dari tanda jejak dan determinannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan peluruhan asimtotik, ketidakstabilan, dan kasus batas pada sistem 2×2 tanpa menghitung akar.</p>
<h4>Poin bahasan</h4><p>Syarat Routh–Hurwitz 2×2: tr A < 0 dan det A > 0; syarat kasus pelana det A < 0.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh solusi x′ = Ax (2×2) menuju 0 saat t → ∞ jika dan hanya jika tr A < 0 dan det A > 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung tr A = a + d; (2) hitung det A = ad − bc; (3) jika tr < 0 dan det > 0 → stabil asimtotik; jika det < 0 → tidak stabil (pelana); jika tr > 0 dan det > 0 → tidak stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk model dua kolam Bab 15 (A = [[−0,05, 0,02], [0,02, −0,05]]), tr A = −0,10 < 0 dan det A = 0,0021 > 0, sehingga semua solusi pasti menuju 0! Latihan: uji A = [[−3, 4], [2, −1]] dan A = [[−1, 5], [−2, −1]].</p>
<h4>Batas Cakupan</h4><p>Pembuktian melalui bidang jejak–determinan lengkap dibahas di Buku 18 dan Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Sangat praktis sebagai cek kewajaran akhir bagi sistem 2×2 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek tr A < 0 tanpa memeriksa apakah det A > 0.</p>
</details>
<details>
<summary><h3>D. Menaksir waktu paruh dan waktu selesai (settling time)</h3></summary>
<p><strong>Catatan:</strong> Memperkirakan berapa lama sistem mencapai kondisi 95% atau 98% menuju keseimbangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai aturan praktis t<sub>95%</sub> ≈ 3τ dan t<sub>98%</sub> ≈ 4τ pada mode dominan.</p>
<h4>Poin bahasan</h4><p>Waktu paruh t<sub>1/2</sub> = (ln 2)/α; settling time 2% dan 5%.</p>
<h4>Definisi &amp; notasi</h4><p>Karena e<sup>−3</sup> ≈ 0,0498 (≈ 5%) dan e<sup>−4</sup> ≈ 0,0183 (≈ 2%), kelipatan τ menjadi ukuran waktu selesai standar.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil α terkecil dari eksponensial negatif dominan, hitung τ = 1/α, lalu kalikan 3 untuk ambang 5% atau 4 untuk ambang 2%.</p>
<h4>Contoh &amp; latihan</h4><p>Pada model dua kolam Bab 15, mode lambat memiliki α = 0,03 sehingga τ = 33,3 menit. Garam total turun di bawah 5% nilai awal sekitar 3 × 33,3 = 100 menit (cocok dengan tabel Bab 15.E: 1,00 kg dari 20,0 kg = 5%!). Latihan: hitung t<sub>98%</sub> untuk α = 0,25.</p>
<h4>Batas Cakupan</h4><p>Hanya merupakan aproksimasi orde pertama bila terdapat lebih dari satu mode dengan laju berdekatan.</p>
<h4>Keterkaitan</h4><p>Dipakai untuk menilai kewajaran angka waktu pada soal aplikasi Bab 17–18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menggunakan waktu paruh mode cepat untuk menaksir kapan seluruh sistem selesai meluruh.</p>
</details>
<details>
<summary><h3>E. Memeriksa kewajaran solusi numerik atau simbolik</h3></summary>
<p><strong>Catatan:</strong> Merangkum pemeriksaan kewajaran dimensi, tanda, monotonisitas, dan kekekalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi jawaban tidak masuk akal pada lembar kerja dalam waktu kurang dari satu menit.</p>
<h4>Poin bahasan</h4><p>Tiga cek kewajaran: satuan, tanda fisik, dan tren asimtotik.</p>
<h4>Definisi &amp; notasi</h4><p>Kewajaran model menuntut konsistensi matematis sekaligus konsistensi fisis.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai x(0), x(t_sedang), dan lim<sub>t→∞</sub> x(t) terhadap perkiraan tr A, det A, dan hukum kekekalan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika sebuah sistem tertutup (kolom berjumlah 0) menghasilkan solusi dengan Q₁(t) + Q₂(t) = 20e<sup>0,1t</sup>, langsung terdeteksi salah tanda karena total zat seharusnya konstan 20. Latihan: periksa kewajaran solusi x₁ = 5e<sup>−2t</sup>, x₂ = −3e<sup>−t</sup> bagi model populasi dengan x(0) = [5, 3]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Cek kewajaran tidak menggantikan verifikasi analitik eksak x′ = Ax.</p>
<h4>Keterkaitan</h4><p>Menutup keterampilan estimasi sebelum aplikasi lintas bidang Bab 17 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Langsung menyalin angka desimal hasil komputasi tanpa memeriksa kesesuaian tanda dan batas fisiknya.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Sistem linier dan model terapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menampilkan ragam model linier terkopel klasik dari mekanika, rangkaian listrik, dan kinetika kimia sebagai ilustrasi keuniversalan formulasi matriks.</p>
<details>
<summary><h3>A. Sistem pegas–massa terkopel tanpa redaman</h3></summary>
<p><strong>Catatan:</strong> Mengubah dua massa terhubung pegas menjadi sistem orde satu berdimensi empat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan Newton terkopel dan membentuk matriks keadaan 4×4.</p>
<h4>Poin bahasan</h4><p>Hukum Hooke; matriks kekakuan; peubah keadaan [x₁, v₁, x₂, v₂]ᵀ.</p>
<h4>Definisi &amp; notasi</h4><p>Dua massa m₁, m₂ dengan pegas k₁, k₂, k₃ memenuhi m₁x₁″ = −(k₁+k₂)x₁ + k₂x₂ dan m₂x₂″ = k₂x₁ − (k₂+k₃)x₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan u₁ = x₁, u₂ = x₁′, u₃ = x₂, u₄ = x₂′, lalu tulis matriks A berukuran 4×4 dengan entri nol, 1, dan rasio ±k/m.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk m₁ = m₂ = 1 kg dan k₁ = k₂ = k₃ = 1 N/m, diperoleh u₁′ = u₂, u₂′ = −2u₁ + u₃, u₃′ = u₄, u₄′ = u₁ − 2u₃. Matriks A berjejak 0 (sistem konservatif!). Latihan: verifikasi energi mekanik total E = ½(u₂² + u₄²) + ½(u₁² + (u₃−u₁)² + u₃²) bernilai konstan.</p>
<h4>Batas Cakupan</h4><p>Analisis modus normal penuh memakai nilai eigen dibahas di Buku 18.</p>
<h4>Keterkaitan</h4><p>Menunjukkan aplikasi langsung reduksi orde tinggi Bab 1.C (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Salah tanda gaya pegas tengah k₂(x₂ − x₁) sehingga gaya menarik kedua massa menjauh alih-alih saling memulihkan.</p>
</details>
<details>
<summary><h3>B. Rangkaian listrik RLC dua loop</h3></summary>
<p><strong>Catatan:</strong> Menerapkan hukum Kirchhoff tegangan (KVL) untuk membentuk sistem linier dua arus atau tegangan–arus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan sistem orde satu x′ = Ax dari rangkaian dua loop tanpa sumber tegangan luar.</p>
<h4>Poin bahasan</h4><p>Hukum Kirchhoff tegangan; hukum Ohm; induktor L(dI/dt) dan kapasitor I = C(dV/dt).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk loop dengan induktor L dan resistor R terhubung kapasitor C bersama, dipilih arus I₁, I₂ atau pasangan (I, V_C) sebagai vektor keadaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis persamaan KVL tiap loop, nyatakan seluruh turunan orde satu di ruas kiri, dan kelompokkan koefisien ke matriks A.</p>
<h4>Contoh &amp; latihan</h4><p>Rangkaian dua loop RL tanpa sumber dengan L₁ = L₂ = 1 H, R₁ = R₂ = 2 Ω, dan resistor penghubung R₃ = 1 Ω menghasilkan I₁′ = −3I₁ + I₂ dan I₂′ = I₁ − 3I₂. Cek: tr A = −6 < 0, det A = 8 > 0 (pasti meluruh ke nol karena disipasi resistor!). Latihan: selesaikan dengan transformasi jumlah–selisih untuk I(0) = [4, 0]ᵀ A.</p>
<h4>Batas Cakupan</h4><p>Rangkaian dengan sumber AC atau sinyal pulsa menghasilkan sistem tak homogen yang dibahas di Buku 19 dan Rumpun 04.</p>
<h4>Keterkaitan</h4><p>Memperlihatkan kesamaan matematis penuh antara rangkaian RL dua loop dan dua kolam simetris Bab 15 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan satuan Ω untuk R, mH untuk L, tanpa menyelaraskan semuanya ke satuan dasar SI (Ω, H, F, A, V, s).</p>
</details>
<details>
<summary><h3>C. Kinetika reaksi kimia orde satu berantai</h3></summary>
<p><strong>Catatan:</strong> Memodelkan reaksi reversibel A ⇌ B → C sebagai sistem linier tiga kompartemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun matriks laju reaksi dan memeriksa kekekalan jumlah konsentrasi total.</p>
<h4>Poin bahasan</h4><p>Konstanta laju k₁, k₂, k₃ (s⁻¹); reaksi reversibel dan searah; matriks tertutup.</p>
<h4>Definisi &amp; notasi</h4><p>Laju: [A]′ = −k₁[A] + k₂[B], [B]′ = k₁[A] − (k₂ + k₃)[B], [C]′ = k₃[B].</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa jumlah setiap kolom matriks A: semua nol, menjamin [A] + [B] + [C] konstan sepanjang waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Jika k₁ = 0,2, k₂ = 0,1, k₃ = 0,1 s⁻¹, maka A = [[−0,2, 0,1, 0], [0,2, −0,2, 0], [0, 0,1, 0]]. Subsistem ([A], [B]) dapat diselesaikan terpisah 2×2 terlebih dahulu, lalu [C] diperoleh dari kekekalan [C] = total − [A] − [B]. Latihan: cari [C](∞) bila [A](0) = 1 M, [B](0) = [C](0) = 0.</p>
<h4>Batas Cakupan</h4><p>Reaksi bimolekuler (orde dua) bersifat nonlinier dan di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Mengilustrasikan sistem blok segitiga atas terbalik yang mudah dipecah (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira reaksi reversibel A ⇌ B menghasilkan [A](∞) > 0 meskipun ada jalur searah B → C yang menguras habis sistem.</p>
</details>
<details>
<summary><h3>D. Model kompartemen farmakokinetika dua ruang</h3></summary>
<p><strong>Catatan:</strong> Menyusun model distribusi obat antara kompartemen pusat (darah) dan kompartemen perifer (jaringan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan perpindahan obat pasca-dosis bolus tunggal sebagai MNA homogen 2×2.</p>
<h4>Poin bahasan</h4><p>Kompartemen sentral C₁ dan perifer C₂; laju distribusi k₁₂, k₂₁; laju eliminasi kₑ.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan massa obat x₁ (darah) dan x₂ (jaringan): x₁′ = −(k₁₂ + kₑ)x₁ + k₂₁x₂ dan x₂′ = k₁₂x₁ − k₂₁x₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan x(0) = [D, 0]ᵀ untuk dosis bolus D (mg) yang masuk ke darah pada t = 0. Periksa sifat Metzler dan tanda tr A < 0, det A = kₑk₂₁ > 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk k₁₂ = 0,3, k₂₁ = 0,2, kₑ = 0,1 jam⁻¹, matriks A = [[−0,4, 0,2], [0,3, −0,2]] memiliki tr A = −0,6 < 0 dan det A = 0,02 > 0, memastikan seluruh obat tereliminasi saat t → ∞. Latihan: tentukan batas awal x₁′(0) dan x₂′(0) bagi dosis D = 500 mg.</p>
<h4>Batas Cakupan</h4><p>Dosis infus kontinu atau pemberian berulang berkala dibahas pada sistem tak homogen di Buku 19.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori sistem linier dengan ilmu kesehatan secara edukatif (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa memisahkan laju eliminasi ginjal/hati kₑ hanya pada kompartemen sentral sehingga menambah suku keluar ganda.</p>
</details>
<details>
<summary><h3>E. Membandingkan analogi lintas disiplin sistem 2×2</h3></summary>
<p><strong>Catatan:</strong> Merangkum kesamaan struktur matriks di balik masalah fisika, kimia, dan farmakokinetika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan koefisien matriks A ke makna fisis masing-masing disiplin tanpa kehilangan akurasi.</p>
<h4>Poin bahasan</h4><p>Analogi matematis; isomorfisma model; keunggulan metode abstrak matriks.</p>
<h4>Definisi &amp; notasi</h4><p>Satu algoritma penyelesaian x′ = Ax secara serentak menyelesaikan tangki pencampuran, rangkaian RL, reaksi kimia, dan distribusi obat.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan diagonal (disipasi/eliminasi/keluar), luar diagonal (kopling/resirkulasi), dan vektor x₀ (keadaan mula-mula).</p>
<h4>Contoh &amp; latihan</h4><p>Bila rangkaian RL memiliki L = 1, R₁ = R₂ = 3, R₃ = 2 (A = [[−5, 2], [2, −5]]), strukturnya tepat 100× lipat lebih cepat dari dua tangki Bab 15 (A = [[−0,05, 0,02], [0,02, −0,05]]). Cukup skala ulang waktu t → 100t! Latihan: susun tabel padanan besaran antara dua tangki dan dua loop RL.</p>
<h4>Batas Cakupan</h4><p>Analogi hanya sah selama asumsi linearitas dan koefisien konstan terpenuhi.</p>
<h4>Keterkaitan</h4><p>Mempertegas nilai konseptual seluruh Rumpun 05 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menyamakan satuan fisis secara literal tanpa melakukan penyekalaan waktu (dimensionless scaling).</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus aliran antar ruang</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu alur kerja utuh dari data mentah aliran udara/panas antar tiga ruang hingga verifikasi dan kesimpulan akhir.</p>
<details>
<summary><h3>A. Membaca data aliran dan kondisi awal tiga ruang</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak data laju perpindahan kalor/aliran udara dan suhu awal dari studi kasus tiga ruang berurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memvalidasi konsistensi satuan dan mengidentifikasi batas tertutup/terbuka model tiga ruang.</p>
<h4>Poin bahasan</h4><p>Data suhu ruang T₁, T₂, T₃ (°C) relatif terhadap suhu luar T_luar; koefisien perpindahan kalor kᵢⱼ (menit⁻¹).</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan selisih suhu uᵢ(t) = Tᵢ(t) − T_luar agar sistem menjadi homogen murni u′ = Au.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat suhu luar T_luar; (2) kurangi semua suhu awal dengan T_luar untuk memperoleh u(0); (3) susun matriks koefisien kᵢⱼ dengan satuan seragam menit⁻¹.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga ruang berurutan (1 — 2 — 3) dengan T_luar = 20 °C memiliki suhu awal T(0) = [30, 20, 20]ᵀ °C sehingga u(0) = [10, 0, 0]ᵀ °C. Koefisien kehilangan ke luar dari ruang 1 dan 3 sebesar 0,1 menit⁻¹, serta pertukaran antar ruang bersebelahan sebesar 0,1 menit⁻¹. Latihan: hitung vektor u(0) bila T(0) = [28, 24, 18]ᵀ °C.</p>
<h4>Batas Cakupan</h4><p>Jika suhu luar berubah terhadap waktu (siklus siang–malam), sistem menjadi tak homogen (Buku 19).</p>
<h4>Keterkaitan</h4><p>Menerapkan pergeseran titik kesetimbangan untuk menyederhanakan formulasi matriks (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Langsung memasukkan suhu dalam °C ke sistem homogen tanpa mengurangi suhu luar T_luar terlebih dahulu.</p>
</details>
<details>
<summary><h3>B. Menyusun sistem matriks 3×3 dan mengecek sifatnya</h3></summary>
<p><strong>Catatan:</strong> Mengonversi jaringan tiga ruang menjadi matriks tridiagonal simetris A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun matriks A tridiagonal dan mengecek jejak, simetri, serta tanda entri.</p>
<h4>Poin bahasan</h4><p>Matriks tridiagonal simetris; entri a₁₃ = a₃₁ = 0; pemeriksaan tanda Metzler.</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan: u₁′ = −0,2u₁ + 0,1u₂, u₂′ = 0,1u₁ − 0,2u₂ + 0,1u₃, u₃′ = 0,1u₂ − 0,2u₃.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis matriks A = [[−0,2, 0,1, 0], [0,1, −0,2, 0,1], [0, 0,1, −0,2]]. Periksa tr A = −0,6 dan simetri A = Aᵀ.</p>
<h4>Contoh &amp; latihan</h4><p>Terlihat ruang 1 tidak terhubung langsung dengan ruang 3 (a₁₃ = 0), sesuai tata letak fisik berurutan. Latihan: ubah matriks A bila ada jendela antara ruang 1 dan ruang 3 berkoefisien 0,05 menit⁻¹.</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup tata ruang tetap; pintu yang dibuka-tutup periodik menghasilkan sistem Floquet (Bab 9.E).</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 2.A, 10.E, dan 12.C pada kasus nyata berdimensi tiga (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengisi entri a₁₃ ≠ 0 pada jaringan berurutan linear tanpa jalur langsung antara ruang 1 dan 3.</p>
</details>
<details>
<summary><h3>C. Memanfaatkan simetri cermin untuk mereduksi sistem</h3></summary>
<p><strong>Catatan:</strong> Mereduksi sistem 3×3 simetris cermin menjadi subsistem 2×2 dan 1×1 tanpa metode eigen penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai transformasi koordinat simetris (s = u₁ + u₃, d = u₁ − u₃) untuk menemukan solusi eksak.</p>
<h4>Poin bahasan</h4><p>Simetri kiri–kanan; peubah genap s = u₁ + u₃ dan ganjil d = u₁ − u₃; dekomposisi blok.</p>
<h4>Definisi &amp; notasi</h4><p>Karena ruang 1 dan 3 simetris terhadap ruang 2: d′ = −0,2d (terpisah!), sedangkan s′ = −0,2s + 0,2u₂ dan u₂′ = 0,1s − 0,2u₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) selesaikan d(t) = d(0)e<sup>−0,2t</sup>; (2) selesaikan subsistem 2×2 (s, u₂) untuk syarat awal s(0) = 10, u₂(0) = 0; (3) kembalikan u₁ = (s + d)/2 dan u₃ = (s − d)/2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada u(0) = [10, 0, 0]ᵀ: d(t) = 10e<sup>−0,2t</sup>. Untuk (s, u₂), p = s + √2 u₂ dan q = s − √2 u₂ memenuhi p′ = (−0,2 + 0,1√2)p dan q′ = (−0,2 − 0,1√2)q, sehingga s(t) = 5(e<sup>λ₁t</sup> + e<sup>λ₂t</sup>) dan u₂(t) = (5/√2)(e<sup>λ₁t</sup> − e<sup>λ₂t</sup>) dengan λ₁ = −0,2 + 0,1√2 ≈ −0,0586 dan λ₂ = −0,2 − 0,1√2 ≈ −0,3414. Latihan: verifikasi u₁(0) = 10, u₂(0) = 0, u₃(0) = 0.</p>
<h4>Batas Cakupan</h4><p>Reduksi simetri hanya berlaku bila koefisien ruang 1 dan ruang 3 identik.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kekuatan puncak transformasi koordinat Bab 2.D (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa faktor √2 saat mengembalikan u₂ dari p − q = 2√2 u₂.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan profil suhu dan waktu kesetimbangan</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan u₁(t), u₂(t), u₃(t) kembali ke suhu asli Tᵢ(t) = 20 + uᵢ(t) dan menafsirkan laju pendinginan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan mode pendinginan dominan dan memperkirakan waktu menuju keseimbangan suhu ruang.</p>
<h4>Poin bahasan</h4><p>Konstanta waktu mode lambat τ₁ = 1/|λ₁|; profil suhu relatif; urutan puncak suhu ruang 2 dan 3.</p>
<h4>Definisi &amp; notasi</h4><p>Mode lambat memiliki α₁ = 0,2 − 0,1√2 ≈ 0,0586 menit⁻¹, sehingga konstanta waktu dominan τ₁ ≈ 17,1 menit.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan kembali 20 °C ke setiap komponen uᵢ(t) dan periksa bahwa semua suhu menuju 20 °C saat t → ∞.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 17,1 menit: e<sup>−0,0586×17,1</sup> ≈ 0,368, e<sup>−0,2×17,1</sup> ≈ 0,033, e<sup>−0,3414×17,1</sup> ≈ 0,003. Maka u₁ ≈ 1,09, u₂ ≈ 1,29, u₃ ≈ 0,76 °C, sehingga T ≈ [21,1; 21,3; 20,8] °C! Menarik: pada t = 17,1 menit ruang tengah justru lebih hangat daripada ruang 1 karena terjepit di antara dua ruang. Latihan: hitung T(34,2) dengan pendekatan mode lambat saja.</p>
<h4>Batas Cakupan</h4><p>Waktu kesetimbangan penuh (2% selisih) sekitar 4τ₁ ≈ 68,3 menit.</p>
<h4>Keterkaitan</h4><p>Menyimpulkan seluruh rangkaian keterampilan Bab 10, 15, dan 16 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan kembali T_luar = 20 °C saat melaporkan suhu akhir dalam satuan °C.</p>
</details>
<details>
<summary><h3>E. Evaluasi model, audit akhir, dan jembatan ke Buku 18–19</h3></summary>
<p><strong>Catatan:</strong> Menutup buku dengan audit menyeluruh dan memetakan batas transisi ke buku berikutnya dalam Rumpun 05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek validitas akhir solusi 3×3 menggunakan Abel dan merencanakan langkah lanjut ke Buku 18.</p>
<h4>Poin bahasan</h4><p>Verifikasi tr A = λ₁ + λ₂ + λ₃; audit syarat awal; peta jalan ke Buku 18 (eigen/Jordan) dan Buku 19 (tak homogen).</p>
<h4>Definisi &amp; notasi</h4><p>Jejak A = −0,6 tepat sama dengan λ₁ + λ₂ + (−0,2) = (−0,2 + 0,1√2) + (−0,2 − 0,1√2) − 0,2 = −0,6.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan: (1) seluruh komponen memenuhi Tᵢ(0) awal; (2) uᵢ′ = (Au)ᵢ; (3) total eksponensial cocok dengan tr A; (4) suhu tetap ≥ 20 °C untuk semua t ≥ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 0: u₁(0) = (10 + 10)/2 = 10, u₂(0) = 0, u₃(0) = (10 − 10)/2 = 0. Jumlah laju awal: u₁′(0) = −2, u₂′(0) = +1, u₃′(0) = 0 (cocok dengan kolom pertama A dikali 10!). Latihan akhir: rumuskan pertanyaan lanjutan jika ruang 1 memiliki pemanas listrik tetap 50 W (menjadi topik Buku 19).</p>
<h4>Batas Cakupan</h4><p>Untuk sistem umum tanpa simetri cermin, metode eigen penuh pada Buku 18 menjadi prosedur utama.</p>
<h4>Keterkaitan</h4><p>Menutup Blueprint Buku 17 dan menghubungkan mulus menuju Buku 18 (<em>Metode Eigen dan Bentuk Kanonik Sistem</em>) serta Buku 19 (<em>Sistem Tak Homogen dan Metode Variasi Parameter</em>) (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengakhiri analisis aplikasi hanya pada rumus aljabar tanpa memverifikasi laju awal u′(0) = Au(0).</p>
</details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (Edisi ke-3). Amsterdam: Academic Press / Elsevier.</li>
<li>Teschl, G. (2012). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society.</li>
<li>Trench, W. F. (2013). <em>Elementary Differential Equations with Boundary Value Problems</em>. San Antonio, TX: Trinity University.</li>
</ol>
