<h1>Sistem Tak Homogen dan Metode Variasi Parameter</h1>
<p>Cetak biru ini merancang buku <strong>Sistem Tak Homogen dan Metode Variasi Parameter</strong> (Buku 19, Rumpun 05 Sistem Persamaan Diferensial Linier) yang berfokus pada variasi parameter matriks, invers matriks fundamental, pemaksa konstan dan harmonik, resonansi, matriks eksponensial dan rumus Duhamel, pemisahan respons transien dan keadaan mantap, serta kajian kasus rangkaian listrik dan dua tangki berpengaduk terbuka.</p>
<h2>Daftar Bab Buku 19</h2>
<ol>
<li>Bab 1: Gagasan sistem tak homogen</li>
<li>Bab 2: Variasi parameter matriks</li>
<li>Bab 3: Menginvers matriks fundamental</li>
<li>Bab 4: Menghitung integral suku pemaksa</li>
<li>Bab 5: Suku pemaksa tetapan</li>
<li>Bab 6: Suku pemaksa harmonik</li>
<li>Bab 7: Matriks eksponensial</li>
<li>Bab 8: Menghitung matriks eksponensial dari eigen</li>
<li>Bab 9: Matriks eksponensial untuk eigen kembar</li>
<li>Bab 10: Solusi tak homogen dengan matriks eksponensial</li>
<li>Bab 11: Respon keadaan mantap dan peralihan</li>
<li>Bab 12: Tabel langkah variasi matriks</li>
<li>Bab 13: Kesalahan umum sistem tak homogen</li>
<li>Bab 14: Latihan pemaksa tetapan</li>
<li>Bab 15: Latihan pemaksa harmonik</li>
<li>Bab 16: Soal cerita beban luar pada sistem</li>
<li>Bab 17: Menaksir respon mantap</li>
<li>Bab 18: Kajian kasus sistem dua tangki berpengaduk</li>
</ol>
<details>
<summary><h2>Bab 1: Gagasan sistem tak homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan sistem x′ = A(t)x + g(t), perbedaan struktur solusi dari sistem homogen, serta peran suku pemaksa.</p>
<details>
<summary><h3>A. Arti fisis suku pemaksa g(t)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan sumber eksternal (aliran masuk berzat, tegangan listrik, gaya luar) yang muncul sebagai g(t) ≠ 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan bagian homogen A(t)x dari vektor masukan eksternal g(t).</p>
<h4>Poin bahasan</h4><p>Sistem tak homogen; vektor pemaksa g(t); sistem terbuka vs tertutup.</p>
<h4>Definisi &amp; notasi</h4><p>Pada x′ = A(t)x + g(t), vektor g(t) = [g₁(t), …, gₙ(t)]ᵀ memuat seluruh suku yang tidak mengandung peubah keadaan xᵢ.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ulang sistem agar seluruh suku berisi x berada di A(t)x dan seluruh fungsi murni waktu t (atau konstanta) berada di g(t).</p>
<h4>Contoh &amp; latihan</h4><p>Dua tangki menerima larutan garam 2 kg/L sebesar 3 L/menit pada tangki 1 dan air murni pada tangki 2 memberi g(t) = [6, 0]ᵀ kg/menit. Latihan: identifikasi A dan g(t) pada x₁′ = −x₁ + 2x₂ + cos t, x₂′ = 3x₁ − 4x₂ + 5.</p>
<h4>Batas Cakupan</h4><p>Jika gaya luar bergantung pada x (mis. g(x)), sistem bisa menjadi nonlinier dan di luar cakupan Rumpun 05.</p>
<h4>Keterkaitan</h4><p>Melanjutkan langsung formulasi matriks Buku 17 dan metode eigen Buku 18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Memasukkan koefisien konstan pada g(t) ke kolom tambahan matriks A sehingga ukuran matriks menjadi tak persegi.</p>
</details>
<details>
<summary><h3>B. Struktur solusi umum x(t) = x_h(t) + x_p(t)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa solusi umum tak homogen selalu merupakan jumlah solusi homogen dan satu solusi partikular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi struktur afin ruang solusi tak homogen.</p>
<h4>Poin bahasan</h4><p>Solusi homogen x_h(t) = Φ(t)c; satu solusi partikular x_p(t); prinsip superposisi untuk dua gaya luar.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x_p memenuhi x_p′ = Ax_p + g dan x adalah sembarang solusi lain, maka u = x − x_p memenuhi sistem homogen u′ = Au.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memperoleh solusi umum: (1) selesaikan x′ = Ax guna mendapat x_h(t) = Φ(t)c; (2) temukan satu x_p(t) (bebas konstanta c); (3) jumlahkan x(t) = x_h(t) + x_p(t).</p>
<h4>Contoh &amp; latihan</h4><p>Pada x₁′ = −2x₁ + x₂ + 3, x₂′ = x₁ − 2x₂, satu solusi partikular konstan adalah x_p = [2, 1]ᵀ. Maka solusi umum adalah x(t) = c₁[1, 1]ᵀe<sup>−t</sup> + c₂[1, −1]ᵀe<sup>−3t</sup> + [2, 1]ᵀ. Latihan: buktikan bahwa x_p sendiri tidak boleh dikalikan konstanta c.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian dengan transformasi Laplace (cakupan Rumpun 04).</p>
<h4>Keterkaitan</h4><p>Menjadi kerangka kerja seluruh Bab 2 hingga Bab 18 buku ini (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menentukan konstanta c dari x_h(t₀) = x₀ sebelum menambahkan x_p(t₀) (keliru besar!).</p>
</details>
<details>
<summary><h3>C. Prinsip superposisi untuk kombinasi gaya luar</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa respons terhadap g = αg₁ + βg₂ adalah jumlah respons terpisah αx<sub>p1</sub> + βx<sub>p2</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memecah gaya pemaksa kompleks (mis. konstanta + sinus) menjadi suku-suku sederhana.</p>
<h4>Poin bahasan</h4><p>Linearitas operator L[x] = x′ − Ax; dekomposisi beban masukan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika L[x<sub>p1</sub>] = g₁ dan L[x<sub>p2</sub>] = g₂, maka L[αx<sub>p1</sub> + βx<sub>p2</sub>] = αg₁ + βg₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan g(t) menurut jenis fungsi, cari x_p untuk tiap bagian, lalu jumlahkan seluruhnya bersama x_h(t).</p>
<h4>Contoh &amp; latihan</h4><p>Jika g(t) = [4, 0]ᵀ + [0, cos 2t]ᵀ, cari x<sub>p1</sub> untuk [4, 0]ᵀ (konstan) dan x<sub>p2</sub> untuk [0, cos 2t]ᵀ (harmonik), lalu x_p = x<sub>p1</sub> + x<sub>p2</sub>. Latihan: buktikan L[x<sub>p1</sub> + x<sub>p2</sub>] = g₁ + g₂.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku bagi sistem linier.</p>
<h4>Keterkaitan</h4><p>Memudahkan kombinasi Bab 5 (tetapan) dan Bab 6 (harmonik) pada Bab 16 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menambahkan x_h(t) dua kali ketika menjumlahkan dua solusi partikular.</p>
</details>
<details>
<summary><h3>D. Masalah nilai awal (MNA) pada sistem tak homogen</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara yang benar menentukan vektor konstanta c menggunakan syarat awal x(t₀) = x₀.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung c = Φ(t₀)⁻¹(x₀ − x_p(t₀)) secara presisi.</p>
<h4>Poin bahasan</h4><p>Penyesuaian syarat awal dengan x_p(t₀); vektor selisih x₀ − x_p(t₀).</p>
<h4>Definisi &amp; notasi</h4><p>Substitusi t = t₀ pada x(t) = Φ(t)c + x_p(t) memberi Φ(t₀)c + x_p(t₀) = x₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Pindahkan x_p(t₀) ke ruas kanan terlebih dahulu: c = Φ(t₀)⁻¹[x₀ − x_p(t₀)].</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab B dengan x(0) = [4, 0]ᵀ: x₀ − x_p(0) = [4, 0]ᵀ − [2, 1]ᵀ = [2, −1]ᵀ. Dari c₁ + c₂ = 2 dan c₁ − c₂ = −1 diperoleh c₁ = ½, c₂ = 3/2. Latihan: selesaikan ulang bila x(0) = [2, 1]ᵀ (hasil langsung x(t) ≡ [2, 1]ᵀ!).</p>
<h4>Batas Cakupan</h4><p>Syarat batas dua titik dibahas pada Rumpun 07.</p>
<h4>Keterkaitan</h4><p>Mencegah kekeliruan paling fatal dalam penyelesaian MNA tak homogen (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menghitung c = Φ(t₀)⁻¹x₀ terlebih dahulu baru menambahkan x_p(t), sehingga x(t₀) menjadi x₀ + x_p(t₀) ≠ x₀.</p>
</details>
<details>
<summary><h3>E. Ringkasan perbandingan tiga metode utama buku ini</h3></summary>
<p><strong>Catatan:</strong> Memetakan kapan menggunakan koefisien tak tentu, variasi parameter matriks, atau matriks eksponensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih metode tercepat sesuai bentuk matriks A dan vektor g(t).</p>
<h4>Poin bahasan</h4><p>Metode tebakan khusus (g konstan/harmonik); variasi parameter Φ(t)∫Φ⁻¹g; rumus Duhamel e<sup>At</sup>∫e<sup>−As</sup>g.</p>
<h4>Definisi &amp; notasi</h4><p>Ketiga metode selalu menghasilkan solusi unik yang identik pada MNA yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika g konstan dan det A ≠ 0 → x_p = −A⁻¹g; jika g harmonik tanpa resonansi → ansatz cos/sin; jika g sembarang atau ada resonansi → variasi parameter atau Duhamel.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk g(t) = [t⁻¹, e<sup>t²</sup>]ᵀ, ansatz gagal sehingga wajib memakai variasi parameter matriks Bab 2–4. Latihan: pilih metode tercepat untuk g(t) = [3, −1]ᵀ, [0, sin 4t]ᵀ, dan [sec t, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Metode transformasi Laplace untuk gaya terputus/impuls telah dibahas pada Rumpun 04.</p>
<h4>Keterkaitan</h4><p>Menjadi peta jalan bagi Bab 2 hingga Bab 12 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Memaksa memakai integral variasi parameter panjang untuk g(t) konstan yang cukup selesai dengan −A⁻¹g.</p>
</details>
<details>
<summary><h3>F. Ringkasan prasyarat matriks fundamental dan notasi g(t)</h3></summary>
<p><strong>Catatan:</strong> Subbab penutup bab ini menyelaraskan notasi matriks fundamental, invers, dan vektor pemaksa sebelum memasuki Bab 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan kesiapan notasi dari Buku 17 dan 18 sebelum menurunkan variasi parameter matriks.</p>
<h4>Poin bahasan</h4><p>Notasi Φ(t), Φ<sup>−1</sup>(s), e<sup>At</sup>, g(t), x<sub>h</sub>, x<sub>p</sub>, dan x<sup>*</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>x<sub>h</sub> menyatakan solusi homogen, x<sub>p</sub> satu solusi partikular, dan x<sup>*</sup> titik keseimbangan konstan saat g(t) = b.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan det Φ(t) ≠ 0 di seluruh interval I sebelum membentuk invers Φ<sup>−1</sup>(s) dan integral variasi parameter.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Φ(t) = diag(e<sup>t</sup>, e<sup>−t</sup>), maka Φ<sup>−1</sup>(s) = diag(e<sup>−s</sup>, e<sup>s</sup>). Latihan: tuliskan syarat agar x<sup>*</sup> = −A<sup>−1</sup>b ada.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang bukti dimensi ruang solusi yang telah tuntas di Buku 17.</p>
<h4>Keterkaitan</h4><p>Menjadi penghubung notasi dari Buku 17 dan 18 ke seluruh Bab 2–18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan vektor pemaksa g(t) dengan syarat awal x₀.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Variasi parameter matriks</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus universal x_p(t) = Φ(t)∫Φ⁻¹(s)g(s)ds yang berlaku bagi sistem konstan maupun koefisien berubah.</p>
<details>
<summary><h3>A. Ansatz x_p(t) = Φ(t)u(t)</h3></summary>
<p><strong>Catatan:</strong> Mengganti konstanta c pada solusi homogen x_h(t) = Φ(t)c menjadi fungsi vektor u(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan Φ(t)u′(t) = g(t) langkah demi langkah.</p>
<h4>Poin bahasan</h4><p>Variasi parameter; aturan hasil kali (Φu)′ = Φ′u + Φu′; pembatalan Φ′u = AΦu.</p>
<h4>Definisi &amp; notasi</h4><p>Φ(t) adalah sembarang matriks fundamental sistem homogen x′ = A(t)x pada I.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi x_p = Φu ke x_p′ = Ax_p + g memberi Φ′u + Φu′ = AΦu + g. Karena Φ′ = AΦ, kedua suku tersebut saling meniadakan sehingga tersisa Φ(t)u′(t) = g(t).</p>
<h4>Contoh &amp; latihan</h4><p>Ambil Φ(t) = diag(e<sup>t</sup>, e<sup>−t</sup>) dan g(t) = [2, e<sup>t</sup>]ᵀ. Persamaan Φ(t)u′(t) = g(t) memberi u₁′(t) = 2e<sup>−t</sup> dan u₂′(t) = e<sup>2t</sup>, sehingga u′(t) = [2e<sup>−t</sup>, e<sup>2t</sup>]ᵀ selalu memiliki solusi integral. Latihan: buktikan penurunan ini tetap sah bila A = A(t) bergantung pada t.</p>
<h4>Batas Cakupan</h4><p>Tidak memerlukan A konstan maupun A dapat didiagonalisasi.</p>
<h4>Keterkaitan</h4><p>Merupakan generalisasi matriks dari variasi parameter skalar di Buku 05 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membatalkan Φ′u dan AΦu sehingga masih memasukkan Φ′ ke dalam persamaan bagi u′.</p>
</details>
<details>
<summary><h3>B. Menurunkan rumus integral x_p(t) = Φ(t)∫Φ⁻¹(s)g(s)ds</h3></summary>
<p><strong>Catatan:</strong> Mengintegralkan u′(t) = Φ⁻¹(t)g(t) dan mengalikannya dari kiri dengan Φ(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan bentuk tak tentu maupun bentuk tentu (dengan batas bawah t₀) dari variasi parameter.</p>
<h4>Poin bahasan</h4><p>Integral tak tentu vs integral tentu; variabel dummy s; bebas dari pilihan Φ(t).</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk MNA lengkap: x(t) = Φ(t)Φ(t₀)⁻¹x₀ + Φ(t)∫<sub>t₀</sub><sup>t</sup> Φ⁻¹(s)g(s)ds.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan batas bawah t₀ saat menyelesaikan MNA karena integral otomatis bernilai nol di t = t₀ sehingga x(t₀) = x₀!</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Φ(t) = diag(e<sup>t</sup>, e<sup>−t</sup>), g(s) = [1, 1]ᵀ, dan t₀ = 0: ∫₀ᵗ Φ⁻¹(s)g(s)ds = ∫₀ᵗ [e<sup>−s</sup>, e<sup>s</sup>]ᵀds = [1 − e<sup>−t</sup>, e<sup>t</sup> − 1]ᵀ. Mengalikan Φ(t) memberi x_p(t) = [e<sup>t</sup> − 1, 1 − e<sup>−t</sup>]ᵀ dengan x_p(0) = [0, 0]ᵀ. Latihan: buktikan bahwa mengganti Φ(t) menjadi Φ(t)C (C konstanta tak singular) tidak mengubah nilai x_p(t).</p>
<h4>Batas Cakupan</h4><p>Integral harus dievaluasi entri demi entri pada vektor kolom Φ⁻¹(s)g(s).</p>
<h4>Keterkaitan</h4><p>Menjadi rumus inti Bab 3, 4, dan 12 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengeluarkan Φ(t) ke dalam integral atau meletakkan Φ⁻¹(s) di sebelah kanan g(s).</p>
</details>
<details>
<summary><h3>C. Hubungan dengan matriks utama Ψ(t, s) = Φ(t)Φ⁻¹(s)</h3></summary>
<p><strong>Catatan:</strong> Memasukkan Φ(t) yang bergantung hanya pada t ke dalam integral terhadap s (prinsip Duhamel).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan x_p(t) = ∫<sub>t₀</sub><sup>t</sup> Ψ(t, s)g(s)ds dan menafsirkannya sebagai superposisi impuls.</p>
<h4>Poin bahasan</h4><p>Kernel / fungsi Green matriks G(t, s) = Φ(t)Φ⁻¹(s); prinsip Duhamel.</p>
<h4>Definisi &amp; notasi</h4><p>Ψ(t, s) memenuhi Ψ(s, s) = I dan ∂Ψ/∂t = A(t)Ψ(t, s).</p>
<h4>Rumus &amp; prosedur</h4><p>Tafsirkan Ψ(t, s)g(s)ds sebagai respons bebas di waktu t akibat dorongan sesaat g(s)ds yang diberikan pada waktu s.</p>
<h4>Contoh &amp; latihan</h4><p>Pada osilator harmonik A = [[0, 1], [−1, 0]], Ψ(t, s) = [[cos(t−s), sin(t−s)], [−sin(t−s), cos(t−s)]]. Maka x_p(t) = ∫₀ᵗ [sin(t−s)g₂(s), cos(t−s)g₂(s)]ᵀds bila g = [0, g₂]ᵀ. Latihan: verifikasi x_p(0) = 0.</p>
<h4>Batas Cakupan</h4><p>Penerapan fungsi Green pada masalah nilai batas dua titik dibahas pada Rumpun 07.</p>
<h4>Keterkaitan</h4><p>Menghubungkan variasi parameter dengan konvolusi Laplace di Rumpun 04 dan matriks eksponensial Bab 10 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira Ψ(t, s) selalu sama dengan Ψ(t − s) untuk sistem koefisien berubah A(t).</p>
</details>
<details>
<summary><h3>D. Verifikasi langsung solusi variasi parameter</h3></summary>
<p><strong>Catatan:</strong> Membuktikan dengan aturan Leibniz bahwa x_p′(t) = A(t)x_p(t) + g(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk integral variasi parameter dan memastikan semua suku saling cocok.</p>
<h4>Poin bahasan</h4><p>Aturan Leibniz d/dt ∫<sub>t₀</sub><sup>t</sup> f(s)ds = f(t); pembuktian eksak.</p>
<h4>Definisi &amp; notasi</h4><p>x_p′(t) = Φ′(t)∫<sub>t₀</sub><sup>t</sup> Φ⁻¹(s)g(s)ds + Φ(t)Φ⁻¹(t)g(t).</p>
<h4>Rumus &amp; prosedur</h4><p>Karena Φ′ = AΦ dan ΦΦ⁻¹ = I, langsung diperoleh x_p′(t) = A(t)x_p(t) + g(t)!</p>
<h4>Contoh &amp; latihan</h4><p>Cek ini juga berlaku sebagai uji cepat pada setiap contoh soal: evaluasi x_p(t₀) = 0 dan turunkan x_p(t) di t = t₀ untuk memastikan x_p′(t₀) = g(t₀). Latihan: uji pada contoh osilator harmonik Subbab C dengan g₂(s) = 1.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh g(t) kontinu pada interval I.</p>
<h4>Keterkaitan</h4><p>Menjadi protokol audit wajib Bab 12 dan 13 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa suku batas atas Φ(t)Φ⁻¹(t)g(t) saat menurunkan integral.</p>
</details>
<details>
<summary><h3>E. Contoh utuh 2×2 variasi parameter tanpa resonansi</h3></summary>
<p><strong>Catatan:</strong> Mengerjakan satu soal lengkap dari Φ(t), Φ⁻¹(t), integral, hingga verifikasi akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuntaskan satu perhitungan variasi parameter penuh tanpa lompatan langkah.</p>
<h4>Poin bahasan</h4><p>Sistem A = [[0, 1], [−1, 0]], g(t) = [0, 1]ᵀ, t₀ = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan Ψ(t) = [[cos t, sin t], [−sin t, cos t]] dan Ψ⁻¹(s) = [[cos s, −sin s], [sin s, cos s]].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Ψ⁻¹(s)[0, 1]ᵀ = [−sin s, cos s]ᵀ. Integralkan dari 0 ke t: [cos t − 1, sin t]ᵀ. Kalikan Ψ(t) di kiri!</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh x_p(t) = [[cos t, sin t], [−sin t, cos t]][cos t − 1, sin t]ᵀ = [cos²t − cos t + sin²t, −sin t cos t + sin t + sin t cos t]ᵀ = [1 − cos t, sin t]ᵀ! Cek: x_p(0) = [0, 0]ᵀ dan x_p′ = [sin t, cos t]ᵀ = Ax_p + [0, 1]ᵀ! Latihan: ulangi untuk g(t) = [0, sec t]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Contoh ini juga menunjukkan bagaimana variasi parameter otomatis menyertakan suku homogen agar x_p(0) = 0.</p>
<h4>Keterkaitan</h4><p>Menjadi acuan format perhitungan bagi Bab 3 dan 4 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Salah mengalikan baris dan kolom saat menyederhanakan cos²t + sin²t = 1.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Menginvers matriks fundamental</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan langkah perhitungan Φ⁻¹(t) secara cepat untuk matriks fundamental 2×2, 3×3, dan kasus khusus ortogonal/eksponensial.</p>
<details>
<summary><h3>A. Invers matriks fundamental 2×2 dan faktor W(t)</h3></summary>
<p><strong>Catatan:</strong> Menggunakan rumus ad − bc dengan menyederhanakan faktor eksponensial W(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Φ⁻¹(t) untuk Φ(t) berukuran 2×2 dengan cepat dan bebas galat tanda.</p>
<h4>Poin bahasan</h4><p>Rumus invers 2×2; penyederhanaan e<sup>tr(A)t</sup> melalui rumus Abel.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Φ(t) = [[φ₁₁, φ₁₂], [φ₂₁, φ₂₂]], inversnya Φ⁻¹(t) = (1/W(t))[[φ₂₂, −φ₁₂], [−φ₂₁, φ₁₁]].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung W(t) = det Φ(t) (cek terhadap Abel!), tukar posisi diagonal, balik tanda luar diagonal, lalu bagi dengan W(t).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Φ(t) = [[e<sup>2t</sup>, e<sup>−t</sup>], [e<sup>2t</sup>, −2e<sup>−t</sup>]], W(t) = −3e<sup>t</sup>. Maka Φ⁻¹(t) = (−1/3)e<sup>−t</sup>[[−2e<sup>−t</sup>, −e<sup>−t</sup>], [−e<sup>2t</sup>, e<sup>2t</sup>]] = (1/3)[[2e<sup>−2t</sup>, e<sup>−2t</sup>], [e<sup>t</sup>, −e<sup>t</sup>]]. Latihan: verifikasi Φ(t)Φ⁻¹(t) = I.</p>
<h4>Batas Cakupan</h4><p>Untuk ukuran n ≥ 3 gunakan Subbab C atau sifat e<sup>−At</sup>.</p>
<h4>Keterkaitan</h4><p>Mempercepat langkah paling rawan salah dalam variasi parameter (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membalik tanda pangkat eksponensial ketika memindahkan e<sup>tr(A)t</sup> dari penyebut ke dalam matriks.</p>
</details>
<details>
<summary><h3>B. Trik cepat invers untuk matriks eksponensial dan rotasi</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan (e<sup>At</sup>)⁻¹ = e<sup>−At</sup> dan Q⁻¹ = Qᵀ untuk menghindari perhitungan determinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung menuliskan Φ⁻¹(s) cukup dengan mengganti t menjadi −s.</p>
<h4>Poin bahasan</h4><p>Sifat (e<sup>At</sup>)⁻¹ = e<sup>−At</sup>; matriks ortogonal rotasi.</p>
<h4>Definisi &amp; notasi</h4><p>Bila Φ(t) sudah dinormalisasi menjadi e<sup>At</sup>, maka Φ⁻¹(s) = e<sup>−As</sup> tanpa menghitung kofaktor atau invers!</p>
<h4>Rumus &amp; prosedur</h4><p>Cukup substitusi variabel t → −s di seluruh entri e<sup>At</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 1], [0, 2]], e<sup>At</sup> = e<sup>2t</sup>[[1, t], [0, 1]], sehingga langsung diperoleh (e<sup>As</sup>)⁻¹ = e<sup>−2s</sup>[[1, −s], [0, 1]]. Cek: e<sup>2s</sup>e<sup>−2s</sup>[[1, s−s], [0, 1]] = I! Latihan: tulis invers untuk e<sup>At</sup> = e<sup>−t</sup>[[cos 3t, sin 3t], [−sin 3t, cos 3t]].</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku untuk matriks fundamental sembarang Φ(t) yang tidak memenuhi Φ(0) = I.</p>
<h4>Keterkaitan</h4><p>Menghubungkan langsung Buku 18 Bab 11.C dengan Buku 19 Bab 10 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengganti t → −s pada Φ(t) yang belum dinormalisasi (Φ(0) ≠ I), yang menghasilkan invers yang salah!</p>
</details>
<details>
<summary><h3>C. Invers matriks fundamental 3×3</h3></summary>
<p><strong>Catatan:</strong> Menggunakan eliminasi Gauss–Jordan atau kofaktor pada matriks 3×3 berbentuk segitiga dan blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membalik Φ(t) 3×3 untuk matriks diagonal, blok, dan Jordan.</p>
<h4>Poin bahasan</h4><p>Invers matriks blok diag(M₁, M₂); invers blok Jordan 3×3.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk blok Jordan J₃(λ), (e<sup>J₃s</sup>)⁻¹ = e<sup>−λs</sup>[[1, −s, s²/2], [0, 1, −s], [0, 0, 1]].</p>
<h4>Rumus &amp; prosedur</h4><p>Uji selalu Φ(t)Φ⁻¹(t) = I pada seluruh baris dan kolom sebelum mengalikannya dengan g(s).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk matriks segitiga atas Φ(t) = [[e<sup>t</sup>, e<sup>2t</sup>−e<sup>t</sup>, 0], [0, e<sup>2t</sup>, 0], [0, 0, e<sup>−t</sup>]], inversnya dapat dihitung per blok: blok 2×2 atas + blok 1×1 bawah. Latihan: verifikasi Φ·Φ⁻¹ = I.</p>
<h4>Batas Cakupan</h4><p>Untuk matriks 3×3 penuh tak berstruktur, komputasi simbolik sangat dianjurkan.</p>
<h4>Keterkaitan</h4><p>Mendukung soal variasi parameter 3×3 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengubah tanda suku sudut kanan atas (1,3) menjadi −s²/2 pada invers blok Jordan 3×3 (padahal (−s)²/2 = +s²/2!).</p>
</details>
<details>
<summary><h3>D. Mengecek invers menggunakan identitas (Φ⁻¹)′ = −Φ⁻¹A</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan identitas diferensial invers sebagai pemeriksaan independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi Φ⁻¹(t) baik dengan aljabar maupun kalkulus.</p>
<h4>Poin bahasan</h4><p>Identitas Φ(t)Φ⁻¹(t) = I; (Φ⁻¹)′ = −Φ⁻¹A.</p>
<h4>Definisi &amp; notasi</h4><p>Kedua uji harus bernilai benar di seluruh interval I.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan Φ(t) dengan Φ⁻¹(t) secara langsung untuk memastikan matriks identitas I diperoleh tanpa sisa fungsi t.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Φ⁻¹(t) pada Subbab A: baris 1 × kolom 1 = (1/3)(2e<sup>0</sup> + e<sup>0</sup>) = 1; baris 1 × kolom 2 = (1/3)(2e<sup>−3t</sup> − 2e<sup>−3t</sup>) = 0? Cek ulang: (1/3)(2e<sup>−2t</sup>·e<sup>−t</sup> + e<sup>−2t</sup>·(−2e<sup>−t</sup>)) = 0! Latihan: selesaikan cek baris 2.</p>
<h4>Batas Cakupan</h4><p>Cek ΦΦ⁻¹ = I sudah cukup secara aljabar untuk menjamin keabsahan invers.</p>
<h4>Keterkaitan</h4><p>Menguatkan disiplin verifikasi dari Buku 17 Bab 5.E (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menghitung Φ⁻¹(s) pada satu titik s = 0 saja alih-alih untuk semua s.</p>
</details>
<details>
<summary><h3>E. Meminimalkan kesalahan aljabar sebelum integrasi</h3></summary>
<p><strong>Catatan:</strong> Mengajarkan pengelompokan skalar eksponensial e<sup>−λs</sup> saat mengalikan Φ⁻¹(s)g(s).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyederhanakan vektor integran sebelum masuk ke tahap integrasi Bab 4.</p>
<h4>Poin bahasan</h4><p>Penyederhanaan pangkat e<sup>a+b</sup>; pemfaktoran konstanta 1/W(0).</p>
<h4>Definisi &amp; notasi</h4><p>Keluarkan seluruh konstanta skalar di depan tanda integral.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis Φ⁻¹(s) dalam bentuk faktor konstanta × matriks fungsi; (2) kalikan matriks dengan g(s); (3) sederhanakan setiap baris menjadi jumlah fungsi elementer.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab A dengan g(s) = [3e<sup>2s</sup>, 6e<sup>2s</sup>]ᵀ: Φ⁻¹(s)g(s) = [[2e<sup>−2s</sup>, e<sup>−2s</sup>], [e<sup>s</sup>, −e<sup>s</sup>]][e<sup>2s</sup>, 2e<sup>2s</sup>]ᵀ = [4, −e<sup>3s</sup>]ᵀ (sangat sederhana!). Latihan: sederhanakan integran bila g(s) = [e<sup>−s</sup>, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup penyederhanaan integral numerik.</p>
<h4>Keterkaitan</h4><p>Mempersiapkan input bersih bagi Bab 4 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Membiarkan pecahan 1/(−3e<sup>s</sup>) menempel di setiap entri saat mengalikan matriks.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Menghitung integral suku pemaksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih evaluasi integral vektor ∫Φ⁻¹(s)g(s)ds termasuk integrasi parsial dan penanganan suku transenden.</p>
<details>
<summary><h3>A. Integral vektor entri demi entri</h3></summary>
<p><strong>Catatan:</strong> Menekankan bahwa integral vektor adalah vektor dari masing-masing integral komponen skalarnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi ∫<sub>t₀</sub><sup>t</sup> [f₁(s), …, fₙ(s)]ᵀds secara terpisah dan rapi.</p>
<h4>Poin bahasan</h4><p>Linearitas integral vektor; batas bawah t₀ dan batas atas t.</p>
<h4>Definisi &amp; notasi</h4><p>∫<sub>t₀</sub><sup>t</sup> v(s)ds = [∫<sub>t₀</sub><sup>t</sup> v₁(s)ds, …, ∫<sub>t₀</sub><sup>t</sup> vₙ(s)ds]ᵀ.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu periksa konstanta integrasi dengan mengevaluasi seluruh komponen di s = t₀ agar menghasilkan nol.</p>
<h4>Contoh &amp; latihan</h4><p>∫₀ᵗ [4, −e<sup>3s</sup>]ᵀds = [4t, (1 − e<sup>3t</sup>)/3]ᵀ. Cek di t = 0: [0, 0]ᵀ. Latihan: hitung ∫₁ᵗ [2/s, 3s²]ᵀds.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas integral numerik Gauss atau Simpson.</p>
<h4>Keterkaitan</h4><p>Melanjutkan langsung Bab 3.E (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menggabungkan dua komponen vektor menjadi satu jumlah skalar saat mengintegralkan.</p>
</details>
<details>
<summary><h3>B. Integrasi parsial pada suku polinomial kali eksponensial</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan ∫ sᵏe<sup>αs</sup>ds yang sering muncul dari matriks Jordan atau pemaksa polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai tabel atau integrasi parsial berulang tanpa kesalahan tanda.</p>
<h4>Poin bahasan</h4><p>∫ se<sup>αs</sup>ds = e<sup>αs</sup>(s/α − 1/α²); batas bawah t₀ = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada t₀ = 0, suku batas bawah −(−1/α²) = +1/α² tidak boleh diabaikan!</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rumus tabular (turunkan sᵏ, integralkan e<sup>αs</sup>) dengan tanda bergantian +, −, +, ….</p>
<h4>Contoh &amp; latihan</h4><p>∫₀ᵗ se<sup>2s</sup>ds = [e<sup>2s</sup>(s/2 − 1/4)]₀ᵗ = (t/2 − 1/4)e<sup>2t</sup> + 1/4. Cek turunan: (½ + t − ½)e<sup>2t</sup> = te<sup>2t</sup>! Latihan: hitung ∫₀ᵗ se<sup>−s</sup>ds.</p>
<h4>Batas Cakupan</h4><p>Kasus α = 0 menjadi integral polinomial biasa sᵏ⁺¹/(k+1).</p>
<h4>Keterkaitan</h4><p>Sering muncul pada Bab 9 dan 10 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa mengevaluasi suku batas bawah s = 0 pada e<sup>α·0</sup> = 1.</p>
</details>
<details>
<summary><h3>C. Integral suku trigonometri kali eksponensial</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan ∫ e<sup>αs</sup>cos(βs)ds dan ∫ e<sup>αs</sup>sin(βs)ds dari sistem spiral atau pemaksa harmonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus tertutup eksponensial kompleks atau integrasi parsial dua kali.</p>
<h4>Poin bahasan</h4><p>∫ e<sup>αs</sup>cos(βs)ds = e<sup>αs</sup>[α cos βs + β sin βs]/(α² + β²).</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan bagian real dan imajiner dari ∫ e<sup>(α+iβ)s</sup>ds = e<sup>(α+iβ)s</sup>/(α + iβ).</p>
<h4>Rumus &amp; prosedur</h4><p>Rasionalkan penyebut dengan mengalikan (α − iβ)/(α − iβ), lalu pisahkan Re dan Im.</p>
<h4>Contoh &amp; latihan</h4><p>∫₀ᵗ e<sup>−s</sup>cos(2s)ds = [e<sup>−s</sup>(−cos 2s + 2 sin 2s)/5]₀ᵗ = [e<sup>−t</sup>(2 sin 2t − cos 2t) + 1]/5. Cek di t = 0: (−1 + 1)/5 = 0! Latihan: hitung ∫₀ᵗ e<sup>−s</sup>sin(2s)ds.</p>
<h4>Batas Cakupan</h4><p>Metode ansatz Bab 6 jauh lebih cepat untuk g(t) harmonik murni tanpa resonansi.</p>
<h4>Keterkaitan</h4><p>Melengkapi perhitungan Bab 2.E dan Bab 6 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Salah tanda pada koefisien α dan β di pembilang rumus.</p>
</details>
<details>
<summary><h3>D. Menangani integral tak elementer dalam bentuk tertutup</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa bila Φ⁻¹(s)g(s) memuat e<sup>s²</sup> atau sin(s)/s, solusi tetap eksak dalam bentuk integral tentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan jawaban eksak berbasis integral tentu dan menaksir nilainya secara numerik bila diminta.</p>
<h4>Poin bahasan</h4><p>Bentuk integral Duhamel/variasi parameter tak tersederhanakan.</p>
<h4>Definisi &amp; notasi</h4><p>Keberadaan solusi x(t) tetap dijamin oleh teorema eksistensi–keunikan selama g(s) kontinu pada I.</p>
<h4>Rumus &amp; prosedur</h4><p>Biarkan dalam bentuk Φ(t)∫<sub>t₀</sub><sup>t</sup> Φ⁻¹(s)g(s)ds tanpa memaksa antiturunan elementer palsu.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x₁′ = x₁ + e<sup>t²</sup>, x₂′ = −x₂, solusi MNA x(0) = [0, 0]ᵀ ialah x₁(t) = e<sup>t</sup>∫₀ᵗ e<sup>s²−s</sup>ds, x₂(t) = 0. Latihan: tuliskan solusi integral eksak untuk g(t) = [1/(1+t²), (sin t)/t]ᵀ pada t₀ = 1.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas fungsi khusus erf atau Si secara rinci.</p>
<h4>Keterkaitan</h4><p>Menegaskan sifat umum variasi parameter (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengarang rumus antiturunan salah untuk ∫ e<sup>s²</sup>ds.</p>
</details>
<details>
<summary><h3>E. Menyederhanakan hasil akhir setelah perkalian Φ(t)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan suku sejenis dan memisahkan suku homogen bawaan dari respons murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merapikan Φ(t)∫Φ⁻¹(s)g(s)ds ke bentuk ringkas yang mudah dibaca dan diaudit.</p>
<h4>Poin bahasan</h4><p>Pembatalan e<sup>λt</sup>·e<sup>−λt</sup> = 1; identitas trigonometri Pythagoras.</p>
<h4>Definisi &amp; notasi</h4><p>Saat Φ(t) dikalikan hasil integral batas bawah t₀, suku konstan yang berasal dari t₀ otomatis menjadi kelipatan solusi homogen.</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompokkan eksponensial yang sama, periksa x_p(t₀) = 0, lalu verifikasi x_p′(t₀) = g(t₀).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Bab 2.E diperoleh [cos²t − cos t + sin²t, sin t]ᵀ yang langsung menyederhana menjadi [1 − cos t, sin t]ᵀ. Latihan: sederhanakan e<sup>t</sup>[e<sup>−t</sup> − 1] menjadi 1 − e<sup>t</sup>.</p>
<h4>Batas Cakupan</h4><p>Suku homogen bawaan dari batas t₀ tetap sah dan menjamin x_p(t₀) = 0.</p>
<h4>Keterkaitan</h4><p>Menjadi penutup blok variasi parameter umum sebelum metode cepat Bab 5–6 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Membiarkan e<sup>t</sup>·e<sup>−t</sup> tidak disederhanakan sehingga menyulitkan identifikasi respon keadaan mantap.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Suku pemaksa tetapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari kasus paling praktis g(t) = b konstan, titik keseimbangan baru x* = −A⁻¹b, dan pergeseran koordinat.</p>
<details>
<summary><h3>A. Solusi partikular konstan x_p = −A⁻¹b (det A ≠ 0)</h3></summary>
<p><strong>Catatan:</strong> Mencari solusi tetap x′ = 0 secara langsung tanpa mengintegralkan apa pun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung x* = −A⁻¹b dan memverifikasi Ax* + b = 0.</p>
<h4>Poin bahasan</h4><p>Vektor konstanta b; syarat tak singular det A ≠ 0; titik kesetimbangan baru.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x_p(t) ≡ x* konstan, maka x_p′ = 0 sehingga 0 = Ax* + b ⇔ x* = −A⁻¹b.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung A⁻¹, kalikan dengan −b, lalu cek kembali Ax* + b = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−2, 1], [1, −2]] dan b = [3, 0]ᵀ, det A = 3 ≠ 0 dan A⁻¹ = (1/3)[[−2, −1], [−1, −2]], sehingga x* = −A⁻¹b = [2, 1]ᵀ. Cek: A[2,1]ᵀ + [3,0]ᵀ = [−3,0]ᵀ + [3,0]ᵀ = [0,0]ᵀ! Latihan: cari x* untuk A = [[−3, 1], [2, −4]], b = [5, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Jika det A = 0, x* mungkin tidak ada atau tak hingga (lihat Subbab D).</p>
<h4>Keterkaitan</h4><p>Mempercepat perhitungan Bab 16 dan 18 secara drastis (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa tanda negatif sehingga menulis x* = A⁻¹b.</p>
</details>
<details>
<summary><h3>B. Pergeseran koordinat z(t) = x(t) − x*</h3></summary>
<p><strong>Catatan:</strong> Mengubah sistem tak homogen konstan menjadi sistem homogen murni z′ = Az.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA konstan hanya dengan menyelesaikan z(0) = x₀ − x*.</p>
<h4>Poin bahasan</h4><p>Peubah geseran z(t) = x(t) − x*; kesetaraan z′ = x′ = A(z + x*) + b = Az.</p>
<h4>Definisi &amp; notasi</h4><p>z(t) memenuhi sistem homogen z′ = Az dengan nilai awal z(0) = x₀ − x*.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung x* = −A⁻¹b; (2) hitung z(0) = x₀ − x*; (3) selesaikan z(t) = e<sup>At</sup>z(0); (4) tulis x(t) = x* + z(t).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab A dengan x(0) = [5, 1]ᵀ: z(0) = [3, 0]ᵀ. Karena A memiliki λ = −1 ([1,1]ᵀ) dan λ = −3 ([1,−1]ᵀ), z(t) = 1,5[1,1]ᵀe<sup>−t</sup> + 1,5[1,−1]ᵀe<sup>−3t</sup>, sehingga x(t) = [2, 1]ᵀ + 1,5[e<sup>−t</sup>+e<sup>−3t</sup>, e<sup>−t</sup>−e<sup>−3t</sup>]ᵀ. Latihan: cek x(∞) = [2, 1]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem konstan dengan det A ≠ 0.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kaitan langsung dengan stabilitas titik kesetimbangan non-nol (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menghitung z(0) = x* − x₀ (terbalik tanda!).</p>
</details>
<details>
<summary><h3>C. Kapan solusi menuju x* saat t → ∞?</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan kestabilan sistem homogen dengan tercapainya keadaan mantap x*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimpulkan lim<sub>t→∞</sub> x(t) = −A⁻¹b bila seluruh nilai eigen A memiliki Re(λ) < 0.</p>
<h4>Poin bahasan</h4><p>Keadaan mantap (steady-state); peluruhan transien z(t) → 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika seluruh Re(λᵢ) < 0, maka x* = −A⁻¹b adalah penarik global bagi semua syarat awal x₀ ∈ ℝⁿ.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda bagian real seluruh nilai eigen (atau tr < 0, det > 0 untuk 2×2).</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab B, tr A = −4 < 0 dan det A = 3 > 0 ⇒ z(t) → 0 sehingga semua lintasan selalu menuju [2, 1]ᵀ. Latihan: tentukan apakah A = [[−1, 3], [2, −1]] dengan b = [4, 0]ᵀ memiliki keadaan mantap stabil.</p>
<h4>Batas Cakupan</h4><p>Bila ada λ positif, x* tetap solusi konstan tetapi tidak stabil.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi analisis Bab 11 dan 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira adanya x* = −A⁻¹b otomatis menjamin x(t) → x* saat t → ∞.</p>
</details>
<details>
<summary><h3>D. Kasus singular det A = 0 pada pemaksa konstan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan munculnya suku linear a + bt ketika b menyebabkan resonansi dengan nilai eigen λ = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan tebakan x_p(t) = a + bt atau variasi parameter saat det A = 0.</p>
<h4>Poin bahasan</h4><p>Alternatif Fredholm; ansatz x_p = a + bt.</p>
<h4>Definisi &amp; notasi</h4><p>Substitusi x_p = a + bt ke x′ = Ax + b memberi Ab = 0 (melalui Aa + b = c dan Ac = 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Samakan koefisien t: Ac = 0. Samakan konstanta: Aa + b = c. Pastikan c ∈ ker(A) dan selesaikan!</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[0, 1], [0, 0]] dan b = [0, 2]ᵀ (matriks nilpoten indeks 2), ansatz berderajat satu tidak cukup sehingga diperlukan x_p(t) = [t², 2t]ᵀ. Verifikasi: x_p′(t) = [2t, 2]ᵀ = Ax_p(t) + [0, 2]ᵀ. Latihan: selesaikan A = [[−1, 1], [1, −1]], b = [2, 0]ᵀ dengan x_p = a + bt.</p>
<h4>Batas Cakupan</h4><p>Untuk kasus umum singular, variasi parameter Bab 2 selalu berhasil tanpa tebakan derajat.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas metode −A⁻¹b secara jujur (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Memakai x_p = a (tanpa suku t) ketika det A = 0 sehingga sistem Ax = −b tidak punya solusi.</p>
</details>
<details>
<summary><h3>E. Latihan singkat pemaksa tetapan</h3></summary>
<p><strong>Catatan:</strong> Menguji keterampilan menghitung x*, pergeseran z, dan cek MNA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dan mengaudit soal pemaksa tetapan dalam waktu singkat.</p>
<h4>Poin bahasan</h4><p>Hitung x* → z(0) → z(t) → x(t) = x* + z(t).</p>
<h4>Definisi &amp; notasi</h4><p>Selalu periksa Ax* + b = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ulang hasil sebagai x(t) = x_mantap + x_transien.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−1, 0], [2, −3]], b = [4, 1]ᵀ: −x₁* + 4 = 0 ⇒ x₁* = 4; 2(4) − 3x₂* + 1 = 0 ⇒ x₂* = 3. Jadi x* = [4, 3]ᵀ. Latihan: selesaikan MNA untuk x(0) = [6, 3]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Latihan diperluas lengkap di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dengan latihan Bab 14 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan x* kembali ke z(t) pada baris jawaban akhir.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Suku pemaksa harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan metode ansatz eksponensial kompleks untuk g(t) = p cos ωt + q sin ωt serta kasus resonansi ω = β.</p>
<details>
<summary><h3>A. Ansatz eksponensial kompleks x_p = Re(we<sup>iωt</sup>)</h3></summary>
<p><strong>Catatan:</strong> Mengubah sistem diferensial harmonik menjadi satu sistem aljabar linear (iωI − A)w = b₀.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan respons mantap harmonik dengan aljabar matriks kompleks.</p>
<h4>Poin bahasan</h4><p>Vektor amplitudo kompleks w ∈ ℂⁿ; syarat det(iωI − A) ≠ 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika g(t) = Re(b₀e<sup>iωt</sup>), substitusi x_p = Re(we<sup>iωt</sup>) memberi (iωI − A)w = b₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung w = (iωI − A)⁻¹b₀, lalu ambil bagian real Re(we<sup>iωt</sup>) untuk memperoleh x_p(t).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 0], [0, −2]] dan g(t) = [cos t, 0]ᵀ (ω = 1, b₀ = [1, 0]ᵀ): w₁ = 1/(i + 1) = (1 − i)/2, w₂ = 0. Maka x_p₁(t) = Re[(1−i)(cos t + i sin t)/2] = ½(cos t + sin t). Latihan: hitung amplitudo dan beda fase x_p₁.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku bila iω merupakan nilai eigen A (kasus resonansi Subbab C).</p>
<h4>Keterkaitan</h4><p>Sangat penting bagi analisis rangkaian AC dan getaran terpaksa (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan tanda minus pada i² = −1 saat mengambil Re(we<sup>iωt</sup>).</p>
</details>
<details>
<summary><h3>B. Ansatz real x_p(t) = a cos ωt + b sin ωt</h3></summary>
<p><strong>Catatan:</strong> Menyusun dua sistem linear real terkopel untuk vektor amplitudo a dan b.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan a dan b secara langsung tanpa bilangan kompleks.</p>
<h4>Poin bahasan</h4><p>Penyamaan koefisien cos ωt dan sin ωt.</p>
<h4>Definisi &amp; notasi</h4><p>Substitusi menghasilkan ωb = Aa + p dan −ωa = Ab + q.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua persamaan vektor tersebut lalu selesaikan secara eliminasi atau matriks 2n×2n.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 0], [0, −1]] dan g(t) = [2 cos t, 0]ᵀ (p = [2, 0]ᵀ, q = 0): b = −a + [2, 0]ᵀ dan −a = −b ⇒ a = b = [1, 0]ᵀ! Jadi x_p = [cos t, 0]ᵀ + [sin t, 0]ᵀ. Latihan: selesaikan g(t) = [0, 5 sin 2t]ᵀ untuk A = [[0, 1], [−1, 0]].</p>
<h4>Batas Cakupan</h4><p>Hanya praktis tanpa resonansi.</p>
<h4>Keterkaitan</h4><p>Alternatif real terhadap Subbab A (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menukar tanda turunan d/dt(cos ωt) = −ω sin ωt.</p>
</details>
<details>
<summary><h3>C. Fenomena resonansi saat iω adalah nilai eigen A</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kapan det(iωI − A) = 0 sehingga amplitudo respons tumbuh sebanding dengan t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi resonansi dan memakai tebakan x_p(t) = (at + b)cos ωt + (ct + d)sin ωt atau variasi parameter.</p>
<h4>Poin bahasan</h4><p>Frekuensi alamiah ω₀; resonansi murni; pertumbuhan linear t.</p>
<h4>Definisi &amp; notasi</h4><p>Resonansi terjadi jika dan hanya jika salah satu nilai eigen A tepat sama dengan ±iω.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa det(iωI − A): jika nol, gunakan variasi parameter Bab 2 atau ansatz berfaktor t.</p>
<h4>Contoh &amp; latihan</h4><p>Pada osilator A = [[0, 1], [−1, 0]] (λ = ±i) dengan g(t) = [0, cos t]ᵀ (ω = 1), terjadi resonansi murni. Variasi parameter memberi x_p(t) = ½[t sin t, t cos t + sin t]ᵀ yang amplitudonya tumbuh tak terbatas! Latihan: verifikasi x_p′ = Ax_p + [0, cos t]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Sistem dengan redaman (Re(λ) < 0) tidak pernah mengalami resonansi murni tak terbatas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan resonansi skalar Rumpun 02 ke sistem matriks (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan ansatz a cos ωt + b sin ωt pada sistem resonansi sehingga menghasilkan persamaan kontradiktif 0 = 1.</p>
</details>
<details>
<summary><h3>D. Amplitudo dan beda fase respons keadaan mantap</h3></summary>
<p><strong>Catatan:</strong> Mengubah a cos ωt + b sin ωt menjadi bentuk polar R cos(ωt − φ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan amplitudo R = √(a² + b²) dan pergeseran fase φ.</p>
<h4>Poin bahasan</h4><p>Identitas R cos(ωt − φ) = (R cos φ)cos ωt + (R sin φ)sin ωt.</p>
<h4>Definisi &amp; notasi</h4><p>Pada komponen ke-i: Rᵢ = √(aᵢ² + bᵢ²) dan tan φᵢ = bᵢ/aᵢ (sesuaikan kuadran tanda aᵢ, bᵢ).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan kuadran (aᵢ, bᵢ) sebelum menghitung φᵢ agar tidak meleset sebesar π rad.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab A (x_p₁ = ½ cos t + ½ sin t), diperoleh R₁ = √(¼ + ¼) = 1/√2 ≈ 0,707 dan φ₁ = π/4 (tertinggal 45° dari gaya masuk!). Latihan: hitung R dan φ untuk x_p = 3 cos 2t − 4 sin 2t.</p>
<h4>Batas Cakupan</h4><p>Bentuk polar berlaku per komponen skalar.</p>
<h4>Keterkaitan</h4><p>Langsung digunakan untuk menaksir respon mantap Bab 11 dan 17 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengambil arctan(b/a) langsung saat a < 0 tanpa menambahkan π.</p>
</details>
<details>
<summary><h3>E. Audit cepat solusi harmonik</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil ansatz harmonik dengan mengecek koefisien cos ωt dan sin ωt terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji ketepatan x_p(t) secara independen.</p>
<h4>Poin bahasan</h4><p>Pembandingan koefisien sin/cos pada x_p′ dan Ax_p + g.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi sah jika kedua vektor koefisien bernilai sama persis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_p′(t), hitung Ax_p(t) + g(t), lalu bandingkan koefisien cos ωt dan sin ωt satu per satu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x_p = [cos t + sin t, 0]ᵀ dengan A = [[−1, 0], [0, −1]] dan g = [2 cos t, 0]ᵀ: x_p′₁ = −sin t + cos t dan −x_p₁ + 2 cos t = −cos t − sin t + 2 cos t = cos t − sin t (identik!). Latihan: audit hasil Subbab C.</p>
<h4>Batas Cakupan</h4><p>Khusus verifikasi respons mantap harmonik.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan penuh Bab 15 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek komponen pada t = 0 sehingga salah tanda pada suku sin ωt luput terdeteksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Matriks eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum definisi, sifat aljabar, dan aturan hitung matriks eksponensial e<sup>At</sup> sebagai fondasi solusi kompak sistem konstan.</p>
<details>
<summary><h3>A. Definisi deret daya e<sup>At</sup> dan konvergensinya</h3></summary>
<p><strong>Catatan:</strong> Mengingatkan definisi Σ (At)ᵏ/k! dan sifat konvergensi mutlak di seluruh ℝ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan parsial deret e<sup>At</sup> dan membuktikan (e<sup>At</sup>)′ = Ae<sup>At</sup>.</p>
<h4>Poin bahasan</h4><p>Deret pangkat matriks; konvergensi seragam pada selang kompak.</p>
<h4>Definisi &amp; notasi</h4><p>e<sup>At</sup> = I + At + A²t²/2! + A³t³/3! + ….</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan suku demi suku: d/dt(Aᵏtᵏ/k!) = A·(Aᵏ⁻¹tᵏ⁻¹/(k−1)!), lalu faktorkan A di kiri.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[0, 1], [0, 0]], A² = 0 sehingga deret berhenti di suku kedua: e<sup>At</sup> = [[1, t], [0, 1]]. Latihan: hitung 4 suku pertama deret untuk A = [[0, 1], [−1, 0]] dan kenali pola deret cos t dan sin t.</p>
<h4>Batas Cakupan</h4><p>Pendetailan dasar sudah diperkenalkan di Buku 17 Bab 6.C; di sini diperkuat untuk keperluan sistem tak homogen.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi Bab 8, 9, dan 10 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menulis suku pertama deret sebagai angka skalar 1 alih-alih matriks identitas I.</p>
</details>
<details>
<summary><h3>B. Sifat komutatif dan perkalian e<sup>At</sup>e<sup>Bt</sup></h3></summary>
<p><strong>Catatan:</strong> Menegaskan kapan e<sup>(A+B)t</sup> = e<sup>At</sup>e<sup>Bt</sup> berlaku dan kapan gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji komutator AB − BA sebelum memecah matriks eksponensial.</p>
<h4>Poin bahasan</h4><p>Komutator [A, B] = AB − BA; invers (e<sup>At</sup>)⁻¹ = e<sup>−At</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>e<sup>(A+B)t</sup> = e<sup>At</sup>e<sup>Bt</sup> berlaku untuk semua t jika AB = BA.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu periksa AB − BA = 0 saat memecah A menjadi λI + N (selalu komutatif karena λI komutatif dengan semua matriks!).</p>
<h4>Contoh &amp; latihan</h4><p>A = [[0, 1], [0, 0]] dan B = [[0, 0], [1, 0]] memiliki AB = [[1, 0], [0, 0]] ≠ BA = [[0, 0], [0, 1]], sehingga e<sup>(A+B)t</sup> ≠ e<sup>At</sup>e<sup>Bt</sup>! Latihan: buktikan λI selalu komutatif dengan N = A − λI.</p>
<h4>Batas Cakupan</h4><p>Rumus Baker–Campbell–Hausdorff umum berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada perhitungan eigen kembar Bab 9 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Memecah e<sup>(A+B)t</sup> sembarangan untuk dua matriks tidak komutatif.</p>
</details>
<details>
<summary><h3>C. Invarian keserupaan e<sup>P⁻¹APt</sup> = P⁻¹e<sup>At</sup>P</h3></summary>
<p><strong>Catatan:</strong> Membuktikan sifat transformasi basis bagi eksponensial matriks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung e<sup>At</sup> = Pe<sup>Jt</sup>P⁻¹ dari sembarang bentuk kanonik J.</p>
<h4>Poin bahasan</h4><p>Pangkat keserupaan (PBP⁻¹)ᵏ = PBᵏP⁻¹.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A = PBP⁻¹, maka e<sup>At</sup> = Pe<sup>Bt</sup>P⁻¹ untuk semua t ∈ ℝ.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan Aᵏ = PBᵏP⁻¹ ke deret daya lalu keluarkan P di kiri dan P⁻¹ di kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 1], [1, 2]] = PDP⁻¹ dengan D = diag(3, 1), langsung diperoleh e<sup>At</sup> = P·diag(e<sup>3t</sup>, e<sup>t</sup>)·P⁻¹. Latihan: buktikan det(e<sup>At</sup>) = e<sup>tr(A)t</sup> menggunakan sifat ini.</p>
<h4>Batas Cakupan</h4><p>Sifat berlaku bagi seluruh matriks tak singular P atas ℝ atau ℂ.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 18 Bab 5 dan 11 dengan Bab 8–9 buku ini (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menulis e<sup>At</sup> = P⁻¹e<sup>Dt</sup>P ketika definisinya A = PDP⁻¹.</p>
</details>
<details>
<summary><h3>D. Menghitung e<sup>At</sup> menggunakan transformasi Laplace (ringkasan)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan hubungan e<sup>At</sup> = ℒ⁻¹{(sI − A)⁻¹} sebagai cek silang Rumpun 04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus resolven (sI − A)⁻¹ untuk mengecek matriks eksponensial 2×2.</p>
<h4>Poin bahasan</h4><p>Matriks resolven (sI − A)⁻¹; invers Laplace entri per entri.</p>
<h4>Definisi &amp; notasi</h4><p>ℒ{e<sup>At</sup>} = (sI − A)⁻¹.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung sI − A, balik matriks 2×2 tersebut, lalu ambil invers Laplace tiap entri.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[0, 1], [−1, 0]], sI − A = [[s, −1], [1, s]], inversnya (1/(s²+1))[[s, 1], [−1, s]]. Invers Laplace memberi [[cos t, sin t], [−sin t, cos t]] = e<sup>At</sup>! Latihan: hitung e<sup>At</sup> dengan Laplace untuk A = [[2, 1], [0, 2]].</p>
<h4>Batas Cakupan</h4><p>Detail teori Laplace berada pada Rumpun 04.</p>
<h4>Keterkaitan</h4><p>Menghubungkan lintas rumpun antara Rumpun 04 dan Rumpun 05 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis (A − sI)⁻¹ alih-alih (sI − A)⁻¹ sehingga semua tanda terbalik.</p>
</details>
<details>
<summary><h3>E. Ringkasan sifat wajib e<sup>At</sup> untuk sistem tak homogen</h3></summary>
<p><strong>Catatan:</strong> Merangkum lima sifat operasional e<sup>At</sup> yang dipakai langsung di Bab 10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi e<sup>0</sup> = I, (e<sup>At</sup>)⁻¹ = e<sup>−At</sup>, dan Ae<sup>At</sup> = e<sup>At</sup>A.</p>
<h4>Poin bahasan</h4><p>Identitas operasional eksponensial matriks.</p>
<h4>Definisi &amp; notasi</h4><p>Kelima sifat ini menyederhanakan rumus Duhamel x(t) = e<sup>At</sup>x₀ + ∫₀ᵗ e<sup>A(t−s)</sup>g(s)ds.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek e<sup>At</sup> dengan menguji e<sup>A·0</sup> = I dan turunan di t = 0 tepat sama dengan A.</p>
<h4>Contoh &amp; latihan</h4><p>Pada e<sup>At</sup> = e<sup>2t</sup>[[1, t], [0, 1]]: e<sup>0</sup> = I, (e<sup>At</sup>)′|₀ = [[2, 1], [0, 2]] = A, dan det = e<sup>4t</sup>. Latihan: periksa Ae<sup>At</sup> = e<sup>At</sup>A untuk matriks yang sama.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku bagi A konstan.</p>
<h4>Keterkaitan</h4><p>Menjadi penghubung langsung menuju Bab 8–10 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira e<sup>A</sup>·e<sup>B</sup> = e<sup>B</sup>·e<sup>A</sup> untuk dua matriks berbeda A dan B.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Menghitung matriks eksponensial dari eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perhitungan tertutup e<sup>At</sup> pada kasus nilai eigen berbeda (real maupun kompleks).</p>
<details>
<summary><h3>A. Rumus e<sup>At</sup> = Pe<sup>Dt</sup>P⁻¹ untuk eigen real berbeda</h3></summary>
<p><strong>Catatan:</strong> Menerapkan diagonalisasi untuk menghitung e<sup>At</sup> secara sistematis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan seluruh entri e<sup>At</sup> untuk matriks 2×2 dan 3×3 diagonalizable.</p>
<h4>Poin bahasan</h4><p>Matriks modal P; e<sup>Dt</sup> diagonal; invers P⁻¹.</p>
<h4>Definisi &amp; notasi</h4><p>e<sup>At</sup> = P·diag(e<sup>λ₁t</sup>, …, e<sup>λₙt</sup>)·P⁻¹.</p>
<h4>Rumus &amp; prosedur</h4><p>Cari (λᵢ, vᵢ), bentuk P dan P⁻¹, kalikan Pe<sup>Dt</sup>P⁻¹, lalu cek e<sup>0</sup> = I.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[1, 2], [2, 1]] (λ = 3, −1), P = [[1, 1], [1, −1]], P⁻¹ = ½P, memberi e<sup>At</sup> = ½[[e<sup>3t</sup>+e<sup>−t</sup>, e<sup>3t</sup>−e<sup>−t</sup>], [e<sup>3t</sup>−e<sup>−t</sup>, e<sup>3t</sup>+e<sup>−t</sup>]]. Latihan: hitung e<sup>At</sup> untuk A = [[3, 1], [0, 1]].</p>
<h4>Batas Cakupan</h4><p>Untuk matriks defektif digunakan Bab 9.</p>
<h4>Keterkaitan</h4><p>Menerapkan teori Buku 18 Bab 5.D dalam konteks buku ini (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi hasil invers P⁻¹ dengan determinannya.</p>
</details>
<details>
<summary><h3>B. Menghitung e<sup>At</sup> dengan dekomposisi spektral (proyektor)</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan bentuk e<sup>At</sup> = Σ e<sup>λᵢt</sup>Eᵢ menggunakan proyektor Lagrange–Sylvester.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis e<sup>At</sup> 2×2 langsung dengan rumus E₁ = (A − λ₂I)/(λ₁ − λ₂).</p>
<h4>Poin bahasan</h4><p>Proyektor E₁, E₂ dengan E₁ + E₂ = I dan E₁E₂ = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 2×2 dengan λ₁ ≠ λ₂: e<sup>At</sup> = e<sup>λ₁t</sup>(A − λ₂I)/(λ₁ − λ₂) + e<sup>λ₂t</sup>(A − λ₁I)/(λ₂ − λ₁).</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak perlu mencari vektor eigen ataupun invers P⁻¹!</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[1, 2], [2, 1]] (λ₁ = 3, λ₂ = −1): E₁ = (A + I)/4 = ½[[1, 1], [1, 1]] dan E₂ = (A − 3I)/(−4) = ½[[1, −1], [−1, 1]]. Jadi e<sup>At</sup> = e<sup>3t</sup>E₁ + e<sup>−t</sup>E₂ (identik dengan Subbab A!). Latihan: gunakan rumus proyektor untuk A = [[4, 1], [2, 3]].</p>
<h4>Batas Cakupan</h4><p>Khusus nilai eigen berbeda.</p>
<h4>Keterkaitan</h4><p>Alternatif super-cepat untuk verifikasi Bab 10 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Membalik tanda pembagi λ₁ − λ₂ sehingga E₁ + E₂ ≠ I.</p>
</details>
<details>
<summary><h3>C. Menghitung e<sup>At</sup> untuk eigen kompleks konjugat</h3></summary>
<p><strong>Catatan:</strong> Mengubah bentuk e<sup>(α±iβ)t</sup> ke dalam kombinasi cos βt dan sin βt real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung e<sup>At</sup> real untuk matriks 2×2 dengan λ = α ± iβ.</p>
<h4>Poin bahasan</h4><p>A − αI; bagian skala β; rumus e<sup>αt</sup>[I cos βt + ((A − αI)/β)sin βt].</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap matriks real 2×2 dengan nilai eigen α ± iβ (β > 0): e<sup>At</sup> = e<sup>αt</sup>[I cos βt + ((A − αI)/β)sin βt].</p>
<h4>Rumus &amp; prosedur</h4><p>Cukup hitung B = (A − αI)/β, cek B² = −I, lalu langsung tulis e<sup>αt</sup>(I cos βt + B sin βt)!</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−1, 5], [−2, −3]], tr = −4 ⇒ α = −2, det = 13 ⇒ β = √(13 − 4) = 3. Maka B = (A + 2I)/3 = [[1/3, 5/3], [−2/3, −1/3]]. Cek B² = −I! Jadi e<sup>At</sup> = e<sup>−2t</sup>[[cos 3t + (1/3)sin 3t, (5/3)sin 3t], [−(2/3)sin 3t, cos 3t − (1/3)sin 3t]]. Latihan: hitung e<sup>At</sup> untuk A = [[1, 2], [−2, 1]].</p>
<h4>Batas Cakupan</h4><p>Rumus ringkas ini berlaku tepat untuk 2×2 real.</p>
<h4>Keterkaitan</h4><p>Sangat berguna bagi variasi parameter sistem osilasi teredam Bab 15 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi (A − αI) dengan β sehingga turunan di t = 0 salah skala.</p>
</details>
<details>
<summary><h3>D. Perhitungan e<sup>At</sup> 3×3 dari eigen berbeda</h3></summary>
<p><strong>Catatan:</strong> Menerapkan diagonalisasi atau proyektor pada matriks 3×3 berakar real berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dan memverifikasi e<sup>At</sup> 3×3 secara terstruktur.</p>
<h4>Poin bahasan</h4><p>P 3×3; P⁻¹ 3×3; cek e<sup>0</sup> = I dan (e<sup>At</sup>)′|₀ = A.</p>
<h4>Definisi &amp; notasi</h4><p>Pada matriks diagonalizable 3×3, e<sup>At</sup> = e<sup>λ₁t</sup>E₁ + e<sup>λ₂t</sup>E₂ + e<sup>λ₃t</sup>E₃.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Lagrange: E₁ = (A−λ₂I)(A−λ₃I)/[(λ₁−λ₂)(λ₁−λ₃)] untuk menghindari invers matriks 3×3.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = diag(−2, 0, 1), E₁ = diag(1,0,0), E₂ = diag(0,1,0), E₃ = diag(0,0,1) sehingga e<sup>At</sup> = diag(e<sup>−2t</sup>, 1, e<sup>t</sup>). Latihan: hitung proyektor E₁ bagi A = [[1, 0, 0], [1, 2, 0], [1, 0, 3]].</p>
<h4>Batas Cakupan</h4><p>Untuk perhitungan padat 3×3 disarankan memakai perangkat lunak simbolik.</p>
<h4>Keterkaitan</h4><p>Melengkapi keterampilan komputasi sebelum Bab 10 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Melupakan salah satu faktor selisih (λ₁ − λ₃) di penyebut proyektor E₁.</p>
</details>
<details>
<summary><h3>E. Validasi hasil e<sup>At</sup> sebelum digunakan pada Duhamel</h3></summary>
<p><strong>Catatan:</strong> Menetapkan tiga uji cepat yang menjamin e<sup>At</sup> siap masuk ke rumus solusi tak homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi setiap galat e<sup>At</sup> sebelum mengintegralkannya.</p>
<h4>Poin bahasan</h4><p>Uji e<sup>A·0</sup> = I; uji (e<sup>At</sup>)′|₀ = A; uji det(e<sup>At</sup>) = e<sup>tr(A)t</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Ketiga uji harus terpenuhi secara eksak.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah memulai integral ∫e<sup>A(t−s)</sup>g(s)ds sebelum e<sup>At</sup> lolos ketiga uji ini.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab C: e<sup>0</sup> = I; (e<sup>At</sup>)′|₀ = −2I + 3B = A; det = e<sup>−4t</sup>(cos²3t + sin²3t) = e<sup>−4t</sup> (cocok dengan tr A = −4!). Latihan: audit hasil latihan Subbab A.</p>
<h4>Batas Cakupan</h4><p>Khusus verifikasi e<sup>At</sup>.</p>
<h4>Keterkaitan</h4><p>Mencegah perambatan galat ke Bab 10 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Langsung mengintegralkan e<sup>A(t−s)</sup>g(s) tanpa memverifikasi (e<sup>At</sup>)′|₀ = A.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Matriks eksponensial untuk eigen kembar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus eksak e<sup>At</sup> = e<sup>λ₀t</sup>Σ (tN)ᵏ/k! untuk matriks defektif berakar kembar.</p>
<details>
<summary><h3>A. Dekomposisi A = λ₀I + N dengan N nilpoten</h3></summary>
<p><strong>Catatan:</strong> Memisahkan bagian skalar λ₀I dan bagian nilpoten N = A − λ₀I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan Nᵏ = 0 untuk matriks 2×2 dan 3×3 yang seluruh nilai eigennya sama λ₀.</p>
<h4>Poin bahasan</h4><p>Teorema Cayley–Hamilton; indeks nilpoten m ≤ n.</p>
<h4>Definisi &amp; notasi</h4><p>Jika seluruh nilai eigen A sama dengan λ₀, maka N = A − λ₀I bersifat nilpoten (Nⁿ = 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung N = A − λ₀I, periksa N²; jika nol berhenti di orde 1, jika tidak hitung N³.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[3, −1], [1, 1]] (λ₀ = 2 kembar 2), N = [[1, −1], [1, −1]] dan N² = [[0, 0], [0, 0]]! Latihan: hitung N dan N² untuk [[2, 1, 0], [0, 2, 1], [0, 0, 2]].</p>
<h4>Batas Cakupan</h4><p>Hanya untuk matriks dengan satu nilai eigen tunggal kembar penuh (atau per blok Jordan).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 18 Bab 9–11 dengan sistem tak homogen (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangkan λ₀ dari diagonal sehingga N tidak nilpoten.</p>
</details>
<details>
<summary><h3>B. Rumus tertutup 2×2: e<sup>At</sup> = e<sup>λ₀t</sup>(I + tN)</h3></summary>
<p><strong>Catatan:</strong> Menurunkan langsung e<sup>At</sup> untuk setiap matriks 2×2 berakar kembar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung e<sup>At</sup> matriks 2×2 defektif maupun lengkap dalam dua baris.</p>
<h4>Poin bahasan</h4><p>Pemotongan deret e<sup>Nt</sup> = I + tN.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk matriks 2×2 dengan akar kembar λ₀, e<sup>At</sup> = e<sup>λ₀t</sup>[I + t(A − λ₀I)] selalu berlaku (termasuk saat N = 0!).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan N = A − λ₀I ke I + tN lalu kalikan skalar e<sup>λ₀t</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[3, −1], [1, 1]] (λ₀ = 2, N = [[1, −1], [1, −1]]), e<sup>At</sup> = e<sup>2t</sup>[[1+t, −t], [t, 1−t]]. Cek turunan di 0: [[3, −1], [1, 1]] = A! Latihan: hitung e<sup>At</sup> untuk [[−4, 2], [−2, 0]].</p>
<h4>Batas Cakupan</h4><p>Bila N = 0 (A = λ₀I), rumus otomatis menyusut menjadi e<sup>λ₀t</sup>I.</p>
<h4>Keterkaitan</h4><p>Menjadi alat tercepat untuk Bab 10 pada kasus 2×2 defektif (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menambah suku ½t²N² yang sebenarnya nol pada 2×2, atau lupa faktor e<sup>λ₀t</sup>.</p>
</details>
<details>
<summary><h3>C. Rumus tertutup 3×3: e<sup>At</sup> = e<sup>λ₀t</sup>(I + tN + ½t²N²)</h3></summary>
<p><strong>Catatan:</strong> Memperluas pemotongan deret nilpoten ke ukuran 3×3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung N² dengan presisi dan merakit e<sup>At</sup> 3×3.</p>
<h4>Poin bahasan</h4><p>Pangkat kedua nilpoten N²; faktor pembagi 2!.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 3×3 dengan seluruh nilai eigen λ₀, e<sup>At</sup> = e<sup>λ₀t</sup>(I + tN + ½t²N²).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung N = A − λ₀I, kalikan N², cek N³ = 0, lalu jumlahkan I + tN + ½t²N².</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1, 0], [0, 2, 1], [0, 0, 2]], e<sup>At</sup> = e<sup>2t</sup>[[1, t, t²/2], [0, 1, t], [0, 0, 1]]. Latihan: hitung e<sup>At</sup> untuk [[−1, 1, 1], [0, −1, 1], [0, 0, −1]].</p>
<h4>Batas Cakupan</h4><p>Untuk 3×3 dengan dua nilai eigen berbeda (mis. λ₁ kembar 2 dan λ₂ tunggal), gunakan Subbab D.</p>
<h4>Keterkaitan</h4><p>Melengkapi kasus 3×3 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis koefisien N² sebagai t² tanpa membaginya dengan 2!.</p>
</details>
<details>
<summary><h3>D. Kasus campuran 3×3: satu akar kembar 2 dan satu tunggal</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan faktorisasi (A − λ₁I)²(A − λ₂I) = 0 dengan proyektor untuk menghitung e<sup>At</sup>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung e<sup>At</sup> bagi matriks 3×3 blok campuran tanpa bentuk Jordan penuh.</p>
<h4>Poin bahasan</h4><p>Dekomposisi spektral untuk akar kembar; A = λ₁I + N pada blok 2×2.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk blok diagonal diag(J₂(λ₁), [λ₂]), e<sup>At</sup> = diag(e<sup>λ₁t</sup>(I + tN₁), e<sup>λ₂t</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan dekomposisi blok bila tampak; bila tidak, gunakan transformasi P·diag(J₂(λ₁), λ₂)·P⁻¹.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[1, 1, 0], [0, 1, 0], [0, 0, 3]], langsung diperoleh e<sup>At</sup> = [[e<sup>t</sup>, te<sup>t</sup>, 0], [0, e<sup>t</sup>, 0], [0, 0, e<sup>3t</sup>]]. Latihan: hitung invers e<sup>−At</sup>.</p>
<h4>Batas Cakupan</h4><p>Algoritma Putzer 3×3 umum disajikan dalam literatur lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi variasi kasus sebelum Bab 10 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mencampur nilai eigen λ₂ ke dalam eksponensial blok λ₁.</p>
</details>
<details>
<summary><h3>E. Sifat e<sup>−As</sup> untuk integrasi Duhamel kasus kembar</h3></summary>
<p><strong>Catatan:</strong> Menyiapkan bentuk e<sup>A(t−s)</sup> langsung dengan mengganti t menjadi (t − s).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun kernel Duhamel e<sup>A(t−s)</sup> tanpa menghitung invers Φ⁻¹(s).</p>
<h4>Poin bahasan</h4><p>Substitusi langsung t → t − s.</p>
<h4>Definisi &amp; notasi</h4><p>e<sup>A(t−s)</sup> = e<sup>λ₀(t−s)</sup>[I + (t − s)N] untuk 2×2 defektif.</p>
<h4>Rumus &amp; prosedur</h4><p>Ganti setiap t di rumus e<sup>At</sup> dengan (t − s), kalikan g(s), lalu integralkan terhadap s dari t₀ ke t.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [0, 2]], e<sup>A(t−s)</sup> = e<sup>2(t−s)</sup>[[1, t−s], [0, 1]]. Jika g(s) = [0, e<sup>2s</sup>]ᵀ, integrannya sangat bersih: e<sup>2t</sup>[t−s, 1]ᵀ! Latihan: integralkan dari 0 ke t.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem konstan.</p>
<h4>Keterkaitan</h4><p>Langsung digunakan pada Bab 10 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Salah menulis (s − t) alih-alih (t − s) saat menyusun kernel Duhamel.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Solusi tak homogen dengan matriks eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan e<sup>At</sup> dan variasi parameter ke dalam rumus Duhamel x(t) = e<sup>A(t−t₀)</sup>x₀ + ∫<sub>t₀</sub><sup>t</sup> e<sup>A(t−s)</sup>g(s)ds.</p>
<details>
<summary><h3>A. Penurunan rumus Duhamel dari variasi parameter</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa memilih Φ(t) = e<sup>At</sup> otomatis menghasilkan rumus Duhamel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menjelaskan setiap suku rumus Duhamel.</p>
<h4>Poin bahasan</h4><p>Substitusi Φ(t) = e<sup>At</sup> dan Φ⁻¹(s) = e<sup>−As</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>x(t) = e<sup>A(t−t₀)</sup>x₀ + ∫<sub>t₀</sub><sup>t</sup> e<sup>A(t−s)</sup>g(s)ds.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan sifat e<sup>At</sup>e<sup>−As</sup> = e<sup>A(t−s)</sup> untuk menggabungkan kedua faktor eksponensial ke dalam satu kernel.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = diag(−1, 2), x₀ = [1, 0]ᵀ, dan g(s) = [0, 2]ᵀ pada t₀ = 0: e<sup>At</sup>x₀ = [e<sup>−t</sup>, 0]ᵀ dan ∫₀ᵗ [0, 2e<sup>2(t−s)</sup>]ᵀds = [0, e<sup>2t</sup> − 1]ᵀ, sehingga x(t) = [e<sup>−t</sup>, e<sup>2t</sup> − 1]ᵀ. Latihan: buktikan rumus ini juga sama dengan konvolusi Laplace ℒ⁻¹{(sI−A)⁻¹G(s)}.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk matriks konstan A.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Bab 2.C menggunakan hasil Bab 8–9 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menggunakan e<sup>A(s−t)</sup> yang terbalik tanda pada integral Duhamel.</p>
</details>
<details>
<summary><h3>B. Contoh lengkap Duhamel pada sistem eigen berbeda</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan MNA tak homogen 2×2 memakai rumus Duhamel secara tuntas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi ∫₀ᵗ e<sup>A(t−s)</sup>g(s)ds dan memeriksa hasilnya.</p>
<h4>Poin bahasan</h4><p>A = [[1, 0], [0, −2]], g(s) = [e<sup>s</sup>, 6]ᵀ, x(0) = [2, 1]ᵀ.</p>
<h4>Definisi &amp; notasi</h4><p>e<sup>A(t−s)</sup> = diag(e<sup>t−s</sup>, e<sup>−2(t−s)</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan e<sup>A(t−s)</sup>g(s), integralkan terhadap s dari 0 ke t, lalu tambahkan e<sup>At</sup>x₀.</p>
<h4>Contoh &amp; latihan</h4><p>Integran: [e<sup>t</sup>, 6e<sup>−2t+2s</sup>]ᵀ. Integral: [te<sup>t</sup>, 3(1 − e<sup>−2t</sup>)]ᵀ. Ditambah e<sup>At</sup>x₀ = [2e<sup>t</sup>, e<sup>−2t</sup>]ᵀ memberi x(t) = [(2 + t)e<sup>t</sup>, 3 − 2e<sup>−2t</sup>]ᵀ! Cek: x(0) = [2, 1]ᵀ, x₁′ = (3+t)e<sup>t</sup> = x₁ + e<sup>t</sup>, x₂′ = 4e<sup>−2t</sup> = −2x₂ + 6. Latihan: ulangi bila x(0) = [0, 3]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Menunjukkan betapa bersihnya Duhamel ketika terjadi resonansi eksponensial (e<sup>t</sup> cocok dengan λ₁ = 1!).</p>
<h4>Keterkaitan</h4><p>Membandingkan efisiensi Duhamel vs ansatz Bab 5–6 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengintegralkan e<sup>t</sup> terhadap s sebagai ½e<sup>2t</sup> alih-alih te<sup>t</sup> (t konstan terhadap s!).</p>
</details>
<details>
<summary><h3>C. Contoh lengkap Duhamel pada sistem eigen kembar</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem defektif 2×2 dengan gaya pemaksa resonan e<sup>λ₀t</sup>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghasilkan suku kuadrat t²e<sup>λ₀t</sup> secara otomatis dari Duhamel.</p>
<h4>Poin bahasan</h4><p>A = [[2, 1], [0, 2]], g(s) = [0, e<sup>2s</sup>]ᵀ, x(0) = [1, 0]ᵀ.</p>
<h4>Definisi &amp; notasi</h4><p>Dari Bab 9.E, e<sup>A(t−s)</sup>g(s) = e<sup>2t</sup>[t − s, 1]ᵀ.</p>
<h4>Rumus &amp; prosedur</h4><p>Keluarkan e<sup>2t</sup> di depan integral terhadap s, lalu integralkan [t − s, 1]ᵀ dari 0 ke t.</p>
<h4>Contoh &amp; latihan</h4><p>Integral menghasilkan e<sup>2t</sup>[½t², t]ᵀ. Ditambah e<sup>At</sup>[1, 0]ᵀ = [e<sup>2t</sup>, 0]ᵀ memberi x(t) = e<sup>2t</sup>[1 + ½t², t]ᵀ! Cek: x(0) = [1, 0]ᵀ, x₁′ = e<sup>2t</sup>(2 + t + t²) = 2x₁ + x₂, x₂′ = e<sup>2t</sup>(1 + 2t) = 2x₂ + e<sup>2t</sup>. Latihan: selesaikan bila g(s) = [1, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tanpa perlu menebak pangkat t pada ansatz!</p>
<h4>Keterkaitan</h4><p>Menunjukkan keunggulan utama matriks eksponensial pada kasus resonansi defektif (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa memisahkan variabel t dari s saat mengintegralkan (t − s)ds = ts − ½s² = ½t².</p>
</details>
<details>
<summary><h3>D. Menangani suku pemaksa terpotong (piecewise)</h3></summary>
<p><strong>Catatan:</strong> Menerapkan integral Duhamel untuk gaya luar yang menyala lalu mati pada selang [0, T].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memecah batas integral Duhamel menjadi dua cabang t ≤ T dan t > T.</p>
<h4>Poin bahasan</h4><p>Fungsi tangga; pemecahan batas ∫₀ᵗ = ∫₀ᵀ + ∫ᵀᵗ.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk g(s) = b pada 0 ≤ s ≤ T dan g(s) = 0 pada s > T, batas atas integral berhenti di T saat t > T.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis respons sebagai fungsi sepotong-sepotong dan pastikan kontinuitas x(T⁻) = x(T⁺).</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = −x + g(t), x(0) = 0, dengan g(t) = 1 (0 ≤ t ≤ 2) dan 0 (t > 2): untuk t ≤ 2 diperoleh 1 − e<sup>−t</sup>; untuk t > 2 diperoleh ∫₀² e<sup>−(t−s)</sup>ds = e<sup>−t</sup>(e² − 1). Cek di t = 2: keduanya 1 − e<sup>−2</sup>! Latihan: perluas untuk sistem 2×2 diagonal.</p>
<h4>Batas Cakupan</h4><p>Penggunaan fungsi Heaviside/Dirac lengkap dibahas pada Rumpun 04.</p>
<h4>Keterkaitan</h4><p>Menjadi aplikasi nyata penting dalam rekayasa kendali (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Tetap mengintegralkan sampai t pada t > T alih-alih menghentikan batas atas di T.</p>
</details>
<details>
<summary><h3>E. Checklist perbandingan Duhamel vs Variasi Parameter Φ(t)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan keduanya untuk membantu memilih jalur tercepat saat ujian atau pemodelan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan memakai Φ(t) biasa vs e<sup>At</sup>.</p>
<h4>Poin bahasan</h4><p>Perbandingan langkah kerja: konstan → Duhamel; koefisien waktu A(t) → Φ(t)∫Φ⁻¹g.</p>
<h4>Definisi &amp; notasi</h4><p>Keduanya identik secara matematis karena e<sup>At</sup> adalah kasus khusus Φ(t) dengan Φ(0) = I.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Duhamel untuk A konstan dan t₀ = 0; gunakan Φ(t) biasa bila Φ(t) sudah diberikan atau A = A(t).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[0, 1], [0, 0]], g(t) = [0, 1]ᵀ, dan x(0) = [1, 0]ᵀ, rumus Duhamel dengan e<sup>A(t−s)</sup> = [[1, t−s], [0, 1]] langsung memberi x(t) = [1, 0]ᵀ + ∫₀ᵗ [t−s, 1]ᵀds = [1 + ½t², t]ᵀ. Latihan: selesaikan ulang contoh Subbab B memakai Φ(t) = diag(e<sup>t</sup>, e<sup>−2t</sup>) dan pastikan hasilnya persis sama.</p>
<h4>Batas Cakupan</h4><p>Tidak ada perbedaan akurasi bila seluruh langkah benar.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian metode konstruktif sebelum masuk ke analisis respons Bab 11 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mencoba memakai e<sup>A(t−s)</sup> pada sistem berkoefisien berubah A(t).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Respon keadaan mantap dan peralihan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan solusi total x(t) menjadi komponen peralihan (transien) dan keadaan mantap (steady-state).</p>
<details>
<summary><h3>A. Pemisahan x(t) = x_transien(t) + x_mantap(t)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kapan x_h(t) berperan sebagai respons transien yang meluruh ke nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan respons sementara dan respons jangka panjang secara jelas.</p>
<h4>Poin bahasan</h4><p>Kondisi seluruh Re(λᵢ) < 0; hilangnya pengaruh syarat awal x₀.</p>
<h4>Definisi &amp; notasi</h4><p>Bila seluruh nilai eigen A memiliki bagian real negatif, maka lim<sub>t→∞</sub> x_h(t) = 0 sehingga x(t) ≈ x_p(t) untuk t besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis x(t) = e<sup>At</sup>(x₀ − x_p(0)) + x_p(t); suku pertama adalah respons transien, suku kedua (bebas dari x₀) adalah respons mantap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x(t) = [2, 1]ᵀ + 1,5[e<sup>−t</sup>+e<sup>−3t</sup>, e<sup>−t</sup>−e<sup>−3t</sup>]ᵀ (Bab 5.B), suku [2, 1]ᵀ adalah keadaan mantap dan sisanya meluruh ke nol. Latihan: identifikasi bagian transien dan mantap pada solusi Bab 10.B.</p>
<h4>Batas Cakupan</h4><p>Jika ada nilai eigen berbagian real ≥ 0, pemisahan transien–mantap tidak berlaku.</p>
<h4>Keterkaitan</h4><p>Menjadi konsep penghubung menuju Bab 17 dan 18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira seluruh suku yang berasal dari x_p otomatis merupakan keadaan mantap tanpa mengecek stabilitas A.</p>
</details>
<details>
<summary><h3>B. Waktu selesai (settling time) respons transien</h3></summary>
<p><strong>Catatan:</strong> Menaksir kapan sistem praktis sudah memasuki keadaan mantap (selisih ≤ 2% atau ≤ 5%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung t<sub>95%</sub> ≈ 3τ dan t<sub>98%</sub> ≈ 4τ dari mode paling lambat.</p>
<h4>Poin bahasan</h4><p>Konstanta waktu τ = 1/min|Re(λᵢ)|.</p>
<h4>Definisi &amp; notasi</h4><p>Setelah t = 4τ, sisa respons transien berkurang menjadi kurang dari e<sup>−4</sup> ≈ 1,8% dari amplitudo awalnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan nilai eigen dengan Re(λ) paling dekat 0 dari kiri, hitung τ, lalu kalikan 3 atau 4.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dua tangki A = [[−0,05, 0,02], [0,02, −0,05]] (λ = −0,03 dan −0,07), mode lambat τ = 1/0,03 ≈ 33,3 menit ⇒ keadaan mantap tercapai 95% sekitar 100 menit dan 98% sekitar 133 menit! Latihan: hitung settling time 98% bagi rangkaian dengan λ = −2 dan −5.</p>
<h4>Batas Cakupan</h4><p>Hanya perkiraan praktis; nilai pasti bergantung pada besar z(0).</p>
<h4>Keterkaitan</h4><p>Memperkuat Buku 17 Bab 16.D pada sistem berpengaduk Bab 18 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Memakai nilai eigen tercepat λ = −0,07 untuk menghitung waktu selesai sistem.</p>
</details>
<details>
<summary><h3>C. Ketidaktergantungan keadaan mantap pada syarat awal</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa dua percobaan dengan syarat awal berbeda selalu konvergen ke x_mantap(t) yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan ‖x₁(t) − x₂(t)‖ → 0 bila kedua sistem memiliki g(t) sama dan A stabil.</p>
<h4>Poin bahasan</h4><p>Selisih dua solusi δx(t) = x₁(t) − x₂(t) memenuhi sistem homogen δx′ = Aδx.</p>
<h4>Definisi &amp; notasi</h4><p>Karena seluruh Re(λᵢ) < 0, δx(t) = e<sup>At</sup>(x₁(0) − x₂(0)) → 0 saat t → ∞.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk analisis jangka panjang cukup fokus pada x_p(t) saja tanpa terbebani variasi x₀.</p>
<h4>Contoh &amp; latihan</h4><p>Dua tangki identik yang dimulai dari kosong [0, 0]ᵀ dan penuh [200, 100]ᵀ keduanya menuju konsentrasi mantap sama [142,9; 57,1]ᵀ kg saat t → ∞. Latihan: buktikan selisih kedua lintasan meluruh seperti e<sup>−0,03t</sup>.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku untuk sistem tak stabil atau sistem nonlinier dengan banyak titik setimbang.</p>
<h4>Keterkaitan</h4><p>Menjelaskan konsep memori pudar pada sistem linier stabil (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira keadaan mantap ikut berubah jika jumlah awal zat ditingkatkan.</p>
</details>
<details>
<summary><h3>D. Respon mantap harmonik dan kurva resonansi</h3></summary>
<p><strong>Catatan:</strong> Mengkaji bagaimana amplitudo keadaan mantap R(ω) berubah terhadap frekuensi gaya luar ω.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali frekuensi yang memaksimalkan penguatan respons pada sistem teredam.</p>
<h4>Poin bahasan</h4><p>Fungsi transfer matriks H(iω) = (iωI − A)⁻¹; puncak resonansi praktis.</p>
<h4>Definisi &amp; notasi</h4><p>Pada g(t) = Re(b₀e<sup>iωt</sup>), respons mantap beramplitudo ‖(iωI − A)⁻¹b₀‖.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi ‖(iωI − A)⁻¹b₀‖ pada ω kecil (mendekati A⁻¹b₀), ω ≈ frekuensi alamiah, dan ω besar (mendekati 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada osilator teredam x₁′ = x₂, x₂′ = −x₁ − 0,2x₂ + cos ωt, di ω = 0 amplitudo 1, di ω = 1 (dekat resonansi) amplitudo melonjak menjadi 5, dan di ω = 10 turun menjadi ≈ 0,01! Latihan: hitung amplitudo di ω = 2.</p>
<h4>Batas Cakupan</h4><p>Analisis diagram Bode penuh dibahas pada mata kuliah Sistem Kendali.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 6.D dengan taksiran respon Bab 17 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira amplitudo selalu maksimum saat ω → 0.</p>
</details>
<details>
<summary><h3>E. Ringkasan diagnostik sistem terbuka vs tertutup</h3></summary>
<p><strong>Catatan:</strong> Membandingkan keseimbangan nol (homogen) terhadap keseimbangan konstan/periodik (tak homogen).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan perilaku sistem saat gaya luar dimatikan versus tetap aktif.</p>
<h4>Poin bahasan</h4><p>Keseimbangan sistem tertutup vs terbuka.</p>
<h4>Definisi &amp; notasi</h4><p>Mematikan g(t) selalu mengembalikan sistem stabil ke 0; menyalakan g(t) konstan memindahkan keseimbangan ke −A⁻¹b.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda g(t): bila 0 → equilibrium 0; bila b → equilibrium −A⁻¹b; bila harmonik → orbit periodik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem dua tangki Bab 18, bila keran larutan garam ditutup (g = 0) maka Q → [0, 0]ᵀ; bila dibuka (g = [6, 0]ᵀ) maka Q → [1000/7, 400/7]ᵀ kg. Latihan: deskripsikan respons bila keran dibuka berkala sin ωt.</p>
<h4>Batas Cakupan</h4><p>Sistem nonlinier berosilasi (limit cycle) dibahas di Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Merangkum pemahaman konseptual sebelum tabel langkah Bab 12 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan kondisi tanpa gaya luar dengan kondisi gaya luar konstan tak nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Tabel langkah variasi matriks</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum daftar langkah baku variasi parameter, Duhamel, dan koefisien tak tentu agar bebas kesalahan urutan.</p>
<details>
<summary><h3>A. Tabel langkah variasi parameter umum Φ(t)</h3></summary>
<p><strong>Catatan:</strong> Menyediakan 5 langkah urut bagi sistem x′ = A(t)x + g(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh urutan tanpa melompati invers atau verifikasi.</p>
<h4>Poin bahasan</h4><p>Langkah 1–5: Φ(t) → Φ⁻¹(s) → Φ⁻¹(s)g(s) → integral → Φ(t)×integral.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan batas bawah t₀ untuk langsung memenuhi x_p(t₀) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu audit Φ(t)Φ⁻¹(t) = I sebelum melakukan integrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Terapkan pada x′ = [[1, 0], [0, −1]]x + [e<sup>t</sup>, 2]ᵀ, x(0) = [0, 0]ᵀ: hasilnya langsung x(t) = [te<sup>t</sup>, 2(1 − e<sup>−t</sup>)]ᵀ. Latihan: ikuti 5 langkah untuk x(0) = [1, 3]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Berlaku umum untuk A konstan maupun A(t).</p>
<h4>Keterkaitan</h4><p>Referensi operasional Bab 2–4 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Melompati langkah cek ΦΦ⁻¹ = I.</p>
</details>
<details>
<summary><h3>B. Tabel langkah rumus Duhamel e<sup>At</sup></h3></summary>
<p><strong>Catatan:</strong> Menyediakan alur cepat khusus matriks konstan A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Duhamel dalam 4 langkah ringkas.</p>
<h4>Poin bahasan</h4><p>Langkah 1–4: e<sup>At</sup> → e<sup>A(t−s)</sup> → integral → tambah e<sup>A(t−t₀)</sup>x₀.</p>
<h4>Definisi &amp; notasi</h4><p>Wajib verifikasi e<sup>0</sup> = I dan (e<sup>At</sup>)′|₀ = A.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan saat g(t) menyebabkan resonansi atau berbentuk sepotong-sepotong.</p>
<h4>Contoh &amp; latihan</h4><p>Terapkan pada A = [[2, 1], [0, 2]], g = [0, e<sup>2t</sup>]ᵀ (Bab 10.C) dan pastikan setiap langkah tepat. Latihan: ulangi untuk g = [e<sup>2t</sup>, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk A konstan.</p>
<h4>Keterkaitan</h4><p>Referensi operasional Bab 7–10 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa memisahkan variabel t dari s di dalam integral.</p>
</details>
<details>
<summary><h3>C. Tabel tebakan cepat koefisien tak tentu</h3></summary>
<p><strong>Catatan:</strong> Merangkum pasangan bentuk g(t) → ansatz x_p(t) (bila tidak terjadi resonansi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih ansatz tepat tanpa kelebihan atau kekurangan suku.</p>
<h4>Poin bahasan</h4><p>Konstan b → a; e<sup>rt</sup>b → e<sup>rt</sup>a; cos/sin ωt → a cos ωt + b sin ωt; polinomial t → derajat sama.</p>
<h4>Definisi &amp; notasi</h4><p>Hanya sah bila tidak ada r (atau ±iω) yang menjadi nilai eigen A.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila resonansi terdeteksi (det(rI − A) = 0), alihkan ke Duhamel atau tambahkan faktor t.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk g(t) = [t, 1]ᵀ (tanpa λ = 0), tebakan x_p(t) = at + b dengan a, b ∈ ℝ². Latihan: tulis tebakan tepat bagi g(t) = [e<sup>−t</sup>, 0]ᵀ bila λ = {−2, −3}.</p>
<h4>Batas Cakupan</h4><p>Berhati-hati: pada sistem defektif resonan diperlukan derajat hingga t<sup>m</sup> (sesuai ukuran blok Jordan).</p>
<h4>Keterkaitan</h4><p>Referensi cepat Bab 5–6 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menghilangkan suku cos saat g hanya memuat sin (atau sebaliknya).</p>
</details>
<details>
<summary><h3>D. Tabel uji kebenaran akhir solusi tak homogen</h3></summary>
<p><strong>Catatan:</strong> Menyusun 4 cek wajib yang memvalidasi setiap jawaban MNA tak homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada kesalahan tersembunyi sebelum menutup soal.</p>
<h4>Poin bahasan</h4><p>Cek x(t₀) = x₀; cek x′(t) = Ax(t) + g(t); cek satuan; cek t → ∞.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat uji wajib lolos bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan uji secara eksplisit di baris akhir lembar kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x(t) = [(2+t)e<sup>t</sup>, 3 − 2e<sup>−2t</sup>]ᵀ (Bab 10.B): x(0) = [2, 1]ᵀ, x₁′ − x₁ = e<sup>t</sup>, x₂′ + 2x₂ = 6 (semua tepat!). Latihan: buat tabel cek bagi solusi Bab 5.B.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh metode buku ini.</p>
<h4>Keterkaitan</h4><p>Menyiapkan disiplin audit sebelum Bab 13 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengecek x_h′ = Ax_h saja tanpa mengecek Ax_p + g = x_p′.</p>
</details>
<details>
<summary><h3>E. Peta keputusan memilih metode paling efisien</h3></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh tabel Bab 12 dalam satu diagram keputusan teks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghemat waktu dengan memilih metode yang paling cocok.</p>
<h4>Poin bahasan</h4><p>Klasifikasi A (konstan vs A(t)) dan g(t) (konstan, harmonik, eksponensial, sembarang).</p>
<h4>Definisi &amp; notasi</h4><p>Tidak ada satu metode yang paling cepat untuk semua jenis soal.</p>
<h4>Rumus &amp; prosedur</h4><p>A(t) → Φ(t)∫Φ⁻¹g; A konstan &amp; g konstan → −A⁻¹b; A konstan &amp; g harmonik non-resonan → ansatz kompleks; lainnya → Duhamel.</p>
<h4>Contoh &amp; latihan</h4><p>Soal dua tangki dengan aliran masuk konstan (Bab 18) paling cepat diselesaikan dengan x* = −A⁻¹b + pergeseran z = x − x*. Latihan: petakan metode terbaik untuk lima contoh g(t) berbeda.</p>
<h4>Batas Cakupan</h4><p>Metode Laplace tetap menjadi opsi pelengkap (Rumpun 04).</p>
<h4>Keterkaitan</h4><p>Penutup ringkasan metodologi sebelum Bab 13 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menjalankan integrasi penuh Duhamel ketika soal hanya berupa pemaksa konstan sederhana.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kesalahan umum sistem tak homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis jebakan paling sering pada sistem tak homogen, variasi parameter, dan matriks eksponensial.</p>
<details>
<summary><h3>A. Menentukan konstanta c dari syarat awal sebelum menambah x_p</h3></summary>
<p><strong>Catatan:</strong> Mengoreksi kesalahan klasik yang mengabaikan kontribusi x_p(t₀).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi ketidaksesuaian x(t₀) = x₀ + x_p(t₀) dan memperbaikinya.</p>
<h4>Poin bahasan</h4><p>Aturan wajib: c = Φ(t₀)⁻¹[x₀ − x_p(t₀)].</p>
<h4>Definisi &amp; notasi</h4><p>x_p(t₀) sering tidak nol (mis. pada x_p konstan atau cos ωt).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu gabungkan x = x_h + x_p terlebih dahulu, baru substitusi t = t₀.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = −x + 4, x(0) = 1: x_p = 4, sehingga x = ce<sup>−t</sup> + 4 ⇒ c = 1 − 4 = −3 (bukan c = 1!). Latihan: deteksi kesalahan serupa pada x₁′ = −x₁ + 2 cos t, x₁(0) = 0.</p>
<h4>Batas Cakupan</h4><p>Tidak terjadi bila memakai batas bawah t₀ pada integral Duhamel.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 1.D (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menulis c = x₀ untuk x_h lalu menempelkan x_p di akhir.</p>
</details>
<details>
<summary><h3>B. Salah urutan perkalian Φ(t) dan Φ⁻¹(s) pada variasi parameter</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki kesalahan menaruh matriks di luar/dalam integral secara terbalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi dimensi dan urutan matriks pada x_p = Φ(t)∫Φ⁻¹(s)g(s)ds.</p>
<h4>Poin bahasan</h4><p>Perkalian kiri wajib; sifat tak komutatif.</p>
<h4>Definisi &amp; notasi</h4><p>Φ⁻¹(s) harus di sebelah kiri vektor g(s); Φ(t) di sebelah kiri integral.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji posisi: g(s) berukuran n×1 sehingga g(s)Φ⁻¹(s) bahkan tak terdefinisi secara dimensi!</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Φ(t) = diag(e<sup>t</sup>, e<sup>−t</sup>) dan g(s) = [1, 1]ᵀ, urutan benar Φ(1)∫₀¹ Φ⁻¹(s)g(s)ds menghasilkan [e − 1, 1 − e<sup>−1</sup>]ᵀ ≈ [1,718; 0,632]ᵀ. Jika Φ(t) keliru dimasukkan sebagai Φ(s), hasilnya menjadi ∫₀¹ g(s)ds = [1, 1]ᵀ (salah!). Latihan: identifikasi dua kesalahan urutan pada rumus usulan ∫Φ⁻¹(s)Φ(t)g(s)ds.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh n ≥ 2.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 2.B dan 3.A (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira Φ(t) dan Φ⁻¹(s) selalu saling meniadakan padahal t ≠ s.</p>
</details>
<details>
<summary><h3>C. Menganggap variabel t ikut terintegralkan terhadap s</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki kesalahan kalkulus dalam integral Duhamel ∫₀ᵗ e<sup>A(t−s)</sup>g(s)ds.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan faktor fungsi t ke luar integral sebelum mengintegralkan terhadap s.</p>
<h4>Poin bahasan</h4><p>t adalah parameter konstan terhadap variabel integrasi s.</p>
<h4>Definisi &amp; notasi</h4><p>∫₀ᵗ e<sup>t</sup> ds = te<sup>t</sup>, bukan e<sup>t</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis e<sup>A(t−s)</sup> = e<sup>At</sup>e<sup>−As</sup> dan tarik keluar e<sup>At</sup> bila ragu!</p>
<h4>Contoh &amp; latihan</h4><p>Pada ∫₀ᵗ (t − s)ds, hasil benar adalah [ts − ½s²]₀ᵗ = ½t². Latihan: hitung ∫₀ᵗ te<sup>−s</sup>ds dengan benar.</p>
<h4>Batas Cakupan</h4><p>Berlaku bagi seluruh integral parameter.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 10.B–C (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengganti batas s dengan t di tengah proses sebelum selesai mengintegralkan.</p>
</details>
<details>
<summary><h3>D. Lupa kasus resonansi pada tebakan ansatz</h3></summary>
<p><strong>Catatan:</strong> Menangani kontradiksi aljabar yang muncul saat ω atau r bertabrakan dengan nilai eigen A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi resonansi lebih awal melalui det(rI − A) = 0.</p>
<h4>Poin bahasan</h4><p>Uji det(iωI − A) ≠ 0; peralihan ke Duhamel.</p>
<h4>Definisi &amp; notasi</h4><p>Jika sistem aljabar ansatz menghasilkan 0 = 1 atau matriks singular, pasti terjadi resonansi.</p>
<h4>Rumus &amp; prosedur</h4><p>Segera alihkan ke rumus Duhamel Bab 10 atau tambahkan faktor t sesuai multiplisitas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[0, 1], [−4, 0]] dan g = [0, sin 2t]ᵀ, nilai eigen adalah ±2i tepat sama dengan ±iω (ω = 2) ⇒ resonansi! Latihan: uji apakah g = [0, e<sup>−t</sup>]ᵀ resonan pada A = [[−1, 2], [0, −3]].</p>
<h4>Batas Cakupan</h4><p>Tidak terjadi bila seluruh nilai eigen berbagian real negatif dan gaya luar harmonik murni.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 6.C (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Memaksa mencari invers matriks singular saat memecahkan ansatz resonan.</p>
</details>
<details>
<summary><h3>E. Salah tanda saat menggunakan rumus x* = −A⁻¹b</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki kesalahan tanda positif vs negatif pada keseimbangan mantap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu selalu mengecek ulang Ax* + b = 0.</p>
<h4>Poin bahasan</h4><p>Verifikasi Ax* + b = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Dari Ax* + b = 0 diperoleh Ax* = −b ⇒ x* = −A⁻¹b.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah menghitung x*, masukkan kembali ke Ax* + b dan pastikan hasilnya tepat vektor nol.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−2, 0], [0, −5]] dan b = [4, 10]ᵀ, x* = −A⁻¹b = [2, 2]ᵀ (bukan [−2, −2]ᵀ!). Latihan: verifikasi Ax* + b = 0.</p>
<h4>Batas Cakupan</h4><p>Khusus det A ≠ 0.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 5.A (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menulis x* = A⁻¹b tanpa tanda negatif.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan pemaksa tetapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan terstruktur untuk g(t) = b konstan pada sistem 2×2 dan 3×3.</p>
<details>
<summary><h3>A. Latihan 2×2 pemaksa tetapan tak singular</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan x* = −A⁻¹b dan pergeseran koordinat z = x − x*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dan mengaudit soal MNA konstan 2×2.</p>
<h4>Poin bahasan</h4><p>Hitung x*; hitung z(0); selesaikan z′ = Az.</p>
<h4>Definisi &amp; notasi</h4><p>x(t) = x* + e<sup>At</sup>(x₀ − x*).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu periksa Ax* + b = 0 dan x(0) = x₀.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: A = [[−3, 1], [2, −4]], b = [5, 0]ᵀ, x(0) = [3, 1]ᵀ. Diperoleh det A = 10, x* = (1/10)[[−4, −1], [−2, −3]][−5, 0]ᵀ = [2, 1]ᵀ. Cek: A[2,1]ᵀ + [5,0]ᵀ = [−5,0]ᵀ + [5,0]ᵀ = 0! Latihan: selesaikan z(t) untuk x(0) = [3, 1]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Khusus det A ≠ 0.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membalik tanda vektor b ketika menghitung −A⁻¹b.</p>
</details>
<details>
<summary><h3>B. Latihan 3×3 pemaksa tetapan segitiga</h3></summary>
<p><strong>Catatan:</strong> Melatih substitusi mundur/maju untuk menemukan titik keseimbangan 3×3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan Ax* = −b pada sistem 3×3 tanpa invers penuh.</p>
<h4>Poin bahasan</h4><p>Eliminasi substitusi segitiga.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan struktur segitiga agar x₁*, x₂*, x₃* didapat satu per satu.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan paling terisolasi terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4><p>A = [[−2, 0, 0], [1, −1, 0], [0, 3, −3]], b = [4, 0, 3]ᵀ. Diperoleh x₁* = 2; lalu 2 − x₂* = 0 ⇒ x₂* = 2; lalu 6 − 3x₃* + 3 = 0 ⇒ x₃* = 3. Jadi x* = [2, 2, 3]ᵀ. Latihan: cek Ax* + b = 0 dan tentukan apakah x* stabil asimtotik.</p>
<h4>Batas Cakupan</h4><p>Untuk matriks padat 3×3 gunakan eliminasi Gauss.</p>
<h4>Keterkaitan</h4><p>Memperluas Bab 5 ke dimensi tiga (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Salah memindahkan konstanta b ke ruas kanan saat melakukan substitusi.</p>
</details>
<details>
<summary><h3>C. Latihan perbandingan dengan variasi parameter</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa variasi parameter memberi hasil sama dengan x* + z(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kesetaraan kedua metode pada satu soal.</p>
<h4>Poin bahasan</h4><p>Duhamel vs pergeseran x*.</p>
<h4>Definisi &amp; notasi</h4><p>∫₀ᵗ e<sup>A(t−s)</sup>b ds = A⁻¹(e<sup>At</sup> − I)b = −A⁻¹b + e<sup>At</sup>A⁻¹b.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua bentuk dan pastikan e<sup>At</sup>(x₀ − x*) + x* identik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x′ = −2x + 6, x(0) = 1: metode geser memberi 3 − 2e<sup>−2t</sup>; Duhamel memberi e<sup>−2t</sup> + ∫₀ᵗ 6e<sup>−2(t−s)</sup>ds = e<sup>−2t</sup> + 3(1 − e<sup>−2t</sup>) = 3 − 2e<sup>−2t</sup>. Latihan: verifikasi identitas untuk sistem diagonal 2×2.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk A tak singular.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dan Bab 10 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat mengevaluasi batas bawah integral eksponensial.</p>
</details>
<details>
<summary><h3>D. Latihan kasus singular det A = 0</h3></summary>
<p><strong>Catatan:</strong> Melatih penanganan gaya konstan pada sistem yang memiliki nilai eigen λ = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem singular menggunakan Duhamel.</p>
<h4>Poin bahasan</h4><p>Duhamel pada det A = 0; pertumbuhan linear t.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan rumus Duhamel agar tidak perlu menebak pangkat t.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung e<sup>At</sup> terlebih dahulu lalu integralkan e<sup>A(t−s)</sup>b.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 1], [1, −1]], b = [2, 0]ᵀ, x(0) = [0, 0]ᵀ: λ = 0 ([1,1]ᵀ), λ = −2 ([1,−1]ᵀ), sehingga e<sup>At</sup> = ½[[1+e<sup>−2t</sup>, 1−e<sup>−2t</sup>], [1−e<sup>−2t</sup>, 1+e<sup>−2t</sup>]]. Dikalikan [2, 0]ᵀ dan diintegralkan memberi x(t) = [t + ½(1−e<sup>−2t</sup>), t − ½(1−e<sup>−2t</sup>)]ᵀ! Latihan: cek x′ = Ax + b.</p>
<h4>Batas Cakupan</h4><p>Sistem singular tak memiliki titik setimbang x* konstan bila b ∉ im(A).</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5.D dan Bab 10 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mencoba menghitung A⁻¹ ketika det A = 0.</p>
</details>
<details>
<summary><h3>E. Rubrik audit latihan pemaksa tetapan</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi semua soal Bab 14 dengan cek x(0), x′ = Ax + b, dan limit t → ∞.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa seluruh jawaban secara mandiri.</p>
<h4>Poin bahasan</h4><p>Tiga cek wajib pemaksa tetapan.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan Ax* + b = 0 dan seluruh suku transien memenuhi u′ = Au.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi pada t = 0 dan t → ∞.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x(t) = [t + ½(1−e<sup>−2t</sup>), t − ½(1−e<sup>−2t</sup>)]ᵀ (Subbab D): x(0) = [0, 0]ᵀ, x₁′ = 1 + e<sup>−2t</sup>, −x₁ + x₂ + 2 = −(1−e<sup>−2t</sup>) + 2 = 1 + e<sup>−2t</sup> (cocok!). Latihan: audit x₂′.</p>
<h4>Batas Cakupan</h4><p>Khusus latihan Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup blok pemaksa tetapan sebelum harmonik Bab 15 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Melewatkan cek persamaan kedua.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Latihan pemaksa harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pencarian respons mantap harmonik, perhitungan amplitudo/fase, serta kasus resonansi.</p>
<details>
<summary><h3>A. Latihan harmonik 2×2 non-resonan (metode kompleks)</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan w = (iωI − A)⁻¹b₀ dan pengambilan Re(we<sup>iωt</sup>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan respons mantap harmonik menggunakan bilangan kompleks.</p>
<h4>Poin bahasan</h4><p>Invers matriks 2×2 kompleks; rasionalisasi penyebut.</p>
<h4>Definisi &amp; notasi</h4><p>x_p(t) = Re[(iωI − A)⁻¹b₀e<sup>iωt</sup>].</p>
<h4>Rumus &amp; prosedur</h4><p>Susun iωI − A, balik matriksnya, kalikan b₀, lalu ambil bagian real setelah mengalikan cos ωt + i sin ωt.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 1], [0, −2]] dan g = [0, 5 cos t]ᵀ (ω = 1): iI − A = [[1+i, −1], [0, 2+i]]. Baris 2: w₂ = 5/(2+i) = 2 − i. Baris 1: (1+i)w₁ = w₂ ⇒ w₁ = (2−i)/(1+i) = (1−3i)/2. Jadi x_p₂(t) = 2 cos t + sin t! Latihan: tulis x_p₁(t) realnya.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem tanpa resonansi.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 6.A (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membalik tanda bagian imajiner saat merasionalkan 1/(a + ib).</p>
</details>
<details>
<summary><h3>B. Latihan harmonik 2×2 (metode real)</h3></summary>
<p><strong>Catatan:</strong> Melatih penyelesaian a cos ωt + b sin ωt pada sistem sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan kecepatan metode real vs metode kompleks.</p>
<h4>Poin bahasan</h4><p>Sistem ωb = Aa + p dan −ωa = Ab + q.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan kedua vektor a dan b saling cocok.</p>
<h4>Rumus &amp; prosedur</h4><p>Eliminasi salah satu vektor (a atau b) lalu hitung sisanya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[0, 1], [−4, 0]] dan g = [0, 3 cos t]ᵀ (ω = 1 ≠ 2): coba x_p = [c cos t, −c sin t]ᵀ. Maka x_p₂′ = −c cos t dan −4x_p₁ + 3 cos t = (−4c + 3)cos t ⇒ −c = −4c + 3 ⇒ c = 1! Jadi x_p = [cos t, −sin t]ᵀ. Latihan: cek x_p₁′ = x_p₂.</p>
<h4>Batas Cakupan</h4><p>Sangat cepat untuk osilator tanpa redaman.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 6.B (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Memasukkan suku yang hilang secara sembarangan tanpa mengecek kedua persamaan.</p>
</details>
<details>
<summary><h3>C. Latihan resonansi harmonik murni</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem ketika ω tepat sama dengan frekuensi alamiah sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai Duhamel untuk menemukan pertumbuhan linear t pada osilator resonan.</p>
<h4>Poin bahasan</h4><p>A = [[0, 1], [−4, 0]], g(t) = [0, 4 cos 2t]ᵀ.</p>
<h4>Definisi &amp; notasi</h4><p>e<sup>A(t−s)</sup> = [[cos 2(t−s), ½ sin 2(t−s)], [−2 sin 2(t−s), cos 2(t−s)]].</p>
<h4>Rumus &amp; prosedur</h4><p>Integralkan dari 0 ke t memakai identitas 2 sin A cos B = sin(A+B) + sin(A−B).</p>
<h4>Contoh &amp; latihan</h4><p>Komponen 1: ∫₀ᵗ 2 sin(2t−2s)cos(2s)ds = ∫₀ᵗ [sin(2t) + sin(2t−4s)]ds = t sin 2t + 0 = t sin 2t! Cek: jika x_p₁ = t sin 2t, x_p₂ = x_p₁′ = sin 2t + 2t cos 2t, x_p₂′ = 4 cos 2t − 4t sin 2t = −4x_p₁ + 4 cos 2t (exact!). Latihan: cari respons terhadap g = [0, 4 sin 2t]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Resonansi murni hanya terjadi bila Re(λ) = 0.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 6.C dan Bab 10 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menggunakan ansatz a cos 2t + b sin 2t tanpa faktor t.</p>
</details>
<details>
<summary><h3>D. Latihan amplitudo dan beda fase</h3></summary>
<p><strong>Catatan:</strong> Mengonversi hasil x_p(t) menjadi R cos(ωt − φ) untuk perbandingan respons.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menafsirkan keterlambatan fase dan rasio penguatan.</p>
<h4>Poin bahasan</h4><p>R = √(a² + b²), tan φ = b/a (sesuai kuadran).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk x_p = ½ cos t + (3/2)sin t (dari Subbab A), R = √(¼ + 9/4) = √(10)/2 ≈ 1,58.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda a dan b untuk menentukan kuadran φ.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x_p₂ = 2 cos t + sin t (Subbab A), R₂ = √5 ≈ 2,24 dan φ₂ = arctan(1/2) ≈ 0,464 rad (26,6°). Bandingkan dengan amplitudo gaya masuk 5: faktor penguatan 2,24/5 ≈ 0,447! Latihan: hitung R₁ dan φ₁ untuk x_p₁ = ½ cos t + (3/2)sin t.</p>
<h4>Batas Cakupan</h4><p>Bentuk polar berguna untuk analisis frekuensi.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 6.D dan Bab 11.D (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Salah menentukan tanda sudut fase φ.</p>
</details>
<details>
<summary><h3>E. Rubrik audit latihan harmonik</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi x_p′ = Ax_p + g untuk setiap komponen sin dan cos.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit solusi harmonik bebas maupun resonan.</p>
<h4>Poin bahasan</h4><p>Pembandingan koefisien cos ωt, sin ωt, t cos ωt, t sin ωt.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh koefisien wajib cocok.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan mengandalkan evaluasi di t = 0 saja karena sin 0 = 0 menyembunyikan galat suku sin.</p>
<h4>Contoh &amp; latihan</h4><p>Cek evaluasi tambahan di t = π/(2ω) tempat cos = 0 dan sin = 1. Latihan: audit hasil latihan Subbab C pada t = 0 dan t = π/4.</p>
<h4>Batas Cakupan</h4><p>Khusus latihan Bab 15.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan aplikasi beban luar Bab 16 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek t = 0 sehingga koefisien sin ωt tak pernah teruji.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Soal cerita beban luar pada sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan sistem tak homogen pada rangkaian listrik bertegangan AC dan pegas terkopel berbeban luar.</p>
<details>
<summary><h3>A. Membaca skema rangkaian RL dua loop dengan sumber tegangan</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak L, R, dan sumber tegangan V(t) ke dalam sistem I′ = AI + g(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun vektor pemaksa g(t) = [V₁(t)/L₁, V₂(t)/L₂]ᵀ.</p>
<h4>Poin bahasan</h4><p>Hukum Kirchhoff tegangan (KVL); satuan SI.</p>
<h4>Definisi &amp; notasi</h4><p>Rangkaian dua loop: L₁ = L₂ = 1 H, R₁ = R₂ = 2 Ω, resistor tengah R₃ = 1 Ω, sumber V₁(t) = 8 V (konstan) dan V₂(t) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun I₁′ = −3I₁ + I₂ + 8 dan I₂′ = I₁ − 3I₂ dengan I(0) = [0, 0]ᵀ A.</p>
<h4>Contoh &amp; latihan</h4><p>A = [[−3, 1], [1, −3]] dan g = [8, 0]ᵀ. Periksa: tr A = −6 < 0, det A = 8 > 0 (stabil asimtotik!). Latihan: ubah sistem bila sumber V₁ menjadi AC 8 cos 2t V.</p>
<h4>Batas Cakupan</h4><p>Sumber pulsa pendek (Dirac) dibahas pada Rumpun 04.</p>
<h4>Keterkaitan</h4><p>Memperluas model rangkaian Buku 17 Bab 17.B dengan sumber luar (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi tegangan sumber Vᵢ dengan induktansi Lᵢ saat menyusun vektor g(t).</p>
</details>
<details>
<summary><h3>B. Menyelesaikan arus mantap dan arus transien</h3></summary>
<p><strong>Catatan:</strong> Menghitung arus keseimbangan I* = −A⁻¹g dan arus peralihan z(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan I₁(t) dan I₂(t) lengkap sejak sakelar ditutup (t = 0).</p>
<h4>Poin bahasan</h4><p>I* = [3, 1]ᵀ A; nilai eigen λ = −2 ([1,1]ᵀ), λ = −4 ([1,−1]ᵀ).</p>
<h4>Definisi &amp; notasi</h4><p>Cek: −3(3) + 1 + 8 = 0 dan 3 − 3(1) = 0!</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan I(0) = [0, 0]ᵀ, z(0) = −I* = [−3, −1]ᵀ. Transformasi u = z₁ + z₂ = −4e<sup>−2t</sup>, v = z₁ − z₂ = −2e<sup>−4t</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh I₁(t) = 3 − 2e<sup>−2t</sup> − e<sup>−4t</sup> dan I₂(t) = 1 − 2e<sup>−2t</sup> + e<sup>−4t</sup>! Cek: I₁(0) = 0, I₂(0) = 0, I₁(∞) = 3 A, I₂(∞) = 1 A. Latihan: cek kecocokan dengan hukum Ohm paralel saat t → ∞ (L seperti kabel hubung singkat!).</p>
<h4>Batas Cakupan</h4><p>Pada keadaan mantap DC, induktor tidak menahan arus sehingga arus dibagi murni oleh resistor.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5.B dan 11.A (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa membalik tanda z(0) = I(0) − I* = −I*.</p>
</details>
<details>
<summary><h3>C. Menambahkan beban luar harmonik pada loop pertama</h3></summary>
<p><strong>Catatan:</strong> Mencari arus mantap AC ketika V₁(t) = 8 cos 2t V.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai (2iI − A)w = [8, 0]ᵀ untuk mendapatkan respons mantap AC.</p>
<h4>Poin bahasan</h4><p>Impedansi matriks Z(iω) = iωI − A.</p>
<h4>Definisi &amp; notasi</h4><p>Z(2i) = [[3+2i, −1], [−1, 3+2i]]. det Z = (3+2i)² − 1 = 4 + 12i.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung w₁ = 8(3+2i)/(4+12i) dan w₂ = 8/(4+12i).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan 1/(4+12i) = (1−3i)/40: w₂ = (1−3i)/5 = 0,2 − 0,6i dan w₁ = (3+2i)(1−3i)/5 = (9−7i)/5 = 1,8 − 1,4i. Maka I<sub>p2</sub>(t) = 0,2 cos 2t + 0,6 sin 2t A! Latihan: hitung amplitudo I<sub>p1</sub> dan I<sub>p2</sub>.</p>
<h4>Batas Cakupan</h4><p>Respons total adalah I_mantap + I_transien.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 6.A dan 11.D (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menghitung impedansi total tanpa menyertakan efek kopling resistor tengah R₃.</p>
</details>
<details>
<summary><h3>D. Menafsirkan perbandingan arus DC vs AC</h3></summary>
<p><strong>Catatan:</strong> Membandingkan efisiensi arus pada loop kedua saat sumber DC 8 V vs AC 8 cos 2t V.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memaknai penurunan amplitudo pada frekuensi lebih tinggi akibat induktor.</p>
<h4>Poin bahasan</h4><p>Amplitudo DC = 1,0 A vs amplitudo AC = √(0,04 + 0,36) ≈ 0,632 A.</p>
<h4>Definisi &amp; notasi</h4><p>Reaktansi induktif ωL membatasi arus seiring meningkatnya ω.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio |I₂|/|V₁| antara ω = 0 dan ω = 2 rad/s.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ω = 0 arus loop 2 adalah 1 A; pada ω = 2 turun 37% menjadi 0,632 A dengan beda fase arctan(3) ≈ 71,6°! Latihan: taksir perilaku saat ω = 100 rad/s.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kapasitor C (yang akan menghasilkan resonansi pita).</p>
<h4>Keterkaitan</h4><p>Menunjukkan kekuatan analisis sistem tak homogen dalam rekayasa (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira amplitudo arus selalu sama dengan tegangan dibagi resistansi DC.</p>
</details>
<details>
<summary><h3>E. Audit akhir model beban luar</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi satuan, nilai awal, dan batas fisis energi rangkaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada kesalahan tanda pada hukum Kirchhoff.</p>
<h4>Poin bahasan</h4><p>Cek daya masuk = daya terdisipasi + laju energi induktor.</p>
<h4>Definisi &amp; notasi</h4><p>Pada DC mantap: V₁I₁ = 8×3 = 24 W; daya resistor = 2(3²) + 2(1²) + 1(3−1)² = 18 + 2 + 4 = 24 W (EXACT!).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu lakukan cek neraca daya saat t → ∞ sebagai validasi fisis.</p>
<h4>Contoh &amp; latihan</h4><p>Kesesuaian eksak 24 W = 24 W mengonfirmasi seluruh koefisien A, g, dan I* benar 100%! Latihan: periksa neraca daya bila R₃ diganti 2 Ω.</p>
<h4>Batas Cakupan</h4><p>Neraca daya AC menggunakan daya rata-rata RMS.</p>
<h4>Keterkaitan</h4><p>Menyiapkan analisis estimasi Bab 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan daya yang terdisipasi pada resistor penghubung R₃.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Menaksir respon mantap</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat besar dan skala waktu respons mantap tanpa menyelesaikan seluruh sistem.</p>
<details>
<summary><h3>A. Menaksir batas atas ‖x*‖ menggunakan norma matriks invers</h3></summary>
<p><strong>Catatan:</strong> Menggunakan ‖x*‖ = ‖−A⁻¹b‖ ≤ ‖A⁻¹‖·‖b‖ untuk menilai kepekaan keseimbangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir dampak perubahan beban b terhadap pergeseran keseimbangan x*.</p>
<h4>Poin bahasan</h4><p>Norma matriks invers; bilangan kondisi κ(A) = ‖A‖·‖A⁻¹‖.</p>
<h4>Definisi &amp; notasi</h4><p>Jika b berubah sebesar δb, maka δx* = −A⁻¹δb sehingga ‖δx*‖ ≤ ‖A⁻¹‖·‖δb‖.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ‖A⁻¹‖∞ untuk memperoleh batas perubahan maksimum per satuan beban δb.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−3, 1], [1, −3]], det A = 8 dan A⁻¹ = (1/8)[[−3, −1], [−1, −3]], sehingga ‖A⁻¹‖∞ = 4/8 = 0,5. Kenaikan tegangan 2 V paling banyak menggeser arus sebesar 1 A. Latihan: hitung ‖A⁻¹‖∞ untuk dua tangki Bab 18.</p>
<h4>Batas Cakupan</h4><p>Bila A mendekati singular, ‖A⁻¹‖ sangat besar (sistem sangat peka).</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori norma Buku 17 Bab 16.B ke sistem tak homogen (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira matriks berkoefisien kecil selalu menghasilkan x* kecil.</p>
</details>
<details>
<summary><h3>B. Estimasi respon mantap pada frekuensi sangat rendah dan tinggi</h3></summary>
<p><strong>Catatan:</strong> Menganalisis perilaku asimtotik (iωI − A)⁻¹b₀ saat ω → 0 dan ω → ∞.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memprediksi respon filter lolos-rendah tanpa invers kompleks penuh.</p>
<h4>Poin bahasan</h4><p>Batas ω → 0: −A⁻¹b₀; batas ω → ∞: b₀/(iω) → 0.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap sistem orde satu x′ = Ax + b₀e<sup>iωt</sup>, amplitudo selalu meluruh sebanding 1/ω saat ω besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan −A⁻¹b₀ sebagai aproksimasi frekuensi rendah dan ‖b₀‖/ω sebagai batas frekuensi tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rangkaian Bab 16.C dengan b₀ = [8, 0]ᵀ dan ω = 100 rad/s, amplitudo I₁ ≈ 8/100 = 0,08 A dan I₂ jauh lebih kecil lagi! Latihan: periksa terhadap nilai eksak untuk ω = 20.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku tepat di sekitar frekuensi resonansi.</p>
<h4>Keterkaitan</h4><p>Menunjang intuisi Bab 11.D dan 16.D (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi batas frekuensi tinggi sebagai konstanta tak nol.</p>
</details>
<details>
<summary><h3>C. Menaksir kapan transien boleh diabaikan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan waktu pengamatan t dengan konstanta waktu mode paling lambat τ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah cukup menggunakan x_p(t) saja dalam laporan praktis.</p>
<h4>Poin bahasan</h4><p>Kriteria t ≥ 4τ (galat transien < 2%).</p>
<h4>Definisi &amp; notasi</h4><p>Jika τ_maks adalah 1/min|Re(λᵢ)|, maka untuk t > 4τ_maks perbedaan x(t) dan x_p(t) praktis tak teramati.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu pengamatan terhadap 4τ_maks sebelum mengabaikan syarat awal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rangkaian RL Bab 16 (λ = −2, −4), τ_maks = 0,5 s, sehingga setelah hanya 2 detik arus sudah 98% mencapai keadaan mantap! Latihan: hitung ambang waktu t agar dua tangki Bab 18 mencapai 95% mantap.</p>
<h4>Batas Cakupan</h4><p>Untuk sistem dengan nilai eigen dekat nol, transien berlangsung sangat lama.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 11.B dengan pengambilan keputusan teknik (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan transien pada detik-detik awal sesaat setelah sumber dinyalakan.</p>
</details>
<details>
<summary><h3>D. Uji kewajaran tanda dan skala respons mantap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah arah dan besaran x* masuk akal secara fisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangkap kesalahan satuan atau invers dalam hitungan detik.</p>
<h4>Poin bahasan</h4><p>Konsistensi tanda positif massa/konsentrasi; perbandingan dengan batas masukan.</p>
<h4>Definisi &amp; notasi</h4><p>Pada sistem tangki berpengaduk terbuka dengan c_masuk = 2 kg/L, konsentrasi mantap tiap tangki tidak pernah boleh melebihi 2 kg/L!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan Qᵢ*/Vᵢ terhadap c_masuk maksimum; bila lebih besar, pasti ada kesalahan hitung.</p>
<h4>Contoh &amp; latihan</h4><p>Jika sebuah tangki bervolume 100 L menerima air 2 kg/L dan laporan menulis Q₁* = 250 kg (c = 2,5 kg/L > 2 kg/L), langsung terbukti salah! Latihan: uji kewajaran Q₁* = 1000/7 ≈ 142,9 kg (c = 1,43 kg/L ≤ 2 kg/L).</p>
<h4>Batas Cakupan</h4><p>Khusus sistem pasif tanpa reaksi pembangkit zat.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pagar mutu pada kajian kasus Bab 18 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menerima hasil komputasi negatif untuk konsentrasi mantap larutan.</p>
</details>
<details>
<summary><h3>E. Ringkasan heuristik sistem tak homogen</h3></summary>
<p><strong>Catatan:</strong> Merangkum empat aturan estimasi cepat sebelum masuk ke kajian kasus penutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memprediksi perilaku kualitatif x(t) sebelum memulai perhitungan simbolik.</p>
<h4>Poin bahasan</h4><p>Checklist: kestabilan A → keseimbangan x* → settling time 4τ → batas fisik.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat taksiran menjadi pembanding independen terhadap jawaban eksak.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis taksiran kasar di awal kertas sebelum menghitung solusi lengkap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Bab 18: sebelum menghitung, diprediksi Q₁* > Q₂*, keduanya < 200 kg, meluruh mulus ke x* dengan τ ≈ 33,3 menit. Latihan: buat prediksi serupa untuk tangki dengan V₁ = V₂ = 50 L.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan eksak untuk MNA.</p>
<h4>Keterkaitan</h4><p>Mengantar langsung ke Bab 18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Langsung terjun menghitung tanpa memeriksa kewajaran parameter masukan.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus sistem dua tangki berpengaduk</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyelesaikan tuntas sistem dua tangki berpengaduk dengan larutan garam masuk konstan menggunakan seluruh alat Rumpun 05.</p>
<details>
<summary><h3>A. Membaca data tangki dan menyusun model tak homogen</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak volume, debit masuk/keluar, pertukaran dua arah, dan konsentrasi masuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan sistem Q′ = AQ + b beserta syarat awal Q(0) = [0, 0]ᵀ.</p>
<h4>Poin bahasan</h4><p>V₁ = V₂ = 100 L; masuk tangki 1: 3 L/menit larutan 2 kg/L; masuk tangki 2: 3 L/menit air murni; pertukaran 2 L/menit dua arah; keluar tiap tangki 3 L/menit.</p>
<h4>Definisi &amp; notasi</h4><p>b = [3×2, 3×0]ᵀ = [6, 0]ᵀ kg/menit; A = [[−0,05, 0,02], [0,02, −0,05]].</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi keseimbangan debit kedua tangki: masuk 3 + 2 = 5 L/menit, keluar 3 + 2 = 5 L/menit (konstan!).</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh Q₁′ = −0,05Q₁ + 0,02Q₂ + 6 dan Q₂′ = 0,02Q₁ − 0,05Q₂ dengan Q(0) = [0, 0]ᵀ. Latihan: ubah b jika air murni tangki 2 diganti larutan 1 kg/L.</p>
<h4>Batas Cakupan</h4><p>Volume dianggap konstan dan pengadukan dianggap sempurna seketika.</p>
<h4>Keterkaitan</h4><p>Mengembangkan model homogen Buku 17 Bab 15 ke kasus terbuka tak homogen (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menulis b₁ = 2 (konsentrasi saja) alih-alih 3 × 2 = 6 kg/menit (debit × konsentrasi).</p>
</details>
<details>
<summary><h3>B. Menghitung titik keseimbangan mantap Q* = −A⁻¹b</h3></summary>
<p><strong>Catatan:</strong> Menentukan massa dan konsentrasi garam saat t → ∞.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem aljabar AQ* + b = 0 secara eksak.</p>
<h4>Poin bahasan</h4><p>det A = 0,0021; Q* = [1000/7, 400/7]ᵀ kg.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam desimal: Q₁* ≈ 142,86 kg (1,43 kg/L) dan Q₂* ≈ 57,14 kg (0,57 kg/L).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa neraca massa total jangka panjang: garam masuk 6 kg/menit harus sama dengan garam keluar 0,03(Q₁* + Q₂*) = 0,03 × 200 = 6 kg/menit!</p>
<h4>Contoh &amp; latihan</h4><p>Cek: Q₁* + Q₂* = 1400/7 = 200 kg! Total garam keluar 3(1,43 + 0,57) = 6 kg/menit — cocok persis dengan garam masuk! Latihan: hitung Q* bila tangki 2 juga menerima 1 kg/L.</p>
<h4>Batas Cakupan</h4><p>Cek neraca massa total merupakan bukti fisik paling meyakinkan.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5.A dan 17.D (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa memverifikasi laju masuk total = laju keluar total saat t → ∞.</p>
</details>
<details>
<summary><h3>C. Menyelesaikan MNA melalui pergeseran z = Q − Q*</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan e<sup>At</sup> dari Buku 17 Bab 15 dengan pergeseran Q*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis rumus tertutup eksak Q₁(t) dan Q₂(t) untuk semua t ≥ 0.</p>
<h4>Poin bahasan</h4><p>z(0) = −Q* = [−1000/7, −400/7]ᵀ; λ = −0,03 dan −0,07.</p>
<h4>Definisi &amp; notasi</h4><p>u = z₁ + z₂ = −200e<sup>−0,03t</sup>; v = z₁ − z₂ = −(600/7)e<sup>−0,07t</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Kembalikan Q₁ = Q₁* + (u+v)/2 dan Q₂ = Q₂* + (u−v)/2.</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh Q₁(t) = 1000/7 − 100e<sup>−0,03t</sup> − (300/7)e<sup>−0,07t</sup> dan Q₂(t) = 400/7 − 100e<sup>−0,03t</sup> + (300/7)e<sup>−0,07t</sup>! Cek t = 0: Q₁(0) = 1000/7 − 700/7 − 300/7 = 0; Q₂(0) = 400/7 − 700/7 + 300/7 = 0! Latihan: hitung Q₁′(0) dan Q₂′(0) lalu pastikan tepat [6, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Hasil ini juga identik dengan integrasi Duhamel ∫₀ᵗ e<sup>A(t−s)</sup>[6, 0]ᵀds.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh materi Buku 17, 18, dan 19 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Salah membagi v = z₁ − z₂ dengan 2 saat menggabungkan ke Q₁ dan Q₂.</p>
</details>
<details>
<summary><h3>D. Evaluasi numerik dan interpretasi profil pengisian</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel nilai Q₁(t), Q₂(t), dan total garam pada beberapa titik waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memantau kenaikan konsentrasi tangki dan waktu hingga mendekati keadaan mantap.</p>
<h4>Poin bahasan</h4><p>Evaluasi t = 0, 10, 30, 100 menit dan t → ∞.</p>
<h4>Definisi &amp; notasi</h4><p>Total garam mengikuti Q₁(t) + Q₂(t) = 200(1 − e<sup>−0,03t</sup>) kg.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan mode lambat τ = 33,3 menit untuk menaksir 95% pengisian (~100 menit).</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 0: (0; 0; total 0). Pada t = 30: Q₁ ≈ 97,0, Q₂ ≈ 21,7, total ≈ 118,7 kg! Pada t = 100: total = 200(1 − e<sup>−3</sup>) ≈ 190,0 kg (95% mantap!). Latihan: koreksi desimal Q₁(30) dan Q₂(30) tepat hingga 1 angka di belakang koma.</p>
<h4>Batas Cakupan</h4><p>Bila ada ketidakpastian debit, lakukan analisis sensitivitas seperti Bab 17.A.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 11.B dan 17.C (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira tangki 2 mulai terisi secepat tangki 1 (padahal laju awal Q₂′(0) = 0).</p>
</details>
<details>
<summary><h3>E. Audit akhir dan penutup Rumpun 05</h3></summary>
<p><strong>Catatan:</strong> Menuntaskan verifikasi lengkap dan merangkum kesiapan transisi ke Rumpun 06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menutup siklus penuh pemodelan sistem linier dan siap memasuki sistem nonlinier (Rumpun 06).</p>
<h4>Poin bahasan</h4><p>Audit 4 langkah: syarat awal, Q′ = AQ + b, neraca massa, dan konsistensi fisik.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh Rumpun 05 (<em>Sistem Persamaan Diferensial Linier</em>) kini berpadu utuh: formulasi matriks (Buku 17), eigen/kanonik (Buku 18), dan sistem tak homogen (Buku 19).</p>
<h4>Rumus &amp; prosedur</h4><p>Konfirmasi bahwa semua contoh memenuhi persamaan asli dan batas fisik 0 ≤ Qᵢ ≤ 200 kg.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 0: Q(0) = [0, 0]ᵀ dan Q′(0) = [3 + 3, 3 − 3]ᵀ = [6, 0]ᵀ. Saat t → ∞: Q → [142,9; 57,1]ᵀ kg dengan neraca 6 = 6 kg/menit. Latihan penutup: tuliskan pertanyaan penelitian jika laju pertukaran bergantung pada konsentrasi secara nonlinier (jembatan ke Rumpun 06).</p>
<h4>Batas Cakupan</h4><p>Analisis stabilitas Lyapunov, linearisasi, dan kekacauan berada pada Rumpun 06 (<em>Sistem Nonlinier, Stabilitas, dan Kekacauan</em>).</p>
<h4>Keterkaitan</h4><p>Menutup Blueprint Buku 19 dan menjembatani ke Rumpun 06 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Berhenti pada rumus eksponensial tanpa memeriksa Q′(0) = b dan kesetimbangan Q₁* + Q₂* = 200 kg.</p>
</details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (Edisi ke-3). Amsterdam: Academic Press / Elsevier.</li>
<li>Teschl, G. (2012). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society.</li>
<li>Trench, W. F. (2013). <em>Elementary Differential Equations with Boundary Value Problems</em>. San Antonio, TX: Trinity University.</li>
</ol>
