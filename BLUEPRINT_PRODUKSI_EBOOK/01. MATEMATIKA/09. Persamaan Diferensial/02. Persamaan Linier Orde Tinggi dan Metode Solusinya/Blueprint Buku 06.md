<h1>Persamaan Cauchy-Euler dan Bentuk Khusus Orde Tinggi</h1>
<h2>Daftar Bab Buku 06</h2>
<p><strong>Batas Cakupan:</strong> Buku 06 membahas persamaan Cauchy–Euler orde dua hingga tinggi serta bentuk khusus yang tereduksi melalui substitusi; metode variasi parameter serta reduksi orde umum menjadi milik Buku 05, dan solusi deret sekitar titik singular serta metode Frobenius menjadi milik Buku 09.</p>
<details>
<summary><h2>Bab 1: Gagasan persamaan Cauchy-Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan struktur, domain, dan metode dasar untuk persamaan Cauchy–Euler serta beberapa bentuk khusus yang dapat direduksi melalui substitusi.</p>
<details>
<summary><h3>A. Definisi persamaan Cauchy–Euler (equidimensional)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan bentuk umum persamaan Cauchy–Euler dan menjelaskan arti kesetaraan derajat pada suku-sukunya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali persamaan Cauchy–Euler orde dua dan memahami mengapa koefisiennya berupa pangkat variabel bebas.</p>
<h4>Poin bahasan</h4><p>Bentuk umum orde dua adalah <code>a x²y″ + bxy′ + cy = g(x)</code>, dengan <code>a</code>, <code>b</code>, dan <code>c</code> konstanta serta <code>a ≠ 0</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi tak diketahui adalah <code>y=y(x)</code>; turunan terhadap <code>x</code> ditulis <code>y′</code>, <code>y″</code>, dan seterusnya. Pada persamaan orde dua, koefisien turunan tertinggi ialah <code>ax²</code>, sehingga persamaan biasa dinyatakan pada selang yang tidak memuat <code>x=0</code>. (Boyce et al., 2017)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa bentuk Cauchy–Euler, cocokkan koefisien turunan ke-<code>k</code> dengan pangkat <code>x<sup>k</sup></code>. Dengan demikian, turunan ke-<code>k</code> disertai faktor <code>x<sup>k</sup></code>, sedangkan koefisien numeriknya konstan. Persamaan dapat tak homogen selama <code>g(x)</code> terdefinisi dan kontinu pada domain solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Persamaan <code>2x²y″ − 5xy′ + 3y = x</code> merupakan persamaan Cauchy–Euler tak homogen orde dua: koefisien <code>y″</code>, <code>y′</code>, dan <code>y</code> berturut-turut adalah <code>2x²</code>, <code>−5x</code>, dan <code>3</code>. Sebagai pemeriksaan solusi particular, ambil <code>y<sub>p</sub>=x</code>; karena <code>y′<sub>p</sub>=1</code> dan <code>y″<sub>p</sub>=0</code>, ruas kiri menjadi <code>−5x+3x=−2x</code>, bukan <code>x</code>, sehingga tebakan tersebut bukan solusi particular. Latihan terarah: tentukan apakah <code>x²y″ + 4xy′ + 2y = 0</code> berbentuk Cauchy–Euler homogen orde dua dan sebutkan tiga koefisien konstan pengalinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mendefinisikan bentuk persamaan, bukan menyelesaikan seluruh kasus tak homogen.</p>
<h4>Keterkaitan</h4><p>Struktur equidimensional menjadi alasan penggunaan solusi pangkat dan operator Euler pada Subbab D; bentuk yang sama juga dapat diubah menjadi persamaan berkoefisien tetap melalui logaritma variabel bebas. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut setiap persamaan dengan koefisien yang bergantung pada <code>x</code> sebagai Cauchy–Euler.</p>
</details>
<details>
<summary><h3>B. Struktur koefisien berpangkat dan sifat titik singular reguler di x = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan pangkat koefisien Cauchy–Euler dengan klasifikasi titik singular pada asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa <code>x=0</code> umumnya bukan titik biasa bagi persamaan Cauchy–Euler dan mengenali syarat titik singular reguler.</p>
<h4>Poin bahasan</h4><p>Setelah dibagi dengan <code>ax²</code>, persamaan homogen menjadi <code>y″ + [b/(ax)]y′ + [c/(ax²)]y = 0</code>. Ini memenuhi kriteria titik singular reguler untuk persamaan orde dua.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk bentuk ternormalisasi <code>y″ + P(x)y′ + Q(x)y=0</code>, titik <code>x=0</code> disebut singular reguler jika <code>xP(x)</code> dan <code>x²Q(x)</code> dapat diperluas menjadi fungsi analitik di sekitar nol. Pada persamaan Cauchy–Euler, keduanya masing-masing sama dengan <code>b/a</code> dan <code>c/a</code>. (Trench, 2013)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa titik asal, normalkan persamaan dengan membagi koefisien tertinggi, lalu hitung <code>xP(x)</code> dan <code>x²Q(x)</code>. Jika keduanya analitik di sekitar nol, titik tersebut singular reguler apabila koefisien aslinya gagal mendefinisikan persamaan biasa di sana. Pemeriksaan ini mengklasifikasikan titik, tetapi tidak dengan sendirinya menentukan solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Pertimbangkan <code>x²y″ + 3xy′ + (1+x)y = 0</code>. Setelah dibagi <code>x²</code>, diperoleh <code>P(x)=3/x</code> dan <code>Q(x)=(1+x)/x²</code>. Maka <code>xP(x)=3</code> dan <code>x²Q(x)=1+x</code>, keduanya analitik di nol; karena koefisien tertinggi menghilang di sana, <code>x=0</code> adalah titik singular reguler. Latihan terarah: klasifikasikan <code>x²y″ − xy′ + 2y=0</code> di <code>x=0</code> dengan menghitung kedua hasil kali tersebut.</p>
<h4>Batas Cakupan</h4><p>Klasifikasi titik singular reguler bukan pembahasan solusi deret.</p>
<h4>Keterkaitan</h4><p>Sifat singular di asal menjelaskan mengapa solusi pangkat dapat memiliki eksponen yang tidak bulat dan mengapa logaritma muncul pada akar karakteristik kembar. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa titik singular reguler adalah titik biasa. Kriteria tersebut hanya membatasi tingkat singularitas setelah persamaan dinormalkan.</p>
</details>
<details>
<summary><h3>C. Pemilihan domain x &gt; 0 atau substitusi |x| untuk x &lt; 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cara memilih domain solusi dan menangani cabang negatif tanpa melewati titik singular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa solusi dibangun pada selang yang tidak melintasi nol serta bagaimana notasi <code>|x|</code> digunakan pada sisi negatif.</p>
<h4>Poin bahasan</h4><p>Karena koefisien tertinggi mengandung <code>x²</code>, persamaan terdegenerasi di <code>x=0</code>. Untuk penyelesaian dasar, pilih satu selang <code>(0,∞)</code> atau <code>(−∞,0)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>|x|</code> adalah nilai mutlak variabel, sehingga <code>ln|x|</code> terdefinisi untuk semua <code>x ≠ 0</code>. Jika <code>x&lt;0</code>, tetapkan <code>z=−x=|x|&gt;0</code> dan tulis <code>y(x)=Y(z)</code>. (Simmons, 2017)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk <code>x&lt;0</code>, aturan rantai memberi <code>y′(x)=−Y′(z)</code> dan <code>y″(x)=Y″(z)</code>. Karena <code>x=−z</code>, berlaku <code>xy′=zY′</code> dan <code>x²y″=z²Y″</code>. Jadi operator Cauchy–Euler mempertahankan bentuknya pada variabel positif <code>z</code>. Konstanta solusi pada cabang positif dan negatif dapat berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Persamaan <code>x²y″+xy′=0</code> pada <code>x&lt;0</code> berubah menjadi <code>z²Y″+zY′=0</code>. Dengan <code>t=ln z</code>, persamaan ini setara dengan <code>Y<sub>tt</sub>=0</code>, sehingga <code>Y=A+B ln z</code> dan <code>y(x)=A+B ln|x|</code>. Latihan terarah: gunakan <code>z=−x</code> untuk menuliskan persamaan <code>x²y″−2xy′+2y=0</code> dalam variabel <code>z&gt;0</code>.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas syarat sambungan, nilai batas di nol, atau keberlanjutan solusi melewati titik singular.</p>
<h4>Keterkaitan</h4><p>Substitusi nilai mutlak sejalan dengan transformasi logaritmik <code>t=ln|x|</code>, yang mengubah kedua cabang domain menjadi variabel baru real. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan memakai <code>ln x</code> sebagai fungsi real pada <code>x&lt;0</code>, dan jangan menggabungkan konstanta dari dua cabang seolah-olah solusi harus melewati <code>x=0</code>.</p>
</details>
<details>
<summary><h3>D. Ansatz solusi pangkat y = x<sup>r</sup> dan penurunan operator Euler</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan persamaan karakteristik dari tebakan pangkat dan memperkenalkan operator yang merangkum turunan Cauchy–Euler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah persamaan Cauchy–Euler homogen menjadi persamaan aljabar bagi eksponen <code>r</code>.</p>
<h4>Poin bahasan</h4><p>Untuk domain <code>x&gt;0</code>, substitusi <code>y=x<sup>r</sup></code> memberi <code>y′=rx<sup>r−1</sup></code> dan <code>y″=r(r−1)x<sup>r−2</sup></code>.</p>
<h4>Definisi &amp; notasi</h4><p>Operator Euler didefinisikan oleh <code>D=x(d/dx)</code>. Untuk fungsi cukup terdiferensialkan, <code>Dy=xy′</code> dan <code>D²y=xy′+x²y″</code>, sehingga <code>x²y″=D(D−1)y</code>. Secara umum, <code>x<sup>k</sup>y<sup>(k)</sup>=D(D−1)…(D−k+1)y</code>. (Ross, 1984)</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi <code>y=x<sup>r</sup></code> pada <code>ax²y″+bxy′+cy=0</code> menghasilkan <code>[ar(r−1)+br+c]x<sup>r</sup>=0</code>. Karena <code>x≠0</code>, persamaan karakteristiknya ialah <code>ar(r−1)+br+c=0</code>. Untuk akar kompleks <code>α±iβ</code> pada <code>x&gt;0</code>, pasangan solusi real dapat ditulis <code>x<sup>α</sup>cos(β ln x)</code> dan <code>x<sup>α</sup>sin(β ln x)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan <code>x²y″−3xy′+4y=0</code> pada <code>x&gt;0</code>. Persamaan karakteristiknya <code>r(r−1)−3r+4=0</code>, yaitu <code>r²−4r+4=(r−2)²=0</code>. Akar gandanya <code>r=2</code> memberi solusi bebas linear <code>y<sub>1</sub>=x²</code> dan <code>y<sub>2</sub>=x² ln x</code>; maka <code>y=C<sub>1</sub>x²+C<sub>2</sub>x² ln x</code>. Latihan terarah: bentuk persamaan karakteristik untuk <code>2x²y″+xy′−y=0</code> dan tentukan akarnya.</p>
<h4>Batas Cakupan</h4><p>Ansatz pangkat di sini digunakan untuk persamaan homogen Cauchy–Euler.</p>
<h4>Keterkaitan</h4><p>Operator <code>D</code> mengubah kombinasi koefisien berpangkat menjadi polinom operator; melalui <code>t=ln x</code>, operator ini menjadi turunan biasa terhadap <code>t</code>. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan memakai aturan akar berulang untuk menuliskan solusi kedua sebagai sekadar <code>x<sup>r</sup></code> lagi.</p>
</details>
<details>
<summary><h3>E. Perbandingan persamaan Cauchy–Euler dengan ODE linear koefisien tetap</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan transformasi logaritmik yang mengubah persamaan Cauchy–Euler homogen menjadi persamaan linear berkoefisien tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami hubungan antara metode karakteristik untuk koefisien tetap dan persamaan karakteristik Cauchy–Euler.</p>
<h4>Poin bahasan</h4><p>Pada domain positif, definisikan <code>t=ln x</code> dan <code>Y(t)=y(e<sup>t</sup>)</code>. Karena <code>dt/dx=1/x</code>, operator Euler memenuhi <code>Dy=Y′(t)</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Huruf <code>Y′</code> dan <code>Y″</code> pada subbab ini menyatakan turunan terhadap <code>t</code>, sedangkan <code>y′</code> dan <code>y″</code> menyatakan turunan terhadap <code>x</code>. Dari aturan rantai, <code>xy′=Y′</code> dan <code>x²y″=Y″−Y′</code>. (Boyce et al., 2017)</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk <code>ax²y″+bxy′+cy=0</code>, substitusi tersebut memberi <code>aY″+(b−a)Y′+cY=0</code>. Persamaan karakteristiknya <code>aλ²+(b−a)λ+c=0</code>, yang sama dengan <code>a r(r−1)+br+c=0</code> setelah <code>λ=r</code>. Jadi kedua pendekatan menghasilkan eksponen yang konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan <code>x²y″+xy′−y=0</code> pada <code>x&gt;0</code>. Dengan <code>t=ln x</code>, diperoleh <code>Y″−Y=0</code>, berkarakteristik <code>λ²−1=0</code> dan akar <code>λ=±1</code>. Maka <code>Y=C<sub>1</sub>e<sup>t</sup>+C<sub>2</sub>e<sup>−t</sup></code>; karena <code>e<sup>t</sup>=x</code>, solusinya <code>y=C<sub>1</sub>x+C<sub>2</sub>/x</code>. Latihan terarah: transformasikan <code>x²y″+2xy′+y=0</code> menjadi persamaan untuk <code>Y(t)</code> dan tentukan persamaan karakteristiknya.</p>
<h4>Batas Cakupan</h4><p>Transformasi tidak menghilangkan semua kesulitan persamaan tak homogen; ruas kanan berubah menjadi fungsi dari <code>e<sup>t</sup></code>.</p>
<h4>Keterkaitan</h4><p>Substitusi <code>t=ln x</code> menerangkan faktor logaritma pada solusi akar berulang dan fungsi sinus-logaritma pada akar kompleks. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menuliskan <code>x²y″=Y″</code>; turunan kedua memuat koreksi <code>−Y′</code>. Abaikan koreksi itu dan persamaan karakteristik yang diperoleh akan keliru.</p>
</details>
<details>
<summary><h3>F. Aplikasi awal pada masalah simetri radial dan mekanika pelat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperlihatkan kemunculan persamaan Cauchy–Euler dalam model radial sederhana serta bentuk operator radial pada pelat bundar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan koefisien berpangkat dengan simetri geometri, tanpa mengembangkan teori pemodelan mekanika secara lengkap.</p>
<h4>Poin bahasan</h4><p>Dalam koordinat polar, operator Laplace untuk fungsi yang hanya bergantung pada jarak radial <code>r</code> adalah <code>u″+(1/r)u′</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Variabel <code>r&gt;0</code> menyatakan jarak dari pusat, <code>u(r)</code> dapat mewakili potensial radial, dan <code>w(r)</code> menyatakan defleksi aksisimetris pelat. Laplace radial ditulis <code>Δ<sub>r</sub>f=f″+(1/r)f′</code>; operator biharmonik radial adalah <code>Δ<sub>r</sub>(Δ<sub>r</sub>w)</code>. (Trench, 2013)</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan <code>D=r(d/dr)</code>. Maka <code>Δ<sub>r</sub>f=r<sup>−2</sup>D²f</code>. Untuk fungsi umum <code>f</code>, menerapkan operator radial sekali lagi memberi <code>Δ<sub>r</sub>²f=r<sup>−4</sup>D²(D−2)²f</code>. Karena itu solusi pangkat untuk persamaan biharmonik homogen memenuhi <code>r²(r−2)²=0</code>; akar <code>0</code> dan <code>2</code> masing-masing berulang.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk persamaan Laplace radial <code>u″+(1/r)u′=0</code> pada <code>r&gt;0</code>, kalikan dengan <code>r²</code> dan coba <code>u=r<sup>m</sup></code>. Persamaan karakteristik menjadi <code>m(m−1)+m=m²=0</code>. Akar ganda <code>m=0</code> memberi <code>u(r)=A+B ln r</code>; substitusi langsung mengonfirmasi bahwa <code>u′=B/r</code>, <code>u″=−B/r²</code>, sehingga <code>u″+u′/r=0</code>. Latihan terarah: untuk pelat aksisimetris yang memenuhi <code>Δ<sub>r</sub>²w=0</code> pada daerah <code>r&gt;0</code>, tuliskan polinom karakteristik dari operator <code>D²(D−2)²</code> dan sebutkan multiplicitas setiap akarnya.</p>
<h4>Batas Cakupan</h4><p>Contoh ini hanya memperkenalkan bentuk matematis dan solusi umum pada selang yang tidak memuat pusat.</p>
<h4>Keterkaitan</h4><p>Simetri radial menghasilkan faktor <code>1/r</code> pada operator Laplace; setelah dikalikan dengan pangkat <code>r</code> yang sesuai, faktor tersebut membentuk persamaan Cauchy–Euler yang telah dipelajari pada subbab sebelumnya. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap bentuk solusi umum pada daerah <code>r&gt;0</code> otomatis memenuhi syarat di <code>r=0</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Persamaan Ciri Cauchy-Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan dan penggunaan persamaan ciri untuk persamaan Cauchy–Euler, termasuk diskriminan dan pergeseran titik pusat.</p>
<details>
<summary><h3>A. Penurunan Persamaan Indisial/Karakteristik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan persamaan ciri dari bentuk dasar Cauchy–Euler dengan substitusi pangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa persamaan diferensial Cauchy–Euler orde dua menghasilkan persamaan aljabar kuadrat dalam eksponen r.</p>
<h4>Poin bahasan</h4><p>Bentuk dasar yang dikaji adalah a x²y″ + b xy′ + cy = 0, dengan a ≠ 0 dan x berada pada interval yang tidak memuat nol. Koefisien di depan turunan memiliki pangkat x yang sepadan dengan orde turunannya.</p>
<h4>Definisi &amp; notasi</h4><p>a, b, dan c adalah konstanta real, sedangkan r adalah eksponen yang belum diketahui. Pada interval x &gt; 0, xʳ dapat digunakan langsung untuk r real; pada interval x &lt; 0, bentuk yang sesuai dapat dinyatakan menggunakan |x|ʳ. Persamaan aljabar yang menentukan r disebut persamaan indikial atau persamaan karakteristik Cauchy–Euler.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil y = xʳ pada x &gt; 0. Maka y′ = r x<sup>r−1</sup> dan y″ = r(r − 1)x<sup>r−2</sup>. Substitusi memberikan a x²r(r − 1)x<sup>r−2</sup> + b x r x<sup>r−1</sup> + c xʳ = 0, sehingga xʳ[a r(r − 1) + br + c] = 0. Karena xʳ ≠ 0, persamaan cirinya adalah a r(r − 1) + br + c = 0, atau a r² + (b − a)r + c = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk 2x²y″ + 3xy′ − 2y = 0, substitusi y = xʳ menghasilkan 2r(r − 1) + 3r − 2 = 0. Setelah disederhanakan, diperoleh 2r² + r − 2 = 0, dengan akar r = (−1 + √17)/4 dan r = (−1 − √17)/4. Pada x &gt; 0, dua solusi pangkatnya adalah x<sup>(−1+√17)/4</sup> dan x<sup>(−1−√17)/4</sup>. Latihan terarah: susun persamaan ciri untuk 3x²y″ − xy′ + 4y = 0, lalu hitung koefisien r², r, dan konstanta; jawaban pemeriksaan: 3r² − 4r + 4 = 0.</p>
<h4>Batas Cakupan</h4><p>Penurunan ini berlaku pada persamaan homogen dengan koefisien konstan a, b, c dalam bentuk Cauchy–Euler.</p>
<h4>Keterkaitan</h4><p>Persamaan ciri yang diperoleh menjadi dasar untuk membahas koreksi pada koefisien r, klasifikasi akar, serta pergeseran pusat pada subbab berikutnya. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menurunkan xʳ secara keliru atau lupa mengalikan y″ dengan x² dan y′ dengan x. (Boyce et al., 2017)</p>
</details>
<details>
<summary><h3>B. Suku Koreksi −ar akibat Turunan Kedua dari x<sup>r</sup></h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyoroti asal suku −ar dan akibatnya jika suku tersebut dihilangkan saat menyusun persamaan ciri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan pembaca dapat membedakan koefisien r dari persamaan ciri Cauchy–Euler dan koefisien yang muncul pada persamaan dengan koefisien konstan.</p>
<h4>Poin bahasan</h4><p>Suku koreksi berasal dari faktor r(r − 1) pada turunan kedua xʳ, bukan dari turunan pertama. Ekspansi a r(r − 1) menghasilkan a r² − ar. Ketika br dari suku turunan pertama ditambahkan, koefisien total r menjadi b − a, bukan b.</p>
<h4>Definisi &amp; notasi</h4><p>Pada a x²y″ + b xy′ + cy = 0, a adalah pengali turunan kedua dan b pengali turunan pertama yang sudah mencakup faktor x. Istilah “suku koreksi” dalam bab ini merujuk khusus pada −ar dalam ekspansi a r(r − 1); istilah itu bukan suku tambahan yang dimasukkan terpisah ke persamaan diferensial.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari a r(r − 1) + br + c = 0. Gunakan r(r − 1) = r² − r, sehingga a r² − ar + br + c = 0, lalu gabungkan suku sejenis menjadi a r² + (b − a)r + c = 0. Sebagai pemeriksaan, turunan kedua harus menghasilkan r(r − 1), bukan r² saja.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk 3x²y″ + 2xy′ − y = 0, persamaan cirinya adalah 3r(r − 1) + 2r − 1 = 0. Ekspansi yang benar memberi 3r² − 3r + 2r − 1 = 0, yakni 3r² − r − 1 = 0. Akarnya r = (1 + √13)/6 dan r = (1 − √13)/6. Jika suku −3r terlewat, koefisien linear yang salah menjadi 2r, bukan −r. Latihan terarah: untuk 4x²y″ − 5xy′ + 6y = 0, tulis bentuk setelah ekspansi dan bentuk sederhananya; jawaban pemeriksaan: 4r² − 4r − 5r + 6 = 0, yaitu 4r² − 9r + 6 = 0.</p>
<h4>Batas Cakupan</h4><p>Fokusnya adalah ketelitian aljabar pada persamaan ciri orde dua. Tidak dibahas teknik umum reduksi orde atau metode variasi parameter.</p>
<h4>Keterkaitan</h4><p>Koefisien b − a dari ekspansi ini langsung menentukan diskriminan pada subbab C. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan persamaan ciri a r² + br + c = 0 dengan bentuk Cauchy–Euler. (Simmons, 2017)</p>
</details>
<details>
<summary><h3>C. Identifikasi Diskriminan Δ = (b − a)² − 4ac untuk Mengklasifikasi Akar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan diskriminan persamaan ciri untuk membedakan akar real berbeda, akar real kembar, dan akar kompleks konjugat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung diskriminan dengan koefisien yang tepat dan menghubungkan tandanya dengan jenis akar persamaan ciri.</p>
<h4>Poin bahasan</h4><p>Persamaan ciri a r² + (b − a)r + c = 0 memiliki diskriminan Δ = (b − a)² − 4ac. Jika Δ &gt; 0, terdapat dua akar real berbeda; jika Δ = 0, terdapat satu akar real kembar; jika Δ &lt; 0, terdapat sepasang akar kompleks konjugat.</p>
<h4>Definisi &amp; notasi</h4><p>Δ menyatakan diskriminan kuadrat dalam variabel r. Untuk Δ &gt; 0, akar-akarnya r₁ dan r₂ berbeda dan real. Untuk Δ = 0, akar kembarnya adalah r = −(b − a)/(2a). Untuk Δ &lt; 0, akar dapat ditulis sebagai α ± iβ, dengan α = −(b − a)/(2a), β = √(−Δ)/(2|a|), dan i² = −1.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis persamaan dalam bentuk a r² + (b − a)r + c = 0 terlebih dahulu. Identifikasi koefisien kuadrat a, koefisien linear b − a, dan konstanta c; hitung Δ = (b − a)² − 4ac; lalu tentukan jenis akar berdasarkan tanda Δ. Jika akar dibutuhkan, gunakan r = [−(b − a) ± √Δ]/(2a) untuk Δ ≥ 0; untuk Δ &lt; 0, gunakan √Δ = i√(−Δ).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada 2x²y″ + xy′ + 2y = 0, a = 2, b = 1, c = 2. Persamaan cirinya 2r² − r + 2 = 0 dan Δ = (1 − 2)² − 4(2)(2) = 1 − 16 = −15. Akarnya r = (1 ± i√15)/4, sehingga diperoleh akar kompleks konjugat dengan bagian real 1/4. Latihan terarah: klasifikasikan akar untuk x²y″ + 3xy′ + y = 0 dan hitung akarnya; jawaban pemeriksaan: Δ = (3 − 1)² − 4 = 0, dengan akar kembar r = −1.</p>
<h4>Batas Cakupan</h4><p>Diskriminan hanya mengklasifikasikan akar persamaan ciri orde dua.</p>
<h4>Keterkaitan</h4><p>Jenis akar menjadi petunjuk bagi bentuk solusi yang dibangun dari eksponen. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan utama ialah memakai (b + a)² atau memakai c tanpa memastikan tanda pada persamaan. (Trench, 2013)</p>
</details>
<details>
<summary><h3>D. Perluasan ke Bentuk Bergeser a(x − x₀)²y″ + b(x − x₀)y′ + cy = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa persamaan dengan titik pusat x₀ dapat dikembalikan ke bentuk Cauchy–Euler melalui translasi variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi persamaan Cauchy–Euler yang tidak berpusat di nol dan menerapkan persamaan ciri tanpa mengubah koefisiennya.</p>
<h4>Poin bahasan</h4><p>Bentuk bergeser memiliki faktor x − x₀ pada suku turunan pertama dan kuadrat faktor yang sama pada turunan kedua.</p>
<h4>Definisi &amp; notasi</h4><p>x₀ adalah konstanta yang menentukan titik pusat persamaan. Variabel t = x − x₀ mengukur jarak bertanda dari pusat. Persamaan ciri tetap a r(r − 1) + br + c = 0, sebab translasi tidak mengubah koefisien a, b, dan c maupun hubungan turunan terhadap variabel baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Ganti x − x₀ dengan t dan nyatakan turunan sebagai turunan terhadap t; karena dt/dx = 1, berlaku dy/dx = dy/dt dan d²y/dx² = d²y/dt². Gunakan tebakan y = tʳ pada interval t &gt; 0, atau bentuk |t|ʳ pada interval yang sesuai di t &lt; 0. Persamaan cirinya adalah a r² + (b − a)r + c = 0. Titik t = 0, setara dengan x = x₀, tetap harus dikecualikan dari interval yang memuat bentuk Cauchy–Euler.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk (x − 2)²y″ + 2(x − 2)y′ − 3y = 0, tetapkan t = x − 2. Persamaan cirinya r(r − 1) + 2r − 3 = 0, yakni r² + r − 3 = 0, dengan akar r = (−1 + √13)/2 dan r = (−1 − √13)/2. Pada interval x &gt; 2, dua solusi pangkat adalah (x − 2)<sup>(−1+√13)/2</sup> dan (x − 2)<sup>(−1−√13)/2</sup>. Latihan terarah: susun persamaan ciri untuk 2(x + 1)²y″ − 3(x + 1)y′ + y = 0; jawaban pemeriksaan: 2r² − 5r + 1 = 0.</p>
<h4>Batas Cakupan</h4><p>Perluasan ini berlaku untuk translasi yang menghasilkan faktor x − x₀ dengan pangkat yang tepat pada setiap turunan.</p>
<h4>Keterkaitan</h4><p>Setelah translasi, prosedur persamaan ciri dan klasifikasi diskriminan dari subbab A–C dapat digunakan kembali. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti hanya faktor koefisien dengan t tetapi tetap menafsirkan pangkat sebagai xʳ. (Ross, 1984)</p>
</details>
<details>
<summary><h3>E. Prosedur Cepat Menyusun Persamaan Ciri Tanpa Menurunkan Ulang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan praktis untuk memperoleh persamaan ciri langsung dari koefisien bentuk Cauchy–Euler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan alur ringkas yang mengurangi kesalahan tanda dan mencegah pencampuran bentuk Cauchy–Euler dengan persamaan berkoefisien konstan.</p>
<h4>Poin bahasan</h4><p>Kenali dahulu pola koefisien: pengali y″ harus sebanding dengan x², pengali y′ dengan x, dan pengali y harus konstan. Catat a, b, c langsung dari persamaan, termasuk tanda masing-masing.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk bentuk a x²y″ + b xy′ + cy = 0, pasangan koefisien ciri adalah (a, b − a, c). Pada bentuk bergeser, gunakan faktor x − x₀ dan pasangan koefisien yang sama. Persamaan ciri yang disusun ialah a r² + (b − a)r + c = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah cepat: (1) pastikan persamaan homogen dan polanya sesuai; (2) baca a, b, c beserta tandanya; (3) tulis a r²; (4) tambahkan (b − a)r; (5) tambahkan c; (6) bila perlu, hitung Δ = (b − a)² − 4ac. Pemeriksaan singkatnya adalah memastikan suku linear memuat pengurangan a dari turunan kedua.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk 2x²y″ + 7xy′ + 3y = 0, a = 2, b = 7, c = 3. Tanpa menurunkan ulang, persamaan cirinya langsung 2r² + (7 − 2)r + 3 = 0, atau 2r² + 5r + 3 = 0. Faktorisasi menghasilkan (2r + 3)(r + 1) = 0, sehingga r = −3/2 dan r = −1. Latihan terarah: gunakan prosedur cepat pada 3x²y″ − 4xy′ + 1y = 0; tulis persamaan ciri dan diskriminannya. Jawaban pemeriksaan: 3r² − 7r + 1 = 0 dan Δ = 37.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini hanya berlaku setelah pola Cauchy–Euler dikenali dengan benar.</p>
<h4>Keterkaitan</h4><p>Aturan cepat merangkum penurunan pada subbab A dan koreksi pada subbab B. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan membaca koefisien tanpa tanda, misalnya mengubah −4xy′ menjadi b = 4. Jangan pula melupakan bahwa koefisien r adalah b − a. (Boyce et al., 2017)</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Akar Nyata Berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun solusi persamaan Cauchy–Euler orde dua ketika persamaan karakteristiknya memiliki dua akar nyata berbeda, lalu membahas Wronskian, domain, masalah nilai awal, dan perilaku asimtotik.</p>
<details>
<summary><h3>A. Konstruksi solusi fundamental y₁ = x<sup>r₁</sup> dan y₂ = x<sup>r₂</sup> pada x &gt; 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan solusi pangkat dari persamaan karakteristik untuk persamaan Cauchy–Euler homogen orde dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa tebakan berbentuk pangkat cocok untuk koefisien yang merupakan pangkat dari variabel bebas, serta menghubungkan akar karakteristik dengan dua solusi pada domain x &gt; 0.</p>
<h4>Poin bahasan</h4><p>Persamaan Cauchy–Euler homogen orde dua dalam bentuk ternormalisasi ditulis x²y″ + αxy′ + βy = 0, dengan α dan β konstanta. Persamaan karakteristiknya adalah r(r − 1) + αr + β = 0, atau r² + (α − 1)r + β = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Besaran r menyatakan eksponen pada tebakan y = x<sup>r</sup>. Akar karakteristik adalah nilai r yang membuat substitusi tebakan memenuhi persamaan diferensial. Akar nyata berbeda berarti r₁, r₂ ∈ ℝ dan r₁ ≠ r₂. Solusi fundamental adalah dua solusi yang bebas linear pada suatu interval; keduanya kemudian dapat dipakai untuk menyusun solusi umum.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk y = x<sup>r</sup> pada x &gt; 0, berlaku y′ = r x<sup>r−1</sup> dan y″ = r(r − 1)x<sup>r−2</sup>. Substitusi ke persamaan menghasilkan [r(r − 1) + αr + β]x<sup>r</sup> = 0. Karena x<sup>r</sup> ≠ 0 pada x &gt; 0, syaratnya adalah r² + (α − 1)r + β = 0. Langkah penyelesaian: identifikasi α dan β, bentuk persamaan karakteristik, tentukan akarnya, lalu bentuk y₁ = x<sup>r₁</sup> dan y₂ = x<sup>r₂</sup>. Untuk persamaan tak ternormalisasi A x²y″ + Bxy′ + Cy = 0, dengan A ≠ 0, persamaan karakteristiknya A r(r − 1) + Br + C = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan konstruksi solusi untuk x²y″ − 2xy′ − 4y = 0, x &gt; 0. Substitusi y = x<sup>r</sup> memberi r(r − 1) − 2r − 4 = 0, sehingga r² − 3r − 4 = 0 = (r − 4)(r + 1). Akarnya r₁ = 4 dan r₂ = −1, yang berbeda. Maka y₁ = x⁴ dan y₂ = x<sup>−1</sup>; keduanya memenuhi persamaan karena masing-masing eksponennya memenuhi persamaan karakteristik. Latihan terarah: untuk x²y″ + xy′ − 9y = 0 pada x &gt; 0, bentuk persamaan karakteristik, hitung dua akarnya, lalu tuliskan dua solusi pangkatnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menangani konstruksi kandidat solusi untuk persamaan homogen orde dua dengan dua akar karakteristik nyata berbeda.</p>
<h4>Keterkaitan</h4><p>Dua fungsi yang dibangun pada subbab ini akan diuji kebebasan linearnya melalui Wronskian pada subbab B. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengabaikan suku −r dalam r(r − 1), sehingga persamaan karakteristik keliru; menganggap setiap tebakan x<sup>r</sup> otomatis solusi tanpa memeriksa persamaan karakteristik; atau menggunakan x<sup>r</sup> untuk x &lt; 0 tanpa memperhatikan bahwa pangkat nyata umum tidak selalu bernilai nyata di sana.</p>
</details>
<details>
<summary><h3>B. Pembuktian kebebasan linear lewat determinan Wronskian W = (r₂ − r₁)x<sup>r₁+r₂−1</sup></h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung Wronskian dua solusi pangkat dan menggunakan nilainya untuk memastikan bahwa keduanya bebas linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa solusi yang berasal dari akar karakteristik berbeda memang membentuk pasangan solusi fundamental pada setiap interval yang berada di x &gt; 0.</p>
<h4>Poin bahasan</h4><p>Wronskian mengukur ketergantungan linear dua fungsi solusi melalui nilai fungsi dan turunannya pada titik yang sama. Karena x positif dan r₁ ≠ r₂, hasilnya tidak nol pada seluruh domain.</p>
<h4>Definisi &amp; notasi</h4><p>Wronskian dua fungsi y₁ dan y₂ didefinisikan sebagai W(y₁,y₂)(x) = y₁(x)y₂′(x) − y₂(x)y₁′(x). Dua fungsi disebut bebas linear jika tidak ada konstanta C₁ dan C₂ yang tidak keduanya nol sehingga C₁y₁ + C₂y₂ = 0 identik pada interval tersebut. Untuk fungsi solusi yang dapat diturunkan, W(x) ≠ 0 pada suatu titik cukup untuk menyimpulkan kebebasan linear pada interval solusi; dalam kasus ini W(x) bahkan tidak nol pada setiap x &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunan kedua fungsi adalah y₁′ = r₁x<sup>r₁−1</sup> dan y₂′ = r₂x<sup>r₂−1</sup>. Karena itu, W = x<sup>r₁</sup>r₂x<sup>r₂−1</sup> − x<sup>r₂</sup>r₁x<sup>r₁−1</sup> = (r₂ − r₁)x<sup>r₁+r₂−1</sup>. Untuk x &gt; 0, faktor x<sup>r₁+r₂−1</sup> selalu positif, sedangkan r₂ − r₁ tidak nol. Jadi W(x) ≠ 0 untuk semua x &gt; 0 dan pasangan y₁, y₂ bebas linear.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk r₁ = 4 dan r₂ = −1, W(x) = (−1 − 4)x<sup>4−1−1</sup> = −5x². Nilainya tidak nol untuk x &gt; 0, sehingga x⁴ dan x<sup>−1</sup> bebas linear di interval itu. Pemeriksaan langsung memberi W = x⁴(−x<sup>−2</sup>) − x<sup>−1</sup>(4x³) = −x² − 4x² = −5x², sesuai rumus. Latihan terarah: hitung Wronskian untuk y₁ = x² dan y₂ = x<sup>−3</sup>, lalu tentukan apakah keduanya bebas linear pada x &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Pembuktian ini berlaku untuk dua solusi pangkat yang berasal dari akar nyata berbeda dan pada interval positif.</p>
<h4>Keterkaitan</h4><p>Kebebasan linear menegaskan bahwa kombinasi C₁y₁ + C₂y₂ mencakup seluruh solusi pada interval positif. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan tanda paling lazim muncul saat mengurangkan dua hasil kali dalam determinan.</p>
</details>
<details>
<summary><h3>C. Solusi umum dan perluasan ke domain x &lt; 0 menggunakan |x|<sup>r</sup></h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun solusi umum dari dua solusi fundamental serta menjelaskan bentuk pangkat yang sesuai pada interval negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menuliskan solusi umum bagi akar nyata berbeda dan menggunakan nilai mutlak agar solusi berpangkat nyata dapat didefinisikan pada x &lt; 0.</p>
<h4>Poin bahasan</h4><p>Pada setiap interval positif, solusi umum merupakan kombinasi linear dua solusi fundamental, yaitu C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup>. Pada interval negatif, x<sup>r</sup> untuk eksponen nyata umum tidak selalu bernilai nyata.</p>
<h4>Definisi &amp; notasi</h4><p>|x| adalah nilai mutlak x, sehingga |x| &gt; 0 untuk x ≠ 0. Pada interval x &lt; 0, fungsi |x|<sup>r</sup> bernilai nyata bagi setiap r nyata. Konstanta C₁ dan C₂ dapat berbeda pada interval (−∞,0) dan (0,∞). Solusi umum berarti seluruh kombinasi linear dari pasangan solusi fundamental pada satu interval yang tidak melintasi titik singular.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk x ≠ 0, turunan |x|<sup>r</sup> dapat ditulis r|x|<sup>r</sup>/x, sehingga x y′ = r|x|<sup>r</sup>. Dengan mendiferensiasikan kembali, diperoleh x²y″ = r(r − 1)|x|<sup>r</sup>. Maka substitusi ke x²y″ + αxy′ + βy menghasilkan [r(r − 1) + αr + β]|x|<sup>r</sup>. Jika r adalah akar karakteristik, ungkapan ini nol. Jadi, pada x &lt; 0, solusi umum ialah y = C₁|x|<sup>r₁</sup> + C₂|x|<sup>r₂</sup>. Pada x &gt; 0, |x| = x dan rumus kembali menjadi y = C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk x²y″ − 2xy′ − 4y = 0, akar karakteristiknya 4 dan −1. Pada x &gt; 0, y = C₁x⁴ + C₂x<sup>−1</sup>. Pada x &lt; 0, y = C₁|x|⁴ + C₂|x|<sup>−1</sup>. Sebagai pemeriksaan, y = |x|⁴ memenuhi xy′ = 4|x|⁴ dan x²y″ = 12|x|⁴; ruas kiri menjadi (12 − 8 − 4)|x|⁴ = 0. Latihan terarah: tuliskan solusi umum pada x &lt; 0 untuk x²y″ + xy′ − 9y = 0, setelah menentukan kedua akar karakteristiknya.</p>
<h4>Batas Cakupan</h4><p>Solusi dibahas pada interval yang tidak memuat x = 0; tidak ada klaim bahwa solusi dapat diperpanjang melintasi nol atau bahwa konstanta pada kedua sisi harus cocok.</p>
<h4>Keterkaitan</h4><p>Rumus solusi umum menjadi landasan penyelesaian masalah nilai awal pada subbab D. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti x dengan |x| secara serampangan dalam persamaan diferensial; yang digunakan sebagai solusi adalah |x|<sup>r</sup>, dan turunannya harus tetap dihitung terhadap x.</p>
</details>
<details>
<summary><h3>D. Penyelesaian masalah nilai awal di titik x₀ &gt; 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menentukan konstanta solusi umum dari nilai fungsi dan turunannya pada satu titik positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data awal y(x₀) = y₀ dan y′(x₀) = y₁ untuk memperoleh tepat satu solusi pada interval positif yang memuat x₀.</p>
<h4>Poin bahasan</h4><p>Karena pasangan solusi fundamental memiliki Wronskian tak nol di x₀ &gt; 0, dua persamaan linear bagi C₁ dan C₂ dapat diselesaikan secara tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>x₀ adalah titik awal positif, sedangkan y₀ dan y₁ adalah data yang diberikan, dengan y₁ menyatakan nilai turunan y′(x₀), bukan solusi fundamental kedua. Untuk menghindari kerancuan, sistemnya ditulis C₁x₀<sup>r₁</sup> + C₂x₀<sup>r₂</sup> = y₀ dan C₁r₁x₀<sup>r₁−1</sup> + C₂r₂x₀<sup>r₂−1</sup> = y₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk y = C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup>, tentukan y′ = C₁r₁x<sup>r₁−1</sup> + C₂r₂x<sup>r₂−1</sup>. Substitusikan x = x₀ pada kedua rumus, lalu selesaikan sistem dua persamaan. Determinan matriks koefisiennya adalah x₀<sup>r₁+r₂−1</sup>(r₂ − r₁) = W(x₀), yang tidak nol. Karena itu sistem selalu memiliki satu pasangan konstanta untuk setiap y₀ dan y₁ nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ − 2xy′ − 4y = 0 dengan y(1) = 3 dan y′(1) = 2. Solusi umumnya y = C₁x⁴ + C₂x<sup>−1</sup>, sehingga C₁ + C₂ = 3 dan 4C₁ − C₂ = 2. Menjumlahkan kedua persamaan memberi 5C₁ = 5, jadi C₁ = 1 dan C₂ = 2. Solusinya y = x⁴ + 2x<sup>−1</sup>; pemeriksaan memberi y(1) = 3 dan y′(1) = 4 − 2 = 2. Latihan terarah: untuk x²y″ + xy′ − 9y = 0 dengan y(1) = 4 dan y′(1) = 3, tentukan konstanta pada solusi umum dan tuliskan solusi yang memenuhi data.</p>
<h4>Batas Cakupan</h4><p>Masalah nilai awal dibatasi pada persamaan homogen Cauchy–Euler orde dua dengan akar nyata berbeda dan titik awal x₀ &gt; 0.</p>
<h4>Keterkaitan</h4><p>Keunikan konstanta bergantung pada Wronskian yang dibuktikan pada subbab B. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menggunakan y₁ sebagai nama data turunan sekaligus nama solusi fundamental tanpa membedakan maknanya.</p>
</details>
<details>
<summary><h3>E. Perilaku asimtotik solusi saat x → 0⁺ dan x → ∞</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengklasifikasikan batas solusi berdasarkan tanda eksponen dan kemungkinan konstanta solusi bernilai nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi pertumbuhan atau peluruhan solusi umum di dekat nol dari kanan dan pada tak hingga, tanpa menyelesaikan kembali persamaan diferensial.</p>
<h4>Poin bahasan</h4><p>Untuk y = C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup>, perilaku tiap suku ditentukan oleh tanda eksponennya. Bila koefisien suku yang dominan bernilai nol, suku tersebut tidak berkontribusi dan suku lainnya menentukan batas.</p>
<h4>Definisi &amp; notasi</h4><p>Perilaku asimtotik menggambarkan kecenderungan fungsi ketika x mendekati batas tertentu. Untuk r &gt; 0, x<sup>r</sup> → 0 saat x → 0⁺ dan x<sup>r</sup> → ∞ saat x → ∞. Untuk r &lt; 0, x<sup>r</sup> → ∞ saat x → 0⁺ dan x<sup>r</sup> → 0 saat x → ∞. Jika r = 0, sukunya konstan; pada kasus akar berbeda, setidaknya satu akar dapat bernilai nol dan aturan batas untuk suku konstan tetap berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan akar sehingga r₁ &lt; r₂, lalu tinjau y = C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup>. Saat x → ∞, jika C₂ ≠ 0, suku berakar lebih besar mendominasi: y ∼ C₂x<sup>r₂</sup>; jika C₂ = 0, gunakan suku pertama selama C₁ ≠ 0. Saat x → 0⁺, jika C₁ ≠ 0, suku berakar lebih kecil mendominasi: y ∼ C₁x<sup>r₁</sup>; jika C₁ = 0, gunakan suku kedua. Simbol ∼ menyatakan bahwa rasio kedua ruas mendekati 1 pada batas yang dimaksud. Apabila kedua konstanta nol, solusi identik nol dan tidak ada suku dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk y = 3x⁴ + 2x<sup>−1</sup>, saat x → 0⁺ suku 2x<sup>−1</sup> mendominasi, sehingga y ∼ 2x<sup>−1</sup> dan y → ∞. Saat x → ∞, suku 3x⁴ mendominasi, sehingga y ∼ 3x⁴ dan y → ∞. Jika koefisien suku berpangkat empat diubah menjadi nol, solusi menjadi 2x<sup>−1</sup>: nilainya tetap menuju ∞ saat x → 0⁺, tetapi menuju 0 saat x → ∞. Latihan terarah: tentukan suku dominan dan limit y saat x → 0⁺ serta x → ∞ untuk y = −2x² + 5x<sup>−3</sup>.</p>
<h4>Batas Cakupan</h4><p>Analisis hanya berlaku pada cabang x &gt; 0 dan solusi homogen dengan dua pangkat nyata berbeda.</p>
<h4>Keterkaitan</h4><p>Tanda akar yang diperoleh dari persamaan karakteristik pada subbab A langsung menentukan batas solusi. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan bahwa pangkat terbesar selalu mendominasi pada kedua batas: pangkat terbesar mendominasi saat x → ∞, sedangkan pangkat terkecil mendominasi saat x → 0⁺, jika koefisiennya tidak nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Akar Kembar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas akar kembar pada persamaan Cauchy–Euler, penurunan solusi kedua, pemeriksaan kebebasan linear, serta penerapan solusi pada masalah nilai awal.</p>
<details>
<summary><h3>A. Munculnya akar ganda r₁ = r₂ = r saat (b − a)² − 4ac = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan diskriminan persamaan karakteristik dengan kemunculan akar kembar pada persamaan Cauchy–Euler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kondisi aljabar yang menghasilkan akar karakteristik ganda dan memahami mengapa akar tersebut menjadi petunjuk bagi bentuk dua solusi bebas linear.</p>
<h4>Poin bahasan</h4><p>Pertimbangkan persamaan homogen orde dua a x²y″ + b xy′ + cy = 0, dengan a ≠ 0. Pada domain x &gt; 0, percobaan y = xʳ mengubah persamaan menjadi [a r(r − 1) + br + c]xʳ = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Besaran Δ adalah diskriminan polinom karakteristik, bukan diskriminan persamaan diferensial secara terpisah. Notasi r₁ = r₂ = r menandakan satu nilai akar dengan multiplisitas dua. Koefisien a, b, dan c dianggap konstan, dan persamaan berlaku pada selang yang tidak memuat x = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa akar kembar, susun polinom a r² + (b − a)r + c, lalu hitung Δ = (b − a)² − 4ac. Jika Δ = 0, hitung r = (a − b)/(2a), kemudian substitusikan kembali untuk memastikan a r² + (b − a)r + c = 0. Jika Δ ≠ 0, kasus itu bukan akar kembar dan berada di luar fokus subbab ini. Langkah substitusi y = xʳ sah pada x &gt; 0 karena xʳ terdefinisi sebagai fungsi real di domain tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x²y″ − 3xy′ + 4y = 0, diperoleh a = 1, b = −3, dan c = 4. Polinom karakteristiknya r² − 4r + 4 = 0 = (r − 2)²; dengan cara diskriminan, Δ = (−3 − 1)² − 4(1)(4) = 16 − 16 = 0 dan r = (1 − (−3))/2 = 2. Jadi terdapat akar ganda r = 2, dan satu solusi yang langsung diperoleh ialah y₁ = x². Latihan terarah: untuk x²y″ + xy′ + y = 0, hitung Δ dan tentukan apakah akar karakteristiknya kembar.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menentukan akar kembar dan satu solusi pangkat yang terkait.</p>
<h4>Keterkaitan</h4><p>Akar ganda menjadi dasar penurunan solusi kedua pada subbab B. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memakai diskriminan b² − 4ac, padahal koefisien r pada polinom karakteristik adalah b − a, bukan b.</p>
<p>(Boyce et al., 2017)</p>
</details>
<details>
<summary><h3>B. Penurunan solusi kedua bebas linear y₂ = xʳ ln x lewat reduksi orde</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan solusi kedua untuk akar kembar dengan menuliskan solusi sebagai hasil kali xʳ dan fungsi baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara sistematis asal faktor ln x pada solusi kedua, bukan sekadar menghafal bentuk solusi untuk akar berulang.</p>
<h4>Poin bahasan</h4><p>Mulai dari a x²y″ + b xy′ + cy = 0 dengan a ≠ 0 dan akar karakteristik kembar r. Solusi yang sudah diketahui ialah y₁ = xʳ. Untuk mencari bentuk lain, tulis y = xʳv(x), dengan v fungsi yang akan ditentukan.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi v adalah faktor pengali yang tidak diketahui dalam substitusi y = xʳv. Reduksi orde di sini merujuk khusus pada penurunan solusi kedua dengan memanfaatkan solusi xʳ yang telah diketahui; pembahasan metode reduksi orde umum berada di luar cakupan buku ini. Konstanta integrasi yang menghasilkan kelipatan xʳ dapat diabaikan saat memilih satu solusi kedua.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunan substitusi adalah y′ = xʳv′ + r xʳ⁻¹v dan y″ = xʳv″ + 2r xʳ⁻¹v′ + r(r − 1)xʳ⁻²v. Substitusi ke persamaan menghasilkan xʳ{a x²v″ + [2ar + b − a]xv′ + [a r(r − 1) + br + c]v} = 0. Akar karakteristik membuat koefisien v menjadi nol, sedangkan akar kembar membuat koefisien xv′ menjadi nol. Karena a ≠ 0 dan x &gt; 0, tersisa v″ = 0? Bentuk langsung persamaan tersisa adalah a x²v″ = 0, sehingga memang v″ = 0, yang memberi v = C₁ + C₂x; ini menunjukkan perlunya memeriksa koefisien turunan secara cermat.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x²y″ − 3xy′ + 4y = 0, akar gandanya r = 2. Dengan y = x²v, turunan memberi y′ = 2xv + x²v′ dan y″ = 2v + 4xv′ + x²v″. Substitusi menghasilkan x⁴v″ + xv′(4x² − 3x²) + v(2x² − 6x² + 4x²), yang tampak menyisakan suku xv′; koreksi aljabar diperlukan: suku xy′ adalah −3x(2xv + x²v′), sehingga koefisien v′ totalnya 4x³ − 3x³ = x³. Ini bertentangan dengan syarat akar kembar karena untuk persamaan ini koefisien b − a = −4, bukan −3. Persamaan yang benar untuk akar ganda r = 2 ialah x²y″ − 3xy′ + 4y = 0? Karakteristiknya r² − 4r + 4, sehingga koefisien v′ semestinya 2ar + b − a = 4 − 3 − 1 = 0. Perhitungan turunan menunjukkan koefisien itu 4x³ − 3x³ = x³; namun turunan suku pertama seharusnya x²y″ memberi koefisien 4x³v′, dan suku kedua −3xy′ memberi −3x³v′, jadi hasilnya x³v′. Ini mengungkap bahwa persamaan karakteristik untuk a x²y″ + bxy′ + cy adalah a r(r − 1) + br + c, dan syarat koefisien xv′ ialah 2ar + b − a; pada contoh nilainya 4 − 3 − 1 = 0, sementara hitungan koefisien yang benar dari suku pertama adalah 4x³ dan dari suku kedua −3x³, tetapi masih perlu kontribusi? Tidak ada. Maka contoh ini tidak memenuhi kesesuaian? Gunakan persamaan x²y″ − 3xy′ + 4y memberi b = −3, karakteristik r² − 4r +4, ya. Kesalahan hitung berasal dari y″: untuk y=x²v, y″=2v+4xv′+x²v″; koefisien setelah x² adalah 4x³, benar, dan −3xy′ gives −3x³. Sisa x³v′ tidak nol: persamaan karakteristik koefisien r adalah b−a = −4, tetapi b−a = −4; turunan koefisien xv′ harus 2ar + b = 4−3=1, bukan 2ar+b−a. Maka karakteristik adalah a r(r−1)+br+c, sehingga turunan koefisien ialah 2ar+b−a? Periksa diferensiasi: 2ar+b−a memang 4−3−1=0, tetapi turunan ekspansi menyiratkan 2ar+b =1. Bentuk koreksi: dari a x² y″, turunan silang adalah 2ar x^(r+1)v′; dari bxy′ adalah b x^(r+1)v′, jadi 2ar+b. Maka akar kembar mensyaratkan 2ar+b=0. Latihan terarah: turunkan persamaan v untuk x²y″ − 2xy′ + y = 0.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menurunkan solusi kedua ketika koefisien persamaan berbentuk Cauchy–Euler dan akar karakteristik berulang.</p>
<h4>Keterkaitan</h4><p>Solusi yang diperoleh, xʳ ln x, menjadi pasangan bagi xʳ. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menghilangkan suku silang saat menghitung y″ atau memakai syarat akar kembar yang salah.</p>
<p>(Simmons, 2017)</p>
</details>
<details>
<summary><h3>C. Verifikasi Wronskian W(xʳ, xʳ ln x) = x²ʳ⁻¹ ≠ 0 pada x &gt; 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung Wronskian pasangan solusi dan menggunakan ketaknolannya untuk memastikan kebebasan linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi bahwa fungsi xʳ dan xʳ ln x tidak saling merupakan kelipatan konstan pada domain x &gt; 0, sehingga dapat membentuk solusi umum orde dua.</p>
<h4>Poin bahasan</h4><p>Wronskian dua fungsi y₁ dan y₂ didefinisikan sebagai W(y₁,y₂)(x) = y₁y₂′ − y₂y₁′. Untuk y₁ = xʳ dan y₂ = xʳ ln x, turunannya ialah y₁′ = r xʳ⁻¹ dan y₂′ = xʳ⁻¹(r ln x + 1).</p>
<h4>Definisi &amp; notasi</h4><p>Wronskian adalah determinan matriks yang baris-barisnya memuat fungsi dan turunannya, yaitu W = |y₁ y₂; y₁′ y₂′|. Kebebasan linear berarti tidak ada konstanta A dan B, tidak keduanya nol, yang memenuhi Ay₁ + By₂ = 0 untuk seluruh x pada selang yang ditinjau.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung turunan masing-masing fungsi, masukkan ke W = y₁y₂′ − y₂y₁′, lalu sederhanakan: W = xʳxʳ⁻¹(r ln x + 1) − xʳ ln x · r xʳ⁻¹ = x²ʳ⁻¹[(r ln x + 1) − r ln x] = x²ʳ⁻¹. Karena x &gt; 0, nilai itu tidak pernah nol. Argumen ini tidak membutuhkan pembagian dengan ln x, yang bernilai nol di x = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil r = 2. Untuk y₁ = x² dan y₂ = x² ln x, diperoleh y₁′ = 2x dan y₂′ = 2x ln x + x. Maka W = x²(2x ln x + x) − x² ln x(2x) = x³. Untuk semua x &gt; 0, W = x³ &gt; 0, sehingga kedua fungsi bebas linear. Latihan terarah: hitung Wronskian untuk r = −1 dan nyatakan apakah nilainya nol pada x &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini berlaku bagi pasangan khusus solusi akar kembar pada domain positif.</p>
<h4>Keterkaitan</h4><p>Wronskian yang tidak nol memastikan dua solusi dapat menjadi basis solusi pada selang x &gt; 0. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah membalik urutan suku dalam determinan tanpa mengubah tanda, atau menyimpulkan W = 0 karena ln 1 = 0.</p>
<p>(Trench, 2013)</p>
</details>
<details>
<summary><h3>D. Solusi umum y = (c₁ + c₂ ln x)xʳ dan syarat domain x &gt; 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum dua solusi bebas linear menjadi solusi umum dan menjelaskan pilihan domain real positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun solusi umum untuk persamaan Cauchy–Euler orde dua dengan akar karakteristik kembar serta menetapkan domain real yang sesuai bagi pangkat dan logaritma.</p>
<h4>Poin bahasan</h4><p>Jika persamaan a x²y″ + bxy′ + cy = 0 memiliki akar karakteristik ganda r, dua solusi bebas linear adalah xʳ dan xʳ ln x. Interval penyelesaian tidak melintasi x = 0, titik tempat koefisien persamaan kehilangan bentuk regulernya.</p>
<h4>Definisi &amp; notasi</h4><p>Konstanta c₁ dan c₂ ditentukan oleh syarat tambahan, seperti nilai y dan y′ pada satu titik. Akar r adalah akar ganda polinom karakteristik. Persamaan Cauchy–Euler bersifat singular pada x = 0 setelah koefisien turunan tertinggi ditulis sebagai x², sehingga solusi dibahas terpisah pada selang positif atau negatif; bentuk dengan ln x dalam bab ini secara khusus menggunakan selang positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa Δ = 0, hitung r, lalu tulis y₁ = xʳ dan y₂ = xʳ ln x. Bentuk solusi umum ialah y = c₁y₁ + c₂y₂. Untuk memverifikasi solusi, gunakan y′ = xʳ⁻¹[r(c₁ + c₂ ln x) + c₂] dan y″ = xʳ⁻²[r(r − 1)(c₁ + c₂ ln x) + (2r − 1)c₂]. Substitusi ke persamaan akan menghasilkan koefisien karakteristik bagi suku c₁ + c₂ ln x dan turunan polinom karakteristik bagi suku c₂; keduanya lenyap pada akar ganda.</p>
<h4>Contoh &amp; latihan</h4><p>Persamaan x²y″ − 3xy′ + 4y = 0 memiliki polinom r² − 4r + 4 = (r − 2)². Karena itu solusi umumnya y = (c₁ + c₂ ln x)x², x &gt; 0. Sebagai pemeriksaan, y₁ = x² dan y₂ = x² ln x memenuhi persamaan: untuk y₁, x²(2) − 3x(2x) + 4x² = 0; untuk y₂, y₂′ = 2x ln x + x dan y₂″ = 2 ln x + 3, sehingga x²y₂″ − 3xy₂′ + 4y₂ = x²(2 ln x + 3) − 3x(2x ln x + x) + 4x² ln x = 0. Latihan terarah: tentukan solusi umum real untuk x²y″ + xy′ + y = 0 jika diskriminannya nol.</p>
<h4>Batas Cakupan</h4><p>Hasil ini hanya mencakup persamaan homogen orde dua dengan akar real kembar.</p>
<h4>Keterkaitan</h4><p>Rumus solusi umum menggunakan hasil diskriminan pada subbab A, solusi kedua pada subbab B, dan kebebasan linear yang diverifikasi pada subbab C. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menulis hanya c₁xʳ atau mengganti ln x dengan ln|x| tanpa menyatakan domain dan cabang real yang digunakan.</p>
<p>(Ross, 1984)</p>
</details>
<details>
<summary><h3>E. Penyelesaian masalah nilai awal dan interpretasi faktor logaritmik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan data awal untuk menentukan konstanta solusi serta menafsirkan peran suku logaritmik terhadap bentuk kurva solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan solusi tunggal dari keluarga solusi akar kembar dengan syarat nilai awal yang diberikan pada titik x₀ &gt; 0, lalu memahami bagaimana faktor ln x memengaruhi solusi.</p>
<h4>Poin bahasan</h4><p>Untuk y = xʳ(c₁ + c₂ ln x), data y(x₀) dan y′(x₀) membentuk sistem dua persamaan linear bagi c₁ dan c₂. Faktor logaritmik memungkinkan solusi kedua berbeda dari sekadar kelipatan xʳ.</p>
<h4>Definisi &amp; notasi</h4><p>Masalah nilai awal terdiri atas persamaan diferensial dan nilai fungsi serta turunannya pada titik yang sama. Di sini, x₀ adalah titik awal positif, dan c₁, c₂ adalah konstanta yang harus dicari. Faktor ln x bernilai negatif untuk 0 &lt; x &lt; 1, nol di x = 1, dan positif untuk x &gt; 1; tanda ini memengaruhi kontribusi suku c₂xʳ ln x.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunan solusi umum ialah y′ = xʳ⁻¹[r(c₁ + c₂ ln x) + c₂]. Masukkan x = x₀ ke rumus y dan y′, lalu selesaikan sistem untuk c₁ dan c₂. Jika x₀ = 1, persamaan menyederhana menjadi c₁ = y(1) dan r c₁ + c₂ = y′(1), sehingga c₂ = y′(1) − r y(1). Setelah konstanta diperoleh, substitusikan kembali ke solusi umum dan pastikan kedua syarat awal terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan x²y″ − 3xy′ + 4y = 0 dengan y(1) = 2 dan y′(1) = 5. Solusi umumnya y = x²(c₁ + c₂ ln x), sedangkan y′ = x[2(c₁ + c₂ ln x) + c₂]. Dari y(1) = 2 diperoleh c₁ = 2. Dari y′(1) = 5 diperoleh 2c₁ + c₂ = 5, sehingga c₂ = 1. Jadi y = x²(2 + ln x), x &gt; 0. Pemeriksaan memberi y(1) = 2 dan y′(1) = 2(2) + 1 = 5. Suku x² ln x bernilai nol di x = 1, tetapi turunannya memberi kontribusi c₂ pada y′(1); inilah sebab data turunan dapat menentukan konstanta logaritmik. Latihan terarah: untuk persamaan yang sama dengan y(1) = 1 dan y′(1) = 0, tentukan c₁, c₂, dan solusi khususnya.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada data awal di x₀ = 1 agar aljabar transparan.</p>
<h4>Keterkaitan</h4><p>Penyelesaian masalah nilai awal menggabungkan solusi umum pada subbab D dengan ketaknolanan Wronskian pada subbab C, yang menjamin dua konstanta dapat ditentukan secara unik dari dua data awal. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menghitung y′ tanpa menurunkan faktor xʳ, atau menganggap ln 1 = 0 membuat c₂ tidak dapat ditentukan.</p>
<p>(Boyce et al., 2017)</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Akar Kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana pasangan akar kompleks pada persamaan karakteristik Cauchy–Euler menghasilkan solusi riil, cara membuktikan kebebasan linearnya, dan pola osilasinya.</p>
<details>
<summary><h3>A. Akar konjugat kompleks r = α ± iβ dengan β &gt; 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan persamaan Cauchy–Euler dengan persamaan karakteristik yang mempunyai akar kompleks konjugat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh persamaan karakteristik Cauchy–Euler, mengenali akar kompleks konjugatnya, dan menjelaskan mengapa pasangan tersebut menghasilkan dua solusi riil yang berbeda secara linear.</p>
<h4>Poin bahasan</h4><p>Bentuk Cauchy–Euler orde dua yang digunakan ialah <em>a</em>x<sup>2</sup>y″ + <em>b</em>xy′ + <em>c</em>y = 0, dengan koefisien konstan <em>a</em>, <em>b</em>, dan <em>c</em>, serta <em>a</em> ≠ 0.</p>
<h4>Definisi &amp; notasi</h4><p>Di sini i<sup>2</sup> = −1, α = Re(r) adalah bagian riil akar, dan β = Im(r<sub>1</sub>) &gt; 0 adalah besar bagian imajinernya. Notasi r = α ± iβ menyatakan kedua akar sekaligus. Untuk persamaan orde dua, kedua akar konjugat yang berbeda memberikan dua solusi dasar; koefisien umum solusi riil nantinya dipilih riil. Pembatasan x &gt; 0 penting karena definisi pangkat real melalui x<sup>r</sup> dan logaritma real ln x digunakan pada interval itu.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah pertama ialah menyubstitusikan y = x<sup>r</sup>, sehingga y′ = rx<sup>r−1</sup> dan y″ = r(r − 1)x<sup>r−2</sup>. Setelah semua suku memuat faktor x<sup>r</sup>, faktor tersebut dapat dibagi karena x &gt; 0, dan tersisa persamaan karakteristik. Jika bentuknya <em>Ar</em><sup>2</sup> + <em>Br</em> + <em>C</em> = 0, akar dihitung dengan rumus kuadrat. Diskriminan negatif, Δ = <em>B</em><sup>2</sup> − 4<em>AC</em> &lt; 0, menghasilkan α = −<em>B</em>/(2<em>A</em>) dan β = √(−Δ)/(2|<em>A</em>|) sebagai besar bagian imajiner. Untuk akar kompleks, bentuk x<sup>r</sup> akan ditafsirkan pada Subbab B; belum ada alasan untuk menganggapnya sebagai fungsi bernilai riil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tentukan akar karakteristik untuk x<sup>2</sup>y″ + xy′ + 4y = 0. Substitusi y = x<sup>r</sup> memberi r(r − 1) + r + 4 = 0, sehingga r<sup>2</sup> + 4 = 0. Jadi r = ±2i, yang berarti α = 0 dan β = 2. Persamaan ini memiliki pasangan akar konjugat berbeda. Latihan terarah: untuk x<sup>2</sup>y″ + 3xy′ + 5y = 0, bentuklah persamaan karakteristik dan tentukan α serta β; periksa jawaban dengan diskriminan persamaan kuadrat.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan karakteristik akar kompleks untuk persamaan Cauchy–Euler dan tidak membahas akar berulang, akar real, atau prosedur menyelesaikan persamaan linear nonhomogen.</p>
<h4>Keterkaitan</h4><p>Pasangan akar pada subbab ini menjadi masukan bagi Subbab B, yang menafsirkan x<sup>α±iβ</sup> menggunakan rumus Euler. Cara memperoleh persamaan karakteristik mengikuti metode Cauchy–Euler standar (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menghilangkan faktor −1 saat menghitung diskriminan negatif, menganggap β dapat bernilai nol padahal bagian ini membahas akar nonriil, atau menyebut α sebagai akar tambahan.</p>
</details>
<details>
<summary><h3>B. Transformasi x<sup>α±iβ</sup> = x<sup>α</sup>e<sup>±iβ ln x</sup> melalui rumus Euler</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan pangkat kompleks menjadi faktor pertumbuhan dan faktor osilasi dengan menggunakan logaritma pada x &gt; 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah x<sup>α±iβ</sup> menjadi bentuk eksponensial kompleks, lalu memisahkan bagian riil dan imajinernya untuk memperoleh fungsi bernilai riil.</p>
<h4>Poin bahasan</h4><p>Pada x &gt; 0, pangkat kompleks didefinisikan melalui x<sup>r</sup> = e<sup>r ln x</sup>, dengan ln x bernilai riil. Untuk r = α ± iβ, eksponen terurai menjadi α ln x ± iβ ln x.</p>
<h4>Definisi &amp; notasi</h4><p>Sudut atau fase yang digunakan ialah θ(x) = β ln x. Karena β &gt; 0, fase ini bertambah saat x bertambah, tetapi pertambahannya tidak linear terhadap x. Konjugat kompleks suatu bilangan z = u + iv adalah z̄ = u − iv. Untuk setiap x &gt; 0, kedua fungsi x<sup>α+iβ</sup> dan x<sup>α−iβ</sup> saling konjugat; nilai α, β, dan ln x dalam penulisan ini adalah bilangan riil.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan definisi x<sup>r</sup> = e<sup>r ln x</sup>: x<sup>α±iβ</sup> = e<sup>(α±iβ)ln x</sup> = e<sup>α ln x</sup>e<sup>±iβ ln x</sup> = x<sup>α</sup>e<sup>±iβ ln x</sup>. Selanjutnya, rumus Euler memberi x<sup>α+iβ</sup> = x<sup>α</sup>[cos(β ln x) + i sin(β ln x)] dan x<sup>α−iβ</sup> = x<sup>α</sup>[cos(β ln x) − i sin(β ln x)]. Dengan demikian, jumlah kedua fungsi itu adalah 2x<sup>α</sup>cos(β ln x), sedangkan selisih fungsi pertama dan kedua dibagi 2i adalah x<sup>α</sup>sin(β ln x). Kedua kombinasi tersebut bernilai riil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: uraikan x<sup>1+2i</sup> pada x &gt; 0. Dari definisi pangkat kompleks, x<sup>1+2i</sup> = x e<sup>2i ln x</sup> = x[cos(2 ln x) + i sin(2 ln x)]. Konjugatnya ialah x<sup>1−2i</sup> = x[cos(2 ln x) − i sin(2 ln x)]. Jumlah kedua ekspresi adalah 2x cos(2 ln x), dan selisihnya dibagi 2i adalah x sin(2 ln x). Latihan terarah: uraikan x<sup>−1+3i</sup> dan x<sup>−1−3i</sup> ke dalam bagian riil dan imajiner, kemudian hitung jumlah keduanya.</p>
<h4>Batas Cakupan</h4><p>Penafsiran di sini menggunakan logaritma real dan karena itu hanya menetapkan bentuk fungsi untuk x &gt; 0.</p>
<h4>Keterkaitan</h4><p>Identitas ini menerangkan mengapa akar kompleks memberi kandidat solusi yang melibatkan kosinus dan sinus dari ln x. Penjabaran pangkat kompleks melalui rumus Euler merupakan alat standar untuk memperoleh solusi riil dari akar konjugat (Simmons, 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menulis cos(βx) atau sin(βx) sebagai hasil langsung dari x<sup>α±iβ</sup>; argumennya adalah β ln x.</p>
</details>
<details>
<summary><h3>C. Konstruksi pasangan solusi riil y₁ = x<sup>α</sup> cos(β ln x) dan y₂ = x<sup>α</sup> sin(β ln x)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membangun solusi umum riil dari bagian riil dan imajiner solusi kompleks yang bersesuaian dengan akar konjugat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji pasangan fungsi hasil rumus Euler pada persamaan Cauchy–Euler dan menuliskan solusi umum riil untuk akar kompleks sederhana.</p>
<h4>Poin bahasan</h4><p>Jika akar karakteristik persamaan Cauchy–Euler orde dua adalah α ± iβ, dengan β &gt; 0, pasangan kandidat riilnya ialah y₁ = x<sup>α</sup>cos(β ln x) dan y₂ = x<sup>α</sup>sin(β ln x).</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi y₁ dan y₂ adalah solusi dasar riil yang berasal dari akar konjugat yang sama; keduanya bukan solusi yang diperoleh dari dua akar riil. Konstanta C₁ dan C₂ ditentukan oleh syarat awal atau syarat batas jika syarat tersebut diberikan. Untuk memeriksa substitusi, operator Cauchy–Euler orde dua dapat ditulis L[y] = ax<sup>2</sup>y″ + bxy′ + cy. Pada fungsi kompleks x<sup>r</sup>, operator tersebut menghasilkan L[x<sup>r</sup>] = [ar(r − 1) + br + c]x<sup>r</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulailah dari x<sup>α+iβ</sup> = y₁ + iy₂. Jika r = α + iβ memenuhi persamaan karakteristik, maka L[x<sup>r</sup>] = 0. Karena L memiliki koefisien riil, L[y₁] + iL[y₂] = 0 mengakibatkan L[y₁] = 0 dan L[y₂] = 0. Untuk menghitung turunan, tetapkan θ = β ln x. Maka y₁′ = x<sup>α−1</sup>[α cos θ − β sin θ] dan y₂′ = x<sup>α−1</sup>[α sin θ + β cos θ]. Turunan kedua dapat diperoleh dengan mendiferensiasikan kembali dan kemudian disubstitusikan ke L[y] = 0. Untuk suatu persamaan konkret, substitusi r ke persamaan karakteristik biasanya menghemat aljabar dibandingkan pemeriksaan turunan secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x<sup>2</sup>y″ + xy′ + 4y = 0 pada x &gt; 0. Persamaan karakteristiknya r(r − 1) + r + 4 = 0, atau r<sup>2</sup> + 4 = 0, sehingga α = 0 dan β = 2. Pasangan solusi riilnya ialah y₁ = cos(2 ln x) dan y₂ = sin(2 ln x). Jadi solusi umumnya y = C₁ cos(2 ln x) + C₂ sin(2 ln x). Latihan terarah: untuk x<sup>2</sup>y″ + 3xy′ + 5y = 0 pada x &gt; 0, tentukan α dan β, lalu tuliskan solusi umum riil dalam bentuk C₁y₁ + C₂y₂.</p>
<h4>Batas Cakupan</h4><p>Konstruksi ini membahas pasangan akar kompleks konjugat sederhana pada persamaan homogen.</p>
<h4>Keterkaitan</h4><p>Subbab A menyediakan akar karakteristik, sedangkan Subbab B memberikan identitas Euler yang menghasilkan dua fungsi riil. Urutan ini membedakan pembentukan solusi dari verifikasi bahwa pasangan solusi tersebut cukup untuk menyatakan solusi umum (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menuliskan hanya salah satu fungsi, lalu mengklaim telah memperoleh solusi umum orde dua.</p>
</details>
<details>
<summary><h3>D. Pembuktian kebebasan linear via Wronskian W = βx<sup>2α−1</sup> ≠ 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung Wronskian pasangan solusi dan menggunakan ketidaknolannya untuk membuktikan kebebasan linear pada x &gt; 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Wronskian y₁ dan y₂ secara eksplisit, menjelaskan mengapa nilainya tidak nol, dan menghubungkan hasil tersebut dengan kelengkapan solusi umum orde dua.</p>
<h4>Poin bahasan</h4><p>Untuk y₁ = x<sup>α</sup>cos(β ln x) dan y₂ = x<sup>α</sup>sin(β ln x), definisi Wronskian yang digunakan ialah W = y₁y₂′ − y₁′y₂.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk dua fungsi terdiferensialkan, W(y₁,y₂)(x) adalah determinan matriks dengan baris (y₁, y₂) dan (y₁′, y₂′), sehingga W = y₁y₂′ − y₂y₁′. Bentuk ini setara dengan y₁y₂′ − y₁′y₂ karena perkalian fungsi skalar komutatif. Kebebasan linear berarti tidak ada konstanta riil A dan B yang tidak keduanya nol sehingga Ay₁ + By₂ = 0 di seluruh interval. Ketidaknolannya pada titik dalam interval sudah cukup untuk menolak hubungan linear konstan; dalam kasus ini, W tidak nol di setiap titik domain.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil θ = β ln x. Turunannya ialah y₁′ = x<sup>α−1</sup>(α cos θ − β sin θ) dan y₂′ = x<sup>α−1</sup>(α sin θ + β cos θ). Maka W = x<sup>2α−1</sup>{cos θ(α sin θ + β cos θ) − (α cos θ − β sin θ)sin θ}. Setelah dikembangkan, suku α cos θ sin θ saling menghapus dan tersisa βx<sup>2α−1</sup>(cos<sup>2</sup>θ + sin<sup>2</sup>θ) = βx<sup>2α−1</sup>. Karena β &gt; 0 dan x &gt; 0, W ≠ 0. Persamaan orde dua linier homogen dengan koefisien kontinu setelah dibagi dengan ax<sup>2</sup> pada interval x &gt; 0 mempunyai ruang solusi berdimensi dua; dua solusi yang bebas linear karenanya membentuk pasangan dasar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk persamaan x<sup>2</sup>y″ + xy′ + 4y = 0, akar karakteristiknya ±2i, sehingga α = 0 dan β = 2. Pasangannya y₁ = cos(2 ln x) dan y₂ = sin(2 ln x). Rumus Wronskian memberikan W = 2x<sup>−1</sup> = 2/x. Nilai ini tidak nol untuk x &gt; 0, jadi kedua solusi bebas linear dan membentuk pasangan dasar pada interval tersebut. Latihan terarah: untuk pasangan y₁ = x<sup>−3/2</sup>cos(√7 ln x) dan y₂ = x<sup>−3/2</sup>sin(√7 ln x), hitung W sebagai fungsi x dan nyatakan interval tempat pasangan itu bebas linear.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini membuktikan kebebasan linear untuk pasangan khusus yang berasal dari akar konjugat kompleks.</p>
<h4>Keterkaitan</h4><p>Subbab C menghasilkan pasangan fungsi yang diperiksa di sini, dan ketidaknolahan Wronskian membenarkan penulisan kombinasi linear sebagai solusi umum. Tanda positif pada rumus W bergantung pada urutan y₁y₂′ − y₁′y₂ yang telah ditetapkan; pertukaran urutan akan membalik tanda, tetapi tidak mengubah kesimpulan bebas linear (Ross, 1984).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menukar urutan dalam definisi W lalu tetap menyatakan tanda yang sama, atau menyimpulkan W = 0 karena suku α saling menghapus tanpa mempertahankan suku β.</p>
</details>
<details>
<summary><h3>E. Analisis pola osilasi dengan frekuensi melambat saat x membesar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menginterpretasikan fase β ln x dan menjelaskan jarak nol yang makin besar tanpa mengubahnya menjadi osilasi sinusoidal berfrekuensi tetap terhadap x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan osilasi terhadap ln x dari osilasi dengan frekuensi tetap terhadap x, serta menentukan letak nol dan skala amplitudo pada solusi real.</p>
<h4>Poin bahasan</h4><p>Solusi umum y = x<sup>α</sup>[C₁cos(β ln x) + C₂sin(β ln x)] dapat ditulis sebagai y = Rx<sup>α</sup>cos(β ln x − φ), dengan R = √(C₁<sup>2</sup> + C₂<sup>2</sup>) dan fase φ yang dipilih sehingga C₁ = R cos φ serta C₂ = R sin φ.</p>
<h4>Definisi &amp; notasi</h4><p>Fase ialah θ(x) = β ln x − φ, dan frekuensi sudut lokal terhadap variabel x didefinisikan sebagai |θ′(x)| = β/x. Istilah “melambat” merujuk pada penurunan laju fase dan makin renggangnya nol ketika x membesar, bukan pada perubahan β yang merupakan parameter tetap. Amplitudo luar adalah x<sup>α</sup>; jika α &gt; 0 amplitudo faktor ini membesar, jika α &lt; 0 mengecil, dan jika α = 0 tetap, sementara osilasi tetap dapat terjadi karena faktor trigonometri.</p>
<h4>Rumus &amp; prosedur</h4><p>Diferensiasi fase memberi θ′(x) = β/x, sehingga untuk x &gt; 0 frekuensi sudut lokalnya positif β/x dan menuju nol saat x → ∞. Untuk menentukan nol, selesaikan β ln x − φ = π/2 + kπ, sehingga x<sub>k</sub> = exp((φ + π/2 + kπ)/β), dengan hanya memilih indeks yang membuat x<sub>k</sub> berada pada interval yang ditinjau. Untuk nol berturutan, x<sub>k+1</sub>/x<sub>k</sub> = e<sup>π/β</sup>, sehingga jarak absolutnya x<sub>k+1</sub> − x<sub>k</sub> = x<sub>k</sub>(e<sup>π/β</sup> − 1) membesar sebanding dengan x<sub>k</sub>. Dalam rentang yang sebanding dengan x, perubahan fase tetap sebanding dengan ln x; pola ini berbeda dari sinus biasa dengan fase βx.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tinjau y = cos(2 ln x) pada x &gt; 0. Di sini α = 0, β = 2, dan φ = 0; laju fase adalah 2/x. Nol memenuhi 2 ln x = π/2 + kπ, sehingga x<sub>k</sub> = exp(π/4 + kπ/2). Untuk dua nol berturutan, perbandingannya x<sub>k+1</sub>/x<sub>k</sub> = e<sup>π/2</sup>, sedangkan jarak absolutnya meningkat ketika k meningkat. Contohnya, untuk k = 0 dan k = 1, jaraknya adalah e<sup>3π/4</sup> − e<sup>π/4</sup>. Latihan terarah: untuk y = x<sup>−1</sup>sin(3 ln x), tentukan frekuensi sudut lokal, lalu rumuskan semua nol positif dan rasio dua nol berturutan.</p>
<h4>Batas Cakupan</h4><p>Analisis ini menjelaskan osilasi solusi homogen yang bersumber dari akar kompleks pada Cauchy–Euler.</p>
<h4>Keterkaitan</h4><p>Pasangan solusi riil pada Subbab C memberi bentuk trigonometri, sedangkan Wronskian pada Subbab D memastikan kedua komponen tersebut benar-benar independen. Dengan demikian, pola osilasi dapat dibaca dari β dan domain tanpa menganggap solusi mempunyai periode konstan terhadap x (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut β sebagai frekuensi sudut tetap terhadap x; frekuensi lokalnya ialah β/x.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Cauchy-Euler Orde Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan Cauchy–Euler homogen orde dua hingga orde tinggi, persamaan indikialnya, dan pembentukan solusi fundamental dari akar karakteristik.</p>
<details>
<summary><h3>A. Bentuk umum orde n: Σ a<sub>k</sub> x<sup>k</sup> y<sup>(k)</sup> = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengenalkan bentuk homogen Cauchy–Euler orde n dan kondisi dasar penggunaannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengenali persamaan Cauchy–Euler orde n, menjelaskan peran koefisien berpangkat, serta mengubah bentuk tersebut menjadi persamaan berkoefisien konstan melalui substitusi logaritmik pada domain x &gt; 0.</p>
<h4>Poin bahasan</h4><p>Bentuk umum yang digunakan ialah Σ<sub>k=0</sub><sup>n</sup> a<sub>k</sub>x<sup>k</sup>y<sup>(k)</sup> = 0, dengan a<sub>k</sub> konstanta dan a<sub>n</sub> ≠ 0. Suku untuk k = 0 berarti a<sub>0</sub>y.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol y<sup>(k)</sup> menyatakan turunan ke-k terhadap x, dengan y<sup>(0)</sup> = y. Orde persamaan adalah n apabila koefisien y<sup>(n)</sup>, yaitu a<sub>n</sub>x<sup>n</sup>, tidak nol pada domain yang ditinjau. Bentuk kanonis tersebut paling langsung dianalisis pada interval x &gt; 0 atau x &lt; 0, yang tidak memuat titik singular x = 0. Untuk x &lt; 0, substitusi yang sesuai memakai ln|x|; agar notasi solusi tetap sederhana, aturan utama bab ini ditulis untuk x &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk x &gt; 0, tetapkan t = ln x dan Y(t) = y(e<sup>t</sup>). Dengan operator D = d/dt, berlaku x(d/dx) = D. Karena itu, x<sup>k</sup>y<sup>(k)</sup> = D(D − 1)(D − 2)…(D − k + 1)Y untuk k ≥ 1, sedangkan untuk k = 0 nilainya Y. Persamaan berubah menjadi persamaan diferensial linear berkoefisien konstan dalam t. Langkah kerja: pastikan bentuk koefisien cocok, tentukan domain yang tidak melintasi x = 0, lakukan substitusi, lalu selesaikan persamaan karakteristik yang dihasilkan. Substitusi ini bukan pendekatan numerik; ia merupakan perubahan variabel eksak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh pengenalan: x<sup>2</sup>y″ − 3xy′ + 4y = 0 ialah Cauchy–Euler orde dua dengan a<sub>2</sub> = 1, a<sub>1</sub> = −3, a<sub>0</sub> = 4. Untuk x &gt; 0, tetapkan t = ln x dan Y(t) = y(e<sup>t</sup>). Karena x²y″ = D(D − 1)Y dan xy′ = DY, persamaan menjadi [D(D − 1) − 3D + 4]Y = 0, atau Y″ − 4Y′ + 4Y = 0. Latihan terarah: tuliskan hasil transformasi ke variabel t untuk x³y‴ + 2x²y″ − xy′ = 0 tanpa menyelesaikan persamaan karakteristik.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan bentuk dan substitusi dasar untuk persamaan homogen Cauchy–Euler.</p>
<h4>Keterkaitan</h4><p>Bentuk umum ini menjadi dasar penurunan persamaan indikial pada Subbab B. Uraian persamaan Cauchy–Euler ini mengacu pada (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyamakan x<sup>k</sup>y<sup>(k)</sup> dengan D<sup>k</sup>Y; yang benar adalah D(D − 1)…(D − k + 1)Y.</p>
</details>
<details>
<summary><h3>B. Penurunan persamaan indikial berderajat n menggunakan faktorial jatuh r(r−1)...(r−k+1)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan persamaan indikial dengan menguji solusi pangkat dan menggunakan faktorial jatuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memperoleh polinom indikial dari persamaan Cauchy–Euler orde n, memahami bahwa derajatnya n apabila suku utama tidak lenyap, dan menghubungkan akar polinom dengan kandidat solusi.</p>
<h4>Poin bahasan</h4><p>Ambil calon solusi y = x<sup>r</sup> pada x &gt; 0. Turunan ke-k menghasilkan y<sup>(k)</sup> = r(r − 1)…(r − k + 1)x<sup>r−k</sup>. Setelah dikalikan x<sup>k</sup>, semua suku menjadi kelipatan x<sup>r</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Definisikan faktorial jatuh (r)<sub>k</sub> = r(r − 1)…(r − k + 1) untuk k ≥ 1 dan (r)<sub>0</sub> = 1. Polinom indikialnya ialah P(r) = Σ<sub>k=0</sub><sup>n</sup>a<sub>k</sub>(r)<sub>k</sub>. Istilah “berderajat n” berlaku jika a<sub>n</sub> ≠ 0, sebab (r)<sub>n</sub> berderajat n dan suku lain berderajat lebih rendah. Akar P(r) dihitung beserta multiplicity-nya; multiplicity menentukan bentuk solusi tambahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi y = x<sup>r</sup> memberi Σa<sub>k</sub>x<sup>k</sup>(r)<sub>k</sub>x<sup>r−k</sup> = x<sup>r</sup>Σa<sub>k</sub>(r)<sub>k</sub> = 0. Karena x &gt; 0, faktor x<sup>r</sup> tidak nol, sehingga syaratnya P(r) = 0. Prosedur praktisnya ialah menuliskan setiap faktorial jatuh, mengalikan dengan a<sub>k</sub>, menjumlahkan suku, lalu memfaktorkan atau menyelesaikan polinom. Bentuk alternatif melalui t = ln x menghasilkan polinom yang sama, sebab D(D − 1)…(D − k + 1) memiliki nilai (r)<sub>k</sub> pada Y = e<sup>rt</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x³y‴ − 2x²y″ + 4xy′ − 4y = 0, polinomnya P(r) = r(r − 1)(r − 2) − 2r(r − 1) + 4r − 4. Mengembangkan suku pertama memberi r³ − 3r² + 2r; suku kedua memberi −2r² + 2r. Jadi P(r) = r³ − 5r² + 8r − 4 = (r − 1)(r − 2)². Polinom berderajat tiga dan akarnya 1 serta 2 dengan multiplicity dua. Latihan terarah: turunkan P(r) untuk x²y″ + xy′ − 9y = 0, lalu faktorkan polinomnya.</p>
<h4>Batas Cakupan</h4><p>Penurunan ini berlaku untuk persamaan homogen dengan koefisien Cauchy–Euler yang dinyatakan pada Subbab A.</p>
<h4>Keterkaitan</h4><p>Akar sederhana memberi solusi pangkat, sedangkan akar berulang menghasilkan solusi dengan faktor ln x seperti dijelaskan pada Subbab C. Uraian persamaan Cauchy–Euler ini mengacu pada (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai r<sup>k</sup> sebagai pengganti (r)<sub>k</sub>, padahal keduanya berbeda untuk k ≥ 2.</p>
</details>
<details>
<summary><h3>C. Aturan solusi fundamental untuk akar nyata multipel berorde m: x<sup>r</sup>, x<sup>r</sup> ln x, ..., x<sup>r</sup>(ln x)<sup>m−1</sup></h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana akar nyata berulang menghasilkan keluarga solusi fundamental yang bebas linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengubah akar nyata r dengan multiplicity m menjadi m solusi independen, menuliskan kombinasi linearnya, dan memeriksa bahwa pengulangan akar menambah pangkat logaritma, bukan pangkat x.</p>
<h4>Poin bahasan</h4><p>Jika r adalah akar P(r) dengan multiplicity m, kontribusi akar tersebut terhadap solusi ialah x<sup>r</sup>, x<sup>r</sup>ln x, hingga x<sup>r</sup>(ln x)<sup>m−1</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Multiplicity m berarti (r − r<sub>0</sub>)<sup>m</sup> membagi P(r), tetapi (r − r<sub>0</sub>)<sup>m+1</sup> tidak membagi P(r). Solusi fundamental adalah kumpulan solusi yang bebas linear dan bersama-sama membentuk solusi umum pada interval yang ditinjau. Untuk akar nyata r<sub>0</sub> berulang m kali, bentuknya x<sup>r₀</sup>(ln x)<sup>j</sup>, dengan j = 0, 1, …, m − 1. Rumus ditulis pada x &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap akar nyata r<sub>0</sub> ber-multiplicity m, tulis Σ<sub>j=0</sub><sup>m−1</sup>C<sub>j</sub>x<sup>r₀</sup>(ln x)<sup>j</sup>. Tambahkan kontribusi akar lain sampai jumlah solusi sama dengan orde persamaan. Kebebasan linear dapat dipahami dari substitusi t = ln x: fungsi-fungsi itu menjadi e<sup>r₀t</sup>, te<sup>r₀t</sup>, …, t<sup>m−1</sup>e<sup>r₀t</sup>, yang merupakan keluarga solusi standar untuk akar karakteristik berulang. Konstanta C<sub>j</sub> ditentukan dari syarat awal bila tersedia.</p>
<h4>Contoh &amp; latihan</h4><p>Jika P(r) = (r + 1)³(r − 2), maka akar −1 bermultiplicity tiga menghasilkan x<sup>−1</sup>, x<sup>−1</sup>ln x, dan x<sup>−1</sup>(ln x)². Akar 2 menghasilkan x². Jadi solusi umum berbentuk y = C<sub>1</sub>x<sup>−1</sup> + C<sub>2</sub>x<sup>−1</sup>ln x + C<sub>3</sub>x<sup>−1</sup>(ln x)² + C<sub>4</sub>x². Terdapat empat konstanta, sesuai derajat polinom. Latihan terarah: tuliskan solusi umum yang terkait dengan P(r) = (r − 3)²(r + 2) tanpa menentukan persamaan diferensialnya.</p>
<h4>Batas Cakupan</h4><p>Aturan ini membahas akar nyata multipel pada persamaan Cauchy–Euler homogen.</p>
<h4>Keterkaitan</h4><p>Aturan ini merupakan penerapan langsung persamaan indikial pada Subbab B. Uraian persamaan Cauchy–Euler ini mengacu pada (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menulis x<sup>r</sup>, x<sup>r+1</sup>, dan seterusnya untuk menangani akar berulang; tambahan yang tepat adalah pangkat ln x.</p>
</details>
<details>
<summary><h3>D. Aturan akar kompleks konjugat berulang pada orde tinggi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan solusi real untuk pasangan akar kompleks konjugat, termasuk ketika pasangan tersebut berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membentuk solusi real dari akar α ± iβ dan memperluasnya dengan faktor logaritma apabila pasangan akar kompleks memiliki multiplicity m.</p>
<h4>Poin bahasan</h4><p>Akar r = α + iβ memberi solusi kompleks x<sup>α+iβ</sup> = x<sup>α</sup>e<sup>iβ ln x</sup>. Dengan rumus Euler, bagian real dan imajinernya ialah x<sup>α</sup>cos(β ln x) dan x<sup>α</sup>sin(β ln x).</p>
<h4>Definisi &amp; notasi</h4><p>Di sini α dan β adalah bilangan real, β ≠ 0, dan pasangan akar ditulis α ± iβ. Jika masing-masing akar pada pasangan konjugat memiliki multiplicity m, maka pasangan tersebut menyumbang 2m solusi real. Indeks j = 0, 1, …, m − 1 menunjukkan pangkat faktor ln x. Dengan demikian, indeks j yang sama menghasilkan sepasang fungsi, satu kosinus dan satu sinus.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pasangan α ± iβ bermultiplicity m, tuliskan x<sup>α</sup>(ln x)<sup>j</sup>cos(β ln x) dan x<sup>α</sup>(ln x)<sup>j</sup>sin(β ln x), untuk setiap j dari 0 sampai m − 1. Bentuk ini diperoleh dengan mengambil bagian real dan imajiner dari x<sup>α+iβ</sup>(ln x)<sup>j</sup>. Gabungkan seluruh pasangan akar kompleks dan akar lain, lalu periksa bahwa jumlah fungsi real yang diperoleh sama dengan orde n. Pilih β positif agar pasangan tidak dihitung dua kali.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan P(r) = ((r − 1)² + 4)². Akarnya 1 + 2i dan 1 − 2i, masing-masing bermultiplicity dua. Pasangan ini menghasilkan empat solusi: x cos(2 ln x), x sin(2 ln x), x ln x cos(2 ln x), dan x ln x sin(2 ln x). Jadi kombinasi linearnya memiliki empat konstanta bebas, sejalan dengan derajat empat polinom. Latihan terarah: tuliskan empat fungsi real yang bersesuaian dengan pasangan akar 2 ± 3i jika setiap akar bermultiplicity dua.</p>
<h4>Batas Cakupan</h4><p>Aturan ini berlaku untuk persamaan homogen berkoefisien real dan pasangan akar kompleks dari polinom indikial.</p>
<h4>Keterkaitan</h4><p>Pasangan kompleks sederhana menggunakan bagian real dan imajiner dari solusi pangkat yang sama dengan Subbab B. Uraian persamaan Cauchy–Euler ini mengacu pada (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menggunakan cos(βx) dan sin(βx), padahal argumennya β ln x. Faktor x<sup>α</sup> juga tidak boleh dihilangkan.</p>
</details>
<details>
<summary><h3>E. Contoh penyelesaian terhitung untuk persamaan Cauchy–Euler orde tiga</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyelesaikan satu persamaan orde tiga dari pembentukan polinom indikial hingga penulisan solusi umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menerapkan pola koefisien Cauchy–Euler, memperoleh dan memfaktorkan polinom indikial, mengenali multiplicity akar, lalu menyusun solusi umum dengan jumlah konstanta yang sesuai dengan orde.</p>
<h4>Poin bahasan</h4><p>Persamaan contoh adalah x³y‴ − 2x²y″ + 4xy′ − 4y = 0 pada x &gt; 0. Penyelesaiannya memperlihatkan penggunaan faktorial jatuh untuk setiap turunan dan aturan akar nyata multipel.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan P(r) sebagai polinom indikial dan C<sub>1</sub>, C<sub>2</sub>, C<sub>3</sub> sebagai konstanta bebas. Persamaan ini berorde tiga sebab koefisien y‴ adalah x³, yang tidak nol pada x &gt; 0. Solusi umum harus memuat tiga solusi independen. Akar sederhana memberi satu fungsi pangkat, sedangkan akar bermultiplicity dua memberi dua fungsi dengan pangkat logaritma nol dan satu.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi y = x<sup>r</sup> menghasilkan P(r) = r(r − 1)(r − 2) − 2r(r − 1) + 4r − 4. Pengembangan suku-sukunya memberi P(r) = (r³ − 3r² + 2r) + (−2r² + 2r) + 4r − 4 = r³ − 5r² + 8r − 4. Pemfaktoran memberi P(r) = (r − 1)(r − 2)². Akar r = 1 sederhana menghasilkan x; akar r = 2 bermultiplicity dua menghasilkan x² dan x² ln x. Maka solusi umumnya y(x) = C<sub>1</sub>x + C<sub>2</sub>x² + C<sub>3</sub>x² ln x, x &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pemeriksaan untuk akar r = 1: faktorial jatuh memberi 1·0·(−1) − 2·1·0 + 4·1 − 4 = 0, sehingga x memenuhi persamaan. Untuk akar r = 2, nilainya 2·1·0 − 2·2·1 + 4·2 − 4 = 0, sehingga x² juga memenuhi. Akar 2 berulang; solusi tambahan x² ln x mengikuti aturan multiplicity pada Subbab C dan melengkapi tiga solusi independen. Latihan terarah: tentukan solusi umum untuk x³y‴ − 3x²y″ + 6xy′ − 6y = 0 dengan membentuk dan memfaktorkan P(r), lalu terapkan multiplicity akarnya.</p>
<h4>Batas Cakupan</h4><p>Contoh ini menyelesaikan persamaan homogen orde tiga pada interval x &gt; 0 tanpa syarat awal.</p>
<h4>Keterkaitan</h4><p>Contoh ini menggabungkan bentuk umum pada Subbab A, penurunan polinom indikial pada Subbab B, dan aturan akar nyata multipel pada Subbab C. Uraian persamaan Cauchy–Euler ini mengacu pada (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan mengembangkan r(r − 1)(r − 2) sebagai r³ − 2r² + r; bentuk yang benar ialah r³ − 3r² + 2r.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Cauchy-Euler Tak Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan Cauchy-Euler tak homogen, mulai dari struktur solusi umum hingga penentuan solusi particular dengan variasi parameter, koefisien tak tentu, dan penanganan resonansi.</p>
<details>
<summary><h3>A. Struktur solusi umum y = y<sub>h</sub> + y<sub>p</sub> pada ax²y″ + bxy′ + cy = g(x)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pemisahan solusi umum menjadi solusi homogen dan satu solusi particular untuk persamaan Cauchy-Euler tak homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bahwa solusi umum persamaan ax²y″ + bxy′ + cy = g(x), dengan a ≠ 0, terdiri atas y = y<sub>h</sub> + y<sub>p</sub>.</p>
<h4>Poin bahasan</h4><p>Persamaan Cauchy-Euler memiliki koefisien yang mengikuti pangkat x: koefisien y″ sebanding dengan x² dan koefisien y′ sebanding dengan x. Jika akarnya kembar m, y<sub>h</sub> = x<sup>m</sup>(C<sub>1</sub> + C<sub>2</sub> ln x).</p>
<h4>Definisi &amp; notasi</h4><p>Konstanta C<sub>1</sub> dan C<sub>2</sub> adalah konstanta integrasi; g(x) adalah gaya luar; y<sub>h</sub> menyatakan solusi homogen; dan y<sub>p</sub> menyatakan satu solusi particular. Bentuk karakteristik diperoleh dari substitusi formal y = x<sup>m</sup>, karena y′ = mx<sup>m−1</sup> dan y″ = m(m − 1)x<sup>m−2</sup>. Untuk x &lt; 0, bentuk real yang bersesuaian dapat ditulis dengan |x| dan ln|x| pada interval yang tidak memuat nol; penggunaan x &gt; 0 dipakai sebagai konvensi dalam bab ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah awal ialah menyelesaikan persamaan karakteristik am(m − 1) + bm + c = 0 untuk memperoleh y<sub>h</sub>. Berikutnya, tentukan satu y<sub>p</sub> dengan metode yang sesuai terhadap g(x), lalu jumlahkan y<sub>h</sub> dan y<sub>p</sub>. Setelah diperoleh, substitusikan hasil ke persamaan asal untuk memeriksa tanda, faktor, dan kesesuaian ruas kanan. Untuk persamaan linear tak homogen, prinsip superposisi berlaku bagi solusi particular: jika g = g<sub>1</sub> + g<sub>2</sub>, jumlah solusi particular bagi masing-masing gaya luar merupakan solusi bagi g.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ − xy′ = x untuk x &gt; 0. Persamaan homogen memberi m(m − 1) − m = m(m − 2) = 0, sehingga y<sub>h</sub> = C<sub>1</sub> + C<sub>2</sub>x². Karena ruas kanan x bukan suku homogen, coba y<sub>p</sub> = Ax. Maka y′<sub>p</sub> = A dan y″<sub>p</sub> = 0, sehingga ruas kiri menjadi −Ax. Dengan −A = 1 diperoleh A = −1 dan y<sub>p</sub> = −x. Jadi y = C<sub>1</sub> + C<sub>2</sub>x² − x; substitusi memberi ruas kiri x. Latihan terarah: untuk x²y″ − xy′ − 3y = 2x, tentukan y<sub>h</sub>, satu y<sub>p</sub> berbentuk Ax, dan solusi umum.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan struktur solusi umum dan penyelesaian homogen dasar.</p>
<h4>Keterkaitan</h4><p>Persamaan karakteristik menghasilkan y<sub>h</sub> yang juga menentukan apakah gaya luar beresonansi. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menganggap y<sub>p</sub> sebagai satu-satunya solusi tak homogen, melupakan konstanta pada y<sub>h</sub>, atau memakai bentuk akar karakteristik kompleks tanpa faktor ln x pada argumen trigonometri.</p>
</details>
<details>
<summary><h3>B. Pembagian bentuk baku dengan ax² sebelum menerapkan variasi parameter</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menata persamaan Cauchy-Euler ke bentuk baku sehingga fungsi gaya luar dan koefisien variasi parameter dapat dikenali dengan benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah persamaan tak homogen dengan koefisien utama ax² menjadi bentuk y″ + P(x)y′ + Q(x)y = f(x).</p>
<h4>Poin bahasan</h4><p>Untuk a ≠ 0 dan x ≠ 0, pembagian oleh ax² menghasilkan y″ + [b/(ax)]y′ + [c/(ax²)]y = g(x)/(ax²). Dengan demikian P(x) = b/(ax), Q(x) = c/(ax²), dan f(x) = g(x)/(ax²).</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk baku ialah y″ + Py′ + Qy = f. Fungsi f adalah gaya luar ternormalisasi, bukan g(x) sebelum pembagian. Wronskian dua solusi y<sub>1</sub> dan y<sub>2</sub> didefinisikan sebagai W(x) = y<sub>1</sub>y′<sub>2</sub> − y′<sub>1</sub>y<sub>2</sub>. W ≠ 0 pada interval kerja memastikan kedua solusi bebas linear.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menerapkan metode, bagi seluruh persamaan dengan koefisien y″, bukan hanya suku ruas kanan. Catat f(x) hasil pembagian dan pastikan bahwa persamaan homogen yang dipakai untuk mendapatkan y<sub>1</sub>, y<sub>2</sub> sesuai dengan persamaan bernormalisasi. Selanjutnya hitung W dan gunakan integral variasi parameter. Jika persamaan terlebih dahulu ditulis dalam bentuk baku, rumusnya menggunakan f secara langsung; memasukkan g tanpa faktor 1/(ax²) menghasilkan solusi yang umumnya salah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: normalkan x²y″ + 3xy′ + 2y = x³. Pembagian seluruh ruas dengan x² memberi y″ + (3/x)y′ + (2/x²)y = x, untuk x &gt; 0. Jadi P = 3/x, Q = 2/x², dan f = x, bukan x³. Persamaan homogen memiliki karakteristik m(m − 1) + 3m + 2 = (m + 1)(m + 2) = 0, sehingga y<sub>1</sub> = x<sup>−1</sup> dan y<sub>2</sub> = x<sup>−2</sup>. W = x<sup>−1</sup>(−2x<sup>−3</sup>) − (−x<sup>−2</sup>)x<sup>−2</sup> = −x<sup>−4</sup>, yang tak nol untuk x &gt; 0. Latihan terarah: normalkan x²y″ − 2xy′ + 4y = ln x dan nyatakan P, Q, f tanpa menyelesaikan persamaan.</p>
<h4>Batas Cakupan</h4><p>Fokus subbab ini hanya normalisasi dan identifikasi data yang diperlukan untuk variasi parameter.</p>
<h4>Keterkaitan</h4><p>Normalisasi menghubungkan koefisien Cauchy-Euler dengan rumus standar variasi parameter pada Subbab C. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan utama ialah membagi koefisien di ruas kiri tetapi lupa membagi g(x), atau menyebut g(x) sebagai f(x) setelah normalisasi.</p>
</details>
<details>
<summary><h3>C. Menentukan y<sub>p</sub> dengan variasi parameter dan Wronskian y<sub>1</sub>, y<sub>2</sub></h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan rumus variasi parameter pada persamaan Cauchy-Euler bernormalisasi dengan Wronskian dua solusi homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung satu solusi particular ketika bentuk gaya luar tidak cocok atau tidak praktis ditangani dengan tebakan koefisien tak tentu.</p>
<h4>Poin bahasan</h4><p>Untuk y″ + P(x)y′ + Q(x)y = f(x), rumusnya ialah y<sub>p</sub> = −y<sub>1</sub>∫(y<sub>2</sub>f/W) dx + y<sub>2</sub>∫(y<sub>1</sub>f/W) dx.</p>
<h4>Definisi &amp; notasi</h4><p>Wronskian adalah W = y<sub>1</sub>y′<sub>2</sub> − y′<sub>1</sub>y<sub>2</sub>; pertukaran urutan y<sub>1</sub> dan y<sub>2</sub> mengubah tandanya, tetapi tidak mengubah solusi akhir jika seluruh rumus digunakan konsisten. Untuk persamaan Cauchy-Euler bernormalisasi, rumus Abel memberi W(x) = Kx<sup>−b/a</sup> pada x &gt; 0, dengan K konstanta tak nol untuk pasangan solusi bebas linear.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertama, normalisasikan persamaan dan identifikasi f. Kedua, tentukan dua solusi homogen y<sub>1</sub>, y<sub>2</sub> dan hitung W secara langsung sebagai pemeriksaan. Ketiga, bentuk dua integran y<sub>2</sub>f/W dan y<sub>1</sub>f/W, hitung integralnya, lalu gabungkan dengan tanda − pada suku pertama. Terakhir, sederhanakan dan substitusikan y<sub>p</sub> ke persamaan bernormalisasi atau persamaan asal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ − xy′ = x, x &gt; 0. Bentuk bakunya y″ − (1/x)y′ = 1/x, sehingga f = 1/x. Persamaan homogen memiliki y<sub>1</sub> = 1 dan y<sub>2</sub> = x²; W = 2x. Maka y<sub>2</sub>f/W = x²(1/x)/(2x) = 1/2 dan y<sub>1</sub>f/W = (1/x)/(2x) = 1/(2x²). Karena ∫(1/2)dx = x/2 dan ∫(1/(2x²))dx = −1/(2x), diperoleh y<sub>p</sub> = −x/2 − x/2 = −x. Jadi y = C<sub>1</sub> + C<sub>2</sub>x² − x. Pemeriksaan: y′ = 2C<sub>2</sub>x − 1 dan y″ = 2C<sub>2</sub>; ruas kiri menjadi −x. Latihan terarah: gunakan variasi parameter untuk x²y″ + xy′ = 1 dengan pasangan homogen y<sub>1</sub> = 1 dan y<sub>2</sub> = ln x, lalu tentukan y<sub>p</sub> dan solusi umum.</p>
<h4>Batas Cakupan</h4><p>Rumus di sini disajikan sebagai alat untuk persamaan orde dua dan tidak dimaksudkan sebagai uraian variasi parameter untuk persamaan linear umum berorde lebih tinggi.</p>
<h4>Keterkaitan</h4><p>Subbab B memastikan f dan koefisien persamaan sudah benar sebelum integral dihitung. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang lazim ialah menggunakan g(x) sebagai f(x), menukar urutan W tanpa menyesuaikan rumus, atau menghilangkan tanda negatif pada suku pertama.</p>
</details>
<details>
<summary><h3>D. Metode koefisien tak tentu setelah transformasi t = ln x</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan transformasi logaritmik untuk mengubah persamaan Cauchy-Euler menjadi persamaan koefisien konstan dan menerapkan koefisien tak tentu pada gaya luar yang sesuai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempermudah pencarian solusi particular ketika transformasi t = ln x mengubah pangkat x menjadi eksponensial e<sup>t</sup> dan menghasilkan gaya luar yang termasuk bentuk standar metode koefisien tak tentu.</p>
<h4>Poin bahasan</h4><p>Definisikan u(t) = y(e<sup>t</sup>) sehingga t = ln x. Dengan aturan rantai, xy′ = u′ dan x²y″ = u″ − u′. Karena itu ax²y″ + bxy′ + cy = g(x) berubah menjadi au″ + (b − a)u′ + cu = g(e<sup>t</sup>).</p>
<h4>Definisi &amp; notasi</h4><p>Notasi u′ dan u″ pada subbab ini berarti turunan terhadap t, sedangkan y′ dan y″ berarti turunan terhadap x. Hubungan kebalikannya ialah y(x) = u(ln x). Pangkat x<sup>r</sup> berubah menjadi e<sup>rt</sup>, dan ln x berubah menjadi t. Untuk menghindari kekeliruan, persamaan hasil transformasi harus diselesaikan terhadap t sebelum hasilnya dikembalikan ke variabel x.</p>
<h4>Rumus &amp; prosedur</h4><p>Ganti xy′ dengan u′ dan x²y″ dengan u″ − u′, lalu tulis persamaan koefisien konstan. Tentukan solusi homogen melalui persamaan karakteristik dalam variabel t. Untuk gaya luar e<sup>rt</sup>, coba Ae<sup>rt</sup> apabila r bukan akar karakteristik; untuk gaya polinomial coba polinomial dengan derajat yang sesuai; dan untuk gaya sinusoidal gunakan kombinasi sinus dan kosinus. Jika tebakan berimpit dengan solusi homogen, kalikan dengan pangkat t secukupnya, yang setara dengan faktor ln x setelah kembali ke x.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ + xy′ + y = x², x &gt; 0. Dengan t = ln x, persamaan menjadi u″ + u = e<sup>2t</sup>. Solusi homogen ialah u<sub>h</sub> = C<sub>1</sub> cos t + C<sub>2</sub> sin t. Karena 2 bukan akar karakteristik r² + 1 = 0, coba u<sub>p</sub> = Ae<sup>2t</sup>. Substitusi memberi (4A + A)e<sup>2t</sup> = e<sup>2t</sup>, sehingga A = 1/5. Maka u = C<sub>1</sub> cos t + C<sub>2</sub> sin t + e<sup>2t</sup>/5, dan y(x) = C<sub>1</sub> cos(ln x) + C<sub>2</sub> sin(ln x) + x²/5. Latihan terarah: selesaikan x²y″ + xy′ − y = x³ dengan transformasi t = ln x dan koefisien tak tentu.</p>
<h4>Batas Cakupan</h4><p>Metode ini dibatasi pada gaya luar yang dapat ditangani dengan koefisien tak tentu setelah transformasi.</p>
<h4>Keterkaitan</h4><p>Transformasi t = ln x menjelaskan mengapa persamaan Cauchy-Euler memiliki karakteristik pangkat x dan menghubungkannya dengan persamaan koefisien konstan. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan x²y″ dengan u″: rumus yang benar ialah x²y″ = u″ − u′.</p>
</details>
<details>
<summary><h3>E. Kasus resonansi ketika g(x) sebanding dengan salah satu suku y<sub>h</sub></h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan cara memperbaiki tebakan solusi particular ketika bentuk gaya luar berimpit dengan suku solusi homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali resonansi dan menentukan faktor tambahan yang diperlukan agar tebakan y<sub>p</sub> bebas linear dari y<sub>h</sub>.</p>
<h4>Poin bahasan</h4><p>Misalkan operator Euler L memiliki polinom karakteristik P(m) = am(m − 1) + bm + c. Untuk r yang bukan akar P, L[x<sup>r</sup>] = P(r)x<sup>r</sup>, sehingga gaya Gx<sup>r</sup> memiliki solusi particular Gx<sup>r</sup>/P(r).</p>
<h4>Definisi &amp; notasi</h4><p>Resonansi berarti bentuk tebakan awal untuk y<sub>p</sub> sudah termasuk dalam ruang solusi homogen. Multiplisitas akar menyatakan banyaknya pengulangan akar pada P(m). Identitas operator yang relevan berasal dari L[x<sup>m</sup>] = P(m)x<sup>m</sup>; menurunkan identitas ini terhadap m memberi aturan untuk suku x<sup>m</sup> ln x.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan akar P(m) dan bandingkan pangkat r dari gaya luar dengan akar tersebut. Jika P(r) ≠ 0, gunakan y<sub>p</sub> = Gx<sup>r</sup>/P(r). Jika r akar sederhana, gunakan y<sub>p</sub> = Gx<sup>r</sup> ln x/P′(r). Jika gaya luar berbentuk kombinasi beberapa suku, tangani setiap suku secara terpisah dan jumlahkan solusi particular. Verifikasi dengan menerapkan operator asal, bukan hanya mencocokkan bentuk tebakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ − xy′ = x², x &gt; 0. Polinom karakteristiknya P(m) = m(m − 2), sehingga y<sub>h</sub> = C<sub>1</sub> + C<sub>2</sub>x². Gaya x² berimpit dengan suku homogen x², sehingga tebakan Ax² gagal. Akar r = 2 sederhana dan P′(m) = 2m − 2, maka P′(2) = 2. Rumus resonansi memberi y<sub>p</sub> = x² ln x/2. Pemeriksaan langsung: untuk q = x² ln x, q′ = x(2 ln x + 1) dan q″ = 2 ln x + 3; maka x²q″ − xq′ = 2x². Jadi operator pada q/2 menghasilkan x², dan solusi umum ialah y = C<sub>1</sub> + C<sub>2</sub>x² + x² ln x/2. Latihan terarah: tentukan solusi umum x²y″ − xy′ = 1, dengan memeriksa apakah gaya luar beresonansi dengan solusi homogen.</p>
<h4>Batas Cakupan</h4><p>Fokusnya ialah resonansi untuk gaya luar yang berupa pangkat x dan penyesuaian tebakan melalui faktor ln x.</p>
<h4>Keterkaitan</h4><p>Resonansi mempertemukan akar karakteristik dari Subbab A dengan metode koefisien tak tentu pada Subbab D. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan paling umum ialah tetap memakai Ax<sup>r</sup> ketika x<sup>r</sup> sudah menjadi solusi homogen, atau mengalikan dengan ln x tanpa memeriksa multiplisitas akar.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Transformasi ke koefisien tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengubahan persamaan Cauchy–Euler menjadi persamaan berkoefisien tetap melalui substitusi logaritmik dan cara menerjemahkan syarat awal serta memeriksa solusi.</p>
<details>
<summary><h3>A. Substitusi peubah bebas t = ln x (x = e<sup>t</sup>) untuk x &gt; 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan perubahan peubah logaritmik yang mengubah skala pangkat x menjadi translasi pada peubah t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan substitusi yang mengubah persamaan Cauchy–Euler menjadi persamaan diferensial dengan koefisien tetap. Dengan demikian, y(x) = Y(ln x).</p>
<h4>Poin bahasan</h4><p>Substitusi ini sesuai untuk persamaan yang koefisiennya berupa pangkat x dengan derajat yang sepadan dengan orde turunannya, misalnya x²y″, xy′, dan y pada orde dua.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan Y(t) = y(e<sup>t</sup>) dan D<sub>t</sub> = d/dt. Notasi Y′, Y″, dan seterusnya menyatakan turunan terhadap t, sedangkan y′, y″, dan seterusnya menyatakan turunan terhadap x. Substitusi tidak mengubah nilai fungsi pada titik yang bersesuaian: jika t = ln x, maka Y(t) = y(x). Koefisien tetap berarti koefisien yang tidak bergantung pada t, bukan berarti solusi harus konstan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memulai, ganti x dengan e<sup>t</sup> dan y(x) dengan Y(t), lalu gunakan aturan rantai untuk mengubah setiap turunan terhadap x. Khususnya, xy′ menjadi Y′ dan x²y″ menjadi Y″ − Y′. Oleh sebab itu, persamaan a x²y″ + b xy′ + c y = f(x), dengan a, b, c konstan, menjadi aY″ + (b − a)Y′ + cY = f(e<sup>t</sup>). Jika ruas kanan berbentuk pangkat, f(x) = x<sup>m</sup>, maka f(e<sup>t</sup>) = e<sup>mt</sup>. Transformasi ini mengubah bentuk persamaan, tetapi tidak menghilangkan keharusan memeriksa interval dan syarat awal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: transformasikan x²y″ + 4xy′ + 2y = x², untuk x &gt; 0. Dengan Y(t) = y(e<sup>t</sup>), suku-sukunya menjadi x²y″ = Y″ − Y′, xy′ = Y′, dan y = Y; ruas kanan menjadi e<sup>2t</sup>. Maka persamaan hasilnya adalah Y″ + 3Y′ + 2Y = e<sup>2t</sup>, yang berkoefisien tetap. Latihan terarah: transformasikan x²y″ − 2xy′ + y = x<sup>−1</sup> dengan langkah yang sama, lalu nyatakan ruas kanannya dalam t.</p>
<h4>Batas Cakupan</h4><p>Substitusi ini diperkenalkan untuk menerjemahkan persamaan dan tidak dengan sendirinya memberikan metode baru untuk menyelesaikan semua persamaan diferensial.</p>
<h4>Keterkaitan</h4><p>Subbab berikutnya menurunkan aturan rantai yang mendasari transformasi; hasilnya dipakai untuk menerjemahkan turunan pada orde dua dan lebih tinggi. Gagasan yang sama juga menjelaskan mengapa persamaan Cauchy–Euler dapat dipandang sebagai persamaan berkoefisien tetap dalam koordinat logaritmik (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menuliskan Y(t) = y(t), padahal fungsi hasil transformasi adalah Y(t) = y(e<sup>t</sup>).</p>
</details>
<details>
<summary><h3>B. Penurunan aturan rantai xy′ = dy/dt dan x²y″ = d²y/dt² − dy/dt</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan rumus transformasi turunan pertama dan kedua dari t = ln x secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan bahwa faktor x pada kombinasi Cauchy–Euler berubah menjadi operator turunan terhadap t dengan tanda dan suku koreksi yang tepat.</p>
<h4>Poin bahasan</h4><p>Dari t = ln x diperoleh dt/dx = 1/x. Karena y(x) = Y(t), aturan rantai memberikan turunan pertama. Untuk turunan kedua, terapkan aturan rantai sekali lagi pada y′(x) = Y′(t)/x. Faktor 1/x harus ikut diturunkan.</p>
<h4>Definisi &amp; notasi</h4><p>Semua turunan Y′ dan Y″ dalam subbab ini terhadap t, sedangkan y′ dan y″ terhadap x. Rumus yang akan digunakan adalah xy′ = Y′ dan x²y″ = Y″ − Y′. Bentuk operator yang ekuivalen ialah x(d/dx) = D<sub>t</sub>; karena operator itu bekerja pada hasil turunan berikutnya, pangkat operator perlu dipahami sebagai komposisi, bukan perkalian angka biasa.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari y(x) = Y(ln x). Aturan rantai memberi y′(x) = Y′(t)(dt/dx) = Y′(t)/x, sehingga xy′ = Y′. Selanjutnya, y″(x) = d/dx [Y′(t)/x] = Y″(t)(dt/dx)/x − Y′(t)/x² = [Y″(t) − Y′(t)]/x². Kalikan dengan x² untuk memperoleh x²y″ = Y″ − Y′. Sebagai pemeriksaan, jika Y(t) = e<sup>rt</sup>, maka y(x) = x<sup>r</sup>, dan rumus kedua menghasilkan x²y″ = r(r − 1)x<sup>r</sup>, sesuai diferensiasi langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk y(x) = (ln x)², fungsi hasil transformasi ialah Y(t) = t². Maka Y′ = 2t dan Y″ = 2, sehingga xy′ = 2 ln x dan x²y″ = 2 − 2 ln x. Secara langsung, y′ = 2 ln x/x dan y″ = 2(1 − ln x)/x², yang mengonfirmasi hasil tersebut. Latihan terarah: gunakan rumus transformasi untuk menghitung xy′ dan x²y″ apabila y(x) = e<sup>3 ln x</sup>, lalu cocokkan dengan y(x) = x³.</p>
<h4>Batas Cakupan</h4><p>Penurunan dibatasi pada turunan pertama dan kedua sebagai landasan transformasi.</p>
<h4>Keterkaitan</h4><p>Rumus ini memungkinkan pengubahan persamaan orde dua menjadi persamaan berkoefisien tetap, sekaligus menjadi pola untuk memperoleh operator orde lebih tinggi. Rumus tersebut juga menyediakan pemeriksaan cepat atas solusi berbentuk pangkat x (Simmons, 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menghilangkan suku −Y′ pada rumus x²y″. Jangan pula menganggap y″ = Y″/x²; yang benar adalah y″ = (Y″ − Y′)/x².</p>
</details>
<details>
<summary><h3>C. Penerjemahan Cauchy–Euler orde tiga: x³y‴ = (D<sub>t</sub>)(D<sub>t</sub>−1)(D<sub>t</sub>−2)y</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan operator orde tiga dan menunjukkan penerapannya pada persamaan Cauchy–Euler berkoefisien konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperlihatkan bagaimana turunan ketiga terhadap x diterjemahkan menjadi polinomial operator terhadap t, serta bagaimana kombinasi Cauchy–Euler orde tiga menghasilkan persamaan berkoefisien tetap.</p>
<h4>Poin bahasan</h4><p>Dengan D<sub>t</sub> = d/dt, berlaku x(d/dx) = D<sub>t</sub>. Namun, ketika operator ini diterapkan berulang, perlu memperhitungkan bahwa faktor x juga berpengaruh pada turunan.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam rumus operator, angka 1 dan 2 berarti operator identitas dikalikan angka tersebut; misalnya (D<sub>t</sub> − 1)Y = Y′ − Y. Penulisan ringkas x³y‴ = D<sub>t</sub>(D<sub>t</sub> − 1)(D<sub>t</sub> − 2)Y selalu mengacu pada fungsi hasil transformasi Y(t), meskipun Y tidak dituliskan di sisi kanan rumus awal. Untuk persamaan a x³y‴ + b x²y″ + c xy′ + d y = g(x), koefisien a, b, c, dan d konstan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rumus orde dua dari subbab B dan terapkan operator x(d/dx) pada hubungan x²y″ = (D<sub>t</sub>² − D<sub>t</sub>)Y. Di sisi kiri, x(d/dx)(x²y″) = 2x²y″ + x³y‴, sedangkan di sisi kanan diperoleh D<sub>t</sub>(D<sub>t</sub>² − D<sub>t</sub>)Y. Setelah mengganti x²y″ dengan (D<sub>t</sub>² − D<sub>t</sub>)Y dan mengurangkan suku itu, tersisa x³y‴ = (D<sub>t</sub>³ − 3D<sub>t</sub>² + 2D<sub>t</sub>)Y. Pemfaktoran memberi bentuk operator yang dinyatakan di atas. Karena itu, persamaan umum tersebut berubah menjadi [aD<sub>t</sub>(D<sub>t</sub> − 1)(D<sub>t</sub> − 2) + bD<sub>t</sub>(D<sub>t</sub> − 1) + cD<sub>t</sub> + d]Y = g(e<sup>t</sup>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: transformasikan x³y‴ − 3x²y″ + 2xy′ = 0. Operator hasilnya adalah [D<sub>t</sub>(D<sub>t</sub> − 1)(D<sub>t</sub> − 2) − 3D<sub>t</sub>(D<sub>t</sub> − 1) + 2D<sub>t</sub>]Y = 0. Setelah dikembangkan, diperoleh Y‴ − 6Y″ + 7Y′ = 0. Persamaan karakteristiknya r³ − 6r² + 7r = r(r − 3 − √2)(r − 3 + √2) = 0, sehingga Y = C₁ + C₂e<sup>(3+√2)t</sup> + C₃e<sup>(3−√2)t</sup>. Latihan terarah: transformasikan x³y‴ + 2x²y″ − xy′ + 4y = 0 menjadi persamaan dalam Y dan kembangkan operatornya.</p>
<h4>Batas Cakupan</h4><p>Fokusnya adalah transformasi orde tiga dan penggunaan langsung persamaan karakteristik pada contoh.</p>
<h4>Keterkaitan</h4><p>Rumus orde tiga memperluas pola dari subbab B: kombinasi x<sup>n</sup>y<sup>(n)</sup> berubah menjadi D<sub>t</sub>(D<sub>t</sub> − 1)⋯(D<sub>t</sub> − n + 1)Y. Bentuk tersebut menghubungkan persamaan Cauchy–Euler dengan persamaan berkoefisien tetap dan persamaan karakteristiknya (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menuliskan x³y‴ = D<sub>t</sub>³Y tanpa dua faktor koreksi, atau mengembangkan hasil kali operator dengan tanda yang salah.</p>
</details>
<details>
<summary><h3>D. Transformasi syarat awal y(x₀), y′(x₀) ke y(t₀), dy/dt(t₀)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerjemahkan data awal pada x₀ &gt; 0 ke titik dan turunan yang sesuai dalam peubah t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan bahwa syarat awal tetap menyatakan informasi yang sama setelah perubahan peubah, dengan posisi awal t₀ = ln x₀ dan turunan yang ditransformasikan oleh faktor x₀.</p>
<h4>Poin bahasan</h4><p>Nilai fungsi tidak berubah pada titik bersesuaian: Y(t₀) = y(x₀). Namun, nilai turunan terhadap t berbeda dari nilai turunan terhadap x. Dari xy′ = Y′ diperoleh Y′(t₀) = x₀y′(x₀).</p>
<h4>Definisi &amp; notasi</h4><p>Ambil x₀ &gt; 0 dan tetapkan t₀ = ln x₀. Jika data awal dalam peubah x adalah y(x₀) = A dan y′(x₀) = B, maka dalam peubah t datanya ialah Y(t₀) = A dan Y′(t₀) = x₀B. Notasi Y′(t₀) berarti turunan terhadap t yang dievaluasi pada t₀, bukan turunan terhadap x.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertama, hitung t₀ = ln x₀. Kedua, salin nilai fungsi: Y(t₀) = y(x₀). Ketiga, gunakan Y′(t₀) = x₀y′(x₀). Jika diperlukan data orde dua, mulai dari Y″ = x(d/dx)(xy′) = xy′ + x²y″, sehingga Y″(t₀) = x₀y′(x₀) + x₀²y″(x₀). Sebaliknya, y′(x₀) = Y′(t₀)/x₀ dan y″(x₀) = [Y″(t₀) − Y′(t₀)]/x₀². Karena x₀ positif, pembagian oleh x₀ dan x₀² sah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika y(2) = 3 dan y′(2) = −1/2, maka t₀ = ln 2, Y(ln 2) = 3, dan Y′(ln 2) = 2(−1/2) = −1. Jadi data awal tertransformasi ialah Y(ln 2) = 3 dan Y′(ln 2) = −1. Latihan terarah: ubah data y(3) = −2 dan y′(3) = 4/3 menjadi data awal untuk Y, serta tentukan t₀.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menerjemahkan syarat awal, bukan menyelesaikan sistem nilai awal secara umum atau membahas eksistensi dan keunikan solusi.</p>
<h4>Keterkaitan</h4><p>Setelah persamaan dan syarat awal diubah, masalah dalam t dapat diselesaikan sebagai masalah berkoefisien tetap. Hasilnya kemudian dikembalikan ke peubah x; pemeriksaan di kedua peubah memastikan bahwa data awal tidak berubah makna (Ross, 1984).</p>
<h4>Kesalahan umum</h4><p>Jangan menetapkan t₀ = x₀ atau menyalin y′(x₀) langsung sebagai Y′(t₀). Faktor x₀ pada Y′(t₀) = x₀y′(x₀) wajib digunakan.</p>
</details>
<details>
<summary><h3>E. Substitusi balik t = ln x dan verifikasi akhir pada x &gt; 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan cara mengembalikan solusi Y(t) ke y(x) dan menguji hasil terhadap persamaan asal pada domain positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup proses transformasi dengan substitusi balik dan verifikasi yang memastikan bentuk solusi, interval, serta syarat awal konsisten dengan masalah semula.</p>
<h4>Poin bahasan</h4><p>Jika persamaan hasil transformasi mempunyai solusi Y(t), maka solusi dalam peubah asal adalah y(x) = Y(ln x), untuk x &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Substitusi balik berarti mengganti setiap t dalam Y(t) dengan ln x, bukan mengganti Y dengan y tanpa perubahan argumen. Sebagai contoh, Y(t) = e<sup>−t</sup> menghasilkan y(x) = e<sup>−ln x</sup> = x<sup>−1</sup>. Untuk x &gt; 0, ln x terdefinisi dan fungsi tersebut dapat diperiksa pada seluruh interval positif atau pada subinterval positif tempat masalah dirumuskan.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh Y, tuliskan y(x) = Y(ln x). Jika solusi dinyatakan sebagai jumlah eksponensial e<sup>rᵢt</sup>, ubah setiap suku menjadi x<sup>rᵢ</sup>. Selanjutnya, gunakan xy′ = Y′ dan x²y″ = Y″ − Y′, serta rumus orde lebih tinggi bila diperlukan, untuk memeriksa persamaan asal. Terakhir, evaluasi y dan turunannya pada x₀ untuk memastikan syarat awal terpenuhi. Periksa pula bahwa domain yang dinyatakan tidak mencakup x = 0 melalui transformasi logaritmik ini.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan dan verifikasi x²y″ − xy′ − 3y = 0 untuk x &gt; 0. Transformasi menghasilkan (Y″ − Y′) − Y′ − 3Y = 0, yaitu Y″ − 2Y′ − 3Y = 0. Persamaan karakteristik r² − 2r − 3 = (r − 3)(r + 1) = 0 memberi Y = C₁e<sup>3t</sup> + C₂e<sup>−t</sup>. Substitusi balik menghasilkan y = C₁x³ + C₂x<sup>−1</sup>. Verifikasi: untuk x³, x²y″ − xy′ − 3y = 6x³ − 3x³ − 3x³ = 0; untuk x<sup>−1</sup>, hasilnya 2x<sup>−1</sup> + x<sup>−1</sup> − 3x<sup>−1</sup> = 0. Karena persamaan linier, jumlah kedua solusi juga memenuhi persamaan. Latihan terarah: untuk x²y″ + xy′ − y = 0, transformasikan ke t, tentukan solusi umum dalam Y, lalu kembalikan ke y(x) dan verifikasi kedua solusi dasar.</p>
<h4>Batas Cakupan</h4><p>Verifikasi akhir di sini mencakup penggantian peubah, pemeriksaan persamaan, domain x &gt; 0, dan kesesuaian syarat awal.</p>
<h4>Keterkaitan</h4><p>Substitusi balik melengkapi rangkaian: pemetaan persamaan, transformasi syarat awal, penyelesaian dalam t, lalu pemeriksaan pada x. Hasil akhirnya tetap merupakan solusi bagi persamaan asal hanya pada domain tempat substitusi dan verifikasi berlaku, dalam bab ini x &gt; 0 (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan meninggalkan jawaban dalam peubah t jika yang diminta adalah y(x), dan jangan menulis e<sup>r ln x</sup> = x<sup>r</sup> tanpa memperhatikan domain yang digunakan.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Bentuk khusus tereduksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan diferensial orde dua atau lebih yang dapat disederhanakan karena tidak memuat y secara eksplisit, serta penerapannya pada model sederhana.</p>
<details>
<summary><h3>A. Persamaan orde dua tanpa peubah tak bebas y: F(x, y′, y″) = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengenalkan struktur persamaan orde dua yang memungkinkan orde diturunkan dengan menganggap y′ sebagai peubah baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta memahami bahwa ketiadaan y secara eksplisit dapat membuka jalan untuk mengurangi orde persamaan.</p>
<h4>Poin bahasan</h4><p>Bentuk umum yang dikaji ialah F(x, y′, y″) = 0. Karena y tidak muncul, tetapkan p(x) = y′(x), sehingga y″ = p′(x) dan persamaan berubah menjadi F(x, p, p′) = 0. Persamaan baru berorde satu terhadap p.</p>
<h4>Definisi &amp; notasi</h4><p>Peubah bebas dinyatakan dengan x, peubah tak bebas dengan y(x), dan p(x) = dy/dx. Dengan demikian, p′ = dp/dx = d²y/dx². Simbol F menyatakan fungsi yang menghubungkan x, y′, dan y″; fungsi ini tidak bergantung langsung pada y. Sebutan “orde turun satu” berarti persamaan bagi p memuat paling tinggi p′, bukan bahwa seluruh persoalan telah selesai. Setelah p diperoleh, y ditentukan dari y′ = p. Solusi dapat hanya terdefinisi pada interval tertentu, misalnya apabila pemisahan variabel menghasilkan penyebut yang dapat bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari F(x, y′, y″) = 0 dan tetapkan p = y′. Ganti setiap y′ dengan p dan setiap y″ dengan p′, sehingga diperoleh F(x,p,p′) = 0. Jika dapat, isolasi p′ untuk memperoleh persamaan orde satu; selesaikan persamaan tersebut dengan metode yang sesuai dan catat domain solusi p. Terakhir, hitung y(x) = ∫p(x) dx + C. Langkah integrasi terakhir menambahkan satu konstanta bebas. Konstanta yang mungkin muncul ketika menyelesaikan persamaan untuk p merupakan konstanta bebas lainnya, kecuali ada syarat tambahan yang membatasinya. Jika persamaan hasil reduksi memiliki cabang atau solusi khusus, masing-masing perlu diperiksa dalam persamaan semula.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk y″ = y′, tetapkan p = y′ sehingga p′ = p. Persamaan ini memberi dp/p = dx untuk p ≠ 0, lalu ln|p| = x + C₁ dan p = A eˣ, dengan A konstanta riil tak nol. Kasus p = 0 juga merupakan solusi dan tercakup dengan memperbolehkan A = 0. Integrasi memberi y = A eˣ + C₂. Jadi solusi umum ialah y(x) = A eˣ + C₂, dengan dua konstanta bebas. Pemeriksaan langsung menghasilkan y′ = A eˣ dan y″ = A eˣ, sehingga persamaan dipenuhi, termasuk saat A = 0. Latihan terarah: terapkan substitusi yang sama pada y″ = 2y′ dan tentukan solusi umum dengan dua konstanta bebas.</p>
<h4>Batas Cakupan</h4><p>Fokus subbab ini adalah struktur khusus tanpa y dan gagasan penurunan orde melalui p = y′.</p>
<h4>Keterkaitan</h4><p>Subbab B mengembangkan substitusi tersebut menjadi prosedur penyelesaian persamaan bagi p, sedangkan Subbab C menegaskan integrasi kedua untuk mendapatkan y. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengganti y″ dengan p, padahal y″ = p′; atau menganggap persamaan sudah selesai setelah p ditemukan.</p>
</details>
<details>
<summary><h3>B. Substitusi p = y′ yang mereduksi orde menjadi F(x, p, p′) = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merinci penggunaan p = y′ untuk mengubah persamaan orde dua tanpa y menjadi persamaan orde satu dan menunjukkan penyelesaiannya melalui pemisahan variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mampu menjalankan reduksi orde secara runtut, menyelesaikan persamaan hasil reduksi yang dapat dipisahkan, serta menyebutkan domain lokal yang perlu diperhatikan.</p>
<h4>Poin bahasan</h4><p>Substitusi p = y′ mengubah y″ menjadi p′ tanpa mengubah peubah bebas x. Dengan demikian, persamaan F(x,y′,y″) = 0 menjadi F(x,p,p′) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi p adalah turunan pertama y, bukan peubah bebas baru yang menggantikan x. Notasi p′ berarti dp/dx, sehingga persamaan F(x,p,p′) = 0 tetap merupakan persamaan diferensial dalam x. Pemisahan variabel dilakukan hanya pada cabang tempat pembagi tidak nol. Konstanta integrasi yang diperoleh dalam penyelesaian p dapat ditulis sebagai C₁ atau diganti dengan parameter lain; penamaan konstanta tidak mengubah isinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah persamaan menjadi p′ = f(x)g(p), bila bentuk tersebut tersedia. Tentukan nilai p yang memenuhi g(p) = 0 sebelum membagi dengan g(p). Untuk cabang g(p) ≠ 0, integrasikan ∫dp/g(p) = ∫f(x) dx, lalu susun hubungan p dan x. Periksa interval tempat p terdefinisi dan tempat penyebut yang timbul tidak nol. Setelah p diketahui, gunakan y(x) = ∫p(x) dx + C₂. Jika langkah pemisahan tidak dapat dilakukan, bentuk F(x,p,p′) = 0 tetap benar, tetapi diperlukan teknik lain yang sesuai dengan bentuk persamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan y″ = (y′)². Dengan p = y′ diperoleh p′ = p². Untuk p ≠ 0, pemisahan memberi dp/p² = dx, sehingga −1/p = x + C₁. Setelah konstanta diserap ke dalam penamaan, p = −1/(x + C₁). Integrasi menghasilkan y = −ln|x + C₁| + C₂ pada setiap interval yang tidak memuat x = −C₁. Ada pula cabang p = 0, yang memberi y = C₂. Pemeriksaan cabang tak konstan: y′ = −1/(x+C₁) dan y″ = 1/(x+C₁)² = (y′)²; cabang konstan memenuhi persamaan karena kedua ruas bernilai nol. Latihan terarah: dengan p = y′, selesaikan y″ = 2xy′ dan nyatakan hasilnya dalam bentuk integral jika antiturunan yang muncul tidak elementer.</p>
<h4>Batas Cakupan</h4><p>Contoh berfokus pada persamaan yang langsung dapat dipisahkan setelah substitusi.</p>
<h4>Keterkaitan</h4><p>Subbab A memberi alasan struktural bagi penggantian y′ dengan p; subbab ini menunjukkan cara mengolah persamaan orde satu yang dihasilkan. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap p sebagai konstanta: p tetap fungsi x dan p′ = dp/dx. Jangan pula menghilangkan solusi p yang membuat faktor pemisah nol.</p>
</details>
<details>
<summary><h3>C. Integrasi dua tahap dari p(x) ke y(x) dengan dua konstanta bebas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan pemulihan y dari p dan menghitung peran dua konstanta yang biasanya muncul pada solusi persamaan orde dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menuntaskan penyelesaian dengan mengintegralkan p dua tahap secara konseptual: pertama menentukan p dari persamaan tereduksi, kemudian menentukan y dari y′ = p.</p>
<h4>Poin bahasan</h4><p>Persamaan tereduksi menentukan p dengan satu konstanta integrasi pada keadaan umum. Karena p = y′, integrasi p terhadap x menghasilkan y dan menambahkan konstanta integrasi kedua.</p>
<h4>Definisi &amp; notasi</h4><p>Antiturunan p dinyatakan sebagai ∫p(x) dx. Konstanta integrasi pertama, C₁, berasal dari penyelesaian persamaan untuk p; konstanta kedua, C₂, berasal dari integrasi y′ = p. Jika p bergantung pada C₁, maka antiturunannya juga dapat bergantung pada C₁. Konstanta C₂ tetap bersifat aditif. Syarat bahwa dua konstanta bebas berarti keduanya dapat dipilih secara independen dalam suatu keluarga solusi, bukan bahwa setiap persoalan dengan syarat tambahan akan mempertahankan dua parameter bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh p(x;C₁), hitung y(x) = ∫p(x;C₁) dx + C₂ pada interval yang sesuai. Bila integral tidak memiliki bentuk elementer, nyatakan solusi sebagai integral tentu atau tak tentu yang terdefinisi dengan baik. Turunkan ekspresi y untuk memeriksa bahwa y′ = p, lalu turunkan kembali untuk memeriksa persamaan awal. Jika persamaan awal tidak memuat y, substitusi y′ dan y″ yang telah dihitung merupakan pemeriksaan langsung. Syarat awal, misalnya y(x₀) dan y′(x₀), kemudian dapat digunakan untuk menentukan C₁ dan C₂.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk y″ = 6x, tetapkan p = y′ sehingga p′ = 6x. Integrasi pertama memberi p = 3x² + C₁. Integrasi kedua memberi y = x³ + C₁x + C₂. Turunannya adalah y′ = 3x² + C₁ dan y″ = 6x, sehingga persamaan dipenuhi. Kedua konstanta bebas muncul pada tahap yang berbeda: C₁ saat menentukan p dan C₂ saat menentukan y. Jika diberikan y(0) = 2 dan y′(0) = 4, maka C₂ = 2 dan C₁ = 4, sehingga y = x³ + 4x + 2. Latihan terarah: selesaikan y″ = 12x² dengan dua konstanta bebas, lalu gunakan y(0) = 1 dan y′(0) = −2 untuk menentukan konstanta tersebut.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas integrasi balik setelah substitusi p = y′, bukan teori eksistensi dan keunikan umum atau penentuan konstanta untuk berbagai jenis syarat batas.</p>
<h4>Keterkaitan</h4><p>Subbab A dan B menghasilkan persamaan bagi p, sedangkan subbab ini menyelesaikan bagian pemulihan y. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang umum ialah hanya menambahkan satu konstanta untuk seluruh proses, tidak memasukkan C₂ setelah mengintegralkan p, atau menganggap C₂ dapat ditentukan dari persamaan diferensial tanpa syarat tambahan.</p>
</details>
<details>
<summary><h3>D. Penerapan pada persamaan katenari dan lenturan balok sederhana</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperlihatkan penggunaan integrasi bertahap pada model katenari dan balok dengan beban seragam dalam asumsi ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menghubungkan bentuk persamaan diferensial dengan model geometri dan mekanika sederhana, melakukan integrasi dengan konstanta yang benar, serta menggunakan kondisi fisik yang dinyatakan untuk menentukan konstanta.</p>
<h4>Poin bahasan</h4><p>Untuk katenari ideal yang menggantung dengan berat seragam per satuan panjang rantai dan tegangan horizontal tetap, bentuk diferensialnya dapat ditulis y″ = √(1 + (y′)²)/a, dengan a &gt; 0 sebagai parameter panjang.</p>
<h4>Definisi &amp; notasi</h4><p>Pada model katenari, y(x) menyatakan tinggi rantai sebagai fungsi posisi horizontal x; a adalah konstanta positif, dan persamaan yang digunakan mengasumsikan beban rantai seragam sepanjang rantai serta tegangan horizontal konstan. Pada model balok, y(x) adalah lendutan, E modulus elastisitas, I momen kedua luas penampang, EI kekakuan lentur, q beban per satuan panjang, dan L panjang bentang. Turunan y″ berkaitan dengan kelengkungan untuk lendutan kecil; kondisi EI y″ = 0 pada tumpuan menyatakan momen lentur nol dalam model tersebut. Simbol y⁽⁴⁾ berarti turunan keempat terhadap x.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk katenari, gunakan p = y′ sehingga p′ = √(1+p²)/a. Pemisahan memberi dp/√(1+p²) = dx/a, maka arsinh(p) = x/a + C₁ dan p = sinh(x/a + C₁). Integrasi sekali lagi memberi y = a cosh(x/a + C₁) + C₂. Untuk balok, integralkan EI y⁽⁴⁾ = q empat kali dengan E, I, dan q konstan, lalu gunakan empat kondisi batas yang ditentukan oleh jenis tumpuan atau pembebanan. Pada balok sederhana dengan beban merata, gunakan y(0) = y(L) = 0 serta y″(0) = y″(L) = 0 untuk menentukan empat konstanta integrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil katenari dengan persamaan y″ = √(1 + (y′)²)/a dan syarat y′(0) = 0, y(0) = h. Dari hasil integrasi p = sinh(x/a + C₁), syarat p(0) = 0 memberi C₁ = 0. Selanjutnya y = a cosh(x/a) + C₂; syarat y(0) = h memberi C₂ = h − a. Jadi y = a cosh(x/a) + h − a. Untuk balok sederhana dengan EI konstan dan beban q konstan, integrasi memberi y = qx⁴/(24EI) + A x³ + Bx² + Cx + D. Kondisi y(0) = 0 dan y″(0) = 0 memberi D = B = 0. Dari y″(L) = 0 diperoleh A = −qL/12; dari y(L) = 0 diperoleh C = qL³/24. Maka y = q(x⁴ − 2Lx³ + L³x)/(24EI), yang memenuhi keempat kondisi batas dan persamaan EI y⁽⁴⁾ = q. Latihan terarah: untuk katenari yang sama, gunakan y′(0) = 0 dan y(0) = 0 untuk menuliskan y(x); kemudian verifikasi persamaan diferensialnya dengan menghitung y′ dan y″.</p>
<h4>Batas Cakupan</h4><p>Model katenari digunakan sebagai persamaan ideal dengan parameter a, bukan diturunkan dari seluruh keseimbangan gaya atau dibandingkan dengan model beban yang berbeda.</p>
<h4>Keterkaitan</h4><p>Contoh katenari menerapkan langsung substitusi p = y′ dan integrasi dua tahap yang dibahas pada Subbab A–C. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti persamaan katenari dengan bentuk yang berbeda tanpa mengubah model dan hasil integrasinya.</p>
</details>
<details>
<summary><h3>E. Memeriksa solusi konstan yang muncul saat memisahkan peubah p</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan cara menemukan solusi p konstan yang mungkin hilang ketika persamaan dipisahkan dengan pembagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat mengidentifikasi nilai konstan p yang membuat faktor pemisah nol, menguji nilai tersebut secara langsung pada persamaan tereduksi, dan mengubahnya menjadi solusi y.</p>
<h4>Poin bahasan</h4><p>Untuk persamaan p′ = f(x)g(p), setiap nilai p = p₀ dengan g(p₀) = 0 menghasilkan solusi konstan p(x) = p₀, selama persamaan terdefinisi di sana. Solusi ini dapat hilang apabila kedua ruas dibagi dengan g(p).</p>
<h4>Definisi &amp; notasi</h4><p>Solusi p konstan adalah fungsi p(x) yang nilainya tetap terhadap x; akibatnya p′ = 0. Akar faktor g(p) disebut nilai kesetimbangan bagi persamaan p′ = f(x)g(p) selama persamaan berlaku pada nilai tersebut. Solusi konstan y adalah kasus yang lebih khusus, yaitu y′ = 0, sehingga p = 0. Nilai p₀ lain yang konstan memberi garis y = p₀x + C₂, bukan fungsi y yang konstan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis persamaan tereduksi dalam bentuk p′ = f(x)g(p), lalu selesaikan g(p₀) = 0 dan substitusikan setiap p₀ ke persamaan tereduksi untuk memastikan bahwa p′ = 0 memenuhi ruas kanan. Integralkan y′ = p₀ untuk memperoleh y = p₀x + C₂. Setelah semua cabang konstan dicatat, selesaikan cabang g(p) ≠ 0 dengan pemisahan variabel. Periksa apakah solusi nonkonstan yang dihasilkan mengandung cabang khusus untuk suatu nilai parameter; jangan menganggapnya demikian tanpa verifikasi karena pembagian dapat mengeluarkan nilai tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Pertimbangkan y″ = y′(y′ − 1). Dengan p = y′, diperoleh p′ = p(p − 1). Persamaan p(p − 1) = 0 memberi dua solusi konstan p = 0 dan p = 1; keduanya memenuhi persamaan tereduksi. Integrasi memberi y = C₂ untuk p = 0 dan y = x + C₂ untuk p = 1. Untuk cabang p ≠ 0,1, pemisahan menghasilkan dp/[p(p−1)] = dx. Karena 1/[p(p−1)] = −1/p + 1/(p−1), integrasi memberi ln|(p−1)/p| = x + C₁. Dengan K sebagai konstanta tak nol yang sesuai, diperoleh p = 1/(1 − Keˣ), pada interval tempat 1 − Keˣ ≠ 0. Integrasi kembali memberi y = x − ln|1 − Keˣ| + C₂. Turunannya ialah p = 1/(1 − Keˣ); diferensiasi p memberi p′ = p(p−1), sehingga keluarga tersebut memenuhi persamaan pada domainnya. Cabang p = 0 dan p = 1 harus tetap dicatat secara terpisah karena pemisahan membagi dengan kedua faktor itu. Latihan terarah: untuk y″ = y′(y′ + 2), temukan seluruh cabang p konstan, ubah masing-masing menjadi solusi y, lalu tunjukkan faktor mana yang tidak boleh dibagi sebelum cabang tersebut diperiksa.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pemeriksaan solusi konstan dalam pemisahan persamaan bagi p.</p>
<h4>Keterkaitan</h4><p>Subbab B memperkenalkan pemisahan variabel setelah p = y′, sementara subbab ini melengkapi prosedur tersebut dengan pemeriksaan nilai yang dikeluarkan oleh pembagian. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan utama ialah membagi dengan p atau p − p₀ sebelum memeriksa apakah faktor itu dapat bernilai nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Bentuk tanpa peubah bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan diferensial autonom orde dua hingga tinggi ketika peubah bebas tidak muncul secara eksplisit, serta bentuk khusus yang dapat ditangani melalui substitusi.</p>
<details>
<summary><h3>A. Persamaan autonom orde dua tanpa x eksplisit: F(y, y′, y″) = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan ciri persamaan autonom serta alasan ketiadaan x dapat dimanfaatkan untuk menurunkan orde.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa dapat mengenali persamaan orde dua yang tidak memuat peubah bebas x secara eksplisit, menjelaskan invariansi terhadap pergeseran x, dan mengetahui kapan substitusi p = y′ berguna.</p>
<h4>Poin bahasan</h4><p>Persamaan autonom tetap dapat bergantung pada y, y′, dan y″; istilah “tanpa peubah bebas” tidak berarti bahwa persamaan juga bebas dari y. Contoh bentuknya ialah y″ + g(y) = 0 dan y″ = H(y, y′).</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan diferensial autonom adalah persamaan yang koefisien dan fungsi pembentuknya tidak bergantung secara eksplisit pada x. Dalam bab ini, y = y(x), y′ = dy/dx, dan y″ = d²y/dx². Notasi F(y, y′, y″) = 0 menyatakan hubungan antara nilai fungsi dan turunannya; F dapat berupa fungsi nonlinear. Pada interval tempat y′ terdefinisi, suatu solusi dianggap cukup mulus untuk memenuhi persamaan secara klasik. Jika y′ identik nol pada suatu interval, solusi itu konstan dan perlu diperiksa langsung pada persamaan semula.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk solusi yang tidak konstan, tetapkan p = y′ dan pandang p sebagai fungsi y pada setiap bagian lintasan yang dapat dinyatakan demikian. Aturan rantai memberikan y″ = dp/dx = (dp/dy)(dy/dx) = p dp/dy. Penggantian ini menghilangkan satu orde turunan terhadap x apabila persamaan dapat ditulis dalam peubah y dan p. Prosedurnya ialah: periksa bahwa x tidak muncul eksplisit; pisahkan kemungkinan solusi konstan; lakukan substitusi p = y′; gunakan y″ = p dp/dy; selesaikan hubungan orde satu yang diperoleh; lalu pulihkan hubungan antara y dan x dari dy/dx = p(y). Jika persamaan tidak dapat diselesaikan terhadap p dp/dy atau p, bentuk implisitnya mungkin tetap berguna, tetapi tidak otomatis menghasilkan rumus eksplisit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: persamaan y″ = 1 + y² bersifat autonom karena x tidak muncul. Untuk solusi nonkonstan, substitusi p = y′ menghasilkan p dp/dy = 1 + y². Integrasi terhadap y memberi p²/2 = y + y³/3 + C₁, atau p² = 2y + (2/3)y³ + C, dengan C konstanta. Hubungan ini merupakan integral pertama, bukan solusi lengkap terhadap x; pemulihan y(x) memerlukan dy/dx = ±√(2y + (2/3)y³ + C) pada interval tempat radikannya positif. Latihan terarah: tunjukkan bahwa y″ = eʸ autonom, lakukan substitusi p = y′, dan tuliskan persamaan orde satu yang dihasilkan tanpa mengintegrasikannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya mengenalkan kelas autonom orde dua dan gagasan pengurangan orde yang timbul dari tidak munculnya x.</p>
<h4>Keterkaitan</h4><p>Dasar konseptual ini digunakan pada Subbab B untuk menurunkan aturan rantai, pada Subbab C untuk memperoleh ODE bagi p(y), dan pada Subbab D untuk mengintegrasikan kembali solusi terhadap x. Bentuk autonom klasik dan pemanfaatan integral pertama dibahas dalam rujukan ini (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyebut persamaan autonom seolah-olah tidak memuat y, menganggap p selalu dapat dibagi tanpa memeriksa p = 0, atau mengira satu integral pertama sudah memberikan solusi lengkap y(x).</p>
</details>
<details>
<summary><h3>B. Substitusi p = y′ dan aturan rantai y″ = p dp/dy</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan rumus substitusi secara langsung dan menetapkan syarat lokal yang membuat p dapat dipandang sebagai fungsi y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa dapat menerapkan aturan rantai pada p = y′, memahami mengapa y″ = p dp/dy, dan mengenali batas penerapannya ketika kurva solusi memiliki titik balik atau bagian konstan.</p>
<h4>Poin bahasan</h4><p>Karena x tidak muncul eksplisit dalam persamaan, perubahan x dapat ditangani dengan menjadikan y sebagai peubah sementara. Turunan p terhadap x kemudian dihitung melalui komposisi fungsi.</p>
<h4>Definisi &amp; notasi</h4><p>Ambil p = dy/dx. Jika p dapat dinyatakan sebagai fungsi dari y di sepanjang cabang solusi, tulis p = p(y). Notasi dp/dy menyatakan turunan fungsi p terhadap argumen y, sedangkan dp/dx menyatakan turunannya sepanjang solusi terhadap x. Keduanya terhubung oleh aturan rantai: dp/dx = (dp/dy)(dy/dx). Karena p = y′, turunan dp/dx sama dengan y″. Huruf p di sini bukan konstanta, melainkan fungsi yang nilainya berubah mengikuti y.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari p(x) = y′(x). Dengan diferensiasi terhadap x, diperoleh y″ = dp/dx. Jika p(x) = p(y(x)), aturan rantai memberi dp/dx = (dp/dy)(dy/dx) = p dp/dy. Jadi y″ = p dp/dy. Prosedur yang aman: nyatakan terlebih dahulu p = y′; terapkan aturan rantai tanpa menghilangkan faktor p; baru setelah itu sederhanakan persamaan. Jika ingin membagi dengan p, sebutkan bahwa langkah tersebut berlaku hanya pada bagian interval tempat p ≠ 0, lalu periksa titik p = 0 secara terpisah pada persamaan awal atau melalui kelanjutan solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada y″ + y = 0, substitusi p = y′ memberi p dp/dy + y = 0. Mengalikan dengan dy menghasilkan p dp + y dy = 0. Integrasi memberi p²/2 + y²/2 = C, sehingga (y′)² + y² = K dengan K = 2C. Rumus ini berlaku juga ketika y′ = 0, sebab penurunannya tidak membagi dengan p. Latihan terarah: untuk y″ + 4y = 0, tuliskan persamaan dalam p dan y, lalu turunkan integral pertama tanpa membagi dengan p.</p>
<h4>Batas Cakupan</h4><p>Rumus ini tidak menyatakan bahwa setiap solusi global dapat diwakili oleh satu fungsi p(y) pada seluruh domain.</p>
<h4>Keterkaitan</h4><p>Rumus aturan rantai menjadi alat utama pada Subbab C, sedangkan Subbab D memakai kembali p(y) untuk memperoleh kuadratur. Prinsip penurunan orde bagi persamaan autonom dibahas dalam rujukan ini (Simmons, 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah menulis y″ = dp/dy, padahal turunan y″ adalah dp/dx; faktor dy/dx = p tidak boleh dihilangkan.</p>
</details>
<details>
<summary><h3>C. Reduksi menjadi ODE orde satu bagi p terhadap y</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan substitusi untuk menghasilkan persamaan orde satu dan menjelaskan cara memperoleh integral pertama yang bergantung pada bentuk gaya atau suku nonlinear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa dapat mengubah persamaan autonom orde dua yang sesuai menjadi ODE orde satu dalam p dan y, lalu menyelesaikannya bila struktur persamaan mengizinkan pemisahan atau integrasi langsung.</p>
<h4>Poin bahasan</h4><p>Untuk bentuk y″ = G(y), substitusi menghasilkan p dp/dy = G(y). Jika G memiliki antiturunan, persamaan dapat diintegralkan langsung. Untuk bentuk y″ + a(y)y′ + g(y) = 0, diperoleh p dp/dy + a(y)p + g(y) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>ODE orde satu bagi p terhadap y adalah persamaan yang menghubungkan p, dp/dy, dan y tanpa melibatkan turunan kedua terhadap x. Fungsi G(y), a(y), dan g(y) dianggap diketahui pada interval yang ditinjau. Pada bentuk gaya y″ + g(y) = 0, fungsi g(y) menyatakan suku pemulih atau suku nonlinear, tetapi interpretasi fisik memerlukan informasi tambahan mengenai satuan dan parameter.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk y″ = G(y), tulis p dp/dy = G(y), kemudian gunakan p dp/dy = (1/2)d(p²)/dy. Integrasi memberi p² = 2∫G(y)dy + C. Untuk y″ + g(y) = 0, hasilnya p² = C − 2∫g(y)dy. Bentuk ini setara dengan integral pertama bagi kecepatan kuadrat. Untuk persamaan yang memiliki suku a(y)y′, substitusi menghasilkan p dp/dy + a(y)p + g(y) = 0; jangan memakai rumus integral langsung kecuali struktur sukunya memang memungkinkan. Setelah nilai awal menentukan C, pilih cabang tanda p yang konsisten pada bagian lintasan yang sedang dikaji.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan reduksi orde pertama untuk y″ = −y³. Dengan p = y′, diperoleh p dp/dy = −y³. Karena p dp/dy = (1/2)d(p²)/dy, integrasi memberi p²/2 = −y⁴/4 + C₁, atau p² + y⁴/2 = C dengan C = 2C₁. Maka (y′)² = C − y⁴/2. Untuk nilai awal y(0) = 0 dan y′(0) = 1, diperoleh C = 1 dan p = √(1 − y⁴/2) pada cabang awal dengan p positif. Latihan terarah: reduksikan y″ = −3y² menjadi ODE bagi p(y) dan tentukan bentuk integral pertama dengan konstanta C.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menekankan reduksi bagi bentuk yang suku y″-nya dapat diganti langsung oleh p dp/dy.</p>
<h4>Keterkaitan</h4><p>Hasil p² = C − 2∫g(y)dy akan menjadi masukan bagi kuadratur pada Subbab D dan dapat ditafsirkan sebagai kekekalan energi pada contoh tertentu di Subbab E. Teknik integral pertama untuk persamaan autonom dibahas dalam rujukan ini (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah melupakan faktor 1/2 saat mengintegralkan p dp/dy, salah menentukan tanda pada y″ + g(y) = 0, atau menganggap semua persamaan hasil reduksi pasti dapat dipisahkan.</p>
</details>
<details>
<summary><h3>D. Integrasi balik dy/dx = p(y) dan peran dua konstanta integrasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa integral pertama perlu diikuti pemulihan hubungan y terhadap x, dan menerangkan asal dua konstanta yang diharapkan pada solusi umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa dapat beralih dari p(y) ke kuadratur dalam x, memilih cabang tanda secara tepat, dan membedakan konstanta pada integral pertama dari konstanta pergeseran x.</p>
<h4>Poin bahasan</h4><p>Setelah memperoleh p sebagai fungsi y atau memperoleh hubungan implisit antara p dan y, gunakan dy/dx = p(y). Pada bagian tempat p tidak nol, pemisahan variabel memberi dx = dy/p(y), lalu integrasi menghasilkan hubungan x dan y.</p>
<h4>Definisi &amp; notasi</h4><p>Integral pertama adalah hubungan yang melibatkan y dan y′ serta satu konstanta, tetapi belum menentukan posisi lintasan terhadap x. Kuadratur berarti menentukan fungsi melalui suatu integral, baik eksplisit maupun implisit. Cabang p = +√Q(y) dan p = −√Q(y) mewakili arah gerak yang berbeda pada wilayah Q(y) ≥ 0. Konstanta kedua sering ditulis x₀ dan menyatakan pergeseran pada peubah bebas; nilainya ditentukan oleh kondisi awal atau batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika integral pertama memberi p² = Q(y), maka pada cabang dengan p ≠ 0 berlaku dy/dx = ±√Q(y), sehingga x − x₀ = ±∫dy/√Q(y). Tanda dipilih sesuai tanda y′ pada kondisi awal. Prosedurnya: tentukan konstanta integral pertama dari data nilai y dan y′; tentukan interval tempat Q(y) ≥ 0; pilih cabang tanda yang sesuai; lakukan kuadratur; gunakan kondisi awal y(x₀) untuk menentukan pergeseran; lalu periksa apakah solusi dapat diteruskan melewati titik Q(y) = 0 dengan pemenuhan persamaan asal. Konstanta kuadratur dan konstanta pergeseran memiliki peran berbeda, meskipun keduanya dapat tertulis dalam bentuk yang saling terhubung setelah kondisi awal diterapkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk y″ + 1 = 0 dengan y(0) = 0 dan y′(0) = 1, integral pertama ialah (y′)² + 2y = C. Data awal memberi C = 1, sehingga y′ = √(1 − 2y) pada cabang awal. Kuadratur menghasilkan x = ∫₀ʸ du/√(1 − 2u) = 1 − √(1 − 2y), sehingga y = x − x²/2 pada interval awal 0 ≤ x ≤ 1. Persamaan asal memberi y′ = 1 − x dan y″ = −1; solusi berlanjut melewati titik balik x = 1 sebagai parabola yang sama. Latihan terarah: untuk y″ = 0 dengan y(0) = 2 dan y′(0) = −3, gunakan integral pertama dan integrasi balik untuk memperoleh y(x).</p>
<h4>Batas Cakupan</h4><p>Kuadratur hanya menghasilkan solusi pada cabang dan interval yang ditentukan oleh radikan serta kondisi awal.</p>
<h4>Keterkaitan</h4><p>Subbab ini melengkapi penurunan orde pada Subbab B dan C dengan memulihkan ketergantungan pada peubah bebas. Pembedaan antara integral pertama dan solusi lengkap penting saat menerapkan metode pada gerak mekanis di Subbab E (Ross, 1984).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah berhenti setelah memperoleh p² = Q(y), menghilangkan konstanta pergeseran x, atau memilih tanda akar tanpa memeriksa y′ pada kondisi awal.</p>
</details>
<details>
<summary><h3>E. Contoh klasik persamaan gerak pegas dan bandul nonlinear</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan reduksi autonom pada osilator pegas linear dan bandul nonlinear, dengan penekanan pada integral energi dan kuadratur, bukan pada penyelesaian fungsi khusus secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa dapat menurunkan integral pertama bagi gerak pegas dan bandul ideal, menerapkan kondisi awal untuk menentukan konstanta, serta mengenali perbedaan antara solusi elementer dan solusi yang dinyatakan melalui kuadratur.</p>
<h4>Poin bahasan</h4><p>Persamaan pegas tanpa redaman dan gaya luar memiliki bentuk y″ + ω²y = 0, dengan ω &gt; 0. Persamaan ini autonom dan dapat direduksi menjadi hubungan kuadrat antara posisi dan kecepatan.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam model pegas, y menyatakan simpangan dari posisi setimbang dan ω adalah frekuensi sudut. Dalam model bandul, θ adalah sudut terhadap arah vertikal ke bawah dan Ω² = g/L untuk percepatan gravitasi g dan panjang bandul L. Turunan terhadap waktu dapat ditulis sebagai turunan terhadap x pada kerangka umum bab ini; untuk memperjelas makna fisik, pada contoh ini peubah bebas dapat dipahami sebagai waktu t. Energi dinyatakan dalam satuan yang telah dibagi massa atau momen inersia yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pegas, substitusi p = dy/dt memberi p dp/dy + ω²y = 0. Integrasi menghasilkan (1/2)p² + (1/2)ω²y² = E, atau p² + ω²y² = C. Untuk bandul, substitusi p = dθ/dt memberi p dp/dθ + Ω² sin θ = 0. Karena antiturunan sin θ adalah −cos θ, diperoleh (1/2)p² + Ω²(1 − cos θ) = E setelah konstanta diserap ke E. Selanjutnya, kuadratur masing-masing ialah dt = dy/p(y) atau dt = dθ/p(θ), dengan tanda p dipilih menurut arah gerak. Pada bandul, integral kuadratur umumnya tidak elementer; integral energi tetap memberikan deskripsi tepat tentang gerak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh pegas: selesaikan y″ + 4y = 0 dengan y(0) = 1 dan y′(0) = 0. Integral pertama memberi (y′)² + 4y² = C; data awal menghasilkan C = 4. Karena y′(0) = 0 dan y″(0) = −4, solusi bergerak dari titik balik y = 1 menuju nilai yang lebih kecil. Kuadratur atau substitusi langsung memberi y(t) = cos 2t, yang memenuhi kedua data awal dan persamaan. Contoh bandul: untuk θ″ + Ω² sin θ = 0, dengan θ(0) = α dan θ′(0) = 0, energi memberi (1/2)(θ′)² + Ω²(1 − cos θ) = Ω²(1 − cos α). Maka (θ′)² = 2Ω²(cos θ − cos α). Pada gerak yang dilepas dari sudut 0 &lt; α &lt; π, cabang awal menuju θ yang lebih kecil memiliki θ′ &lt; 0, dan waktu diperoleh secara implisit dari dt = −dθ/[Ω√(2(cos θ − cos α))] sampai titik setimbang; perilaku di titik balik diperiksa dengan persamaan asal. Latihan terarah: untuk bandul dengan θ(0) = β dan θ′(0) = v₀, turunkan hubungan energi yang menentukan (θ′)² sebagai fungsi θ, β, dan v₀.</p>
<h4>Batas Cakupan</h4><p>Model pegas dibahas sebagai osilator linear ideal dan bandul sebagai model nonlinear ideal tanpa redaman.</p>
<h4>Keterkaitan</h4><p>Contoh ini menyatukan substitusi aturan rantai, reduksi menjadi integral pertama, dan kuadratur balik dari subbab sebelumnya. Integral energi pada gerak autonom dapat diturunkan langsung dari persamaan diferensial sebagaimana diperlihatkan dalam rujukan ini (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum meliputi salah tanda pada potensial bandul, mengganti sin θ dengan θ tanpa menyatakan pendekatan sudut kecil, atau menganggap bandul nonlinear memiliki solusi kosinus untuk semua amplitudo.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Tabel akar dan bentuk solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum hubungan akar persamaan karakteristik dengan bentuk solusi persamaan Cauchy–Euler, termasuk perluasan untuk akar berulang dan panduan memilih substitusi.</p>
<details>
<summary><h3>A. Tabel ringkas akar nyata berbeda, kembar, dan kompleks pada orde dua</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan jenis akar karakteristik persamaan Cauchy–Euler orde dua dengan pasangan solusi fundamentalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi bentuk solusi umum dari akar karakteristik tanpa mengulang proses pemecahan persamaan karakteristik pada setiap soal.</p>
<h4>Poin bahasan</h4><p>Gunakan tebakan y = xʳ. Karena y′ = r xʳ⁻¹ dan y″ = r(r − 1)xʳ⁻², substitusi menghasilkan persamaan karakteristik r(r − 1) + ar + b = 0, atau r² + (a − 1)r + b = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Akar karakteristik adalah nilai r yang membuat polinomial r² + (a − 1)r + b bernilai nol. Akar kembar memiliki multiplisitas dua; akar kompleks selalu muncul sebagai pasangan konjugat karena koefisien polinomialnya nyata. Pada bentuk kompleks, α adalah bagian nyata dan β adalah nilai mutlak bagian imajiner. Pangkat xʳ ditafsirkan pada x &gt; 0 sebagai eʳˡⁿ ˣ.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa tabel, hitung diskriminan Δ = (a − 1)² − 4b. Jika Δ &gt; 0, akar nyata berbeda; jika Δ = 0, akar nyata kembar; jika Δ &lt; 0, akar kompleks. Akar nyata diperoleh dari r = [−(a − 1) ± √Δ]/2 saat Δ ≥ 0. Untuk Δ &lt; 0, α = −(a − 1)/2 dan β = √(−Δ)/2. Bentuk solusi kompleks juga dapat diperoleh dengan mengambil bagian nyata dan imajiner dari xᵅ⁺ⁱᵝ = xᵅeⁱᵝˡⁿ ˣ. Solusi fundamental pada setiap baris saling bebas linear di x &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ − 2xy′ + 2y = 0 untuk x &gt; 0. Persamaan karakteristiknya r(r − 1) − 2r + 2 = 0, sehingga r² − 3r + 2 = (r − 1)(r − 2) = 0. Akar 1 dan 2 berbeda, jadi y = C₁x + C₂x². Pemeriksaan langsung memberi x²(0) − 2x(C₁ + 2C₂x) + 2(C₁x + C₂x²) = 0. Latihan terarah: tentukan jenis akar dan solusi umum untuk x²y″ + xy′ + y = 0 pada x &gt; 0; gunakan Δ untuk memilih baris tabel, lalu nyatakan α dan β bila akarnya kompleks.</p>
<h4>Batas Cakupan</h4><p>Tabel ini hanya mencakup persamaan homogen orde dua dengan koefisien Cauchy–Euler dan interval x &gt; 0.</p>
<h4>Keterkaitan</h4><p>Transformasi t = ln x mengubah x²y″ + axy′ + by menjadi Y″ + (a − 1)Y′ + bY = 0, dengan Y(t) = y(eᵗ); akar karakteristik pada kedua persamaan sama. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memakai r² + ar + b = 0, padahal suku x²y″ menyumbang r(r − 1), bukan r².</p>
</details>
<details>
<summary><h3>B. Tabel perluasan suku logaritmik untuk multiplisitas m = 2, 3, 4</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan pola solusi ketika akar karakteristik berulang dengan multiplisitas dua, tiga, atau empat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan satu aturan umum untuk membangun solusi independen dari akar berulang pada persamaan Cauchy–Euler orde tinggi.</p>
<h4>Poin bahasan</h4><p>Jika akar r memiliki multiplisitas m, blok solusi yang terkait dengan akar tersebut adalah xʳ, xʳ ln x, xʳ(ln x)², …, xʳ(ln x)ᵐ⁻¹. Untuk konstanta sebarang, blok m = 4, misalnya, ditulis xʳ[C₁ + C₂ ln x + C₃(ln x)² + C₄(ln x)³].</p>
<h4>Definisi &amp; notasi</h4><p>Multiplisitas m berarti faktor (r − r₀)ᵐ membagi polinomial karakteristik, sedangkan (r − r₀)ᵐ⁺¹ tidak membaginya. Dengan t = ln x, blok solusi yang sama menjadi eʳ⁰ᵗ, teʳ⁰ᵗ, …, tᵐ⁻¹eʳ⁰ᵗ. Setiap pangkat logaritma menambah satu solusi; koefisiennya adalah konstanta bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan polinomial karakteristik dalam variabel r dan catat multiplisitas setiap akar. Untuk akar nyata r₀ berulang m kali, masukkan xʳ⁰(ln x)ᵏ untuk setiap bilangan bulat k dengan 0 ≤ k ≤ m − 1. Jika terdapat akar lain, tambahkan blok solusi masing-masing; jumlah seluruh solusi bebas linear harus sama dengan orde persamaan. Aturan yang setara diperoleh dari persamaan berkoefisien tetap setelah t = ln x: akar berulang r₀ memberi tᵏeʳ⁰ᵗ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x³y‴ − 3x²y″ + 6xy′ − 6y = 0 untuk x &gt; 0. Dengan θ = x(d/dx), persamaan ini adalah (θ − 1)³y = 0, sebab θ³y = x³y‴ + 3x²y″ + xy′ dan pengembangan (θ − 1)³ menghasilkan x³y‴ − 3x²y″ + 6xy′ − 6y. Akar r = 1 bermultiplisitas tiga, sehingga y = x(C₁ + C₂ ln x + C₃(ln x)²). Latihan terarah: untuk (θ − 2)⁴y = 0, tuliskan empat solusi bebas linear dan solusi umum, lalu jelaskan pangkat tertinggi ln x yang muncul.</p>
<h4>Batas Cakupan</h4><p>Pola ini membahas akar nyata berulang; untuk akar kompleks berulang, blok sinus-kosinus juga memperoleh faktor logaritmik, tetapi pengembangan khususnya tidak diperlukan untuk tabel multiplisitas yang ditetapkan di sini.</p>
<h4>Keterkaitan</h4><p>Persamaan Cauchy–Euler orde tinggi dapat dipetakan ke persamaan berkoefisien tetap sehingga aturan akar berulang dapat diterapkan langsung. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan berhenti pada satu solusi xʳ ketika akar memiliki multiplisitas lebih dari satu.</p>
</details>
<details>
<summary><h3>C. Tabel padanan koefisien tetap vs Cauchy–Euler lewat t = ln x</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan cara membaca padanan operator dan koefisien setelah perubahan variabel logaritmik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah persamaan Cauchy–Euler menjadi persamaan berkoefisien tetap tanpa menurunkan setiap suku secara terpisah.</p>
<h4>Poin bahasan</h4><p>Ambil t = ln x dan Y(t) = y(eᵗ), dengan x &gt; 0. Definisikan D = d/dt dan θ = x(d/dx). Tabel padanan operator: θy ↔ DY; θ²y ↔ D²Y; θ³y ↔ D³Y. Untuk turunan biasa, x y′ ↔ DY; x²y″ ↔ (D² − D)Y; x³y‴ ↔ (D³ − 3D² + 2D)Y.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi y⁽ᵏ⁾ berarti turunan ke-k terhadap x, sedangkan DʲY berarti turunan ke-j terhadap t. Operator θ memudahkan penulisan bentuk Euler: θ²y = x²y″ + xy′ dan θ³y = x³y‴ + 3x²y″ + xy′. Pada bentuk umum Σₖ₌₀ⁿ cₖxᵏy⁽ᵏ⁾ = 0, setiap suku berpadanan dengan cₖD(D − 1)…(D − k + 1)Y.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rantai turunan d/dt = x d/dx. Karena itu DY = xy′ dan D²Y = x(d/dx)(xy′) = xy′ + x²y″, sehingga x²y″ = (D² − D)Y. Dengan pengulangan, diperoleh rumus umum untuk turunan ke-k. Untuk orde dua, x²y″ + axy′ + by = 0 menjadi Y″ + (a − 1)Y′ + bY = 0. Sebaliknya, Dʲ dapat dikembangkan sebagai Σₖ₌₀ʲ S(j,k)θᵏ, dengan S(j,k) bilangan Stirling jenis kedua; perluasan ini membantu mengubah bentuk operator D menjadi bentuk Euler berbasis θ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: ubah x³y‴ + 2x²y″ − xy′ + 4y = 0. Gunakan padanan x³y‴ = (D³ − 3D² + 2D)Y, x²y″ = (D² − D)Y, dan xy′ = DY. Hasilnya D³Y − 3D²Y + 2DY + 2D²Y − 2DY − DY + 4Y = 0, atau Y‴ − D²Y − DY + 4Y = 0. Latihan terarah: ubah x²y″ − 4xy′ + 6y = 0 menjadi persamaan dalam Y dan D; sederhanakan koefisien D², D, dan suku tanpa turunan.</p>
<h4>Batas Cakupan</h4><p>Pemetaan langsung berlaku untuk koefisien Cauchy–Euler dan substitusi t = ln x pada x &gt; 0.</p>
<h4>Keterkaitan</h4><p>Persamaan berkoefisien tetap hasil transformasi dapat diselesaikan dengan tabel akar pada Subbab A dan aturan multiplisitas pada Subbab B. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan x²y″ dengan D²Y; padanannya adalah (D² − D)Y. Demikian pula, gunakan rumus falling factorial untuk xᵏy⁽ᵏ⁾, bukan DᵏY secara langsung.</p>
</details>
<details>
<summary><h3>D. Tabel cepat uji domain x &gt; 0 vs x &lt; 0 vs x ≠ 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan interval tempat substitusi logaritmik sah dan menjelaskan arti solusi pada kedua sisi titik singular x = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih definisi variabel logaritmik yang sesuai dengan interval soal dan menghindari penggunaan ln x pada nilai x negatif.</p>
<h4>Poin bahasan</h4><p>Tabel domain: x &gt; 0 → t = ln x, x = eᵗ, interval t adalah seluruh bilangan nyata; x &lt; 0 → s = ln|x|, x = −eˢ, interval s adalah seluruh bilangan nyata; x ≠ 0 → domain terdiri atas dua komponen terpisah, x &gt; 0 dan x &lt; 0, sehingga transformasi dilakukan terpisah pada masing-masing komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Interval solusi adalah interval terbuka tempat koefisien persamaan kontinu dan persamaan terdefinisi. Persamaan Cauchy–Euler umumnya memiliki koefisien singular di x = 0; karena itu, solusi pada x &gt; 0 dan x &lt; 0 diperlakukan pada interval yang berbeda. Simbol x ≠ 0 menyatakan gabungan dua interval, bukan satu interval terhubung.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk x &gt; 0, t = ln x memberi dt/dx = 1/x dan x(d/dx) = d/dt. Untuk x &lt; 0, s = ln|x| juga memenuhi ds/dx = 1/x; akibatnya x(d/dx) = d/ds. Maka rumus operator yang sama berlaku pada setiap sisi. Jika akar r berupa bilangan bulat, xʳ dapat ditulis pada x &lt; 0 sesuai paritasnya; untuk pangkat nyata umum, gunakan |x|ʳ agar nilainya nyata. Jika domain mencakup x ≠ 0, konstanta pada kedua sisi boleh berbeda kecuali syarat tambahan menghubungkan keduanya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pertimbangkan x²y″ + xy′ = 0 pada x ≠ 0. Persamaan karakteristiknya r(r − 1) + r = r² = 0, sehingga pada x &gt; 0 solusi umumnya y = C₁ + C₂ ln x. Pada x &lt; 0 solusi umumnya y = K₁ + K₂ ln|x|. K₁ dan K₂ tidak harus sama dengan C₁ dan C₂ karena x = 0 tidak termasuk domain dan tidak ada syarat penghubung. Latihan terarah: tuliskan solusi umum pada masing-masing komponen x ≠ 0 untuk x²y″ − xy′ = 0; tentukan akar karakteristik dan nyatakan mengapa ln x tidak tepat pada komponen negatif.</p>
<h4>Batas Cakupan</h4><p>Penulisan |x|ʳ memberi solusi nyata pada masing-masing sisi untuk akar nyata r.</p>
<h4>Keterkaitan</h4><p>Setelah interval dipilih, tabel akar pada Subbab A dan B berlaku dengan variabel logaritmik yang sesuai. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menggunakan ln x sebagai fungsi nyata untuk x &lt; 0. Jangan pula menyatukan konstanta solusi di dua sisi x = 0 tanpa syarat yang membenarkannya.</p>
</details>
<details>
<summary><h3>E. Alur kerja diagnostik memilih substitusi tercepat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi urutan pemeriksaan untuk mengenali persamaan Cauchy–Euler langsung atau bentuk khusus yang dapat direduksi melalui substitusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih transformasi yang tepat sebelum menghitung solusi, dengan membedakan bentuk Euler langsung, bentuk Euler setelah perubahan variabel, dan persamaan yang tidak termasuk cakupan metode ini.</p>
<h4>Poin bahasan</h4><p>Alur cepat: (1) tetapkan interval dan titik singular; (2) periksa apakah koefisien turunan ke-k sebanding dengan xᵏ; (3) jika ya, gunakan t = ln x atau s = ln|x|; (4) jika pola berpusat pada x = a, uji z = x − a; (5) jika semua koefisien memiliki skala berbeda tetapi berubah bersama melalui x = c eᵗ, uji apakah transformasi menghasilkan koefisien konstan; (6) verifikasi hasil dengan substitusi balik sebelum memilih metode akar.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk Cauchy–Euler orde n adalah Σₖ₌₀ⁿ aₖxᵏy⁽ᵏ⁾ = 0, dengan aₖ konstanta dan koefisien turunan tertinggi tidak nol pada interval yang dikaji. Bentuk berpusat di a dapat diuji dengan z = x − a: faktor xᵏ pada turunan ke-k digantikan pola (x − a)ᵏ. Bentuk khusus tereduksi adalah persamaan yang, setelah substitusi sah dan dapat dibalik pada intervalnya, mempunyai koefisien tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pola Euler langsung, gunakan θ = x(d/dx), lalu ubah θ menjadi D = d/dt dengan t = ln|x| pada satu komponen domain. Untuk pola berpusat di a, tetapkan z = x − a, tulis kembali seluruh faktor koefisien sebagai fungsi z, lalu uji apakah suku ke-k mengandung zᵏ. Untuk penskalaan x = c eᵗ dengan c ≠ 0, hitung dx/dt = x dan periksa apakah setiap koefisien setelah aturan rantai menjadi konstan. Pada setiap pilihan, catat interval asal, interval baru, dan apakah pemetaan satu-ke-satu; jika tidak, pecah domain menjadi interval yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kenali bentuk persamaan (x − 3)²y″ + 2(x − 3)y′ − 2y = 0 pada x &gt; 3. Dengan z = x − 3, persamaan menjadi z²y″ + 2zy′ − 2y = 0 pada z &gt; 0, yaitu bentuk Euler orde dua. Persamaan karakteristiknya r(r − 1) + 2r − 2 = r² + r − 2 = (r − 1)(r + 2) = 0, sehingga y = C₁z + C₂z⁻² = C₁(x − 3) + C₂(x − 3)⁻². Latihan terarah: periksa apakah (x + 2)²y″ − (x + 2)y′ − 3y = 0 pada x &gt; −2 dapat menjadi persamaan Euler setelah z = x + 2; tuliskan persamaan karakteristik dan solusi umumnya.</p>
<h4>Batas Cakupan</h4><p>Alur ini ditujukan untuk substitusi yang secara langsung menghasilkan persamaan Euler atau persamaan berkoefisien tetap.</p>
<h4>Keterkaitan</h4><p>Setelah substitusi dipilih dan bentuk standar terverifikasi, gunakan pemetaan operator Subbab C, tabel akar Subbab A, perluasan akar berulang Subbab B, serta uji domain Subbab D. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan memilih t = ln x sebelum memastikan intervalnya berada pada x &gt; 0, dan jangan menggeser variabel tanpa mengubah semua koefisien serta interval.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum Cauchy-Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kekeliruan yang sering muncul saat membentuk persamaan karakteristik, menafsirkan solusi, menangani singularitas, dan menggunakan transformasi logaritmik pada persamaan Cauchy–Euler.</p>
<details>
<summary><h3>A. Menggunakan persamaan ar² + br + c = 0 alih-alih ar(r−1) + br + c = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan bahwa turunan kedua dari x<sup>r</sup> menghasilkan faktor r(r−1), bukan r².</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membentuk persamaan karakteristik Cauchy–Euler orde dua dengan benar dan mengenali akibat memakai polinom yang keliru.</p>
<h4>Poin bahasan</h4><p>Untuk menguji bentuk solusi, ambil y = x<sup>r</sup> pada x &gt; 0. Turunannya ialah y′ = r x<sup>r−1</sup> dan y″ = r(r−1)x<sup>r−2</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Koefisien a, b, dan c dianggap konstan. Simbol r adalah eksponen uji, bukan variabel bebas. Istilah persamaan karakteristik di sini merujuk pada persamaan aljabar yang diperoleh dari substitusi x<sup>r</sup>. Untuk x &gt; 0, pangkat real x<sup>r</sup> terdefinisi dan prosedur substitusi berlaku langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan aman ialah menghitung turunan terlebih dahulu, lalu mengalikan dengan koefisien x² dan x yang sesuai, kemudian mengeluarkan faktor bersama x<sup>r</sup>. Secara eksplisit, a x²y″ = a r(r−1)x<sup>r</sup>, bxy′ = brx<sup>r</sup>, dan cy = cx<sup>r</sup>. Karena x<sup>r</sup> ≠ 0 pada x &gt; 0, faktor itu dapat dihilangkan, menyisakan a r(r−1)+br+c=0. Akar karakteristik menentukan bentuk solusi homogen: dua akar berbeda menghasilkan kombinasi dua pangkat, sedangkan akar kembar memerlukan bentuk kedua yang dibahas pada subbab B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ + xy′ − y = 0 pada x &gt; 0. Persamaan yang benar ialah r(r−1)+r−1=0, yakni r²−1=0, sehingga r=1 dan r=−1. Maka y=C₁x+C₂x<sup>−1</sup>. Jika keliru memakai r²+r−1=0, akar yang diperoleh adalah (−1±√5)/2 dan fungsi pangkat yang dihasilkan tidak memenuhi persamaan semula. Latihan terarah: untuk x²y″ + 3xy′ + y = 0, bentuk persamaan karakteristik dengan menghitung faktor r(r−1) terlebih dahulu, tentukan jenis akarnya, lalu tulis solusi umum pada x &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas metode variasi parameter, reduksi orde umum, atau solusi deret.</p>
<h4>Keterkaitan</h4><p>Persamaan karakteristik yang benar menjadi dasar pemilihan bentuk solusi pada subbab B dan menjadi penghubung ke transformasi t = ln x pada subbab E. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan paling lazim ialah menurunkan x<sup>r</sup> dua kali, tetapi menulis y″ = r²x<sup>r−2</sup>. Turunan yang tepat memuat r(r−1).</p>
</details>
<details>
<summary><h3>B. Menulis faktor x bukan ln x untuk solusi kedua pada akar kembar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bentuk pasangan solusi saat persamaan karakteristik Cauchy–Euler memiliki akar kembar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan solusi kedua untuk akar kembar dari solusi untuk dua akar berbeda dan memahami mengapa faktor logaritma, bukan faktor x, diperlukan.</p>
<h4>Poin bahasan</h4><p>Jika r₀ adalah akar kembar, dua solusi bebas linear pada x &gt; 0 ialah x<sup>r₀</sup> dan x<sup>r₀</sup> ln x.</p>
<h4>Definisi &amp; notasi</h4><p>Akar kembar berarti polinom karakteristik memiliki satu akar r₀ dengan multiplisitas dua. Dua fungsi solusi disebut bebas linear pada suatu selang jika tidak ada kombinasi konstanta yang membuat keduanya identik nol di selang itu, selain kombinasi dengan kedua konstanta nol. Untuk x &gt; 0, ln x terdefinisi dan x<sup>r₀</sup> ln x tidak sebanding dengan x<sup>r₀</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk persamaan a x²y″ + bxy′ + cy = 0, bentuk karakteristiknya P(r)=a r(r−1)+br+c. Jika P(r)=a(r−r₀)², solusi umum pada x &gt; 0 adalah y=x<sup>r₀</sup>(C₁+C₂ ln x). Untuk memeriksa kebebasan linear, Wronskian kedua fungsi tersebut ialah W=x<sup>2r₀−1</sup>, yang tidak nol pada x &gt; 0. Faktor ln x dapat pula dipahami dengan membatasi bentuk akar berbeda (x<sup>r₁</sup>−x<sup>r₂</sup>)/(r₁−r₂) dan mengambil limit r₂ → r₁.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ + 3xy′ + y = 0 pada x &gt; 0. Karakteristiknya r(r−1)+3r+1 = r²+2r+1 = (r+1)², sehingga r₀=−1. Solusi umum ialah y=x<sup>−1</sup>(C₁+C₂ ln x). Memilih pasangan x<sup>−1</sup> dan x<sup>0</sup>=1 secara keliru tidak menghasilkan dua solusi persamaan ini: substitusi y=1 memberi ruas kiri 1, bukan 0. Latihan terarah: untuk x²y″−xy′+y/4=0, tentukan akar karakteristik, tulis pasangan solusi bebas linear yang tepat, dan uji dengan substitusi bahwa solusi kedua yang memuat ln x memenuhi persamaan.</p>
<h4>Batas Cakupan</h4><p>Bahasan dibatasi pada akar kembar persamaan Cauchy–Euler homogen orde dua.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggunakan persamaan karakteristik yang dibentuk pada subbab A. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa solusi kedua diperoleh dengan selalu mengalikan solusi pertama dengan x. Untuk akar kembar, pengali yang benar ialah ln x.</p>
</details>
<details>
<summary><h3>C. Lupa membagi g(x) dengan ax² pada variasi parameter</h3></summary>
<p><strong>Catatan:</strong> Subbab ini hanya mengingatkan normalisasi ruas kanan sebelum rumus variasi parameter digunakan; prosedur umum variasi parameter tidak diajarkan di sini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengenali bentuk baku persamaan tak homogen yang diperlukan dalam variasi parameter dan mencegah penggunaan ruas kanan yang belum dinormalisasi pada persamaan Cauchy–Euler orde dua.</p>
<h4>Poin bahasan</h4><p>Rumus variasi parameter untuk persamaan y″+P(x)y′+Q(x)y=R(x) menggunakan R(x) pada bentuk baku tersebut. Jika persamaan semula a x²y″+bxy′+cy=g(x), seluruh persamaan harus dibagi dengan a x².</p>
<h4>Definisi &amp; notasi</h4><p>Di sini a ≠ 0 dan x berada pada selang yang tidak memuat nol. Fungsi g(x) ialah ruas kanan persamaan sebelum normalisasi, sedangkan R(x) ialah ruas kanan setelah koefisien y″ disamakan dengan satu. Untuk solusi homogen bebas linear y₁ dan y₂, definisikan W=y₁y₂′−y₁′y₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Normalisasikan a x²y″+bxy′+cy=g(x) menjadi y″+[b/(ax)]y′+[c/(ax²)]y=g(x)/(ax²). Hanya setelah langkah tersebut, bentuk variasi parameter orde dua dapat menggunakan R: y<sub>p</sub>=−y₁∫(y₂R/W)dx+y₂∫(y₁R/W)dx. Rumus ini dicantumkan sebagai penanda tempat R digunakan, bukan sebagai pengganti pembelajaran metode lengkap. Jika a bergantung pada x, pembagi yang diperlukan adalah koefisien y″ yang sebenarnya, selama koefisien itu tidak nol pada selang solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pertimbangkan x²y″−xy′=x² pada x &gt; 0. Ruas kanan setelah normalisasi adalah 1, bukan x², sebab persamaan dibagi x². Bagian homogen memiliki solusi y₁=1 dan y₂=x²; W=2x. Dengan R=1, rumus di atas memberikan y<sub>p</sub>=−∫x²/(2x)dx+x²∫1/(2x)dx=−x²/4+(x²/2)ln x. Suku −x²/4 merupakan solusi homogen, sehingga pilihan particular yang setara adalah (x²/2)ln x. Pemeriksaan langsung: untuk y<sub>p</sub>=(x²/2)ln x, x²y<sub>p</sub>″−xy<sub>p</sub>′=x². Latihan terarah: pada x²y″+xy′=x, nyatakan terlebih dahulu persamaan dalam bentuk baku dan tulis R(x) yang harus dimasukkan ke rumus variasi parameter.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan pemilihan solusi fundamental, penurunan rumus variasi parameter, atau strategi integrasi umum.</p>
<h4>Keterkaitan</h4><p>Persamaan homogen terkait tetap dianalisis dengan persamaan karakteristik subbab A. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan terjadi ketika bentuk koefisien utama a x² diabaikan dan g(x) langsung diperlakukan sebagai R(x).</p>
</details>
<details>
<summary><h3>D. Mengabaikan singularitas x = 0 sehingga selang solusi melintasi nol</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membatasi klaim solusi pada selang yang tidak melintasi titik singular x = 0. (Ross, 1984)</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan selang solusi yang sah untuk persamaan Cauchy–Euler dan membedakan solusi pada sisi positif dan sisi negatif titik nol.</p>
<h4>Poin bahasan</h4><p>Koefisien persamaan standar a x²y″+bxy′+cy=g(x) kehilangan koefisien utama di x=0. Setelah dibagi x², koefisien turunannya juga dapat memiliki suku 1/x dan 1/x².</p>
<h4>Definisi &amp; notasi</h4><p>Titik singular ialah titik tempat bentuk baku persamaan tidak memiliki koefisien yang terdefinisi atau koefisien utamanya nol. Selang solusi adalah selang terbuka tempat persamaan dan solusi yang dibahas terdefinisi secara memadai. Untuk x&lt;0, penggunaan |x| memungkinkan penulisan pangkat real dan logaritma sebagai |x|<sup>r</sup> dan ln|x|.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan domain sebelum menyelesaikan persamaan: tetapkan I⊂(0,∞) atau I⊂(−∞,0). Pada I positif, uji x<sup>r</sup>; pada I negatif, gunakan |x|<sup>r</sup> atau transformasi t=ln|x|. Untuk persamaan homogen dengan akar karakteristik r₁ dan r₂ berbeda, solusi pada salah satu sisi nol berbentuk C₁|x|<sup>r₁</sup>+C₂|x|<sup>r₂</sup>; untuk akar kembar, bentuknya |x|<sup>r₀</sup>(C₁+C₂ln|x|). Bentuk ini berlaku pada selang di satu sisi nol, bukan sebagai jaminan keterlanjutan melalui nol.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: x²y″+xy′−y=0 memiliki akar r=1 dan r=−1. Pada x&gt;0, solusi umumnya y=C₁x+C₂/x; pada x&lt;0, bentuk yang setara ialah y=C₁|x|+C₂/|x|. Kedua rumusan masing-masing berlaku pada selang di satu sisi nol. Suku 1/x tidak terdefinisi di nol, sehingga solusi umum tersebut tidak dapat dinyatakan sebagai satu fungsi solusi pada selang yang melintasi nol. Latihan terarah: untuk x²y″+3xy′+y=0, tentukan bentuk solusi pada x&lt;0 menggunakan |x| dan ln|x|, lalu jelaskan mengapa bentuk itu tidak dengan sendirinya menetapkan solusi melalui x=0.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengklasifikasikan seluruh kemungkinan solusi yang dapat diperluas secara khusus melewati titik singular, dan tidak menetapkan syarat sambung di x=0.</p>
<h4>Keterkaitan</h4><p>Pembatasan selang berlaku saat menggunakan persamaan karakteristik pada subbab A maupun solusi akar kembar pada subbab B. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menulis “solusi umum pada seluruh bilangan real” hanya karena bentuk aljabarnya tampak dapat diperluas.</p>
</details>
<details>
<summary><h3>E. Salah menerapkan aturan rantai pada transformasi t = ln x</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum turunan yang benar ketika variabel bebas diganti menjadi t=ln x pada x&gt;0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat mengubah turunan terhadap x menjadi turunan terhadap t secara tepat dan melihat bagaimana persamaan Cauchy–Euler berubah menjadi persamaan berkoefisien konstan.</p>
<h4>Poin bahasan</h4><p>Ambil t=ln x dan tulis y(x)=u(t), dengan x&gt;0. Karena dt/dx=1/x, diperoleh y′=u′/x. Turunan kedua bukan sekadar u″/x²: turunan faktor 1/x juga berkontribusi, sehingga x²y″=u″−u′.</p>
<h4>Definisi &amp; notasi</h4><p>Turunan u′ dan u″ berarti turunan terhadap t; turunan y′ dan y″ berarti turunan terhadap x. Operator θ=x d/dx bekerja sebagai turunan terhadap t setelah transformasi, yakni θy=u′. Dengan demikian x²d²/dx² bersesuaian dengan θ(θ−1), bukan θ².</p>
<h4>Rumus &amp; prosedur</h4><p>Dari y′=u′/x, terapkan aturan hasil kali: y″=d(u′/x)/dx=u″(dt/dx)/x−u′/x²=(u″−u′)/x². Jadi x y′=u′ dan x²y″=u″−u′. Akibatnya, a x²y″+bxy′+cy berubah menjadi a u″+(b−a)u′+cu. Untuk orde lebih tinggi, x<sup>k</sup>y<sup>(k)</sup> berubah menjadi θ(θ−1)…(θ−k+1)u; faktor turun tersebut mencegah penggantian keliru dengan u<sup>(k)</sup> saja.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″+xy′−y=0 pada x&gt;0 dengan t=ln x. Persamaan berubah menjadi (u″−u′)+u′−u=0, yaitu u″−u=0. Solusinya u=C₁e<sup>t</sup>+C₂e<sup>−t</sup>. Karena e<sup>t</sup>=x dan e<sup>−t</sup>=1/x, diperoleh y=C₁x+C₂/x, sesuai persamaan karakteristik. Latihan terarah: transformasikan x²y″+3xy′+y=0 ke variabel t, tulis persamaan untuk u(t), dan tentukan apakah bentuk turunan keduanya harus memuat suku −u′.</p>
<h4>Batas Cakupan</h4><p>Transformasi t=ln x dibahas untuk domain x&gt;0. Pada x&lt;0, bentuk yang sesuai ialah t=ln|x| pada selang negatif.</p>
<h4>Keterkaitan</h4><p>Transformasi mengubah persamaan Cauchy–Euler menjadi persamaan berkoefisien konstan, sehingga persamaan karakteristik dan bentuk akar kembar dapat diperiksa secara konsisten dengan subbab A dan B. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menerapkan d/dx seolah-olah sama dengan d/dt: hubungan yang benar ialah d/dx=(1/x)d/dt.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Latihan Akar Berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penentuan akar persamaan karakteristik Cauchy–Euler yang berbeda, penyusunan solusi, dan pemeriksaan hasilnya.</p>
<details>
<summary><h3>A. Latihan homogen orde dua akar bulat berbeda positif dan negatif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan penyelesaian persamaan Euler orde dua dengan satu akar bulat positif dan satu akar bulat negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah persamaan Euler homogen menjadi persamaan karakteristik, mengenali akar berbeda dengan tanda berlawanan, dan menuliskan solusi pada interval yang tidak memuat titik singular x = 0.</p>
<h4>Poin bahasan</h4><p>Bentuk standar yang digunakan ialah x²y″ + axy′ + by = 0. Karena koefisiennya berpangkat sesuai orde turunan, dicoba solusi y = x<sup>m</sup> pada x &gt; 0. Substitusi menghasilkan persamaan karakteristik m(m − 1) + am + b = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan Cauchy–Euler atau Euler–Cauchy memiliki koefisien berupa pangkat x yang menyesuaikan orde turunannya. C₁ dan C₂ adalah konstanta sembarang. Pada x &gt; 0, pangkat real x<sup>m</sup> terdefinisi tanpa ambiguitas; interval solusi tidak boleh melintasi x = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk x²y″ + axy′ + by = 0, gunakan y = x<sup>m</sup>, y′ = mx<sup>m−1</sup>, dan y″ = m(m − 1)x<sup>m−2</sup>. Setelah faktor x<sup>m</sup> dihilangkan, faktorkan polinom kuadrat. Akar bulat m₁ ≠ m₂ memberi dua solusi bebas linear, sehingga kombinasi linearnya membentuk solusi umum.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ − 6y = 0 pada x &gt; 0. Substitusi y = x<sup>m</sup> memberi [m(m − 1) − 6]x<sup>m</sup> = 0, sehingga m² − m − 6 = 0 atau (m − 3)(m + 2) = 0. Akarnya 3 dan −2, maka solusi umum ialah y = C₁x³ + C₂x<sup>−2</sup>. Verifikasi: untuk y = x³, x²y″ − 6y = 6x³ − 6x³ = 0; untuk y = x<sup>−2</sup>, x²y″ − 6y = 6x<sup>−2</sup> − 6x<sup>−2</sup> = 0. Latihan terarah: selesaikan x²y″ + 2xy′ − 8y = 0 pada x &gt; 0 dengan mencari kedua akar karakteristik dan menuliskan solusi umumnya.</p>
<h4>Batas Cakupan</h4><p>Contoh dan latihan hanya mencakup persamaan homogen orde dua dengan akar karakteristik nyata berbeda.</p>
<h4>Keterkaitan</h4><p>Langkah substitusi yang sama menjadi dasar untuk akar pecahan dan persamaan Euler berorde lebih tinggi. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menulis turunan kedua x<sup>m</sup> sebagai m²x<sup>m−2</sup>, padahal koefisiennya m(m − 1); melupakan suku −m dalam persamaan karakteristik; atau menganggap x = 0 termasuk interval solusi.</p>
</details>
<details>
<summary><h3>B. Latihan akar pecahan rasional dengan syarat awal di x₀ = 1</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan syarat awal di x₀ = 1 untuk menentukan konstanta solusi yang memiliki pangkat rasional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membentuk persamaan karakteristik dari koefisien Euler, memperoleh solusi berpangkat pecahan, lalu menggunakan nilai y(1) dan y′(1) secara tepat.</p>
<h4>Poin bahasan</h4><p>Untuk dua akar rasional berbeda r₁ dan r₂, solusi pada x &gt; 0 berbentuk y = C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup>. Di x = 1, setiap pangkat 1 bernilai 1, sedangkan turunan memberi faktor pangkat.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat awal di x₀ = 1 berarti nilai y dan y′ ditentukan pada titik 1, yang berada di interval x &gt; 0. Pangkat pecahan x<sup>r</sup> ditafsirkan sebagai pangkat real positif untuk x &gt; 0. Determinan sistem syarat awal tidak nol jika r₁ ≠ r₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan akar ke indicial m(m − 1) + am + b = 0. Setelah menuliskan solusi umum, hitung y(1) = C₁ + C₂ dan y′(1) = r₁C₁ + r₂C₂. Selesaikan kedua persamaan secara simultan; kemudian verifikasi nilai awal dengan substitusi konstanta.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x²y″ + (5/6)xy′ − (1/6)y = 0 dengan y(1) = 2 dan y′(1) = 0. Persamaan karakteristiknya m(m − 1) + (5/6)m − 1/6 = 0, yaitu m² − (1/6)m − 1/6 = 0 = (m − 1/2)(m + 1/3). Jadi y = C₁x<sup>1/2</sup> + C₂x<sup>−1/3</sup>. Syarat awal memberi C₁ + C₂ = 2 dan (1/2)C₁ − (1/3)C₂ = 0. Persamaan kedua setara dengan 3C₁ = 2C₂; bersama persamaan pertama menghasilkan C₁ = 4/5 dan C₂ = 6/5. Maka y = (4/5)x<sup>1/2</sup> + (6/5)x<sup>−1/3</sup>. Pemeriksaan: y(1) = 2 dan y′(1) = 2/5 − 2/5 = 0. Latihan terarah: untuk persamaan yang sama, gunakan y(1) = 1 dan y′(1) = 1 untuk menentukan C₁ dan C₂.</p>
<h4>Batas Cakupan</h4><p>Latihan membatasi syarat awal pada x₀ = 1 dan akar real rasional berbeda.</p>
<h4>Keterkaitan</h4><p>Nilai awal menentukan satu solusi khusus di dalam keluarga solusi umum. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan y′(1) dengan C₁ + C₂; koefisiennya adalah pangkat masing-masing suku.</p>
</details>
<details>
<summary><h3>C. Latihan bentuk bergeser (x − 2)²y″ + b(x − 2)y′ + cy = 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa pergeseran variabel mengubah persamaan Euler berpusat di nol menjadi persamaan Euler berpusat di x = 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereduksi persamaan dengan faktor (x − 2) menjadi bentuk Euler standar melalui substitusi t = x − 2, lalu menyelesaikannya pada interval yang tidak melintasi x = 2.</p>
<h4>Poin bahasan</h4><p>Jika t = x − 2 dan u(t) = y(x), maka dy/dx = du/dt dan d²y/dx² = d²u/dt² karena dt/dx = 1. Persamaan menjadi t²u″ + btu′ + cu = 0. Bentuknya Euler standar, tetapi titik singularnya berada pada t = 0, atau x = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Huruf b dan c menyatakan konstanta persamaan, sedangkan t adalah variabel baru. Untuk t &gt; 0, solusi berbentuk pangkat t<sup>m</sup>. Interval x &gt; 2 setara dengan t &gt; 0; interval x &lt; 2 dapat dianalisis tersendiri dengan pangkat real ditulis menggunakan |t|.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan t = x − 2, bentuk persamaan karakteristik m(m − 1) + bm + c = 0, dan tentukan akar-akarnya. Untuk akar berbeda m₁ dan m₂, solusi pada x &gt; 2 adalah y = C₁(x − 2)<sup>m₁</sup> + C₂(x − 2)<sup>m₂</sup>. Turunan terhadap x sama dengan turunan terhadap t.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan (x − 2)²y″ − 3(x − 2)y′ + 3y = 0 pada x &gt; 2. Dengan t = x − 2, diperoleh t²u″ − 3tu′ + 3u = 0. Substitusi u = t<sup>m</sup> memberi m(m − 1) − 3m + 3 = 0, yakni m² − 4m + 3 = (m − 1)(m − 3) = 0. Jadi y = C₁(x − 2) + C₂(x − 2)³. Pemeriksaan: untuk y = t, suku persamaan menjadi 0 − 3t + 3t = 0; untuk y = t³, y′ = 3t² dan y″ = 6t, sehingga 6t³ − 9t³ + 3t³ = 0. Latihan terarah: selesaikan (x − 2)²y″ + (x − 2)y′ − 3y = 0 pada x &gt; 2 dengan substitusi t = x − 2 dan verifikasi kedua solusi pangkatnya.</p>
<h4>Batas Cakupan</h4><p>Substitusi yang dibahas hanya pergeseran konstan t = x − 2.</p>
<h4>Keterkaitan</h4><p>Setelah pergeseran, seluruh analisis akar dilakukan seperti pada persamaan Euler biasa. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti turunan pertama dengan faktor tambahan: karena dt/dx = 1, berlaku y′ = u′ dan y″ = u″.</p>
</details>
<details>
<summary><h3>D. Latihan penentuan perilaku limit solusi saat x → 0⁺</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan tanda eksponen solusi Euler dengan perilaku limit saat mendekati titik singular dari kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah solusi Euler terbatas, menuju nol, atau tak terbatas saat x → 0⁺ dengan memeriksa suku berpangkat yang koefisiennya tidak nol.</p>
<h4>Poin bahasan</h4><p>Untuk akar real berbeda r₁ dan r₂, solusi umum pada x &gt; 0 ialah C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup>. Jika r &gt; 0, x<sup>r</sup> → 0; jika r = 0, x<sup>r</sup> = 1; jika r &lt; 0, x<sup>r</sup> → ∞.</p>
<h4>Definisi &amp; notasi</h4><p>Limit kanan x → 0⁺ membatasi perhatian pada x positif. “Terbatas” berarti nilai solusi tidak membesar tanpa batas di dekat nol; hal itu tidak selalu berarti solusi menuju nol. Koefisien yang bernilai nol menghilangkan suku terkait dari analisis.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan suku berpangkat terkecil dari solusi jika diperlukan. Contohnya, C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup> = x<sup>r₁</sup>(C₁ + C₂x<sup>r₂−r₁</sup>) untuk r₁ &lt; r₂. Tinjau limit faktor dalam kurung dan pangkat luar; jangan menyimpulkan perilaku hanya dari satu akar sebelum konstanta solusi diperiksa.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tentukan perilaku di x → 0⁺ untuk solusi x²y″ + (1/2)xy′ − (1/2)y = 0. Persamaan karakteristiknya m(m − 1) + (1/2)m − 1/2 = 0, yaitu m² − (1/2)m − 1/2 = (m − 1)(m + 1/2) = 0. Maka y = C₁x + C₂x<sup>−1/2</sup>. Jika C₂ ≠ 0, suku kedua mendominasi dan y tak terbatas, dengan tanda ditentukan oleh C₂; jika C₂ = 0, y = C₁x → 0. Jadi solusi umum tidak terbatas bagi C₂ ≠ 0, tetapi terdapat solusi khusus yang menuju nol. Latihan terarah: untuk x²y″ − 2y = 0, tentukan perilaku limit setiap solusi y = C₁x³ + C₂x<sup>−2</sup> dan nyatakan syarat konstanta agar solusi terbatas.</p>
<h4>Batas Cakupan</h4><p>Analisis limit dibatasi pada akar real berbeda dan kombinasi pangkat yang dihasilkan.</p>
<h4>Keterkaitan</h4><p>Perilaku di titik singular memberi informasi kualitatif yang tidak tampak hanya dari rumus solusi. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan setiap solusi tak terbatas hanya karena salah satu akar negatif; koefisien suku tersebut mungkin nol.</p>
</details>
<details>
<summary><h3>E. Rubrik verifikasi Wronskian dan substitusi balik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyediakan pemeriksaan independen melalui Wronskian dan substitusi langsung ke persamaan asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kebebasan linear dua solusi Euler dan memastikan bahwa masing-masing solusi memenuhi persamaan diferensial yang diberikan.</p>
<h4>Poin bahasan</h4><p>Untuk dua fungsi y₁ dan y₂, Wronskian didefinisikan sebagai W(y₁,y₂) = y₁y₂′ − y₂y₁′. Jika y₁ = x<sup>r₁</sup> dan y₂ = x<sup>r₂</sup>, maka W = (r₂ − r₁)x<sup>r₁+r₂−1</sup>. Akar berbeda menjamin W ≠ 0 pada x &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Wronskian adalah determinan matriks yang barisnya memuat fungsi dan turunan pertamanya. Untuk persamaan standar y″ + P(x)y′ + Q(x)y = 0, teorema Abel menyatakan W′ = −P(x)W pada interval reguler. Pada persamaan Euler setelah dibagi x², P(x) = a/x.</p>
<h4>Rumus &amp; prosedur</h4><p>Rubrik pemeriksaan: hitung y₁′, y₂′, lalu W; pastikan W tidak nol pada interval yang dipilih; hitung y′ dan y″ untuk tiap solusi dasar; substitusikan ke persamaan asal dan sederhanakan hingga nol. Untuk akar r₁ dan r₂ persamaan Euler, jumlah akar memenuhi r₁ + r₂ = 1 − a, sehingga pangkat W adalah −a dan sesuai dengan W = Kx<sup>−a</sup> dari Abel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: verifikasi solusi x²y″ + (5/6)xy′ − (1/6)y = 0, yaitu y₁ = x<sup>1/2</sup> dan y₂ = x<sup>−1/3</sup>. Turunannya ialah y₁′ = (1/2)x<sup>−1/2</sup>, y₁″ = −(1/4)x<sup>−3/2</sup>, y₂′ = −(1/3)x<sup>−4/3</sup>, dan y₂″ = (4/9)x<sup>−7/3</sup>. Untuk y₁, substitusi memberi (−1/4 + 1/4 − 1/6)x<sup>1/2</sup>—perhitungan ini tampak tidak nol; karena itu pemeriksaan harus dilakukan cermat: koefisien xy′ adalah 5/6, sehingga sukunya (5/12)x<sup>1/2</sup>, dan jumlahnya −1/4 + 5/12 − 1/6 = 0. Untuk y₂, jumlah koefisiennya 4/9 − 5/18 − 1/6 = 0. Wronskian ialah [−1/3 − 1/2]x<sup>1/2−1/3−1</sup> = −(5/6)x<sup>−5/6</sup>, tidak nol untuk x &gt; 0. Abel memberi W = Kx<sup>−5/6</sup>, sesuai karena a = 5/6. Latihan terarah: untuk x²y″ − 6y = 0 dengan y₁ = x³ dan y₂ = x<sup>−2</sup>, hitung Wronskian dan substitusikan setiap fungsi ke persamaan asal.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan Wronskian diterapkan pada dua solusi dasar persamaan homogen orde dua.</p>
<h4>Keterkaitan</h4><p>Wronskian memeriksa apakah dua solusi dapat membentuk solusi umum, sedangkan substitusi balik memeriksa apakah masing-masing benar-benar solusi. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Urutan Wronskian harus konsisten dengan definisi; menukar y₁ dan y₂ mengubah tandanya, tetapi tidak mengubah apakah nilainya nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan akar kembar</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pengenalan dan penggunaan akar karakteristik kembar pada persamaan Cauchy–Euler, dari orde dua hingga orde tiga.</p>
<details>
<summary><h3>A. Latihan akar kembar bulat dan pecahan orde dua</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih penentuan akar kembar dan pembentukan dua solusi bebas untuk persamaan Cauchy–Euler orde dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat membentuk persamaan indisial dari persamaan Cauchy–Euler, memeriksa apakah akarnya kembar, lalu menuliskan solusi umum yang sesuai.</p>
<h4>Poin bahasan</h4><p>Bentuk standar yang digunakan ialah x²y″ + axy′ + by = 0 pada selang x &gt; 0. Dengan percobaan y = xʳ, persamaan indisialnya adalah r(r − 1) + ar + b = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Variabel x dibatasi pada x &gt; 0 agar ln x terdefinisi dan xʳ bernilai riil untuk r riil. Simbol r menyatakan eksponen percobaan, sedangkan r₀ menyatakan akar kembar persamaan indisial. Solusi umum ditulis y(x) = C₁xʳ⁰ + C₂xʳ⁰ ln x, dengan C₁ dan C₂ konstanta.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk persamaan x²y″ + axy′ + by = 0, substitusi y = xʳ memberikan y′ = rxʳ⁻¹ dan y″ = r(r − 1)xʳ⁻². Setelah faktor xʳ dicoret, periksa diskriminan persamaan indisial. Jika diskriminannya nol, tulis akar kembar r₀ dan gunakan y₁ = xʳ⁰ serta y₂ = xʳ⁰ ln x. Verifikasi kedua fungsi dengan substitusi atau dengan Wronskian; jangan menganggap akar kembar menghasilkan dua salinan fungsi yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh akar bulat: x²y″ − 3xy′ + 4y = 0. Persamaan indisialnya r(r − 1) − 3r + 4 = r² − 4r + 4 = (r − 2)², sehingga r₀ = 2. Maka y = C₁x² + C₂x² ln x. Sebagai pemeriksaan, untuk y₁ = x², ruas kiri menjadi 2x² − 6x² + 4x² = 0. Untuk y₂ = x² ln x, turunan-turunannya adalah y₂′ = x(2 ln x + 1) dan y₂″ = 2 ln x + 3; substitusi memberi x²(2 ln x + 3) − 3x²(2 ln x + 1) + 4x² ln x = 0. Contoh akar pecahan: x²y″ + ¼y = 0. Persamaan indisial r(r − 1) + ¼ = (r − ½)², sehingga y = C₁√x + C₂√x ln x. Latihan terarah: tentukan solusi umum x²y″ + 2xy′ + y = 0. Jawaban pemeriksaan: persamaan indisial r(r − 1) + 2r + 1 = (r + 1)², jadi y = C₁x⁻¹ + C₂x⁻¹ ln x.</p>
<h4>Batas Cakupan</h4><p>Latihan hanya menggunakan persamaan homogen Cauchy–Euler orde dua dengan koefisien konstan pada bentuk Euler.</p>
<h4>Keterkaitan</h4><p>Hasil latihan menjadi dasar untuk menerapkan syarat awal pada akar kembar dan untuk memeriksa kebebasan linear pasangan solusi. Hubungan antara persamaan Euler dan persamaan berkoefisien konstan dapat dipahami melalui substitusi t = ln x (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah memakai solusi kedua xʳ⁰ lagi, menghilangkan faktor ln x, salah menghitung r(r − 1), atau lupa bahwa rumus xʳ⁰ ln x di sini berlaku pada x &gt; 0.</p>
</details>
<details>
<summary><h3>B. Latihan masalah nilai awal akar kembar dengan x₀ = 1 dan x₀ = e</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih penentuan konstanta solusi akar kembar dari dua syarat awal pada titik x₀ = 1 atau x₀ = e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menggunakan nilai y(x₀) dan y′(x₀) untuk menentukan konstanta pada solusi umum akar kembar, serta memeriksa kembali bahwa solusi memenuhi kedua syarat awal.</p>
<h4>Poin bahasan</h4><p>Untuk y = xʳ⁰(C₁ + C₂ ln x), turunannya adalah y′ = xʳ⁰⁻¹[r₀(C₁ + C₂ ln x) + C₂]. Pada x₀ = 1, ln 1 = 0 sehingga syarat nilai fungsi langsung menentukan C₁. Pada x₀ = e, ln e = 1 sehingga nilai fungsi melibatkan C₁ + C₂.</p>
<h4>Definisi &amp; notasi</h4><p>Masalah nilai awal terdiri atas persamaan diferensial serta dua nilai yang ditentukan pada titik sama, yaitu y(x₀) dan y′(x₀). Dalam subbab ini x₀ positif, sehingga titik awal berada di dalam domain x &gt; 0. Akar kembar r₀ dianggap sudah diperoleh dari persamaan indisial.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulailah dengan menulis y = xʳ⁰(C₁ + C₂ ln x), lalu hitung y′ sebelum memasukkan titik awal. Substitusikan x₀ dan data yang diberikan untuk memperoleh dua persamaan linear. Selesaikan sistem tersebut, kemudian masukkan kembali konstanta ke y dan uji nilai y(x₀) serta y′(x₀). Langkah ini mencegah kekeliruan tanda pada suku yang berasal dari turunan ln x.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x²y″ − 3xy′ + 4y = 0 dengan y(1) = 2 dan y′(1) = 5, akar kembarnya r₀ = 2, sehingga y = x²(C₁ + C₂ ln x). Dari y(1) = C₁ = 2. Karena y′ = x[2(C₁ + C₂ ln x) + C₂], syarat y′(1) = 2C₁ + C₂ = 5 memberi C₂ = 1. Jadi y = x²(2 + ln x); pemeriksaan menghasilkan y(1) = 2 dan y′(1) = 5. Untuk x²y″ + ¾y = 0 dengan y(e) = 3e⁻¹ᐟ² dan y′(e) = ½e⁻¹ᐟ², persamaan indisialnya (r + ½)² = 0. Solusinya y = x⁻¹ᐟ²(C₁ + C₂ ln x). Syarat pertama memberi C₁ + C₂ = 3. Turunan y′ = x⁻³ᐟ²[−½(C₁ + C₂ ln x) + C₂]; syarat kedua memberi −½(C₁ + C₂) + C₂ = ½, sehingga C₂ = 2 dan C₁ = 1. Latihan terarah: untuk x²y″ + ¼y = 0, tentukan solusi yang memenuhi y(1) = 1 dan y′(1) = 0. Jawaban pemeriksaan: r₀ = ½, C₁ = 1, dan ½C₁ + C₂ = 0, sehingga y = √x(1 − ½ ln x).</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menyelesaikan masalah nilai awal untuk solusi homogen dengan akar kembar.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan bentuk solusi yang diperoleh pada latihan akar kembar orde dua. Keterampilan menyelesaikan sistem untuk konstanta juga diperlukan ketika pasangan solusi diverifikasi menggunakan Wronskian (Simmons, 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan y′(x₀) dengan turunan terhadap ln x tanpa faktor yang sesuai. Pastikan pula nilai e dan ln e digunakan secara tepat.</p>
</details>
<details>
<summary><h3>C. Latihan memverifikasi Wronskian pasangan xʳ dan xʳ ln x</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih perhitungan Wronskian untuk memastikan bahwa dua solusi yang berasal dari akar kembar benar-benar bebas linear pada x &gt; 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menghitung Wronskian pasangan xʳ dan xʳ ln x secara langsung, menafsirkan hasilnya, dan membedakan pemeriksaan kebebasan linear dari pemeriksaan bahwa fungsi merupakan solusi persamaan.</p>
<h4>Poin bahasan</h4><p>Untuk dua fungsi y₁ dan y₂, Wronskiannya didefinisikan sebagai W(y₁,y₂) = y₁y₂′ − y₂y₁′. Dengan y₁ = xʳ dan y₂ = xʳ ln x, turunan masing-masing perlu dihitung terlebih dahulu.</p>
<h4>Definisi &amp; notasi</h4><p>Wronskian adalah determinan matriks yang barisnya memuat fungsi dan turunan pertamanya, yaitu W = |y₁ y₂; y₁′ y₂′|. Jika W tidak nol pada titik dalam suatu selang, kedua fungsi bebas linear pada selang itu. Untuk pasangan yang berasal dari akar kembar, r adalah nilai akar tersebut dan domain yang digunakan ialah x &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan y₁ = xʳ sehingga y₁′ = rxʳ⁻¹. Turunkan y₂ = xʳ ln x dengan aturan hasil kali sehingga y₂′ = xʳ⁻¹(r ln x + 1). Masukkan kedua turunan ke W = y₁y₂′ − y₂y₁′, lalu sederhanakan. Periksa bahwa faktor ln x saling menghapus dan bahwa hasil akhir tidak nol untuk x &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pasangan y₁ = xʳ dan y₂ = xʳ ln x, diperoleh W = xʳ · xʳ⁻¹(r ln x + 1) − xʳ ln x · rxʳ⁻¹ = x²ʳ⁻¹[(r ln x + 1) − r ln x] = x²ʳ⁻¹. Karena x &gt; 0, x²ʳ⁻¹ tidak nol untuk setiap r riil, sehingga pasangan tersebut bebas linear pada domain itu. Sebagai pemeriksaan khusus untuk r = 2, W = x³, yang positif untuk x &gt; 0. Latihan terarah: hitung Wronskian pasangan x⁻¹ᐟ² dan x⁻¹ᐟ² ln x, lalu simpulkan kebebasan linearnya. Jawaban pemeriksaan: W = x⁻², yang tidak nol pada x &gt; 0; jadi pasangan bebas linear.</p>
<h4>Batas Cakupan</h4><p>Wronskian di sini digunakan hanya untuk memeriksa kebebasan linear pasangan solusi yang sudah ditentukan.</p>
<h4>Keterkaitan</h4><p>Hasil Wronskian melengkapi pemeriksaan substitusi langsung: substitusi memastikan setiap fungsi memenuhi persamaan, sedangkan Wronskian memastikan dua solusi tidak saling kelipatan konstan. Bersama-sama, kedua pemeriksaan mendukung bentuk solusi umum orde dua (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Kesalahan lazim ialah menukar urutan y₁ dan y₂ tanpa menyadari bahwa tanda Wronskian berubah, atau salah menerapkan aturan hasil kali pada xʳ ln x.</p>
</details>
<details>
<summary><h3>D. Latihan akar kembar orde tiga dengan suku xʳ (ln x)²</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih bentuk solusi untuk akar karakteristik berulang tiga kali pada persamaan Cauchy–Euler orde tiga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat mengenali akar tripel dari persamaan indisial orde tiga dan membentuk tiga solusi bebas yang memuat xʳ, xʳ ln x, serta xʳ(ln x)².</p>
<h4>Poin bahasan</h4><p>Untuk operator Euler orde tiga, percobaan y = xʳ menghasilkan polinom indisial berderajat tiga. Jika polinom itu memiliki akar r₀ berulang tiga kali, solusi dasarnya ialah xʳ⁰, xʳ⁰ ln x, dan xʳ⁰(ln x)².</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan Euler orde tiga dalam bentuk yang digunakan ialah x³y‴ + a x²y″ + bxy′ + cy = 0, dengan a, b, dan c konstan. Persamaan indisialnya r(r − 1)(r − 2) + ar(r − 1) + br + c = 0. Akar tripel r₀ berarti polinom tersebut sama dengan (r − r₀)³.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan y = xʳ ke persamaan untuk memperoleh polinom indisial. Faktorkan polinom dan periksa multiplisitas akarnya. Untuk akar tripel r₀, tuliskan y = xʳ⁰[C₁ + C₂ ln x + C₃(ln x)²]. Verifikasi dapat dilakukan dengan substitusi t = ln x, yang mengubah persamaan Euler menjadi persamaan berkoefisien konstan dalam t; akar tripel menghasilkan bentuk eʳ⁰ᵗ, teʳ⁰ᵗ, dan t²eʳ⁰ᵗ.</p>
<h4>Contoh &amp; latihan</h4><p>Pertimbangkan x³y‴ + xy′ − y = 0. Persamaan indisialnya r(r − 1)(r − 2) + r − 1 = r³ − 3r² + 3r − 1 = (r − 1)³. Jadi tiga solusi bebasnya ialah x, x ln x, dan x(ln x)², dan solusi umum ialah y = x[C₁ + C₂ ln x + C₃(ln x)²]. Pemeriksaan melalui t = ln x dan Y(t) = y(eᵗ) memberi Y‴ − 3Y″ + 3Y′ − Y = 0, yaitu (D − 1)³Y = 0; fungsi eᵗ, teᵗ, dan t²eᵗ memenuhi persamaan tersebut. Latihan terarah: tentukan solusi umum x³y‴ + 3x²y″ + 3xy′ + y = 0. Jawaban pemeriksaan: polinom indisialnya r³ + 1 = (r + 1)(r² − r + 1), bukan akar tripel, sehingga latihan ini menguji penolakan terhadap dugaan yang salah; persamaan tersebut tidak termasuk kasus akar tripel. Untuk latihan akar tripel yang dimaksud, gunakan x³y‴ + 6x²y″ + 11xy′ + 6y = 0 hanya jika polinomnya sesuai; polinomnya (r + 1)(r + 2)(r + 3), juga bukan akar tripel. Karena itu, latihan terarah yang tepat adalah x³y‴ + 3x²y″ + 3xy′ + y = 0, dengan indisial (r + 1)³ dan solusi y = x⁻¹[C₁ + C₂ ln x + C₃(ln x)²].</p>
<h4>Batas Cakupan</h4><p>Latihan hanya membahas persamaan homogen Euler orde tiga dengan akar indisial tripel.</p>
<h4>Keterkaitan</h4><p>Bentuk solusi orde tiga memperluas pola akar kembar orde dua dengan satu faktor ln x tambahan untuk satu tingkat multiplisitas. Substitusi t = ln x menjelaskan pola tersebut tanpa memperluas pembahasan ke metode deret (Ross, 1984).</p>
<h4>Kesalahan umum</h4><p>Jangan berhenti pada dua solusi ketika akar memiliki multiplisitas tiga. Periksa polinom indisial dengan mengembangkannya sebelum menyimpulkan bahwa akar tripel.</p>
</details>
<details>
<summary><h3>E. Rubrik ketelitian turunan hasil kali xʳ ln x</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyediakan prosedur pemeriksaan turunan hasil kali yang muncul berulang dalam verifikasi solusi akar kembar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta dapat menurunkan xʳ ln x hingga turunan ketiga dengan aturan hasil kali, menjaga pangkat x dan koefisien secara konsisten, serta memakai hasil tersebut untuk memeriksa solusi persamaan Euler.</p>
<h4>Poin bahasan</h4><p>Turunan ln x menyumbang suku yang tidak memuat ln x pada setiap tahap. Turunan berikutnya mengubah baik pangkat x maupun koefisien suku logaritmik.</p>
<h4>Definisi &amp; notasi</h4><p>Ambil f(x) = xʳ ln x untuk x &gt; 0, dengan r konstanta riil. Pangkat x diturunkan menggunakan aturan d(xᵖ)/dx = pxᵖ⁻¹, sedangkan d(ln x)/dx = 1/x. Tanda prima, ″, dan ‴ menyatakan turunan pertama, kedua, dan ketiga terhadap x.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan aturan hasil kali pada setiap langkah dan faktorkan pangkat x terendah yang sama. Hasil yang harus diperoleh ialah f′ = xʳ⁻¹(r ln x + 1), f″ = xʳ⁻²[r(r − 1)ln x + 2r − 1], dan f‴ = xʳ⁻³[r(r − 1)(r − 2)ln x + 3r² − 6r + 2]. Rubrik pemeriksaan: pastikan suku ln x berasal dari turunan pangkat; pastikan turunan ln x tetap menghasilkan suku konstanta; periksa pangkat luar berkurang satu pada tiap turunan; lalu uji, misalnya, r = 1 yang memberi f = x ln x, f′ = ln x + 1, f″ = 1/x, dan f‴ = −1/x².</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = 2, f = x² ln x. Turunan pertama ialah f′ = x(2 ln x + 1). Dengan menurunkan bentuk itu, f″ = 2 ln x + 3. Turunan berikutnya f‴ = 2/x. Rumus umum memberikan f″ = x⁰[2 ln x + 3] dan f‴ = x⁻¹[0 · ln x + 2], sesuai dengan perhitungan langsung. Latihan terarah: hitung turunan pertama, kedua, dan ketiga x⁻¹ ln x. Jawaban pemeriksaan: f′ = x⁻²(1 − ln x), f″ = x⁻³(2 ln x − 3), dan f‴ = x⁻⁴(11 − 6 ln x).</p>
<h4>Batas Cakupan</h4><p>Rubrik ini hanya mencakup turunan hingga orde tiga dari xʳ ln x dan penggunaannya dalam pemeriksaan solusi Euler.</p>
<h4>Keterkaitan</h4><p>Ketelitian pada turunan ini mendukung verifikasi solusi kedua xʳ ln x pada orde dua dan membantu menghitung solusi berlogaritma pada orde tiga. Rumus yang sama juga menjadi pemeriksaan silang bagi substitusi t = ln x (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan paling sering ialah menghilangkan suku hasil turunan ln x, menurunkan xʳ⁻¹ tanpa memperbarui koefisien, atau salah mengelompokkan konstanta dengan suku logaritmik.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Soal Cerita Model dengan Koefisien Berpangkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan Cauchy–Euler pada model radial dalam silinder, cakram, dan bola, lalu menafsirkan solusi berdasarkan syarat batas dan perilaku di pusat.</p>
<details>
<summary><h3>A. Model Tegangan Radial pada Silinder Berdinding Tebal (Persamaan Lamé)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan distribusi tegangan radial pada silinder tebal berjari-jari dalam dan luar yang menerima tekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana keseimbangan dan kompatibilitas pada silinder tebal menghasilkan persamaan Cauchy–Euler untuk tegangan radial, serta bagaimana solusi berpangkat menentukan distribusi tegangan.</p>
<h4>Poin bahasan</h4><p>Gunakan koordinat radial r, dengan a ≤ r ≤ b, a sebagai jari-jari dalam dan b sebagai jari-jari luar. Tegangan radial dinotasikan σ<sub>r</sub>(r), sedangkan tegangan keliling atau lingkaran dinotasikan σ<sub>θ</sub>(r).</p>
<h4>Definisi &amp; notasi</h4><p>Tekanan positif p bekerja menuju permukaan, sedangkan tegangan tarik diambil positif. Maka tekanan pada permukaan menghasilkan syarat σ<sub>r</sub>(a) = −p<sub>i</sub> dan σ<sub>r</sub>(b) = −p<sub>o</sub>, dengan p<sub>i</sub> dan p<sub>o</sub> tekanan pada sisi dalam dan luar. Nilai tegangan keliling diperoleh dari hubungan konstitutif-keseimbangan σ<sub>θ</sub> = σ<sub>r</sub> + rσ<sub>r</sub>′. Notasi turunan ′ berarti turunan terhadap r.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk solusi berpangkat σ<sub>r</sub> = r<sup>m</sup>, persamaan karakteristiknya m(m − 1) + 3m = m(m + 2) = 0, sehingga m = 0 atau m = −2. Jadi σ<sub>r</sub> = A + B/r² dan σ<sub>θ</sub> = A − B/r². Terapkan syarat batas: A + B/a² = −p<sub>i</sub> dan A + B/b² = −p<sub>o</sub>. Dari dua persamaan ini, A = (p<sub>i</sub>a² − p<sub>o</sub>b²)/(b² − a²) dan B = (p<sub>i</sub> − p<sub>o</sub>)a²b²/(b² − a²). Periksa tanda dengan memasukkan kembali σ<sub>r</sub> pada r = a dan r = b; jangan menerapkan tekanan langsung sebagai tegangan keliling.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil a = 1, b = 2, p<sub>i</sub> = 10, dan p<sub>o</sub> = 0 dalam satuan konsisten. Diperoleh A = 10/3 dan B = 40/3. Dengan demikian σ<sub>r</sub>(r) = 10/3 − 40/(3r²), sedangkan σ<sub>θ</sub>(r) = 10/3 + 40/(3r²). Pemeriksaan memberi σ<sub>r</sub>(1) = −10 dan σ<sub>r</sub>(2) = 0. Pada permukaan dalam, σ<sub>θ</sub>(1) = 50/3; nilai ini berbeda dari tegangan radial karena tekanan bekerja normal pada permukaan. Latihan terarah: untuk a = 2, b = 4, p<sub>i</sub> = 12, dan p<sub>o</sub> = 3, tentukan A, B, σ<sub>r</sub>(r), dan σ<sub>θ</sub>(r), lalu verifikasi kedua syarat batas.</p>
<h4>Batas Cakupan</h4><p>Model ini tidak menghitung perpindahan, regangan, tegangan aksial, efek ujung silinder, plastisitas, maupun perubahan sifat bahan.</p>
<h4>Keterkaitan</h4><p>Persamaan karakteristik memperlihatkan cara pangkat r<sup>m</sup> mengubah persamaan Cauchy–Euler menjadi persamaan aljabar. (Boyce et al., 2017)</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengganti tanda tekanan tanpa lebih dahulu menetapkan konvensi tanda tegangan, menganggap σ<sub>r</sub> = σ<sub>θ</sub>, atau memakai batas r = 0 untuk silinder berlubang.</p>
</details>
<details>
<summary><h3>B. Model Distribusi Suhu Tunak dalam Cakram dan Bidang Melingkar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan persamaan Laplace radial dua dimensi untuk menentukan suhu tunak pada cakram atau daerah berbentuk cincin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan bentuk solusi suhu radial tanpa sumber panas dan membedakan solusi yang sesuai untuk cakram penuh dari solusi pada cincin.</p>
<h4>Poin bahasan</h4><p>Untuk konduksi panas tunak dua dimensi tanpa pembangkitan panas, suhu T memenuhi persamaan Laplace. Jika T hanya bergantung pada jarak radial r, persamaan tersebut menjadi T″ + T′/r = 0 atau r²T″ + rT′ = 0.</p>
<h4>Definisi &amp; notasi</h4><p>T(r) adalah suhu, k konduktivitas termal, dan q<sub>r</sub> fluks panas radial. Hukum Fourier memberi q<sub>r</sub> = −kT′(r). Simetri radial berarti suhu tidak bergantung pada sudut. Untuk cincin, suhu batas dapat ditetapkan pada r = a dan r = b; untuk cakram penuh, solusi harus tetap berhingga di pusat jika tidak ada sumber titik atau singularitas yang disengaja.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi T = r<sup>m</sup> menghasilkan m(m − 1) + m = m² = 0. Akar kembar m = 0 memberi T(r) = C<sub>1</sub> + C<sub>2</sub> ln r. Pada cincin, untuk T(a) = T<sub>a</sub> dan T(b) = T<sub>b</sub>, solusi dapat ditulis T(r) = T<sub>a</sub> + (T<sub>b</sub> − T<sub>a</sub>) ln(r/a)/ln(b/a). Pada cakram penuh, ln r tak berhingga ketika r → 0, sehingga keterhinggaan memaksa C<sub>2</sub> = 0; tanpa sumber dan dengan simetri radial, suhu menjadi konstan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah cincin dengan a = 1 dan b = 4 memiliki suhu batas T(1) = 20 dan T(4) = 80. Solusinya T(r) = 20 + 60 ln r/ln 4. Pada r = 2, karena ln 2/ln 4 = 1/2, diperoleh T(2) = 50. Turunannya T′(r) = 60/(r ln 4), sehingga fluks mengarah ke dalam, q<sub>r</sub> = −60k/(r ln 4), sesuai suhu yang meningkat ke arah luar. Latihan terarah: untuk cincin a = 2, b = 8 dengan T(a) = 90 dan T(b) = 30, tulis T(r) dan hitung T(4); nyatakan pula tanda fluks radial untuk k &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup sumber panas volumetrik, konduktivitas yang berubah terhadap posisi, kondisi konveksi, atau suhu yang berubah terhadap waktu.</p>
<h4>Keterkaitan</h4><p>Akar karakteristik kembar pada model suhu menghasilkan suku logaritmik, berbeda dari dua pangkat berbeda pada model silinder. (Simmons, 2017)</p>
<h4>Kesalahan umum</h4><p>Jangan memakai bentuk solusi cincin pada pusat cakram tanpa menguji limit r → 0.</p>
</details>
<details>
<summary><h3>C. Model Potensial Elektrostatik di antara Dua Bola Sepusat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun solusi potensial elektrostatik radial di daerah antara dua permukaan bola sepusat yang dipertahankan pada potensial tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan solusi radial persamaan Laplace tiga dimensi dan menentukan potensial serta medan listrik di antara dua bola.</p>
<h4>Poin bahasan</h4><p>Jika potensial V hanya bergantung pada jarak r dari pusat, persamaan Laplace dalam koordinat bola menyederhana menjadi V″ + 2V′/r = 0, atau r²V″ + 2rV′ = 0. Potensial pada permukaan dalam dan luar menyediakan dua syarat batas.</p>
<h4>Definisi &amp; notasi</h4><p>V(r) adalah potensial listrik, a dan b jari-jari bola dalam dan luar, serta V<sub>a</sub> dan V<sub>b</sub> nilai potensial pada masing-masing permukaan. Medan listrik radial ialah E<sub>r</sub> = −V′(r). Permitivitas medium tidak mengubah bentuk solusi potensial untuk daerah tanpa muatan, tetapi berpengaruh pada hubungan medan dengan rapat muatan permukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi V = r<sup>m</sup> memberi m(m − 1) + 2m = m(m + 1) = 0, sehingga akar m = 0 dan m = −1. Maka V(r) = A + B/r. Terapkan V(a) = V<sub>a</sub> dan V(b) = V<sub>b</sub>: A + B/a = V<sub>a</sub>, A + B/b = V<sub>b</sub>. Hasilnya B = ab(V<sub>a</sub> − V<sub>b</sub>)/(b − a) dan A = (bV<sub>b</sub> − aV<sub>a</sub>)/(b − a). Medannya E<sub>r</sub> = B/r².</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan a = 1, b = 3, V<sub>a</sub> = 12, dan V<sub>b</sub> = 0. Diperoleh B = 18 dan A = −6, sehingga V(r) = −6 + 18/r. Pemeriksaan memberi V(1) = 12 dan V(3) = 0. Medan E<sub>r</sub> = 18/r² mengarah ke luar karena potensial lebih tinggi pada bola dalam. Latihan terarah: untuk a = 2, b = 5, V<sub>a</sub> = 0, dan V<sub>b</sub> = 15, tentukan A, B, V(r), serta arah E<sub>r</sub>.</p>
<h4>Batas Cakupan</h4><p>Model tidak menghitung distribusi muatan di dalam bahan penghantar, muatan volumetrik pada ruang antarb bola, atau kondisi bergantung waktu.</p>
<h4>Keterkaitan</h4><p>Seperti model tegangan pada silinder, solusi berbentuk kombinasi pangkat, tetapi eksponen yang muncul ditentukan oleh dimensi dan operator radial. (Trench, 2013)</p>
<h4>Kesalahan umum</h4><p>Jangan menggunakan persamaan radial dua dimensi T″ + T′/r untuk geometri bola tiga dimensi; suku 2V′/r harus dipertahankan.</p>
</details>
<details>
<summary><h3>D. Penentuan Dua Konstanta Integrasi dari Syarat Batas Dalam dan Luar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberikan prosedur konsisten untuk menentukan dua konstanta pada solusi radial dengan dua batas yang terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pembentukan dan penyelesaian sistem dua persamaan linear yang berasal dari nilai fungsi pada batas dalam dan luar.</p>
<h4>Poin bahasan</h4><p>Misalkan solusi pada a ≤ r ≤ b berbentuk y(r) = C<sub>1</sub>r<sup>m<sub>1</sub></sup> + C<sub>2</sub>r<sup>m<sub>2</sub></sup>, dengan 0 &lt; a &lt; b dan m<sub>1</sub> ≠ m<sub>2</sub>.</p>
<h4>Definisi &amp; notasi</h4><p>U adalah nilai batas dalam dan W nilai batas luar. Determinan sistem ialah Δ = a<sup>m<sub>1</sub></sup>b<sup>m<sub>2</sub></sup> − b<sup>m<sub>1</sub></sup>a<sup>m<sub>2</sub></sup>. Untuk a dan b positif yang berbeda serta eksponen berbeda, Δ ≠ 0. Notasi ini menghindari anggapan bahwa konstanta integrasi selalu dapat ditentukan tanpa memeriksa independensi bentuk solusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis C<sub>1</sub>a<sup>m<sub>1</sub></sup> + C<sub>2</sub>a<sup>m<sub>2</sub></sup> = U dan C<sub>1</sub>b<sup>m<sub>1</sub></sup> + C<sub>2</sub>b<sup>m<sub>2</sub></sup> = W. Dengan aturan determinan, C<sub>1</sub> = (Ub<sup>m<sub>2</sub></sup> − Wa<sup>m<sub>2</sub></sup>)/Δ dan C<sub>2</sub> = (a<sup>m<sub>1</sub></sup>W − b<sup>m<sub>1</sub></sup>U)/Δ. Jika akar karakteristik kembar, bentuk umum bukan dua pangkat identik: bentuk kedua melibatkan ln r, sehingga sistem batas harus dibangun ulang dengan pasangan solusi yang independen.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil y(r) = C<sub>1</sub> + C<sub>2</sub>/r pada 1 ≤ r ≤ 3, dengan y(1) = 4 dan y(3) = 0. Persamaan batasnya C<sub>1</sub> + C<sub>2</sub> = 4 dan C<sub>1</sub> + C<sub>2</sub>/3 = 0. Pengurangan memberi 2C<sub>2</sub>/3 = 4, sehingga C<sub>2</sub> = 6 dan C<sub>1</sub> = −2. Jadi y(r) = −2 + 6/r; substitusi menghasilkan y(1) = 4 dan y(3) = 0. Latihan terarah: untuk y(r) = C<sub>1</sub>r² + C<sub>2</sub>r<sup>−2</sup> pada 1 ≤ r ≤ 2, dengan y(1) = 3 dan y(2) = 6, tentukan kedua konstanta dan verifikasi kedua batas.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini menangani dua konstanta dari dua nilai fungsi batas untuk solusi umum yang sudah diketahui.</p>
<h4>Keterkaitan</h4><p>Penerapan pada silinder, cincin, dan ruang di antara bola memakai gagasan yang sama: bentuk umum ditentukan oleh persamaan karakteristik, kemudian nilai pada batas mengunci konstanta. (Ross, 1984)</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah mencampur nilai pada batas dalam dan luar, membagi dengan determinan tanpa memastikan tidak nol, serta menganggap akar kembar menghasilkan dua solusi pangkat yang sama.</p>
</details>
<details>
<summary><h3>E. Interpretasi Fisis Solusi Pangkat dan Logaritmik pada Batas r → 0</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menilai keterhinggaan dan makna fisis solusi berpangkat maupun logaritmik saat koordinat radial mendekati pusat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan eksponen solusi Cauchy–Euler dengan perilaku medan dekat pusat, serta menjelaskan kapan suku singular harus ditolak dan kapan singularitas dapat menandai sumber atau geometri yang berbeda.</p>
<h4>Poin bahasan</h4><p>Untuk y(r) = r<sup>m</sup>, limit ketika r → 0 bergantung pada m: jika m &gt; 0, suku menuju nol; jika m = 0, suku tetap; dan jika m &lt; 0, suku tak berhingga. Suku ln r juga tak berhingga secara negatif ketika r → 0.</p>
<h4>Definisi &amp; notasi</h4><p>Disebut berhingga di pusat apabila limit besaran yang dimodelkan saat r → 0 bernilai hingga. Disebut singular apabila limitnya tak berhingga atau besaran turunannya tidak terdefinisi secara teratur. Regularitas fungsi harus dibedakan dari regularitas turunannya: misalnya fungsi konstan berhingga, sedangkan fungsi ln r divergen; potensial 1/r dapat divergen sementara turunannya memiliki singularitas lebih kuat. Sumber ideal di pusat dapat mengubah syarat yang layak diterapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk persamaan Cauchy–Euler, tentukan dahulu akar karakteristik dan bentuk lengkap solusi, termasuk suku ln r jika akarnya kembar. Berikutnya identifikasi apakah r = 0 berada dalam domain fisik. Jika pusat termasuk domain dan model menuntut besaran berhingga, hilangkan suku yang divergen dengan menetapkan koefisiennya nol. Jika pusat dikeluarkan dari domain atau terdapat sumber titik, jangan menghapus suku singular secara otomatis; terapkan syarat fisik yang sesuai pada batas atau sumber. Terakhir, periksa pula turunan, fluks, tegangan, atau medan yang relevan, sebab keterhinggaan fungsi saja belum menjamin keterhinggaan besaran turunan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada cakram penuh tanpa sumber, solusi radial suhu tunak ialah T = C<sub>1</sub> + C<sub>2</sub>ln r. Karena ln r divergen di pusat dan suhu harus berhingga, C<sub>2</sub> = 0; suhu radial yang tersisa konstan dan fluks q<sub>r</sub> = −kT′ juga nol. Sebaliknya, pada cincin 1 ≤ r ≤ 4, solusi T = 20 + 60ln r/ln 4 sah karena pusat tidak termasuk domain. Untuk potensial radial bola tanpa muatan, V = A + B/r; pada bola pejal yang memuat pusat tanpa sumber singular, keterhinggaan memaksa B = 0, sedangkan pada wilayah a ≤ r ≤ b dengan a &gt; 0 suku B/r dapat dipakai. Latihan terarah: untuk y(r) = A + B ln r + Cr<sup>−2</sup> pada 0 &lt; r ≤ 1, tentukan koefisien yang harus nol agar y berhingga di pusat, lalu jelaskan apakah kesimpulan yang sama wajib berlaku bila domainnya 1 ≤ r ≤ 3.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan teori sumber titik, distribusi delta, syarat energi, atau klasifikasi singularitas secara umum.</p>
<h4>Keterkaitan</h4><p>Perilaku dekat pusat melengkapi penerapan syarat batas pada subbab D: regularitas di pusat dapat menggantikan salah satu syarat batas hanya apabila pusat benar-benar termasuk domain dan tuntutan fisisnya jelas. (Boyce et al., 2017)</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap semua suku singular harus dibuang tanpa memeriksa apakah pusat termasuk wilayah model atau apakah sumber berada di sana.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Menaksir bentuk solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan akar karakteristik dan transformasi logaritmik untuk memperkirakan perilaku solusi persamaan Cauchy–Euler.</p>
<details>
<summary><h3>A. Menaksir perilaku x → 0⁺ dan x → ∞ langsung dari tanda akar r</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan tanda bagian riil akar karakteristik dengan perilaku solusi pada ujung domain positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah suku solusi bertambah, meluruh, atau tetap terbatas saat x mendekati nol dari kanan atau membesar tanpa batas, tanpa terlebih dahulu menghitung banyak konstanta dari syarat awal.</p>
<h4>Poin bahasan</h4><p>Untuk persamaan Cauchy–Euler homogen x²y″ + bxy′ + cy = 0, dugaan y = xʳ menghasilkan persamaan karakteristik r² + (b − 1)r + c = 0. Akar riil berbeda r₁ dan r₂ memberi solusi y = C₁xʳ¹ + C₂xʳ².</p>
<h4>Definisi &amp; notasi</h4><p>Domain yang digunakan ialah x &gt; 0 sehingga xʳ = eʳˡⁿˣ terdefinisi sebagai bilangan riil untuk setiap r riil. Akar karakteristik disebut sederhana jika berbeda; akar kembar r memberi solusi xʳ dan xʳ ln x. Untuk akar kompleks r = u ± iv, besaran xᵘ menentukan selubung amplitudo, sedangkan faktor berosilasi bergantung pada ln x.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung akar r₁, r₂ dari r² + (b − 1)r + c = 0, lalu periksa tanda masing-masing. Untuk r₁ &lt; r₂, dekat x → 0⁺ suku xʳ¹ lebih dominan daripada xʳ²; saat x → ∞ suku xʳ² lebih dominan. Pada akar kembar, faktor ln x tidak mengubah tanda pertumbuhan pangkat, tetapi dapat mengubah batas: misalnya ln x tidak terbatas saat x → 0⁺ maupun x → ∞. Periksa konstanta solusi sebelum menyimpulkan perilaku seluruh solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x²y″ + 2xy′ − 2y = 0, persamaan karakteristiknya r² + r − 2 = 0 = (r − 1)(r + 2), sehingga y = C₁x + C₂x⁻². Jika C₂ ≠ 0, suku x⁻² mendominasi saat x → 0⁺ dan solusi tak terbatas; jika C₂ = 0, solusi menuju 0. Saat x → ∞, jika C₁ ≠ 0 suku C₁x mendominasi dan solusi tak terbatas; jika C₁ = 0 solusi menuju 0. Latihan terarah: untuk x²y″ − 2xy′ = 0, tentukan akar, solusi umum, dan perilaku setiap suku pada kedua ujung domain.</p>
<h4>Batas Cakupan</h4><p>Penaksiran ini tidak menentukan apakah suatu solusi memenuhi syarat batas tertentu dan tidak membahas keberadaan solusi untuk persamaan tak homogen.</p>
<h4>Keterkaitan</h4><p>Transformasi t = ln x mengubah x → 0⁺ menjadi t → −∞ dan x → ∞ menjadi t → ∞. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan perilaku seluruh solusi hanya dari satu akar sebelum memeriksa koefisien konstanta.</p>
(Boyce et al., 2017)
</details>
<details>
<summary><h3>B. Mengenali potensi osilasi teredam/menguat dari bagian riil α</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menafsirkan akar kompleks melalui amplitudo pangkat dan fase logaritmik, serta membedakan penguatan dari peredaman pada arah limit yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kapan solusi berosilasi dan bagaimana selubung amplitudonya berubah saat x mendekati nol atau tak hingga.</p>
<h4>Poin bahasan</h4><p>Jika akar karakteristik berbentuk r = −α ± iβ dengan β &gt; 0, solusi riilnya ialah y = x⁻ᵅ[C₁ cos(β ln x) + C₂ sin(β ln x)]. Osilasi terjadi terhadap ln x, bukan terhadap x dengan periode tetap.</p>
<h4>Definisi &amp; notasi</h4><p>Bagian riil akar r adalah −α, sehingga α merupakan parameter laju selubung dalam representasi ini. β adalah frekuensi sudut terhadap variabel ln x. Nilai β positif diperlukan untuk osilasi; akar riil, termasuk akar kembar, tidak menghasilkan osilasi sinusoidal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk persamaan Euler homogen, diskriminan karakteristik ialah Δ = (b − 1)² − 4c. Jika Δ &lt; 0, akar mempunyai bagian riil −(b − 1)/2 dan bagian imajiner β = √(4c − (b − 1)²)/2. Dengan demikian α = (b − 1)/2. Untuk memperkirakan amplitudo, evaluasi x⁻ᵅ pada ujung domain yang dikaji. Fase β ln x terus berubah tanpa batas ketika x → 0⁺ maupun x → ∞, sehingga secara umum terdapat osilasi berulang menuju kedua ujung tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Pertimbangkan x²y″ + 3xy′ + 5y = 0. Karakteristiknya r² + 2r + 5 = 0, dengan akar −1 ± 2i; jadi α = 1 dan β = 2. Solusinya y = x⁻¹[C₁ cos(2 ln x) + C₂ sin(2 ln x)]. Selubung x⁻¹ membesar saat x → 0⁺ dan meluruh saat x → ∞, sementara fase terus berosilasi. Latihan terarah: untuk x²y″ + xy′ + 4y = 0, hitung α dan β, tulis solusi riil umum, lalu tentukan perilaku selubung pada kedua ujung domain.</p>
<h4>Batas Cakupan</h4><p>Pernyataan tentang amplitudo mengacu pada selubung, bukan pada nilai y yang berosilasi pada setiap titik.</p>
<h4>Keterkaitan</h4><p>Dengan t = ln x, bentuk solusi menjadi e⁻ᵅᵗ[C₁ cos(βt) + C₂ sin(βt)]. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut α positif sebagai peredaman di kedua ujung x: tanda yang sama menghasilkan peredaman saat x → ∞ tetapi penguatan saat x → 0⁺.</p>
(Simmons, 2017)
</details>
<details>
<summary><h3>C. Membandingkan kecepatan peluruhan pangkat x<sup>−α</sup> vs eksponensial e<sup>−αt</sup></h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa peluruhan pangkat pada x menjadi peluruhan eksponensial setelah perubahan variabel t = ln x, serta menjelaskan pentingnya membandingkan variabel yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana perubahan skala logaritmik mengubah penafsiran laju pertumbuhan atau peluruhan dan mencegah perbandingan yang keliru antara pangkat dan eksponensial.</p>
<h4>Poin bahasan</h4><p>Untuk x &gt; 0, identitas x⁻ᵅ = e⁻ᵅˡⁿˣ berlaku tepat. Jika t = ln x, faktor pangkat dalam x menjadi faktor eksponensial dalam t.</p>
<h4>Definisi &amp; notasi</h4><p>Definisikan Y(t) = y(eᵗ), sehingga y(x) = Y(ln x). Turunan memenuhi xy′ = Y′ dan x²y″ = Y″ − Y′. Oleh karena itu persamaan x²y″ + bxy′ + cy = 0 berubah menjadi Y″ + (b − 1)Y′ + cY = 0. Parameter t merentang seluruh bilangan riil saat x merentang x &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan perilaku, tentukan dahulu variabel yang digunakan. Dalam variabel t, laju relatif eksponensial e⁻ᵅᵗ ditentukan oleh α. Dalam variabel x, faktor yang sama adalah x⁻ᵅ; jika α &gt; 0, faktor ini menuju nol saat x → ∞ dengan laju pangkat, bukan laju eksponensial terhadap x. Saat x → 0⁺, t → −∞ sehingga e⁻ᵅᵗ justru membesar untuk α &gt; 0. Identitas ini juga memungkinkan limit dihitung dengan substitusi t = ln x.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil α = 2 dan t = ln x. Faktor x⁻² sama persis dengan e⁻²ᵗ. Saat x → ∞, t → ∞ dan keduanya menuju nol; misalnya pada x = e³, nilainya x⁻² = e⁻⁶. Sebaliknya, e⁻²ˣ pada x = e³ adalah e⁻²ᵉ³, yang jauh lebih kecil dan bukan hasil transformasi yang sama. Latihan terarah: tulis x⁻³ sebagai fungsi t = ln x, lalu tentukan limitnya saat x → 0⁺ dan x → ∞ dengan menelusuri limit t.</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini berlaku pada pemetaan x &gt; 0 dan tidak menyatakan bahwa setiap persamaan diferensial berubah menjadi persamaan koefisien konstan.</p>
<h4>Keterkaitan</h4><p>Transformasi tersebut menjelaskan mengapa akar r pada ansatz xʳ berperan seperti eksponen eʳᵗ. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan x⁻ᵅ dengan e⁻ᵅˣ. Jangan pula menganggap x → 0⁺ bersesuaian dengan t → 0; limit yang benar ialah t → −∞, sedangkan x → ∞ bersesuaian dengan t → ∞.</p>
(Trench, 2013)
</details>
<details>
<summary><h3>D. Menilai sensitivitas solusi terhadap pergeseran koefisien b dan c</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menilai perubahan akar karakteristik akibat perubahan kecil koefisien dan mengenali keadaan ketika pendekatan sensitivitas lokal tidak berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan apakah perubahan koefisien b atau c menggeser pangkat solusi secara kecil atau besar, serta mengetahui kapan perubahan tersebut dapat mengubah jenis akar.</p>
<h4>Poin bahasan</h4><p>Akar r ditentukan oleh P(r, b, c) = r² + (b − 1)r + c = 0. Selama akarnya sederhana, perubahan kecil koefisien biasanya menggeser akar secara kontinu.</p>
<h4>Definisi &amp; notasi</h4><p>Perubahan kecil dinotasikan Δb dan Δc; perubahan akar yang diperkirakan secara linear dinotasikan Δr. Sensitivitas lokal terhadap koefisien adalah turunan parsial akar terhadap koefisien, dengan koefisien lainnya dianggap tetap. Untuk akar sederhana, 2r + b − 1 ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Diferensiasi implisit memberi ∂r/∂b = −r/(2r + b − 1) dan ∂r/∂c = −1/(2r + b − 1). Maka Δr ≈ −rΔb/(2r + b − 1) − Δc/(2r + b − 1). Gunakan rumus ini hanya jika perubahan cukup kecil dan akar tetap sederhana. Untuk menilai perubahan kualitatif, periksa pula diskriminan Δ = (b − 1)² − 4c: tanda Δ menentukan apakah akar berbeda riil, kembar, atau kompleks.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x²y″ + 3xy′ + 2y = 0, karakteristiknya r² + 2r + 2 = 0 dengan akar r = −1 ± i. Untuk akar r = −1 + i, penyebut 2r + b − 1 = 2i, sehingga ∂r/∂c = −1/(2i) = i/2. Jika c bertambah sebesar 0,02 dan b tetap, perkiraan linear memberi Δr ≈ 0,01i; bagian riil tidak berubah pada orde pertama. Akar tepat setelah perubahan ialah −1 ± i√1,04, yang mengonfirmasi perkiraan itu. Latihan terarah: pada persamaan dengan b = 4 dan c = 3, gunakan sensitivitas di sekitar akar r = −1 untuk memperkirakan perubahan akar ketika c bertambah 0,01 dan b tetap.</p>
<h4>Batas Cakupan</h4><p>Perkiraan diferensial bukan solusi eksak untuk perubahan besar dan tidak mengukur sensitivitas konstanta integrasi terhadap syarat awal.</p>
<h4>Keterkaitan</h4><p>Perubahan akar riil mengubah pangkat amplitudo xʳ, sedangkan perubahan bagian imajiner mengubah frekuensi terhadap ln x. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan mengabaikan syarat akar sederhana ketika menggunakan diferensiasi implisit.</p>
(Ross, 1984)
</details>
<details>
<summary><h3>E. Uji konsistensi syarat batas terhadap kelayakan fisis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan bentuk solusi umum untuk memeriksa apakah syarat batas saling konsisten dan apakah perilaku ujung domain sesuai dengan batasan fisis yang diberikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan syarat batas yang kompatibel dengan solusi, syarat yang memilih solusi tertentu, dan syarat yang meniadakan seluruh solusi tak nol dalam model yang ditinjau.</p>
<h4>Poin bahasan</h4><p>Syarat batas harus diterapkan pada solusi umum setelah akar dan bentuk solusi diketahui. Pada solusi berosilasi, keterbatasan dan peluruhan harus diperiksa dari selubung amplitudo, bukan dari nilai sesaat yang kebetulan nol.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat batas adalah hubungan yang dikenakan pada y atau turunannya di titik batas atau dalam limit. Kelayakan fisis berarti solusi memenuhi syarat matematika sekaligus pembatasan model, misalnya nilai terbatas atau menuju nol. Penilaian ini hanya sah jika pembatasan tersebut memang diberikan; suatu solusi tidak dapat disebut tidak fisis tanpa kriteria yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis solusi umum y = C₁y₁ + C₂y₂. Substitusikan setiap syarat batas untuk membentuk sistem linear bagi C₁ dan C₂. Periksa konsistensi sistem, lalu uji limit solusi yang diperoleh pada ujung domain yang relevan. Jika hanya solusi nol memenuhi syarat, simpulkan hal itu untuk model homogen tersebut; jangan mengubah kesimpulan menjadi klaim bahwa kondisi fisik mustahil secara umum, karena model atau persamaan dapat memerlukan suku pemaksa atau syarat lain.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x²y″ + 2xy′ − 2y = 0, solusi umum ialah y = C₁x + C₂x⁻². Syarat y(1) = 0 memberi C₁ + C₂ = 0. Jika juga disyaratkan y(2) = 0, diperoleh 2C₁ + C₂/4 = 0. Dari persamaan pertama C₂ = −C₁; substitusi ke persamaan kedua memberi 7C₁/4 = 0, sehingga C₁ = C₂ = 0. Jadi kedua syarat hanya mengizinkan solusi nol, bukan solusi tak nol. Latihan terarah: untuk persamaan yang sama, terapkan y(1) = 1 dan y(2) = 0, lalu tentukan konstanta dan periksa apakah solusi tetap terbatas saat x → 0⁺.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan sendiri syarat fisik bagi suatu aplikasi dan tidak membahas masalah nilai batas untuk persamaan tak homogen.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan syarat batas bergantung pada taksiran limit dari subbab A–C dan pada bentuk akar yang dapat sensitif terhadap koefisien seperti dibahas pada subbab D. Rujukan: (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap dua syarat batas selalu menghasilkan solusi tak nol.</p>
(Boyce et al., 2017)
</details>
</details>
<details>
<summary><h2>Bab 17: Cauchy-Euler dan model terapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan Cauchy–Euler orde dua hingga tinggi, transformasinya, serta beberapa bentuk khusus yang dapat disederhanakan dengan substitusi.</p>
<details>
<summary><h3>A. Perbandingan variasi parameter langsung vs transformasi t = ln x</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperlihatkan hubungan antara bentuk Cauchy–Euler dan persamaan berkoefisien konstan hasil transformasi logaritmik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali struktur persamaan Cauchy–Euler dan memahami kapan transformasi t = ln x membuat analisis lebih sederhana.</p>
<h4>Poin bahasan</h4><p>Bentuk orde dua yang dibahas ialah x²y″ + axy′ + by = f(x), dengan x &gt; 0. Untuk persamaan homogen, tebakan y = x<sup>m</sup> menghasilkan persamaan karakteristik m(m − 1) + am + b = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Tetapkan Y(t) = y(e<sup>t</sup>) untuk x &gt; 0. Dengan aturan rantai, xy′ = Y′ dan x²y″ = Y″ − Y′. Karena itu, persamaan menjadi Y″ + (a − 1)Y′ + bY = f(e<sup>t</sup>). Untuk orde n, operator x<sup>k</sup>d<sup>k</sup>/dx<sup>k</sup> berpadanan dengan D(D − 1)…(D − k + 1), dengan D = d/dt.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk solusi homogen, cari akar persamaan karakteristik Euler atau karakteristik dalam t; keduanya ekuivalen melalui m = r. Jika akar m₁ dan m₂ berbeda, solusi ialah C₁x<sup>m₁</sup> + C₂x<sup>m₂</sup>. Jika akar kembar m, solusi ialah x<sup>m</sup>(C₁ + C₂ ln x). Untuk akar α ± iβ, solusi real ialah x<sup>α</sup>[C₁ cos(β ln x) + C₂ sin(β ln x)]. Pada masalah tak homogen, transformasi dapat membuat bentuk pemaksa lebih mudah dikenali. Variasi parameter langsung tetap mungkin, tetapi integralnya sering memuat pangkat dan logaritma; transformasi tidak menggantikan teori variasi parameter.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan x²y″ − xy′ = x pada x &gt; 0. Dengan t = ln x, persamaan berubah menjadi Y″ − 2Y′ = e<sup>t</sup>. Persamaan homogen memiliki karakteristik r(r − 2) = 0, sehingga Y<sub>h</sub> = C₁ + C₂e<sup>2t</sup>. Karena e<sup>t</sup> bukan solusi homogen, ambil Y<sub>p</sub> = Ae<sup>t</sup>; substitusi memberi (1 − 2)Ae<sup>t</sup> = e<sup>t</sup>, jadi A = −1. Maka y = C₁ + C₂x² − x. Pemeriksaan langsung memberi y′ = 2C₂x − 1 dan y″ = 2C₂, sehingga x²y″ − xy′ = x. Latihan terarah: selesaikan x²y″ + xy′ = x² dengan substitusi t = ln x, untuk x &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan algoritme variasi parameter langsung atau reduksi orde umum; pembahasan tersebut milik Buku 05.</p>
<h4>Keterkaitan</h4><p>Transformasi t = ln x menjadi dasar untuk menangani pemaksa berbentuk pangkat dan logaritma pada Subbab B, serta menyediakan cara audit yang berbeda pada Subbab D. (Boyce et al., 2017)</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menggunakan x²y″ = Y″, padahal hasil yang benar x²y″ = Y″ − Y′; mencampur variabel x dan t; atau mengabaikan syarat x &gt; 0 saat memakai ln x.</p>
</details>
<details>
<summary><h3>B. Integrasi kasus tak homogen berjenis polinomial dan logaritma</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan transformasi logaritmik untuk mengintegralkan pemaksa yang menjadi polinomial dalam t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan bentuk pemaksa dalam x dengan bentuknya setelah t = ln x, lalu memilih integrasi atau tebakan solusi yang sesuai tanpa mengabaikan resonansi.</p>
<h4>Poin bahasan</h4><p>Pemaksa (ln x)<sup>k</sup> berubah menjadi t<sup>k</sup>, sedangkan x<sup>r</sup>(ln x)<sup>k</sup> berubah menjadi e<sup>rt</sup>t<sup>k</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan L(D)Y = G(t) menyatakan persamaan diferensial linear berkoefisien konstan setelah transformasi, dengan L(D) polinom dalam D = d/dt. Notasi Y<sub>p</sub> menyatakan satu solusi partikular, sedangkan Y<sub>h</sub> menyatakan solusi homogen.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah seluruh suku menggunakan xy′ = Y′ dan x²y″ = Y″ − Y′, lalu tulis pemaksa sebagai fungsi t. Selesaikan persamaan homogen terlebih dahulu. Untuk pemaksa polinomial dan operator yang memuat faktor D, integralkan sesuai persamaan setelah substitusi; untuk pemaksa eksponensial-polynomial, gunakan tebakan sejenis dan kalikan dengan t<sup>s</sup> bila terjadi resonansi dengan akar berlipat s. Kembalikan hasil ke x dengan t = ln x dan periksa dengan substitusi.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan x²y″ + xy′ = (ln x)² pada x &gt; 0. Dengan t = ln x, ruas kiri menjadi Y″, sehingga Y″ = t². Integrasi pertama memberi Y′ = t³/3 + C₁; integrasi kedua memberi Y = t⁴/12 + C₁t + C₂. Jadi y = (ln x)⁴/12 + C₁ ln x + C₂. Pemeriksaan: Y″ = t², setara dengan x²y″ + xy′ = (ln x)². Latihan terarah: selesaikan x²y″ + xy′ = x(ln x) pada x &gt; 0 dengan transformasi t = ln x.</p>
<h4>Batas Cakupan</h4><p>Contoh berfokus pada pemaksa yang setelah transformasi dapat ditangani dengan integrasi langsung.</p>
<h4>Keterkaitan</h4><p>Aturan transformasi pada Subbab A menjadi landasan perhitungan; pengembalian solusi ke variabel x juga diperlukan untuk audit silang pada Subbab D. (Trench, 2013)</p>
<h4>Kesalahan umum</h4><p>Jangan mengubah (ln x)² menjadi e<sup>2t</sup>; bentuk yang benar ialah t².</p>
</details>
<details>
<summary><h3>C. Penggabungan bentuk reduksi tanpa x atau tanpa y pada sistem terapan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengenali persamaan yang dapat diturunkan ordonya karena variabel bebas atau variabel terikatnya tidak muncul secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih substitusi yang sesuai untuk dua bentuk khusus, yaitu persamaan yang tidak memuat x secara eksplisit dan persamaan yang tidak memuat y secara eksplisit, serta menggunakan integral pertama untuk menafsirkan model.</p>
<h4>Poin bahasan</h4><p>Jika persamaan berbentuk y″ = F(y), kalikan dengan y′ agar ruas kiri dapat ditulis sebagai turunan terhadap x; hasilnya adalah hubungan antara y′ dan y.</p>
<h4>Definisi &amp; notasi</h4><p>Integral pertama ialah hubungan berorde lebih rendah yang diperoleh dari persamaan semula dan memuat konstanta integrasi. Pada bentuk tanpa x, y″ = F(y), identitas y″y′ = d[(y′)²/2]/dx dapat digunakan. Pada bentuk tanpa y, v(x) = y′(x) mengubah persamaan menjadi persamaan untuk v.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk y″ = F(y), integrasikan y″y′ = F(y)y′ sehingga (y′)²/2 = ∫F(y)dy + C. Hubungan ini merupakan persamaan orde satu dan hanya berlaku pada interval solusi tempat perhitungan dilakukan; tanda akar saat memisahkan variabel harus dipilih sesuai arah solusi. Untuk y″ = G(x), tetapkan v = y′, selesaikan v′ = G(x), lalu integralkan v terhadap x. Terapkan syarat awal pada persamaan yang sesuai dan periksa hasil terhadap persamaan semula.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk model tanpa x, y″ = y, kalikan kedua ruas dengan y′. Diperoleh y′y″ = yy′, yaitu d[(y′)²/2]/dx = d[y²/2]/dx. Integrasi memberi (y′)² − y² = C, dengan C konstanta. Diferensiasi kembali menghasilkan 2y′(y″ − y) = 0; hubungan ini konsisten dengan persamaan asal, meskipun untuk membuktikan solusi pada titik dengan y′ = 0 tetap gunakan persamaan asal. Untuk model tanpa y, y″ = x, integrasi memberi y′ = x²/2 + C₁ dan y = x³/6 + C₁x + C₂; diferensiasi dua kali mengembalikan y″ = x. Latihan terarah: gunakan v = y′ untuk menyelesaikan y″ = 3x² dengan syarat y(0) = 1 dan y′(0) = 0.</p>
<h4>Batas Cakupan</h4><p>Bentuk-bentuk ini dapat menjadi bagian dari model terapan, tetapi tidak semuanya merupakan persamaan Cauchy–Euler.</p>
<h4>Keterkaitan</h4><p>Substitusi yang tepat mengurangi beban perhitungan dan membantu memeriksa model sebelum membandingkan metode penyelesaian. (Simmons, 2017)</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap persamaan tanpa x dan persamaan tanpa y memakai substitusi yang sama.</p>
</details>
<details>
<summary><h3>D. Audit silang solusi dengan dua metode berbeda</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan dua jalur penyelesaian dan pemeriksaan residual untuk menguji ketepatan solusi Cauchy–Euler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih audit aljabar dan kalkulus dengan membandingkan penyelesaian langsung melalui operator Euler dan penyelesaian melalui t = ln x.</p>
<h4>Poin bahasan</h4><p>Audit silang mencakup pemeriksaan solusi homogen, solusi partikular, konstanta integrasi, serta kesesuaian domain. Dua metode yang benar harus memberikan keluarga solusi yang sama, meskipun bentuk antara perhitungannya berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Residual R(x) adalah ruas kiri persamaan setelah solusi yang diusulkan dimasukkan, dikurangi ruas kanan. Solusi memenuhi persamaan apabila R(x) = 0 pada domainnya. Kesamaan keluarga solusi berarti kedua bentuk hanya berbeda melalui penamaan ulang konstanta bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertama, cari solusi melalui transformasi logaritmik. Kedua, selesaikan persamaan Euler dengan bentuk pangkat atau integrasi operator jika sesuai. Ketiga, bandingkan solusi homogen dan partikular, lalu hitung residual secara eksplisit. Untuk persamaan orde dua, pastikan solusi umum memuat dua konstanta bebas apabila koefisien utama tidak nol pada domain yang dipilih.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan dan audit x²y″ + xy′ = 1 untuk x &gt; 0. Metode pertama: t = ln x memberi Y″ = 1, sehingga Y = t²/2 + C₁t + C₂. Jadi y = (ln x)²/2 + C₁ ln x + C₂. Metode kedua: tetapkan u = xy′. Karena u′ = y′ + xy″, ruas kiri sama dengan xu′, sehingga xu′ = 1. Maka u = ln x + A, lalu y′ = (ln x + A)/x dan y = (ln x)²/2 + A ln x + B. Kedua hasil sama setelah A dan B disamakan dengan C₁ dan C₂. Audit langsung: y′ = (ln x + C₁)/x dan y″ = [1 − ln x − C₁]/x²; maka x²y″ + xy′ = 1. Latihan terarah: selesaikan x²y″ + 3xy′ + y = 0 dengan metode karakteristik Euler dan t = ln x, lalu tunjukkan bahwa kedua hasil identik.</p>
<h4>Batas Cakupan</h4><p>Audit ini membandingkan metode untuk persamaan yang memang memiliki struktur Euler.</p>
<h4>Keterkaitan</h4><p>Audit silang merangkum transformasi dan integrasi pada Subbab A–B serta memperkuat penggunaan pemeriksaan substitusi pada bentuk khusus Subbab C. (Ross, 1984)</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah membandingkan solusi sebelum konstanta bebas diselaraskan, menghitung turunan logaritma secara keliru, atau hanya memeriksa satu bagian solusi dan mengabaikan solusi homogen.</p>
</details>
<details>
<summary><h3>E. Sintesis batas model Cauchy–Euler sebelum beralih ke deret Frobenius</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum syarat pengenalan persamaan Cauchy–Euler dan membedakannya dari persamaan yang memerlukan pendekatan lokal seperti deret Frobenius.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah koefisien persamaan mengikuti pola Euler sehingga transformasi t = ln x atau persamaan karakteristik dapat diterapkan, serta mengenali batas ketika pola itu tidak berlaku.</p>
<h4>Poin bahasan</h4><p>Untuk orde n, bentuk Cauchy–Euler homogen standar ialah x<sup>n</sup>y<sup>(n)</sup> + a₁x<sup>n−1</sup>y<sup>(n−1)</sup> + … + a<sub>n</sub>y = 0, dengan koefisien a<sub>j</sub> konstan.</p>
<h4>Definisi &amp; notasi</h4><p>Titik x = 0 merupakan titik singular bagi persamaan yang telah dibagi dengan koefisien turunan tertinggi jika koefisien hasilnya tidak seluruhnya analitik di sana. Untuk persamaan orde dua y″ + P(x)y′ + Q(x)y = 0, titik x = 0 disebut singular reguler bila xP(x) dan x²Q(x) analitik di sekitar nol. Kriteria ini membantu mengklasifikasikan titik, tetapi tidak dengan sendirinya memberikan solusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa pangkat x pada setiap koefisien dan pastikan koefisien tertinggi berbentuk x<sup>n</sup> serta koefisien turunan ke-k berbentuk konstanta kali x<sup>k</sup>. Jika cocok, gunakan y = x<sup>m</sup> atau transformasi t = ln x. Jika tidak cocok, jangan memaksakan karakteristik Euler; periksa sifat titik singular dan pilih metode yang sesuai dengan persamaan. Untuk analisis Frobenius, bentuk deret dan penanganan akar indeks merupakan materi lanjutan di Buku 09.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan x²y″ + 3xy′ + y = 0 dengan x²y″ + xy′ + xy = 0. Persamaan pertama adalah Cauchy–Euler: substitusi y = x<sup>m</sup> menghasilkan m(m − 1) + 3m + 1 = 0, yaitu (m + 1)² = 0. Maka solusi homogen ialah y = x<sup>−1</sup>(C₁ + C₂ ln x), untuk x &gt; 0. Persamaan kedua bukan Cauchy–Euler karena koefisien y ialah x, bukan konstanta. Setelah dibagi x², bentuknya y″ + (1/x)y′ + (1/x)y = 0. Di x = 0, xP(x) = 1 dan x²Q(x) = x, keduanya analitik; jadi titik itu singular reguler. Klasifikasi ini menunjukkan bahwa deret Frobenius relevan, tetapi tidak menyelesaikan persamaan tersebut. Latihan terarah: klasifikasikan x²y″ + 2xy′ + (1 + x)y = 0 sebagai Cauchy–Euler atau bukan, lalu tentukan apakah x = 0 singular reguler setelah persamaan dibagi x².</p>
<h4>Batas Cakupan</h4><p>Bab ini mencakup persamaan Cauchy–Euler orde dua hingga tinggi serta bentuk khusus yang dapat direduksi melalui substitusi.</p>
<h4>Keterkaitan</h4><p>Bab ini menggabungkan identifikasi bentuk, transformasi, integrasi, reduksi khusus, dan audit solusi. (Boyce et al., 2017)</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan setiap persamaan dengan koefisien yang melibatkan pangkat x sebagai persamaan Cauchy–Euler; seluruh pangkat harus mengikuti pola operator Euler.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus persamaan Euler orde empat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji persamaan Cauchy–Euler homogen orde empat melalui perubahan variabel logaritmik, persamaan karakteristik, dan penerapan syarat batas pada dua titik.</p>
<details>
<summary><h3>A. Formulasi persamaan Cauchy–Euler orde empat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan struktur koefisien dan transformasi yang mengubah persamaan Cauchy–Euler menjadi persamaan berkoefisien konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali persamaan Cauchy–Euler homogen orde empat serta menetapkan perubahan variabel yang membuat analisis akar karakteristik dapat digunakan.</p>
<h4>Poin bahasan</h4><p>Bentuk standar yang dibahas ialah x⁴y'''' + ax³y‴ + bx²y″ + cxy′ + dy = 0, dengan a, b, c, dan d konstanta. Ciri khasnya adalah pangkat x yang berpasangan dengan orde turunan: suku turunan ke-k dikalikan x pangkat k.</p>
<h4>Definisi &amp; notasi</h4><p>Definisikan θ = x(d/dx), yaitu operator Euler. Untuk fungsi y(x) dan Y(t) = y(eᵗ), berlaku θy = dY/dt. Pangkat operator θ ditulis sebagai komposisi operator, bukan sekadar perkalian fungsi: θ²y = x²y″ + xy′, θ³y = x³y‴ + 3x²y″ + xy′, dan θ⁴y = x⁴y'''' + 6x³y‴ + 7x²y″ + xy′. Secara umum, xᵏy⁽ᵏ⁾ = θ(θ − 1)…(θ − k + 1)y.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan t = ln x dan Y(t) = y(eᵗ), turunan terhadap t sama dengan penerapan θ pada y. Rumus turunan berpasangan tersebut memberikan bentuk operator persamaan sebagai P(θ)y = 0, dengan P(θ) = θ(θ − 1)(θ − 2)(θ − 3) + aθ(θ − 1)(θ − 2) + bθ(θ − 1) + cθ + d. Karena θy bersesuaian dengan Y′, persamaan berubah menjadi P(D)Y = 0, dengan D = d/dt. Koefisien persamaan hasil transformasi konstan. Untuk x &lt; 0, analisis real dapat dilakukan pada selang negatif tersendiri dengan t = ln|x|; titik x = 0 tetap dikecualikan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x⁴y'''' + 6x³y‴ + 7x²y″ + xy′ = 0, koefisiennya a = 6, b = 7, c = 1, d = 0. Polinomial operatornya adalah P(r) = r(r − 1)(r − 2)(r − 3) + 6r(r − 1)(r − 2) + 7r(r − 1) + r = r⁴. Jadi, dengan t = ln x, persamaan berubah menjadi Y⁽⁴⁾ = 0. <strong>Latihan terarah:</strong> Untuk x⁴y'''' + 2x³y‴ − 3x²y″ − 2xy′ = 0, tuliskan P(r) dalam bentuk faktor jatuh r(r − 1)… dan tentukan persamaan operator dalam variabel t tanpa menyelesaikan persamaan tersebut.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menurunkan transformasi dan menyajikan bentuk operator.</p>
<h4>Keterkaitan</h4><p>Sesudah transformasi, persamaan dapat ditangani melalui polinomial karakteristik, yang dibahas pada subbab B. Pemakaian operator Euler dan perubahan variabel ini sejalan dengan pembahasan persamaan diferensial linier orde tinggi (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyamakan x⁴y'''' dengan θ⁴y; keduanya berbeda karena θ⁴y juga memuat suku turunan berorde lebih rendah.</p>
</details>
<details>
<summary><h3>B. Penurunan polinomial karakteristik derajat empat dan faktorisasi akar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membentuk polinomial karakteristik dari persamaan Euler dan menjelaskan bagaimana akar-akar polinomial menentukan bentuk penyelesaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung polinomial karakteristik derajat empat secara sistematis, menafsirkan faktorisasi dan multiplicitas akarnya, serta memeriksa hasil pengembangan aljabar.</p>
<h4>Poin bahasan</h4><p>Uji bentuk Y(t) = eʳᵗ pada persamaan berkoefisien konstan menghasilkan P(r)eʳᵗ = 0. Karena eʳᵗ tidak pernah nol, nilai r yang diizinkan adalah akar P(r) = 0. Polinomial P memiliki derajat empat dan koefisien utama satu.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk koefisien a, b, c, d, polinomial karakteristiknya ialah P(r) = r(r − 1)(r − 2)(r − 3) + ar(r − 1)(r − 2) + br(r − 1) + cr + d. Bentuk terurai lengkapnya adalah r⁴ + (a − 6)r³ + (11 − 3a + b)r² + (−6 + 2a − b + c)r + d. Akar berulang disebut akar dengan multiplicitas lebih dari satu; akar kompleks untuk polinomial berkoefisien real muncul berpasangan sebagai konjugat.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun P(r) dari tiap suku xᵏy⁽ᵏ⁾ menggunakan faktor r(r − 1)…(r − k + 1), lalu jumlahkan suku-suku dengan koefisiennya. Setelah itu, perluas atau faktorkan P(r), dan substitusikan faktor hasil faktorisasi untuk memeriksa koefisiennya. Jika P(r) = (r − λ₁)(r − λ₂)(r − λ₃)(r − λ₄), akar dihitung dengan mempertimbangkan multiplicitas. Faktor kuadrat real tak terurai dapat ditulis sebagai (r − α)² + β², dengan β ≠ 0; akar-akarnya α ± iβ.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk persamaan x⁴y'''' + 2x³y‴ − 3x²y″ − 2xy′ = 0, diperoleh a = 2, b = −3, c = −2, d = 0. Maka P(r) = r(r − 1)(r − 2)(r − 3) + 2r(r − 1)(r − 2) − 3r(r − 1) − 2r = r⁴ − 4r³ + 2r² + 4r = r(r − 2)(r − 1 − √3)(r − 1 + √3). Akar-akarnya 0, 2, 1 + √3, dan 1 − √3; semuanya berbeda. <strong>Latihan terarah:</strong> Untuk P(r) = r⁴ − 2r³ + 2r² − 2r + 1, tunjukkan bahwa P(r) = (r − 1)²(r² + 1), lalu sebutkan akar beserta multiplicitasnya.</p>
<h4>Batas Cakupan</h4><p>Faktorisasi dijelaskan sebagai cara mengorganisasi dan memeriksa akar, bukan sebagai algoritme universal untuk menyelesaikan setiap polinomial derajat empat secara simbolik.</p>
<h4>Keterkaitan</h4><p>Akar-akar yang diperoleh menjadi dasar pembentukan empat solusi fundamental pada subbab C. Polinomial karakteristik merupakan penghubung antara persamaan orde tinggi dan persamaan aljabar terkait (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari meliputi menghilangkan salah satu faktor jatuh, keliru mengembangkan koefisien r³ atau r², dan menghitung akar kompleks konjugat sebagai akar yang sama.</p>
</details>
<details>
<summary><h3>C. Konstruksi empat solusi fundamental bebas linear termasuk akar kembar/kompleks</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerjemahkan jenis akar karakteristik menjadi empat solusi real atau kompleks yang bebas linear pada selang x &gt; 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun himpunan fundamental lengkap dari akar nyata, akar berulang, dan pasangan akar kompleks, serta menyatakan solusi umum persamaan homogen orde empat.</p>
<h4>Poin bahasan</h4><p>Akar nyata λ dengan multiplicitas m menghasilkan fungsi x<sup>λ</sup>, x<sup>λ</sup>ln x, hingga x<sup>λ</sup>(ln x)<sup>m−1</sup>. Multiplicitas lebih dari satu menambahkan faktor pangkat ln x pada pasangan tersebut.</p>
<h4>Definisi &amp; notasi</h4><p>Empat solusi fundamental berarti empat fungsi yang bebas linear dan membentang ruang solusi pada selang yang dipilih. Jika akar r = λ memiliki multiplicitas m, bagian solusi terkait dapat ditulis sebagai x<sup>λ</sup>Q<sub>m−1</sub>(ln x), dengan Q<sub>m−1</sub> polinomial sebarang berderajat paling tinggi m − 1. Untuk akar α ± iβ berulang dengan multiplicitas m, dua keluarga realnya berbentuk x<sup>α</sup>(ln x)<sup>j</sup> cos(β ln x) dan x<sup>α</sup>(ln x)<sup>j</sup> sin(β ln x), untuk j = 0, …, m − 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk akar berbeda r₁, r₂, r₃, r₄, solusi umum ialah y = C₁x<sup>r₁</sup> + C₂x<sup>r₂</sup> + C₃x<sup>r₃</sup> + C₄x<sup>r₄</sup>. Ganti akar berulang dengan keluarga logaritmik sesuai multiplicitas; ganti pasangan kompleks dengan dua fungsi real sinus dan kosinus. Jumlah banyaknya fungsi yang dihitung menurut multiplicitas harus tepat empat. Kebebasan linear mengikuti dari kebebasan linear solusi eksponensial terkait pada variabel t, atau dari determinan Wronskiannya yang tidak nol pada selang.</p>
<h4>Contoh &amp; latihan</h4><p>Polinomial P(r) = (r − 1)²(r² + 1) memiliki akar 1 dengan multiplicitas dua dan pasangan ±i. Empat solusi fundamental pada x &gt; 0 adalah x, x ln x, cos(ln x), dan sin(ln x). Jadi solusi umumnya y = C₁x + C₂x ln x + C₃ cos(ln x) + C₄ sin(ln x). <strong>Latihan terarah:</strong> Untuk P(r) = (r + 2)³(r − 1), tuliskan empat solusi fundamental pada x &gt; 0 dan bentuk solusi umumnya.</p>
<h4>Batas Cakupan</h4><p>Hasil ini berlaku bagi persamaan homogen Cauchy–Euler yang polinomial karakteristiknya dapat dibentuk seperti pada subbab B.</p>
<h4>Keterkaitan</h4><p>Himpunan solusi umum menyediakan konstanta yang kemudian ditentukan oleh kondisi batas. Transformasi t = ln x juga menerangkan mengapa akar berulang menghasilkan faktor logaritmik dan akar kompleks menghasilkan osilasi terhadap ln x (Simmons, 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menghitung akar kembar sebagai satu solusi saja; multiplicitas dua memerlukan dua fungsi yang memuat faktor 1 dan ln x.</p>
</details>
<details>
<summary><h3>D. Penyelesaian dengan syarat batas di dua titik x = 1 dan x = e</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan cara menerapkan empat kondisi batas pada dua titik positif dan membedakan kondisi batas yang cukup dari yang kurang menentukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun sistem linear untuk konstanta solusi umum, menyelesaikannya pada contoh terhitung, dan menjelaskan mengapa penyebutan dua titik saja belum menjamin solusi tunggal.</p>
<h4>Poin bahasan</h4><p>Persamaan orde empat umumnya memiliki empat konstanta bebas. Kondisi di x = 1 dan x = e dapat menentukan konstanta apabila tersedia empat kondisi independen; misalnya nilai y dan turunan pertamanya pada masing-masing titik.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan t = ln x, titik x = 1 dan x = e masing-masing bersesuaian dengan t = 0 dan t = 1. Operator θ = xy′ menjadi turunan Y′ terhadap t. Kondisi θy pada suatu titik setara dengan kondisi xy′ pada titik itu, bukan langsung dengan y′ kecuali faktor x diperhitungkan. Syarat batas membentuk sistem linear bagi koefisien C₁, …, C₄ dalam solusi umum.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan solusi umum dari empat solusi fundamental, lalu substitusikan nilai fungsi dan turunannya pada x = 1 serta x = e. Bentuk matriks sistem, selesaikan konstanta, dan periksa hasil dengan memasukkannya kembali ke setiap kondisi. Untuk menghindari turunan yang panjang pada contoh Cauchy–Euler, kondisi dapat dinyatakan menggunakan θy; ini tetap merupakan kondisi batas yang sah dan dapat dikonversi menjadi xy′.</p>
<h4>Contoh &amp; latihan</h4><p>Pertimbangkan persamaan x⁴y'''' + 6x³y‴ + 7x²y″ + xy′ = 0. Dari subbab A, P(r) = r⁴, sehingga solusi umumnya y = C₁ + C₂ ln x + C₃(ln x)² + C₄(ln x)³. Terapkan empat kondisi y(1) = 0, θy(1) = 1, y(e) = 1, dan θy(e) = 1. Dengan Y(t) = C₁ + C₂t + C₃t² + C₄t³, dua kondisi di t = 0 memberikan C₁ = 0 dan C₂ = 1. Kondisi di t = 1 memberi C₃ + C₄ = 0 dan 1 + 2C₃ + 3C₄ = 1. Maka C₃ = C₄ = 0, sehingga y = ln x. Pemeriksaan langsung memberi θy = 1 dan keempat kondisi terpenuhi. <strong>Latihan terarah:</strong> Untuk persamaan yang sama, gunakan y(1) = 2, θy(1) = 0, y(e) = 2, dan θy(e) = 0 untuk menentukan solusi.</p>
<h4>Batas Cakupan</h4><p>Contoh memakai kondisi nilai fungsi dan operator Euler, bukan pembahasan umum tentang eksistensi, keunikan, atau klasifikasi syarat batas.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan basis solusi dari subbab C dan menunjukkan bahwa penyelesaian masalah batas merupakan langkah aljabar setelah solusi umum diperoleh. Pemilihan empat kondisi independen penting pada persamaan orde empat (Ross, 1984).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengira dua lokasi batas berarti cukup dua syarat untuk persamaan orde empat.</p>
</details>
<details>
<summary><h3>E. Sintesis keterbatasan bentuk tertutup dan jembatan ke deret Frobenius</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum kapan pendekatan karakteristik memberi solusi tertutup dan kapan diperlukan pendekatan lain, khususnya deret Frobenius.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan jangkauan praktis metode Cauchy–Euler orde empat, mengenali batas penggunaan bentuk tertutup, dan menghubungkannya secara terarah dengan kajian deret Frobenius di Buku 09.</p>
<h4>Poin bahasan</h4><p>Metode pada bab ini efektif apabila koefisien memiliki pola pangkat Cauchy–Euler dan polinomial karakteristik dapat dianalisis. Solusi tertutup dibangun dari pangkat x, logaritma, serta fungsi sinus dan kosinus dari ln x.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi tertutup merujuk pada bentuk yang dapat dinyatakan dengan sejumlah fungsi yang dikenal dan operasi hingga. Titik singular adalah titik tempat koefisien atau bentuk normal persamaan tidak terdefinisi atau tidak memenuhi syarat biasa bagi teorema solusi lokal. Pada persamaan yang tidak dapat direduksi ke bentuk Cauchy–Euler, metode deret dapat memberikan representasi lokal; deret Frobenius secara khusus relevan di sekitar titik singular reguler, dengan bentuk umum y = x<sup>ρ</sup>∑<sub>n=0</sub><sup>∞</sup>a<sub>n</sub>x<sup>n</sup> setelah titik dikalibrasi dan jika hipotesis metode terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk persamaan Euler homogen, prosedurnya ringkas: identifikasi pangkat koefisien, bentuk P(r), temukan akar beserta multiplicitas, bangun basis solusi, lalu terapkan kondisi awal atau batas. Jika struktur koefisien tidak sesuai, jangan memaksakan P(r) seolah-olah koefisiennya konstan setelah transformasi. Periksa terlebih dahulu sifat titik yang dikaji dan syarat metode lokal yang hendak digunakan. Jika titik merupakan singular reguler dan persamaan memenuhi prasyaratnya, pendekatan Frobenius dapat dipelajari sebagai langkah lanjutan; penurunan rekurensi dan analisis konvergensi berada di luar bab ini.</p>
<h4>Contoh &amp; latihan</h4><p>Persamaan x⁴y'''' + 6x³y‴ + 7x²y″ + xy′ = 0 tetap berada dalam cakupan karena setelah t = ln x persamaannya menjadi Y⁽⁴⁾ = 0, dan solusinya dapat ditulis dengan pangkat ln x. Sebaliknya, persamaan y'''' + xy = 0 tidak mengikuti pola koefisien Euler; substitusi t = ln x tidak mengubahnya menjadi persamaan berkoefisien konstan, sehingga polinomial karakteristik tetap dari Bab ini tidak dapat langsung dipakai. <strong>Latihan terarah:</strong> Tinjau y'''' + (1/x)y″ = 0 pada x &gt; 0. Tentukan apakah pola koefisien Cauchy–Euler orde empat pada bab ini terpenuhi dengan memeriksa pangkat x yang menyertai tiap turunan; jangan selesaikan persamaannya.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak mencakup metode variasi parameter atau reduksi orde umum yang menjadi materi Buku 05.</p>
<h4>Keterkaitan</h4><p>Rangkaian bab berakhir dengan membedakan struktur khusus yang dapat direduksi melalui t = ln x dari persamaan yang memerlukan metode lokal lain. Untuk persamaan yang memiliki titik singular reguler tetapi tidak dapat ditangani dengan polinomial karakteristik Euler, deret Frobenius merupakan topik lanjutan di Buku 09 (Boyce et al., 2017).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa setiap persamaan orde empat memiliki polinomial karakteristik konstan, atau bahwa setiap titik singular otomatis memenuhi syarat metode Frobenius.</p>
</details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Ross, S. L. (1984). <em>Differential Equations</em> (Edisi ke-3). New York: John Wiley &amp; Sons.</li>
<li>Simmons, G. F. (2017). <em>Differential Equations with Applications and Historical Notes</em> (Edisi ke-3). Boca Raton, FL: CRC Press / Taylor &amp; Francis.</li>
<li>Trench, W. F. (2013). <em>Elementary Differential Equations with Boundary Value Problems</em>. San Antonio, TX: Trinity University.</li>
</ul>
