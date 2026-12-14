<h1>Teorema Stokes</h1>

<p><strong>Catatan:</strong> Batas: teorema Stokes - pernyataan, orientasi tangan kanan, pemilihan permukaan penutup, penilaian integral permukaan pada permukaan grafik dan parametrik, aplikasi sirkulasi, serta kesalahan umum; integral permukaan medan vektor dibangun pada Buku 21, teorema Green pada Buku 26, sedangkan teorema divergensi Gauss menjadi isi Buku 28.</p>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Buku ini mengangkat teorema Green ke permukaan ruang. Rangkaiannya meliputi pengantar Stokes sebagai generalisasi Green, hubungan batas dan orientasi, bentuk standar, syarat kewajiban, pemilihan permukaan penutup, perhitungan curl lebih dulu, evaluasi pada permukaan grafik dan parametrik, lintasan planar di ruang, aplikasi sirkulasi fluida, ketidakbergantungan permukaan, kesalahan umum, latihan terpadu, persiapan teorema Gauss, tinjauan keluarga teorema, verifikasi dua jalur, latihan lintas topik, serta studi kasus integral sulit.</p>

<details>
<summary><h2>Bab 1: Pengantar Teorema Stokes: Generalisasi Green ke Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Pembuktian penuh tidak dibahas; gagasannya mengikuti pola Teorema Green pada permukaan.</p>
<p><strong>Catatan:</strong> Teorema Stokes menghubungkan integral garis pada lintasan tertutup dengan integral permukaan pada permukaan yang dibatasi lintasan itu.</p>

<details>
<summary><h3>A. Pernyataan teorema dalam satu kalimat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan Teorema Stokes dan menjelaskan peran lintasan tertutup serta permukaan yang dibatasinya.</p>
<h4>Poin bahasan</h4>
<ul><li>Lintasan tertutup sebagai batas permukaan</li><li>Permukaan yang membentangi lintasan</li><li>Contoh cakram dan setengah bola</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>S</em> permukaan berorientasi dengan batas <em>C</em>, dan <strong>F</strong> medan vektor yang cukup mulus. Teorema Stokes menyatakan bahwa sirkulasi <strong>F</strong> sepanjang <em>C</em> sama dengan fluks curl <strong>F</strong> melalui <em>S</em>. Orientasi <em>C</em> harus cocok dengan normal menurut kaidah tangan kanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>∮<sub>C</sub> <strong>F</strong> · d<strong>r</strong> = ∬<sub>S</sub> (∇ × <strong>F</strong>) · <strong>n</strong> dS, dengan ∂<em>S</em> = <em>C</em>.</p>
<ol><li>Identifikasi lintasan tertutup <em>C</em> dan permukaan <em>S</em> yang batasnya tepat <em>C</em>.</li><li>Tetapkan orientasi normal <strong>n</strong> dan arah lintasan menurut kaidah tangan kanan.</li><li>Hitung salah satu sisi persamaan untuk memperoleh sisi lainnya.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <strong>F</strong> = ⟨−y, x, 0⟩, <em>C</em> lingkaran berjari-jari 2 pada <em>z</em> = 0, normal ke atas. Curl-nya ⟨0, 0, 2⟩. Pada cakram, integral permukaan ialah 2 × luas cakram = 2(4π) = 8π, sehingga integral garis juga 8π. Cakram dan setengah bola atas dapat membentangi lingkaran itu jika orientasinya sesuai.</p>
<p>Latihan mandiri: untuk <strong>F</strong> = ⟨−y, x, 0⟩ dan lingkaran berjari-jari 1 berorientasi berlawanan arah jarum jam dari atas, tentukan integral garis. Jawaban: 2π.</p>
<h4>Batas Cakupan</h4>
<p>Teorema tidak dibuktikan penuh dan permukaan tak berorientasi tidak dibahas; permukaan yang digunakan memiliki orientasi jelas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai pengertian curl dan integral permukaan. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8; Strang &amp; Herman (2016), <em>Calculus Volume 3</em> (OpenStax), §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghilangkan curl dari integran permukaan atau memilih arah lintasan yang tidak sesuai dengan normal.</p>
</details>

<details>
<summary><h3>B. Generalisasi teorema Green</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan Teorema Green dan Stokes serta menjelaskan perluasan dari wilayah bidang ke permukaan ruang.</p>
<h4>Poin bahasan</h4>
<ul><li>Wilayah bidang pada Teorema Green</li><li>Permukaan ruang pada Teorema Stokes</li><li>Bidang datar sebagai kasus khusus</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Green menghubungkan integral garis pada kurva bidang dengan integral ganda pada wilayah yang dibatasinya. Stokes memperluas pola itu ke permukaan ruang. Jika permukaan berada pada bidang <em>xy</em> dan normal mengarah ke atas, komponen curl tegak lurus bidang menghasilkan bentuk Green untuk sirkulasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk medan bidang ⟨<em>P</em>, <em>Q</em>⟩, Teorema Green menyatakan ∮<sub>C</sub> <em>P</em> d<em>x</em> + <em>Q</em> d<em>y</em> = ∬<sub>D</sub> (∂<em>Q</em>/∂<em>x</em> − ∂<em>P</em>/∂<em>y</em>) dA. Pada bidang <em>z</em> = 0, komponen <em>z</em> dari ∇ × ⟨<em>P</em>, <em>Q</em>, 0⟩ ialah ∂<em>Q</em>/∂<em>x</em> − ∂<em>P</em>/∂<em>y</em>.</p>
<ol><li>Kenali wilayah bidang <em>D</em> dan kurva batas berorientasi <em>C</em>.</li><li>Tulis medan sebagai medan tiga dimensi pada <em>z</em> = 0 dan tentukan komponen curl searah normal.</li><li>Bandingkan integral garis dengan integral ganda untuk melihat bentuk khusus Green dari Stokes.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <strong>F</strong> = ⟨0, <em>x</em>, 0⟩ pada lingkaran satuan di <em>z</em> = 0, berorientasi berlawanan arah jarum jam dari atas. Curl-nya ⟨0, 0, 1⟩. Integral permukaan pada cakram satuan ialah ∬<sub>D</sub> 1 dA = π, sehingga integral garis π. Hasil ini juga diperoleh dari Green dengan <em>P</em> = 0 dan <em>Q</em> = <em>x</em>.</p>
<p>Latihan mandiri: pada cakram berjari-jari 2 di <em>z</em> = 0, gunakan <strong>F</strong> = ⟨−2<em>y</em>, 0, 0⟩ dengan orientasi positif. Tentukan sirkulasi batasnya. Jawaban: komponen <em>z</em> curl adalah 2, sehingga integralnya 2 × 4π = 8π.</p>
<h4>Batas Cakupan</h4>
<p>Hubungan kedua teorema dijelaskan untuk bidang datar; penurunan formal Green dari Stokes tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengembangkan Subbab A dan menghubungkannya dengan Green. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em> (OpenStax), §6.7; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Green berlaku pada wilayah bidang, sedangkan Stokes juga mencakup permukaan lengkung dalam ruang.</p>
</details>

<details>
<summary><h3>C. Peran curl pada sisi permukaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan curl sebagai integran permukaan dan menentukan komponen yang berkontribusi berdasarkan arah normal.</p>
<h4>Poin bahasan</h4>
<ul><li>Curl sebagai ukuran kecenderungan rotasi lokal</li><li>Hasil kali titik dengan normal</li><li>Orientasi pada bidang berbeda</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Curl medan <strong>F</strong> adalah medan vektor ∇ × <strong>F</strong>. Dalam integral Stokes, (∇ × <strong>F</strong>) · <strong>n</strong> mengukur komponen curl yang menembus permukaan, sehingga arah normal menentukan fluks yang dihitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika <strong>F</strong> = ⟨<em>P</em>, <em>Q</em>, <em>R</em>⟩, maka ∇ × <strong>F</strong> = ⟨∂<em>R</em>/∂<em>y</em> − ∂<em>Q</em>/∂<em>z</em>, ∂<em>P</em>/∂<em>z</em> − ∂<em>R</em>/∂<em>x</em>, ∂<em>Q</em>/∂<em>x</em> − ∂<em>P</em>/∂<em>y</em>⟩.</p>
<ol><li>Hitung ketiga komponen ∇ × <strong>F</strong> dari turunan parsial.</li><li>Tentukan normal satuan dan sesuaikan dengan orientasi yang diminta.</li><li>Hitung (∇ × <strong>F</strong>) · <strong>n</strong>, lalu integralkan terhadap luas permukaan.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <strong>F</strong> = ⟨0, 0, <em>x</em>⟩ pada persegi panjang di <em>y</em> = 0, dengan 0 ≤ <em>x</em> ≤ 2 dan 0 ≤ <em>z</em> ≤ 3. Pilih normal ⟨0, 1, 0⟩. Curl-nya ⟨0, −1, 0⟩, sehingga hasil kali titik bernilai −1. Integral permukaan ialah −1 × 6 = −6, sama dengan integral garis pada batas berorientasi sesuai.</p>
<p>Latihan mandiri: untuk <strong>F</strong> = ⟨0, 0, 2<em>x</em>⟩ pada <em>y</em> = 0, normal ⟨0, 1, 0⟩, dan luas 5, tentukan fluks curl. Jawaban: curl = ⟨0, −2, 0⟩, sehingga fluks curl = −2 × 5 = −10.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai bidang datar; hasil kali titik dengan normal berlaku juga pada permukaan lengkung, tetapi parameterisasinya tidak dikembangkan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai definisi curl dan orientasi permukaan. Rujukan: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2; Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengintegralkan besar curl tanpa hasil kali titik dengan normal; membalik normal dapat menghasilkan tanda negatif.</p>
</details>

<details>
<summary><h3>D. Kegunaan praktis teorema</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih integral garis atau integral permukaan berdasarkan perhitungan yang lebih sederhana.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengganti lintasan rumit dengan permukaan sederhana</li><li>Mengganti integral permukaan rumit dengan integral garis</li><li>Memperkirakan beban hitung sebelum memilih metode</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stokes memberi dua cara menghitung besaran yang sama. Pilihan efisien bergantung pada kerumitan lintasan, curl, dan permukaan. Lintasan bersegi banyak mungkin memerlukan hitungan per ruas, sedangkan permukaan datar yang dibatasinya bisa lebih mudah diintegralkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan ∮<sub>C</sub> <strong>F</strong> · d<strong>r</strong> = ∬<sub>S</sub> (∇ × <strong>F</strong>) · <strong>n</strong> dS, dengan ∂<em>S</em> = <em>C</em>.</p>
<ol><li>Tulis lintasan <em>C</em> dan pilih permukaan <em>S</em> dengan batas tepat <em>C</em>.</li><li>Bandingkan kerumitan integral garis dengan perhitungan curl dan integral permukaan.</li><li>Hitung sisi yang lebih sederhana; nilainya sama dengan sisi lain jika syarat dan orientasi terpenuhi.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <strong>F</strong> = ⟨0, 0, <em>y</em>⟩ dan persegi panjang <em>S</em> pada <em>x</em> = 0, dengan 0 ≤ <em>y</em> ≤ 2 dan 0 ≤ <em>z</em> ≤ 1. Pilih normal ⟨1, 0, 0⟩. Curl-nya ⟨1, 0, 0⟩, sehingga integral permukaan = 1 × luas 2 = 2. Stokes memberi nilai yang sama untuk integral garis pada empat sisi batas, tanpa menghitung tiap ruas.</p>
<p>Latihan mandiri: pada persegi panjang yang sama, gunakan <strong>F</strong> = ⟨0, 0, 3<em>y</em>⟩ dan normal ⟨1, 0, 0⟩. Tentukan sirkulasi batas berorientasi. Jawaban: curl = ⟨3, 0, 0⟩, sehingga sirkulasi = 3 × 2 = 6.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya pemilihan metode, bukan teknik integrasi umum atau permukaan dengan banyak parameterisasi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan pernyataan, orientasi, dan peran curl dari Subbab A sampai C. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih sisi hanya karena tampak singkat tanpa memeriksa kemudahan menghitung curl, normal, dan batas permukaannya.</p>
</details>

<details>
<summary><h3>E. Kasus batas: permukaan yang tidak membentangi lintasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kecocokan batas permukaan sebelum menerapkan Teorema Stokes.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas permukaan harus sama dengan lintasan</li><li>Posisi permukaan dan lintasan</li><li>Kesamaan nilai tidak sama dengan pemenuhan syarat teorema</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lintasan <em>C</em> harus menjadi seluruh batas permukaan <em>S</em>, yaitu ∂<em>S</em> = <em>C</em>, dengan orientasi konsisten. Kurva berbentuk sama tetapi berada pada bidang berbeda bukan kurva yang sama dalam ruang. Karena itu, cakram yang bergeser dari lintasan tidak dapat membentanginya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat geometrisnya ∂<em>S</em> = <em>C</em>. Kesamaan mencakup posisi kurva dan arah orientasi, bukan hanya bentuknya.</p>
<ol><li>Tentukan persamaan lintasan <em>C</em>, termasuk letak bidang dan orientasinya.</li><li>Kenali batas ∂<em>S</em> permukaan calon dan bandingkan letak serta orientasinya dengan <em>C</em>.</li><li>Gunakan Stokes hanya jika batas cocok; jika tidak, pilih permukaan lain yang benar-benar dibatasi <em>C</em>.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: <em>C</em> lingkaran satuan pada <em>z</em> = 0. Cakram satuan pada <em>z</em> = 1 berbatas lingkaran pada <em>z</em> = 1, bukan <em>C</em>, sehingga tidak sah sebagai permukaan pembentang, sekalipun medan tertentu kebetulan memberi nilai integral sama pada kedua cakram.</p>
<p>Latihan mandiri: <em>C</em> lingkaran berjari-jari 2 pada <em>z</em> = 0, berorientasi berlawanan arah jarum jam dari atas. Dapatkah cakram berjari-jari 2 pada <em>z</em> = 3 digunakan langsung? Jawaban: tidak. Batas cakram berada pada <em>z</em> = 3, bukan <em>C</em>; gunakan cakram pada <em>z</em> = 0 atau permukaan lain yang batasnya tepat <em>C</em>.</p>
<h4>Batas Cakupan</h4>
<p>Permukaan dengan beberapa komponen batas atau batas yang hanya sebagian dari lintasan tidak dibahas. Semua komponen batas harus diperiksa dan diberi orientasi benar.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi syarat Stokes dan mengingatkan definisi batas pada Subbab A. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em> (OpenStax), §6.7; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Kurva berbentuk sama belum tentu merupakan batas yang sama. Periksa letak, orientasi, dan kesamaan ∂<em>S</em> = <em>C</em>.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Hubungan Batas Permukaan dan Orientasi</h2></summary>
<p><strong>Batas bab:</strong> Bab ini membahas orientasi permukaan berbatas. Orientasi permukaan tertutup dibahas pada Buku 28 Bab 2.</p>
<p><strong>Catatan:</strong> Aturan tangan kanan menghubungkan arah batas dengan normal permukaan. Dalam Teorema Stokes, arah batas harus sesuai dengan orientasi permukaan.</p>
<details>
<summary><h3>A. Aturan tangan kanan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan aturan tangan kanan untuk menentukan arah batas dari normal, lalu memeriksanya melalui integral garis dan permukaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Ibu jari menunjukkan arah normal</li><li>Lengkungan jari menunjukkan arah batas</li><li>Penerapan pada cakram mendatar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pilih normal satuan <strong>n</strong> pada permukaan berorientasi. Ibu jari tangan kanan searah <strong>n</strong>, sedangkan lengkungan jari menunjukkan arah batas positif. Pada cakram bidang xy dengan normal ke atas, batas positif berlawanan jarum jam jika dilihat dari atas. Pasangan orientasi ini menjaga Teorema Stokes konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Teorema Stokes menghubungkan sirkulasi batas dan fluks rotasi:</p>
<p>\[
\oint_{\partial S}\mathbf{F}\cdot d\mathbf{r}
=\iint_S(\nabla\times\mathbf{F})\cdot\mathbf{n}\,dS.
\]</p>
<ol><li>Tetapkan arah normal, misalnya <strong>n</strong> = (0, 0, 1).</li><li>Tentukan arah positif kurva batas dengan aturan tangan kanan.</li><li>Hitung salah satu integral dan pastikan orientasi kedua sisi sama.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Ambil cakram \(x^2+y^2\leq 4,\ z=0\), normal ke atas, dan medan \(\mathbf{F}=(-y,x,0)\). Rotasinya \(\nabla\times\mathbf{F}=(0,0,2)\). Integral permukaan adalah \(2\) kali luas cakram, yaitu \(2(4\pi)=8\pi\). Parametrisasi batas berlawanan jarum jam ialah \(\mathbf{r}(t)=(2\cos t,2\sin t,0)\), \(0\leq t\leq2\pi\). Karena \(\mathbf{F}(\mathbf{r}(t))=(-2\sin t,2\cos t,0)\) dan \(\mathbf{r}'(t)=(-2\sin t,2\cos t,0)\), integral garisnya \(\int_0^{2\pi}4\,dt=8\pi\).</p>
<p><strong>Latihan mandiri:</strong> Pada cakram satuan bidang xy, gunakan medan yang sama, tetapi pilih normal ke bawah. Tentukan arah batas positif dan nilai integral Stokes.</p>
<p><strong>Jawaban:</strong> Dilihat dari atas, batas searah jarum jam. Rotasi medan tetap (0, 0, 2), sedangkan normalnya (0, 0, −1), sehingga integralnya \(-2\pi\).</p>
<h4>Batas Cakupan</h4>
<p>Permukaan harus halus, memiliki normal dan batas terarah. Aturan tangan kiri bukan konvensi alternatif. Jika normal dibalik, arah batas yang cocok juga dibalik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai medan dan rotasi dari Bab 1 serta orientasi permukaan dari Buku 26 Bab 8. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Arah batas bergantung pada normal. Pada cakram mendatar, normal ke atas dan ke bawah menghasilkan arah batas berlawanan.</p>
</details>
<details>
<summary><h3>B. Normal permukaan sebagai penentu tanda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana normal menentukan tanda integral, menyesuaikan arah batas, dan membandingkan dua orientasi berlawanan.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua pilihan normal pada permukaan yang sama</li><li>Perubahan tanda integral saat normal dibalik</li><li>Contoh cakram pada bidang miring</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua pilihan normal yang berlawanan ialah <strong>n</strong> dan \(-\mathbf{n}\). Mengganti normal dengan \(-\mathbf{n}\) membalik tanda integral fluks rotasi. Agar Teorema Stokes tetap berlaku, arah kurva batas juga harus dibalik. Normal dan arah batas merupakan satu pasangan orientasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika \(I(\mathbf{n})\) menyatakan integral untuk normal \(\mathbf{n}\), maka:</p>
<p>\[
I(-\mathbf{n})=\iint_S(\nabla\times\mathbf{F})\cdot(-\mathbf{n})\,dS=-I(\mathbf{n}).
\]</p>
<ol><li>Tentukan normal satuan dan arah batas yang sesuai.</li><li>Evaluasi hasil kali titik rotasi medan dengan normal.</li><li>Untuk orientasi sebaliknya, balik normal dan arah batas; hasilnya berganti tanda.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Misalkan \(S\) cakram berjari-jari satu pada bidang \(x+2y+2z=0\), dengan normal satuan \(\mathbf{n}=(1,2,2)/3\), dan \(\mathbf{F}=(0,0,y)\). Rotasinya \(\nabla\times\mathbf{F}=(1,0,0)\). Luas cakram \(\pi\); hasil kali titik rotasi dengan normal adalah \(1/3\), sehingga integral permukaannya \(\pi/3\). Dengan normal \(-\mathbf{n}\), batas berbalik arah dan nilainya \(-\pi/3\).</p>
<p><strong>Latihan mandiri:</strong> Pada cakram satuan \(x^2+y^2\leq1,\ z=0\), gunakan \(\mathbf{F}=(0,x,0)\) dan normal \((0,0,-1)\). Tentukan integral Stokes.</p>
<p><strong>Jawaban:</strong> Rotasinya \((0,0,1)\). Hasil kali titik dengan normal ialah \(-1\), sehingga integral cakram \(-\pi\). Batas positif searah jarum jam jika dilihat dari atas.</p>
<h4>Batas Cakupan</h4>
<p>Permukaan diasumsikan memiliki normal kontinu yang konsisten. Permukaan yang tidak dapat diberi satu orientasi tidak digunakan sebagai satu permukaan berorientasi dalam contoh ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengembangkan aturan tangan kanan pada Subbab A dan persamaan Stokes yang dipakai pada Bab 3. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Jika normal dibalik tetapi arah batas dipertahankan, kedua sisi Teorema Stokes tidak cocok. Balik keduanya.</p>
</details>
<details>
<summary><h3>C. Batas berbentuk beberapa kurva</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun batas dari beberapa segmen, menetapkan arah konsisten, dan menghitung integral batas gabungan.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas sebagai gabungan beberapa segmen</li><li>Arah lintasan berurutan pada tiap komponen</li><li>Contoh batas segitiga pada bidang mendatar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Integral pada batas yang terdiri atas beberapa kurva berarah adalah jumlah integral tiap komponennya. Untuk segitiga dengan normal ke atas, arah positif berlawanan jarum jam jika dilihat dari atas. Pada lintasan tertutup bersegmen, titik akhir segmen harus menjadi titik awal segmen berikutnya agar terbentuk satu putaran utuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk batas yang tersusun atas kurva \(C_1,\ldots,C_m\), berlaku:</p>
<p>\[
\oint_{\partial S}\mathbf{F}\cdot d\mathbf{r}
=\sum_{j=1}^{m}\int_{C_j}\mathbf{F}\cdot d\mathbf{r}
=\iint_S(\nabla\times\mathbf{F})\cdot\mathbf{n}\,dS.
\]</p>
<ol><li>Catat titik sudut atau komponen batas secara berurutan.</li><li>Gunakan normal untuk memilih arah positif lintasan gabungan.</li><li>Jumlahkan integral tiap segmen atau hitung integral rotasi pada permukaan.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Ambil segitiga bidang xy dengan titik sudut \((0,0,0)\), \((2,0,0)\), dan \((0,1,0)\), normal ke atas. Luasnya \(\frac12(2)(1)=1\). Untuk \(\mathbf{F}=(-y/2,x/2,0)\), rotasinya \((0,0,1)\), sehingga integral permukaan \(1\). Batas positif berjalan dari \((0,0,0)\) ke \((2,0,0)\), lalu ke \((0,1,0)\), kemudian kembali ke \((0,0,0)\). Teorema Stokes menyatakan jumlah integral ketiga segmen sama dengan \(1\).</p>
<p><strong>Latihan mandiri:</strong> Untuk persegi \(0\leq x\leq2,\ 0\leq y\leq2,\ z=0\), pilih normal ke atas dan \(\mathbf{F}=(-y/2,x/2,0)\). Tentukan arah batas positif dan integralnya.</p>
<p><strong>Jawaban:</strong> Arah positif berlawanan jarum jam jika dilihat dari atas. Rotasinya \((0,0,1)\), luas persegi \(4\), sehingga integral batas \(4\).</p>
<h4>Batas Cakupan</h4>
<p>Dibahas batas tertutup dari kurva bersambung yang dapat diorientasikan konsisten. Setiap komponen harus menjadi bagian lintasan batas, bukan diberi arah sembarang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan tangan kanan pada Subbab A dan sifat penjumlahan integral garis. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8; Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengarahkan segmen secara terpisah tanpa memastikan lintasan tersambung dan sesuai dengan normal permukaan.</p>
</details>
<details>
<summary><h3>D. Pengaruh orientasi pada hasil hitung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung integral untuk satu orientasi, membalik orientasi dengan benar, dan memakai perubahan tanda untuk memeriksa hasil.</p>
<h4>Poin bahasan</h4>
<ul><li>Nilai integral berganti tanda saat orientasi dibalik</li><li>Hubungan arah normal dan arah batas</li><li>Contoh medan pada cakram bidang xz</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Membalik orientasi berarti mengganti normal \(\mathbf{n}\) dengan \(-\mathbf{n}\), dan membalik arah batas yang cocok. Karena fluks rotasi memuat hasil kali titik dengan normal, nilai integral berganti tanda. Jika hasil kedua orientasi tidak saling berlawanan, periksa tanda, orientasi batas, atau hitungan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk orientasi permukaan berlawanan:</p>
<p>\[
\iint_S(\nabla\times\mathbf{F})\cdot(-\mathbf{n})\,dS
=-\iint_S(\nabla\times\mathbf{F})\cdot\mathbf{n}\,dS.
\]</p>
<ol><li>Hitung rotasi medan dan tetapkan normal pertama.</li><li>Evaluasi integral untuk normal itu dengan Teorema Stokes.</li><li>Balik normal dan arah batas; hasil baru harus negatif dari hasil awal.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Misalkan \(S\) cakram satuan bidang \(y=0\), normal \(\mathbf{n}=(0,-1,0)\), dan \(\mathbf{F}=(z,0,-x)\). Komponen y rotasi adalah \(\partial F_x/\partial z-\partial F_z/\partial x=1-(-1)=2\), jadi \(\nabla\times\mathbf{F}=(0,2,0)\). Hasil kali titik dengan normal \(-2\); luas cakram \(\pi\), sehingga integral \(-2\pi\). Untuk normal ke arah \(+y\), arah batas berbalik dan integral \(2\pi\).</p>
<p><strong>Latihan mandiri:</strong> Ambil cakram satuan \(z=0\), medan \(\mathbf{F}=(y,0,0)\), dan normal ke atas. Hitung integral Stokes.</p>
<p><strong>Jawaban:</strong> Rotasi medan \((0,0,-1)\). Hasil kali titik dengan normal ke atas \(-1\), sehingga integral \(-\pi\). Jika normal dibalik, hasilnya \(+\pi\).</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membandingkan dua orientasi seragam pada permukaan yang sama. Penggabungan bagian dengan orientasi berbeda dibahas pada Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melanjutkan hubungan normal dan tanda pada Subbab B. Hasil integral dapat diperiksa dengan Teorema Stokes pada Bab 3. Rujukan: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7; Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Membalik tanda integral permukaan tetapi tidak arah integral garis, atau sebaliknya, membuat persamaan Stokes tidak berlaku untuk orientasi tersebut.</p>
</details>
<details>
<summary><h3>E. Kasus batas: permukaan terpecah dengan orientasi berbeda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyamakan orientasi bagian permukaan sebelum menjumlahkan integral dan menjelaskan dampak bagian yang terbalik.</p>
<h4>Poin bahasan</h4>
<ul><li>Permukaan yang dipecah menjadi beberapa bagian</li><li>Penyelarasan normal tiap bagian</li><li>Contoh persegi yang dibagi menjadi dua segitiga</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Integral bagian-bagian permukaan dapat dijumlahkan jika orientasinya sama. Jika satu bagian memakai normal berlawanan, kontribusinya bertanda berlawanan. Pada bagian yang bersebelahan, batas dalam muncul dengan arah berlawanan, sehingga kontribusi lintasan itu saling meniadakan saat dijumlahkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk permukaan \(S=S_1\cup\cdots\cup S_k\) dengan orientasi diselaraskan:</p>
<p>\[
\iint_S(\nabla\times\mathbf{F})\cdot\mathbf{n}\,dS
=\sum_{j=1}^{k}\iint_{S_j}(\nabla\times\mathbf{F})\cdot\mathbf{n}_j\,dS.
\]</p>
<ol><li>Tentukan satu arah normal untuk seluruh permukaan.</li><li>Periksa tiap bagian; balik tanda kontribusi jika normalnya berlawanan.</li><li>Jumlahkan integral setelah orientasi dan arah batas konsisten.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Bagi persegi satuan \(0\leq x,y\leq1,\ z=0\) dengan diagonal dari \((0,0,0)\) ke \((1,1,0)\) menjadi dua segitiga. Gunakan \(\mathbf{F}=(-y,x,0)\), dengan rotasi \((0,0,2)\). Untuk normal ke atas, luas tiap segitiga \(1/2\), sehingga tiap kontribusi \(2(1/2)=1\). Jumlahnya \(1+1=2\), sama dengan rotasi dikalikan luas persegi, \(2(1)=2\). Jika bagian kedua keliru diberi normal ke bawah, jumlahnya \(1-1=0\); setelah orientasi diselaraskan, nilainya kembali \(2\).</p>
<p><strong>Latihan mandiri:</strong> Persegi \(0\leq x,y\leq2,\ z=0\) dibagi diagonalnya menjadi dua segitiga. Untuk \(\mathbf{F}=(-y/2,x/2,0)\), kedua bagian semula bernormal ke atas. Tentukan integral total setelah orientasi diseragamkan.</p>
<p><strong>Jawaban:</strong> Rotasinya \((0,0,1)\). Luas persegi \(4\), sehingga jumlah integral kedua bagian dengan normal ke atas ialah \(4\). Jika satu bagian dihitung dengan normal ke bawah, balik tanda kontribusinya sebelum menjumlahkan.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai permukaan yang dapat dibagi menjadi bagian-bagian dengan normal kontinu dan dapat diseragamkan. Arah normal tidak boleh berubah sembarang dalam satu bagian.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum aturan orientasi pada Subbab A sampai D dan menerapkannya pada penjumlahan integral permukaan. Rujukan: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2; Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan integral bagian tanpa memeriksa normal dapat membuat kontribusi yang seharusnya searah saling meniadakan. Seragamkan orientasi terlebih dahulu.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Bentuk Standar Teorema Stokes</h2></summary>

<p><strong>Batas bab:</strong> Notasi dibatasi pada ∮F · dr dan ∬ curl F · n dS, tanpa bentuk diferensial tingkat lanjut.</p>
<p><strong>Catatan:</strong> Bab ini membahas kesamaan integral garis pada batas berorientasi dan integral curl pada permukaan.</p>

<details>
<summary><h3>A. Notasi kedua sisi teorema</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan kedua sisi teorema Stokes dan menentukan orientasi batas yang sesuai dengan normal permukaan.</p>
<h4>Poin bahasan</h4>
<ul><li>∮∂S F · dr sebagai sirkulasi batas.</li><li>∬S (curl F) · n dS sebagai integral curl.</li><li>Orientasi cakram datar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk medan vektor F dan permukaan berorientasi S dengan batas tertutup ∂S, integral ∮∂S F · dr mengukur sirkulasi di sepanjang batas. Integral ∬S (curl F) · n dS menjumlahkan komponen curl searah normal satuan n. Orientasi harus konsisten menurut kaidah tangan kanan: jika normal ke atas, batas positif terlihat berlawanan arah jarum jam dari atas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk standar Stokes ialah ∮∂S F · dr = ∬S (curl F) · n dS. Untuk F = ⟨P,Q,R⟩, curl F = ⟨R_y − Q_z, P_z − R_x, Q_x − P_y⟩. Kesamaan berlaku jika medan cukup mulus dan orientasi cocok.</p>
<ol>
<li>Tentukan F, S, ∂S, dan normal; tetapkan arah batas dengan kaidah tangan kanan.</li>
<li>Hitung integral garis melalui parameterisasi batas atau integral permukaan dengan unsur luas berorientasi.</li>
<li>Periksa kesamaan. Untuk F = ⟨−y,x,0⟩ pada cakram satuan z = 0 berorientasi ke atas, curl F = ⟨0,0,2⟩ dan kedua sisi bernilai 2π.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Untuk F = ⟨−y,x,0⟩ pada cakram satuan z = 0, ambil r(t) = ⟨cos t,sin t,0⟩, 0 ≤ t ≤ 2π. Maka F(r(t)) = ⟨−sin t,cos t,0⟩ dan r′(t) = ⟨−sin t,cos t,0⟩, sehingga F · r′ = 1 dan ∮∂S F · dr = ∫₀²π 1 dt = 2π. Karena curl F = ⟨0,0,2⟩ dan luas cakram π, integral permukaan juga 2π.</p>
<p><strong>Latihan mandiri:</strong> Untuk F = ⟨0,x,0⟩ pada cakram satuan z = 0 berorientasi ke atas, tentukan kedua sisi Stokes. <strong>Jawaban:</strong> curl F = ⟨0,0,1⟩, jadi integral permukaan π. Pada batas, F · dr = x dy = cos²t dt, maka integral garis ∫₀²π cos²t dt = π. Kedua sisi sama dengan π.</p>
<h4>Batas Cakupan</h4>
<p>Notasi yang dipakai adalah integral vektor baku; contoh memakai medan mulus dan permukaan berbatas tertutup.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan notasi integral garis dan permukaan. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8; Strang &amp; Herman (2016), <em>Calculus Volume 3</em> (OpenStax), §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan hilangkan curl dari integran permukaan atau memakai orientasi batas yang tidak sesuai normal. Membalik normal membalik tanda integral dan arah positif batas.</p>
</details>

<details>
<summary><h3>B. Bentuk komponen pada permukaan grafik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun unsur luas berorientasi permukaan z = g(x,y) dan menghitung integral permukaannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Grafik z = g(x,y) dan proyeksi D pada bidang xy.</li><li>Vektor luas berorientasi dan faktor kemiringan.</li><li>Perhitungan pada bidang miring.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk grafik z = g(x,y) dengan orientasi ke atas, dS⃗ = ⟨−g_x,−g_y,1⟩ dx dy. Vektor ini sudah mencakup faktor kemiringan, sehingga faktor akar besar luas tidak dikalikan lagi. D menyatakan proyeksi permukaan pada bidang xy.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika F = ⟨P,Q,R⟩, curl F = ⟨R_y − Q_z, P_z − R_x, Q_x − P_y⟩ dan ∬S (curl F) · n dS = ∬D (curl F)(x,y,g(x,y)) · ⟨−g_x,−g_y,1⟩ dx dy. Pada z = x, vektor luasnya ⟨−1,0,1⟩ dx dy.</p>
<ol>
<li>Hitung curl F, tentukan D dan z = g(x,y).</li>
<li>Hitung g_x, g_y, substitusikan z = g(x,y) ke curl F, lalu lakukan hasil kali titik dengan ⟨−g_x,−g_y,1⟩.</li>
<li>Integralkan pada D. Untuk z = 0, vektor luasnya ⟨0,0,1⟩ dx dy, sehingga hanya komponen z curl berkontribusi.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Ambil F = ⟨0,0,x⟩ pada bidang z = x di atas persegi 0 ≤ x ≤ 1, 0 ≤ y ≤ 1, orientasi ke atas. curl F = ⟨0,−1,0⟩, sedangkan g_x = 1 dan g_y = 0, jadi vektor luas ⟨−1,0,1⟩ dx dy. Hasil kali titiknya 0 dan integral Stokes bernilai 0. Pada batas persegi, kontribusi integral garis saling meniadakan.</p>
<p><strong>Latihan mandiri:</strong> Hitung integral permukaan F = ⟨0,0,y⟩ pada bidang z = x di atas persegi satuan, orientasi ke atas. <strong>Jawaban:</strong> curl F = ⟨1,0,0⟩ dan vektor luas ⟨−1,0,1⟩ dx dy. Integrannya −1, sehingga ∬D −1 dx dy = −1.</p>
<h4>Batas Cakupan</h4>
<p>Metode berlaku untuk permukaan yang merupakan grafik mulus di atas D. Orientasi ke bawah membalik tanda vektor luas dan integral.</p>
<h4>Keterkaitan</h4>
<p>Bentuk ini mengubah integral permukaan menjadi integral ganda pada proyeksi. Sumber: Strang &amp; Herman (2016), <em>Calculus Volume 3</em> (OpenStax), §6.7; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan hilangkan −g_x atau −g_y, salah menentukan tanda orientasi ke atas, atau mengalikan faktor akar luas dua kali.</p>
</details>

<details>
<summary><h3>C. Kesesuaian dengan teorema Green pada bidang datar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa Stokes pada permukaan mendatar merupakan teorema Green dan memakai kesamaan itu untuk memeriksa hasil.</p>
<h4>Poin bahasan</h4>
<ul><li>Normal bidang z = 0.</li><li>Komponen z curl dan bentuk Green.</li><li>Wilayah persegi panjang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada z = 0 dengan normal ke atas, n = ⟨0,0,1⟩ dan dS = dx dy. Untuk F = ⟨P,Q,R⟩, komponen z curl F ialah Q_x − P_y. Maka Stokes menjadi ∮∂D P dx + Q dy = ∬D (Q_x − P_y) dx dy, yaitu teorema Green untuk sirkulasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada wilayah D di bidang xy, ∮∂D P dx + Q dy = ∬D (Q_x − P_y) dA. Ini adalah bentuk Stokes untuk permukaan D berorientasi ke atas.</p>
<ol>
<li>Nyatakan F = ⟨P,Q,R⟩, wilayah D, dan orientasi batas berlawanan arah jarum jam.</li>
<li>Hitung Q_x − P_y, atau hitung curl F lalu ambil komponen z.</li>
<li>Evaluasi integral ganda atau garis. Hasilnya harus sama jika medan dan orientasi memenuhi syarat.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Untuk F = ⟨−y,2x,0⟩ pada persegi panjang 0 ≤ x ≤ 2, 0 ≤ y ≤ 1 dengan orientasi positif, Q_x − P_y = 2 − (−1) = 3. Luasnya 2, jadi integral Green = 3 × 2 = 6. Integral garis ∮(−y dx + 2x dy) pada batas juga 6.</p>
<p><strong>Latihan mandiri:</strong> Gunakan Green untuk F = ⟨y,x,0⟩ pada persegi satuan berorientasi positif. <strong>Jawaban:</strong> Q_x − P_y = 1 − 1 = 0. Integral ganda dan sirkulasi batas sama dengan 0.</p>
<h4>Batas Cakupan</h4>
<p>Bentuk Green ini berlaku langsung untuk wilayah bidang xy dengan normal ke atas. Pada bidang miring, gunakan proyeksi dan komponen curl yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Hubungan Green dan Stokes tampak melalui komponen z curl. Sumber: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7; Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Integran Green untuk sirkulasi adalah Q_x − P_y, bukan Q_x + P_y. Untuk normal ke atas, batas positif berlawanan arah jarum jam.</p>
</details>

<details>
<summary><h3>D. Tafsir sisi permukaan sebagai jumlah putaran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan integral curl pada permukaan dan menentukan sirkulasi batas dari curl yang diketahui.</p>
<h4>Poin bahasan</h4>
<ul><li>Curl sebagai putaran lokal.</li><li>Akumulasi komponen curl pada permukaan.</li><li>Bagian atas paraboloid.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Curl F menggambarkan kecenderungan medan berputar secara lokal. Integral permukaan menjumlahkan komponen searah normal, (curl F) · n, di seluruh S. Nilainya sama dengan sirkulasi pada batas. Jika komponen curl berubah tanda, kontribusinya dapat saling mengurangi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>∮∂S F · dr = ∬S (curl F) · n dS. Jika (curl F) · n tetap k, integral permukaan ialah k kali luas S. Jika berubah, integralkan kontribusi lokal.</p>
<ol>
<li>Tentukan orientasi normal dan komponen curl searah normal.</li>
<li>Jika komponen itu tetap, kalikan dengan luas; jika berubah, susun integralnya.</li>
<li>Tafsirkan hasil sebagai sirkulasi batas. Membalik normal membalik tanda integral dan arah batas positif.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Ambil F = ⟨−y,x,0⟩ pada bagian atas paraboloid z = 4 − x² − y² di atas x² + y² ≤ 1, orientasi ke atas. curl F = ⟨0,0,2⟩ dan vektor luasnya ⟨2x,2y,1⟩ dx dy. Hasil kali titiknya 2, sehingga integral permukaan ∬D 2 dx dy = 2π. Sirkulasi batas juga 2π; batasnya lingkaran berjari-jari 1 pada z = 3.</p>
<p><strong>Latihan mandiri:</strong> Pada cakram berjari-jari 2 berorientasi ke atas, jika (curl F) · n = 3 di seluruh cakram, tentukan sirkulasi batas. <strong>Jawaban:</strong> Luasnya 4π, jadi integral permukaan dan sirkulasi positifnya 3 × 4π = 12π.</p>
<h4>Batas Cakupan</h4>
<p>Tafsiran putaran tidak menggantikan perhitungan. Perhatikan tanda jika curl berubah atau orientasi normal dibalik.</p>
<h4>Keterkaitan</h4>
<p>Penafsiran ini menjelaskan mengapa integral permukaan menghasilkan sirkulasi batas. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Sirkulasi tidak hanya ditentukan curl pada batas. Integral permukaan menjumlahkan curl di seluruh permukaan, termasuk kontribusi yang saling meniadakan.</p>
</details>

<details>
<summary><h3>E. Kasus batas: bentuk standar pada permukaan tertutup</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah permukaan mempunyai batas dan membedakan penggunaan Stokes dan Gauss pada permukaan tertutup.</p>
<h4>Poin bahasan</h4>
<ul><li>Permukaan tertutup tanpa batas.</li><li>Integral curl dan fluks pada permukaan tertutup.</li><li>Bola tertutup dan batas hemisfer.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Permukaan tertutup, seperti kulit bola atau seluruh sisi kubus, tidak memiliki kurva batas: ∂S = ∅. Stokes menghubungkan integral curl dengan kurva batas, sehingga tidak ada kurva batas untuk dihitung pada permukaan tertutup. Teorema Gauss menghubungkan fluks medan dengan divergensinya, bukan langsung mengubah fluks curl menjadi integral garis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk permukaan tertutup S, ∂S = ∅. Jika F mulus pada permukaan dan wilayah yang dibatasinya, ∬S (curl F) · n dS = 0 mengikuti teorema Gauss dan div(curl F) = 0. Ini berbeda dari fluks ∬S F · n dS, yang ditangani teorema Gauss.</p>
<ol>
<li>Periksa apakah permukaan menutup wilayah tanpa tepi. Jika ya, ∂S = ∅ dan tidak ada kurva batas Stokes.</li>
<li>Bedakan integral curl ∬S (curl F) · n dS dari fluks ∬S F · n dS.</li>
<li>Untuk fluks F, pertimbangkan teorema Gauss. Integral curl pada permukaan tertutup bernilai 0 jika medan mulus pada seluruh wilayah.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh berhitung:</strong> Untuk F = ⟨x,y,z⟩ pada bola satuan berorientasi ke luar, div F = 1 + 1 + 1 = 3. Luas bola 4π, dan Gauss memberi ∬S F · n dS = ∭B 3 dV = 3(4π/3) = 4π. Bola tidak memiliki kurva batas, jadi penghitungan fluks ini bukan penerapan langsung sisi integral garis Stokes.</p>
<p><strong>Latihan mandiri:</strong> Untuk F = ⟨−y,x,0⟩ pada seluruh bola satuan, tentukan ∬S (curl F) · n dS. <strong>Jawaban:</strong> curl F = ⟨0,0,2⟩ dan div(curl F) = 0. F mulus di seluruh bola, jadi Gauss memberi ∬S (curl F) · n dS = ∭B 0 dV = 0.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membedakan Stokes dan Gauss, bukan mengembangkan Gauss. Kesimpulan integral curl nol mensyaratkan medan mulus di seluruh wilayah.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengenali keadaan saat permukaan tidak mempunyai batas. Sumber: Strang &amp; Herman (2016), <em>Calculus Volume 3</em> (OpenStax), §6.7; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap permukaan tertutup memiliki batas untuk integral garis. Jangan samakan ∬S (curl F) · n dS dengan ∬S F · n dS, karena integran dan maknanya berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Syarat Kewajiban dan Orientasi Tangan Kanan</h2></summary>

<p><strong>Batas bab:</strong> Syarat teorema pada permukaan dengan singularitas ganda tidak dibahas.</p>
<p><strong>Catatan:</strong> Sebelum memakai Teorema Stokes, periksa kehalusan medan dan permukaan, batas, serta kecocokan arah normal dan lintasan.</p>

<details>
<summary><h3>A. Kontinuitas medan dan turunannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kontinuitas medan dan turunan parsialnya pada permukaan sebelum menggunakan Teorema Stokes.</p>
<h4>Poin bahasan</h4>
<ul><li>Komponen medan dan turunannya</li><li>Daerah yang relevan</li><li>Medan bersuku 1/x dan titik singular</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam bentuk biasa, medan vektor F harus memiliki turunan parsial pertama yang kontinu pada daerah terbuka yang memuat S. Memeriksa ∂S saja tidak cukup. Jika medan atau turunan yang diperlukan tidak terdefinisi pada S, teorema tidak menjamin kesamaan integral; nilai integral tetap memerlukan analisis tersendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa ∮<sub>∂S</sub> F · dr = ∬<sub>S</sub> (∇ × F) · n dS dengan syarat F ∈ C<sup>1</sup>(U), yakni U terbuka dan memuat S.</p>
<ol>
<li>Tulis komponen F dan cari penyebut nol atau titik tak terdefinisi. Misalnya, F = ⟨1/x, 0, 0⟩ tidak terdefinisi saat x = 0.</li>
<li>Pastikan S tidak memuat titik bermasalah serta F dan turunan parsial pertamanya kontinu pada daerah terbuka yang memuat S.</li>
<li>Jika syarat terpenuhi, gunakan Stokes dengan orientasi sesuai. Jika tidak, jangan simpulkan kesamaan integral dari teorema.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk F = ⟨−y/2, x/2, 0⟩ dan cakram mendatar berjari-jari 2 dengan normal ke atas, F halus di seluruh ruang dan ∇ × F = ⟨0, 0, 1⟩. Integral permukaan ∬<sub>S</sub> 1 dA = 4π. Batas berarah berlawanan arah jarum jam dilihat dari atas, sehingga integral garisnya juga 4π.</p>
<p><strong>Latihan mandiri:</strong> Untuk F = ⟨−y, x, 0⟩ pada cakram satuan z = 0 dengan normal ke atas, tentukan integral garis pada batas. <strong>Jawaban:</strong> ∇ × F = ⟨0, 0, 2⟩, jadi integralnya 2 kali luas cakram, yaitu 2π.</p>
<h4>Batas Cakupan</h4>
<p>Integral tak wajar pada permukaan yang memuat singularitas tidak dibahas; titik singular menjadi alasan untuk tidak langsung memakai teorema biasa.</p>
<h4>Keterkaitan</h4>
<p>Memakai turunan parsial dan kontinuitas dari Subbab A Bab 3 serta Buku 09 Bab 1. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8, hipotesis dan penerapan Teorema Stokes.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan teorema karena medan terdefinisi pada batas, tanpa memeriksa medan dan turunannya di seluruh permukaan.</p>
</details>

<details>
<summary><h3>B. Permukaan berorientasi dan halus sepotong-sepotong</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kehalusan permukaan dan menangani permukaan yang tersusun dari beberapa bagian halus.</p>
<h4>Poin bahasan</h4>
<ul><li>Permukaan halus sepotong-sepotong</li><li>Normal konsisten pada tiap bagian</li><li>Permukaan berlipat dan berbentuk atap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Permukaan halus sepotong-sepotong terbagi menjadi sejumlah bagian halus yang bertemu pada tepi atau lipatan. Normal dipilih kontinu pada tiap bagian. Stokes dapat digunakan jika permukaan berorientasi dan batas luar serta orientasi bersama diperhatikan. Lipatan tidak otomatis menggagalkan teorema.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk S = S<sub>1</sub> ∪ S<sub>2</sub> dengan orientasi serasi, ∬<sub>S</sub> (∇ × F) · n dS = ∬<sub>S₁</sub> (∇ × F) · n<sub>1</sub> dS + ∬<sub>S₂</sub> (∇ × F) · n<sub>2</sub> dS.</p>
<ol>
<li>Identifikasi bagian halus dan lipatan, lalu nyatakan normal tiap bagian.</li>
<li>Periksa keserasian orientasi pada tepi pertemuan dan pastikan batas luar yang dihasilkan adalah kurva yang dimaksud.</li>
<li>Hitung integral tiap bagian atau gunakan Stokes pada seluruh permukaan setelah syarat dipastikan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Misalkan S adalah grafik z = |x| di atas cakram x² + y² ≤ 1, berorientasi normal ke atas, dan F = ⟨−y/2, x/2, 0⟩. S terdiri atas bagian x ≥ 0 dan x ≤ 0. Karena ∇ × F = ⟨0, 0, 1⟩, integral permukaan sama dengan luas proyeksi pada bidang xy, yaitu π. Batas berarah berlawanan arah jarum jam dilihat dari atas, sehingga integral garisnya π.</p>
<p><strong>Latihan mandiri:</strong> Hitung fluks rotasi F = ⟨0, 0, 2x⟩ pada segitiga z = 0 bertitik sudut (0, 0, 0), (1, 0, 0), dan (0, 1, 0), dengan normal ke atas. <strong>Jawaban:</strong> ∇ × F = ⟨0, −2, 0⟩. Hasil kali titik dengan normal ⟨0, 0, 1⟩ nol, jadi integralnya 0.</p>
<h4>Batas Cakupan</h4>
<p>Hanya permukaan dengan jumlah bagian halus terbatas yang dibahas; tak berhingga lipatan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Memakai orientasi permukaan dari Subbab A dan E Bab 2. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7, Teorema Stokes dan permukaan berorientasi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu normal berlaku pada seluruh permukaan berlipat atau mengabaikan arah normal tiap bagian.</p>
</details>

<details>
<summary><h3>C. Kecocokan orientasi kedua sisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencocokkan normal permukaan dan arah batas menurut kaidah tangan kanan, serta menentukan perubahan tanda saat orientasi dibalik.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan normal dan arah batas</li><li>Perubahan tanda saat orientasi dibalik</li><li>Cakram dengan normal ke atas atau ke bawah</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Orientasi batas mengikuti kaidah tangan kanan: ibu jari menunjuk normal dan lengkungan jari menunjukkan arah positif batas. Pada cakram mendatar dengan normal ke atas, batas berarah berlawanan arah jarum jam dilihat dari atas. Membalik normal juga membalik arah batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan orientasi serasi, ∮<sub>∂S</sub> F · dr = ∬<sub>S</sub> (∇ × F) · n dS. Mengganti n dengan −n membalik tanda integral permukaan dan arah batas.</p>
<ol>
<li>Tentukan normal, lalu gunakan kaidah tangan kanan untuk memperoleh arah positif batas.</li>
<li>Gunakan pasangan orientasi sama pada kedua integral. Catat perubahan tanda jika normal atau lintasan dibalik.</li>
<li>Jika hasil berbeda hanya karena orientasi terbalik, sesuaikan orientasi itu dan identifikasi arah yang dibalik.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk F = ⟨−y, x, 0⟩ pada cakram berjari-jari 2 di z = 0, ∇ × F = ⟨0, 0, 2⟩. Dengan normal ke atas, integral permukaan 2(4π) = 8π dan batas berarah berlawanan arah jarum jam. Dengan normal ke bawah, integralnya −8π dan batas serasi searah jarum jam.</p>
<p><strong>Latihan mandiri:</strong> Untuk F = ⟨−y/2, x/2, 0⟩ pada cakram satuan, tentukan integral garis jika batas searah jarum jam dilihat dari atas. <strong>Jawaban:</strong> Arahnya berlawanan dengan normal ke atas, sehingga integralnya −π.</p>
<h4>Batas Cakupan</h4>
<p>Dibahas satu orientasi batas yang konsisten. Penetapan arah pada beberapa kurva batas tidak dibahas terperinci.</p>
<h4>Keterkaitan</h4>
<p>Memakai orientasi dari Subbab A Bab 2 dan Subbab C Bab 3. Rujukan: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kedua sisi dengan orientasi berbeda lalu menganggap perbedaan tanda sebagai kesalahan aljabar.</p>
</details>

<details>
<summary><h3>D. Daftar periksa sebelum memakai teorema</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa syarat secara berurutan sebelum menghitung integral dengan Teorema Stokes.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontinuitas medan dan turunannya</li><li>Kehalusan permukaan dan batas</li><li>Kecocokan normal dan lintasan batas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Periksa tiga hal: medan cukup halus pada daerah yang memuat S; S berorientasi serta halus atau halus sepotong-sepotong; dan kurva yang digunakan benar-benar ∂S dengan arah sesuai normal. Lakukan pemeriksaan sebelum memilih integral yang lebih mudah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan ∮<sub>∂S</sub> F · dr = ∬<sub>S</sub> (∇ × F) · n dS, dengan F ∈ C<sup>1</sup>(U) pada daerah terbuka U yang memuat S.</p>
<ol>
<li>Periksa F dan turunan parsial pertamanya pada daerah yang memuat S; pastikan tidak ada titik singular.</li>
<li>Pastikan S berorientasi, cukup halus, dan memiliki batas C yang dinyatakan sebagai C = ∂S.</li>
<li>Cocokkan arah C dengan n melalui kaidah tangan kanan, lalu pilih integral yang lebih sederhana.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Ambil F = ⟨−y, x, 0⟩ dan cakram berjari-jari 2 pada z = 0, normal ke atas. Medan halus di seluruh ruang, cakram halus dan berorientasi, serta batasnya lingkaran berjari-jari 2 berarah berlawanan arah jarum jam. Karena ∇ × F = ⟨0, 0, 2⟩, integral permukaan 2 · 4π = 8π. Semua syarat terpenuhi.</p>
<p><strong>Latihan mandiri:</strong> Untuk F = ⟨0, 0, x⟩ pada belahan bola atas berjari-jari 1, hitung integral garis pada lingkaran batas berarah berlawanan arah jarum jam dilihat dari atas. <strong>Jawaban:</strong> Pada lingkaran z = 0, F = ⟨0, 0, x⟩ dan dr = ⟨dx, dy, 0⟩, sehingga F · dr = 0 dan integralnya 0.</p>
<h4>Batas Cakupan</h4>
<p>Daftar ini untuk pemeriksaan manual dalam kalkulus multivariabel; pembuktian formal dan pemeriksaan otomatis tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Subbab A sampai C serta Subbab B Bab 2. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8; Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Melewati pemeriksaan batas atau kehalusan karena rotasi medan tampak mudah dihitung.</p>
</details>

<details>
<summary><h3>E. Kasus batas: permukaan yang tidak dapat diorientasikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali bahwa permukaan tak dapat diorientasikan tidak memenuhi syarat Stokes, dan memakai permukaan pengganti hanya jika batas berorientasinya sama.</p>
<h4>Poin bahasan</h4>
<ul><li>Permukaan satu sisi dan ketiadaan normal kontinu global</li><li>Batas penggunaan Teorema Stokes</li><li>Permukaan pengganti dengan batas berorientasi sama</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Permukaan dapat diorientasikan jika memiliki pilihan normal satuan kontinu di seluruh permukaan. Pita Möbius tidak dapat diorientasikan, sehingga Stokes tidak dapat diterapkan langsung padanya. Integral kurva mungkin dihitung memakai permukaan lain yang berorientasi, tetapi kurva dan arah batasnya harus sama; kemiripan bentuk atau kedekatan geometris tidak cukup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada S yang tak dapat diorientasikan, ∬<sub>S</sub> (∇ × F) · n dS tidak dapat ditetapkan sebagai integral berorientasi global. Untuk permukaan pengganti S′, gunakan ∮<sub>∂S′</sub> F · dr = ∬<sub>S′</sub> (∇ × F) · n dS, dengan ∂S′ = ∂S sebagai kurva berorientasi.</p>
<ol>
<li>Periksa apakah normal satuan kontinu tersedia di seluruh permukaan. Jika tidak, jangan terapkan Stokes langsung.</li>
<li>Untuk pengganti S′, pastikan batasnya sama dengan kurva yang diminta dan orientasinya juga sama.</li>
<li>Pastikan F memenuhi syarat kontinuitas pada daerah yang memuat S′, lalu hitung integral permukaan atau garis.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Misalkan kurva batas adalah lingkaran satuan z = 0, berarah berlawanan arah jarum jam dilihat dari atas, dan F = ⟨−y/2, x/2, 0⟩. Jika permukaan asal tak dapat diorientasikan, gunakan cakram satuan S′. Karena ∇ × F = ⟨0, 0, 1⟩, integral pada cakram π, sama dengan integral garis pada lingkaran. Penggantian sah karena batas berorientasinya sama.</p>
<p><strong>Latihan mandiri:</strong> Hitung fluks rotasi F = ⟨−y/2, x/2, 0⟩ pada anulus z = 0 dengan 1 ≤ x² + y² ≤ 4 dan normal ke atas. <strong>Jawaban:</strong> ∇ × F = ⟨0, 0, 1⟩, sehingga integralnya sama dengan luas anulus, π(2² − 1²) = 3π.</p>
<h4>Batas Cakupan</h4>
<p>Ketidakorientasian permukaan tertentu dan prosedur umum mencari pengganti tidak dibuktikan. Keberadaan pengganti dengan batas berorientasi sama harus diperiksa pada tiap soal.</p>
<h4>Keterkaitan</h4>
<p>Menutup syarat pada Subbab A sampai D. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap batas permukaan tak berorientasi otomatis dapat diganti cakram. Pastikan kesamaan kurva batas dan arah orientasi terlebih dahulu.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Memilih Permukaan Penutup yang Paling Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Permukaan yang dibahas sederhana dan tidak memotong dirinya sendiri. Teorema Stokes digunakan jika medan memiliki turunan yang diperlukan dan terdefinisi pada permukaan beserta lingkungannya.</p>

<p><strong>Catatan:</strong> Pilih permukaan dengan batas sama seperti lintasan soal. Jika syarat Stokes terpenuhi, permukaan lebih sederhana dapat meringankan integral fluks rotasi.</p>

<details>
<summary><h3>A. Kebebasan memilih permukaan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan penggunaan beberapa permukaan dengan batas sama, menentukan orientasi cocok, dan membandingkan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua permukaan dapat memiliki batas berorientasi sama.</li>
<li>Stokes menyamakan integral garis dengan fluks rotasi pada setiap permukaan yang memenuhi syarat.</li>
<li>Cakram dan setengah bola dapat menutup batas lingkaran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika permukaan berorientasi S berbatas C dan F cukup mulus di sekitar S, teorema Stokes menyatakan <strong>∮<sub>C</sub> F · dr = ∬<sub>S</sub> (∇ × F) · n dS</strong>. Permukaan pengganti boleh digunakan jika batas berorientasinya sama dan medan memenuhi syarat di sana. Normal dan arah lintasan harus selaras menurut kaidah tangan kanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p><strong>∮<sub>C</sub> F · dr = ∬<sub>S₁</sub> (∇ × F) · n₁ dS = ∬<sub>S₂</sub> (∇ × F) · n₂ dS</strong>, jika ∂S₁ = ∂S₂ = C dengan orientasi sama dan F mulus pada kedua permukaan.</p>
<ol>
<li>Catat lintasan C beserta arahnya, medan F, dan titik tempat medan tidak terdefinisi.</li>
<li>Pilih dua permukaan berbatas tepat C; atur normal agar orientasi batas sama.</li>
<li>Hitung fluks rotasi pada permukaan termudah dan bandingkan hasilnya.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = ⟨−y/2, x/2, 0⟩ dan C: x² + y² = 4, z = 0, berarah berlawanan jarum jam dari atas. Karena ∇ × F = ⟨0, 0, 1⟩, cakram z = 0 berorientasi ke atas memberi fluks sama dengan luasnya, 4π. Setengah bola atas berjari-jari 2 memiliki batas dan orientasi sama; fluksnya juga 4π karena komponen normal vertikal terintegrasi menjadi luas proyeksi cakram.</p>
<p>Latihan: F = ⟨−y, x, 0⟩ dan C: x² + y² = 9, z = 0, berorientasi berlawanan jarum jam dari atas. Hitung integral garis dengan cakram. <strong>Jawaban: ∇ × F = ⟨0, 0, 2⟩, sehingga integralnya 2(9π) = 18π.</strong></p>
<h4>Batas Cakupan</h4>
<p>Bab ini menerapkan, bukan membuktikan, kebebasan memilih permukaan. Kesamaan nilai tidak boleh diasumsikan jika permukaan memotong singularitas atau orientasi batas berlawanan.</p>
<h4>Keterkaitan</h4>
<p>Memakai orientasi lintasan dan permukaan dari Bab 1 serta rotasi dari Bab 2. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8; Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai integral selalu sama tanpa memeriksa kemulusan medan dan orientasi. Batas geometris sama dengan arah berlawanan memberi tanda integral berlawanan.</p>
</details>

<details>
<summary><h3>B. Kriteria permukaan paling ringan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membandingkan kandidat permukaan menurut normal, batas integrasi, dan kemudahan menghitung rotasi medan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Normal konstan sering menyederhanakan hasil kali titik.</li>
<li>Permukaan datar biasanya lebih mudah diparameterkan daripada permukaan lengkung.</li>
<li>Kepraktisan juga bergantung pada medan dan daerah integrasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Permukaan paling ringan memenuhi syarat teorema dan menyederhanakan integran serta daerah integrasi. Permukaan datar bernormal tetap, tetapi belum tentu terbaik jika batas sulit dinyatakan atau medan bermasalah di sana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk permukaan datar S dengan normal satuan konstan n, fluks rotasi ialah <strong>∬<sub>S</sub> (∇ × F) · n dS</strong>. Jika rotasi konstan, nilainya <strong>(∇ × F) · n × luas(S)</strong>.</p>
<ol>
<li>Daftar kandidat berbatas berorientasi sama yang memenuhi syarat kemulusan.</li>
<li>Bandingkan normal, bentuk daerah, dan kemudahan integran rotasi.</li>
<li>Pilih perhitungan termudah dan cocokkan orientasinya dengan lintasan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = ⟨−y/2, x/2, 0⟩ memiliki rotasi ⟨0, 0, 1⟩. Batas segitiga pada z = 0 bertitik (0, 0, 0), (2, 0, 0), dan (0, 1, 0), berorientasi berlawanan jarum jam dari atas. Luas segitiga datar 1, sehingga fluksnya 1. Permukaan lengkung berbatas sama juga dapat dipakai, tetapi normalnya berubah dan tidak memberi keuntungan.</p>
<p>Latihan: F = ⟨−y, x, 0⟩ dan batas segitiga positif bertitik (0, 0, 0), (4, 0, 0), (0, 2, 0). Pilih permukaan sederhana dan hitung integralnya. <strong>Jawaban: segitiga datar z = 0 memiliki luas 4; rotasinya ⟨0, 0, 2⟩, sehingga integralnya 8.</strong></p>
<h4>Batas Cakupan</h4>
<p>Perbandingan bersifat matematis, bukan pengukuran waktu komputasi. Permukaan datar tidak otomatis mudah jika medan tidak terdefinisi di sana.</p>
<h4>Keterkaitan</h4>
<p>Memakai normal dari Bab 3 dan integral permukaan. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Memilih berdasarkan gambar saja. Periksa kemulusan medan, batas berorientasi, dan apakah integran benar-benar lebih sederhana.</p>
</details>

<details>
<summary><h3>C. Permukaan datar yang membentangi lintasan ruang</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan apakah tiga titik lintasan sebidang, menghitung normal bidang, dan memakai normal dalam Stokes.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bidang melalui tiga titik tak segaris.</li>
<li>Normal diperoleh dari hasil kali silang dua vektor bidang.</li>
<li>Orientasi normal menentukan arah lintasan positif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A, B, C tak segaris, vektor bidang u = B − A dan v = C − A. Normal n = u × v tegak lurus bidang; normal satuan n̂ = n/|n|. Dalam parameterisasi datar, hasil kali silang langsung memberi unsur luas berarah.</p>
<h4>Rumus &amp; prosedur</h4>
<p><strong>n = (B − A) × (C − A)</strong>, <strong>n · (r − A) = 0</strong>; luas segitiga <strong>|n|/2</strong>.</p>
<ol>
<li>Pilih tiga titik tak segaris pada lintasan, lalu hitung u = B − A dan v = C − A.</li>
<li>Hitung n = u × v dan nyatakan bidang dengan n · (r − A) = 0.</li>
<li>Sesuaikan tanda n dengan orientasi batas, lalu hitung fluks rotasi pada segitiga.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: A = (1, 0, 0), B = (0, 2, 0), C = (0, 0, 3). Maka u = ⟨−1, 2, 0⟩, v = ⟨−1, 0, 3⟩, dan u × v = ⟨6, 3, 2⟩. Persamaan bidang 6x + 3y + 2z = 6. Untuk F = ⟨−z, 0, x⟩, rotasinya ⟨0, −2, 0⟩. Urutan batas A ke B ke C memberi luas berarah (u × v)/2 = ⟨3, 1,5, 1⟩. Integral Stokes ialah ⟨0, −2, 0⟩ · ⟨3, 1,5, 1⟩ = −3.</p>
<p>Latihan: segitiga berurutan bertitik (1, 0, 0), (0, 1, 0), (0, 0, 1). Untuk F = ⟨0, 0, x⟩, hitung integral garis. <strong>Jawaban: rotasi F = ⟨0, −1, 0⟩; hasil kali silang dua sisi pertama ⟨1, 1, 1⟩, sehingga luas berarah ⟨1/2, 1/2, 1/2⟩ dan integralnya −1/2.</strong></p>
<h4>Batas Cakupan</h4>
<p>Tiga titik segaris tidak menentukan bidang tunggal. Contoh memakai titik tak segaris dan segitiga datar.</p>
<h4>Keterkaitan</h4>
<p>Memakai hasil kali silang dan orientasi permukaan. Rujukan: MIT OpenCourseWare (2007), 18.02SC, materi integral permukaan dan teorema Stokes; Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih urutan titik yang menghasilkan normal berlawanan orientasi lintasan, atau lupa membagi hasil kali silang dengan dua untuk luas segitiga.</p>
</details>

<details>
<summary><h3>D. Kesulitan yang muncul pada permukaan lengkung</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali perubahan normal pada permukaan lengkung dan membandingkan integral langsung dengan permukaan pengganti.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Normal permukaan lengkung berubah menurut posisi.</li>
<li>Unsur luas dan hasil kali titik dapat bergantung pada parameter.</li>
<li>Permukaan datar berbatas sama dapat menghindari perhitungan tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk parameterisasi r(u, v), unsur luas berarah ialah r<sub>u</sub> × r<sub>v</sub> du dv. Pada permukaan lengkung, vektor ini umumnya berubah terhadap u dan v. Stokes mengizinkan permukaan lain berbatas berorientasi sama jika medan terdefinisi dan mulus pada keduanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p><strong>∬ (∇ × F)(r(u,v)) · (r<sub>u</sub> × r<sub>v</sub>) du dv</strong>. Pada bidang datar bernormal tetap, bentuknya <strong>∬<sub>D</sub> (∇ × F) · n dA</strong>.</p>
<ol>
<li>Tuliskan parameterisasi dan hitung r<sub>u</sub> × r<sub>v</sub> untuk melihat perubahan normal.</li>
<li>Periksa apakah rotasi dan unsur luas menghasilkan integran sulit atau bergantung pada banyak variabel.</li>
<li>Jika ada permukaan lebih sederhana dengan batas dan orientasi sama, hitung fluks di sana.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: C ialah lingkaran satuan x² + y² = 1, z = 0, berarah berlawanan jarum jam dari atas. Untuk F = ⟨0, 0, y⟩, rotasinya ⟨1, 0, 0⟩. Pada cakram z = 0, normal ⟨0, 0, 1⟩ memberi fluks 0. Pada setengah bola atas, normal berubah, tetapi fluks juga 0 karena komponen normal x saling meniadakan oleh simetri. Cakram memberi pembuktian lebih ringkas.</p>
<p>Latihan: F = ⟨0, 0, x⟩ dan lingkaran satuan berorientasi sama pada z = 0. Hitung integral dengan cakram. <strong>Jawaban: ∇ × F = ⟨0, −1, 0⟩ dan normal cakram ⟨0, 0, 1⟩, sehingga integralnya 0.</strong></p>
<h4>Batas Cakupan</h4>
<p>Contoh membandingkan integran, bukan memberi parameterisasi lengkap semua permukaan lengkung. Jika tidak ada permukaan pengganti yang memenuhi syarat, integral tetap dihitung langsung.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan parameterisasi permukaan dengan Stokes. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap normal setengah bola tetap atau mengganti permukaan tanpa memeriksa batas berorientasi dan kemulusan medan.</p>
</details>

<details>
<summary><h3>E. Kasus batas: permukaan penutup yang memotong medan bersingularitas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengidentifikasi singularitas, memeriksa apakah permukaan penutup memotongnya, dan memilih permukaan lain yang sah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Stokes mensyaratkan medan cukup mulus pada permukaan.</li>
<li>Permukaan yang menyentuh singularitas tidak dapat langsung digunakan.</li>
<li>Permukaan pengganti harus berbatas dan berorientasi sama serta menghindari singularitas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Singularitas ialah titik atau himpunan tempat medan tidak terdefinisi atau tidak cukup mulus. Untuk F = ⟨−y/(x²+y²), x/(x²+y²), 0⟩, sumbu z singular. Cakram yang memuat bagian sumbu z tidak memenuhi syarat kemulusan, meskipun batasnya tidak melewati sumbu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Di luar sumbu z, <strong>∇ × F = 0</strong>, sedangkan F tidak terdefinisi saat x = y = 0. Stokes hanya berlaku pada S jika <strong>F ∈ C¹</strong> pada lingkungan S.</p>
<ol>
<li>Tentukan singularitas dengan mencari penyebut nol atau komponen medan yang tidak terdefinisi.</li>
<li>Periksa seluruh permukaan, bukan hanya batasnya, terhadap singularitas.</li>
<li>Pilih permukaan lain berbatas berorientasi sama yang menghindari singularitas; gunakan Stokes setelah syarat kemulusan terpenuhi.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: C ialah x² + y² = 4 pada z = 1, berarah berlawanan jarum jam dari atas, dengan F = ⟨−y/(x²+y²), x/(x²+y²), 0⟩. Cakram z = 1 memuat (0, 0, 1) pada sumbu z, sehingga tidak sah untuk Stokes. Ganti dengan bagian bola x² + y² + (z − 1)² = 4 di atas z = 1. Permukaan ini berbatas C dan tidak memotong sumbu z. Rotasi medan nol di sana, maka integral garis 0.</p>
<p>Latihan: untuk medan yang sama dan lingkaran x² + y² = 1 pada z = 2, berorientasi berlawanan jarum jam dari atas, dapatkah cakram z = 2 dipakai dalam Stokes? <strong>Jawaban: tidak. Cakram memuat titik singular (0, 0, 2) pada sumbu z; pilih permukaan penutup lain yang menghindari sumbu tersebut.</strong></p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak mengklasifikasikan semua permukaan pengganti atau membuktikan bahwa integral garis dapat dihitung langsung. Fokusnya memeriksa kemulusan sebelum menerapkan teorema.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan syarat kemulusan Stokes pada medan bersingularitas. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap permukaan sah hanya karena batas tidak melewati singularitas. Medan harus terdefinisi dan cukup mulus pada seluruh permukaan penutup.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Menghitung Curl Lebih Dulu sebagai Langkah Wajib</h2></summary>

<p><strong>Batas bab:</strong> Curl dihitung langsung, tanpa identitas vektor lanjut.</p>

<p><strong>Catatan:</strong> Hitung curl sebelum integral permukaan: curl menentukan integran, membantu memilih cara menghitung fluks, dan dapat menunjukkan hasil nol. Periksa tanda, orientasi, serta kemulusan medan.</p>

  <details>
  <summary><h3>A. Alasan curl didahulukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan menghitung curl lebih dahulu, mengenali curl nol, dan menerapkan urutan kerja Teorema Stokes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl menentukan integran permukaan.</li>
    <li>Curl nol dapat menghindarkan perhitungan yang tidak perlu.</li>
    <li>Kesimpulan bergantung pada domain dan kemulusan medan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan <em>F</em> = ⟨<em>P</em>, <em>Q</em>, <em>R</em>⟩, curl mengukur kecenderungan putar lokal. Teorema Stokes menyatakan ∬<sub>S</sub> (∇ × <em>F</em>) · <em>n</em> dS = ∮<sub>∂S</sub> <em>F</em> · d<em>r</em>. Karena curl menjadi bagian integran, hitung sebelum memilih parameterisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam koordinat Kartesius, ∇ × <em>F</em> = ⟨∂<em>R</em>/∂<em>y</em> − ∂<em>Q</em>/∂<em>z</em>, ∂<em>P</em>/∂<em>z</em> − ∂<em>R</em>/∂<em>x</em>, ∂<em>Q</em>/∂<em>x</em> − ∂<em>P</em>/∂<em>y</em>⟩. Jika curl nol di seluruh permukaan yang memenuhi syarat Stokes, maka ∬<sub>S</sub> (∇ × <em>F</em>) · <em>n</em> dS = 0 dan ∮<sub>∂S</sub> <em>F</em> · d<em>r</em> = 0.</p>
  <ol>
    <li>Identifikasi <em>P</em>, <em>Q</em>, <em>R</em>, lalu hitung turunan pada rumus curl.</li>
    <li>Kurangkan sesuai urutan. Untuk <em>F</em> = ⟨<em>yz</em>, <em>xz</em>, <em>xy</em>⟩, ∇ × <em>F</em> = ⟨<em>x</em> − <em>x</em>, <em>y</em> − <em>y</em>, <em>z</em> − <em>z</em>⟩ = ⟨0, 0, 0⟩.</li>
    <li>Jika curl nol di seluruh permukaan, fluks curl nol. Jika tidak, tentukan normal dan orientasi, lalu pastikan medan mulus pada permukaan dan batas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>F</em> = ⟨<em>yz</em>, <em>xz</em>, <em>xy</em>⟩ dan cakram satuan pada bidang <em>xy</em> berorientasi ke atas, curl = ⟨0, 0, 0⟩. Maka ∬<sub>S</sub> (∇ × <em>F</em>) · <em>n</em> dS = 0 dan sirkulasi pada lingkaran batasnya juga 0.</p>
  <p><strong>Latihan mandiri:</strong> Hitung curl <em>G</em> = ⟨<em>x</em><sup>2</sup>, <em>y</em><sup>2</sup>, <em>z</em><sup>2</sup>⟩ dan fluks curl pada bagian bidang <em>xy</em> berorientasi ke atas. <strong>Jawaban:</strong> ∇ × <em>G</em> = ⟨0, 0, 0⟩, sehingga fluksnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Curl dihitung melalui turunan parsial langsung, tanpa identitas vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan definisi curl dan Teorema Stokes. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8; Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun integral sebelum menghitung curl menambah pekerjaan dan dapat menyamarkan kesalahan. Curl nol tidak menyimpulkan integral garis nol jika medan tidak mulus pada permukaan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh curl tetap pada medan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung curl medan linear, mengenali curl tetap, dan menghitung fluks pada permukaan datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan medan linear menghasilkan konstanta.</li>
    <li>Curl tetap menyederhanakan integran.</li>
    <li>Fluks ditentukan oleh normal dan luas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen medan linear berupa fungsi linear koordinat, sehingga turunan parsial dan curl-nya konstan. Jika curl adalah vektor tetap <em>c</em>, integran menjadi <em>c</em> · <em>n</em>. Pada cakram datar, normal tetap sehingga integran konstan dapat dikalikan luas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk <em>F</em> = ⟨−<em>y</em>, <em>x</em>, 0⟩, ∇ × <em>F</em> = ⟨0, 0, 2⟩. Pada cakram berjari-jari <em>a</em> di bidang <em>xy</em> dengan normal ke atas, ∬<sub>S</sub> (∇ × <em>F</em>) · <em>n</em> dS = 2π<em>a</em><sup>2</sup>.</p>
  <ol>
    <li>Hitung turunan komponen medan dengan rumus curl.</li>
    <li>Pastikan curl konstan dan tentukan normal satuan sesuai orientasi.</li>
    <li>Hitung hasil kali titik curl dan normal; jika konstan, kalikan dengan luas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>F</em> = ⟨−<em>y</em>, <em>x</em>, 0⟩ pada cakram berjari-jari 2 di bidang <em>xy</em> berorientasi ke atas, ∇ × <em>F</em> = ⟨0, 0, 2⟩. Luasnya π(2)<sup>2</sup> = 4π, sehingga fluks = 2 × 4π = 8π.</p>
  <p><strong>Latihan mandiri:</strong> Hitung fluks curl <em>G</em> = ⟨−2<em>y</em>, 2<em>x</em>, 0⟩ melalui cakram berjari-jari 1 pada bidang <em>xy</em> berorientasi ke atas. <strong>Jawaban:</strong> ∇ × <em>G</em> = ⟨0, 0, 4⟩. Luas cakram π, sehingga fluksnya 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh memakai curl tetap dan permukaan datar berorientasi tetap. Pada permukaan melengkung, normal berubah sehingga fluks tidak selalu curl dikalikan luas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan curl dan fluks pada permukaan berorientasi. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengalikan besar curl dengan luas tanpa memeriksa hasil kali titik terhadap normal. Luas proyeksi tidak selalu menggantikan luas permukaan.</p>

  </details>

  <details>
  <summary><h3>C. Curl yang perlu disederhanakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung curl medan polinomial, menggabungkan suku, dan menyederhanakan integran sebelum menghitung fluks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompokkan suku setelah menghitung turunan.</li>
    <li>Sederhanakan aljabar sebelum integrasi.</li>
    <li>Terapkan pada medan polinomial dan permukaan datar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen curl medan polinomial dapat memuat suku sejenis atau saling menghapus. Penyederhanaan memperjelas integran, tetapi tidak menggantikan pemeriksaan turunan dan tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk <em>F</em> = ⟨<em>P</em>, <em>Q</em>, <em>R</em>⟩, ∇ × <em>F</em> = ⟨<em>R</em><sub>y</sub> − <em>Q</em><sub>z</sub>, <em>P</em><sub>z</sub> − <em>R</em><sub>x</sub>, <em>Q</em><sub>x</sub> − <em>P</em><sub>y</sub>⟩. Untuk <em>F</em> = ⟨<em>xy</em>, <em>x</em><sup>2</sup>, 0⟩, curl = ⟨0, 0, 2<em>x</em> − <em>x</em>⟩ = ⟨0, 0, <em>x</em>⟩.</p>
  <ol>
    <li>Tetapkan <em>P</em>, <em>Q</em>, <em>R</em> dan hitung turunan pada rumus curl.</li>
    <li>Masukkan turunan dengan urutan tanda tepat, lalu gabungkan suku sejenis.</li>
    <li>Gunakan curl sederhana sebagai integran; substitusikan persamaan permukaan dan normal sebelum integrasi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>F</em> = ⟨<em>xy</em>, <em>x</em><sup>2</sup>, 0⟩ pada persegi panjang 0 ≤ <em>x</em> ≤ 2, 0 ≤ <em>y</em> ≤ 1, <em>z</em> = 0, dengan normal ke atas, curl = ⟨0, 0, <em>x</em>⟩. Fluks = ∫<sub>0</sub><sup>2</sup>∫<sub>0</sub><sup>1</sup> <em>x</em> d<em>y</em> d<em>x</em> = ∫<sub>0</sub><sup>2</sup> <em>x</em> d<em>x</em> = 2.</p>
  <p><strong>Latihan mandiri:</strong> Hitung fluks curl <em>G</em> = ⟨0, 0, <em>x</em><sup>2</sup>⟩ pada bidang <em>xy</em>, 0 ≤ <em>x</em> ≤ 1, 0 ≤ <em>y</em> ≤ 2, berorientasi ke atas. <strong>Jawaban:</strong> ∇ × <em>G</em> = ⟨0, −2<em>x</em>, 0⟩. Hasil kali titik dengan normal ke atas 0, sehingga fluksnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai turunan dan aljabar dasar, tanpa identitas vektor lanjut atau teknik faktorisasi khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan turunan parsial dan integral permukaan dalam Teorema Stokes. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan tanda dapat mengubah curl. Jangan menganggap curl yang bergantung pada koordinat sebagai konstanta saat mengintegralkan.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil curl sebelum melangkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa curl dengan divergensi curl dan substitusi titik, lalu memperbaiki kesalahan sebelum menyusun integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas divergensi curl sama dengan nol.</li>
    <li>Substitusi titik memeriksa komponen.</li>
    <li>Contoh medan ruang dan fluks permukaan datar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan cukup mulus, ∇ · (∇ × <em>F</em>) = 0 adalah pemeriksaan konsistensi, bukan bukti semua komponen benar. Substitusi koordinat sederhana membantu memeriksa, tetapi keduanya tidak menggantikan turunan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ∇ × <em>F</em> = ⟨<em>A</em>, <em>B</em>, <em>C</em>⟩, maka ∇ · (∇ × <em>F</em>) = ∂<em>A</em>/∂<em>x</em> + ∂<em>B</em>/∂<em>y</em> + ∂<em>C</em>/∂<em>z</em> = 0 untuk medan cukup mulus.</p>
  <ol>
    <li>Hitung curl dengan rumus komponen dan tuliskan urutan <em>x</em>, <em>y</em>, <em>z</em>.</li>
    <li>Hitung divergensi. Jika tidak nol, tinjau turunan, urutan pengurangan, dan tanda.</li>
    <li>Substitusikan titik sederhana ke hasil curl dan perhitungan komponennya; pastikan cocok sebelum integrasi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk <em>F</em> = ⟨0, 0, <em>xy</em>⟩, ∇ × <em>F</em> = ⟨<em>x</em>, −<em>y</em>, 0⟩. Divergensinya ∂<em>x</em>/∂<em>x</em> + ∂(−<em>y</em>)/∂<em>y</em> + ∂0/∂<em>z</em> = 1 − 1 = 0. Pada persegi panjang 0 ≤ <em>x</em> ≤ 1, 0 ≤ <em>y</em> ≤ 2 di bidang <em>xy</em> berorientasi ke atas, fluks nol karena komponen normal curl nol.</p>
  <p><strong>Latihan mandiri:</strong> Hitung curl <em>G</em> = ⟨<em>yz</em>, 0, 0⟩, periksa divergensinya, lalu hitung fluks pada cakram berjari-jari 1 di bidang <em>xy</em> berorientasi ke atas. <strong>Jawaban:</strong> ∇ × <em>G</em> = ⟨0, <em>y</em>, −<em>z</em>⟩ dan divergensinya 0. Pada <em>z</em> = 0, komponen normal curl adalah −<em>z</em> = 0, sehingga fluksnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan terbatas pada divergensi dan substitusi koordinat manual; keduanya tidak menggantikan pemeriksaan syarat Stokes.</p>
  <h4>Keterkaitan</h4>
  <p>Identitas divergensi curl membantu mengaudit diferensiasi sebelum integrasi. Rujukan: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7; Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Divergensi curl nol tidak membuktikan tiap komponennya benar. Kesalahan tanda dapat tetap menghasilkan divergensi nol, jadi periksa titik dan turunan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: curl nol pada medan yang tidak konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan curl nol pada domain medan dari perilaku di singularitas, serta memastikan permukaan memenuhi syarat Teorema Stokes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl dapat nol pada domain berlubang.</li>
    <li>Permukaan yang memuat singularitas tidak memenuhi syarat kemulusan.</li>
    <li>Medan dapat berputar di sekitar sumbu dengan sirkulasi tak nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dapat bercurl nol di setiap titik tempat terdefinisi, tetapi memiliki sirkulasi tak nol pada kurva yang mengelilingi singularitas. Teorema Stokes mensyaratkan medan cukup mulus pada permukaan dan batasnya. Curl nol di luar singularitas tidak membenarkan penerapan teorema pada permukaan yang menembusnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk <em>F</em> = ⟨−<em>y</em>/(<em>x</em><sup>2</sup> + <em>y</em><sup>2</sup>), <em>x</em>/(<em>x</em><sup>2</sup> + <em>y</em><sup>2</sup>), 0⟩, medan tidak terdefinisi pada sumbu <em>z</em>. Curl-nya nol di luar sumbu, tetapi Teorema Stokes tidak berlaku pada cakram yang memuat titik singular.</p>
  <ol>
    <li>Hitung curl hanya pada domain medan terdefinisi; catat singularitas terpisah.</li>
    <li>Periksa apakah permukaan atau batas memuat singularitas. Jika ya, syarat kemulusan Stokes gagal.</li>
    <li>Jika permukaan menghindari singularitas, gunakan Stokes dengan orientasi konsisten. Jika tidak, hitung integral garis langsung atau pilih permukaan sah lain.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk lingkaran satuan <em>C</em>: <em>x</em> = cos <em>t</em>, <em>y</em> = sin <em>t</em>, 0 ≤ <em>t</em> ≤ 2π, berorientasi berlawanan arah jarum jam, berlaku <em>F</em> = ⟨−sin <em>t</em>, cos <em>t</em>, 0⟩ dan d<em>r</em> = ⟨−sin <em>t</em>, cos <em>t</em>, 0⟩ d<em>t</em>. Jadi <em>F</em> · d<em>r</em> = 1 d<em>t</em> dan ∮<sub>C</sub> <em>F</em> · d<em>r</em> = 2π. Ini tidak bertentangan dengan curl nol di luar sumbu, sebab cakram yang dibatasi <em>C</em> memuat singularitas.</p>
  <p><strong>Latihan mandiri:</strong> Hitung sirkulasi medan yang sama pada lingkaran berjari-jari 2 berpusat di asal, berorientasi berlawanan arah jarum jam. <strong>Jawaban:</strong> <em>r</em>(<em>t</em>) = ⟨2 cos <em>t</em>, 2 sin <em>t</em>, 0⟩. Pada kurva ini <em>F</em> = ⟨−sin <em>t</em>/2, cos <em>t</em>/2, 0⟩ dan d<em>r</em> = ⟨−2 sin <em>t</em>, 2 cos <em>t</em>, 0⟩ d<em>t</em>, sehingga hasil kali titiknya 1 d<em>t</em> dan sirkulasinya 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menunjukkan satu domain berlubang; tidak membahas teorema umum konservativitas, topologi domain, atau permukaan berlubang.</p>
  <h4>Keterkaitan</h4>
  <p>Kemulusan pada permukaan merupakan syarat penting Teorema Stokes, bukan catatan teknis. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8; Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan integral garis nol hanya dari curl nol di luar singularitas. Pastikan medan terdefinisi dan cukup mulus pada seluruh permukaan yang dipilih.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Evaluasi Integral Permukaan pada Permukaan Grafik</h2></summary>

<p><strong>Batas bab:</strong> Rumus unsur luas tidak diturunkan; gunakan rumus dari Buku 21 Bab 6.</p>
<p><strong>Catatan:</strong> Bab ini mengevaluasi ruas permukaan teorema Stokes pada grafik dua peubah atau gabungan beberapa grafik.</p>

<details>
<summary><h3>A. Menyusun normal permukaan grafik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan normal grafik dan memilih orientasi yang sesuai dengan arah batas pada teorema Stokes.</p>
<h4>Poin bahasan</h4>
<ul><li>Normal grafik z = g(x,y)</li><li>Orientasi ke atas atau ke bawah</li><li>Aturan tangan kanan untuk arah batas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk z = g(x,y), normal ke atas dapat dipilih ⟨−g_x, −g_y, 1⟩; normal ke bawahnya ⟨g_x, g_y, −1⟩. Orientasi permukaan harus cocok dengan arah kurva batas melalui aturan tangan kanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normal grafik ke atas yang tidak dinormalkan ialah n = ⟨−g_x, −g_y, 1⟩. Untuk z = x + y, n = ⟨−1, −1, 1⟩.</p>
<ol><li>Hitung g_x dan g_y.</li><li>Substitusikan ke n = ⟨−g_x, −g_y, 1⟩ untuk orientasi ke atas.</li><li>Cocokkan normal dengan arah batas memakai aturan tangan kanan; jika berlawanan, gunakan −n.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk z = x + y, g_x = 1 dan g_y = 1, sehingga normal ke atas ⟨−1, −1, 1⟩. Untuk orientasi ke bawah, normalnya ⟨1, 1, −1⟩.</p>
<p><strong>Latihan mandiri:</strong> Tentukan normal ke atas z = x² + 3y² pada (1,1,4).</p>
<p><strong>Jawaban:</strong> g_x = 2x dan g_y = 6y. Pada (1,1), normal ke atas ⟨−2, −6, 1⟩.</p>
<h4>Batas Cakupan</h4>
<p>Hanya grafik eksplisit dibahas; permukaan implisit dan penurunan rumus normal tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan notasi normal Buku 21 Bab 6 dan orientasi batas teorema Stokes. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih tanda normal tanpa memeriksa arah batas. Normal satuan tidak wajib jika rumus memakai unsur luas grafik yang sesuai.</p>
</details>

<details>
<summary><h3>B. Unsur luas permukaan grafik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung faktor unsur luas dan mengubah integral permukaan menjadi integral pada proyeksi xy.</p>
<h4>Poin bahasan</h4>
<ul><li>Faktor luas dari turunan parsial</li><li>Wilayah proyeksi D</li><li>Integral permukaan pada D</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk grafik z = f(x,y), dS = √(1 + f_x² + f_y²) dA, dengan dA unsur luas proyeksi pada bidang xy. Pada integral di D, ganti koordinat z dalam integran dengan f(x,y).</p>
<h4>Rumus &amp; prosedur</h4>
<p>dS = √(1 + f_x² + f_y²) dA dan ∬_S q dS = ∬_D q(x,y,f(x,y))√(1 + f_x² + f_y²) dA.</p>
<ol><li>Hitung f_x dan f_y, lalu tentukan proyeksi D.</li><li>Hitung faktor √(1 + f_x² + f_y²) dan masukkan ke integran.</li><li>Evaluasi integral pada D dengan koordinat yang sesuai.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk z = 2x di atas D = [0,1] × [0,2], f_x = 2 dan f_y = 0, sehingga dS = √5 dA. Luasnya ∬_D √5 dA = 2√5.</p>
<p><strong>Latihan mandiri:</strong> Tentukan luas z = 3y di atas 0 ≤ x ≤ 1, 0 ≤ y ≤ 1.</p>
<p><strong>Jawaban:</strong> Faktor luas √(1 + 0² + 3²) = √10. Luas permukaan = √10 kali luas bujur sangkar, yaitu √10.</p>
<h4>Batas Cakupan</h4>
<p>Grafik harus memiliki turunan parsial terdefinisi dan kontinu pada wilayah yang diperlukan. Titik singular memerlukan penanganan terpisah.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan normal Subbab A dan memakai rumus unsur luas Buku 21 Bab 6. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengganti dS dengan dA tanpa faktor kemiringan, kecuali grafik datar sejajar bidang xy.</p>
</details>

<details>
<summary><h3>C. Contoh permukaan paraboloid</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi integral Stokes pada paraboloid melalui proyeksi cakram dan koordinat kutub.</p>
<h4>Poin bahasan</h4>
<ul><li>Proyeksi paraboloid ke xy</li><li>Normal dan faktor luas</li><li>Integral medan vektor</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Paraboloid z = 4 − x² − y² dengan z ≥ 3 memproyeksikan ke cakram x² + y² ≤ 1. Normal ke atas ialah ⟨2x, 2y, 1⟩. Dalam bentuk grafik, hasil kali titik curl dengan normal tak ternormalisasi diintegralkan terhadap dA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk grafik berorientasi ke atas, ∬_S (∇×F)·n dS = ∬_D (∇×F)(x,y,f(x,y))·⟨−f_x,−f_y,1⟩ dA. Ambil F = ⟨−y/2, x/2, 0⟩, maka ∇×F = ⟨0,0,1⟩.</p>
<ol><li>Tentukan D dari syarat paraboloid; di sini D ialah cakram r ≤ 1.</li><li>Hitung curl F dan hasil kali titik dengan normal ke atas.</li><li>Gunakan dA = r dr dθ pada cakram.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk F = ⟨−y/2, x/2, 0⟩, curl F = ⟨0,0,1⟩. Pada z = 4 − x² − y² di atas cakram satuan, hasil kali dengan ⟨2x,2y,1⟩ adalah 1. Jadi integralnya ∬_D 1 dA = ∫₀²π∫₀¹ r dr dθ = π.</p>
<p><strong>Latihan mandiri:</strong> Pada z = 2 − x² − y² di atas x² + y² ≤ 1, berorientasi ke atas, hitung integral Stokes untuk G = ⟨0,0,x⟩.</p>
<p><strong>Jawaban:</strong> curl G = ⟨0,−1,0⟩ dan normal ⟨2x,2y,1⟩, sehingga integrannya −2y. Integral y pada cakram simetris terhadap sumbu x bernilai 0.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai proyeksi berupa cakram berpusat di titik asal. Batas tak simetris mungkin memerlukan batas integral berbeda.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan orientasi dan unsur luas Subbab A dan B dengan koordinat kutub. Rujukan: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai faktor luas sekaligus normal satuan tanpa menyesuaikan rumus. Bentuk grafik memasangkan normal tak ternormalisasi dengan dA.</p>
</details>

<details>
<summary><h3>D. Pemeriksaan hasil melalui luas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kewajaran integral menggunakan batas dari besar curl dan luas permukaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas dari besar curl</li><li>Peran luas permukaan</li><li>Pemeriksaan tanda dan besaran</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika |∇×F| ≤ M pada S, maka |∬_S (∇×F)·n dS| ≤ M Area(S). Batas ini untuk pemeriksaan, bukan pengganti evaluasi tepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>|∬_S (∇×F)·n dS| ≤ (maksimum_S |∇×F|) Area(S).</p>
<ol><li>Tentukan batas atas M untuk besar curl pada S.</li><li>Hitung atau batasi luas S.</li><li>Kalikan M dengan batas luas dan bandingkan dengan nilai mutlak integral.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika |curl F| = 2 pada bidang datar seluas 3, maka |∬_S (curl F)·n dS| ≤ 2 × 3 = 6. Nilai 4 mungkin benar, tetapi 7 tidak mungkin.</p>
<p><strong>Latihan mandiri:</strong> Luas permukaan 2 dan |curl F| ≤ 3. Apakah integral −5 memenuhi batas?</p>
<p><strong>Jawaban:</strong> Batas mutlak 3 × 2 = 6. Karena |−5| = 5 ≤ 6, nilai −5 memenuhi batas, tetapi belum terbukti tepat.</p>
<h4>Batas Cakupan</h4>
<p>Hanya batas atas kasar dibahas, bukan estimasi galat relatif atau penentuan integral dari batas.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan luas Subbab B dan prinsip nilai mutlak hasil kali titik. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Bandingkan nilai mutlak integral dengan batas; batas berlaku untuk besar integral, bukan tandanya.</p>
</details>

<details>
<summary><h3>E. Kasus batas: permukaan grafik yang tidak dapat diproyeksikan tunggal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali permukaan yang bukan satu grafik terhadap xy dan membaginya menjadi bagian yang dapat dihitung.</p>
<h4>Poin bahasan</h4>
<ul><li>Proyeksi tidak satu-ke-satu</li><li>Pemecahan menjadi beberapa bagian</li><li>Penjumlahan integral dengan orientasi konsisten</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika satu titik (x,y) memiliki lebih dari satu nilai z, permukaan bukan satu grafik z = g(x,y). Bagi menjadi bagian yang masing-masing berupa grafik. Integral seluruh permukaan ialah jumlah integral tiap bagian dengan orientasi yang cocok pada sambungan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika S = S₁ ∪ S₂ dengan orientasi konsisten, ∬_S (∇×F)·n dS = ∬_{S₁} (∇×F)·n₁ dS + ∬_{S₂} (∇×F)·n₂ dS.</p>
<ol><li>Periksa apakah tiap titik proyeksi xy menentukan satu titik permukaan.</li><li>Jika tidak, pilih pemisah agar tiap bagian menjadi grafik.</li><li>Tetapkan orientasi yang serasi, hitung integral tiap bagian, lalu jumlahkan.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Bola satuan penuh bukan satu grafik z terhadap (x,y), sebab titik dalam cakram umumnya memiliki dua nilai z. Bagi menjadi belahan atas dan bawah. Untuk F = ⟨−y/2, x/2, 0⟩, curl F = ⟨0,0,1⟩. Fluks belahan atas dengan orientasi ke atas ialah luas proyeksi cakram, π. Dengan orientasi keluar, fluks belahan bawah ialah −π. Fluks bola tertutup berjumlah 0.</p>
<p><strong>Latihan mandiri:</strong> Bagi selimut silinder x² + y² = 1, 0 ≤ z ≤ 2, menjadi bagian yang dapat dinyatakan sebagai grafik terhadap bidang xz atau yz.</p>
<p><strong>Jawaban:</strong> Bagi selimut pada x = 0 menjadi dua setengah silinder. Pisahkan lagi pada y = 0 jika diperlukan agar y = ±√(1 − x²) menjadi grafik tunggal terhadap (x,z). Hasilnya empat bagian grafik.</p>
<h4>Batas Cakupan</h4>
<p>Dibahas pemecahan dasar dan penjumlahan integral, bukan jumlah minimum bagian untuk permukaan umum.</p>
<h4>Keterkaitan</h4>
<p>Memperluas rumus grafik Subbab A sampai D dengan sifat aditif integral permukaan. Rujukan: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menjumlahkan integral bagian tanpa memeriksa orientasi; normal yang tidak konsisten dapat mengubah tanda.</p>
</details>

<details>
<summary><h3>F. Contoh permukaan bidang miring dengan normal tetap</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi integral Stokes pada bidang miring dengan normal tetap dan proyeksi segitiga.</p>
<h4>Poin bahasan</h4>
<ul><li>Normal bidang konstan</li><li>Integral curl pada proyeksi</li><li>Pengaruh orientasi terhadap tanda</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bidang z = 4 − 2x − y memiliki turunan parsial konstan, sehingga normal grafik ke atas ialah ⟨2,1,1⟩. Hasil kali curl dengan normal ini dihitung langsung pada proyeksi tanpa menormalkan normal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk f(x,y) = 4 − 2x − y, normal ke atas ⟨−f_x,−f_y,1⟩ = ⟨2,1,1⟩. Ambil F = ⟨−y, x, 0⟩, sehingga curl F = ⟨0,0,2⟩.</p>
<ol><li>Tentukan proyeksi bidang dan orientasi.</li><li>Hitung curl F dan hasil kali titiknya dengan normal grafik.</li><li>Integralkan pada proyeksi; ubah tanda jika orientasi berlawanan.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Bagian bidang z = 4 − 2x − y di atas D = {(x,y): x ≥ 0, y ≥ 0, x + y ≤ 1}, berorientasi ke atas. Hasil kali curl F dengan ⟨2,1,1⟩ ialah 2. Maka integralnya ∬_D 2 dA = 2 × ½ = 1.</p>
<p><strong>Latihan mandiri:</strong> Pada z = 3 − x − 2y di atas 0 ≤ x ≤ 2, 0 ≤ y ≤ 1, berorientasi ke atas, hitung integral untuk H = ⟨0,−z,0⟩.</p>
<p><strong>Jawaban:</strong> curl H = ⟨1,0,0⟩. Normal grafik ke atas ialah ⟨1,2,1⟩, hasil kali titiknya 1. Luas proyeksi persegi panjang 2, jadi integralnya 2.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai proyeksi persegi panjang atau segitiga sederhana. Batas melengkung mungkin memerlukan koordinat atau batas integral berbeda.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan normal Subbab A dan unsur luas Subbab B pada bidang miring. Rujukan: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai normal satuan ⟨2,1,1⟩/√6 tanpa menyesuaikan faktor luas. Menggabungkannya dengan faktor yang sudah memuat panjang normal dapat menghasilkan faktor salah.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Evaluasi pada Permukaan Parametrik</h2></summary>
<p><strong>Batas bab:</strong> Permukaan dinyatakan dengan dua parameter, tanpa parameterisasi tiga peubah. Fokus pada persiapan dan evaluasi integral permukaan untuk Teorema Stokes.</p>
<p><strong>Catatan:</strong> Bab ini membahas unsur luas, normal, dan orientasi permukaan parametrik. Teorema Stokes menghubungkan integral garis medan pada batas berorientasi dengan integral permukaan curl medan.</p>

<details>
<summary><h3>A. Parameterisasi dan vektor normal dari turunan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan vektor singgung, normal, dan orientasi yang sesuai dari suatu parameterisasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Turunan parameter sebagai vektor singgung</li><li>Hasil kali silang sebagai normal berorientasi</li><li>Bidang miring dan permukaan lengkung</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk permukaan \(\mathbf r(u,v)=(x(u,v),y(u,v),z(u,v))\), vektor \(\mathbf r_u\) dan \(\mathbf r_v\) menyinggung permukaan. Vektor \(\mathbf r_u\times\mathbf r_v\) tegak lurus keduanya dan arahnya ditentukan urutan parameter. Normal satuan diperoleh dengan membaginya dengan panjangnya, jika hasil kali silang tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Elemen normal berorientasi ialah \(\mathbf r_u\times\mathbf r_v\). Untuk \(\mathbf r(u,v)=(u,v,u+2v)\), diperoleh \(\mathbf r_u=(1,0,1)\), \(\mathbf r_v=(0,1,2)\), dan \(\mathbf r_u\times\mathbf r_v=(-1,-2,1)\).</p>
<ol><li>Turunkan \(\mathbf r(u,v)\) terhadap tiap parameter untuk memperoleh \(\mathbf r_u\) dan \(\mathbf r_v\).</li><li>Hitung \(\mathbf r_u\times\mathbf r_v\) dan pastikan panjangnya tidak nol pada daerah yang digunakan.</li><li>Periksa arah terhadap orientasi yang diminta; jika berlawanan, gunakan \(\mathbf r_v\times\mathbf r_u\).</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk bidang \(\mathbf r(u,v)=(u,v,u+2v)\), normal berorientasi adalah \((-1,-2,1)\), dengan panjang \(\sqrt{6}\). Normal satuannya \((-1,-2,1)/\sqrt{6}\); arahnya sesuai jika komponen \(z\) harus positif.</p>
<p><strong>Latihan mandiri:</strong> Tentukan normal berorientasi untuk \(\mathbf r(u,v)=(u,v,uv)\) pada \((u,v)=(2,1)\).</p>
<p><strong>Jawaban:</strong> \(\mathbf r_u=(1,0,v)\), \(\mathbf r_v=(0,1,u)\). Pada titik tersebut, \(\mathbf r_u\times\mathbf r_v=(-1,-2,1)\).</p>
<h4>Batas Cakupan</h4>
<p>Parameterisasi dianggap cukup mulus dan hasil kali silang tidak nol. Titik dengan hasil kali silang nol memerlukan pemeriksaan tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan turunan parsial dan hasil kali silang. Dalam Teorema Stokes, normal berorientasi menentukan tanda integral permukaan dan harus cocok dengan orientasi batas. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu vektor turunan sebagai normal, atau membalik urutan hasil kali silang tanpa memperhatikan perubahan arah.</p>
</details>

<details>
<summary><h3>B. Unsur luas permukaan parametrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung unsur luas dan menyusun integral permukaan pada daerah parameter yang tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Panjang hasil kali silang sebagai faktor luas</li><li>Daerah parameter dan batas integrasi</li><li>Perbedaan integral skalar dan fluks</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk \(\mathbf r(u,v)\), unsur luas skalar ialah \(dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv\). Faktor ini mengubah luas pada bidang parameter menjadi luas permukaan. Fluks medan \(\mathbf F\) menggunakan bentuk berorientasi \(\mathbf F(\mathbf r(u,v))\cdot(\mathbf r_u\times\mathbf r_v)\,du\,dv\); arahnya memengaruhi tanda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Parameterisasi tabung tegak berjari-jari \(a\) ialah \(\mathbf r(\theta,z)=(a\cos\theta,a\sin\theta,z)\). Hasil kali silangnya \((a\cos\theta,a\sin\theta,0)\) memiliki panjang \(a\), sehingga \(dS=a\,d\theta\,dz\).</p>
<ol><li>Tentukan daerah parameter \(D\) yang memetakan bagian permukaan.</li><li>Hitung \(\mathbf r_u\times\mathbf r_v\) dan panjangnya untuk memperoleh faktor luas.</li><li>Untuk integral skalar gunakan \(\iint_D f(\mathbf r)\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv\); untuk fluks gunakan hasil kali titik dengan normal berorientasi.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Selimut tabung berjari-jari \(2\), dengan \(0\leq\theta\leq2\pi\) dan \(0\leq z\leq3\), memiliki luas \(\int_0^3\int_0^{2\pi}2\,d\theta\,dz=12\pi\).</p>
<p><strong>Latihan mandiri:</strong> Untuk \(\mathbf r(u,v)=(u,v,u+v)\), \(0\leq u,v\leq1\), hitung luasnya.</p>
<p><strong>Jawaban:</strong> \(\mathbf r_u\times\mathbf r_v=(-1,-1,1)\), dengan panjang \(\sqrt3\). Luasnya \(\int_0^1\int_0^1\sqrt3\,dv\,du=\sqrt3\).</p>
<h4>Batas Cakupan</h4>
<p>Parameterisasi diasumsikan menutupi permukaan tanpa penghitungan berulang, kecuali pengulangan diperhitungkan. Lipatan dan singularitas tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Unsur luas membedakan integral skalar dari fluks; Teorema Stokes memakai unsur normal berorientasi. Sumber: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan panjang hasil kali silang pada fluks sehingga arah hilang, atau mengabaikan faktor luas pada integral skalar.</p>
</details>

<details>
<summary><h3>C. Contoh bola dan tabung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan parameterisasi bola dan tabung untuk memperoleh unsur normal dan menghitung integral permukaan sederhana.</p>
<h4>Poin bahasan</h4>
<ul><li>Parameterisasi bola dengan sudut kutub dan azimut</li><li>Normal radial pada bola dan selimut tabung</li><li>Fluks yang dapat diperiksa langsung</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bola berjari-jari \(R\) dapat ditulis \(\mathbf r(\phi,\theta)=(R\sin\phi\cos\theta,R\sin\phi\sin\theta,R\cos\phi)\), dengan \(0\leq\phi\leq\pi\) dan \(0\leq\theta\leq2\pi\). Untuk orientasi ke luar, normal searah radial dan unsur luasnya \(R^2\sin\phi\,d\phi\,d\theta\). Selimut tabung memakai sudut keliling dan ketinggian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada bola berjari-jari \(R\), normal satuan ke luar adalah \(\mathbf n=\mathbf r/R\) dan \(dS=R^2\sin\phi\,d\phi\,d\theta\). Untuk \(\mathbf F=(x,y,z)\), \(\mathbf F\cdot\mathbf n=R\).</p>
<ol><li>Pilih parameterisasi dan tentukan rentang sudut atau tinggi.</li><li>Gunakan hasil kali silang untuk memperoleh unsur normal dan cocokkan arahnya dengan orientasi.</li><li>Substitusikan medan pada permukaan, lalu integralkan hasil kali titik pada daerah parameter.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk hemisfer atas berjari-jari \(2\) dan \(\mathbf F=(x,y,z)\), fluks ke luar ialah \(\int_0^{2\pi}\int_0^{\pi/2}2\cdot4\sin\phi\,d\phi\,d\theta=16\pi\).</p>
<p><strong>Latihan mandiri:</strong> Hitung fluks \(\mathbf F=(0,0,1)\) ke luar melalui selimut tabung \(x^2+y^2=1\), \(0\leq z\leq2\).</p>
<p><strong>Jawaban:</strong> Normal selimut tabung mendatar, yaitu \((\cos\theta,\sin\theta,0)\), sehingga \(\mathbf F\cdot\mathbf n=0\). Fluksnya \(0\).</p>
<h4>Batas Cakupan</h4>
<p>Parameterisasi bola degenerat di kutub, tetapi kutub memiliki luas nol. Contoh tabung hanya mencakup selimut, bukan tutupnya.</p>
<h4>Keterkaitan</h4>
<p>Parameterisasi baku membantu memilih permukaan yang sesuai; jika syaratnya terpenuhi, Teorema Stokes memberi cara alternatif melalui kurva batas. Sumber: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Menukar sudut kutub dengan azimut, memakai rentang sudut yang salah, atau memberi normal vertikal pada selimut tabung.</p>
</details>

<details>
<summary><h3>D. Pemilihan parameterisasi yang meringankan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih parameterisasi yang menyederhanakan batas, turunan, dan integran tanpa mengubah permukaan atau orientasi yang diminta.</p>
<h4>Poin bahasan</h4>
<ul><li>Parameterisasi linear untuk bidang</li><li>Koordinat polar untuk cakram</li><li>Permukaan pembatas untuk Teorema Stokes</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameterisasi disesuaikan dengan bentuk permukaan dan daerahnya. Dua arah tetap menyederhanakan bidang; koordinat polar menyederhanakan cakram. Dalam Teorema Stokes, permukaan lain dapat dipakai jika batas berorientasinya sama dan medan cukup mulus pada permukaan terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bidang melalui \(\mathbf p\) dengan arah \(\mathbf a,\mathbf b\) dapat ditulis \(\mathbf r(u,v)=\mathbf p+u\mathbf a+v\mathbf b\), dengan normal \(\mathbf a\times\mathbf b\). Cakram berjari-jari \(R\) dapat ditulis \(\mathbf r(r,\theta)=(r\cos\theta,r\sin\theta,0)\), dengan \(dS=r\,dr\,d\theta\).</p>
<ol><li>Kenali bentuk permukaan dan batasnya, lalu pilih parameter linear, polar, atau parameterisasi baku.</li><li>Hitung turunan dan unsur normal untuk memeriksa rumus serta orientasi.</li><li>Pilih bentuk dengan integran dan batas paling sederhana tanpa mengubah syarat soal.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk cakram \(x^2+y^2\leq4\) pada \(z=0\), parameterisasi polar memberi normal ke atas \((0,0,r)\,dr\,d\theta\). Fluks \(\mathbf F=(0,0,x^2+y^2)\) ialah \(\int_0^{2\pi}\int_0^2 r^2r\,dr\,d\theta=8\pi\).</p>
<p><strong>Latihan mandiri:</strong> Gunakan parameterisasi paling sederhana untuk menghitung luas bidang \(z=2x-y\), dengan \(0\leq x\leq1\) dan \(0\leq y\leq1\).</p>
<p><strong>Jawaban:</strong> Ambil \(\mathbf r(x,y)=(x,y,2x-y)\). Hasil kali silang \(\mathbf r_x\times\mathbf r_y=(-2,1,1)\), dengan panjang \(\sqrt6\), sehingga luasnya \(\sqrt6\).</p>
<h4>Batas Cakupan</h4>
<p>Parameterisasi tidak menghapus syarat kelicinan medan atau kecocokan orientasi. Penggantian permukaan dalam Teorema Stokes harus mempertahankan kurva batas dan orientasinya serta menghindari singularitas medan.</p>
<h4>Keterkaitan</h4>
<p>Parameterisasi adalah strategi perhitungan. Permukaan yang lebih mudah dapat mengurangi perhitungan Stokes jika memenuhi syarat teorema. Sumber: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Memilih koordinat sudut untuk bidang yang lebih mudah ditulis linear, atau mengganti permukaan tanpa memeriksa batas dan orientasi.</p>
</details>

<details>
<summary><h3>E. Kasus batas: parameterisasi yang membalik orientasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali pembalikan orientasi, menyesuaikan normal, dan mencocokkan orientasi batas dengan Teorema Stokes.</p>
<h4>Poin bahasan</h4>
<ul><li>Pengaruh urutan parameter terhadap normal</li><li>Perubahan tanda fluks</li><li>Aturan tangan kanan untuk batas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Menukar urutan parameter memberi \(\mathbf r_v\times\mathbf r_u=-(\mathbf r_u\times\mathbf r_v)\). Fluks berorientasi berubah tanda, sedangkan luas skalar tetap. Dalam Teorema Stokes, aturan tangan kanan menentukan orientasi positif batas: ibu jari menunjuk normal dan lengkungan jari menunjukkan arah lintasan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada cakram satuan dengan \(\mathbf r(u,v)=(u,v,0)\), normalnya \(\mathbf r_u\times\mathbf r_v=(0,0,1)\). Urutan terbalik, \(\mathbf r(u,v)=(v,u,0)\), memberi normal \((0,0,-1)\). Untuk \(\mathbf F=(-y/2,x/2,0)\), fluks curl melalui cakram ke atas adalah \(\pi\), sedangkan orientasi ke bawah memberi \(-\pi\).</p>
<ol><li>Hitung hasil kali silang sesuai urutan parameter yang digunakan.</li><li>Periksa arah normal terhadap syarat soal, misalnya ke atas atau ke luar, dan balik tandanya bila perlu.</li><li>Tentukan arah batas dengan aturan tangan kanan dan cocokkan dengan normal permukaan.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada cakram satuan berorientasi ke atas, \(\mathbf F=(-y/2,x/2,0)\) memberi \(\nabla\times\mathbf F=(0,0,1)\). Fluksnya \(\iint_D1\,dA=\pi\); orientasi terbalik memberi \(-\pi\).</p>
<p><strong>Latihan mandiri:</strong> Pada cakram berjari-jari \(2\), hitung fluks \(\nabla\times\mathbf F\) ke bawah jika \(\mathbf F=(-y,x,0)\).</p>
<p><strong>Jawaban:</strong> \(\nabla\times\mathbf F=(0,0,2)\). Untuk orientasi ke bawah, hasil kali titik bernilai \(-2\), sehingga fluksnya \(-2\cdot\pi(2)^2=-8\pi\).</p>
<h4>Batas Cakupan</h4>
<p>Permukaan dan medan dianggap cukup mulus, dengan orientasi batas konsisten. Jika batas memiliki beberapa komponen, tiap komponen harus diarahkan sesuai normal pilihan.</p>
<h4>Keterkaitan</h4>
<p>Orientasi menghubungkan integral permukaan dan arah lintasan dalam Teorema Stokes. Mengubah normal tanpa mengubah arah lintasan menghasilkan pasangan orientasi yang tidak cocok. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pembalikan urutan parameter hanya mengubah notasi, bukan tanda normal, atau menerapkan aturan tangan kanan sebelum menetapkan normal.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Lintasan Tertutup Planar di Ruang dengan Permukaan Datar</h2></summary>

<p><strong>Batas bab:</strong> Membahas lintasan tertutup pada satu bidang datar. Lintasan nonplanar dibahas pada Bab 7 dan Bab 8.</p>

<p><strong>Catatan:</strong> Bidang lintasan planar dapat menjadi permukaan penutup dalam Teorema Stokes. Orientasi lintasan dan normal bidang harus sesuai.</p>

  <details>
  <summary><h3>A. Mengenali lintasan planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah titik-titik lintasan terletak pada satu bidang dan memilih bidang itu sebagai permukaan penutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keseplanaran dengan persamaan bidang</li>
    <li>Menyusun bidang dari tiga titik tak segaris</li>
    <li>Contoh segitiga dalam ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan planar jika setiap titiknya terletak pada satu bidang. Tiga titik tak segaris menentukan bidang; titik lainnya diuji terhadap persamaan bidang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bidang melalui A dengan normal n memenuhi n·(r−A)=0. Jika n=(a,b,c), bentuk koordinatnya ax+by+cz=d.</p>
  <ol>
    <li>Pilih tiga titik tak segaris dan bentuk dua vektor arah u serta v dari titik pertama.</li>
    <li>Hitung n=u×v, lalu susun n·(r−A)=0.</li>
    <li>Substitusikan titik lintasan lainnya. Jika semuanya memenuhi persamaan, lintasan planar.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> A=(1,0,0), B=(0,1,0), dan C=(0,0,1) memberikan normal (1,1,1) dan bidang x+y+z=1; ketiga titik memenuhi persamaan. <strong>Latihan mandiri:</strong> Uji titik (0,0,0), (1,1,0), (0,1,1), dan (1,0,1). <strong>Jawaban:</strong> Tiga titik pertama menentukan bidang x−y+z=0. Titik (1,0,1) menghasilkan 2, bukan 0, sehingga keempat titik tidak planar.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji menggunakan persamaan bidang, bukan determinan. Untuk kurva, seluruh titik kurva harus diuji, bukan hanya beberapa titik tanpa alasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan vektor arah dan bidang. Pembahasan lintasan planar dalam Teorema Stokes terdapat pada Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap empat titik pasti planar karena tiga titik pertama menentukan bidang. Titik keempat tetap harus diuji.</p>

  </details>

  <details>
  <summary><h3>B. Normal bidang dan unsur luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperoleh normal bidang, memilih proyeksi, dan menyusun unsur luas permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal bidang dari hasil kali silang</li>
    <li>Unsur luas dan proyeksi</li>
    <li>Perhitungan pada bidang x+y+z=1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normal bidang tegak lurus terhadap setiap arah pada bidang. Untuk permukaan parametrik r(u,v), unsur luas skalar ialah |r<sub>u</sub>×r<sub>v</sub>| du dv, sedangkan unsur luas berorientasi ialah (r<sub>u</sub>×r<sub>v</sub>) du dv. Faktor luas proyeksi bergantung pada arah normal dan bidang koordinat pilihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bidang z=g(x,y), dS=√(1+g<sub>x</sub><sup>2</sup>+g<sub>y</sub><sup>2</sup>) dx dy. Jika ax+by+cz=d dan c≠0, faktor luas terhadap xy ialah √(a²+b²+c²)/|c|.</p>
  <ol>
    <li>Ambil dua vektor arah bebas pada bidang dan hitung hasil kali silangnya untuk memperoleh normal n.</li>
    <li>Pilih bidang koordinat yang proyeksinya tidak runtuh; tentukan faktor luas dari komponen normal yang tegak lurus bidang proyeksi.</li>
    <li>Kalikan faktor itu dengan unsur luas proyeksi dan gunakan orientasi normal yang diminta.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bidang x+y+z=1 memiliki normal (1,1,1). Karena z=1−x−y, z<sub>x</sub>=−1 dan z<sub>y</sub>=−1, sehingga dS=√3 dx dy. Faktor luas terhadap xy ialah √3. <strong>Latihan mandiri:</strong> Tentukan faktor luas bidang 2x+y+z=1 terhadap xy dan yz. <strong>Jawaban:</strong> Terhadap xy, faktornya √6/|1|=√6. Terhadap yz, faktornya √6/|2|=√6/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor luas proyeksi bukan panjang normal. Penyebutnya harus komponen normal yang tegak lurus bidang proyeksi. Normal satuan digunakan dengan unsur luas skalar; normal tidak satuan dapat digunakan bersama unsur luas berorientasi parametrik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan hasil kali silang, luas permukaan, dan proyeksi. Lihat Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan komponen normal terhadap sumbu yang bukan arah tegak lurus bidang proyeksi.</p>

  </details>

  <details>
  <summary><h3>C. Menyusun integrannya dengan curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung curl medan, memasangkannya dengan normal berorientasi, dan mengevaluasi integral pada permukaan datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik curl dan normal</li>
    <li>Integral permukaan dengan curl konstan</li>
    <li>Contoh permukaan cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk F=(P,Q,R), ∇×F=(R<sub>y</sub>−Q<sub>z</sub>, P<sub>z</sub>−R<sub>x</sub>, Q<sub>x</sub>−P<sub>y</sub>). Fluks curl melalui S ialah ∬<sub>S</sub>(∇×F)·n dS. Jika curl dan normal satuan konstan, integran per satuan luas konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika n adalah normal satuan tetap, ∬<sub>S</sub>(∇×F)·n dS=∬<sub>S</sub>((∇×F)·n) dS. Untuk curl konstan, hasilnya ((∇×F)·n) kali luas S.</p>
  <ol>
    <li>Hitung tiap komponen ∇×F dari turunan parsial medan.</li>
    <li>Tentukan orientasi permukaan dan hasil kali titik curl dengan normal satuan.</li>
    <li>Integralkan hasil kali titik terhadap luas, atau kalikan dengan luas jika integrannya konstan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk F=(0,2x,0), curl F=(0,0,2). Pada cakram x²+y²≤4 di bidang z=0 dengan normal k, integrannya 2 dan luas cakram 4π. Jadi ∬<sub>S</sub>(∇×F)·n dS=8π. <strong>Latihan mandiri:</strong> Untuk G=(0,0,3y), hitung fluks curl melalui segitiga bertitik (0,0,0), (2,0,0), (0,2,0), berorientasi normal k. <strong>Jawaban:</strong> ∇×G=(3,0,0), sehingga hasil kali titik dengan k adalah 0 dan fluksnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh memakai curl dan normal konstan. Jika curl berubah menurut posisi, hasil kali titik harus diintegralkan pada seluruh permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Ini penerapan Teorema Stokes pada permukaan berorientasi. Lihat Thomas, Weir, &amp; Hass, <em>Thomas' Calculus</em>, edisi ke-14 (2018), §16.7, serta Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan orientasi normal atau memakai normal tidak satuan bersama unsur luas skalar tanpa faktor panjangnya.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan dengan jalur garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan integral permukaan dengan jumlah integral garis sepanjang sisi lintasan tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan dua sisi Teorema Stokes</li>
    <li>Parameterisasi sisi segitiga</li>
    <li>Contoh dengan curl berubah menurut posisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Stokes menyatakan ∮<sub>∂S</sub>F·dr=∬<sub>S</sub>(∇×F)·n dS. Kaidah tangan kanan menentukan orientasi batas: ibu jari menunjuk normal dan lengkungan jari menunjukkan arah positif. Menghitung kedua sisi dapat memeriksa parameterisasi dan orientasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk segitiga r(u,v)=A+u(B−A)+v(C−A), n dS=((B−A)×(C−A)) du dv pada D={u≥0, v≥0, u+v≤1}.</p>
  <ol>
    <li>Susun parameterisasi permukaan dan tentukan hasil kali silang untuk orientasi normal.</li>
    <li>Hitung integral permukaan dengan mengintegralkan (∇×F)·(r<sub>u</sub>×r<sub>v</sub>) pada D.</li>
    <li>Hitung integral garis pada AB, BC, dan CA dengan arah sesuai, lalu bandingkan jumlahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ambil F=(0,0,x(1−2z)) pada segitiga A=(1,0,0), B=(0,1,0), C=(0,0,1), dengan batas A ke B ke C ke A. Curl F=(0,2z−1,0). Untuk r=A+u(B−A)+v(C−A), hasil kali silang (1,1,1), z=1−u−v, dan integran permukaan 1−2u−2v. Integral pada D bernilai −1/6. Integral garis pada AB, BC, dan CA berturut-turut 0, 0, dan −1/6, sehingga jumlahnya −1/6. <strong>Latihan mandiri:</strong> Untuk F=(0,0,x) dan segitiga berurutan (0,0,0), (1,0,0), (0,1,0), hitung sirkulasi batas. <strong>Jawaban:</strong> Curl F=(0,−1,0). Normal segitiga ialah k, sehingga fluks curl dan sirkulasi batas sama dengan 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan manual contoh mencakup segitiga dengan tiga sisi. Kesamaan berlaku jika medan cukup mulus pada permukaan dan lintasan serta orientasi batas konsisten dengan normal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan hubungan integral garis dan permukaan dalam Teorema Stokes. Lihat Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.8, dan Marsden &amp; Tromba, <em>Vector Calculus</em>, edisi ke-6 (2012), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan integral dengan orientasi yang tidak cocok. Membalik normal tanpa membalik arah lintasan mengubah tanda salah satu sisi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: lintasan planar pada bidang miring curam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih bidang proyeksi yang sesuai untuk permukaan miring dan menghindari faktor luas yang membesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor proyeksi dan arah normal</li>
    <li>Pilihan bidang koordinat</li>
    <li>Bidang hampir tegak terhadap bidang xy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor luas terhadap bidang koordinat bergantung pada komponen normal yang tegak lurus bidang itu. Proyeksi buruk jika komponen tersebut mendekati nol karena faktor luas membesar. Memilih bidang koordinat lain dapat menghindarinya; nilai integral permukaan tidak berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ax+by+cz=d dengan normal n=(a,b,c), faktor luas terhadap xy ialah |n|/|c| jika c≠0; terhadap yz ialah |n|/|a| jika a≠0; terhadap xz ialah |n|/|b| jika b≠0.</p>
  <ol>
    <li>Tuliskan normal bidang dan bandingkan besar komponennya.</li>
    <li>Pilih bidang koordinat dengan komponen normal tegak lurus terbesar agar faktor luas relatif kecil.</li>
    <li>Nyatakan permukaan sebagai grafik terhadap bidang pilihan dan hitung unsur luas dengan faktor yang sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bidang x+0,01y=1 memiliki normal (1,0,01,0). Proyeksi pada yz memakai komponen normal 1, sehingga faktornya √(1,0001)/1≈1,00005. Proyeksi xy tidak dapat menyatakan bidang sebagai grafik z terhadap x dan y karena bidang sejajar arah z. <strong>Latihan mandiri:</strong> Untuk bidang 0,01x+y+z=1, pilih proyeksi dengan faktor luas terkecil di antara xy, yz, dan xz. <strong>Jawaban:</strong> Normalnya (0,01,1,1), dengan panjang √2,0001. Proyeksi xy atau xz memiliki faktor √2,0001, sedangkan yz memiliki faktor √2,0001/0,01. Jadi xy dan xz sama-sama memberi faktor terkecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pilihan proyeksi secara geometris, bukan analisis galat numerik. Jika beberapa komponen normal sama besar, beberapa proyeksi dapat sama baiknya.</p>
  <h4>Keterkaitan</h4>
  <p>Pemilihan proyeksi menggunakan hubungan normal bidang, unsur luas, dan integral permukaan. Lihat Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.7, serta Marsden &amp; Tromba, <em>Vector Calculus</em>, edisi ke-6 (2012), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa komponen normal terkait saat memilih proyeksi. Komponen kecil memperbesar faktor luas; komponen nol berarti permukaan tidak dapat dinyatakan sebagai grafik terhadap bidang itu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Aplikasi Sirkulasi pada Medan Fluida Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Medan kecepatan diberikan sebagai titik tolak; penyelesaian persamaan gerak fluida tidak dibahas.</p>
<p><strong>Catatan:</strong> Teorema Stokes menghubungkan sirkulasi pada lintasan tertutup dengan komponen putaran lokal yang menembus permukaan pembatasnya.</p>

  <details>
  <summary><h3>A. Sirkulasi ruang dari putaran permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan sirkulasi batas dengan fluks curl melalui permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran lokal pada permukaan</li>
    <li>Sirkulasi sepanjang batas</li>
    <li>Medan putar tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan halus <strong>F</strong>, kurva tertutup berorientasi <em>C</em>, dan permukaan berorientasi <em>S</em> yang dibatasi <em>C</em>, berlaku ∮<sub>C</sub> <strong>F</strong> · d<strong>r</strong> = ∬<sub>S</sub> (∇ × <strong>F</strong>) · <strong>n</strong> dS, dengan orientasi kurva dan normal saling sesuai menurut aturan tangan kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema Stokes memberi ∮<sub>C</sub> <strong>F</strong> · d<strong>r</strong> = ∬<sub>S</sub> (∇ × <strong>F</strong>) · <strong>n</strong> dS; contoh dasarnya ialah <strong>F</strong> = ⟨−y, x, 0⟩ pada cakram mendatar.</p>
  <ol>
    <li>Hitung curl: ∇ × <strong>F</strong> = ⟨0, 0, 2⟩.</li>
    <li>Pilih cakram berjari-jari <em>R</em> dengan normal ke atas; luasnya π<em>R</em><sup>2</sup>.</li>
    <li>Integralkan komponen normal: sirkulasi = 2π<em>R</em><sup>2</sup>.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>R</em> = 2, sirkulasi medan ⟨−y, x, 0⟩ adalah 2π(2<sup>2</sup>) = 8π. Latihan: medan ⟨−3y, 3x, 0⟩ membatasi cakram berjari-jari 1 dengan orientasi ke atas. Jawaban: curl-nya ⟨0, 0, 6⟩, sehingga sirkulasinya 6π.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini memakai medan halus dan permukaan sederhana, tanpa membahas dinamika fluida atau singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Gagasan sirkulasi ini melanjutkan integral garis dan curl pada bab terdahulu; rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi hanya ditentukan panjang lintasan, padahal arah medan dan orientasi batas ikut menentukan nilainya.</p>

  </details>

  <details>
  <summary><h3>B. Medan dengan putaran searah sumbu tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih permukaan yang normalnya searah curl agar perhitungan sirkulasi ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl searah satu sumbu</li>
    <li>Permukaan tegak lurus sumbu tersebut</li>
    <li>Pemilihan cakram atau bidang yang sesuai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika curl sejajar sumbu tertentu, fluksnya paling mudah dihitung pada permukaan dengan normal sejajar sumbu itu; komponen curl yang tegak lurus normal tidak menyumbang hasil kali titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk <strong>F</strong> = ⟨−az, 0, ax⟩, diperoleh ∇ × <strong>F</strong> = ⟨0, −2a, 0⟩; pada cakram bidang <em>xz</em> berorientasi ke arah −<em>y</em>, fluks curl bernilai 2a kali luas.</p>
  <ol>
    <li>Hitung curl medan dan catat arah komponennya.</li>
    <li>Pilih cakram pada bidang yang normalnya sejajar curl.</li>
    <li>Kalikan komponen normal curl dengan luas cakram dan sesuaikan orientasi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil <em>a</em> = 2 dan cakram berjari-jari 3 pada bidang <em>xz</em>, dengan normal −<em>y</em>. Curl = ⟨0, −4, 0⟩, sehingga sirkulasi = 4(9π) = 36π. Latihan: untuk <em>a</em> = 1 dan jari-jari 2 dengan orientasi sama, tentukan sirkulasi. Jawaban: 2(4π) = 8π.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus yang dibahas memiliki arah curl tetap; arah curl yang berubah memerlukan integral permukaan lebih rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Pemilihan normal mengikuti definisi fluks dan orientasi Stokes; rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih normal yang tegak lurus curl lalu keliru mengharapkan fluks maksimum, padahal hasil kali titiknya justru nol.</p>

  </details>

  <details>
  <summary><h3>C. Pembacaan pusaran dan aliran translasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pusaran lokal dari translasi seragam melalui curl dan sirkulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusaran dapat menghasilkan sirkulasi tak nol</li>
    <li>Medan translasi seragam memiliki curl nol</li>
    <li>Orientasi batas menentukan tanda hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan ⟨−ay, ax, 0⟩ memiliki curl ⟨0, 0, 2a⟩, sedangkan medan konstan ⟨u, v, w⟩ memiliki curl nol; untuk batas berorientasi positif dilihat dari atas, sirkulasi medan pertama pada lingkaran berjari-jari <em>R</em> ialah 2aπ<em>R</em><sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ∮<sub>C</sub> <strong>F</strong> · d<strong>r</strong> = ∬<sub>S</sub> (∇ × <strong>F</strong>) · <strong>n</strong> dS untuk membandingkan medan berpusar dan medan translasi pada cakram satuan.</p>
  <ol>
    <li>Hitung curl; medan ⟨−2y, 2x, 0⟩ memiliki curl ⟨0, 0, 4⟩.</li>
    <li>Gunakan cakram satuan dengan normal ⟨0, 0, 1⟩ dan luas π.</li>
    <li>Integralkan: sirkulasi medan berpusar 4π, sedangkan medan konstan bernilai 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran berjari-jari 2, medan ⟨−y, x, 0⟩ memberi 2π(4) = 8π; medan ⟨3, −1, 5⟩ memberi 0. Latihan: hitung sirkulasi ⟨−3y, 3x, 0⟩ pada lingkaran berjari-jari 2 berorientasi positif. Jawaban: 2(3)π(2<sup>2</sup>) = 24π.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini hanya menyimpulkan perilaku dari curl pada contoh yang diberikan, bukan mengklasifikasikan seluruh aliran fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Interpretasi curl sebagai ukuran putaran lokal melengkapi teorema Stokes; rujukan: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lintasan yang tampak melengkung pasti memiliki sirkulasi tak nol tanpa memeriksa medan dan orientasinya.</p>

  </details>

  <details>
  <summary><h3>D. Sirkulasi pada lintasan di bidang miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai bidang miring sebagai permukaan pembatas dan menghitung faktor proyeksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang miring sebagai permukaan penutup</li>
    <li>Normal berarah dan luas proyeksi</li>
    <li>Segitiga ruang sebagai batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bidang parametrik, elemen luas berarah ialah hasil kali silang dua vektor singgung; komponen normalnya menentukan fluks curl dan tanda sirkulasi batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil segitiga dengan titik (1, 0, 0), (0, 1, 0), dan (0, 0, 1), serta medan <strong>F</strong> = ⟨−y, x, 0⟩; curl-nya ⟨0, 0, 2⟩ dan luas proyeksi segitiga pada bidang <em>xy</em> adalah 1/2.</p>
  <ol>
    <li>Tentukan vektor sisi dari titik pertama: ⟨−1, 1, 0⟩ dan ⟨−1, 0, 1⟩.</li>
    <li>Hitung hasil kali silang berorientasi: ⟨1, 1, 1⟩, dengan komponen <em>z</em> sebesar 1.</li>
    <li>Fluks curl pada segitiga = ⟨0, 0, 2⟩ · (⟨1, 1, 1⟩/2) = 1.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas segitiga di atas berorientasi sesuai normal ⟨1, 1, 1⟩ memiliki sirkulasi 1. Latihan: untuk medan ⟨−2y, 2x, 0⟩ pada segitiga yang sama dan orientasi sama, tentukan sirkulasi. Jawaban: curl ⟨0, 0, 4⟩ dikali luas proyeksi 1/2 menghasilkan 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh dibatasi pada lintasan planar; lintasan ruang umum dapat memakai permukaan pembatas lain yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Faktor proyeksi muncul dari elemen luas berarah dalam integral permukaan; rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti luas miring dengan luas proyeksi tanpa mempertahankan komponen normal curl yang sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: sirkulasi nol pada aliran berputar ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sirkulasi nol ketika curl tegak lurus normal permukaan yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran lokal dan arah normal</li>
    <li>Hasil kali titik nol</li>
    <li>Perbedaan hasil pada permukaan lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi bernilai nol pada suatu permukaan apabila fluks curl-nya nol, termasuk saat curl selalu tegak lurus normal; hal ini tidak membuktikan curl nol di ruang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk <strong>F</strong> = ⟨−y, x, 0⟩, curl = ⟨0, 0, 2⟩; pada bidang vertikal <em>xz</em> dengan normal ⟨0, 1, 0⟩, hasil kali titik curl dan normal adalah nol.</p>
  <ol>
    <li>Hitung curl medan: ∇ × <strong>F</strong> = ⟨0, 0, 2⟩.</li>
    <li>Pilih cakram berjari-jari 2 pada bidang <em>xz</em> dengan normal ⟨0, 1, 0⟩.</li>
    <li>Karena curl · normal = 0 di setiap titik, fluks dan sirkulasi batasnya sama dengan 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram berjari-jari 2 pada bidang <em>xz</em> untuk medan ⟨−y, x, 0⟩ menghasilkan sirkulasi 0. Latihan: pada cakram satuan di bidang <em>xy</em> dengan normal ke atas, hitung sirkulasi medan yang sama. Jawaban: curl · normal = 2, luas = π, sehingga sirkulasi 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesimpulan nol berlaku untuk permukaan dan orientasi yang dinyatakan, bukan untuk semua lintasan yang mungkin.</p>
  <h4>Keterkaitan</h4>
  <p>Peran normal dalam fluks menjelaskan mengapa satu permukaan dapat memberi hasil nol sementara permukaan lain tidak; rujukan: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan tidak berputar hanya karena sirkulasi pada satu permukaan bernilai nol.</p>

  </details>

</details><details>
<summary><h2>Bab 11: Hasil Sama pada Berbagai Permukaan Penutup</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak membuktikan hasil dengan teorema Gauss; hubungan tersebut cukup disebut sebagai akibat teorema itu.</p>
<p><strong>Catatan:</strong> Untuk medan yang cukup halus, teorema Stokes menyatakan bahwa integral garis pada batas berorientasi sama dengan integral curl di setiap permukaan berorientasi yang dibatasi kurva itu.</p>

  <details>
  <summary><h3>A. Dua permukaan dengan batas sama</h3></summary>

  <p><strong>Brief 1:</strong> Bandingkan integral curl pada dua permukaan berorientasi dengan batas yang sama.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan membandingkan integral curl pada dua permukaan yang memiliki batas serta orientasi konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakram datar dan setengah bola</li>
    <li>Kesamaan integral curl</li>
    <li>Medan dengan curl konstan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika permukaan berorientasi S₁ dan S₂ memiliki batas berorientasi sama C, serta medan F cukup halus pada keduanya, maka ∫S₁(curl F)·n dS = ∫S₂(curl F)·n dS = ∮C F·dr.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk F = ⟨−y, x, 0⟩, curl F = ⟨0, 0, 2⟩ dan batasnya lingkaran satuan berorientasi berlawanan arah jarum jam dari atas.</p>
  <ol>
    <li>Hitung curl F dan pastikan medan halus pada kedua permukaan.</li>
    <li>Pada cakram z = 0, n = k, sehingga integralnya 2π.</li>
    <li>Pada setengah bola atas, gunakan n_z dS = dA; proyeksinya cakram satuan, sehingga hasilnya 2π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨−2y, 2x, 0⟩, curl F = ⟨0, 0, 4⟩; pada cakram satuan hasilnya 4π. Pada setengah bola atas, proyeksi ke cakram satuan memberi hasil yang sama, 4π. Latihan mandiri: hitung kedua integral untuk F = ⟨−3y, 3x, 0⟩ dan batas lingkaran satuan. Jawaban: kedua hasil 6π.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesamaan ini mensyaratkan medan halus pada permukaan yang digunakan dan orientasi batas yang cocok.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai konsep orientasi permukaan dan teorema Stokes. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, ed. 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integral berbeda hanya karena parameterisasi atau bentuk kedua permukaan berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Selisih dua permukaan sebagai permukaan tertutup</h3></summary>

  <p><strong>Brief 2:</strong> Tafsirkan selisih permukaan sebagai permukaan tertutup dengan orientasi yang berlawanan pada sisi pengganti.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun selisih dua permukaan dan menjelaskan kapan integral pada permukaan tertutup bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi permukaan pengganti</li>
    <li>Integral nol bila curl nol di daerah terkait</li>
    <li>Cakram dan permukaan miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S₁ dan S₂ dengan batas berorientasi sama, permukaan tertutup terbentuk dari S₁ dikurangi S₂, yaitu ∂V = S₁ ∪ (−S₂); teorema Gauss memberi ∫∂V(curl F)·n dS = ∫V div(curl F) dV = 0 bila F cukup halus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil F = ⟨−y, x, 0⟩ dan bandingkan cakram z = 0 dengan bidang miring z = 1 − x − y di atas cakram D: x² + y² ≤ 1.</p>
  <ol>
    <li>Pastikan kedua permukaan berbatas lingkaran satuan dan orientasi tepinya cocok.</li>
    <li>Hitung curl F = ⟨0, 0, 2⟩; pada bidang miring, n dS = ⟨1, 1, 1⟩ dA untuk orientasi ke atas.</li>
    <li>Integralkan komponen tegak: kedua fluks menjadi 2∬D 1 dA = 2π; selisihnya nol.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨y, z, x⟩, curl F = ⟨−1, −1, −1⟩. Pada permukaan tertutup berbatas bidang atas z = 1 dan cakram bawah z = 0 berjari-jari 2, fluks total nol karena div(curl F) = 0; fluks bidang atas −4π dan cakram bawah 4π. Latihan mandiri: jika fluks sisi atas suatu permukaan tertutup adalah 5, berapa fluks gabungan sisi lainnya untuk curl F? Jawaban: −5.</p>
  <h4>Batas Cakupan</h4>
  <p>Argumen permukaan tertutup memerlukan medan cukup halus pada seluruh daerah yang ditutup dan tidak mencakup singularitas di dalamnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan teorema Stokes dengan teorema Gauss tanpa mengulang pembuktiannya. Sumber: Strang &amp; Herman (2016), <em>Calculus Volume 3</em> (OpenStax), §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan integral kedua permukaan tanpa membalik orientasi pada salah satunya.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan permukaan untuk memeriksa hasil</h3></summary>

  <p><strong>Brief 3:</strong> Gunakan permukaan pengganti yang lebih sederhana untuk memeriksa integral pada permukaan lengkung.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih permukaan pengganti dengan batas dan orientasi sama untuk memeriksa perhitungan integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan pengganti yang mudah dihitung</li>
    <li>Pemeriksaan hasil permukaan lengkung</li>
    <li>Orientasi normal dan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kedua permukaan memenuhi syarat Stokes dan memiliki batas berorientasi sama, nilai integral curl sama; permukaan datar sering lebih mudah karena normalnya konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil F = ⟨0, −z, y⟩, sehingga curl F = ⟨2, 0, 0⟩; batas kerucut x² + y² = 1, z = √(x² + y²) cocok dengan tepi cakram z = 0.</p>
  <ol>
    <li>Tentukan batas kurva dan pilih orientasi ke atas pada cakram pengganti.</li>
    <li>Hitung integral pada cakram: n = k dan (curl F)·k = 0.</li>
    <li>Dengan teorema Stokes, integral curl pada kerucut berorientasi sesuai juga bernilai 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨0, 0, x⟩, curl F = ⟨0, −1, 0⟩. Pada cakram satuan z = 0, fluks curl nol; karena batas kerucut z = √(x² + y²) sama, integral pada kerucut juga nol. Latihan mandiri: hitung integral curl F untuk F = ⟨0, 0, 2x⟩ pada kerucut dengan batas lingkaran satuan, orientasi ke atas. Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Permukaan pengganti hanya sah jika batas, orientasi, dan kehalusan medan memenuhi syarat teorema Stokes.</p>
  <h4>Keterkaitan</h4>
  <p>Pemilihan permukaan memudahkan penerapan teorema Stokes dan pemeriksaan parameterisasi. Sumber: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, ed. 14, §16.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan pengganti yang batasnya berbeda atau normalnya berlawanan tanpa mengubah tanda hasil.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakbergantungan permukaan dan medan konservatif</h3></summary>

  <p><strong>Brief 4:</strong> Bedakan syarat curl nol pada medan konservatif dari kesamaan integral pada permukaan yang berbatas sama.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan medan konservatif, curl nol, dan integral permukaan tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan gradien dan curl nol</li>
    <li>Integral pada permukaan tertutup</li>
    <li>Ketidakbergantungan permukaan yang lebih umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika F = ∇φ, maka curl F = 0; akibatnya integral curl pada setiap permukaan yang sesuai bernilai nol, sedangkan kesamaan pada permukaan berbatas sama berlaku pula untuk medan lain yang memenuhi syarat kehalusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk φ = x² + y² + z², F = ∇φ = ⟨2x, 2y, 2z⟩ dan curl F = ⟨0, 0, 0⟩.</p>
  <ol>
    <li>Periksa bahwa F merupakan gradien fungsi potensial φ.</li>
    <li>Hitung curl F; seluruh komponennya nol.</li>
    <li>Simpulkan ∫S(curl F)·n dS = 0 untuk permukaan berorientasi yang memenuhi syarat.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨2x, 2y, 2z⟩, curl F = 0, sehingga integralnya pada bagian bola x² + y² + z² = 4 di atas bidang z = 0 adalah 0. Latihan mandiri: periksa F = ⟨yz, xz, xy⟩ dan tentukan integral curl-nya pada permukaan tertutup bola satuan. Jawaban: curl F = ⟨0, 0, 0⟩, sehingga integralnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesimpulan tentang medan curl nol sebagai gradien memerlukan syarat domain yang sesuai dan tidak dibahas untuk domain berlubang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membedakan sifat medan konservatif dari teorema kesamaan permukaan. Sumber: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, ed. 6, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesamaan integral pada permukaan berbatas sama hanya berlaku untuk medan konservatif.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan yang memotong singularitas</h3></summary>

  <p><strong>Brief 5:</strong> Periksa singularitas sebelum memakai kesimpulan tentang kesamaan hasil permukaan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali titik singular dan membatasi penggunaan teorema Stokes pada permukaan yang menghindarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan tidak terdefinisi di sumbu</li>
    <li>Syarat kehalusan pada permukaan</li>
    <li>Perbandingan dengan permukaan yang menghindari singularitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan F = ⟨−y, x, 0⟩/(x² + y²) tidak terdefinisi pada sumbu z; teorema Stokes tidak dapat diterapkan pada permukaan yang memotong sumbu itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lingkaran berjari-jari 2 di bidang z = 0, medan tersebut memiliki integral garis 2π, sedangkan curl F = 0 di luar sumbu z.</p>
  <ol>
    <li>Tandai singularitas x = y = 0 dan periksa apakah permukaan memotongnya.</li>
    <li>Pada anulus 1 ≤ r ≤ 2, curl F = 0; integral tepinya 2π − 2π = 0.</li>
    <li>Jangan gunakan cakram penuh sebagai permukaan pengganti, sebab cakram itu memuat singularitas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral garis F = ⟨−y, x, 0⟩/(x² + y²) pada lingkaran berjari-jari 2 berorientasi positif ialah ∫₀²π 1 dt = 2π. Cakram penuh tidak memenuhi syarat Stokes, sebab medan tidak terdefinisi di pusat. Latihan mandiri: hitung integral garis yang sama pada lingkaran berjari-jari 3. Jawaban: 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini tidak mengembangkan teknik penanganan domain berlubang atau singularitas; teorema hanya digunakan pada permukaan tempat medan halus.</p>
  <h4>Keterkaitan</h4>
  <p>Kasus ini menegaskan syarat kehalusan dalam teorema Stokes dan mencegah penggunaan permukaan pengganti yang tidak sah. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, ed. 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua permukaan dengan batas sama memberi hasil sama tanpa memeriksa singularitas dan orientasinya.</p>

  </details>

</details><details>
<summary><h2>Bab 12: Kesalahan Umum Penerapan Stokes</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas kekeliruan penerapan Teorema Stokes, bukan kesalahan pada Teorema Gauss yang dibahas dalam Buku 28 Bab 12.</p>

<p><strong>Catatan:</strong> Fokus bab ini ialah kecocokan batas, normal dan unsur luas, orientasi, urutan perhitungan, serta pemeriksaan silang dua integral.</p>

  <details>
  <summary><h3>A. Permukaan yang tidak membentangi lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan bahwa batas permukaan yang dipilih tepat sama dengan lintasan dalam soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecocokan batas permukaan dan lintasan</li>
    <li>Gejala akibat batas yang berbeda</li>
    <li>Pemilihan cakram pembanding yang benar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Stokes menghubungkan integral garis pada batas permukaan S dengan integral permukaan atas S yang sama; tulis batas itu sebagai ∂S dan pastikan ∂S tepat sama dengan lintasan C yang diberikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan yang harus dipenuhi ialah ∮<sub>C</sub> F·dr = ∬<sub>S</sub> (∇×F)·n dS dengan C = ∂S.</p>
  <ol>
    <li>Catat lintasan C, termasuk posisi ruangnya dan arah tempuhnya.</li>
    <li>Tentukan batas permukaan calon S dan uji apakah ∂S = C, bukan sekadar beririsan dengan C.</li>
    <li>Pilih ulang permukaan yang batasnya tepat C, lalu hitung integral dengan orientasi yang sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil F = ⟨−y/2, x/2, 0⟩ dan C lingkaran berjari-jari 1 pada z = 0, berarah berlawanan arah jarum jam dari atas. Cakram z = 1 tidak memenuhi ∂S = C. Cakram z = 0 memenuhi syarat; karena ∇×F = ⟨0,0,1⟩, integral permukaannya π, sama dengan integral garisnya. Latihan: untuk lingkaran berjari-jari 2 pada bidang z = 3, sebutkan cakram yang tepat dan nilai integral bagi medan F yang sama. Jawaban: cakram berjari-jari 2 pada z = 3; integralnya 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Permukaan dengan batas yang hanya beririsan sebagian dengan lintasan tidak dibahas sebagai satu bidang integral; pecahannya perlu dianalisis tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini berkaitan dengan pembatasan permukaan dan orientasi integral garis. Rujukan: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan permukaan yang batasnya hanya beririsan dengan lintasan, lalu menerapkan Teorema Stokes seolah-olah batas keduanya sama.</p>

  </details>

  <details>
  <summary><h3>B. Normal yang tidak ternormalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan normal satuan dari vektor normal yang masih memuat faktor luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal satuan dan elemen luas vektor</li>
    <li>Faktor skala yang mengubah hasil</li>
    <li>Pemeriksaan bidang dengan normal tak satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bentuk ∬<sub>S</sub> G·n dS, n ialah normal satuan; jika memakai normal tak satuan, faktor luas parametrik harus disertakan, misalnya r<sub>u</sub>×r<sub>v</sub> du dv.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk vektor normal bukan nol N, normal satuannya ialah n = N/‖N‖, sedangkan elemen luas vektornya ialah n dS.</p>
  <ol>
    <li>Tentukan apakah ekspresi yang dipakai merupakan normal satuan atau normal tak satuan.</li>
    <li>Jika integral ditulis terhadap dS, normalkan N; jika memakai parameter, sertakan panjang hasil kali silang.</li>
    <li>Periksa faktor luas dan orientasi sebelum menghitung hasil kali titik.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bidang x = 0, ambil persegi panjang 0 ≤ y ≤ 2 dan 0 ≤ z ≤ 3, berorientasi ke arah sumbu x positif, serta F = ⟨0,0,y⟩. Karena ∇×F = ⟨1,0,0⟩, normal satuannya ⟨1,0,0⟩ memberi integral 2·3 = 6. Memakai ⟨2,0,0⟩ sebagai pengganti normal satuan tanpa mengubah dS menghasilkan 12, yang salah. Latihan: untuk bidang x = 0, ukuran y = 1 dan z = 4, serta medan yang sama, tentukan fluks curl dengan orientasi +x. Jawaban: 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Normal yang panjangnya berubah pada permukaan lengkung perlu ditentukan secara lokal dan tidak dibahas sebagai satu normal konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Perbedaan normal satuan dan elemen luas vektor juga penting pada integral fluks. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan integran terhadap dS dengan normal yang panjangnya bukan satu tanpa menyesuaikan faktor luas.</p>

  </details>

  <details>
  <summary><h3>C. Arah batas yang tidak mengikuti aturan tangan kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan arah batas dengan orientasi normal menurut aturan tangan kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda integral saat arah lintasan dibalik</li>
    <li>Pemeriksaan orientasi dengan aturan tangan kanan</li>
    <li>Parameterisasi batas pada bidang datar atau miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi positif batas ∂S ditentukan oleh normal n: ibu jari tangan kanan menunjuk n, sedangkan lengkungan jari menunjukkan arah lintasan yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika C dibalik arahnya, maka ∮<sub>−C</sub> F·dr = −∮<sub>C</sub> F·dr; orientasi permukaan juga berubah dari n menjadi −n.</p>
  <ol>
    <li>Tetapkan normal permukaan yang dikehendaki dan arahkan ibu jari ke normal itu.</li>
    <li>Periksa arah lintasan menggunakan lengkungan jari; pada bidang xy dengan normal +k, arah positif berlawanan arah jarum jam dari atas.</li>
    <li>Jika arah batas terbalik, balik parameterisasinya atau ubah orientasi permukaan, tetapi jangan membalik hanya satu sisi persamaan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨−y/2, x/2, 0⟩ pada lingkaran satuan z = 0, arah berlawanan arah jarum jam memberi integral π. Parameterisasi r(t) = ⟨cos t,−sin t,0⟩, 0 ≤ t ≤ 2π, menempuh lingkaran searah jarum jam dan memberi −π. Latihan: dengan medan sama, tentukan integral pada lingkaran berjari-jari 2 yang ditempuh searah jarum jam. Jawaban: −4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini memakai orientasi tangan kanan dan tidak memperkenalkan konvensi orientasi alternatif.</p>
  <h4>Keterkaitan</h4>
  <p>Orientasi batas menjadi syarat penggunaan Teorema Stokes, bukan sekadar pilihan tanda pada perhitungan. Rujukan: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah parameterisasi batas tanpa mengubah tanda hasil atau tanpa memeriksa normal permukaan.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung curl setelah integral permukaan disusun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl sebelum menyusun integral permukaan agar integran lebih ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen curl medan vektor</li>
    <li>Normal berorientasi dan unsur luas</li>
    <li>Penyederhanaan integral melalui urutan kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk F = ⟨P,Q,R⟩, curl ialah ∇×F = ⟨R<sub>y</sub>−Q<sub>z</sub>, P<sub>z</sub>−R<sub>x</sub>, Q<sub>x</sub>−P<sub>y</sub>⟩, lalu hasilnya dipasangkan dengan normal berorientasi permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema Stokes menyatakan ∮<sub>∂S</sub> F·dr = ∬<sub>S</sub> (∇×F)·n dS.</p>
  <ol>
    <li>Hitung ∇×F dari turunan komponennya sebelum menentukan integral.</li>
    <li>Tentukan normal berorientasi dan unsur luas; untuk r(u,v), gunakan r<sub>u</sub>×r<sub>v</sub> du dv sesuai orientasi.</li>
    <li>Hitung ∬ (∇×F)·n dS, sederhanakan integran, lalu gunakan integral garis sebagai pemeriksaan bila sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bidang x = 0, persegi panjang 0 ≤ y ≤ 2, 0 ≤ z ≤ 3 berorientasi +x, gunakan F = ⟨0,0,y⟩. Curl-nya ⟨1,0,0⟩, sehingga integral permukaan ialah ∬1 dy dz = 6. Latihan: pada persegi panjang 0 ≤ y ≤ 1, 0 ≤ z ≤ 5 di bidang x = 0 dengan orientasi +x, hitung integral untuk medan yang sama. Jawaban: 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menggunakan turunan komponen secara langsung dan tidak mengandalkan identitas vektor untuk menyederhanakan curl.</p>
  <h4>Keterkaitan</h4>
  <p>Urutan curl, orientasi, dan integrasi merupakan penerapan langsung teorema pada permukaan berorientasi. Rujukan: Thomas, Weir, &amp; Hass (2018), <em>Thomas’ Calculus</em>, edisi 14, §16.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun unsur luas dan integral lebih dahulu, kemudian mencampuradukkan turunan curl dengan integran yang sudah diparameterkan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kekeliruan yang saling menutupi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kesalahan yang saling menutupi dengan memeriksa orientasi, normal, dan hasil kedua integral secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeliruan normal dan orientasi secara bersamaan</li>
    <li>Pemeriksaan silang integral garis dan permukaan</li>
    <li>Kasus ketika hasil yang cocok menyesatkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan dua hasil hitung tidak membuktikan bahwa setiap langkah benar, sebab faktor normal yang keliru dan arah batas terbalik dapat menghasilkan kesalahan tanda dan skala yang tidak saling mengungkapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan I<sub>garis</sub> = ∮<sub>∂S</sub> F·dr dengan I<sub>permukaan</sub> = ∬<sub>S</sub> (∇×F)·n dS, sambil memeriksa syarat batas dan orientasinya.</p>
  <ol>
    <li>Hitung integral garis menggunakan parameterisasi yang arah tempuhnya dinyatakan jelas.</li>
    <li>Hitung integral permukaan dengan curl yang benar, normal satuan atau elemen luas vektor yang benar, serta orientasi yang cocok.</li>
    <li>Bandingkan hasil, lalu audit faktor luas, tanda, batas, dan daerah integrasi secara terpisah; jangan memakai kecocokan sebagai satu-satunya bukti.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil cakram satuan z = 0 dan F = ⟨−y/2, x/2, 0⟩. Dengan normal +k dan batas positif, kedua integral bernilai π. Jika batas dibalik, integral garis menjadi −π; jika pada saat yang sama dipakai normal vektor −2k tanpa menyesuaikan unsur luas, integral permukaan menjadi −2π. Kedua langkah keliru itu tidak saling menutupi dalam contoh ini, sehingga selisih hasil menandai masalah. Latihan: untuk cakram berjari-jari 2, medan dan orientasi yang benar sama, tentukan nilai integral garis dan integral permukaan. Jawaban: keduanya 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dilakukan secara analitis dan tidak mencakup pemeriksaan otomatis atau metode numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Pemeriksaan silang merangkum syarat batas, orientasi, dan normal yang digunakan dalam bab ini. Rujukan: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang cocok tanpa memastikan bahwa kedua jalur memakai batas, orientasi, normal, dan faktor luas yang sah.</p>

  </details>

</details><details>
<summary><h2>Bab 13: Latihan Terpadu Teorema Stokes</h2></summary>

<p><strong>Batas bab:</strong> Latihan permukaan tertutup tidak dibahas karena tersedia pada Buku 28 Bab 11.</p>
<p><strong>Catatan:</strong> Bab ini memadukan perhitungan curl, orientasi, parameterisasi permukaan, dan integral garis.</p>

  <details>
  <summary><h3>A. Latihan permukaan datar sederhana</h3></summary>

  <p><strong>Brief:</strong> Hitung fluks curl pada cakram dan verifikasi hasilnya melalui sirkulasi batas.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fluks curl pada cakram berorientasi ke atas dan mencocokkannya dengan integral garis pada batas.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Curl medan pada bidang datar</li><li>Unsur luas cakram</li><li>Orientasi batas positif</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk cakram satuan D berorientasi ke atas, batas positif C dilalui berlawanan arah jarum jam jika dilihat dari atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema Stokes menyatakan ∮<sub>C</sub> F·dr = ∬<sub>D</sub>(∇×F)·k dA. Jika F=⟨−ay,ax,0⟩, maka ∇×F=⟨0,0,2a⟩.</p>
  <ol><li>Hitung ∇×F dan ambil komponennya searah normal k.</li><li>Integralkan komponen itu pada D; untuk cakram satuan, luasnya π.</li><li>Parameterkan C(t)=⟨cos t,sin t,0⟩, 0≤t≤2π, lalu cocokkan integral garis.</li></ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a=1, fluksnya 2π; pada C, F·C′(t)=1 sehingga integral garisnya 2π. Latihan: hitung kedua integral untuk a=3. Jawaban: fluks dan sirkulasinya sama-sama 6π.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menggunakan cakram datar horizontal; bidang miring dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan ini menggunakan konsep curl dan integral garis dari bab sebelumnya. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, ed. 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan unsur luas atau membalik arah batas tanpa membalik orientasi normal.</p>

  </details>

  <details>
  <summary><h3>B. Latihan permukaan paraboloid</h3></summary>

  <p><strong>Brief:</strong> Gunakan proyeksi cakram untuk menghitung fluks curl pada permukaan paraboloid.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan normal berarah permukaan lengkung dan menghitung integralnya melalui proyeksi ke bidang xy.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Normal permukaan yang berubah</li><li>Proyeksi berbentuk cakram</li><li>Perbandingan dengan integral garis</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan S ialah z=4−x²−y² di atas x²+y²≤1, dengan orientasi ke atas dan parameterisasi r(x,y)=⟨x,y,4−x²−y²⟩.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normal berarahnya r<sub>x</sub>×r<sub>y</sub>=⟨2x,2y,1⟩, sehingga ∬<sub>S</sub>(∇×F)·n dS = ∬<sub>D</sub>(∇×F)(r)·⟨2x,2y,1⟩ dx dy.</p>
  <ol><li>Nyatakan proyeksi D: x²+y²≤1, lalu hitung r<sub>x</sub>×r<sub>y</sub>.</li><li>Hitung curl medan dan hasil kali titiknya dengan normal berarah.</li><li>Integralkan hasilnya pada D dan periksa dengan integral pada batas lingkaran.</li></ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F=⟨−2y,2x,0⟩, curl F=⟨0,0,4⟩, sehingga fluksnya ∬<sub>D</sub>4 dA=4π; integral pada batas juga 4π. Latihan: gunakan F=⟨−y,x,0⟩ pada permukaan yang sama. Jawaban: curl F=⟨0,0,2⟩ dan kedua integral bernilai 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Permukaan yang digunakan hanya bagian paraboloid dengan proyeksi cakram mendatar.</p>
  <h4>Keterkaitan</h4>
  <p>Proyeksi menghubungkan integral permukaan dengan integral ganda di bidang. Sumber: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan normal satuan tanpa faktor luas atau memakai normal yang mengarah ke bawah.</p>

  </details>

  <details>
  <summary><h3>C. Latihan lintasan pada bidang miring</h3></summary>

  <p><strong>Brief:</strong> Tutup lintasan segitiga dengan bidang miring dan perhatikan orientasinya.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan normal bidang segitiga dan menghitung integral curl dengan batas berorientasi sesuai aturan tangan kanan.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Bidang x+y+z=1</li><li>Normal bidang miring</li><li>Proyeksi segitiga pada bidang xy</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga S memiliki titik sudut (1,0,0), (0,1,0), dan (0,0,1); orientasi dipilih agar komponen normal z positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameterisasi r(x,y)=⟨x,y,1−x−y⟩ memberi r<sub>x</sub>×r<sub>y</sub>=⟨1,1,1⟩; proyeksi D memenuhi x≥0, y≥0, x+y≤1.</p>
  <ol><li>Tentukan normal berarah dengan hasil kali silang turunan parameterisasi.</li><li>Hitung (∇×F)(r(x,y))·⟨1,1,1⟩.</li><li>Integralkan pada D dan pastikan urutan titik batas sejalan dengan orientasi normal.</li></ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F=⟨0,0,x⟩, curl F=⟨0,−1,0⟩; integran bernilai −1 dan luas D adalah 1/2, jadi fluksnya −1/2. Latihan: gunakan F=⟨0,0,y⟩. Jawaban: curl F=⟨1,0,0⟩ dan fluksnya 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan dibatasi pada satu bidang segitiga dan tidak mencakup lintasan poligonal dengan lebih dari tiga sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Normal dan orientasi menentukan tanda integral Stokes. Sumber: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, ed. 14, §16.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan normal ⟨0,0,1⟩, padahal bidang segitiga tidak horizontal.</p>

  </details>

  <details>
  <summary><h3>D. Latihan permukaan tabung terbuka</h3></summary>

  <p><strong>Brief:</strong> Hitung fluks pada sisi tabung dan cocokkan dengan permukaan pembanding yang memiliki batas sama.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral pada permukaan tabung terbuka serta mengenali syarat permukaan pembanding dalam teorema Stokes.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Parameterisasi tabung</li><li>Normal radial</li><li>Kesesuaian batas permukaan pembanding</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambil sisi tabung S berjari-jari 2 untuk 0≤z≤1, dengan parameterisasi r(θ,z)=⟨2cosθ,2sinθ,z⟩.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>r<sub>θ</sub>×r<sub>z</sub>=⟨2cosθ,2sinθ,0⟩ memberi orientasi ke luar dan unsur normal berarah; berlaku ∬<sub>S</sub>(∇×F)·n dS=∮<sub>∂S</sub>F·dr.</p>
  <ol><li>Tentukan parameterisasi serta arah normal yang sesuai dengan orientasi batas.</li><li>Hitung curl dan integralkan hasil kali titiknya dengan normal berarah.</li><li>Verifikasi melalui dua lingkaran batas; permukaan pembanding harus memiliki kedua lingkaran tersebut sebagai batas.</li></ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F=⟨0,xz,0⟩, curl F=⟨−x,0,z⟩; fluks sisi tabung ialah −∫₀¹∫₀²π4cos²θ dθ dz=−4π, sama dengan sirkulasi berorientasi batasnya. Latihan: gunakan F=⟨0,0,x⟩. Jawaban: curl F=⟨0,−1,0⟩ dan fluks sisi tabung bernilai 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabung yang dibahas hanya sisi lengkungnya, tanpa penutup atas atau bawah.</p>
  <h4>Keterkaitan</h4>
  <p>Kesamaan hasil integral bergantung pada batas dan orientasi yang sama. Sumber: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, ed. 6, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan sisi tabung dengan satu cakram, padahal batas sisi tabung terdiri atas dua lingkaran.</p>

  </details>

  <details>
  <summary><h3>E. Latihan gabungan dan laporan hasil</h3></summary>

  <p><strong>Brief:</strong> Sajikan perhitungan Stokes secara ringkas, lengkap, dan dapat diperiksa.</p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan yang menghubungkan medan, curl, permukaan, orientasi, hasil, dan verifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Perhitungan curl</li><li>Orientasi dan batas</li><li>Verifikasi melalui integral garis</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan Stokes mencatat medan F=⟨P,Q,R⟩, curl, permukaan berorientasi S, batas C, dan kesamaan kedua integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∇×F=⟨R<sub>y</sub>−Q<sub>z</sub>,P<sub>z</sub>−R<sub>x</sub>,Q<sub>x</sub>−P<sub>y</sub>⟩ dan ∮<sub>C</sub>F·dr=∬<sub>S</sub>(∇×F)·n dS.</p>
  <ol><li>Tuliskan F dan hitung curl dengan urutan komponen yang benar.</li><li>Nyatakan permukaan, batas, normal, dan orientasinya sebelum menghitung fluks.</li><li>Hitung integral garis, bandingkan nilai dan tanda, lalu simpulkan apakah teorema Stokes terverifikasi.</li></ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F=⟨−y,x,0⟩ pada cakram satuan berorientasi ke atas, curl F=⟨0,0,2⟩ dan kedua integral bernilai 2π. Latihan: gunakan F=⟨−2y,2x,0⟩ pada cakram berjari-jari 2. Jawaban: curl F=⟨0,0,4⟩, sehingga fluks dan sirkulasi sama-sama 16π.</p>
  <h4>Batas Cakupan</h4>
  <p>Laporan dibatasi pada perhitungan dan verifikasi, tanpa membahas format laporan teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum latihan permukaan datar, lengkung, dan miring. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, ed. 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil integral tanpa menyebut orientasi atau memeriksa kesesuaiannya dengan batas.</p>

  </details>

</details><details>
<summary><h2>Bab 14: Persiapan Teorema Divergensi Gauss</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menyiapkan pemilihan teorema dan tidak menyatakan Teorema Divergensi Gauss, yang dibahas pada Buku 28 Bab 1.</p>

<p><strong>Catatan:</strong> Teorema Stokes menghubungkan sirkulasi pada batas dengan curl di permukaan, sedangkan teorema Gauss menghubungkan fluks pada permukaan tertutup dengan divergensi di volume.</p>

  <details>
  <summary><h3>A. Pola perpindahan dari batas ke isi</h3></summary>

  <p><strong>Brief:</strong> Kenali pola umum teorema integral sebelum memilih teorema untuk sebuah soal.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan wilayah dan batas pada teorema Green, Stokes, dan Gauss.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Green untuk daerah bidang</li>
    <li>Stokes untuk permukaan bertepi</li>
    <li>Gauss untuk volume berbatas permukaan tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiganya menghubungkan integral pada batas dengan integral turunan medan di wilayah terkait, tetapi berbeda dalam dimensi wilayah dan operator yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan dasarnya ialah Green: ∮<sub>∂D</sub>(P dx + Q dy) = ∬<sub>D</sub>(Q<sub>x</sub> − P<sub>y</sub>) dA; Stokes: ∮<sub>∂S</sub> F · dr = ∬<sub>S</sub>(∇ × F) · n dS; Gauss: ∬<sub>∂V</sub> F · n dS = ∭<sub>V</sub> ∇ · F dV.</p>
  <ol>
    <li>Tentukan apakah wilayah berupa daerah bidang D, permukaan S, atau volume V.</li>
    <li>Identifikasi batasnya sebagai kurva ∂D, kurva ∂S, atau permukaan tertutup ∂V.</li>
    <li>Pilih Green untuk daerah bidang, Stokes untuk permukaan bertepi, atau Gauss untuk fluks pada permukaan tertutup.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨x,y⟩ pada lingkaran satuan berorientasi positif, Green memberi Q<sub>x</sub> − P<sub>y</sub> = 0 − 0 = 0, sehingga sirkulasinya 0. Latihan: pilih teorema untuk menghitung fluks melalui bola satuan dengan medan F = ⟨x,y,z⟩.</p>
  <p>Jawaban: Teorema Gauss, sebab bola merupakan permukaan tertutup yang membatasi volume.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan bentuk teorema tanpa membuktikan ketiganya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan Teorema Green dan Stokes dengan persiapan teorema Gauss; rujukan: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em>, edisi 9 (2021), §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih teorema hanya dari bentuk medan tanpa memeriksa wilayah dan batasnya.</p>

  </details>

  <details>
  <summary><h3>B. Permukaan tertutup dan batasnya</h3></summary>

  <p><strong>Brief:</strong> Bedakan permukaan tertutup dari permukaan terbuka dengan menguji keberadaan tepi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi permukaan tertutup dan menjelaskan mengapa Stokes tidak diterapkan langsung padanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan tanpa batas</li>
    <li>Permukaan terbuka dan tepinya</li>
    <li>Bola, cakram, dan tabung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan tertutup tidak mempunyai kurva tepi, sehingga ∂S = ∅; permukaan terbuka mempunyai batas yang dapat menjadi lintasan integral Stokes.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Stokes menyatakan ∮<sub>∂S</sub> F · dr = ∬<sub>S</sub>(∇ × F) · n dS, sedangkan bentuk fluks Gauss ialah ∬<sub>∂V</sub> F · n dS = ∭<sub>V</sub>∇ · F dV.</p>
  <ol>
    <li>Periksa apakah permukaan memiliki tepi; bola penuh tidak memiliki tepi, sedangkan cakram berjari-jari a berbatas lingkaran x² + y² = a².</li>
    <li>Gunakan Stokes bila ada kurva batas dan orientasi permukaan serta kurvanya cocok.</li>
    <li>Jika permukaan tertutup, jangan menganggapnya mempunyai kurva batas Stokes; pertimbangkan hubungan fluks dan volume melalui Gauss.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram satuan z = 0, x² + y² ≤ 1, memiliki batas lingkaran x² + y² = 1; luas cakramnya π. Latihan: tentukan batas permukaan berupa selimut tabung x² + y² = 4, 0 ≤ z ≤ 3, tanpa tutup.</p>
  <p>Jawaban: Batasnya dua lingkaran, x² + y² = 4 pada z = 0 dan z = 3; luas selimutnya 2π(2)(3) = 12π.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak membahas klasifikasi permukaan tertutup dengan lubang atau komponen terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Pembedaan permukaan bertepi dan tertutup menjadi prasyarat memilih Stokes atau Gauss; rujukan: Strang &amp; Herman, <em>Calculus Volume 3</em> (2016), §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut selimut tabung sebagai permukaan tertutup meskipun kedua tepinya belum ditutup.</p>

  </details>

  <details>
  <summary><h3>C. Divergensi sebagai pengganti curl</h3></summary>

  <p><strong>Brief:</strong> Pilih curl untuk sirkulasi dan divergensi untuk fluks keluar dari permukaan tertutup.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran curl dan divergensi serta memilih operator berdasarkan besaran yang dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl dalam Teorema Stokes</li>
    <li>Divergensi dalam Teorema Gauss</li>
    <li>Perhitungan pada medan ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk F = ⟨P,Q,R⟩, divergensinya ∇ · F = P<sub>x</sub> + Q<sub>y</sub> + R<sub>z</sub>, sedangkan curl mengukur rotasi lokal medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Stokes: ∮<sub>∂S</sub> F · dr = ∬<sub>S</sub>(∇ × F) · n dS; Gauss: ∬<sub>∂V</sub> F · n dS = ∭<sub>V</sub>∇ · F dV.</p>
  <ol>
    <li>Tentukan apakah yang dicari sirkulasi pada kurva batas atau fluks melalui permukaan tertutup.</li>
    <li>Untuk sirkulasi gunakan curl pada permukaan bertepi; untuk fluks gunakan divergensi pada volume yang dibatasi permukaan.</li>
    <li>Hitung operator komponen demi komponen, lalu integralkan pada wilayah yang sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x,y,z⟩ mempunyai ∇ · F = 1 + 1 + 1 = 3; pada bola berjari-jari 2, integral volumenya 3(4π·2³/3) = 32π. Latihan: hitung divergensi G = ⟨x²,y,z⟩.</p>
  <p>Jawaban: ∇ · G = 2x + 1 + 1 = 2x + 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan kedua operator tanpa membahas identitas diferensial yang lebih lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Pemilihan operator mengikuti bentuk integral pada masing-masing teorema; rujukan: Thomas, Weir, &amp; Hass, <em>Thomas' Calculus</em>, edisi 14 (2018), §16.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan curl sebagai integran volume pada soal fluks tertutup yang memerlukan divergensi.</p>

  </details>

  <details>
  <summary><h3>D. Peta pemakaian ketiga teorema</h3></summary>

  <p><strong>Brief:</strong> Gunakan dimensi wilayah, jenis batas, dan besaran yang dicari untuk menentukan teorema.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan soal baru pada Teorema Green, Stokes, atau Gauss berdasarkan geometri dan integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah bidang dan kurva batas</li>
    <li>Permukaan terbuka dan kurva batas</li>
    <li>Permukaan tertutup dan volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta pemilihan teorema mengaitkan Green dengan daerah bidang, Stokes dengan permukaan bertepi, dan Gauss dengan permukaan tertutup yang membatasi volume.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Green: ∮<sub>∂D</sub>(P dx + Q dy) = ∬<sub>D</sub>(Q<sub>x</sub> − P<sub>y</sub>) dA; Stokes: ∮<sub>∂S</sub>F · dr = ∬<sub>S</sub>(∇ × F) · n dS; Gauss: ∬<sub>∂V</sub>F · n dS = ∭<sub>V</sub>∇ · F dV.</p>
  <ol>
    <li>Catat bentuk integral yang diminta, seperti integral garis, integral curl pada permukaan, atau fluks.</li>
    <li>Periksa wilayah: bidang, permukaan terbuka, atau permukaan tertutup pembatas volume.</li>
    <li>Pilih teorema yang memasangkan besaran dan wilayah tersebut, lalu pastikan orientasinya memenuhi syarat.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y,x,0⟩ pada lingkaran satuan di bidang xy memiliki sirkulasi 2π, sebab curl F = ⟨0,0,2⟩ dan fluks curl melalui cakram satuan adalah 2π; gunakan Stokes. Latihan: pilih teorema untuk fluks F = ⟨0,0,z⟩ melalui kubus tertutup.</p>
  <p>Jawaban: Teorema Gauss, karena kubus merupakan permukaan tertutup yang membatasi volume.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak menguraikan soal gabungan yang harus dipecah menjadi beberapa wilayah.</p>
  <h4>Keterkaitan</h4>
  <p>Peta ini merangkum syarat geometri dan orientasi ketiga teorema integral; rujukan: Marsden &amp; Tromba, <em>Vector Calculus</em>, edisi 6 (2012), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih teorema dari bentuk medan saja, tanpa mencocokkan jenis integral dan wilayah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: soal yang memerlukan dua teorema</h3></summary>

  <p><strong>Brief:</strong> Pecah geometri atau besaran yang diminta sebelum menerapkan teorema pada tiap bagian.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan soal gabungan dan menerapkan teorema yang tepat pada setiap bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan permukaan dan kurva</li>
    <li>Urutan penerapan teorema</li>
    <li>Contoh cakram dan permukaan tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan memuat beberapa wilayah atau besaran, sehingga integral dapat diuraikan dan tiap bagiannya diselesaikan dengan teorema yang memenuhi syarat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk permukaan terbuka S dan penutup C, berlaku ∂(S ∪ C) = ∂S ∪ ∂C dengan orientasi yang saling meniadakan pada sambungan; Stokes tetap berbentuk ∮<sub>∂S</sub>F · dr = ∬<sub>S</sub>(∇ × F) · n dS.</p>
  <ol>
    <li>Gambarkan bagian permukaan, kurva batas, dan orientasi masing-masing.</li>
    <li>Pisahkan integral sesuai wilayah; gunakan Stokes untuk sirkulasi pada batas permukaan terbuka dan Gauss untuk fluks pada permukaan tertutup.</li>
    <li>Hitung setiap bagian, lalu jumlahkan dengan tanda yang ditentukan orientasi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨−y,x,0⟩, sirkulasi pada lingkaran batas cakram satuan z = 0 ialah ∬<sub>D</sub>2 dA = 2π. Jika cakram itu dipasangkan dengan belahan bola atas, hasil Stokes tetap 2π karena kedua permukaan mempunyai batas lingkaran yang sama dengan orientasi konsisten. Latihan: hitung fluks F = ⟨0,0,1⟩ melalui cakram satuan berorientasi ke atas.</p>
  <p>Jawaban: Fluksnya ∬<sub>D</sub>1 dA = π.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak membahas strategi untuk meminimalkan jumlah bagian dalam soal yang lebih rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Pemecahan soal gabungan bergantung pada orientasi batas dan kecocokan setiap teorema; rujukan: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em>, edisi 9 (2021), §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan integral bagian tanpa menyelaraskan orientasi pada batas yang dipakai bersama.</p>

  </details>

</details><details>
<summary><h2>Bab 15: Tinjauan: Green, Stokes, dan Keluarga Teorema Vektor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membandingkan Teorema Green, Stokes, dan Gauss tanpa menyatakan Teorema Gauss secara resmi; pernyataannya terdapat pada Buku 28 Bab 1.</p>
<p><strong>Catatan:</strong> Tabel, contoh, dan daftar periksa membantu memilih teorema berdasarkan wilayah, batas, integran, dan orientasi. Ketiganya menghubungkan integral batas dengan integral turunan medan di wilayah terkait, tetapi memakai wilayah dan operator berbeda.</p>

<details>
<summary><h3>A. Tabel wilayah dan batas ketiga teorema</h3></summary>
<p><strong>Catatan:</strong> Kenali objek integrasi dan batasnya terlebih dahulu; bentuknya membatasi pilihan teorema.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan wilayah, batas, dan integran ketiga teorema, melengkapi tabel, serta memilih teorema yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Green menghubungkan wilayah bidang dan kurva tertutup pembatasnya.</li>
<li>Stokes menghubungkan permukaan bertepi dan kurva batas di ruang.</li>
<li>Gauss menghubungkan volume dan permukaan tertutup pembatasnya.</li>
<li>Jenis integran membedakan sirkulasi, curl, fluks, dan divergensi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Wilayah adalah objek integrasi; batas menentukan integral terkait. Green: D wilayah bidang, C = ∂D kurva tertutup. Stokes: S permukaan, ∂S kurva batas. Gauss: V volume, ∂V permukaan tertutup. Medan bidang F = (P,Q); medan ruang F = (P,Q,R).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Green: ∮<sub>C</sub>(P dx + Q dy) = ∬<sub>D</sub>(Q<sub>x</sub> − P<sub>y</sub>) dA. Stokes: ∮<sub>∂S</sub>F·dr = ∬<sub>S</sub>(∇×F)·n dS. Gauss: ∬<sub>∂V</sub>F·n dS = ∭<sub>V</sub>∇·F dV.</p>
<ol>
<li>Green: catat D, kurva tertutup C, dan Q<sub>x</sub> − P<sub>y</sub>.</li>
<li>Stokes: catat S, ∂S, dan curl medan.</li>
<li>Gauss: catat V, ∂V, dan divergensi medan.</li>
<li>Pastikan orientasi sesuai arah positif.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = (−y,x), dengan C lingkaran satuan berorientasi positif. Untuk P = −y dan Q = x, Q<sub>x</sub> − P<sub>y</sub> = 1 − (−1) = 2. Luas cakram satuan π, sehingga Teorema Green memberi sirkulasi 2π. Latihan: hitung fluks keluar F = (x,y) dari lingkaran satuan memakai bentuk fluks Green.</p>
<p>Jawaban: P<sub>x</sub> + Q<sub>y</sub> = 1 + 1 = 2. Luas cakram π, sehingga fluks keluar = 2π.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan mencakup bentuk standar. Teorema Gauss tidak dinyatakan resmi dan variasi syarat teknis tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14, Subbab A. Pengenalan batas menjadi dasar pemilihan operator pada Subbab B dan pemeriksaan syarat pada Subbab C. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.9.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kurva batas Stokes dengan permukaan tertutup Gauss, atau menganggap semua integral batas memakai teorema yang sama.</p>
</details>

<details>
<summary><h3>B. Kesamaan pola dan perbedaan operator</h3></summary>
<p><strong>Catatan:</strong> Ketiganya menghubungkan integral batas dengan integral turunan medan di bagian dalam. Pilih operator menurut besaran yang diukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pola bersama Green, Stokes, dan Gauss serta membedakan operator untuk sirkulasi dan fluks.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integral batas berpasangan dengan integral wilayah yang dibatasi.</li>
<li>Curl mengukur kecenderungan rotasi dan digunakan untuk sirkulasi.</li>
<li>Divergensi mengukur sumber atau keluaran bersih dan digunakan untuk fluks.</li>
<li>Pada medan bidang, curl dan divergensi dihitung dari P dan Q.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk F = (P,Q), curl skalar Q<sub>x</sub> − P<sub>y</sub>, divergensi P<sub>x</sub> + Q<sub>y</sub>. Pada medan ruang, keduanya ditulis ∇×F dan ∇·F. Sirkulasi mengukur komponen tangensial sepanjang kurva; fluks mengukur komponen normal melalui batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Green untuk sirkulasi memakai Q<sub>x</sub> − P<sub>y</sub>; bentuk fluks Green memakai P<sub>x</sub> + Q<sub>y</sub>. Stokes memakai ∇×F pada integral permukaan. Gauss memakai ∇·F pada integral volume.</p>
<ol>
<li>Tentukan apakah integral berada pada batas atau di bagian dalam.</li>
<li>Kenali dimensi wilayah dan apakah yang dicari sirkulasi atau fluks.</li>
<li>Gunakan curl untuk sirkulasi Green atau Stokes.</li>
<li>Gunakan divergensi untuk fluks Green atau Gauss jika syarat batas sesuai.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = (−y,x,0) memiliki ∇×F = (0,0,2). Pada cakram satuan z = 0 dengan normal ke atas, Stokes memberi integral permukaan 2 kali luas cakram, yaitu 2π. Latihan: tentukan fluks keluar F = (x,y,z) dari bola satuan dengan Gauss.</p>
<p>Jawaban: ∇·F = 1 + 1 + 1 = 3. Volume bola satuan 4π/3, sehingga fluks = 3(4π/3) = 4π.</p>
<h4>Batas Cakupan</h4>
<p>Membandingkan operator dalam bentuk standar tanpa mengembangkan teori curl atau divergensi.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14, Subbab A dan C. Bedakan operator sebelum memilih teorema pada Subbab D dan F. Sumber: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan divergensi untuk sirkulasi Stokes atau curl untuk fluks keluar dari permukaan tertutup.</p>
</details>

<details>
<summary><h3>C. Syarat yang serupa pada ketiga teorema</h3></summary>
<p><strong>Catatan:</strong> Rumus yang tampak cocok belum membenarkan penggunaan teorema. Periksa keteraturan medan, batas, dan orientasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dan menerapkan daftar periksa syarat dasar serta mengenali keadaan ketika teorema tidak dapat digunakan langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontinuitas medan dan turunan yang diperlukan.</li>
<li>Kehalusan batas, atau kemungkinan membaginya menjadi bagian halus.</li>
<li>Kesesuaian orientasi batas, wilayah, atau normal.</li>
<li>Singularitas di dalam atau pada wilayah integrasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Syarat mencakup keteraturan medan, batas, dan orientasi. Pada Stokes, ∂S berorientasi konsisten dengan normal n. Pada Green, kurva tertutup biasanya berorientasi positif terhadap wilayah. Pada Gauss, normal permukaan mengarah ke luar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Stokes: ∮<sub>∂S</sub>F·dr = ∬<sub>S</sub>(∇×F)·n dS dengan orientasi batas sesuai normal n. Membalik normal dan batas bersama-sama mempertahankan kecocokan; membalik satu saja membuat tanda tidak konsisten.</p>
<ol>
<li>Periksa kontinuitas medan dan turunan pada seluruh wilayah.</li>
<li>Pastikan batas cukup halus atau dapat dipecah menjadi bagian halus.</li>
<li>Periksa singularitas pada wilayah integrasi.</li>
<li>Pastikan orientasi sesuai normal atau arah positif teorema.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = (−y,x,0) kontinu pada cakram z = 0. Dengan normal ke atas, aturan tangan kanan menetapkan batas berlawanan arah jarum jam. Curl F = (0,0,2), sehingga sirkulasi pada lingkaran satuan dengan orientasi itu 2π. Latihan: apakah F = (1/x,0,0) memenuhi syarat pada cakram yang memotong x = 0?</p>
<p>Jawaban: Tidak. Medan tidak kontinu pada x = 0, sehingga teorema tidak dapat diterapkan langsung pada seluruh cakram.</p>
<h4>Batas Cakupan</h4>
<p>Daftar ini merangkum pemeriksaan umum, bukan seluruh variasi teknis syarat setiap teorema dan wilayah.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14, Subbab A. Periksa syarat setelah pemilihan awal pada Subbab A dan sebelum strategi Subbab D. Sumber: Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap medan singular memenuhi syarat karena integral batas tampak terdefinisi, atau mengabaikan orientasi karena integral bagian dalam mudah dihitung.</p>
</details>

<details>
<summary><h3>D. Peta pemakaian pada soal campuran dan strategi memilih teorema</h3></summary>
<p><strong>Catatan:</strong> Pada soal campuran, kenali wilayah dan batas, lalu cocokkan dengan besaran yang ditanyakan. Jelaskan alasan pilihan, jangan menebak dari rumus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih teorema, menjelaskan alasannya, menentukan operator, serta memeriksa syarat dan tanda hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Wilayah bidang, permukaan bertepi, atau volume.</li>
<li>Sirkulasi sepanjang kurva dan fluks melalui permukaan.</li>
<li>Batas tertutup, kurva batas, dan orientasi.</li>
<li>Pemilihan wilayah pengisi atau bentuk integral lebih sederhana.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Wilayah menentukan teorema yang mungkin; besaran menentukan operator. Green sesuai untuk kurva tertutup bidang dan wilayah bidang. Stokes menghubungkan sirkulasi kurva batas dengan curl pada permukaan. Gauss menghubungkan fluks permukaan tertutup dengan divergensi dalam volume. Untuk permukaan terbuka, Gauss tidak langsung sesuai tanpa penutupan sah dan koreksi fluks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Green: ∮<sub>C</sub>(P dx + Q dy) = ∬<sub>D</sub>(Q<sub>x</sub> − P<sub>y</sub>) dA. Stokes: ∮<sub>C</sub>F·dr = ∬<sub>S</sub>(∇×F)·n dS. Gauss: ∬<sub>∂V</sub>F·n dS = ∭<sub>V</sub>∇·F dV.</p>
<ol>
<li>Tentukan dimensi wilayah dan batas yang diberikan.</li>
<li>Tentukan apakah yang dicari sirkulasi atau fluks.</li>
<li>Cocokkan sirkulasi bidang dengan Green, sirkulasi batas permukaan dengan Stokes, dan fluks permukaan tertutup dengan Gauss.</li>
<li>Periksa keteraturan medan, orientasi, dan kelayakan wilayah pengganti.</li>
<li>Periksa kewajaran tanda dan besar hasil terhadap geometri.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = (0,0,z) pada bola satuan memiliki ∇·F = 1. Menurut Gauss, fluks keluar sama dengan integral 1 pada volume bola, yaitu 4π/3. Latihan: untuk F = (−y,x,0) dan batas lingkaran satuan z = 0, pilih teorema dan hitung sirkulasi.</p>
<p>Jawaban: Gunakan Teorema Stokes. Curl F = (0,0,2), normal ke atas, dan luas cakram satuan π, sehingga sirkulasi = 2π.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemilihan satu teorema dan pemeriksaan umum. Penutupan permukaan hanya digunakan jika fluks tambahan dapat dihitung dan koreksinya bertanda benar.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A sampai C dan merangkum pemilihan teorema sebelum perhitungan. Bentuk sirkulasi dan fluks diperinci pada Subbab F. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Memilih teorema hanya dari kata “fluks” atau “sirkulasi”, tanpa memeriksa wilayah, batas, dan orientasi. Jika permukaan terbuka ditutup, jangan lupa mengoreksi fluks melalui bagian penutup sesuai orientasi.</p>
</details>

<details>
<summary><h3>E. Kasus batas: teorema yang tampak serupa tetapi tidak berlaku</h3></summary>
<p><strong>Catatan:</strong> Integral dapat terdefinisi meski syarat teorema gagal. Bedakan menghitung langsung dari mengubah integral dengan teorema.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali wilayah yang tidak memenuhi syarat, menjelaskan penyebabnya, dan menentukan pemeriksaan tambahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Permukaan terbuka dan tertutup.</li>
<li>Wilayah bidang, permukaan, dan volume.</li>
<li>Permukaan penutup dan koreksi fluks.</li>
<li>Singularitas di dalam wilayah atau pada batas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema berlaku jika wilayah dan batas memenuhi hubungan yang disyaratkan. Gauss memerlukan permukaan tertutup pembatas volume. Stokes memerlukan permukaan dengan kurva batas yang sesuai. Green memerlukan kurva tertutup bidang yang membatasi wilayah bidang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gauss: ∬<sub>∂V</sub>F·n dS = ∭<sub>V</sub>∇·F dV, dengan ∂V tertutup dan normal keluar. Stokes: ∮<sub>∂S</sub>F·dr = ∬<sub>S</sub>(∇×F)·n dS. Green: ∮<sub>∂D</sub>(P dx + Q dy) = ∬<sub>D</sub>(Q<sub>x</sub> − P<sub>y</sub>) dA.</p>
<ol>
<li>Identifikasi wilayah dan batas yang diberikan.</li>
<li>Bandingkan bentuknya dengan syarat batas teorema.</li>
<li>Periksa medan dan turunannya di seluruh wilayah integrasi.</li>
<li>Jika permukaan terbuka ditutup, hitung fluks penutup dan sesuaikan tandanya menurut normal.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk F = (0,0,1), fluks melalui cakram satuan z = 0 dengan normal ke atas ialah ∬<sub>D</sub>1 dA = π. Gauss tidak langsung berlaku karena cakram terbuka, bukan permukaan tertutup. Latihan: apakah Gauss langsung menghitung fluks melalui setengah bola tanpa cakram alas?</p>
<p>Jawaban: Tidak. Setengah bola terbuka. Tambahkan cakram alas untuk membentuk permukaan tertutup, hitung fluksnya, lalu koreksi dengan fluks cakram sesuai orientasi normal.</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan pemeriksaan kelayakan dan prinsip koreksi penutupan. Tidak mencakup penyelesaian semua soal permukaan terbuka atau medan singular.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A sampai D. Pemeriksaan ini menjadi pengaman sebelum strategi akhir pada Subbab G. Sumber: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Gauss pada permukaan terbuka tanpa menutupnya, atau keliru memberi tanda fluks penutup. Jangan mengabaikan singularitas hanya karena batas tidak melewatinya.</p>
</details>

<details>
<summary><h3>F. Rangkuman bentuk sirkulasi, fluks, dan orientasi</h3></summary>
<p><strong>Catatan:</strong> Sirkulasi dan fluks memakai komponen medan berbeda. Orientasi menentukan tanda, terutama hubungan lintasan batas dan normal pada Stokes.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih operator menurut jenis integral, menentukan orientasi batas yang konsisten dengan normal, dan menghitung dampak pembalikan arah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sirkulasi: komponen tangensial sepanjang kurva.</li>
<li>Fluks: komponen normal melalui permukaan.</li>
<li>Curl untuk sirkulasi; divergensi untuk fluks keluar tertutup.</li>
<li>Aturan tangan kanan dan perubahan tanda akibat pembalikan orientasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk permukaan S dengan normal n, aturan tangan kanan menetapkan orientasi positif ∂S: ibu jari searah normal dan jari melengkung searah kurva. Membalik kurva mengubah tanda sirkulasi. Membalik normal mengubah tanda integral permukaan Stokes; agar orientasi konsisten, kurva batas juga dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Stokes: ∮<sub>∂S</sub>F·dr = ∬<sub>S</sub>(∇×F)·n dS. Gauss: ∬<sub>∂V</sub>F·n dS = ∭<sub>V</sub>∇·F dV. Pada cakram satuan z = 0, n = k dan ∇×F = (0,0,2), maka ∬<sub>S</sub>(∇×F)·n dS = ∬<sub>S</sub>2 dA = 2π.</p>
<ol>
<li>Tentukan apakah yang dicari sirkulasi atau fluks.</li>
<li>Untuk sirkulasi, hitung curl dan gunakan Stokes jika batas sesuai.</li>
<li>Untuk fluks permukaan tertutup, hitung divergensi dan gunakan Gauss jika syarat terpenuhi.</li>
<li>Tetapkan normal, lalu gunakan aturan tangan kanan untuk arah batas positif.</li>
<li>Jika arah lintasan berlawanan, ubah tanda sirkulasi.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = (−y,x,0) pada lingkaran satuan z = 0 memberi sirkulasi 2π untuk arah berlawanan jarum jam dengan normal cakram ke atas. Latihan: hitung sirkulasi untuk arah searah jarum jam.</p>
<p>Jawaban: Arah kurva dibalik, sehingga sirkulasi = −2π.</p>
<h4>Batas Cakupan</h4>
<p>Orientasi dibatasi pada permukaan bertepi dengan normal konsisten. Rangkuman memakai bentuk standar, bukan seluruh bentuk alternatif teorema.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14, Subbab C, serta Subbab B dan D. Periksa orientasi setelah memilih teorema dan sebelum menghitung. Sumber: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2; Thomas, Weir, &amp; Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Menukar curl dengan divergensi, membalik normal tanpa membalik arah batas, atau mengabaikan ketidakcocokan arah lintasan dan normal.</p>
</details>

<details>
<summary><h3>G. Pemeriksaan akhir dan contoh pemilihan teorema</h3></summary>
<p><strong>Catatan:</strong> Sebelum menyimpulkan, periksa wilayah, batas, besaran, operator, syarat, dan orientasi. Contoh berikut menerapkan urutan itu pada Green, Stokes, dan Gauss.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan daftar keputusan untuk memilih teorema, menghitung integral pengganti, dan memeriksa tanda serta nilai akhir.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jenis wilayah dan batas yang diberikan.</li>
<li>Besaran yang dicari dan operator turunannya.</li>
<li>Kontinuitas, orientasi, dan syarat penerapan.</li>
<li>Pemeriksaan hasil melalui luas, volume, atau tanda orientasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Urutan pemilihan: identifikasi wilayah dan batas, tentukan sirkulasi atau fluks, pilih operator, lalu verifikasi syarat dan orientasi. Green memakai Q<sub>x</sub> − P<sub>y</sub> untuk sirkulasi bidang; Stokes memakai ∇×F untuk sirkulasi kurva batas permukaan; Gauss memakai ∇·F untuk fluks permukaan tertutup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Green: ∮<sub>C</sub>(P dx + Q dy) = ∬<sub>D</sub>(Q<sub>x</sub> − P<sub>y</sub>) dA. Stokes: ∮<sub>∂S</sub>F·dr = ∬<sub>S</sub>(∇×F)·n dS. Gauss: ∬<sub>∂V</sub>F·n dS = ∭<sub>V</sub>∇·F dV.</p>
<ol>
<li>Tentukan dimensi wilayah: bidang, permukaan, atau volume.</li>
<li>Catat batas dan apakah tertutup atau memiliki tepi.</li>
<li>Cocokkan besaran dengan operator dan teorema yang tepat.</li>
<li>Periksa keteraturan medan, orientasi normal, dan arah batas.</li>
<li>Hitung integral lebih sederhana; periksa tanda dan besar hasil.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = (0,0,z) pada kubus [0,1]³ memiliki ∇·F = 1. Batas kubus tertutup dengan normal keluar. Gauss memberi fluks keluar = ∭<sub>V</sub>1 dV = volume kubus = 1. Latihan: hitung sirkulasi F = (−y,x) pada batas persegi [0,1]² berorientasi positif.</p>
<p>Jawaban: Gunakan Teorema Green. Q<sub>x</sub> − P<sub>y</sub> = 1 − (−1) = 2. Luas persegi 1, sehingga sirkulasi = 2.</p>
<h4>Batas Cakupan</h4>
<p>Strategi ini merangkum pemilihan dan pemeriksaan, bukan menggantikan pemeriksaan syarat rinci. Jika syarat gagal, jangan memaksakan rumus; cari cara sah atau uraikan persoalan dengan argumen tambahan.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Subbab A sampai F. Gunakan kembali tabel wilayah, pemeriksaan syarat, kasus batas, dan aturan orientasi pada soal kompleks. Sumber: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan orientasi atau syarat medan, salah menentukan batas tertutup, atau menerima hasil tanpa memeriksa kewajaran tandanya secara geometris.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Verifikasi Hasil: Perbandingan Jalur dan Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Verifikasi dilakukan manual, tanpa perangkat lunak, dengan membandingkan integral garis dan integral permukaan.</p>
<p><strong>Catatan:</strong> Teorema Stokes menyamakan sirkulasi medan pada batas dengan fluks curl melalui permukaan berorientasi yang batasnya sama.</p>

<details>
<summary><h3>A. Menyusun dua jalur perhitungan</h3></summary>

<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung integral garis dan integral permukaan secara terpisah serta membandingkan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Integral garis pada batas berorientasi</li><li>Fluks curl melalui permukaan</li><li>Verifikasi pada cakram satuan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk permukaan berorientasi S dengan batas C, Teorema Stokes menyatakan ∮<sub>C</sub> F·dr = ∬<sub>S</sub> (∇×F)·n dS, dengan arah C sesuai normal n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada F = ⟨−2y, 2x, 0⟩ dan cakram satuan z = 0 dengan normal ke atas, kedua integral bernilai 4π.</p>
<ol>
<li>Parametrisasikan batas: r(t) = ⟨cos t, sin t, 0⟩, 0 ≤ t ≤ 2π; maka F(r(t))·r′(t) = 2 dan integral garisnya ∫<sub>0</sub><sup>2π</sup> 2 dt = 4π.</li>
<li>Hitung curl: ∇×F = ⟨0, 0, 4⟩; pada cakram, n = ⟨0, 0, 1⟩, sehingga fluksnya ∬<sub>S</sub> 4 dA = 4π.</li>
<li>Bandingkan hasil 4π dan 4π; arah batas positif adalah berlawanan arah jarum jam jika dilihat dari atas.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk G = ⟨−y, x, 0⟩ pada cakram berjari-jari 2, curl G = ⟨0, 0, 2⟩, sehingga integral permukaan 2(4π) = 8π; integral garisnya juga 8π. Latihan: hitung kedua jalur untuk F = ⟨−3y, 3x, 0⟩ pada cakram berjari-jari 1, berorientasi ke atas. Jawaban: curl F = ⟨0, 0, 6⟩ dan kedua integral bernilai 6π.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi verifikasi pada cakram dan medan yang perhitungannya langsung.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan integral garis dan integral permukaan; rujukan: Stewart, Clegg, dan Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan hasil dari batas, orientasi, atau permukaan yang tidak sesuai.</p>
</details>

<details>
<summary><h3>B. Memeriksa tanda dan orientasi</h3></summary>

<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan apakah selisih tanda berasal dari orientasi batas atau normal permukaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Arah positif batas</li><li>Aturan tangan kanan</li><li>Dampak pembalikan orientasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Orientasi positif batas ditentukan oleh normal permukaan melalui aturan tangan kanan; membalik salah satunya membalik tanda integral.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika C membatasi S, maka ∮<sub>−C</sub> F·dr = −∮<sub>C</sub> F·dr dan ∬<sub>S</sub> (∇×F)·(−n) dS = −∬<sub>S</sub> (∇×F)·n dS.</p>
<ol>
<li>Tetapkan normal n dan arah lintasan C; untuk n ke atas, batas cakram positif berjalan berlawanan arah jarum jam jika dilihat dari atas.</li>
<li>Hitung integral dengan arah yang ditetapkan; misalnya F = ⟨−y, x, 0⟩ pada cakram satuan memberi curl ⟨0, 0, 2⟩ dan fluks 2π.</li>
<li>Jika batas atau normal dibalik, ubah tanda hasil menjadi −2π; jangan mengubah besar hasil tanpa alasan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk medan putar F = ⟨−2y, 2x, 0⟩ pada cakram satuan, orientasi positif memberi 4π; arah batas searah jarum jam memberi −4π. Latihan: normal cakram dibalik menjadi ke bawah, sedangkan batas tetap berlawanan arah jarum jam; tentukan fluks curl. Jawaban: −4π, dan batas itu tidak serasi dengan normal tersebut menurut aturan tangan kanan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini memeriksa tanda orientasi, bukan kesalahan aljabar atau kesalahan diferensiasi.</p>
<h4>Keterkaitan</h4>
<p>Aturan orientasi merupakan bagian dari penerapan Stokes; rujukan: Strang dan Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus tanda negatif tanpa menentukan apakah batas atau normal telah dibalik.</p>
</details>

<details>
<summary><h3>C. Memeriksa hasil pada permukaan lengkung</h3></summary>

<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa integral pada permukaan lengkung dengan permukaan lain yang memiliki batas sama.</p>
<h4>Poin bahasan</h4>
<ul><li>Permukaan lengkung dan datar</li><li>Batas yang sama</li><li>Setengah bola dan cakram</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua permukaan berorientasi dengan batas dan orientasi batas yang sama menghasilkan fluks curl yang sama, selama medan memenuhi syarat Stokes.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk F = ⟨−y, x, 0⟩, curl F = ⟨0, 0, 2⟩; pada setengah bola atas berjari-jari 1, fluksnya 2π, sama dengan fluks pada cakram dasarnya.</p>
<ol>
<li>Tentukan batas bersama C sebagai lingkaran x² + y² = 1, z = 0, dan pilih normal luar pada setengah bola.</li>
<li>Gunakan curl F = ⟨0, 0, 2⟩; fluks melalui setengah bola hanya bergantung pada komponen vertikal normal, sehingga hasilnya 2π.</li>
<li>Hitung pada cakram pembanding: ∬<sub>D</sub> 2 dA = 2π; cocokkan hasil dan arah batas yang diwariskan dari normal.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk F = ⟨0, −z, y⟩, curl F = ⟨2, 0, 0⟩. Pada setengah bola x² + y² + z² = 4, x ≥ 0, dengan normal luar, fluksnya sama dengan cakram x = 0 berjari-jari 2, yaitu nol karena curl F tegak lurus normal cakram. Latihan: untuk F = ⟨−y, x, 0⟩, hitung fluks melalui setengah bola atas berjari-jari 2. Jawaban: 8π, sama dengan fluks pada cakram berjari-jari 2.</p>
<h4>Batas Cakupan</h4>
<p>Permukaan pembanding harus mempunyai batas sama dan orientasi konsisten; pembahasan tidak mencakup permukaan tanpa batas pengganti sederhana.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan permukaan mengikuti ketergantungan Teorema Stokes pada batas; rujukan: Thomas, Weir, dan Hass (2018), <em>Thomas' Calculus</em>, edisi ke-14, §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Memilih permukaan pembanding yang batas geometrisnya sama tetapi orientasi batasnya berlawanan.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil pada lintasan bersegmen</h3></summary>

<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung integral pada lintasan bersegmen dan mencocokkannya dengan fluks curl.</p>
<h4>Poin bahasan</h4>
<ul><li>Lintasan tertutup berupa beberapa ruas</li><li>Parameterisasi tiap sisi</li><li>Permukaan segitiga ruang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lintasan segitiga A → B → C → A dihitung sebagai jumlah integral pada ketiga ruas dengan arah yang tercantum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk F = ⟨−y, x, 0⟩ dan segitiga A = (1,0,0), B = (0,1,0), C = (0,0,1), integral garis sama dengan fluks curl melalui segitiga berorientasi A → B → C.</p>
<ol>
<li>Gunakan r<sub>AB</sub>(t) = A + t(B−A), r<sub>BC</sub>(t) = B + t(C−B), dan r<sub>CA</sub>(t) = C + t(A−C), untuk 0 ≤ t ≤ 1.</li>
<li>Jumlahkan integral ruas: AB memberi 1, BC memberi 0, dan CA memberi 0, sehingga ∮<sub>C</sub> F·dr = 1.</li>
<li>Karena curl F = ⟨0,0,2⟩ dan komponen z dari luas berorientasi segitiga ialah 1/2, fluksnya 2(1/2) = 1.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk medan yang sama pada segitiga A = (2,0,0), B = (0,2,0), C = (0,0,2), integral garis dari AB adalah 4, sedangkan dua ruas lain memberi 0; luas berorientasi komponen z ialah 2, sehingga fluksnya 4. Latihan: kalikan semua koordinat segitiga contoh pertama dengan 2 dan tentukan integralnya. Jawaban: 4, sebab komponen z luas berorientasi menjadi 2.</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada segitiga dengan sisi lurus agar integral tiap ruas dapat dihitung langsung.</p>
<h4>Keterkaitan</h4>
<p>Penghitungan ruas merupakan penerapan integral garis pada batas Stokes; rujukan: Stewart, Clegg, dan Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi ke-9, §16.8.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan integral ruas tanpa mempertahankan urutan titik dan arah lintasan.</p>
</details>

<details>
<summary><h3>E. Kasus batas: verifikasi yang cocok secara kebetulan</h3></summary>

<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan kecocokan hasil yang sah dari pemeriksaan yang tidak cukup teliti.</p>
<h4>Poin bahasan</h4>
<ul><li>Integran yang nol pada sebagian permukaan</li><li>Pemeriksaan per bagian</li><li>Orientasi dan pembatalan kontribusi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesamaan dua hasil tidak membuktikan setiap langkah benar jika kontribusi yang salah saling meniadakan; pemeriksaan per bagian membantu menemukan kesalahan tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk F = ⟨−y, x, 0⟩ pada cakram satuan, curl F = ⟨0,0,2⟩; pemisahan cakram menjadi dua setengah cakram memberi 2π = π + π.</p>
<ol>
<li>Hitung hasil keseluruhan pada cakram: ∬<sub>D</sub> 2 dA = 2π.</li>
<li>Pisahkan D menjadi setengah cakram kanan dan kiri; masing-masing luasnya π/2, sehingga fluks tiap bagian 2(π/2) = π.</li>
<li>Jumlahkan kontribusi π + π = 2π; jika salah satu bagian dihitung dengan normal terbalik, tandanya tidak lagi cocok dan kesalahan terlihat.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk F = ⟨−3y, 3x, 0⟩ pada cakram berjari-jari 2, curl F = ⟨0,0,6⟩; fluks total 24π, sedangkan tiap setengah cakram memberi 12π. Latihan: hitung fluks pada setengah cakram atas berjari-jari 1 untuk medan yang sama. Jawaban: 3π, sebab luas setengah cakram π/2 dan curl bernilai 6.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan tambahan ditujukan untuk menemukan kesalahan lokal, bukan menggantikan pembuktian syarat Teorema Stokes.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan per bagian memperkuat evaluasi integral permukaan; rujukan: Marsden dan Tromba (2012), <em>Vector Calculus</em>, edisi ke-6, §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu kesamaan numerik cukup untuk mengesahkan parameterisasi, orientasi, dan setiap kontribusi lokal.</p>
</details>

</details><details>
<summary><h2>Bab 17: Latihan Aplikasi Lintas Topik: Permukaan, Orientasi, dan Dua Jalur</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak membahas soal permukaan tertutup, yang dibahas pada Buku 28 Bab 11.</p>

<p><strong>Catatan:</strong> Latihan menekankan pemilihan cepat antara integral permukaan dan integral garis melalui Teorema Stokes.</p>

  <details>
  <summary><h3>A. Soal pemilihan permukaan penutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih permukaan penutup yang sederhana dan menjelaskan alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas berupa lintasan tertutup</li>
    <li>Permukaan datar sebagai pilihan efisien</li>
    <li>Perbandingan integral garis dan permukaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika lintasan tertutup C membatasi permukaan berorientasi S, Teorema Stokes menyamakan sirkulasi pada C dengan integral curl pada S; permukaan dipilih agar integrannya dan domainnya sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: ∮<sub>C</sub> F · dr = ∬<sub>S</sub> (∇ × F) · n dS, dengan C = ∂S berorientasi positif. Langkah:</p>
  <ol>
    <li>Kenali lintasan tertutup C dan medan F.</li>
    <li>Pilih S dengan ∂S = C serta normal yang sesuai orientasi.</li>
    <li>Hitung curl dan integral permukaan, lalu nyatakan alasan pemilihan S.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y/2, x/2, 0⟩ dan C lingkaran satuan pada bidang xy berorientasi berlawanan arah jarum jam. Karena ∇ × F = ⟨0,0,1⟩, pilih cakram satuan S; integralnya ∬<sub>S</sub> 1 dA = π. Latihan: untuk F = ⟨−y, x, 0⟩ dan C lingkaran berjari-jari 2 pada bidang xy dengan orientasi sama, tentukan sirkulasi melalui cakram. Jawaban: curl F = ⟨0,0,2⟩, sehingga hasilnya 2(4π) = 8π.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilihan permukaan untuk lintasan tertutup yang diketahui, bukan penentuan batas dari permukaan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep ini berkaitan dengan Subbab B Bab 5 dan Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan lengkung yang rumit padahal cakram datar memiliki batas yang sama dan integran lebih sederhana.</p>

  </details>

  <details>
  <summary><h3>B. Soal orientasi dan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan orientasi normal dan batas agar tanda hasil integral benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan normal dan arah batas</li>
    <li>Kaidah tangan kanan</li>
    <li>Perubahan tanda saat orientasi dibalik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi positif pada batas ∂S ditentukan oleh normal n melalui kaidah tangan kanan; membalik normal sekaligus membalik arah batas dan tanda integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: ∬<sub>S</sub> (∇ × F) · (−n) dS = − ∬<sub>S</sub> (∇ × F) · n dS. Langkah:</p>
  <ol>
    <li>Catat arah normal yang diminta.</li>
    <li>Tentukan arah batas dengan kaidah tangan kanan.</li>
    <li>Hitung integral dan balik tandanya jika orientasi berlawanan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x, 0⟩ pada cakram satuan di bidang xy. Untuk normal ke atas, curl F = ⟨0,0,2⟩ dan integralnya 2π; untuk normal ke bawah hasilnya −2π. Latihan: untuk medan dan cakram yang sama, arahkan normal ke atas dan batas searah jarum jam; tentukan integral garis. Jawaban: orientasi batas berlawanan dengan normal ke atas, sehingga hasilnya −2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Orientasi pada soal dinyatakan secara eksplisit, sehingga subbab ini tidak membahas pemilihan orientasi ketika informasi arah tidak tersedia.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kaidah orientasi permukaan dan Teorema Stokes. Sumber: Strang dan Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan arah batas yang tidak konsisten dengan normal sehingga nilai integral memiliki tanda terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Soal jalur garis versus permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara integral garis dan integral permukaan berdasarkan bentuk perhitungan yang paling sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah segmen pada lintasan</li>
    <li>Kesederhanaan permukaan dan curl</li>
    <li>Perbandingan beban hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk C = ∂S, integral garis dan integral curl pada S bernilai sama; pilihan metode ditentukan oleh kerumitan parametrisasinya, bukan semata-mata jumlah segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: ∮<sub>C</sub> F · dr = ∬<sub>S</sub> (∇ × F) · n dS. Langkah:</p>
  <ol>
    <li>Perkirakan kerumitan integral garis pada setiap segmen C.</li>
    <li>Periksa apakah ada S sederhana dengan batas C dan integran permukaan yang mudah.</li>
    <li>Hitung dengan metode yang lebih ringkas dan pastikan orientasinya cocok.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨0,0,x⟩ dan C adalah tepi persegi 0 ≤ x ≤ 1, 0 ≤ y ≤ 1 pada bidang xy, berorientasi positif. Curl F = ⟨0,−1,0⟩, sehingga pada persegi integral permukaan bernilai 0; integral garis yang terdiri atas empat sisi juga 0. Latihan: F = ⟨−y, x, 0⟩ dan C batas segitiga dengan titik (0,0), (1,0), (0,1), berorientasi positif; hitung melalui permukaan segitiga. Jawaban: curl F = ⟨0,0,2⟩ dan luas segitiga 1/2, sehingga integralnya 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian efisiensi bersifat aljabar dan geometris, bukan perbandingan waktu komputasi secara kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Perbandingan metode menerapkan Teorema Stokes pada batas yang sama. Sumber: Thomas, Weir, dan Hass (2018), <em>Thomas' Calculus</em>, edisi 14, §16.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lintasan dengan banyak segmen selalu lebih mudah melalui permukaan tanpa memeriksa curl dan geometri permukaannya.</p>

  </details>

  <details>
  <summary><h3>D. Soal dengan dua besaran sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sirkulasi dan fluks secara terpisah serta membedakan rumus yang digunakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi pada batas</li>
    <li>Fluks medan pada bidang</li>
    <li>Perbedaan curl dan divergensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi adalah integral garis F · dr dan terkait dengan curl, sedangkan fluks melalui bidang memakai integral F · n dS; keduanya merupakan besaran berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk F = ⟨P,Q,0⟩ pada cakram D di bidang xy, sirkulasi batas ialah ∮<sub>C</sub> (P dx + Q dy) = ∬<sub>D</sub> (Q<sub>x</sub> − P<sub>y</sub>) dA, sedangkan fluks normal ke atas ialah ∬<sub>D</sub> 0 dA. Langkah:</p>
  <ol>
    <li>Hitung Q<sub>x</sub> − P<sub>y</sub> untuk sirkulasi.</li>
    <li>Hitung F · k untuk fluks melalui bidang xy.</li>
    <li>Evaluasi kedua integral dan laporkan dengan nama besaran masing-masing.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x − y, x + 2y, 0⟩ pada cakram satuan berorientasi positif. Sirkulasi bernilai ∬<sub>D</sub>(1 − (−1)) dA = 2π, sedangkan fluks melalui bidang xy adalah 0 karena komponen z medan nol. Latihan: F = ⟨−y, x, 3⟩ pada cakram berjari-jari 2; hitung sirkulasi batas dan fluks ke atas. Jawaban: curl komponen z = 2, maka sirkulasi 2(4π) = 8π; fluks = 3(4π) = 12π.</p>
  <h4>Batas Cakupan</h4>
  <p>Fluks pada subbab ini dibatasi pada bidang xy, sedangkan fluks melalui permukaan lengkung tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membedakan sirkulasi terkait Stokes dari fluks medan melalui permukaan. Sumber: Stewart, Clegg, dan Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar curl dengan divergensi atau melaporkan fluks sebagai sirkulasi.</p>

  </details>

  <details>
  <summary><h3>E. Soal gabungan dan pemeriksaan menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal Stokes dan memeriksa orientasi, syarat, serta kewajaran hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecocokan batas dan orientasi</li>
    <li>Keberlakuan teorema</li>
    <li>Pemeriksaan besar hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan menyeluruh memastikan medan cukup mulus pada permukaan, arah batas cocok dengan normal, dan hasil integral masuk akal terhadap ukuran geometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: ∮<sub>∂S</sub> F · dr = ∬<sub>S</sub> (∇ × F) · n dS. Langkah:</p>
  <ol>
    <li>Pastikan F memiliki turunan kontinu di sekitar S dan ∂S serta tentukan orientasi.</li>
    <li>Hitung curl F dan integralkan komponen normalnya pada permukaan.</li>
    <li>Periksa tanda, syarat teorema, dan besar hasil melalui geometri permukaan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨z,0,0⟩ pada bidang z = 0 di atas cakram x² + y² ≤ 1, dengan normal ke atas. Curl F = ⟨0,1,0⟩, sehingga integral permukaannya 0; pada batas, F = 0 dan integral garis juga 0. Latihan: F = ⟨0,0,x⟩ pada bidang x + y + z = 1 di atas segitiga x ≥ 0, y ≥ 0, x + y ≤ 1; ambil normal ke atas. Tentukan sirkulasi batas. Jawaban: curl F = ⟨0,−1,0⟩ dan n dS = ⟨1,1,1⟩ dxdy, sehingga integran −1; luas proyeksi segitiga 1/2, maka hasil −1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dilakukan secara analitis dan tidak mencakup verifikasi dengan perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum pemilihan permukaan, orientasi, dan penggunaan Teorema Stokes. Sumber: Marsden dan Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema tanpa memastikan kontinuitas medan atau kecocokan orientasi normal dengan batas.</p>

  </details>

</details><details>
<summary><h2>Bab 18: Studi Kasus: Menyelesaikan Integral Sulit dengan Stokes</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada lintasan planar pada bidang miring dan permukaan paraboloid dengan batas lingkaran.</p>
<p><strong>Catatan:</strong> Teorema Stokes mengubah integral garis tertutup yang rumit menjadi integral permukaan yang lebih mudah dihitung.</p>

  <details>
  <summary><h3>A. Membaca soal lintasan kasus</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai apakah integral garis tertutup lebih mudah dihitung melalui permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan bersegmen pada bidang miring</li>
    <li>Medan dengan komponen berpangkat tinggi</li>
    <li>Penilaian beban hitung dan orientasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan <strong>F</strong> dan kurva tertutup berorientasi <em>C</em>, teorema Stokes menyamakan sirkulasi di <em>C</em> dengan fluks curl melalui permukaan <em>S</em> yang berbatasan dengan <em>C</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan dasarnya ialah ∮<sub>C</sub> F·d<strong>r</strong> = ∬<sub>S</sub> (∇×F)·<strong>n</strong> dS, dengan orientasi <em>C</em> sesuai kaidah tangan kanan terhadap <strong>n</strong>.</p>
  <ol>
    <li>Catat medan, persamaan lintasan, titik sudut, dan arah lintasan.</li>
    <li>Perkirakan beban integral garis, khususnya jumlah segmen dan pangkat suku medan.</li>
    <li>Tentukan permukaan pembentang yang batasnya sama dengan <em>C</em>, lalu periksa kesesuaian orientasi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil <strong>F</strong> = ⟨−y/2,x/2,0⟩ dan segitiga berurutan (0,0), (2,0), (0,1) pada bidang <em>xy</em>. Karena ∇×F = ⟨0,0,1⟩, Stokes memberi sirkulasi sama dengan luas segitiga, yaitu (1/2)(2)(1) = 1. Latihan: untuk lingkaran satuan berorientasi positif dan medan yang sama, tentukan sirkulasinya. Jawaban: luas cakram, yaitu π.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus dibatasi pada lintasan tertutup planar dan permukaan pembentang yang cukup halus.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan konsep terkait dengan integral garis dan orientasi pada bab sebelumnya. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih integral garis tanpa membandingkan jumlah hitungan dengan integral permukaan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung curl medan kasus</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung curl dengan benar dan menyederhanakannya sebelum mengintegralkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial silang</li>
    <li>Komponen curl</li>
    <li>Evaluasi medan tiga variabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <strong>F</strong> = ⟨P,Q,R⟩, curl mengukur kecenderungan putar lokal dan ditulis ∇×F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus eksplisitnya ialah ∇×F = ⟨R<sub>y</sub>−Q<sub>z</sub>, P<sub>z</sub>−R<sub>x</sub>, Q<sub>x</sub>−P<sub>y</sub>⟩.</p>
  <ol>
    <li>Tetapkan P, Q, dan R dari komponen medan.</li>
    <li>Hitung enam turunan parsial yang muncul dalam rumus curl.</li>
    <li>Susun tiga komponen curl dan sederhanakan sebelum membentuk fluks.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨x²y,y²z,z²x⟩, diperoleh ∇×F = ⟨0−y²,0−z²,0−x²⟩ = ⟨−y²,−z²,−x²⟩; di (1,2,3), nilainya ⟨−4,−9,−1⟩. Latihan: hitung curl F = ⟨yz,xz,xy⟩. Jawaban: ⟨x−x,y−y,z−z⟩ = ⟨0,0,0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Curl dihitung melalui turunan parsial komponen, tanpa memakai identitas vektor lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Curl menjadi integran utama pada bentuk permukaan teorema Stokes. Sumber: Strang &amp; Herman (2016), <em>Calculus Volume 3</em>, OpenStax, §6.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan turunan parsial sehingga tanda komponen curl berubah.</p>

  </details>

  <details>
  <summary><h3>C. Memilih permukaan penutup kasus</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih permukaan pembentang dan menentukan elemen normal berorientasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang melalui titik-titik lintasan</li>
    <li>Paraboloid berbatas lingkaran</li>
    <li>Proyeksi dan faktor luas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan pembentang <em>S</em> memiliki batas ∂<em>S</em> = <em>C</em>; pilihan praktis memudahkan proyeksi, integran, atau keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk grafik z = f(x,y) dengan orientasi ke atas, elemen normalnya d<strong>S</strong> = ⟨−f<sub>x</sub>,−f<sub>y</sub>,1⟩ dxdy; faktor luasnya √(1+f<sub>x</sub>²+f<sub>y</sub>²).</p>
  <ol>
    <li>Kenali kurva batas dan ajukan permukaan yang memiliki batas tersebut.</li>
    <li>Hitung normal berorientasi serta faktor luas atau proyeksi yang diperlukan.</li>
    <li>Pilih permukaan dengan integran paling sederhana dan cocokkan orientasinya dengan <em>C</em>.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paraboloid z = 4−x²−y² dipotong z = 0 pada lingkaran x²+y² = 4. Permukaan dapat diganti cakram z = 0, dengan normal ke atas ⟨0,0,1⟩ dan luas 4π. Latihan: untuk bidang z = 2x+3y, tentukan elemen normal ke atas dan faktor luas. Jawaban: d<strong>S</strong> = ⟨−2,−3,1⟩ dxdy dan faktor luas √14.</p>
  <h4>Batas Cakupan</h4>
  <p>Pilihan dibatasi pada bidang, cakram, dan grafik permukaan yang dapat diproyeksikan secara tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Pemilihan permukaan menghubungkan orientasi, proyeksi, dan integral fluks. Sumber: Thomas, Weir, &amp; Hass (2018), <em>Thomas’ Calculus</em>, edisi 14, §16.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung faktor luas permukaan grafik padahal komponen normal sudah mencakupnya dalam d<strong>S</strong>.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung hasil dan menafsirkannya</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung fluks curl dan menafsirkan tanda sesuai orientasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral permukaan dengan normal terpilih</li>
    <li>Integrasi pada cakram</li>
    <li>Makna tanda hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai integral permukaan menyatakan sirkulasi bersih pada batasnya, dengan tanda ditentukan oleh pasangan orientasi permukaan dan batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai sirkulasi ialah I = ∮<sub>C</sub> F·d<strong>r</strong> = ∬<sub>S</sub> (∇×F)·<strong>n</strong> dS.</p>
  <ol>
    <li>Substitusikan curl dan elemen normal berorientasi untuk memperoleh integran skalar.</li>
    <li>Evaluasi integral pada daerah proyeksi, dengan batas dan faktor luas yang tepat.</li>
    <li>Tafsirkan tanda relatif terhadap orientasi batas yang ditentukan normal.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y/2,x/2,0⟩ pada lingkaran berjari-jari 2 di bidang z = 0, berorientasi berlawanan arah jarum jam dari atas. Curl-nya ⟨0,0,1⟩, sehingga integralnya ∬<sub>cakram</sub> 1 dA = π(2²) = 4π. Latihan: untuk F = ⟨0,0,x⟩ pada cakram satuan di z = 0 dengan normal ke atas, hitung fluks curl. Jawaban: curl F = ⟨0,−1,0⟩, maka hasilnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Penafsiran hasil hanya mencakup sirkulasi dan orientasi, bukan makna fisik khusus suatu medan.</p>
  <h4>Keterkaitan</h4>
  <p>Teorema mengaitkan fluks curl melalui permukaan dengan sirkulasi pada batasnya. Sumber: Stewart, Clegg, &amp; Watson (2021), <em>Calculus: Early Transcendentals</em>, edisi 9, §16.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan orientasi normal sehingga tanda sirkulasi terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dua jalur dan laporan kasus</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa hasil Stokes dan menyajikan laporan perhitungan yang dapat ditelusuri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan integral garis dan permukaan</li>
    <li>Pemeriksaan orientasi</li>
    <li>Ringkasan hasil dan verifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi membandingkan dua integral yang dijamin sama oleh Stokes, sedangkan laporan mencatat medan, curl, permukaan, orientasi, dan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan utama ialah ∮<sub>C</sub> F·d<strong>r</strong> − ∬<sub>S</sub> (∇×F)·<strong>n</strong> dS = 0.</p>
  <ol>
    <li>Catat medan, hitung curl, dan nyatakan permukaan serta normal terpilih.</li>
    <li>Hitung integral permukaan atau integral garis secara langsung dengan batas yang sama.</li>
    <li>Bandingkan nilai, tanda, dan orientasi; laporkan langkah yang memungkinkan hasil diperiksa.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨−y/2,x/2,0⟩ pada lingkaran satuan berorientasi positif, Stokes memberi ∬<sub>D</sub> 1 dA = π. Secara langsung, parametrikan r(t) = ⟨cos t,sin t,0⟩, 0 ≤ t ≤ 2π; F·r′(t) = 1/2, sehingga integral garis ialah ∫<sub>0</sub><sup>2π</sup> 1/2 dt = π. Latihan: verifikasi dengan Stokes untuk F = ⟨−y,x,0⟩ pada lingkaran satuan berorientasi positif. Jawaban: curl F = ⟨0,0,2⟩, fluks cakram = 2π, sama dengan integral garis.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi langsung hanya dituntut pada contoh sederhana yang parametrisasinya mudah.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi menegaskan kesetaraan integral garis dan integral permukaan dalam teorema Stokes. Sumber: Marsden &amp; Tromba (2012), <em>Vector Calculus</em>, edisi 6, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil akhir tanpa menunjukkan orientasi atau pemeriksaan kesetaraan kedua integral.</p>

  </details>

</details>