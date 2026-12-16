<h1>Inversi dan Proyeksi</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Buku &ldquo;Inversi dan Proyeksi&rdquo; (Bidang Matematika, Cabang Geometri, Rumpun 05. Transformasi, Inversi &amp; Proyeksi) membahas transformasi non-linear inversi terhadap lingkaran beserta sifat pengawetan sudut dan aplikasinya dalam pembuktian geometri, serta teori proyeksi sejajar, proyeksi ortogonal, tampak tiga arah, proyeksi isometri, skala proyeksi, dan proyeksi peta dalam 18 bab: (1) pengertian inversi terhadap lingkaran; (2) sifat dasar inversi titik; (3) inversi garis menjadi lingkaran; (4) inversi lingkaran menjadi lingkaran; (5) kuasa titik dalam inversi; (6) konstruksi bayangan hasil inversi; (7) inversi dan sudut yang diawetkan; (8) pengertian proyeksi sejajar; (9) proyeksi tegak lurus; (10) proyeksi titik pada garis; (11) proyeksi pada bidang datar; (12) menggambar tampak atas dan samping; (13) proyeksi isometri sederhana; (14) skala gambar proyeksi; (15) inversi sebagai alat bukti; (16) penerapan proyeksi pada peta; (17) kajian kasus gambar teknik; dan (18) proyek mini tampak tiga arah. Pokok translasi dan rotasi (Buku 18), refleksi dan simetri (Buku 19), serta dilatasi dan kesebangunan (Buku 20) hanya dirujuk sebagai prasyarat tanpa diulang pembahasannya.</p>

<p><strong>Sumber Rujukan Utama:</strong> Alexander Bogomolny (<em>Cut-the-Knot: Inversion &mdash; Reflection in a Circle</em>); SchoolNova / Stony Brook Math (<em>Circle Inversion Geometry</em>, 2023); Bill Casselman / UBC Mathematics (<em>Stereographic Projection</em>); Kemendikdasmen RI (<em>Gambar Teknik: Proyeksi Ortogonal dan Isometri</em>); serta Alloprof (<em>Types of Projections Used in Technical Drawings</em>).</p>

<details>
<summary><h2>Bab 1: Pengertian Inversi terhadap Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan inversi terhadap lingkaran sebagai analogi pencerminan terhadap lingkaran acuan, lengkap dengan pusat inversi, titik tak hingga, dan relasi jarak resiprokal.</p>
  <details>
  <summary><h3>A. Lingkaran Acuan dan Perannya sebagai Cermin Lengkung</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan lingkaran acuan (pusat $O$, jari-jari $R$) sebagai batas pemisah titik dalam dan luar pada transformasi inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi unsur lingkaran acuan dan menjelaskan analoginya dengan sumbu cermin pada refleksi garis.</p>
  <h4>Poin bahasan</h4><p>Lingkaran acuan $\omega(O, R)$; perbandingan refleksi garis (isometri) vs inversi lingkaran (non-isometri); invarian titik pada keliling lingkaran acuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran acuan inversi adalah lingkaran tetap $\omega$ berpusat di $O$ dengan jari-jari $R \gt 0$ yang menjadi acuan pemetaan setiap titik $P \neq O$ pada bidang Euklides (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan komponen: (1) tetapkan titik pusat $O$ dan jari-jari $R$; (2) hitung nilai konstanta inversi $k = R^2$; (3) periksa posisi titik asal $P$ relatif terhadap lingkaran $\omega$ ($OP \lt R$, $OP = R$, atau $OP \gt R$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran acuan berpusat di $O(0,0)$ dan berjari-jari $R = 6\text{ cm}$ memiliki konstanta inversi $R^2 = 36\text{ cm}^2$. Titik $A$ pada keliling lingkaran berjarak $OA = 6\text{ cm}$ akan tetap berada di tempatnya ($OA' = 36/6 = 6\text{ cm}$). Latihan: Jika lingkaran acuan memiliki diameter $10\text{ cm}$, berapakah nilai konstanta inversi $R^2$? Kunci: $R = 5\text{ cm}$, sehingga $R^2 = 25\text{ cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengenalan lingkaran acuan berjari-jari positif nyata; inversi dengan kuasa negatif dibahas secara singkat sebagai komposisi inversi dan refleksi pusat. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan refleksi garis (Buku 19) dengan transformasi lingkaran pada Bab 1B–1F.</p>
  <h4>Kesalahan umum</h4><p>Mengira inversi terhadap lingkaran mempertahankan panjang ruas garis seperti halnya refleksi terhadap garis lurus.</p>
  </details>
  <details>
  <summary><h3>B. Titik Pusat Inversi dan Penambahan Titik Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi ketakterdefinisan bayangan titik pusat $O$ dengan memperluas bidang Euklides menjadi bidang inversif melalui satu titik tak hingga $\infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan titik pusat $O$ tidak memiliki bayangan di bidang Euklides biasa dan fungsi titik $\infty$ sebagai pasangannya.</p>
  <h4>Poin bahasan</h4><p>Perilaku $OP' = R^2 / OP$ saat $OP \to 0$; titik tak hingga tunggal $\infty$; perluasan bidang $\widehat{\mathbb{R}}^2 = \mathbb{R}^2 \cup \{\infty\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena jarak bayangan $OP' = \frac{R^2}{OP}$ membesar tanpa batas ketika $P \to O$, bidang Euklides diperluas dengan satu titik tak hingga $\infty$ sehingga pusat $O$ dipetakan ke $\infty$ dan $\infty$ dipetakan kembali ke $O$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan domain: (1) pastikan $P \neq O$ sebelum memakai rumus $OP' = R^2/OP$; (2) jika suatu kurva melewati $O$, tandai bahwa bayangannya akan memanjang menuju $\infty$ (membentuk garis tak terbatas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $R = 4\text{ cm}$, titik $P_1$ berjarak $0{,}1\text{ cm}$ dari $O$ terpetakan sejauh $OP_1' = 16/0{,}1 = 160\text{ cm}$, dan titik $P_2$ berjarak $0{,}01\text{ cm}$ terpetakan sejauh $1.600\text{ cm}$. Latihan: Ke mana arah bayangan titik yang bergerak sangat jauh ($OP = 10.000\text{ cm}$) terhadap $R = 4\text{ cm}$? Kunci: Mendekati pusat $O$ dengan jarak $OP' = 16/10.000 = 0{,}0016\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan konsep titik tak hingga tunggal bidang inversif (berbeda dari garis tak hingga pada geometri proyektif). (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan mengapa lingkaran melalui $O$ berubah menjadi garis lurus pada Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa bayangan titik pusat $O$ adalah $O$ sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Hasil Kali Jarak Tetap $OP \cdot OP' = R^2$</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat kolinearitas dan kesamaan arah sinar pada definisi jarak transformasi inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi dan jarak bayangan suatu titik dengan memanfaatkan relasi $OP \cdot OP' = R^2$.</p>
  <h4>Poin bahasan</h4><p>Syarat sinar searah ($\overrightarrow{OP}$ dan $\overrightarrow{OP'}$); hubungan resiprokal $OP' = R^2 / OP$; perhitungan jarak $PP'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bayangan inversi dari $P \neq O$ terhadap $\omega(O, R)$ adalah titik unik $P'$ yang terletak pada sinar $\overrightarrow{OP}$ (di sisi yang sama dari $O$) sedemikian hingga $OP \cdot OP' = R^2$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: (1) pastikan $P'$ berada pada sinar yang sama dengan $P$ dari $O$; (2) hitung $OP' = \frac{R^2}{OP}$; (3) bila diminta jarak antar-titik asal dan bayangan, gunakan $PP' = |OP - OP'|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui $R = 12\text{ cm}$ dan $OP = 9\text{ cm}$. Maka $OP' = \frac{12^2}{9} = \frac{144}{9} = 16\text{ cm}$, sehingga jarak $PP' = 16 - 9 = 7\text{ cm}$. Latihan: Jika $OP = 20\text{ cm}$ dengan lingkaran acuan berjari-jari $10\text{ cm}$, hitunglah $OP'$ dan jarak $PP'$! Kunci: $OP' = 100/20 = 5\text{ cm}$, sehingga $PP' = 20 - 5 = 15\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penentuan jarak radial titik tunggal terhadap pusat $O$. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Merupakan rumus inti yang dipakai di seluruh Bab 1–7 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan $P'$ pada arah berlawanan dari $O$ atau mengira $OP + OP' = 2R$.</p>
  </details>
  <details>
  <summary><h3>D. Pertukaran Titik Dalam-Luar dan Titik Tetap pada Keliling</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemetaan dua arah antara interior cakram ($OP \lt R$) dan eksterior ($OP \gt R$) serta himpunan titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi letak daerah hasil suatu himpunan titik (di dalam, di luar, atau tepat pada lingkaran acuan).</p>
  <h4>Poin bahasan</h4><p>Pemetaan interior ke eksterior dan sebaliknya; pembalikan urutan kedekatan dari $O$; seluruh titik pada $\omega$ bersifat tetap titik demi titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $0 \lt OP \lt R$, maka $OP' = R^2/OP \gt R$ (berada di luar $\omega$); jika $OP \gt R$, maka $0 \lt OP' \lt R$ (berada di dalam $\omega$); dan jika $OP = R$, maka $P' = P$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi daerah: (1) bandingkan $OP$ dengan $R$; (2) untuk daerah cincin $r_1 \le OP \le r_2$, bayangannya berupa cincin $\frac{R^2}{r_2} \le OP' \le \frac{R^2}{r_1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terhadap lingkaran acuan $R = 10\text{ cm}$, daerah cincin $2\text{ cm} \le OP \le 5\text{ cm}$ (di dalam lingkaran) terpetakan ke cincin luar $20\text{ cm} \le OP' \le 50\text{ cm}$. Latihan: Jika sebuah titik bergerak menjauhi $O$ dari jarak $3\text{ cm}$ ke $6\text{ cm}$ ($R = 6\text{ cm}$), bagaimana pergerakan bayangannya? Kunci: Bayangannya bergerak mendekati lingkaran acuan dari luar ($OP' = 12\text{ cm}$) menuju tepi lingkaran ($OP' = 6\text{ cm}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemetaan daerah konsentris dan klasifikasi titik dalam-luar. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1C dan mendasari pemetaan kurva tertutup pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira daerah cakram penuh di dalam lingkaran acuan tetap berukuran terbatas setelah diinversi (padahal meluas ke seluruh bagian luar hingga $\infty$).</p>
  </details>
  <details>
  <summary><h3>E. Sifat Involusi Inversi $(P')' = P$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa menerapkan inversi dua kali berturut-turut terhadap lingkaran acuan yang sama mengembalikan setiap titik ke posisi semula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat involusi inversi dan memanfaatkannya untuk membalik arah soal pemetaan garis-lingkaran.</p>
  <h4>Poin bahasan</h4><p>Inversi sebagai transformasi berorde dua ($I \circ I = \text{Id}$); simetri dua arah antara objek dan bayangan; penggunaan involusi untuk mereduksi pembuktian.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi $I_{\omega}$ bersifat involutif apabila $I_{\omega}(I_{\omega}(P)) = P$ untuk setiap $P \in \widehat{\mathbb{R}}^2$, karena $(P')'$ tetap berada pada sinar $\overrightarrow{OP}$ dan memenuhi $OP'' = \frac{R^2}{OP'} = \frac{R^2}{R^2/OP} = OP$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemanfaatan involusi: (1) jika objek $A$ memetakan ke $B$, maka inversi terhadap $\omega$ yang sama otomatis memetakan $B$ kembali ke $A$; (2) cukup buktikan satu arah pemetaan untuk memperoleh arah kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena inversi memetakan garis lurus yang tidak melalui $O$ menjadi lingkaran yang melalui $O$, maka menurut sifat involusi, lingkaran yang melalui $O$ pasti terpetakan kembali menjadi garis lurus tersebut. Latihan: Buktikan secara aljabar bahwa jika $P$ berjarak $OP = \frac{3}{4}R$, penerapan inversi dua kali berturut-turut menghasilkan jarak $\frac{3}{4}R$! Kunci: $OP' = \frac{R^2}{(3/4)R} = \frac{4}{3}R$, lalu $OP'' = \frac{R^2}{(4/3)R} = \frac{3}{4}R$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada komposisi dua inversi terhadap lingkaran acuan yang identik; komposisi dua inversi berbeda dibahas pada Bab 2D. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Mempermudah transisi antara Bab 3 (garis ke lingkaran) dan Bab 4A (lingkaran melalui $O$ ke garis).</p>
  <h4>Kesalahan umum</h4><p>Mengira komposisi dua inversi terhadap dua lingkaran yang berbeda juga selalu menghasilkan transformasi identitas.</p>
  </details>
  <details>
  <summary><h3>F. Inversi dalam Koordinat Kartesius</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus aljabar koordinat bayangan $(x', y')$ untuk inversi terhadap lingkaran berpusat di titik asal $(0,0)$ maupun di $(x_0, y_0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat titik hasil inversi secara analitik pada bidang Kartesius.</p>
  <h4>Poin bahasan</h4><p>Representasi vektor $\overrightarrow{OP'} = \frac{R^2}{\|\overrightarrow{OP}\|^2}\overrightarrow{OP}$; rumus pusat $(0,0)$; pergeseran untuk pusat $(x_0, y_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Terhadap lingkaran berpusat di $(0,0)$ dan berjari-jari $R$, bayangan titik $P(x, y) \neq (0,0)$ adalah $P'(x', y') = \left(\frac{R^2 x}{x^2 + y^2},\; \frac{R^2 y}{x^2 + y^2}\right)$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koordinat: (1) jika pusat di $(x_0, y_0)$, hitung $\Delta x = x - x_0$ dan $\Delta y = y - y_0$; (2) hitung kuadrat jarak $d^2 = \Delta x^2 + \Delta y^2$; (3) tentukan $x' = x_0 + \frac{R^2 \Delta x}{d^2}$ dan $y' = y_0 + \frac{R^2 \Delta y}{d^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inversikan titik $P(3, 4)$ terhadap lingkaran $x^2 + y^2 = 100$ ($R = 10$). Diperoleh $x^2 + y^2 = 25$, sehingga $x' = \frac{100 \times 3}{25} = 12$ dan $y' = \frac{100 \times 4}{25} = 16$, yakni $P'(12, 16)$. Latihan: Tentukan bayangan titik $Q(4, 2)$ terhadap lingkaran berpusat di $(1, -2)$ dan berjari-jari $R = 5$! Kunci: $\Delta x = 3, \Delta y = 4 \Rightarrow d^2 = 25$, sehingga $Q' = \left(1 + \frac{25(3)}{25},\; -2 + \frac{25(4)}{25}\right) = (4, 2)$ (tetap karena $Q$ berada pada lingkaran!).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada koordinat real $\mathbb{R}^2$; notasi bilangan kompleks $w = R^2/\bar{z}$ hanya disebut sekilas tanpa analisis kompleks lanjut. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri sintetik Bab 1C dengan perhitungan analitik.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $d = \sqrt{x^2 + y^2}$ alih-alih $d^2 = x^2 + y^2$ saat mencari vektor satuan dikalikan $R^2/d$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sifat Dasar Inversi Titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji perilaku pasangan titik di bawah inversi—kesebangunan segitiga kunci $\triangle OAB \sim \triangle OB'A'$, rumus jarak antar-bayangan, dan kaitan komposisi inversi dengan dilatasi.</p>
  <details>
  <summary><h3>A. Pengawetan Sinar dari Pusat Inversi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa setiap berkas sinar yang berpangkal di pusat $O$ bersifat invarian sebagai satu garis utuh (meski tidak titik demi titik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan invarian himpunan (garis melalui $O$ tetap menjadi garis itu sendiri) dari invarian titik demi titik.</p>
  <h4>Poin bahasan</h4><p>Pemetaan sinar $\overrightarrow{OP}$ ke dirinya sendiri; pengurutan terbalik jarak titik-titik kolinear dengan $O$; sudut antar-sinar dari $O$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika garis $\ell$ melewati pusat inversi $O$, maka untuk setiap $P \in \ell \setminus \{O\}$, bayangan $P'$ juga terletak pada sinar yang sama di $\ell$, sehingga $\ell' = \ell$ secara keseluruhan (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penelusuran urutan: (1) untuk tiga titik berurutan $O, A, B$ pada satu sinar dengan $0 \lt OA \lt OB$, urutannya berbalik menjadi $0 \lt OB' \lt OA'$; (2) sudut pusat $\angle AOB$ sama persis dengan $\angle B'OA'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik $A$ ($OA = 2\text{ cm}$) dan $B$ ($OB = 8\text{ cm}$) berada pada sinar yang sama dengan $R = 4\text{ cm}$. Bayangannya adalah $OA' = 16/2 = 8\text{ cm}$ dan $OB' = 16/8 = 2\text{ cm}$, sehingga $B'$ kini lebih dekat ke $O$ daripada $A'$. Latihan: Jika titik $M$ adalah titik tengah ruas $AB$ pada sinar dari $O$ ($OA = 3, OB = 9, R = 6$), apakah $M'$ merupakan titik tengah ruas $A'B'$? Kunci: Bukan! $OM = 6 \Rightarrow OM' = 6$, sedangkan $OA' = 12, OB' = 4$, yang titik tengahnya berjarak $8 \neq 6$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada titik-titik yang terletak pada garis melalui pusat $O$. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat pembuktian kesebangunan pada Subbab 2B dan perilaku garis pada Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Mengira inversi mempertahankan titik tengah (<em>midpoint</em>) segmen garis.</p>
  </details>
  <details>
  <summary><h3>B. Kesebangunan Segitiga $\triangle OAB \sim \triangle OB'A'$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema fundamental inversi mengenai kesebangunan segitiga yang dibentuk oleh pusat $O$ dan dua titik tak kolinear beserta bayangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\triangle OAB \sim \triangle OB'A'$ berdasarkan kriteria Sisi-Sudut-Sisi (S-Sd-S) dan menuliskan pasangan sudut yang sama.</p>
  <h4>Poin bahasan</h4><p>Kesamaan rasio $\frac{OA}{OB'} = \frac{OB}{OA'}$; sudut apit bersama $\angle AOB = \angle B'OA'$; pertukaran urutan titik sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A'$ dan $B'$ adalah bayangan inversi dari $A$ dan $B$ terhadap $\omega(O, R)$ (dengan $O, A, B$ tidak segaris), maka dari $OA \cdot OA' = OB \cdot OB' = R^2$ diperoleh $\frac{OA}{OB'} = \frac{OB}{OA'}$ dan $\angle AOB = \angle B'OA'$, sehingga $\triangle OAB \sim \triangle OB'A'$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi sudut sama: (1) pastikan urutan titik sudut dibalik ($A \leftrightarrow B'$, $B \leftrightarrow A'$); (2) simpulkan $\angle OAB = \angle OB'A'$ dan $\angle OBA = \angle OA'B'$; (3) amati bahwa keempat titik $A, B, B', A'$ bersifat konsiklik (sebuah segi empat tali busur).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\triangle OAB$ dengan $\angle OAB = 50^\circ$ dan $\angle OBA = 70^\circ$, bayangan inversinya memenuhi $\angle OB'A' = 50^\circ$ dan $\angle OA'B' = 70^\circ$. Latihan: Jelaskan mengapa empat titik $A, B, B', A'$ (yang tidak kolinear) selalu terletak pada satu lingkaran! Kunci: Karena $\angle OAB = \angle OB'A'$, sudut luar segi empat $ABB'A'$ di $B'$ sama dengan sudut dalam berseberangan di $A$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembuktian kesebangunan S-Sd-S dan konsekuensi sudutnya; aplikasi ke pengawetan sudut kurva dibahas di Bab 7. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Teorema sentral yang menurunkan rumus jarak (Bab 2C), bayangan garis (Bab 3B), dan sifat konformal (Bab 7B).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan kesebangunan sebagai $\triangle OAB \sim \triangle OA'B'$ tanpa membalik urutan $A'$ dan $B'$.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Jarak Bayangan $A'B'$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus panjang segmen penghubung dua titik bayangan langsung dari kesebangunan $\triangle OAB \sim \triangle OB'A'$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak antara dua titik bayangan $A'B'$ tanpa harus mencari koordinat keduanya secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Proporsi sisi $\frac{A'B'}{AB} = \frac{OA'}{OB} = \frac{R^2}{OA \cdot OB}$; sifat simetri bentuk rumus terhadap $A$ dan $B$.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan kesebangunan $\triangle OAB \sim \triangle OB'A'$, jarak antara dua titik bayangan $A'$ dan $B'$ memenuhi $A'B' = \frac{R^2}{OA \cdot OB} \cdot AB$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan jarak: (1) ukur atau tentukan jarak $OA$, $OB$, dan $AB$; (2) kalikan $AB$ dengan faktor $\frac{R^2}{OA \cdot OB}$; (3) verifikasi bahwa rumus juga tetap berlaku secara aljabar ketika $O, A, B$ segaris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui $R = 6\text{ cm}$, $OA = 4\text{ cm}$, $OB = 9\text{ cm}$, dan $AB = 7\text{ cm}$. Maka jarak bayangannya adalah $A'B' = \frac{36}{4 \times 9} \times 7 = 7\text{ cm}$ (kebetulan sama karena $OA \cdot OB = R^2$!). Latihan: Jika $R = 10\text{ cm}$, $OA = 5\text{ cm}$, $OB = 8\text{ cm}$, dan $AB = 6\text{ cm}$, berapakah panjang $A'B'$? Kunci: $A'B' = \frac{100}{5 \times 8} \times 6 = 2{,}5 \times 6 = 15\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perhitungan jarak antara pasangan titik terhingga ($A, B \neq O$). (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam pembuktian Teorema Ptolemeus melalui inversi pada Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio $A'B'/AB$ hanya bergantung pada $R$ dan $AB$, padahal sangat bergantung pada jarak kedua titik ke pusat $O$.</p>
  </details>
  <details>
  <summary><h3>D. Komposisi Dua Inversi Konsentris sebagai Dilatasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan inversi dengan dilatasi (Buku 20) dengan membuktikan bahwa dua inversi berpusat sama dengan jari-jari berbeda menghasilkan dilatasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor skala dilatasi hasil komposisi dua inversi terhadap lingkaran-lingkaran sepusat.</p>
  <h4>Poin bahasan</h4><p>Komposisi $I_2 \circ I_1$ pada lingkaran $\omega_1(O, R_1)$ diikuti $\omega_2(O, R_2)$; faktor skala $k = (R_2 / R_1)^2$; ketidakkomutatifan komposisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $P'$ adalah inversi $P$ terhadap $\omega_1(O, R_1)$ dan $P''$ adalah inversi $P'$ terhadap $\omega_2(O, R_2)$ dengan pusat sama $O$, maka $OP'' = \frac{R_2^2}{R_1^2/OP} = \left(\frac{R_2}{R_1}\right)^2 OP$, yakni dilatasi berpusat di $O$ dengan faktor skala $k = \left(\frac{R_2}{R_1}\right)^2 \gt 0$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan hasil komposisi: (1) pastikan kedua lingkaran memiliki pusat $O$ yang identik; (2) perhatikan urutan penerapan ($I_1$ lalu $I_2$); (3) hitung faktor dilatasi $k = (R_{\text{kedua}} / R_{\text{pertama}})^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik $P$ berjarak $5\text{ cm}$ dari $O$ diinversikan terhadap lingkaran $R_1 = 4\text{ cm}$ lalu terhadap lingkaran sepusat $R_2 = 8\text{ cm}$. Diperoleh $k = (8/4)^2 = 4$, sehingga $OP'' = 4 \times 5 = 20\text{ cm}$. Latihan: Bagaimana hasil jika urutannya dibalik ($R_2 = 8\text{ cm}$ terlebih dahulu, lalu $R_1 = 4\text{ cm}$)? Kunci: Menjadi dilatasi dengan faktor skala $k = (4/8)^2 = 1/4$, sehingga $OP'' = 1{,}25\text{ cm}$ (tidak komutatif!).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada komposisi dua inversi konsentris; teori dilatasi umum merujuk pada Buku 20. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 20 (Dilatasi) dengan Bab 2 Buku 21.</p>
  <h4>Kesalahan umum</h4><p>Menyangka hasil komposisi dua inversi konsentris bersifat komutatif atau memiliki faktor skala $R_2/R_1$ (tanpa kuadrat).</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan Segmen, Sudut, dan Bangun Sederhana Titik demi Titik</h3></summary>
  <p><strong>Catatan:</strong> Melatih intuisi visual dengan memetakan simpul-simpul segitiga atau persegi dan mengamati perubahan ruas lurus menjadi busur lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan bentuk bayangan poligon sederhana di bawah inversi sebelum melakukan konstruksi penuh.</p>
  <h4>Poin bahasan</h4><p>Pemetaan titik-titik sampel pada sisi persegi/segitiga; sifat kelengkungan sisi yang tidak mengarah ke pusat $O$; pelestarian sudut di titik simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena ruas garis $AB$ yang tidak segaris dengan $O$ menjadi bagian dari busur lingkaran melalui $O$ (Bab 3B), bayangan sebuah poligon yang tidak memiliki sisi mengarah ke $O$ berbentuk kurva tertutup yang dibatasi oleh busur-busur lingkaran (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sketsa titik demi titik: (1) inversikan setiap titik sudut poligon; (2) inversikan minimal satu titik tengah pada setiap sisi (ingat titik tengah tidak menjadi titik tengah busur); (3) hubungkan ketiga titik bayangan tiap sisi dengan busur lingkaran yang melengkung melalui $O$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lingkaran acuan $R = 6$, segmen horizontal $y = 3$ dari $A(-3, 3)$ ke $B(3, 3)$ melalui $M(0, 3)$ memiliki bayangan $A'(-6, 6)$, $M'(0, 12)$, dan $B'(6, 6)$, yang ternyata membentuk busur lingkaran berpusat di $(0, 6)$ berjari-jari $6$ (bukan segmen lurus $y = 6$). Latihan: Titik-titik $A(2, 0)$ dan $B(0, 2)$ diinversikan terhadap $x^2 + y^2 = 4$ ($R = 2$), demikian pula titik tengahnya $M(1, 1)$. Tentukan $A', B', M'$ dan cek apakah mereka segaris! Kunci: $A'(2,0)$, $B'(0,2)$, dan $M'(2, 2)$—tidak segaris, melainkan membentuk busur lingkaran melalui $(0,0)$.</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif pemetaan segmen sebelum teori lengkap garis (Bab 3) dan lingkaran (Bab 4). (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menjembatani inversi titik tunggal (Bab 1–2) ke inversi garis utuh (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan titik-titik sudut bayangan poligon dengan ruas garis lurus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Inversi Garis Menjadi Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas secara tuntas transformasi garis lurus di bawah inversi—baik garis yang melewati pusat $O$ maupun garis umum yang berubah menjadi lingkaran melalui $O$.</p>
  <details>
  <summary><h3>A. Garis Melalui Pusat Inversi Tetap Menjadi Dirinya Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kasus khusus garis yang melewati pusat inversi $O$ sebagai satu-satunya kelas garis yang tetap lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan bahwa garis $\ell$ yang melalui $O$ tidak melengkung setelah diinversikan, sekaligus memahami pertukaran titik-titiknya.</p>
  <h4>Poin bahasan</h4><p>Invarian himpunan $\ell \setminus \{O\} \cup \{\infty\}$; perilaku dua sinar berlawanan dari $O$; kasus garis menyinggung vs memotong $\omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu garis lurus $\ell$ terpetakan menjadi garis lurus lagi di bawah inversi terhadap $\omega(O, R)$ jika dan hanya jika $O \in \ell$, dengan $O$ bertukar tempat dengan titik $\infty$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) uji apakah koordinat atau garis melewati $O$; (2) jika ya, nyatakan $\ell' = \ell$; (3) catat bahwa dua titik tetap pada $\ell$ adalah dua titik potongnya dengan lingkaran acuan $\omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis $y = 2x$ melewati pusat inversi $O(0,0)$ sehingga bayangannya terhadap lingkaran $x^2 + y^2 = 25$ tetap garis $y = 2x$. Latihan: Untuk garis $3x - 4y = 0$ dan lingkaran acuan $x^2 + y^2 = 100$, titik mana sajakah pada garis yang tidak berpindah tempat? Kunci: Dua titik potong garis dengan lingkaran, yaitu $(8, 6)$ dan $(-8, -6)$.</p>
  <h4>Batas Cakupan</h4><p>Khusus garis yang melalui pusat $O$. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Memperdalam sifat sinar pada Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis yang melalui $O$ tetap invarian secara titik demi titik (padahal semua titik selain yang berjarak $R$ berpindah).</p>
  </details>
  <details>
  <summary><h3>B. Garis Tidak Melalui Pusat Menjadi Lingkaran Melalui Pusat $O$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap garis lurus yang tidak melewati pusat $O$ berubah menjadi lingkaran yang tepat melewati $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara geometris bahwa bayangan garis $\ell$ ($O \notin \ell$) adalah lingkaran berdiameter $OA'$.</p>
  <h4>Poin bahasan</h4><p>Kaki tegak lurus $A$ dari $O$ ke $\ell$; kesebangunan $\triangle OAB \sim \triangle OB'A'$; sudut keliling $\angle OB'A' = 90^\circ$ (Teorema Thales).</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $\ell$ garis tidak melalui $O$ dan $A \in \ell$ adalah kaki garis tegak lurus dari $O$ ke $\ell$ ($\angle OAB = 90^\circ$ untuk sembarang $B \in \ell \setminus \{A\}$). Dari $\triangle OAB \sim \triangle OB'A'$, diperoleh $\angle OB'A' = \angle OAB = 90^\circ$, sehingga seluruh $B'$ terletak pada lingkaran berdiameter $OA'$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembuktian dan sketsa: (1) tarik garis tegak lurus dari $O$ ke $\ell$, tandai kaki $A$; (2) cari bayangan $A'$ dengan $OA' = R^2/OA$; (3) gambar lingkaran dengan diameter ruas $OA'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran acuan berjari-jari $R = 6\text{ cm}$ berpusat di $O(0,0)$. Garis $x = 3$ memiliki kaki tegak lurus $A(3, 0)$, sehingga $A'$ berada di $(12, 0)$. Lingkaran bayangannya berdiameter ruas $(0,0)$–$(12,0)$, yakni berpusat di $(6,0)$ dengan jari-jari $6\text{ cm}$. Latihan: Tentukan persamaan lingkaran bayangan garis $y = 4$ terhadap $x^2 + y^2 = 16$! Kunci: $A(0,4) \to A'(0,4)$, diameter dari $(0,0)$ ke $(0,4)$, pusat $(0,2)$ dan jari-jari $2$: $x^2 + (y-2)^2 = 4$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bukti Thales dan penentuan persamaan/pusat lingkaran bayangan garis. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung kesebangunan Bab 2B ke himpunan tak hingga titik pada garis.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pusat lingkaran bayangan adalah titik $A'$ itu sendiri (padahal $A'$ adalah ujung diameter, sehingga pusatnya di titik tengah $OA'$).</p>
  </details>
  <details>
  <summary><h3>C. Diameter dan Pusat Lingkaran Bayangan ($d = R^2 / h$)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan posisi pusat dan ukuran jari-jari lingkaran bayangan berdasarkan jarak tegak lurus $h$ garis asal ke pusat inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jari-jari dan letak pusat lingkaran bayangan garis $ax + by + c = 0$ secara cepat.</p>
  <h4>Poin bahasan</h4><p>Jarak garis ke pusat $h = OA$; diameter lingkaran hasil $d = R^2 / h$; jari-jari $r' = \frac{R^2}{2h}$; arah vektor pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk garis $\ell$ berjarak tegak lurus $h \gt 0$ dari pusat inversi $O$, lingkaran bayangannya $\ell'$ melewati $O$, menyinggung garis sejajar $\ell$ yang melalui $O$, serta memiliki jari-jari $r' = \frac{R^2}{2h}$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analitik garis $ax + by + c = 0$ (pusat di asal, $c \neq 0$): (1) substitusikan $(x, y) = \frac{R^2(x', y')}{x'^2 + y'^2}$ ke persamaan garis; (2) kalikan seluruhnya dengan $x'^2 + y'^2$; (3) susun menjadi $c(x'^2 + y'^2) + a R^2 x' + b R^2 y' = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis $3x + 4y = 25$ berjarak $h = \frac{25}{\sqrt{3^2+4^2}} = 5$ dari pusat $O(0,0)$. Terhadap lingkaran $x^2 + y^2 = 100$ ($R = 10$), lingkaran bayangannya berjari-jari $r' = \frac{100}{2(5)} = 10$, dan persamaannya $-25(x^2+y^2) + 300x + 400y = 0 \iff (x - 6)^2 + (y - 8)^2 = 100$. Latihan: Hitung jari-jari lingkaran bayangan garis $x + y = 4$ terhadap $x^2 + y^2 = 8$! Kunci: $h = 4/\sqrt{2} = 2\sqrt{2}$, sehingga $r' = \frac{8}{2(2\sqrt{2})} = \sqrt{2}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rumus jarak $h$ dan penurunan aljabar persamaan lingkaran bayangan. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Memperkuat Subbab 3B dengan metode analitik langsung.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $R^2/h$ dengan $2$ sehingga mengira $R^2/h$ adalah jari-jari (padahal itu diameter).</p>
  </details>
  <details>
  <summary><h3>D. Kasus Garis Menyinggung Lingkaran Acuan ($h = R$)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji konfigurasi khusus ketika garis asal tepat menyinggung lingkaran acuan $\omega$ di satu titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sifat persinggungan antara lingkaran acuan dan lingkaran bayangan dari garis singgung.</p>
  <h4>Poin bahasan</h4><p>Jarak $h = R \Rightarrow r' = R/2$; persinggungan dalam di titik singgung $A = A'$; pembagian ruang oleh garis singgung.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila garis $\ell$ menyinggung $\omega(O, R)$ di titik $A$ ($h = R$), maka $A' = A$, dan lingkaran bayangannya $\ell'$ berdiameter $OA$ (jari-jari $R/2$) serta menyinggung di dalam lingkaran $\omega$ di titik $A$ dan melalui pusat $O$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: (1) periksa apakah $h = R$; (2) tandai titik singgung $A$ sebagai titik tetap; (3) gambar lingkaran berdiameter $OA$ seluruhnya di dalam cakram $\omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran acuan $x^2 + y^2 = 64$ ($R = 8$) disinggung oleh garis $x = 8$ di $(8, 0)$. Bayangan garis $x = 8$ adalah lingkaran $(x - 4)^2 + y^2 = 16$ berjari-jari $4$ yang menyinggung di dalam di $(8, 0)$ dan menyentuh $(0, 0)$. Latihan: Di manakah posisi semua titik garis singgung $y = -6$ terhadap $x^2 + y^2 = 36$ setelah diinversi? Kunci: Seluruhnya masuk ke keliling lingkaran $x^2 + (y+3)^2 = 9$ (di dalam cakram $\omega$, kecuali titik tetap $(0, -6)$).</p>
  <h4>Batas Cakupan</h4><p>Khusus kasus $h = R$; kasus memotong ($h \lt R$) dibahas pada Subbab 3E. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh paling sederhana dari pengawetan persinggungan (Bab 7D).</p>
  <h4>Kesalahan umum</h4><p>Mengira garis singgung memotong lingkaran bayangannya, padahal keduanya bersinggungan dalam di titik singgung asal.</p>
  </details>
  <details>
  <summary><h3>E. Garis Memotong Lingkaran Acuan pada Dua Titik Tetap ($h \lt R$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis inversi garis tali busur yang memotong lingkaran acuan di dua titik $P_1, P_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak titik-titik potong tetap dan perubahan busur tali busur di dalam cakram vs sinar luar di luar cakram.</p>
  <h4>Poin bahasan</h4><p>Titik potong $P_1, P_2$ tetap invarian; bagian tali busur di dalam $\omega$ terpetakan ke busur besar di luar $\omega$; dua sinar di luar $\omega$ terpetakan ke busur kecil melalui $O$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika garis $\ell$ berjarak $h \lt R$ dari $O$, ia memotong $\omega$ di dua titik tetap $P_1, P_2$. Lingkaran bayangannya $\ell'$ berjari-jari $r' = \frac{R^2}{2h} \gt \frac{R}{2}$ dan melewati tiga titik sekaligus: $O$, $P_1$, dan $P_2$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelacakan segmen: (1) tentukan dua titik potong $P_1, P_2$ dengan $\omega$; (2) bagian ruas $P_1 P_2$ (di dalam $\omega$) terpetakan ke busur $\ell'$ di luar $\omega$; (3) kedua ekor sinar luar terpetakan ke busur $P_1 O P_2$ di dalam $\omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran acuan $x^2 + y^2 = 25$ ($R = 5$) dipotong garis $x = 3$ ($h = 3$) di $P_1(3, 4)$ dan $P_2(3, -4)$. Lingkaran bayangannya melewati $(0,0), (3,4), (3,-4)$ dengan pusat $(25/6, 0)$ dan jari-jari $25/6 \approx 4{,}17$. Latihan: Ke mana bayangan titik $(3, 0)$ pada ruas tali busur $P_1 P_2$? Kunci: Ke titik $(25/3, 0) \approx (8{,}33;\; 0)$, tepat di bagian busur terluar di luar lingkaran acuan.</p>
  <h4>Batas Cakupan</h4><p>Khusus kasus tali busur ($0 \lt h \lt R$). (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman bagaimana tali busur berpotongan menjadi lingkaran pada konstruksi Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Mengira bagian tali busur di dalam lingkaran acuan tetap berada di dalam lingkaran acuan setelah diinversi.</p>
  </details>
  <details>
  <summary><h3>F. Pemetaan Berkas Garis Sejajar Menjadi Lingkaran Bersinggungan</h3></summary>
  <p><strong>Catatan:</strong> Mengamati fenomena geometris saat sekelompok garis sejajar diinversi menjadi keluarga lingkaran yang semuanya bersinggungan di pusat $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa garis-garis sejajar tidak tetap sejajar setelah diinversi, melainkan bersinggungan di satu titik $O$.</p>
  <h4>Poin bahasan</h4><p>Titik $\infty$ sebagai titik temu bersama garis sejajar; garis singgung bersama di $O$; penyusutan jari-jari lingkaran saat garis asal makin jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga garis sejajar $\ell_k$ (dengan arah vektor normal sama dan jarak berbeda $h_k \gt 0$) terpetakan menjadi keluarga lingkaran koaksial yang semuanya melewati $O$ dan memiliki garis singgung bersama di $O$ sejajar dengan $\ell_k$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur visualisasi berkas: (1) gambar garis acuan $\ell_0$ melalui $O$ sejajar keluarga garis; (2) semua lingkaran bayangan menyinggung $\ell_0$ tepat di $O$; (3) makin besar jarak $h_k$, makin kecil jari-jari $r'_k = \frac{R^2}{2h_k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga garis horizontal $y = 2$, $y = 4$, dan $y = 8$ diinversikan terhadap $x^2 + y^2 = 16$ ($R=4$). Ketiganya berubah menjadi tiga lingkaran yang menyinggung sumbu-$x$ di $(0,0)$, masing-masing berpusat di $(0,4)$, $(0,2)$, dan $(0,1)$ dengan jari-jari $4$, $2$, dan $1$. Latihan: Jika ada garis keempat $y = -4$, di mana letak lingkaran bayangannya? Kunci: Di bawah sumbu-$x$, berpusat di $(0, -2)$ dan berjari-jari $2$, tetap menyinggung sumbu-$x$ di $(0,0)$.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual berkas lingkaran koaksial bersinggungan tanpa membahas berkas eliptik/hiperbolik umum. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan peran titik $\infty$ (Bab 1B) secara visual pada keluarga garis sejajar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua garis sejajar akan menghasilkan dua lingkaran yang saling lepas setelah diinversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Inversi Lingkaran Menjadi Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi teori pemetaan lingkaran secara menyeluruh—mulai dari lingkaran yang melalui pusat inversi hingga lingkaran umum yang tidak melalui pusat inversi serta lingkaran ortogonal.</p>
  <details>
  <summary><h3>A. Lingkaran Melalui Pusat Inversi Menjadi Garis Lurus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan arah kebalikan dari Bab 3B bahwa lingkaran yang melewati $O$ berubah menjadi garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan persamaan dan letak garis lurus hasil inversi lingkaran yang melewati pusat $O$.</p>
  <h4>Poin bahasan</h4><p>Titik antipodal diameter $A$ dari $O$; bayangan $A'$ sebagai kaki tegak lurus garis hasil; arah garis tegak lurus diameter $OA$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah lingkaran $C$ melewati pusat inversi $O$ dengan diameter $OA$ (panjang $d = 2r$), maka bayangan inversinya terhadap $\omega(O, R)$ adalah garis lurus $\ell'$ yang tegak lurus terhadap $OA$ dan melalui titik $A'$ di sinar $\overrightarrow{OA}$ dengan $OA' = \frac{R^2}{d}$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: (1) pastikan lingkaran $C$ benar-benar melewati $O$ (jarak pusat ke $O$ tepat sama dengan jari-jari $r$); (2) temukan ujung diameter $A$ yang berseberangan dengan $O$ ($OA = 2r$); (3) tentukan $A'$ dengan $OA' = R^2/(2r)$ dan tarik garis tegak lurus $OA$ di $A'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran $(x - 3)^2 + y^2 = 9$ melewati $O(0,0)$ dengan ujung diameter di $A(6, 0)$. Terhadap $x^2 + y^2 = 36$ ($R = 6$), $OA' = 36/6 = 6$, sehingga bayangannya adalah garis vertikal $x = 6$. Latihan: Tentukan bayangan lingkaran $x^2 + (y - 5)^2 = 25$ terhadap $x^2 + y^2 = 50$ ($R^2 = 50$)! Kunci: Ujung diameter di $A(0, 10)$, maka $OA' = 50/10 = 5$, menghasilkan garis horizontal $y = 5$.</p>
  <h4>Batas Cakupan</h4><p>Khusus lingkaran yang melalui pusat $O$. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Merupakan kebalikan involutif langsung dari Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak pusat lingkaran ke $O$ ($r$) alih-alih panjang diameter ($2r$) saat menentukan posisi garis hasil.</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran Tidak Melalui Pusat Tetap Menjadi Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa lingkaran yang tidak melewati $O$ dipetakan menjadi lingkaran lagi dengan memanfaatkan kesebangunan dan homothety (dilatasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa lingkaran yang tidak melalui $O$ tetap menjadi lingkaran, bukan elips atau kurva lain.</p>
  <h4>Poin bahasan</h4><p>Garis potong dari $O$ menembus lingkaran di $P$ dan $Q$; kuasa tetap $OP \cdot OQ = \Pi(O)$; faktor dilatasi $R^2 / \Pi(O)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $C$ lingkaran yang tidak melalui $O$, dan sinar dari $O$ memotong $C$ di $P$ dan $Q$. Karena hasil kali $OP \cdot OQ = \Pi(O)$ konstan dan $OP \cdot OP' = R^2$, maka $\frac{OP'}{OQ} = \frac{R^2}{\Pi(O)}$ bernilai konstan! Artinya $C'$ merupakan hasil dilatasi $C$ berpusat di $O$ dengan faktor $\frac{R^2}{\Pi(O)}$, sehingga $C'$ pasti berupa lingkaran (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembuktian dilatasi: (1) pastikan $O \notin C$ agar $\Pi(O) = d^2 - r^2 \neq 0$; (2) identifikasi pasangan titik antihomolog $P'$ dan $Q$ pada satu sinar; (3) simpulkan $C'$ sebangun dan homotetik dengan $C$ terhadap pusat $O$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran berpusat di $M(5,0)$ berjari-jari $r = 3$ memiliki $\Pi(O) = 5^2 - 3^2 = 16$. Terhadap $\omega(O, 8)$ ($R^2 = 64$), lingkaran bayangan $C'$ identik dengan hasil dilatasi $C$ terhadap $O$ sebesar $k = 64/16 = 4$, yakni lingkaran berjari-jari $4 \times 3 = 12$ dan berpusat di $4 \times (5, 0) = (20, 0)$. Latihan: Apakah garis singgung dari $O$ ke $C$ juga menyinggung $C'$? Kunci: Ya, karena $C'$ merupakan dilatasi $C$ dari pusat $O$, garis singgung dari $O$ bersifat bersama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bukti lewat kuasa titik dan dilatasi (Buku 20); rumus eksplisit pusat dan jari-jari diperdalam di Subbab 4C–4D. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan dilatasi (Buku 20) dengan inversi lingkaran umum dan kuasa titik (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengira lingkaran yang tidak melalui $O$ dapat berubah menjadi elips akibat distorsi jarak inversi.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Pusat Lingkaran Tidak Terpetakan ke Pusat Bayangan</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan paling umum dalam inversi: $M' \neq \text{pusat}(C')$, dan menjelaskan di mana pusat $C'$ sebenarnya berada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan bayangan titik pusat $M'$ dari pusat lingkaran bayangan $M_{\text{baru}}$ secara aljabar maupun geometris.</p>
  <h4>Poin bahasan</h4><p>Asimetri jarak sisi terdekat ($d - r$) vs sisi terjauh ($d + r$) dari $O$; titik tengah diameter baru $\frac{1}{2}\left(\frac{R^2}{d-r} + \frac{R^2}{d+r}\right)$; jarak $OM_{\text{baru}} = \frac{R^2}{d^2 - r^2} d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $C$ berpusat di $M$ (jarak $OM = d \neq r$) dan berjari-jari $r$, bayangan dari titik pusat $M$ berjarak $OM' = \frac{R^2}{d}$, sedangkan pusat lingkaran bayangan $C'$ terletak pada garis $OM$ di posisi $OM_{\text{baru}} = \frac{R^2}{d^2 - r^2} d \neq OM'$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mencari pusat $C'$: (1) cari ujung diameter garis $OM$, yakni $P_1$ (jarak $d - r$) dan $P_2$ (jarak $d + r$); (2) inversikan $P_1$ dan $P_2$ menjadi $P_1'$ dan $P_2'$; (3) pusat $C'$ adalah titik tengah ruas $P_1' P_2'$ (bukan inversi titik $M$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran $C$ berpusat di $M(5, 0)$ berjari-jari $3$ terhadap $R = 4$ ($R^2 = 16$). Bayangan titik $M$ ada di $M'(16/5, 0) = (3{,}2;\; 0)$. Namun, ujung diameternya di $(2, 0)$ dan $(8, 0)$ terpetakan ke $(8, 0)$ dan $(2, 0)$, sehingga pusat $C'$ justru di $(5, 0) \neq (3{,}2;\; 0)$! Latihan: Jika $M(10, 0)$, $r = 6$, dan $R = 8$, hitunglah $OM'$ vs $OM_{\text{baru}}$! Kunci: $OM' = 64/10 = 6{,}4$, sedangkan $OM_{\text{baru}} = \frac{64}{100 - 36} \times 10 = 10$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penentuan posisi pusat $C'$ untuk $d \gt r$ dan $d \lt r$ (jika $d \lt r$, arah $M_{\text{baru}}$ berbalik melewati $O$). (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konstruksi pusat dan jari-jari pada Subbab 4D dan Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menginversikan titik pusat $M$ terlebih dahulu lalu menggambar lingkaran berpusat di $M'$.</p>
  </details>
  <details>
  <summary><h3>D. Rumus Jari-Jari Lingkaran Bayangan $r'$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksak jari-jari lingkaran bayangan $r' = \frac{R^2}{|d^2 - r^2|} r$ dan menganalisis kapan ukurannya membesar atau mengecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jari-jari lingkaran bayangan $r'$ untuk lingkaran yang berada di luar, memotong, maupun melingkupi pusat $O$.</p>
  <h4>Poin bahasan</h4><p>Selisih ujung diameter bayangan $\frac{1}{2}\left|\frac{R^2}{d-r} - \frac{R^2}{d+r}\right|$; kasus $d \gt r$ ($O$ di luar $C$) vs $d \lt r$ ($O$ di dalam $C$); syarat ukuran tetap ($r' = r$).</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran $C(M, r)$ dengan jarak $OM = d \neq r$ terpetakan di bawah inversi $\omega(O, R)$ menjadi lingkaran $C'$ berjari-jari $r' = \frac{R^2}{|d^2 - r^2|} \cdot r$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: (1) pastikan $d \neq r$; (2) hitung nilai mutlak kuasa $|d^2 - r^2|$; (3) kalikan $r$ dengan $\frac{R^2}{|d^2 - r^2|}$ (perhatikan apabila $d \lt r$, $O$ berada di dalam $C$ dan tetap berada di dalam $C'$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran berjari-jari $r = 3\text{ cm}$ berpusat sejauh $d = 5\text{ cm}$ dari $O$ diinversikan terhadap $R = 6\text{ cm}$. Diperoleh $|d^2 - r^2| = |25 - 9| = 16$, sehingga $r' = \frac{36}{16} \times 3 = 6{,}75\text{ cm}$. Latihan: Untuk lingkaran berjari-jari $r = 5\text{ cm}$ dengan pusat berjarak $d = 3\text{ cm}$ dari $O$ (jadi $O$ di dalam $C$) terhadap $R = 4\text{ cm}$, hitunglah $r'$! Kunci: $|9 - 25| = 16$, maka $r' = \frac{16}{16} \times 5 = 5\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh lingkaran tidak melalui $O$ ($d \neq r$). (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi hasil dilatasi Subbab 4B ke bentuk rumus langsung siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda mutlak $|d^2 - r^2|$ saat $d \lt r$ sehingga menghasilkan nilai jari-jari negatif.</p>
  </details>
  <details>
  <summary><h3>E. Lingkaran Ortogonal yang Invarian secara Keseluruhan</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari kelas khusus lingkaran yang memotong lingkaran acuan secara tegak lurus ($90^\circ$) dan sifatnya yang invarian di bawah inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa lingkaran yang memotong $\omega$ secara ortogonal terpetakan menjadi dirinya sendiri.</p>
  <h4>Poin bahasan</h4><p>Syarat ortogonalitas $d^2 = R^2 + r^2$; kuasa titik $O$ bernilai $R^2$; pertukaran busur dalam dan busur luar pada lingkaran ortogonal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua lingkaran $\omega(O, R)$ dan $C(M, r)$ dikatakan ortogonal (saling tegak lurus) jika garis singgung keduanya di titik potong $T$ saling tegak lurus, yang ekuivalen dengan $OM^2 = R^2 + r^2$. Karena $\Pi(O) = d^2 - r^2 = R^2$, maka $r' = \frac{R^2}{R^2}r = r$ dan $OM_{\text{baru}} = OM$, sehingga $C' = C$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji keortogonalan: (1) hitung $d^2 = OM^2$; (2) hitung $R^2 + r^2$; (3) jika $d^2 = R^2 + r^2$, lingkaran $C$ memotong $\omega$ tegak lurus dan pasti invarian di bawah inversi terhadap $\omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran acuan berjari-jari $R = 6\text{ cm}$ berpusat di $O(0,0)$. Lingkaran $C$ berpusat di $M(10, 0)$ dan berjari-jari $r = 8\text{ cm}$ memenuhi $10^2 = 6^2 + 8^2$ ($100 = 36 + 64$), sehingga $C$ ortogonal terhadap $\omega$ dan bayangannya tepat $C$ itu sendiri. Latihan: Tentukan jari-jari $r$ agar lingkaran berpusat di $(5, 12)$ ortogonal terhadap $x^2 + y^2 = 25$ ($R = 5$)! Kunci: $d = \sqrt{5^2 + 12^2} = 13$, maka $r = \sqrt{13^2 - 5^2} = 12$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada syarat Pythagoras keortogonalan dan sifat invarian himpunan (kurva analagmatik). (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4D dengan kuasa titik Bab 5 dan pengawetan sudut Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik-titik pada lingkaran ortogonal bersifat tetap satu per satu (padahal busur di dalam $\omega$ bertukar tempat dengan busur di luar $\omega$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kuasa Titik dalam Inversi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji konsep kuasa titik (<em>power of a point</em>) terhadap lingkaran sebagai alat aljabar sekaligus geometris untuk mengendalikan faktor skala inversi dan menyederhanakan dua lingkaran.</p>
  <details>
  <summary><h3>A. Definisi Kuasa Titik terhadap Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kuasa titik $P$ terhadap lingkaran $C(M, r)$ serta membedakan tanda positif, nol, dan negatifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kuasa suatu titik terhadap lingkaran dan menafsirkan arti geometris dari tandanya.</p>
  <h4>Poin bahasan</h4><p>Rumus $\Pi_C(P) = PM^2 - r^2$; interpretasi $\Pi \gt 0$ (di luar), $\Pi = 0$ (pada keliling), dan $\Pi \lt 0$ (di dalam).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuasa titik $P$ terhadap lingkaran $C$ berpusat di $M$ dan berjari-jari $r$ didefinisikan sebagai bilangan real $\Pi_C(P) = d^2 - r^2$, di mana $d = PM$ adalah jarak $P$ ke pusat $M$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan kuasa: (1) hitung kuadrat jarak $d^2 = (x_P - x_M)^2 + (y_P - y_M)^2$; (2) kurangi dengan $r^2$; (3) gunakan tandanya untuk menentukan posisi titik terhadap lingkaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terhadap lingkaran $(x - 2)^2 + (y - 3)^2 = 16$ ($r = 4$), titik $P(7, 3)$ berjarak $d = 5$ dari pusat, sehingga $\Pi(P) = 5^2 - 4^2 = +9$ (di luar). Titik $Q(4, 3)$ berjarak $d = 2$, sehingga $\Pi(Q) = 2^2 - 4^2 = -12$ (di dalam). Latihan: Hitung kuasa titik asal $(0,0)$ terhadap lingkaran $(x - 6)^2 + (y + 8)^2 = 36$! Kunci: $d^2 = 36 + 64 = 100$, sehingga $\Pi(O) = 100 - 36 = 64$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada definisi dasar kuasa titik pada bidang datar. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung rumus pembesaran lingkaran pada Bab 4B–4D dan Subbab 5B–5E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kuasa titik selalu bernilai positif atau menggunakan $d - r$ alih-alih $d^2 - r^2$.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Kuasa Titik dengan Garis Singgung dan Tali Busur</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan definisi aljabar $d^2 - r^2$ dengan Teorema Sekan-Tangen ($PA \cdot PB = PT^2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan hasil kali ruas garis potong atau kuadrat garis singgung untuk mencari kuasa titik tanpa mengetahui koordinat pusat.</p>
  <h4>Poin bahasan</h4><p>Teorema garis singgung $PT^2 = d^2 - r^2$; Teorema dua garis potong $PA \cdot PB = PC \cdot PD$; arah bertanda di dalam lingkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika garis melalui $P$ memotong lingkaran $C$ di titik $A$ dan $B$, maka $\Pi_C(P) = \overrightarrow{PA} \cdot \overrightarrow{PB}$ (bernilai positif bila $P$ di luar dan negatif bila $P$ di dalam antara $A$ dan $B$). Khusus bila $P$ di luar dan $PT$ garis singgung ke $C$, berlaku $\Pi_C(P) = PT^2$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi langsung: (1) jika garis singgung diketahui panjangnya, kuasa $= PT^2$; (2) jika dua titik potong $A, B$ segaris dengan $P$ diketahui, kalikan jaraknya dengan memperhatikan tanda negatif bila $P$ berada di antara $A$ dan $B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari titik $P$ di luar lingkaran, ditarik garis potong yang memotong lingkaran di $A$ ($PA = 4\text{ cm}$) dan $B$ ($PB = 9\text{ cm}$). Maka $\Pi(P) = 4 \times 9 = 36\text{ cm}^2$, sehingga panjang garis singgung dari $P$ ke lingkaran adalah $PT = \sqrt{36} = 6\text{ cm}$. Latihan: Jika dua tali busur $AB$ dan $CD$ berpotongan di $P$ di dalam lingkaran dengan $PA = 3\text{ cm}$ dan $PB = 8\text{ cm}$, berapakah $\Pi(P)$? Kunci: $\Pi(P) = -3 \times 8 = -24\text{ cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kaitan geometris tali busur dan garis singgung terhadap kuasa titik. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa $C'$ merupakan dilatasi $C$ pada Bab 4B dan mendasari konstruksi ortogonal Subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada hasil kali $PA \cdot PB$ saat titik $P$ berada di dalam lingkaran.</p>
  </details>
  <details>
  <summary><h3>C. Lingkaran Inversi yang Memetakan Lingkaran ke Dirinya Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan akar kuasa titik $\sqrt{\Pi_C(O)}$ sebagai jari-jari lingkaran inversi $R$ agar lingkaran $C$ bersifat invarian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jari-jari lingkaran acuan $R$ dari titik luar $O$ agar lingkaran target $C$ terpetakan tepat kembali ke $C$.</p>
  <h4>Poin bahasan</h4><p>Syarat invarian $R^2 = \Pi_C(O) = d^2 - r^2$; kesamaan jari-jari acuan dengan panjang garis singgung $OT$; sifat ortogonal otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pusat inversi $O$ terletak di luar lingkaran $C$ ($\Pi_C(O) \gt 0$) dan jari-jari lingkaran acuan dipilih $R = \sqrt{\Pi_C(O)} = OT$ (panjang garis singgung dari $O$ ke $C$), maka faktor dilatasi pada Bab 4B menjadi $\frac{R^2}{\Pi_C(O)} = 1$, sehingga $C' = C$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konstruksi lingkaran pemetaan-diri: (1) pastikan $O$ di luar $C$; (2) tentukan panjang garis singgung $OT = \sqrt{OM^2 - r^2}$; (3) tetapkan $R = OT$ sebagai jari-jari lingkaran acuan $\omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran $C$ berpusat di $(13, 0)$ berjari-jari $r = 5$, dan pusat inversi berada di $O(0, 0)$. Kuasanya $\Pi_C(O) = 13^2 - 5^2 = 144$. Dengan memilih $R = \sqrt{144} = 12$, lingkaran $C$ terpetakan tepat menjadi dirinya sendiri. Latihan: Jika $O$ berada di dalam lingkaran $C$ ($\Pi_C(O) \lt 0$), bisakah kita memilih $R$ real agar $C' = C$? Kunci: Tidak bisa dengan inversi standar berkuasa positif, karena setiap titik pada $C$ mengelilingi $O$ dan tidak ada garis singgung real dari $O$ ke $C$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pusat $O$ di luar lingkaran $C$ dengan inversi berkuasa positif $R^2 \gt 0$. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kuasa titik Subbab 5A dengan sifat lingkaran ortogonal Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Mengira memilih $R = OM$ (jarak ke pusat) akan membuat $C$ invarian.</p>
  </details>
  <details>
  <summary><h3>D. Sumbu Radikal Dua Lingkaran dan Titik Berkuasa Sama</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari tempat kedudukan titik-titik yang memiliki kuasa sama terhadap dua lingkaran sekaligus (sumbu radikal) dan perannya dalam inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan persamaan sumbu radikal dua lingkaran dan menggunakannya untuk menemukan pusat inversi serentak.</p>
  <h4>Poin bahasan</h4><p>Definisi sumbu radikal $\Pi_1(P) = \Pi_2(P)$; tegak lurus terhadap garis hubung kedua pusat; pusat radikal tiga lingkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu radikal dari dua lingkaran tak konsentris $C_1$ dan $C_2$ adalah garis lurus tempat semua titik $P$ yang memenuhi $\Pi_{C_1}(P) = \Pi_{C_2}(P)$, yang diperoleh secara aljabar dengan mengurangkan persamaan kedua lingkaran dalam bentuk baku $x^2 + y^2 + D_i x + E_i y + F_i = 0$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menentukan sumbu radikal: (1) samakan koefisien $x^2$ dan $y^2$ kedua lingkaran menjadi $1$; (2) kurangkan kedua persamaan sehingga suku kuadrat hilang dan tersisa persamaan garis $(D_1 - D_2)x + (E_1 - E_2)y + (F_1 - F_2) = 0$; (3) titik pada sumbu ini yang berada di luar kedua lingkaran memiliki garis singgung sama panjang ke $C_1$ dan $C_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $C_1: x^2 + y^2 = 9$ dan $C_2: (x - 8)^2 + y^2 = 25 \iff x^2 + y^2 - 16x + 39 = 0$. Mengurangkan keduanya menghasilkan $16x - 48 = 0 \Rightarrow x = 3$ sebagai sumbu radikal. Pada titik $P(3, 4)$ di sumbu ini, $\Pi_1(P) = 9+16-9 = 16$ dan $\Pi_2(P) = 25+16-25 = 16$ (sama!). Latihan: Jika $C_1$ dan $C_2$ berpotongan di $A$ dan $B$, garis apakah sumbu radikalnya? Kunci: Garis $AB$ yang menghubungkan kedua titik potong karena $\Pi_1(A)=\Pi_2(A)=0$ dan $\Pi_1(B)=\Pi_2(B)=0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sumbu radikal dua lingkaran dan titik kuasa sama untuk aplikasi inversi pada Subbab 5E. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk menyederhanakan dua lingkaran tak berpotongan menjadi konsentris pada Subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Mengira sumbu radikal selalu terletak tepat di tengah-tengah antara dua pusat lingkaran meskipun jari-jarinya berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah Dua Lingkaran Tak Berpotongan Menjadi Konsentris</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan salah satu trik terkuat dalam geometri inversi: memilih pusat inversi yang memetakan sepasang lingkaran terpisah menjadi dua lingkaran sepusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lokasi pusat inversi $O$ untuk mengubah dua lingkaran yang tidak berpotongan menjadi konsentris.</p>
  <h4>Poin bahasan</h4><p>Konstruksi dua lingkaran ortogonal terhadap $C_1$ dan $C_2$ yang berpusat di sumbu radikal; titik potong (<em>limiting points</em>) sebagai pusat inversi $O$; perubahan garis pusat menjadi garis lurus melalui $O$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua lingkaran tak berpotongan $C_1$ dan $C_2$, ambil dua titik berbeda di sumbu radikal yang berada di luar keduanya untuk menggambar dua lingkaran ortogonal $\alpha_1$ dan $\alpha_2$ terhadap $C_1, C_2$. Kedua lingkaran ortogonal itu berpotongan di dua titik $L_1, L_2$ (titik batas). Menginversikan bidang terhadap pusat $O = L_1$ mengubah $\alpha_1, \alpha_2$ menjadi dua garis berpotongan di $L_2'$, dan karena inversi bersifat konformal, $C_1'$ dan $C_2'$ tegak lurus kedua garis tersebut sehingga keduanya berpusat sama di $L_2'$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencarian $L_1, L_2$ secara aljabar (sumbu-$x$ melalui pusat): (1) gunakan sumbu radikal sebagai garis acuan $x = x_r$; (2) cari titik $L$ pada garis hubung pusat sehingga kuasa ke $C_1$ dan $C_2$ berbanding lurus dengan jari-jari atau cukup cari dua lingkaran berpusat di sumbu radikal dengan jari-jari $\sqrt{\Pi(P)}$ lalu cari titik potongnya pada garis hubung pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran $C_1: (x-3)^2 + y^2 = 4$ dan $C_2: (x+3)^2 + y^2 = 4$ memiliki sumbu radikal di sumbu-$y$ ($x = 0$). Titik $P_1(0, 0)$ memiliki jari-jari ortogonal $\sqrt{9-4} = \sqrt{5}$, sehingga $\alpha_1: x^2 + y^2 = 5$ memotong sumbu-$x$ di $L_1(\sqrt{5}, 0)$ dan $L_2(-\sqrt{5}, 0)$. Setiap lingkaran berpusat di sumbu-$y$ yang ortogonal ke $C_1, C_2$ juga pasti melewati $L_1$ dan $L_2$. Menginversi dengan pusat $L_1(\sqrt{5}, 0)$ membuat $C_1'$ dan $C_2'$ tepat sepusat! Latihan: Mengapa kita tidak bisa mengubah dua lingkaran yang berpotongan menjadi konsentris dengan inversi? Kunci: Karena dua lingkaran konsentris tidak berpotongan, sedangkan inversi mempertahankan jumlah titik potong.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip teoretis dan langkah penentuan pusat inversi; penerapan pada rantai Steiner dibahas di Bab 15C. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan sumbu radikal (Bab 5D), lingkaran ortogonal (Bab 4E), dan pengawetan sudut (Bab 7) untuk aplikasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan teknik konsentris pada dua lingkaran yang saling berpotongan atau bersinggungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konstruksi Bayangan Hasil Inversi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan langkah-langkah konstruksi Euklides klasik (hanya menggunakan jangka dan penggaris tak berskala) untuk menggambar bayangan inversi titik, garis, dan lingkaran.</p>
  <details>
  <summary><h3>A. Konstruksi Titik di Luar Lingkaran Acuan</h3></summary>
  <p><strong>Catatan:</strong> Mengkonstruksi bayangan titik $P$ ($OP \gt R$) menggunakan lingkaran berdiameter $OP$ dan tali busur penghubung dua titik singgung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melukis bayangan inversi titik di luar lingkaran acuan dengan jangka dan penggaris serta membuktikan kebenarannya.</p>
  <h4>Poin bahasan</h4><p>Titik tengah $M$ dari $OP$; lingkaran Thales berdiameter $OP$; titik singgung $T, T'$; perpotongan $TT'$ dengan $OP$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik $P$ di luar $\omega(O, R)$, lingkaran berdiameter $OP$ memotong $\omega$ di dua titik $T$ dan $T'$ (sehingga $\angle OTP = 90^\circ$). Perpotongan garis $TT'$ dan ruas $OP$ adalah titik $P'$ yang memenuhi $\triangle OPT \sim \triangle OTP'$, yakni $OP \cdot OP' = OT^2 = R^2$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lukis: (1) hubungkan $O$ dan $P$, lalu cari titik tengah $M$ dari $OP$; (2) buat lingkaran berpusat di $M$ berjari-jari $MO$ sehingga memotong $\omega$ di $T$ dan $T'$; (3) tarik garis $TT'$ dan tandai titik potongnya dengan $OP$ sebagai $P'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui $R = 6\text{ cm}$ dan $OP = 10\text{ cm}$. Lingkaran berpusat di $M$ ($OM = 5\text{ cm}$) memotong $\omega$ di $T$ dengan $OT = 6\text{ cm}$, sehingga pada segitiga siku-siku $OTP$, panjang $PT = \sqrt{10^2 - 6^2} = 8\text{ cm}$ dan $OP' = \frac{OT^2}{OP} = \frac{36}{10} = 3{,}6\text{ cm}$. Latihan: Pada konstruksi yang sama, berapakah panjang ruas $TP'$ (tinggi segitiga siku-siku $OTP$)? Kunci: $TP' = \frac{OT \cdot PT}{OP} = \frac{6 \times 8}{10} = 4{,}8\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk titik asal di luar lingkaran acuan ($OP \gt R$). (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Kebalikan langsung dari konstruksi titik dalam (Subbab 6B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jangka berjari-jari $R$ dari titik $P$ alih-alih membuat lingkaran berdiameter $OP$.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Titik di Dalam Lingkaran Acuan</h3></summary>
  <p><strong>Catatan:</strong> Membalik langkah Subbab 6A untuk melukis bayangan titik $P$ yang berada di dalam lingkaran acuan ($0 \lt OP \lt R$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melukis bayangan inversi titik di dalam lingkaran acuan memakai garis tegak lurus di $P$ dan garis singgung di $T$.</p>
  <h4>Poin bahasan</h4><p>Sinar $\overrightarrow{OP}$; garis tegak lurus $\overrightarrow{OP}$ di titik $P$ memotong $\omega$ di $T$; garis singgung $\omega$ di $T$ memotong $\overrightarrow{OP}$ di $P'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik $P$ di dalam $\omega(O, R)$, garis melalui $P$ yang tegak lurus $OP$ memotong $\omega$ di $T$. Garis singgung lingkaran $\omega$ di $T$ (tegak lurus $OT$) memotong perpanjangan sinar $\overrightarrow{OP}$ di $P'$, menghasilkan $\triangle OTP \sim \triangle OP'T$ dan $OP \cdot OP' = R^2$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lukis: (1) tarik sinar $\overrightarrow{OP}$ memanjang keluar lingkaran; (2) buat garis tegak lurus $OP$ melalui $P$ hingga memotong $\omega$ di $T$; (3) buat garis tegak lurus $OT$ di $T$ hingga memotong sinar $\overrightarrow{OP}$ di $P'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran berjari-jari $R = 5\text{ cm}$ dan $OP = 3\text{ cm}$. Garis tegak lurus $OP$ di $P$ memotong $\omega$ di $T$ dengan jarak $PT = \sqrt{5^2 - 3^2} = 4\text{ cm}$. Garis singgung di $T$ memotong $\overrightarrow{OP}$ di $P'$ pada jarak $OP' = 25/3 \approx 8{,}33\text{ cm}$. Latihan: Berapakah panjang ruas garis singgung $P'T$ pada contoh tersebut? Kunci: $P'T = \sqrt{(25/3)^2 - 5^2} = \frac{20}{3} \approx 6{,}67\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk titik asal di dalam lingkaran acuan ($0 \lt OP \lt R$). (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 6A untuk melukis kedua arah inversi.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis singgung sejajar $OP$ alih-alih tegak lurus jari-jari $OT$.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Dutta yang Berlaku di Dalam maupun di Luar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode konstruksi terpadu (Konstruksi Dutta) yang tidak perlu membedakan apakah titik berada di dalam atau di luar lingkaran acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempraktikkan konstruksi Dutta menggunakan dua titik bantu pada keliling $\omega$ dan pencerminan sinar.</p>
  <h4>Poin bahasan</h4><p>Titik potong $C$ antara sinar $\overrightarrow{OA}$ dan $\omega$; titik sembarang $B \in \omega$; pencerminan sinar $BA$ terhadap garis $BC$; kesebangunan sudut keliling.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan titik $A \neq O$ (di dalam maupun di luar $\omega$), misalkan $C$ titik potong sinar $\overrightarrow{OA}$ dengan $\omega$, dan $B$ sembarang titik pada $\omega$ selain $C$ dan antipodanya. Jika sinar $h$ adalah hasil pencerminan garis $BA$ terhadap garis $BC$, maka perpotongan $h$ dan sinar $\overrightarrow{OC}$ adalah bayangan inversi $A'$ (Wikipedia / Inversive Geometry).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lukis Dutta: (1) tarik sinar $\overrightarrow{OA}$ dan tandai perpotongannya dengan $\omega$ di $C$; (2) pilih titik $B$ pada $\omega$ sehingga $\angle ABC$ tidak terlalu sempit; (3) salin sudut $\angle ABC$ ke sisi seberang garis $BC$ pada titik $B$ untuk membentuk garis $h$; (4) potongkan $h$ dengan sinar $\overrightarrow{OC}$ untuk memperoleh $A'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan lingkaran acuan $\omega$ berpusat di $O(0,0)$ dengan $R = 5$, titik $A(2,0)$ di dalam, $C(5,0)$, dan $B(0,5)$. Gradien $BA$ adalah $-5/2$ dan $BC$ adalah $-1$. Pencerminan $BA$ terhadap $BC$ memetakan sudut apit sehingga garis $h$ bergradien $-2/5$ melalui $B(0,5)$: $y = -\frac{2}{5}x + 5$. Memotong sumbu-$x$ ($y=0$) di $x = 12{,}5$, tepat sama dengan $R^2/OA = 25/2 = 12{,}5$! Latihan: Jika $A$ berada di $(12{,}5;\; 0)$ di luar, apakah pencerminan garis yang sama menghasilkan $(2, 0)$? Kunci: Ya, karena pencerminan garis bersifat involutif!</p>
  <h4>Batas Cakupan</h4><p>Fokus pada langkah lukis dan verifikasi koordinat sederhana konstruksi Dutta. (Sumber: Wikipedia / Inversive Geometry).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan algoritma lukis dari Subbab 6A–6B menjadi satu prosedur tunggal.</p>
  <h4>Kesalahan umum</h4><p>Memilih titik $B$ tepat di titik antipoda $C$ sehingga $BC$ menjadi diameter dan titik potong $h$ tidak terdefinisi baik.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi Bayangan Garis Menjadi Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konstruksi titik untuk melukis lingkaran bayangan dari garis lurus yang tidak melewati pusat $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melukis lingkaran bayangan garis $\ell$ dengan hanya menginversikan satu titik kaki tegak lurus $A$.</p>
  <h4>Poin bahasan</h4><p>Konstruksi garis tegak lurus dari $O$ ke $\ell$; penentuan $A'$ via Subbab 6A atau 6B; penentuan titik tengah $OA'$ sebagai pusat lingkaran hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk melukis bayangan garis $\ell$ ($O \notin \ell$), cukup konstruksikan kaki tegak lurus $A \in \ell$ dari $O$, temukan bayangannya $A'$, lalu lukis lingkaran berdiameter $OA'$ dengan pusat di titik tengah $M$ dari $OA'$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lukis: (1) lukis garis melalui $O$ tegak lurus $\ell$ untuk mendapat $A$; (2) konstruksi $A'$ memakai metode 6A (jika $OA \gt R$) atau 6B (jika $OA \lt R$); (3) bagi dua segmen $OA'$ menjadi titik tengah $M$; (4) lukis lingkaran berpusat di $M$ berjari-jari $MO$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis $\ell$ berjarak $OA = 12\text{ cm}$ di luar $\omega$ ($R = 6\text{ cm}$). Setelah melukis $A'$ di $OA' = 3\text{ cm}$ memakai tali busur singgung (Bab 6A), pusat lingkaran bayangan berada di $OM = 1{,}5\text{ cm}$ dan menyentuh $O$. Latihan: Jika garis $\ell$ memotong $\omega$ di dua titik $P_1$ dan $P_2$, sebutkan cara alternatif melukis lingkaran bayangannya tanpa mencari kaki tegak lurus! Kunci: Langsung lukis lingkaran luar segitiga $OP_1P_2$ memakai perpotongan dua garis sumbu sisi.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi murni jangka dan penggaris untuk bayangan garis lurus. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Implementasi grafis langsung dari teori Bab 3B–3E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $A'$ sebagai pusat lingkaran hasil alih-alih sebagai ujung diameter.</p>
  </details>
  <details>
  <summary><h3>E. Konstruksi Bayangan Lingkaran Tidak Melalui Pusat</h3></summary>
  <p><strong>Catatan:</strong> Melukis bayangan lingkaran $C$ ($O \notin C$) dengan memetakan kedua ujung diameternya yang segaris dengan pusat inversi $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melukis lingkaran bayangan $C'$ tanpa tertipu oleh inversi titik pusat $M$.</p>
  <h4>Poin bahasan</h4><p>Penarikan garis hubung pusat $OM$ memotong $C$ di $P_1, P_2$; inversi $P_1 \to P_1'$ dan $P_2 \to P_2'$; titik tengah $P_1'P_2'$ sebagai pusat $C'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena garis yang melewati $O$ dan pusat $M$ memotong $C$ secara tegak lurus di $P_1$ dan $P_2$, dan inversi mengawetkan keortogonalan serta memetakan garis $OM$ ke dirinya sendiri, maka $P_1'P_2'$ pasti menjadi diameter lingkaran bayangan $C'$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lukis: (1) tarik garis lurus melewati $O$ dan pusat $M$ lingkaran $C$, tandai perpotongannya dengan $C$ sebagai $P_1$ dan $P_2$; (2) konstruksi bayangan $P_1'$ dan $P_2'$ memakai metode 6A/6B/6C; (3) cari titik tengah $M_{\text{baru}}$ dari segmen $P_1'P_2'$, lalu gambar lingkaran berjari-jari $M_{\text{baru}}P_1'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran $C$ berpusat di $M(6, 0)$ berjari-jari $2$ memotong garis $OM$ di $P_1(4, 0)$ dan $P_2(8, 0)$. Terhadap $R = 4$, $P_1'(4, 0)$ tetap dan $P_2'(2, 0)$, sehingga $C'$ berpusat di titik tengah $(3, 0)$ berjari-jari $1$. Latihan: Jika $C$ berpusat di $M(0, 5)$ dan memotong $\omega(O, 4)$ di $A$ dan $B$, titik mana sajakah yang pasti dilalui $C'$ selain $P_1', P_2'$? Kunci: Titik potong $A$ dan $B$ karena keduanya terletak pada $\omega$ sehingga tetap invarian.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk konstruksi lingkaran yang tidak melalui $O$ ($O \notin C$). (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Mewujudkan secara grafis teori pusat baru pada Bab 4C–4D.</p>
  <h4>Kesalahan umum</h4><p>Menginversikan titik pusat $M$ dan dua titik sembarang pada keliling $C$ lalu mengira jaraknya sama.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Ketelitian Konstruksi terhadap Syarat $OP \cdot OP' = R^2$</h3></summary>
  <p><strong>Catatan:</strong> Memberikan protokol uji silang ukuran dan sifat geometris guna memastikan hasil lukisan manual maupun perangkat lunak bebas galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit hasil konstruksi inversi melalui pengukuran rasio, uji keortogonalan, dan cek titik potong.</p>
  <h4>Poin bahasan</h4><p>Uji perkalian panjang $OP \cdot OP'$; uji titik tetap pada $\omega$; uji pembalikan ukuran dalam-luar; toleransi galat gambar manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu lukisan inversi dinyatakan valid apabila seluruh titik potong dengan $\omega$ berimpit tepat, produk pengukuran $OP \cdot OP'$ seragam bernilai $R^2$ dalam batas toleransi ukur, dan kurva yang melewati $O$ berpasangan dengan garis lurus (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit lukisan: (1) ukur jarak $OP$ dan $OP'$ memakai penggaris milimeter pada minimal 2 titik sampel dan cek $|\frac{OP \cdot OP' - R^2}{R^2}| \le 3\%$; (2) periksa apakah busur dalam $\omega$ benar berpindah ke luar $\omega$; (3) cek sudut potong antara kurva asli dan bayangan di titik temu pada $\omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran acuan berjari-jari $R = 5{,}0\text{ cm}$ ($R^2 = 25$). Pada gambar, titik berjarak $OP = 8{,}0\text{ cm}$ terlukis memiliki bayangan $OP' = 3{,}1\text{ cm}$. Hasil kali $8{,}0 \times 3{,}1 = 24{,}8$ (galat $0{,}8\% \lt 3\%$), dinyatakan akurat. Latihan: Jika hasil kali pengukuran dua titik pada gambar adalah $18{,}0$ padahal $R = 5\text{ cm}$, kesimpulan apa yang dapat diambil? Kunci: Konstruksi keliru (galat $28\%$)—kemungkinan salah menentukan titik tengah $M$ atau menarik garis singgung yang tidak tegak lurus jari-jari.</p>
  <h4>Batas Cakupan</h4><p>Protokol kontrol mutu untuk seluruh konstruksi pada Bab 6A–6E. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 sebelum masuk ke analisis pengawetan sudut pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan titik potong pada lingkaran acuan sehingga pergeseran pusat jangka tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Inversi dan Sudut yang Diawetkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sifat terpenting kedua dari inversi (setelah pemetaan garis-lingkaran): bahwa inversi mempertahankan besar sudut antara dua kurva yang berpotongan (bersifat konformal), sekaligus membalik orientasinya.</p>
  <details>
  <summary><h3>A. Transformasi Konformal dan Pembalikan Orientasi Sudut</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep konformalitas (<em>angle-preserving</em>) dan membedakan besar sudut yang tetap dari arah putar sudut yang berbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arti konformalitas dan menunjukkan bahwa inversi adalah transformasi konformal pembalik orientasi (<em>anti-conformal</em>).</p>
  <h4>Poin bahasan</h4><p>Definisi sudut antara dua kurva melalui garis singgungnya; konformalitas ($|\theta'| = |\theta|$); pembalikan orientasi searah vs berlawanan jarum jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut antara dua kurva mulus di titik potong $P$ adalah sudut antara kedua garis singgungnya di $P$. Inversi mempertahankan besar sudut tersebut ($\alpha' = \alpha$) namun membalik orientasinya (sebagaimana refleksi garis), sehingga sering disebut anti-konformal (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi orientasi: (1) beri tanda panah arah pada kurva $1$ dan kurva $2$ di titik potong $P$; (2) amati apakah sudut dari kurva $1$ ke kurva $2$ berputar berlawanan jarum jam; (3) pada bayangan di $P'$, besar sudutnya tetap sama namun berputar searah jarum jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran acuan $\omega$ memisahkan segitiga lengkung di luar dan di dalam. Jika simpul $A, B, C$ berurutan berlawanan jarum jam di luar $\omega$, bayangan $A', B', C'$ di dalam $\omega$ akan berurutan searah jarum jam dengan besar sudut simpul tetap. Latihan: Mengapa bentuk bayangan persegi kecil tidak tetap berbentuk persegi tepat, namun keempat sudutnya tetap $90^\circ$? Kunci: Karena inversi bukan isometri maupun dilatasi seragam (sisi lurus melengkung menjadi busur), namun ia mengawetkan besar setiap sudut $90^\circ$ di titik temu busur.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual konformalitas; bukti geometrisnya dibahas di Subbab 7B–7C. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan refleksi (Buku 19) dengan sifat konformal proyeksi stereografis (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira besar sudut dipertahankan hanya untuk garis lurus, padahal berlaku juga bagi lengkungan lingkaran.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Pengawetan Sudut antara Garis dan Sinar Pusat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan pengawetan sudut pada kurva dengan terlebih dahulu meninjau sudut yang dibentuk kurva terhadap sinar dari pusat inversi $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa sudut antara garis singgung kurva di $P$ dan sinar $\overrightarrow{OP}$ sama dengan sudut antara garis singgung bayangannya di $P'$ dan sinar $\overrightarrow{OP'}$ (pada sisi berlawanan).</p>
  <h4>Poin bahasan</h4><p>Limit tali busur $PQ$ saat $Q \to P$; penggunaan $\angle OPQ = \angle OQ'P'$ dari kesebangunan $\triangle OPQ \sim \triangle OQ'P'$; pembalikan sisi sudut terhadap garis $OP$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil titik $Q$ pada kurva $\gamma$ dekat dengan $P$. Berdasarkan Bab 2B, $\triangle OPQ \sim \triangle OQ'P'$ sehingga $\angle OPQ = \angle OQ'P'$. Ketika $Q \to P$, garis potong $PQ$ menjadi garis singgung $\gamma$ di $P$, sedangkan $P'Q'$ menjadi garis singgung $\gamma'$ di $P'$, membentuk sudut sama besar terhadap sinar $\overrightarrow{OP}$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelacakan sudut garis singgung: (1) tarik sinar dari $O$ melalui titik potong $P$ dan $P'$; (2) ukur sudut inklinasi garis singgung kurva terhadap sinar di $P$; (3) cerminkan sudut tersebut terhadap garis tegak lurus sinar untuk mendapat arah garis singgung bayangan di $P'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah garis $\ell$ memotong sinar $\overrightarrow{OP}$ di $P$ membentuk sudut $35^\circ$. Lingkaran bayangannya $\ell'$ akan memotong sinar yang sama di $P'$ dengan garis singgung yang juga membentuk sudut $35^\circ$ (mengarah simetris seperti pencerminan terhadap sumbu tegak lurus $OP$). Latihan: Jika garis $\ell$ tegak lurus sinar $\overrightarrow{OP}$ di $P$ ($90^\circ$), bagaimana kedudukan lingkaran bayangan $\ell'$ terhadap sinar $\overrightarrow{OP}$ di $P'$? Kunci: Juga tegak lurus ($90^\circ$), sehingga $OP'$ merupakan diameter lingkaran $\ell'$.</p>
  <h4>Batas Cakupan</h4><p>Bukti menggunakan limit tali busur secara geometris tanpa turunan kompleks. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung kesebangunan Bab 2B untuk membuktikan teorema umum Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut garis singgung terhadap sinar $OP$ tetap menghadap ke arah yang sama alih-alih bercermin.</p>
  </details>
  <details>
  <summary><h3>C. Sudut Antara Dua Kurva atau Dua Lingkaran yang Berpotongan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas hasil Subbab 7B untuk menunjukkan bahwa sudut apit antara dua kurva sembarang tetap sama setelah diinversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sudut potong antara dua bayangan kurva maupun antara dua lingkaran hasil inversi.</p>
  <h4>Poin bahasan</h4><p>Pengurangan sudut inklinasi $\theta = |\alpha_2 - \alpha_1|$; kasus berpotongan di dua titik pada dua lingkaran; keistimewaan sudut perpotongan di pusat $O$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kurva $\gamma_1$ dan $\gamma_2$ memotong sinar $\overrightarrow{OP}$ masing-masing dengan sudut $\alpha_1$ dan $\alpha_2$ di $P$, maka bayangannya memotong sinar dengan sudut $-\alpha_1$ dan $-\alpha_2$ di $P'$, sehingga sudut antara kedua bayangan tetap $|(-\alpha_2) - (-\alpha_1)| = |\alpha_2 - \alpha_1|$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis dua lingkaran: (1) jika dua lingkaran berpotongan di $P$ dengan sudut $60^\circ$, bayangannya juga berpotongan di $P'$ dengan sudut $60^\circ$; (2) jika salah satu titik potong kedua lingkaran berada tepat di pusat inversi $O$, maka kedua lingkaran berubah menjadi dua garis lurus yang sudut potongnya sama persis dengan sudut kedua lingkaran tersebut di $O$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua lingkaran $C_1$ dan $C_2$ berpotongan di pusat inversi $O$ dan di titik $P$ dengan sudut potong $45^\circ$. Setelah diinversi terhadap $\omega(O, R)$, $C_1$ dan $C_2$ berubah menjadi dua garis lurus $\ell_1'$ dan $\ell_2'$ yang berpotongan di $P'$ membentuk sudut tepat $45^\circ$. Latihan: Dua lingkaran berpusat di $(0,0)$ dan berjari-jari $5\text{ cm}$, sedangkan lingkaran kedua melewati pusat $(0,0)$ dan memotong lingkaran pertama di sudut $90^\circ$. Menjadi apakah keduanya setelah diinversi? Kunci: Lingkaran pertama tetap lingkaran (atau bila $R=5$, tetap dirinya), lingkaran kedua menjadi garis lurus yang memotongnya tegak lurus (melewati pusat lingkaran pertama).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perpotongan dua kurva mulus pada bidang inversif. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan bukti sifat konformal dan menjadi senjata utama teknik pembuktian di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika dua lingkaran berpotongan di $O$, bayangannya akan menjadi dua garis sejajar (padahal berpotongan di $P'$ kecuali jika keduanya bersinggungan di $O$).</p>
  </details>
  <details>
  <summary><h3>D. Pengawetan Persinggungan ($0^\circ$) dan Keortogonalan ($90^\circ$)</h3></summary>
  <p><strong>Catatan:</strong> Mengkhususkan teorema sudut untuk dua kondisi paling krusial dalam soal geometri: kurva bersinggungan dan kurva saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi perubahan dua lingkaran yang bersinggungan di $O$ menjadi dua garis sejajar, serta pemanfaatan keortogonalan.</p>
  <h4>Poin bahasan</h4><p>Persinggungan ($0^\circ$): dua lingkaran bersinggungan di luar $O$ tetap bersinggungan; dua lingkaran bersinggungan di $O$ menjadi dua garis sejajar; keortogonalan ($90^\circ$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua kurva bersinggungan di $P$ memiliki sudut potong $0^\circ$, sehingga bayangannya tetap bersinggungan di $P'$ (bila $P = O$, keduanya menjadi dua garis sejajar karena bertemu hanya di $\infty$). Dua kurva ortogonal ($90^\circ$) selalu tetap saling tegak lurus setelah diinversi (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan kondisi khusus: (1) cek apakah dua lingkaran bersinggungan di $O$ $\to$ hasil pasti dua garis sejajar; (2) cek apakah dua lingkaran bersinggungan di $T \neq O$ $\to$ hasil tetap bersinggungan di $T'$ (atau lingkaran dan garis bersinggungan bila salah satu melalui $O$); (3) cek sudut $90^\circ$ $\to$ garis lurus menjadi berdiameter melewati pusat lingkaran pasangannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran $C_1: (x - 2)^2 + y^2 = 4$ dan $C_2: (x + 3)^2 + y^2 = 9$ sama-sama melewati $O(0,0)$ dan bersinggungan di $O$ dengan garis singgung sumbu-$y$. Diinversikan terhadap $x^2 + y^2 = 36$, $C_1$ menjadi garis $x = 9$ dan $C_2$ menjadi garis $x = -6$: keduanya sejajar! Latihan: Jika $C_1$ dan $C_2$ bersinggungan di $T \neq O$, dan hanya $C_1$ melewati $O$, bagaimana hubungan bayangan keduanya? Kunci: $C_1'$ berupa garis lurus dan $C_2'$ berupa lingkaran yang saling bersinggungan di titik $T'$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengawetan persinggungan dan keortogonalan lingkaran serta garis. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Dasar langsung untuk menyelesaikan rantai lingkaran Pappus dan Steiner pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua lingkaran yang bersinggungan di pusat $O$ akan berubah menjadi dua garis yang berpotongan tegak lurus.</p>
  </details>
  <details>
  <summary><h3>E. Meluruskan Konfigurasi Lingkaran Bersinggungan Melalui Inversi</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan cara strategis memilih pusat inversi pada titik singgung dua lingkaran untuk mengubah konfigurasi lengkung menjadi strip paralel yang mudah dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang transformasi inversi yang mengubah dua lingkaran bersinggungan dan lingkaran-lingkaran pengisinya menjadi deretan lingkaran identik di antara dua garis sejajar.</p>
  <h4>Poin bahasan</h4><p>Pemilihan titik singgung bersama sebagai pusat $O$; perubahan dua lingkaran induk menjadi dua garis sejajar berjarak $h$; perubahan lingkaran-lingkaran penyisip menjadi berjari-jari sama $h/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila dua lingkaran $C_1, C_2$ bersinggungan di $O$, dan sederetan lingkaran $K_1, K_2, \dots$ terselip di antara keduanya tanpa melewati $O$, maka inversi berpusat di $O$ mengubah $C_1, C_2$ menjadi dua garis sejajar berjarak $h$, dan mengubah seluruh $K_i$ menjadi lingkaran-lingkaran berdiameter sama $h$ yang diapit kedua garis tersebut (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelurusan konfigurasi: (1) identifikasi titik singgung paling banyak dilalui lingkaran sebagai pusat inversi $O$; (2) tentukan posisi garis sejajar hasil $C_1', C_2'$ menggunakan Bab 4A; (3) manfaatkan simetri garis sejajar untuk menganalisis posisi lingkaran sisipan $K_i'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran besar berdiameter $AB = 12$ dan lingkaran sedang berdiameter $AC = 8$ bersinggungan dalam di $A$. Dengan memilih $A$ sebagai pusat inversi dan $R = 12$, lingkaran besar menjadi garis $x = 12$ dan lingkaran sedang menjadi garis $x = 18$ (jarak kedua garis $h = 6$). Setiap lingkaran yang bersinggungan dengan keduanya setelah diinversi pasti berdiameter $6$ (jari-jari $3$). Latihan: Jika ada lingkaran ketiga yang juga melewati $A$ dan memotong kedua lingkaran induk di sudut $90^\circ$, menjadi apakah lingkaran ketiga itu setelah inversi? Kunci: Menjadi garis lurus yang tegak lurus kedua garis sejajar tersebut!</p>
  <h4>Batas Cakupan</h4><p>Pengenalan strategi pelurusan sebelum aplikasi hitung penuh pada rantai Pappus di Bab 15E. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian Inversi (Bab 1–7) dengan pratinjau pembuktian Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih pusat inversi di pusat salah satu lingkaran alih-alih di titik singgung kelilingnya sehingga lingkaran tetap melengkung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengertian Proyeksi Sejajar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai bagian kedua buku mengenai proyeksi, dengan mengkaji proyeksi sejajar (<em>parallel projection</em>)—unsur pembentuk, sifat pengawetan kesejajaran dan rasio segmen, serta varian miringnya.</p>
  <details>
  <summary><h3>A. Unsur Proyeksi: Objek, Sinar Sejajar, dan Bidang Proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan tiga komponen wajib setiap sistem proyeksi sejajar serta cara pembentukan bayangan pada bidang gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi objek, arah vektor sinar pemroyeksi, dan bidang proyeksi serta membedakan proyeksi ortogonal dari proyeksi miring.</p>
  <h4>Poin bahasan</h4><p>Objek ruang ($\mathbb{R}^3$); berkas sinar pemroyeksi sejajar dengan vektor arah $\vec{d}$; bidang proyeksi $\Pi$; sudut datang sinar terhadap $\Pi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi sejajar memetakan setiap titik $P$ dalam ruang ke titik $P'$ pada bidang proyeksi $\Pi$ dengan menarik garis melalui $P$ yang sejajar vektor arah tetap $\vec{d}$ ($\vec{d}$ tidak sejajar $\Pi$) hingga menembus $\Pi$. Jika $\vec{d} \perp \Pi$, proyeksi disebut ortogonal; jika tidak tegak lurus, disebut proyeksi miring (<em>oblique</em>) (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan titik: (1) tuliskan persamaan garis sinar $\vec{r}(t) = P + t\vec{d}$; (2) substitusikan ke persamaan bidang $\Pi$ untuk mencari parameter $t$; (3) hitung titik tembus $P' = P + t\vec{d}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik $P(2, 5, 6)$ diproyeksikan sejajar vektor $\vec{d} = (1, 2, -3)$ ke bidang lantai $z = 0$. Garis sinarnya $(2+t,\; 5+2t,\; 6-3t)$ menembus $z = 0$ saat $6 - 3t = 0 \Rightarrow t = 2$, sehingga bayangannya $P'(4, 9, 0)$. Latihan: Jika vektor arah sinar diubah menjadi $\vec{d} = (0, 0, -1)$, di manakah bayangan $P(2, 5, 6)$ pada bidang $z = 0$? Kunci: $t = 6 \Rightarrow P'(2, 5, 0)$ (ini merupakan proyeksi ortogonal!).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme proyeksi sejajar 3D ke 2D; proyeksi ortogonal khusus dibahas mendalam di Bab 9. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan umum bagi seluruh bab proyeksi (Bab 8–14, 17–18).</p>
  <h4>Kesalahan umum</h4><p>Memilih vektor arah sinar $\vec{d}$ yang sejajar dengan bidang proyeksi sehingga sinar tidak pernah menembus bidang $\Pi$.</p>
  </details>
  <details>
  <summary><h3>B. Pengawetan Kesejajaran dan Perbandingan Segmen</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sifat invarian afinitas yang bertahan di bawah proyeksi sejajar meskipun ukuran panjang dan sudut dapat berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan memanfaatkan fakta bahwa proyeksi sejajar mempertahankan garis sejajar dan rasio pembagian ruas garis.</p>
  <h4>Poin bahasan</h4><p>Garis sejajar tetap sejajar (atau berimpit); titik tengah tetap menjadi titik tengah; rasio segmen kolinear $AC : CB = A'C' : C'B'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena proyeksi sejajar merupakan pemetaan linear/afinitas, dua garis sejajar dalam ruang akan terpetakan menjadi dua garis sejajar di bidang gambar, dan untuk titik $C$ pada garis $AB$ berlaku $\frac{AC}{CB} = \frac{A'C'}{C'B'}$ (selama $AB$ tidak sejajar arah sinar $\vec{d}$) (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan sifat: (1) pastikan garis objek tidak sejajar arah sinar (bila sejajar sinar, seluruh garis menyusut menjadi satu titik); (2) gunakan titik tengah dan pembagian rasio langsung pada gambar proyeksi tanpa mengembalikan ke 3D; (3) gambar sisi sejajar kubus/balok tetap saling sejajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah balok memiliki titik pusat sisi $M$ yang membagi diagonal ruang $AG$ menjadi $1:1$. Pada gambar proyeksi sejajar, $M'$ pasti tepat berada di titik tengah $A'G'$. Latihan: Jika suatu trapesium memiliki dua sisi sejajar dengan perbandingan panjang $2 : 5$, bagaimana bentuk bayangannya pada proyeksi sejajar? Kunci: Tetap berbentuk trapesium dengan dua sisi sejajar yang perbandingan panjangnya tepat $2 : 5$ (meski sudut-sudutnya bisa berubah).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sifat afinitas proyeksi sejajar; proyeksi sentral tidak mengawetkan kesejajaran. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa gambar isometri dan proyeksi miring mudah dikonstruksi di atas kertas berpetak.</p>
  <h4>Kesalahan umum</h4><p>Mengira proyeksi sejajar mengawetkan sudut siku-siku atau perbandingan panjang dua garis yang tidak sejajar.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Miring (Oblique): Cavalier dan Cabinet</h3></summary>
  <p><strong>Catatan:</strong> Membahas teknik gambar proyeksi miring di mana satu muka benda sejajar bidang gambar (ukuran sejati) dan sumbu kedalaman dimiringkan $45^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan proyeksi Cavalier dan Cabinet serta menggambar objek kotak sederhana dengan keduanya.</p>
  <h4>Poin bahasan</h4><p>Bidang depan sejajar bidang gambar (skala $1:1$); sumbu kedalaman miring $45^\circ$ (atau $30^\circ$); faktor kedalaman Cavalier ($1$) vs Cabinet ($0{,}5$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada proyeksi miring, bidang muka $(x, z)$ digambar dalam ukuran dan sudut sejati ($1:1$), sedangkan sumbu kedalaman $y$ dimiringkan sebesar sudut $\beta$ (umumnya $45^\circ$) dengan faktor skala kedalaman $s_y = 1$ pada <strong>proyeksi Cavalier</strong> dan $s_y = \frac{1}{2}$ pada <strong>proyeksi Cabinet</strong> agar proporsi tampak alami (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur gambar Cavalier/Cabinet: (1) gambar tampak depan objek dalam ukuran dan sudut sebenarnya; (2) dari setiap sudut, tarik garis miring $45^\circ$ ke kanan atas sepanjang $s_y \cdot \text{kedalaman}$; (3) hubungkan titik-titik ujung belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kubus bersisi $6\text{ cm}$ digambar dengan proyeksi Cabinet ($45^\circ$, faktor $0{,}5$). Muka depan tetap persegi $6\text{ cm} \times 6\text{ cm}$, sedangkan rusuk kedalaman digambar sepanjang $0{,}5 \times 6 = 3\text{ cm}$ pada kemiringan $45^\circ$. Latihan: Berapakah panjang garis kedalaman jika kubus yang sama digambar menggunakan proyeksi Cavalier? Kunci: $1 \times 6 = 6\text{ cm}$ pada kemiringan $45^\circ$ (tampak lebih memanjang secara visual).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proyeksi Cavalier dan Cabinet standar; aksonometri isometri dibahas terpisah di Bab 13. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Membandingkan varian proyeksi sejajar miring dengan proyeksi ortogonal pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor $0{,}5$ pada lebar dan tinggi muka depan (faktor $0{,}5$ pada Cabinet hanya dikenakan pada sumbu kedalaman).</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Proyeksi Sejajar dan Proyeksi Sentral (Perspektif)</h3></summary>
  <p><strong>Catatan:</strong> Mengontraskan proyeksi sejajar (sinar paralel, titik pandang di tak hingga) dengan proyeksi sentral/perspektif (sinar memusat di mata pengamat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ciri visual dan sifat matematis antara proyeksi sejajar dan proyeksi sentral/perspektif.</p>
  <h4>Poin bahasan</h4><p>Posisi pusat proyeksi (tak hingga vs titik pandang terhingga); perilaku garis sejajar (tetap sejajar vs bertemu di titik hilang); kegunaan teknis vs ilustrasi visual.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi sentral (perspektif) menarik sinar pemroyeksi dari satu pusat pandang terhingga $O$ (mata pengamat), sehingga garis-garis sejajar di ruang yang tidak sejajar bidang gambar tampak menyatu menuju <em>vanishing point</em> (titik hilang) dan benda yang lebih jauh tampak mengecil, berbeda dari proyeksi sejajar yang mempertahankan kesejajaran dan ukuran konstan terhadap jarak (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembedaan cepat pada gambar: (1) periksa rusuk-rusuk sejajar pada objek nyata; (2) jika pada gambar tetap sejajar dan tidak mengecil ke belakang, itu proyeksi sejajar; (3) jika garis-garis sejajar memusat ke satu atau dua titik hilang, itu proyeksi sentral/perspektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam gambar kerja mesin, baut di bagian depan dan belakang digambar berdiameter sama memakai proyeksi sejajar agar ukuran dapat diukur langsung, sedangkan lukisan rel kereta api yang menyempit ke cakrawala memakai proyeksi sentral satu titik hilang. Latihan: Mengapa proyeksi perspektif tidak dipakai sebagai gambar acuan pengukuran komponen pabrik? Kunci: Karena panjang ruas yang sama akan menyusut tergantung jaraknya dari titik pandang sehingga rasio ukuran tidak seragam.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual; teori proyeksi sentral pada bidang pandang dibahas lebih lanjut di Bab 11F dan 16A. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan gambar teknik (Bab 12, 13, 17) memilih proyeksi sejajar.</p>
  <h4>Kesalahan umum</h4><p>Menyebut gambar isometri sebagai gambar perspektif (padahal isometri adalah proyeksi sejajar ortogonal tanpa titik hilang).</p>
  </details>
  <details>
  <summary><h3>E. Proyeksi Titik, Ruas Garis, dan Bangun Datar pada Proyeksi Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari hubungan antara orientasi bangun terhadap bidang gambar dan arah sinar dengan ukuran hasil proyeksinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi kapan proyeksi sejajar garis atau bidang menyusut menjadi titik/garis, atau mempertahankan bentuk aslinya.</p>
  <h4>Poin bahasan</h4><p>Kondisi objek sejajar $\Pi$ (kongruen); garis sejajar sinar $\vec{d}$ (menjadi titik); bidang sejajar sinar $\vec{d}$ (menjadi ruas garis).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada proyeksi sejajar terhadap bidang $\Pi$ sepanjang arah $\vec{d}$: setiap bangun datar yang terletak pada bidang sejajar $\Pi$ diproyeksikan menjadi bangun yang kongruen dengannya, sedangkan bidang yang memuat arah $\vec{d}$ (sejajar sinar) diproyeksikan rata menjadi sebuah garis lurus pada $\Pi$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur prediksi bentuk: (1) cek apakah bangun sejajar $\Pi$ $\to$ ukuran dan sudut tepat sama; (2) cek apakah garis atau bidang sejajar arah sinar $\vec{d}$ $\to$ terdegenerasi menjadi titik (untuk garis) atau segmen garis (untuk bidang); (3) selain itu, bentuk terdistorsi afinitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran berjari-jari $5\text{ cm}$ pada bidang miring yang tidak sejajar $\Pi$ dan tidak memuat sinar $\vec{d}$ akan terproyeksi menjadi elips pada $\Pi$; bila bidang lingkaran berdiri sejajar sinar $\vec{d}$, proyeksinya berupa ruas garis sepanjang $10\text{ cm}$. Latihan: Kapankah bayangan sebuah segitiga sama sisi di bawah proyeksi sejajar berbentuk ruas garis lurus? Kunci: Ketika bidang segitiga tersebut sejajar dengan arah vektor sinar pemroyeksi $\vec{d}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada klasifikasi bentuk hasil proyeksi sejajar umum. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis garis sejajar/miring khusus pada proyeksi ortogonal (Bab 9D).</p>
  <h4>Kesalahan umum</h4><p>Mengira bayangan lingkaran di bawah proyeksi sejajar selalu berbentuk lingkaran.</p>
  </details>
  <details>
  <summary><h3>F. Representasi Matriks Proyeksi Sejajar ke Bidang Koordinat</h3></summary>
  <p><strong>Catatan:</strong> Memformulasikan proyeksi sejajar dari ruang 3D ke bidang gambar 2D dalam bentuk perkalian matriks $2 \times 3$ atau $3 \times 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan koordinat bayangan 2D titik ruang $(x, y, z)$ menggunakan matriks proyeksi Cavalier, Cabinet, maupun ortogonal.</p>
  <h4>Poin bahasan</h4><p>Pemetaan linear $(x, y, z) \mapsto (x', z')$; komponen horizontal $x' = x + s_y y \cos\beta$; komponen vertikal $z' = z + s_y y \sin\beta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proyeksi sejajar dengan sumbu muka $(x, z)$ dan sumbu kedalaman $y$ bersudut $\beta$ serta skala $s_y$, koordinat gambar $(x', z')$ diberikan oleh matriks $2 \times 3$: $\begin{pmatrix} x' \\ z' \end{pmatrix} = \begin{pmatrix} 1 &amp; s_y \cos\beta &amp; 0 \\ 0 &amp; s_y \sin\beta &amp; 1 \end{pmatrix} \begin{pmatrix} x \\ y \\ z \end{pmatrix}$ (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan matriks: (1) masukkan $s_y = 0$ untuk proyeksi ortogonal langsung ke bidang $xz$; (2) masukkan $s_y = 1, \beta = 45^\circ$ untuk Cavalier; (3) masukkan $s_y = 0{,}5, \beta = 45^\circ$ untuk Cabinet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik $P(4, 6, 2)$ diproyeksikan dengan proyeksi Cabinet ($\beta = 45^\circ, s_y = 0{,}5$, $\cos 45^\circ = \sin 45^\circ \approx 0{,}707$). Maka $x' = 4 + 0{,}5(6)(0{,}707) \approx 6{,}12$ dan $z' = 2 + 0{,}5(6)(0{,}707) \approx 4{,}12$. Latihan: Tuliskan matriks proyeksi ortogonal dari $(x, y, z)$ ke bidang lantai $(x, y)$ (menghilangkan komponen $z$)! Kunci: $\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \end{pmatrix}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada matriks proyeksi sejajar ke bidang koordinat utama; matriks isometri dibahas di Bab 13. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri proyeksi Bab 8C dengan aljabar koordinat.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi fungsi $\cos\beta$ dan $\sin\beta$ pada baris $x'$ dan $z'$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Proyeksi Tegak Lurus (Ortogonal)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami proyeksi ortogonal—kasus khusus proyeksi sejajar di mana seluruh sinar pemroyeksi jatuh tepat tegak lurus ($90^\circ$) terhadap bidang proyeksi.</p>
  <details>
  <summary><h3>A. Sinar Pemroyeksi Tegak Lurus Bidang Proyeksi ($90^\circ$)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan proyeksi ortogonal titik dan sifat keunikan jarak terpendek dari titik ruang ke bidang proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan proyeksi ortogonal titik pada bidang serta memahami bahwa sinar proyeksi merupakan jarak terpendek ke bidang.</p>
  <h4>Poin bahasan</h4><p>Sinar sejajar vektor normal bidang $\vec{n}$; sudut $90^\circ$ di setiap kaki proyeksi; jarak titik ke bidang $= PP'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi ortogonal suatu titik $P$ pada bidang $\Pi$ adalah titik $P' \in \Pi$ sedemikian hingga ruas $PP'$ tegak lurus terhadap bidang $\Pi$ (sejajar vektor normal $\vec{n}$ bidang $\Pi$). Oleh karena itu, panjang $PP'$ merupakan jarak terpendek dari $P$ ke $\Pi$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi ortogonal: (1) pastikan garis pemroyeksi membentuk sudut $90^\circ$ dengan dua garis tak sejajar pada $\Pi$; (2) proyeksikan setiap titik secara mandiri lurus ke arah normal $\vec{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kubus $ABCD.EFGH$ bersisi $8\text{ cm}$ diletakkan dengan alas $ABCD$ pada bidang $\Pi$. Karena rusuk tegak $AE, BF, CG, DH$ tegak lurus alas, proyeksi ortogonal titik $E, F, G, H$ berturut-turut tepat jatuh di titik $A, B, C, D$. Latihan: Pada kubus yang sama, apakah proyeksi ortogonal titik tengah $EH$ pada bidang alas $ABCD$? Kunci: Titik tengah rusuk $AD$.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konsep dasar proyeksi ortogonal $90^\circ$; rumus vektor pada bidang umum dibahas di Bab 11A. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Mengkhususkan proyeksi sejajar Bab 8A pada arah normal bidang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik $P$ harus selalu di atas bidang $\Pi$ (padahal proyeksi ortogonal berlaku pula bila $P$ di bawah atau menempel di $\Pi$).</p>
  </details>
  <details>
  <summary><h3>B. Sifat Pemendekan Panjang ($L' = L \cos\alpha$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus pemendekan (<em>foreshortening</em>) panjang ruas garis miring di bawah proyeksi ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang bayangan proyeksi ortogonal ruas garis miring dan membuktikan bahwa $L' \le L$.</p>
  <h4>Poin bahasan</h4><p>Sudut inklinasi $\alpha$ garis terhadap bidang $\Pi$; segitiga siku-siku proyeksi; batas $0 \le L' \le L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah ruas garis $AB$ sepanjang $L$ membentuk sudut $\alpha$ ($0^\circ \le \alpha \le 90^\circ$) terhadap bidang proyeksi $\Pi$, panjang proyeksi ortogonalnya adalah $A'B' = L \cos\alpha \le L$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung pemendekan: (1) ukur panjang asli $L$ dan sudut $\alpha$ antara garis dengan bidang $\Pi$; (2) hitung $L' = L \cos\alpha$; (3) sebaliknya, untuk mencari sudut $\alpha$ dari panjang proyeksi, gunakan $\cos\alpha = L'/L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tangga sepanjang $L = 10\text{ m}$ bersandar di dinding membentuk sudut $\alpha = 60^\circ$ terhadap lantai horizontal. Panjang proyeksi ortogonal tangga pada lantai adalah $L' = 10 \cos 60^\circ = 5\text{ m}$. Latihan: Sebuah batang sepanjang $12\text{ cm}$ diproyeksikan tegak lurus ke meja dan bayangannya terukur $6\sqrt{3}\text{ cm}$. Berapakah sudut kemiringan batang terhadap meja? Kunci: $\cos\alpha = \frac{6\sqrt{3}}{12} = \frac{\sqrt{3}}{2} \Rightarrow \alpha = 30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemendekan panjang satu dimensi; pemendekan luas bidang dibahas di Bab 11C. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar aturan skala pemendekan pada Bab 13B dan penentuan panjang sejati pada Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\sin\alpha$ alih-alih $\cos\alpha$ saat $\alpha$ adalah sudut terhadap bidang proyeksi.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Ortogonal ke Tiga Bidang Koordinat Utama</h3></summary>
  <p><strong>Catatan:</strong> Memetakan titik dan objek dalam koordinat ruang $(x, y, z)$ ke bidang $xy$, $xz$, dan $yz$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan koordinat proyeksi ortogonal titik ruang pada ketiga bidang koordinat secara instan.</p>
  <h4>Poin bahasan</h4><p>Penghapusan satu komponen koordinat ($z=0$, $y=0$, atau $x=0$); jarak antar-titik pada tiap bidang proyeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi ortogonal titik $P(x, y, z)$ pada bidang $xy$ ($z=0$) adalah $(x, y, 0)$, pada bidang $xz$ ($y=0$) adalah $(x, 0, z)$, dan pada bidang $yz$ ($x=0$) adalah $(0, y, z)$ (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koordinat 3 arah: (1) nol-kan koordinat yang tegak lurus terhadap bidang target; (2) hitung panjang bayangan di bidang tersebut menggunakan Teorema Pythagoras 2D dari dua koordinat yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruas garis menghubungkan $A(1, 2, 3)$ dan $B(5, 5, 15)$ (panjang sejati $\sqrt{4^2 + 3^2 + 12^2} = 13$). Proyeksinya pada bidang $xy$ menghubungkan $(1,2,0)$ dan $(5,5,0)$ dengan panjang $\sqrt{4^2 + 3^2} = 5$. Latihan: Berapakah panjang proyeksi ruas $AB$ tersebut pada bidang $xz$ dan bidang $yz$? Kunci: Pada bidang $xz$: $\sqrt{4^2 + 12^2} = \sqrt{160} \approx 12{,}65$; pada bidang $yz$: $\sqrt{3^2 + 12^2} = \sqrt{153} \approx 12{,}37$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada tiga bidang koordinat standar yang saling tegak lurus. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis menuju gambar tampak atas, depan, dan samping pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghapus koordinat yang salah saat memproyeksikan ke bidang $xz$ atau $yz$.</p>
  </details>
  <details>
  <summary><h3>D. Proyeksi Garis Sejajar, Miring, dan Tegak Lurus Bidang</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan tiga posisi relatif garis ruang terhadap bidang proyeksi ortogonal beserta ciri khas bayangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali posisi asli sebuah garis ruang hanya dengan mengamati panjang dan posisi proyeksi ortogonalnya pada dua bidang.</p>
  <h4>Poin bahasan</h4><p>Garis sejajar bidang ($\alpha = 0^\circ \Rightarrow L' = L$); garis miring ($0 \lt L' \lt L$); garis tegak lurus bidang ($\alpha = 90^\circ \Rightarrow$ titik tunggal).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam proyeksi ortogonal ke bidang $\Pi$: garis yang sejajar $\Pi$ mempertahankan panjang sejatinya ($L' = L$); garis yang tegak lurus $\Pi$ menyusut menjadi satu titik; dan garis miring memendek menjadi segmen lebih pendek dari panjang sejatinya (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi posisi garis: (1) jika proyeksi garis di bidang tampak atas berupa satu titik, maka garis itu vertikal (tegak lurus bidang atas) sehingga panjang sejatinya pasti tampak di bidang depan dan samping; (2) jika proyeksinya miring di semua bidang tampak, maka garis itu miring rangkap (<em>oblique line</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiang bendera vertikal berujung $A(3, 4, 0)$ dan $B(3, 4, 10)$ terlihat sebagai satu titik $(3, 4)$ pada tampak atas ($xy$), namun tampak penuh sepanjang $10\text{ m}$ pada tampak depan ($xz$) dan tampak samping ($yz$). Latihan: Jika suatu ruas garis memiliki panjang proyeksi sama dengan panjang sejatinya di bidang depan ($xz$) sekaligus berbentuk garis mendatar pada tampak atas ($xy$), bagaimana posisi garis tersebut? Kunci: Garis horizontal yang sejajar bidang depan ($y$ konstan, $z$ berubah atau konstan).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi posisi garis terhadap bidang proyeksi utama; metode putar panjang sejati dibahas di Bab 11E. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Dasar pembacaan garis pada gambar teknik Bab 12 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis yang tampak horizontal pada satu pandangan pasti merupakan panjang sejati garis tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Proyeksi Ortogonal vs Proyeksi Miring</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan, kekurangan, dan fungsi praktis proyeksi ortogonal terhadap proyeksi miring (Cavalier/Cabinet).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis proyeksi yang tepat antara ortogonal dan miring sesuai kebutuhan (fabrikasi presisi vs visualisasi cepat).</p>
  <h4>Poin bahasan</h4><p>Akurasi ukuran dan ketegaklurusan (ortogonal); kemudahan persepsi 3D dalam satu gambar (miring); distorsi kedalaman pada gambar miring.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi ortogonal menyajikan satu muka penuh tanpa distorsi per pandangan sehingga memerlukan beberapa pandangan (<em>multiview</em>) untuk mendefinisikan bentuk 3D secara lengkap, sedangkan proyeksi miring menyajikan kedalaman dalam satu gambar piktorial namun mendistorsi sudut dan lingkaran pada bidang samping/atas (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) gunakan proyeksi ortogonal apabila gambar dipakai sebagai acuan manufaktur/pengukuran langsung di bengkel; (2) gunakan proyeksi miring apabila objek memiliki satu muka kompleks berlubang lingkaran (diletakkan di depan) dan kedalaman sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat roda gigi berlubang banyak pada muka depannya sangat mudah digambar dengan proyeksi Cabinet (muka depan lingkaran tetap digambar pakai jangka $1:1$, ketebalan ditarik $45^\circ$ ke belakang). Namun untuk poros bertingkat penuh detail di setiap sisi, dipakai proyeksi ortogonal tampak majemuk. Latihan: Mengapa proyeksi ortogonal tidak dapat menunjukkan ketebalan benda hanya dari satu gambar tampak depan? Kunci: Karena seluruh rusuk yang searah dengan sinar pemroyeksi tegak lurus menyusut menjadi titik.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan fungsional antara Bab 8C dan Bab 9A–9D. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan dasar proyeksi sebelum masuk ke perhitungan vektor pada garis dan bidang (Bab 10–11).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gambar proyeksi miring untuk mengukur panjang sejati rusuk miring pada sumbu kedalaman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Proyeksi Titik pada Garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proyeksi ortogonal titik dan vektor pada sebuah garis lurus, baik secara geometris (kaki garis tegak lurus) maupun analitik memakai hasil kali titik (<em>dot product</em>) dan persamaan garis.</p>
  <details>
  <summary><h3>A. Kaki Garis Tegak Lurus sebagai Titik Terdekat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keunikan kaki tegak lurus dari sebuah titik ke garis sebagai titik pada garis yang berjarak paling dekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan proyeksi titik pada garis dan membuktikan sifat jarak minimumnya memakai Teorema Pythagoras.</p>
  <h4>Poin bahasan</h4><p>Kaki garis tegak lurus $P' \in \ell$; pertidaksamaan hipotenusa $PQ \gt PP'$ untuk $Q \neq P'$; konstruksi jangka-penggaris.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi ortogonal titik $P$ pada garis $\ell$ adalah titik $P' \in \ell$ sedemikian hingga $PP' \perp \ell$. Untuk sembarang titik $Q \in \ell \setminus \{P'\}$, berlaku $PQ^2 = PP'^2 + P'Q^2 \gt PP'^2$, sehingga $P'$ adalah titik terdekat pada $\ell$ dari $P$ (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konstruksi klasik: (1) jangka berpusat di $P$ memotong garis $\ell$ di dua titik $A$ dan $B$; (2) buat sumbu ruas $AB$ yang pasti melewati $P$; (3) perpotongan sumbu dengan $\ell$ adalah titik tengah $P'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik $P(4, 5)$ diproyeksikan pada garis sumbu-$x$ ($y = 0$). Kaki tegak lurusnya adalah $P'(4, 0)$ dengan jarak terdekat $5$, lebih kecil daripada jarak ke titik lain di sumbu-$x$, misal $Q(1, 0)$ yang berjarak $\sqrt{3^2 + 5^2} = \sqrt{34} \approx 5{,}83$. Latihan: Jika $P$ terletak tepat pada garis $\ell$, di manakah proyeksi ortogonal $P'$? Kunci: Tepat di $P$ itu sendiri ($P' = P$, jarak $= 0$).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konsep geometris jarak minimum pada garis; rumus vektor dan koordinat dibahas di Subbab 10B–10D. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Memperdalam proyeksi ortogonal Bab 9A ke kasus garis satu dimensi.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak miring dari titik ke ujung ruas garis alih-alih menarik garis tegak lurus ke garis pembawa.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Proyeksi Skalar dan Proyeksi Vektor</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus proyeksi skalar bertanda dan vektor proyeksi $\vec{v}$ pada arah vektor $\vec{u}$ memakai hasil kali titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang proyeksi skalar dan komponen vektor proyeksi suatu vektor terhadap vektor acuan.</p>
  <h4>Poin bahasan</h4><p>Proyeksi skalar bertanda $\frac{\vec{v} \cdot \vec{u}}{\|\vec{u}\|}$; vektor proyeksi $\text{proj}_{\vec{u}}\vec{v} = \frac{\vec{v}\cdot\vec{u}}{\|\vec{u}\|^2}\vec{u}$; arti tanda negatif (berlawanan arah $\vec{u}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua vektor tak nol $\vec{v}$ dan $\vec{u}$ (di $\mathbb{R}^2$ maupun $\mathbb{R}^3$), proyeksi vektor $\vec{v}$ pada $\vec{u}$ adalah $\vec{v}_{\parallel} = \text{proj}_{\vec{u}}\vec{v} = \left(\frac{\vec{v} \cdot \vec{u}}{\vec{u} \cdot \vec{u}}\right)\vec{u}$, dengan panjang skalar bertanda $s = \frac{\vec{v} \cdot \vec{u}}{\|\vec{u}\|}$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung vektor proyeksi: (1) hitung hasil kali titik $\vec{v} \cdot \vec{u}$; (2) hitung kuadrat panjang $\|\vec{u}\|^2 = \vec{u} \cdot \vec{u}$; (3) kalikan skalar $\frac{\vec{v} \cdot \vec{u}}{\|\vec{u}\|^2}$ dengan vektor $\vec{u}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan proyeksi vektor $\vec{v} = (5, 2)$ pada $\vec{u} = (3, 4)$. Diperoleh $\vec{v}\cdot\vec{u} = 15 + 8 = 23$ dan $\|\vec{u}\|^2 = 9 + 16 = 25$. Maka $\text{proj}_{\vec{u}}\vec{v} = \frac{23}{25}(3, 4) = (2{,}76;\; 3{,}68)$, dengan panjang skalar $\frac{23}{5} = 4{,}6$. Latihan: Hitung proyeksi skalar dan vektor dari $\vec{a} = (2, -1, 2)$ pada $\vec{b} = (1, 2, 2)$! Kunci: $\vec{a}\cdot\vec{b} = 2 - 2 + 4 = 4$, $\|\vec{b}\|^2 = 9$; skalar $= 4/3$, vektor $= \frac{4}{9}(1, 2, 2) = (4/9,\; 8/9,\; 8/9)$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada vektor di $\mathbb{R}^2$ dan $\mathbb{R}^3$; vektor acuan wajib tak nol ($\|\vec{u}\| \neq 0$). (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat hitung utama untuk jarak titik ke garis (Subbab 10C) dan proyeksi ke bidang (Bab 11A).</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $\|\vec{u}\|$ (bukan $\|\vec{u}\|^2$) saat mengalikan vektor $\vec{u}$, sehingga vektor tidak ternormalisasi.</p>
  </details>
  <details>
  <summary><h3>C. Komponen Tegak Lurus dan Jarak Titik ke Garis</h3></summary>
  <p><strong>Catatan:</strong> Mendekomposisi vektor menjadi komponen sejajar dan tegak lurus garis untuk mencari koordinat kaki proyeksi $P'$ sekaligus jarak $PP'$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan koordinat titik proyeksi $P'$ pada garis yang melewati $A$ berarah $\vec{u}$ serta jarak $PP'$.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi ortogonal $\overrightarrow{AP} = \vec{v}_{\parallel} + \vec{v}_{\perp}$; koordinat kaki proyeksi $P' = A + \vec{v}_{\parallel}$; jarak $d = \|\vec{v}_{\perp}\|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan titik $P$ dan garis $\ell$ yang melewati titik $A$ dengan vektor arah $\vec{u}$. Dengan menulis $\vec{v} = \overrightarrow{AP}$, proyeksi titik $P$ pada $\ell$ adalah $P' = A + \text{proj}_{\vec{u}}\vec{v}$, dan komponen tegak lurusnya $\vec{v}_{\perp} = \vec{v} - \text{proj}_{\vec{u}}\vec{v} = \overrightarrow{P'P}$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koordinat kaki proyeksi: (1) pilih satu titik pangkal $A \in \ell$ dan vektor arah $\vec{u}$; (2) bentuk $\vec{v} = P - A$; (3) hitung $P' = A + \frac{\vec{v}\cdot\vec{u}}{\vec{u}\cdot\vec{u}}\vec{u}$; (4) verifikasi $\overrightarrow{P'P} \cdot \vec{u} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan proyeksi $P(5, 7)$ pada garis yang melewati $A(1, 1)$ dengan arah $\vec{u} = (3, 4)$. Diperoleh $\vec{v} = (4, 6)$, $\vec{v}\cdot\vec{u} = 12 + 24 = 36$, dan $\|\vec{u}\|^2 = 25$. Maka $P' = (1, 1) + \frac{36}{25}(3, 4) = (5{,}32;\; 6{,}76)$. Cek: $\overrightarrow{P'P} = (-0{,}32;\; 0{,}24)$ dan $(-0{,}32)(3) + (0{,}24)(4) = 0$! Latihan: Berapakah jarak titik $P(5,7)$ ke garis tersebut? Kunci: $\|\overrightarrow{P'P}\| = \sqrt{(-0{,}32)^2 + (0{,}24)^2} = 0{,}4$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk garis di bidang $\mathbb{R}^2$ maupun ruang $\mathbb{R}^3$. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 10B ke garis yang tidak melewati titik asal $(0,0)$.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kembali titik pangkal $A$ setelah menghitung $\text{proj}_{\vec{u}}\overrightarrow{AP}$.</p>
  </details>
  <details>
  <summary><h3>D. Proyeksi pada Garis $ax + by + c = 0$ di Bidang Kartesius</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus aljabar langsung untuk mencari titik proyeksi $P'(x', y')$ dari $P(x_0, y_0)$ pada garis umum $ax + by + c = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat proyeksi ortogonal titik pada garis $ax + by + c = 0$ tanpa mengubah garis ke bentuk parametrik.</p>
  <h4>Poin bahasan</h4><p>Vektor normal garis $\vec{n} = (a, b)$; pergeseran sepanjang normal $P' = P - t\vec{n}$; rumus tertutup $x', y'$ dan jarak $d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena vektor $\vec{n} = (a, b)$ tegak lurus terhadap garis $\ell: ax + by + c = 0$, proyeksi $P'(x', y')$ dari $P(x_0, y_0)$ memenuhi $(x', y') = (x_0, y_0) - \frac{ax_0 + by_0 + c}{a^2 + b^2}(a, b)$, dan jaraknya $d = \frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}$ (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur langsung: (1) evaluasi $k = ax_0 + by_0 + c$; (2) bagi dengan $a^2 + b^2$ menjadi parameter $t = \frac{k}{a^2+b^2}$; (3) hitung $x' = x_0 - a t$ dan $y' = y_0 - b t$ (catatan: bila digandakan $-2t$, diperoleh pencerminan titik!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan proyeksi titik $P(6, 5)$ pada garis $3x + 4y - 13 = 0$. Hitung $k = 3(6) + 4(5) - 13 = 25$ dan $a^2 + b^2 = 9 + 16 = 25$, sehingga $t = 25/25 = 1$. Maka $x' = 6 - 3(1) = 3$ dan $y' = 5 - 4(1) = 1$, yaitu $P'(3, 1)$ (cek: $3(3)+4(1)-13 = 0$!). Latihan: Tentukan proyeksi titik $Q(-1, 4)$ pada garis $x - 2y + 4 = 0$! Kunci: $k = -1 - 8 + 4 = -5$, $a^2+b^2 = 5$, $t = -1$, sehingga $Q' = (-1 - 1(-1),\; 4 - (-2)(-1)) = (0, 2)$.</p>
  <h4>Batas Cakupan</h4><p>Khusus garis di bidang $\mathbb{R}^2$ ($a^2 + b^2 \gt 0$). (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan kasus 2D dari Subbab 10C dan menjadi pola bagi rumus proyeksi pada bidang datar 3D (Bab 11A).</p>
  <h4>Kesalahan umum</h4><p>Salah tanda ketika menghitung $x_0 - at$ (menambahkannya alih-alih menguranginya) atau lupa bahwa pencerminan memakai faktor $2t$.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Proyeksi Titik pada Segitiga dan Ruas Garis</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan proyeksi titik pada garis untuk mencari titik tinggi segitiga, panjang segmen proyeksi, dan titik pada segmen terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah kaki tegak lurus jatuh di dalam ruas garis terbatas atau di perpanjangannya, serta menghitung garis tinggi segitiga.</p>
  <h4>Poin bahasan</h4><p>Parameter posisi $u = \frac{\overrightarrow{AP}\cdot\overrightarrow{AB}}{\|\overrightarrow{AB}\|^2}$ pada segmen $AB$; uji $0 \le u \le 1$; aplikasi garis tinggi $\triangle ABC$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika segmen dibatasi oleh titik ujung $A$ dan $B$, parameter proyeksi $u = \frac{\overrightarrow{AP} \cdot \overrightarrow{AB}}{\|\overrightarrow{AB}\|^2}$ menentukan posisi kaki $P'$: berada di dalam segmen $AB$ apabila $0 \le u \le 1$, sebelum $A$ apabila $u \lt 0$, dan melewati $B$ apabila $u \gt 1$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur proyeksi pada segmen terbatas: (1) hitung $u$; (2) jika $0 \le u \le 1$, titik terdekat pada segmen adalah $P' = A + u\overrightarrow{AB}$; (3) jika $u \lt 0$, titik terdekat pada segmen terbatas adalah $A$; jika $u \gt 1$, titik terdekat adalah $B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada segitiga dengan titik sudut $A(0,0)$, $B(6,0)$, dan $C(8,4)$, tentukan kaki garis tinggi dari $C$ ke garis $AB$ serta panjang garis tingginya. Diperoleh $\overrightarrow{AB} = (6,0)$, $\overrightarrow{AC} = (8,4)$, sehingga $u = \frac{48}{36} = \frac{4}{3} \gt 1$. Artinya kaki garis tinggi jatuh di luar segmen $AB$ pada perpanjangannya di $C'(8, 0)$ (segitiga tumpul di $B$!) dengan tinggi $4$. Latihan: Tentukan kaki garis tinggi dari $C(2, 5)$ pada segmen $AB$ dengan $A(0, 1)$ dan $B(4, 1)$! Kunci: $u = \frac{(2,4)\cdot(4,0)}{16} = 0{,}5 \in [0, 1]$, sehingga kaki tinggi berada tepat di tengah $AB$ yaitu $C'(2, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi geometri analitik elementer untuk ruas garis dan segitiga. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan aplikasi praktis sebelum naik ke proyeksi pada bidang datar di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan proyeksi titik sudut segitiga selalu jatuh di dalam sisi alas segitiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Proyeksi pada Bidang Datar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas proyeksi ortogonal ke ruang tiga dimensi—memproyeksikan titik, garis, dan luas bangun datar pada bidang sembarang, serta memperkenalkan metode Monge dan teknik mencari panjang sejati.</p>
  <details>
  <summary><h3>A. Proyeksi Ortogonal Titik pada Bidang Melalui Vektor Normal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus koordinat proyeksi titik ruang $P(x_0, y_0, z_0)$ pada bidang $ax + by + cz + d = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan koordinat titik proyeksi ortogonal di ruang $\mathbb{R}^3$ pada bidang datar sembarang.</p>
  <h4>Poin bahasan</h4><p>Vektor normal bidang $\vec{n} = (a, b, c)$; garis normal $P - t\vec{n}$; jarak titik ke bidang.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi ortogonal titik $P(x_0, y_0, z_0)$ pada bidang $\Pi: ax + by + cz + d = 0$ memiliki koordinat $P' = (x_0, y_0, z_0) - \frac{ax_0 + by_0 + cz_0 + d}{a^2 + b^2 + c^2}(a, b, c)$, dengan jarak terdekat $\frac{|ax_0 + by_0 + cz_0 + d|}{\sqrt{a^2 + b^2 + c^2}}$ (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koordinat 3D: (1) pastikan persamaan bidang berbentuk $ax + by + cz + d = 0$; (2) hitung $t = \frac{ax_0 + by_0 + cz_0 + d}{a^2 + b^2 + c^2}$; (3) tentukan $P' = (x_0 - at,\; y_0 - bt,\; z_0 - ct)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyeksi titik $P(4, 3, 5)$ pada bidang $x + 2y + 2z - 11 = 0$. Diperoleh pembilang $4 + 6 + 10 - 11 = 9$ dan penyebut $1^2 + 2^2 + 2^2 = 9$, sehingga $t = 1$. Jadi $P' = (4 - 1,\; 3 - 2,\; 5 - 2) = (3, 1, 3)$ (cek: $3 + 2(1) + 2(3) - 11 = 0$). Latihan: Berapakah jarak titik $P(4, 3, 5)$ ke bidang tersebut? Kunci: $\|t\vec{n}\| = 1 \times \sqrt{1+4+4} = 3$.</p>
  <h4>Batas Cakupan</h4><p>Khusus proyeksi ortogonal titik ke bidang di $\mathbb{R}^3$. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Generalisasi 3D langsung dari Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memindahkan konstanta $d$ ke ruas kiri (atau keliru tanda $+d$ vs $= d$).</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi Garis pada Bidang dan Sudut Kemiringan Garis-Bidang</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan sudut antara garis dan bidang melalui sudut antara garis asal dengan proyeksi ortogonalnya pada bidang tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan garis proyeksi pada bidang serta menghitung sudut kemiringan garis terhadap bidang.</p>
  <h4>Poin bahasan</h4><p>Garis proyeksi $g'$ sebagai penghubung proyeksi dua titik pada $g$; sudut garis-bidang $\alpha = 90^\circ - \phi$ (dengan $\phi$ sudut ke vektor normal); hubungan $\sin\alpha = \frac{|\vec{u}\cdot\vec{n}|}{\|\vec{u}\|\|\vec{n}\|}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut antara garis $g$ (berarah $\vec{u}$) dan bidang $\Pi$ (bernormal $\vec{n}$) adalah sudut lancip $\alpha$ antara $g$ dan proyeksi ortogonalnya $g'$ pada $\Pi$, yang memenuhi $\sin\alpha = \frac{|\vec{u} \cdot \vec{n}|}{\|\vec{u}\|\|\vec{n}\|}$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan: (1) untuk menggambar $g'$, proyeksikan dua titik pada $g$ (atau satu titik $P \in g$ dan titik tembus $T = g \cap \Pi$); (2) hitung sudut $\alpha$ lewat $\sin\alpha = \frac{|\vec{u}\cdot\vec{n}|}{\|\vec{u}\|\|\vec{n}\|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis berarah $\vec{u} = (1, 1, \sqrt{2})$ terhadap bidang lantai $z = 0$ ($\vec{n} = (0, 0, 1)$) memenuhi $\sin\alpha = \frac{\sqrt{2}}{\sqrt{1+1+2}\cdot 1} = \frac{\sqrt{2}}{2} \Rightarrow \alpha = 45^\circ$. Latihan: Pada kubus $ABCD.EFGH$ bersisi $a$, berapakah sudut antara diagonal ruang $AG$ dan bidang alas $ABCD$? Kunci: Proyeksi $AG$ di alas adalah $AC = a\sqrt{2}$, dan tinggi $CG = a$, sehingga $\tan\alpha = \frac{a}{a\sqrt{2}} = \frac{1}{\sqrt{2}} \approx 0{,}707 \Rightarrow \alpha \approx 35{,}26^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada garis dan bidang datar di $\mathbb{R}^3$. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan proyeksi titik (11A) dengan rumus pemendekan panjang (Bab 9B).</p>
  <h4>Kesalahan umum</h4><p>Memakai $\cos\alpha$ pada rumus $\frac{|\vec{u}\cdot\vec{n}|}{\|\vec{u}\|\|\vec{n}\|}$ (padahal nilai itu adalah $\sin\alpha$ karena $\vec{n}$ tegak lurus bidang).</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Luas Bangun Datar pada Bidang Miring ($L' = L \cos\theta$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa luas bayangan ortogonal suatu bangun datar pada bidang lain sebanding dengan kosinus sudut antara kedua bidang ($L' = L \cos\theta$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung luas proyeksi ortogonal poligon atau lingkaran pada bidang miring serta sudut antara dua bidang.</p>
  <h4>Poin bahasan</h4><p>Sudut dihedral $\theta$ antara bidang asal dan bidang proyeksi; dimensi sejajar garis potong tetap ($1$), dimensi tegak lurus menyusut ($\cos\theta$); rumus $L_{\text{proyeksi}} = L_{\text{asal}} \cos\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila bangun datar seluas $L$ terletak pada bidang $\Pi_1$ yang membentuk sudut $\theta$ ($0^\circ \le \theta \le 90^\circ$) dengan bidang $\Pi_2$, maka luas proyeksi ortogonalnya pada $\Pi_2$ adalah $L' = L \cos\theta$ (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung luas proyeksi: (1) tentukan luas sejati $L$ pada bidang miring; (2) cari sudut dihedral $\theta$ antara kedua bidang (melalui normal $\cos\theta = \frac{|\vec{n}_1 \cdot \vec{n}_2|}{\|\vec{n}_1\|\|\vec{n}_2\|}$); (3) kalikan $L$ dengan $\cos\theta$ (berlaku untuk persegi, segitiga, maupun lingkaran yang menjadi elips!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atap miring berbentuk persegi panjang seluas $L = 40\text{ m}^2$ memiliki kemiringan $\theta = 30^\circ$ terhadap lantai horizontal. Luas denah lantai di bawah atap tersebut adalah $L' = 40 \cos 30^\circ = 20\sqrt{3} \approx 34{,}64\text{ m}^2$. Latihan: Jika luas denah segitiga pada tampak atas adalah $18\text{ cm}^2$ dan bidang segitiga miring $60^\circ$ terhadap bidang alas, berapakah luas sejati segitiga tersebut? Kunci: $L = \frac{18}{\cos 60^\circ} = 36\text{ cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk bangun datar utuh yang terletak pada satu bidang datar; benda lengkung tidak termasuk. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Perluasan dua dimensi dari rumus pemendekan 1D pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan luas dengan $\cos^2\theta$ (hanya sisi yang tegak lurus garis engsel yang memendek sebesar $\cos\theta$, sedangkan sisi sejajar engsel tetap).</p>
  </details>
  <details>
  <summary><h3>D. Metode Monge: Dua Bidang Saling Tegak Lurus</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode geometri deskriptif Gaspard Monge yang memproyeksikan objek ke bidang horizontal ($H$) dan frontal ($V$) lalu merebahkan keduanya ke satu lembar kertas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menggambar proyeksi Monge dua pandangan untuk titik dan ruas garis ruang.</p>
  <h4>Poin bahasan</h4><p>Bidang horizontal $H$ dan bidang frontal $V$; sumbu lipat (<em>ground line</em> $x$); pelurusan proyektor vertikal antara tampak atas $A'$ dan tampak depan $A''$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam metode Monge, titik $A(x, y, z)$ diproyeksikan ortogonal ke bidang horizontal $H$ menjadi $A'(x, y)$ dan ke bidang frontal $V$ menjadi $A''(x, z)$. Ketika bidang $H$ diputar $90^\circ$ ke bawah di sepanjang sumbu $x$, titik $A'$ dan $A''$ selalu segaris vertikal pada absis $x$ yang sama (DOKUMEN.PUB / Descriptive Geometry).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca-gambar Monge: (1) buat garis sumbu lipat horizontal $x$; (2) tempatkan proyeksi frontal $A''$ di atas sumbu $x$ sejauh ketinggian $z$; (3) tempatkan proyeksi horizontal $A'$ tepat vertikal di bawah $A''$ sejauh kedalaman $y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik $A(3, 4, 5)$ pada diagram Monge memiliki $A''$ berjarak $5\text{ cm}$ di atas sumbu $x$, dan $A'$ berjarak $4\text{ cm}$ tepat di bawah sumbu $x$ pada garis vertikal $x = 3\text{ cm}$. Latihan: Jika $B'$ dan $B''$ berimpit tepat pada sumbu $x$, di manakah letak titik $B$ dalam ruang 3D? Kunci: Tepat berada di garis perpotongan bidang $H$ dan $V$ ($y = 0, z = 0$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem dua bidang Monge ($H$ dan $V$); sistem tiga bidang kubus kaca dibahas di Bab 12. (Sumber: DOKUMEN.PUB / Descriptive Geometry).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan koordinat 3D (Bab 9C) dengan sistem gambar tampak majemuk Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tidak menempatkan $A'$ dan $A''$ pada satu garis proyektor vertikal yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan Panjang Sejati Ruas Garis Miring</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konstruksi segitiga siku-siku Monge untuk menemukan panjang asli ruas garis miring rangkap dari dua gambar proyeksinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan panjang sejati (<em>true length</em>) dan sudut kemiringan garis miring hanya dari tampak atas dan tampak depan.</p>
  <h4>Poin bahasan</h4><p>Panjang proyeksi horizontal $L_H$; selisih ketinggian $\Delta z = |z_B - z_A|$; konstruksi segitiga siku-siku pembantu $L_{\text{sejati}} = \sqrt{L_H^2 + \Delta z^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika proyeksi horizontal suatu ruas garis $AB$ memiliki panjang $L_H = \sqrt{\Delta x^2 + \Delta y^2}$ dan proyeksi frontalnya menunjukkan selisih ketinggian $\Delta z$, maka panjang sejati ruas garis $AB$ adalah sisi miring segitiga siku-siku dengan kaki $L_H$ dan $\Delta z$: $L = \sqrt{L_H^2 + \Delta z^2}$ (DOKUMEN.PUB / Descriptive Geometry).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur grafis dan hitung: (1) ukur panjang proyeksi atas $A'B' = L_H$; (2) ukur selisih tinggi $\Delta z$ antara $A''$ dan $B''$ pada tampak depan; (3) dirikan segmen tegak lurus sepanjang $\Delta z$ di ujung $A'B'$ untuk membentuk hipotenusa sepanjang $L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tampak atas sebuah pipa miring memiliki panjang proyeksi $L_H = 12\text{ cm}$, sedangkan pada tampak depan ujung-ujungnya memiliki beda ketinggian $\Delta z = 5\text{ cm}$. Panjang pipa sesungguhnya adalah $\sqrt{12^2 + 5^2} = 13\text{ cm}$, dengan kemiringan terhadap lantai $\tan\alpha = 5/12$ ($\alpha \approx 22{,}6^\circ$). Latihan: Jika panjang tampak depan suatu kabel adalah $L_V = 8\text{ cm}$ dan beda kedalaman pada tampak atas adalah $\Delta y = 6\text{ cm}$, berapakah panjang sejati kabel tersebut? Kunci: $\sqrt{8^2 + 6^2} = 10\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Khusus penentuan panjang sejati ruas garis lurus dari dua pandangan ortogonal. (Sumber: DOKUMEN.PUB / Descriptive Geometry).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung metode Monge (Subbab 11D) dan berguna bagi gambar teknik Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kuadrat panjang tampak atas dan tampak depan langsung ($\sqrt{L_H^2 + L_V^2}$), padahal komponen $\Delta x$ terhitung dua kali!</p>
  </details>
  <details>
  <summary><h3>F. Proyeksi Sentral Sederhana pada Bidang Pandang</h3></summary>
  <p><strong>Catatan:</strong> Memberikan formulasi koordinat dasar untuk proyeksi sentral (kamera lubang jarum) dari ruang 3D ke bidang gambar $z = f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat titik bayangan pada proyeksi sentral sederhana dan menjelaskan sifat pembagian oleh kedalaman $z$.</p>
  <h4>Poin bahasan</h4><p>Pusat proyeksi di $(0,0,0)$; bidang layar $z = f$; rasio kesebangunan $(x', y') = \left(\frac{f x}{z},\; \frac{f y}{z}\right)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kamera lubang jarum berpusat di $O(0,0,0)$ dan bidang gambar di $z = f \gt 0$, setiap titik $P(x, y, z)$ ($z \gt 0$) terpetakan ke titik layar $P'\left(\frac{fx}{z},\; \frac{fy}{z},\; f\right)$ melalui kesebangunan segitiga siku-siku (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung proyeksi sentral: (1) pastikan $z \gt 0$ (objek di depan pusat pandang); (2) bagi koordinat $x$ dan $y$ dengan kedalaman $z$; (3) kalikan dengan jarak layar $f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bidang layar berada pada $f = 10\text{ cm}$. Dua tiang setinggi $y = 40\text{ cm}$ diletakkan masing-masing pada jarak $z_1 = 50\text{ cm}$ dan $z_2 = 100\text{ cm}$. Tinggi tiang pada gambar layar adalah $y_1' = \frac{10 \times 40}{50} = 8\text{ cm}$ dan $y_2' = \frac{10 \times 40}{100} = 4\text{ cm}$ (makin jauh makin kecil!). Latihan: Ke mana titik-titik yang makin jauh ($z \to \infty$) pada dua rel sejajar $x = \pm 50, y = -20$ memusat di layar? Kunci: Keduanya memusat ke titik hilang bersama $(0, 0, f)$!</p>
  <h4>Batas Cakupan</h4><p>Pengenalan rumus dasar proyeksi perspektif satu titik hilang; teori geometri proyektif penuh berada di luar buku ini. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Mengkuantifikasi perbedaan proyeksi sentral vs sejajar yang diperkenalkan pada Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Mengira tinggi bayangan berkurang secara linear terhadap jarak $z$ (padahal berbanding terbalik $1/z$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Menggambar Tampak Atas dan Samping</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan standar gambar teknik multiview—memproyeksikan benda 3D ke dalam tiga pandangan utama (tampak depan, tampak atas, dan tampak samping) beserta konvensi garis dan proyeksinya.</p>
  <details>
  <summary><h3>A. Sistem Kubus Kaca dan Tiga Tampak Utama</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan analogi kotak kaca transparan (<em>glass box</em>) untuk membungkus objek dan membentangkan enam sisinya menjadi tampak atas, depan, dan samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah pandang tampak depan, atas, dan samping serta membentangkan kotak proyeksi menjadi bidang datar.</p>
  <h4>Poin bahasan</h4><p>Enam sisi kubus kaca; tiga pandangan utama (depan, atas, samping kanan/kiri); pengawetan lebar, tinggi, dan kedalaman antar-tampak.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam metode kubus kaca, objek dibayangkan berada di dalam kotak transparan dengan enam dinding yang saling tegak lurus. Proyeksi ortogonal pada dinding depan, atas, dan samping membentuk tiga tampak utama yang berbagi ukuran dimensi berpasangan: lebar ($x$) pada tampak depan &amp; atas, tinggi ($z$) pada depan &amp; samping, serta kedalaman ($y$) pada atas &amp; samping (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan tampak utama: (1) pilih arah tampak depan yang paling banyak memperlihatkan ciri bentuk dan sisi terpanjang objek; (2) putar $90^\circ$ ke atas untuk tampak atas, dan $90^\circ$ ke samping untuk tampak samping.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah balok berukuran panjang $10\text{ cm}$, kedalaman $6\text{ cm}$, dan tinggi $4\text{ cm}$ menghasilkan tampak depan $10 \times 4\text{ cm}$, tampak atas $10 \times 6\text{ cm}$, dan tampak samping $6 \times 4\text{ cm}$. Latihan: Dimensi apa saja yang harus selalu sama persis antara tampak depan dan tampak samping? Kunci: Dimensi ketinggian ($z$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan dan pembentangan tiga tampak utama. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Mengembangkan metode dua bidang Monge (Bab 11D) menjadi sistem tiga tampak gambar teknik.</p>
  <h4>Kesalahan umum</h4><p>Menggambar tampak atas dengan lebar yang tidak sejajar dan tidak sama panjang dengan tampak depan.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi Amerika (Kuadran III) vs Proyeksi Eropa (Kuadran I)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tata letak penempatan tampak atas dan tampak samping antara standar Amerika (ISO-A) dan standar Eropa (ISO-E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan simbol serta aturan penempatan tampak pada proyeksi Kuadran I (Eropa) dan Kuadran III (Amerika).</p>
  <h4>Poin bahasan</h4><p>Urutan pengamat–bidang–objek (Kuadran III) vs pengamat–objek–bidang (Kuadran I); letak tampak atas dan samping kiri/kanan; simbol kerucut terpancung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada <strong>Proyeksi Eropa (Kuadran I)</strong>, bidang proyeksi berada di belakang objek sehingga tampak atas diletakkan di <em>bawah</em> tampak depan dan tampak samping kiri diletakkan di <em>kanan</em> tampak depan. Pada <strong>Proyeksi Amerika (Kuadran III)</strong>, bidang proyeksi berada di antara pengamat dan objek sehingga tampak atas diletakkan di <em>atas</em> tampak depan dan tampak samping kanan di <em>kanan</em> tampak depan (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi standar: (1) periksa simbol proyeksi di etiket (lingkaran konsentris di sebelah kiri trapesium = Eropa/Kuadran I; di sebelah kanan = Amerika/Kuadran III); (2) tempatkan setiap pandangan sesuai aturan kuadran yang dipilih tanpa mencampur keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tangga bertingkat menghadap ke kiri memiliki sisi tinggi di kanan. Pada proyeksi Amerika (Kuadran III), tampak samping kanan diletakkan di sebelah kanan tampak depan. Namun pada proyeksi Eropa (Kuadran I), tampak dari sisi kiri diletakkan di sebelah kanan tampak depan. Latihan: Mengapa pencampuran letak tampak Eropa dan Amerika dalam satu gambar kerja sangat berbahaya? Kunci: Karena operator bengkel akan membaca sisi kiri benda sebagai sisi kanan, menghasilkan komponen terbalik (cermin).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aturan tata letak Kuadran I dan III sesuai standar gambar teknik. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam kajian kasus gambar teknik pada Bab 17C dan proyek mini Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan tampak atas di atas tampak depan sambil meletakkan tampak samping kiri di kanan tampak depan (mencampur Kuadran I dan III).</p>
  </details>
  <details>
  <summary><h3>C. Konvensi Garis Tampak, Garis Tersembunyi, dan Garis Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hirarki jenis garis ISO pada gambar tampak majemuk agar fitur internal seperti lubang dan alur belakang terbaca jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan dan membedakan garis tepi nyata, garis gores tersembunyi, serta garis sumbu simetri sesuai prioritas garis.</p>
  <h4>Poin bahasan</h4><p>Garis tebal kontinu (tepi terlihat); garis gores putus-putus sedang (tepi tersembunyi/<em>hidden line</em>); garis gores-titik tipis (sumbu pusat); urutan prioritas garis tumpang tindih.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam standar gambar proyeksi ortogonal, tepi yang terlihat langsung digambar dengan <strong>garis kontinu tebal</strong>, tepi terhalang di balik permukaan digambar dengan <strong>garis putus-putus</strong> (<em>dashed</em>), dan sumbu simetri atau pusat lubang digambar dengan <strong>garis sumbu</strong> (gores panjang-pendek bergantian tipis), dengan urutan prioritas: garis nyata &gt; garis tersembunyi &gt; garis sumbu (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penggambaran fitur tersembunyi: (1) lacak batas lubang atau ceruk dari tampak lain memakai garis bantu tipis; (2) gambar garis putus-putus mulai tepat menyentuh garis batas luar (jangan menyisakan celah mengambang); (3) jika garis nyata menumpuk di posisi yang sama dengan garis tersembunyi, tampilkan hanya garis nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah balok berlubang silinder tembus dari atas ke bawah tampak sebagai lingkaran utuh pada tampak atas, tetapi pada tampak depan dan samping dinding lubangnya digambar sebagai dua garis vertikal putus-putus yang diapit satu garis sumbu di tengahnya. Latihan: Jika sebuah alur persegi terlihat di tampak depan, tetapi berimpit dengan lubang di bagian belakang pada koordinat yang sama, garis mana yang digambar? Kunci: Garis kontinu tebal (garis nyata mengalahkan garis tersembunyi).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tiga jenis garis utama gambar tampak tiga arah. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Esensial untuk membaca dan menyusun gambar tampak pada Subbab 12D–12E dan Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan garis putus-putus untuk lubang tembus atau tidak menggambar garis sumbu pada benda silindris.</p>
  </details>
  <details>
  <summary><h3>D. Penyelarasan Antar-Tampak dengan Garis Bantu $45^\circ$ (Mitre Line)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik penyelarasan mekanis antara tampak atas dan tampak samping menggunakan garis pantul bersudut $45^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan dimensi kedalaman dari tampak atas ke tampak samping secara akurat memakai garis $45^\circ$ tanpa mengukur ulang dengan penggaris.</p>
  <h4>Poin bahasan</h4><p>Garis proyektor vertikal (depan–atas) dan horizontal (depan–samping); garis pantul $45^\circ$ (<em>mitre line</em>) di kuadran kosong; jaminan kesamaan kedalaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis bantu $45^\circ$ adalah garis diagonal bergradien $\pm 1$ yang ditarik dari titik pertemuan batas tampak atas dan tampak samping (pada sudut $45^\circ$ terhadap sumbu horizontal dan vertikal), berfungsi memantulkan garis proyektor horizontal dari tampak atas menjadi garis proyektor vertikal tepat ke tampak samping sehingga setiap koordinat kedalaman $y$ otomatis sama (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur gambar dengan <em>mitre line</em>: (1) tarik garis tipis dari sudut kanan atas batas tampak depan (pada Kuadran III) membentuk sudut $45^\circ$ ke kanan atas; (2) tarik garis horizontal dari setiap fitur kedalaman di tampak atas sampai menyentuh garis $45^\circ$; (3) belokkan tegak lurus ke bawah menuju tampak samping.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tampak atas sebuah blok menunjukkan takikan sedalam $2{,}5\text{ cm}$ dari muka depan. Dengan menarik garis horizontal dari takikan hingga memantul di garis $45^\circ$ lalu turun ke tampak samping kanan, lebar takikan pada tampak samping otomatis tergambar tepat $2{,}5\text{ cm}$ tanpa perlu diukur lagi. Latihan: Di kuadran manakah garis $45^\circ$ ditempatkan jika kita memakai proyeksi Eropa (Kuadran I) dengan tampak atas di bawah dan tampak samping kiri di kanan? Kunci: Di kuadran kanan bawah (miring ke kanan bawah dari sudut kanan bawah kotak tampak depan).</p>
  <h4>Batas Cakupan</h4><p>Teknik konstruksi penyelarasan 2D untuk memastikan konsistensi tiga pandangan. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran ruang dari Bab 12A dengan teknik menggambar cepat Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Menarik garis $45^\circ$ dari pojok benda yang menonjol, bukan dari garis tepi pembatas terluar tampak depan.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Kembali Bentuk 3D dari Tiga Tampak 2D</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan rekonstruksi spasial untuk membayangkan dan memvalidasi objek 3D unik dari tiga gambar proyeksi ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bentuk 3D dari tiga tampak 2D dan mengidentifikasi kapan dua tampak saja belum cukup (ambigu).</p>
  <h4>Poin bahasan</h4><p>Pemetaan setiap titik/garis di tiga pandangan secara serentak; eliminasi kandidat bentuk yang kontradiktif; perlunya tampak ketiga untuk menghilangkan ambiguitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekonstruksi 3D dilakukan dengan berpotongan ruang (<em>visual hull</em>): setiap tampak membatasi siluet ekstrusi objek sepanjang sumbu pandangnya, dan irisan ketiga ekstrusi tersebut beserta garis tersembunyinya menentukan geometri benda secara unik (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca 3 tampak: (1) baca siluet terluar balok pembungkus dari ketiga tampak; (2) cocokkan setiap bidang tertutup pada tampak depan dengan letak kedalamannya di tampak atas/samping (apakah rata depan, mundur ke belakang, atau miring); (3) periksa garis putus-putus untuk lubang atau ceruk tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu benda memiliki tampak depan berupa persegi $4 \times 4\text{ cm}$ dan tampak samping berupa persegi $4 \times 4\text{ cm}$. Dua tampak itu saja masih ambigu: benda bisa berupa kubus $4 \times 4 \times 4$ atau silinder tegak berdiameter $4$ dan tinggi $4$! Tampak ataslah yang memutuskannya (persegi vs lingkaran). Latihan: Jika tampak depan, tampak atas, dan tampak samping semuanya berupa segitiga sama kaki berukuran alas $6\text{ cm}$ dan tinggi $6\text{ cm}$ (tanpa garis bagi tambahan di alasnya), bangun apakah itu? Kunci: Limas atau tetrahedron/kerucut tidak mungkin karena tampak atas kerucut adalah lingkaran; tiga segitiga identik dengan sumbu berpotongan dapat berupa bidang miring atau piramida bersisi tertentu—periksa letak puncak di ketiga pandangan!</p>
  <h4>Batas Cakupan</h4><p>Fokus pada teknik rekonstruksi logis untuk benda bertingkat dan bersudut sederhana menuju Bab 18D. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi keterampilan inti uji baca silang pada Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat satu tampak saja dan langsung menebak benda 3D-nya tanpa memeriksa kesesuaian dua tampak lainnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Proyeksi Isometri Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji proyeksi isometri sebagai bentuk aksonometri paling populer yang menampilkan tiga muka benda dalam satu pandangan tunggal bersumbu simetris $120^\circ$.</p>
  <details>
  <summary><h3>A. Sudut Sumbu Isometri $30^\circ$-$30^\circ$-$90^\circ$ dan Rasio Aksonometrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan orientasi tiga sumbu utama proyeksi isometri terhadap garis horizontal dan sudut antar-sumbunya sebesar $120^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyiapkan kerangka sumbu isometri bersudut $30^\circ$-$30^\circ$-$90^\circ$ dan menjelaskan simetri ketiga sumbu utamanya.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal $z$ ($90^\circ$); sumbu $x$ dan $y$ membentuk $30^\circ$ ke kiri dan kanan garis horizontal; sudut $120^\circ$ antar-sumbu.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi isometri adalah proyeksi ortogonal khusus di mana ketiga sumbu koordinat ruang $(x, y, z)$ membentuk sudut yang sama besar terhadap bidang proyeksi ($\arcsin(1/\sqrt{3}) \approx 35{,}26^\circ$), sehingga bayangan ketiga sumbu terpisah tepat $120^\circ$ satu sama lain: sumbu $z$ vertikal dan sumbu $x, y$ miring $30^\circ$ terhadap horizontal (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembuatan sumbu: (1) tarik garis bantu horizontal tipis; (2) dari titik asal $O$, tarik sumbu $z$ tegak lurus ke atas ($90^\circ$); (3) gunakan penggaris segitiga $30^\circ\text{–}60^\circ$ untuk menarik sumbu $x$ ke kiri atas $30^\circ$ dan sumbu $y$ ke kanan atas $30^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kubus diputar $45^\circ$ mengelilingi sumbu vertikal lalu dimiringkan ke depan sebesar $35{,}26^\circ$ hingga diagonal ruangnya tepat mengarah ke pengamat. Pada posisi ini ketiga muka kubus tampak simetris membentuk huruf Y dengan sudut antar-rusuk $120^\circ$. Latihan: Jika sudut kedua sumbu mendatar adalah $30^\circ$ di atas garis horizontal, berapakah sudut antara sumbu $x$ dan sumbu $z$? Kunci: $180^\circ - 60^\circ = 120^\circ$ (atau $90^\circ + 30^\circ = 120^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri sumbu isometri normal; varian terbalik/horizontal hanya disebut singkat. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Mengkhususkan proyeksi ortogonal Bab 9 menjadi gambar piktorial 3D tunggal.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kedua sumbu alas dengan sudut $45^\circ$ seperti proyeksi miring alih-alih $30^\circ$.</p>
  </details>
  <details>
  <summary><h3>B. Skala Pemendekan Teoretis ($\approx 0{,}816$) vs Gambar Isometri Standar ($1:1$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan <em>proyeksi isometri</em> murni (yang memendek sebesar $\sqrt{2/3} \approx 0{,}816$) dari <em>gambar isometri</em> praktis berskala penuh $1:1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang terproyeksi teoretis $0{,}816L$ dan memahami alasan standar industri menggambar skala $1:1$ langsung di sumbu.</p>
  <h4>Poin bahasan</h4><p>Faktor pemendekan isometri $\cos(35{,}26^\circ) = \sqrt{2/3} \approx 0{,}8165$; perbedaan istilah <em>isometric projection</em> vs <em>isometric drawing</em>; penyederhanaan $1:1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara matematis, karena ketiga sumbu membentuk sudut $\alpha \approx 35{,}26^\circ$ dengan bidang gambar, setiap panjang $L$ sepanjang sumbu isometri memendek menjadi $L' = L \cos(35{,}26^\circ) = \sqrt{\frac{2}{3}} L \approx 0{,}816 L$ (<strong>proyeksi isometri sejati</strong>). Dalam praktik gambar teknik, faktor $0{,}816$ sering diabaikan dan panjang digambar $1:1$ (<strong>gambar isometri</strong>) karena bentuknya tetap sebangun dan diperbesar $\approx 22{,}5\%$ (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konversi: (1) jika diminta hasil proyeksi ortogonal eksak, kalikan panjang rusuk sumbu dengan $\sqrt{2/3} \approx 0{,}816$; (2) jika diminta membuat gambar isometri kerja di kertas milimeter/kotak isometri, ukur panjang rusuk langsung $1:1$ pada garis $30^\circ$ dan $90^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kubus bersisi $10\text{ cm}$ dalam proyeksi isometri eksak memiliki panjang garis rusuk pada gambar sebesar $10 \times \sqrt{2/3} \approx 8{,}16\text{ cm}$, sedangkan pada gambar isometri standar digambar $10\text{ cm}$ penuh. Latihan: Berapa persen gambar isometri $1:1$ lebih besar secara linear daripada proyeksi isometri sejati? Kunci: $\frac{1}{\sqrt{2/3}} = \sqrt{1{,}5} \approx 1{,}2247$, yakni $22{,}5\%$ lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemendekan sepanjang sumbu isometri; garis non-isometri dibahas di Subbab 13C. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung rumus pemendekan $\cos\alpha$ dari Bab 9B pada sumbu isometri.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan panjang $0{,}816 L$ pada satu sumbu dengan $1{,}0 L$ pada sumbu lainnya dalam gambar yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Balok, Prisma, dan Garis Non-Isometri</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan metode kotak pembungkus (<em>boxing method</em>) untuk menggambar bidang miring atau rusuk yang tidak sejajar sumbu isometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar objek dengan bidang miring (seperti baji atau prisma) pada tampilan isometri menggunakan metode kotak koordinat.</p>
  <h4>Poin bahasan</h4><p>Definisi garis isometri vs garis non-isometri; kegagalan pengukuran panjang/sudut langsung pada garis non-isometri; metode kotak pembungkus (<em>boxing</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><strong>Garis non-isometri</strong> adalah ruas garis pada objek yang tidak sejajar dengan salah satu dari ketiga sumbu utama $x, y, z$. Garis ini TIDAK mengalami skala yang sama dan sudut kemiringannya tidak dapat diukur dengan busur derajat pada gambar isometri; garis tersebut harus dilukis dengan menghubungkan dua titik ujung yang koordinatnya diukur di sepanjang sumbu isometri (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur metode kotak: (1) bangun balok pembungkus isometri berukuran $P \times L \times T$ tipis-tipis; (2) ukur koordinat titik-titik ujung bidang miring hanya sepanjang rusuk sejajar sumbu $x, y, z$; (3) hubungkan titik-titik tersebut untuk membentuk garis miring non-isometri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah baji (prisma segitiga siku-siku) berukuran panjang $8\text{ cm}$, lebar $4\text{ cm}$, tinggi belakang $6\text{ cm}$. Kita menggambar kotak $8 \times 4 \times 6\text{ cm}$, menandai titik dasar depan $(8,0,0)$ dan puncak belakang $(0,0,6)$, lalu menghubungkannya (panjang garis miring pada gambar isometri tidak akan sama dengan $\sqrt{8^2+6^2}=10\text{ cm}$!). Latihan: Jika suatu rusuk miring menghubungkan $(0,0,0)$ dan $(6,6,0)$ pada bidang dasar isometri, apakah panjang gambarnya di skala $1:1$ sama dengan $6\sqrt{2}$? Kunci: Tidak! Karena sudut antara sumbu $x$ dan $y$ di gambar adalah $120^\circ$ (bukan $90^\circ$), panjangnya di gambar menjadi $\sqrt{6^2+6^2-2(36)\cos 120^\circ} = 6\sqrt{3} \approx 10{,}39\text{ cm} \neq 8{,}49\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada objek berbidang datar dan rusuk lurus miring; kurva lingkaran dibahas di Subbab 13D. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat pengawetan kesejajaran proyeksi sejajar dari Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengukur panjang rusuk miring atau besar sudut $45^\circ$ langsung pada gambar isometri.</p>
  </details>
  <details>
  <summary><h3>D. Lingkaran Isometri Menjadi Elips (Metode Empat Pusat)</h3></summary>
  <p><strong>Catatan:</strong> Mengkonstruksi bayangan lingkaran pada permukaan kotak isometri menggunakan metode pendekatan empat pusat jangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melukis elips isometri untuk menggambarkan lubang atau silinder pada bidang atas, depan, maupun samping.</p>
  <h4>Poin bahasan</h4><p>Belah ketupat pembungkus berdiameter $d$ ($60^\circ\text{–}120^\circ$); empat titik tengah sisi; dua busur besar dari sudut tumpul $120^\circ$ dan dua busur kecil dari perpotongan garis tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran berdiameter $d$ yang terletak pada salah satu bidang isometri terproyeksi menjadi <strong>elips</strong> yang menyinggung titik-titik tengah belah ketupat isometri bersisi $d$ (bersudut dalam $60^\circ$ dan $120^\circ$). Melalui <strong>metode empat pusat</strong>, elips didekati dengan empat busur lingkaran yang berpusat di dua titik sudut tumpul $120^\circ$ dan dua titik potong garis hubung ke titik tengah sisi berseberangan (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lukis empat pusat: (1) gambar belah ketupat isometri bersisi $d$; (2) tandai empat titik tengah sisi $M_1, M_2, M_3, M_4$; (3) dari dua sudut tumpul $120^\circ$ ($B$ dan $D$), tarik garis ke titik tengah dua sisi di seberangnya hingga berpotongan di $P_1$ dan $P_2$; (4) gambar busur besar berpusat di $B, D$ dan busur kecil berpusat di $P_1, P_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk melukis silinder tegak berdiameter $6\text{ cm}$ pada tutup atas, gambar belah ketupat isometri $6 \times 6\text{ cm}$ bersudut $120^\circ$. Jari-jari busur besar dari sudut tumpul (jarak sudut $120^\circ$ ke titik tengah sisi seberang pada belah ketupat $6\text{ cm}$) adalah $\sqrt{6^2 + 3^2 - 2(6)(3)\cos 60^\circ} = \sqrt{36+9-18} = \sqrt{27} \approx 5{,}20\text{ cm}$! Jari-jari busur kecilnya adalah $\frac{1}{3}\sqrt{27} = \sqrt{3} \approx 1{,}73\text{ cm}$. Latihan: Ke arah manakah sumbu panjang (mayor) elips mengarah untuk lingkaran pada bidang atas horizontal? Kunci: Mendatar (horizontal), menghubungkan kedua sudut lancip $60^\circ$ belah ketupat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metode empat pusat standar gambar teknik untuk lingkaran pada bidang isometri utama. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan proyeksi miring lingkaran (Bab 8E) dengan gambar teknik benda silindris pada Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Menggambar busur besar dari sudut lancip $60^\circ$ alih-alih dari sudut tumpul $120^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Tampilan Isometri, Dimetri, dan Trimetri</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga sub-jenis proyeksi aksonometri berdasarkan kesamaan sudut dan faktor pemendekan sumbunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan proyeksi isometri, dimetri, dan trimetri berdasarkan sudut sumbu serta skala pemendekannya.</p>
  <h4>Poin bahasan</h4><p>Isometri ($3$ skala sama, $30^\circ\text{–}30^\circ$); dimetri ($2$ skala sama, misal $7^\circ\text{–}42^\circ$ dengan skala $1:0{,}5:1$); trimetri ($3$ skala berbeda).</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi aksonometri dibagi menjadi <strong>isometri</strong> (ketiga sumbu memiliki faktor pemendekan sama, sudut $30^\circ$ dan $30^\circ$), <strong>dimetri</strong> (tepat dua sumbu memiliki faktor sama, misalnya sumbu utama $7^\circ$ berskala $1$ dan sumbu kedalaman $42^\circ$ berskala $0{,}5$), dan <strong>trimetri</strong> (ketiga sumbu memiliki sudut dan faktor pemendekan berbeda) (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: (1) ukur sudut kedua sumbu alas terhadap garis mendatar; (2) jika keduanya $30^\circ$, itu isometri; (3) jika tidak sama dan ada dua skala sama (misal $7^\circ/42^\circ$), itu dimetri; jika ketiganya tak simetris, itu trimetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyeksi dimetri $7^\circ\text{–}42^\circ$ sering dipakai ketika bagian depan objek ingin lebih menonjol dibandingkan tampak samping, dengan panjang sumbu $x$ dan $z$ digambar $1:1$ sedangkan sumbu kedalaman $y$ ($42^\circ$) digambar setengahnya ($0{,}5$). Latihan: Mengapa isometri jauh lebih banyak dipakai dalam gambar teknik dasar daripada trimetri? Kunci: Karena isometri hanya menggunakan satu sudut ($30^\circ$) dan satu skala ($1:1$ pada gambar isometri) sehingga cepat digambar memakai satu penggaris segitiga standar.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi dan perbandingan aksonometri tanpa penurunan matriks rotasi trimetri umum. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menempatkan proyeksi isometri Bab 13A–13D dalam taksonomi aksonometri penuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh gambar 3D sejajar tanpa titik hilang disebut proyeksi isometri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Skala Gambar Proyeksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan skala gambar teknik ($1:k$ atau $k:1$) pada proyeksi ortogonal dan isometri—membedakan skala gambar dari faktor pemendekan geometris proyeksi.</p>
  <details>
  <summary><h3>A. Skala Pengecilan, Skala Penuh $1:1$, dan Skala Pembesaran</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan standar rasio skala gambar ISO dan memilih skala yang sesuai ukuran objek dan kertas gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca notasi skala pengecilan, skala penuh, dan pembesaran serta memilih skala baku untuk benda berukuran ekstrem.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{Skala} = \frac{\text{Ukuran Gambar}}{\text{Ukuran Sebenarnya}}$; skala standar pengecilan ($1:2, 1:5, 1:10, 1:20, 1:50, 1:100$); skala pembesaran ($2:1, 5:1, 10:1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala gambar adalah perbandingan panjang linear pada gambar proyeksi terhadap panjang sebenarnya pada objek ($S = L_{\text{gambar}} : L_{\text{nyata}}$). Skala $1:n$ ($n \gt 1$) adalah <strong>skala pengecilan</strong>, $1:1$ adalah <strong>skala penuh</strong>, dan $n:1$ ($n \gt 1$) adalah <strong>skala pembesaran</strong> untuk komponen mikro seperti roda gigi arloji (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan skala: (1) tentukan dimensi terluar tiga tampak dan ukuran kertas (misal A4 atau A3); (2) pilih skala standar terbesar yang masih menyisakan ruang untuk garis ukuran dan etiket; (3) selalu catat skala utama di kolom etiket.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meja kerja sepanjang $180\text{ cm}$ digambar dengan skala $1:10$ menjadi $18\text{ cm}$ di kertas A4. Sebaliknya, sekrup kecil berdiameter $4\text{ mm}$ digambar dengan skala pembesaran $5:1$ menjadi $20\text{ mm}$ ($2\text{ cm}$) di gambar. Latihan: Jika panjang poros pada gambar berskala $1:5$ terukur $14\text{ cm}$, berapakah panjang sebenarnya? Kunci: $14 \times 5 = 70\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada skala linear gambar proyeksi; sifat kesebangunan luas/volume merujuk pada Buku 20. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar aturan dimensi dan konversi pada Subbab 14B–14E serta Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Menukar arti skala $1:5$ dengan $5:1$, atau ikut mengalikan besar sudut dengan faktor skala (padahal sudut tidak berubah oleh skala).</p>
  </details>
  <details>
  <summary><h3>B. Interaksi Faktor Pemendekan Proyeksi dengan Skala Gambar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penyusutan panjang akibat sudut proyeksi ($\cos\alpha$) dari pengecilan akibat skala gambar ($S$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang garis sebenarnya pada kertas ketika suatu benda miring digambar dengan skala tertentu.</p>
  <h4>Poin bahasan</h4><p>Perkalian berantai $L_{\text{kertas}} = S \cdot L_{\text{nyata}} \cdot \cos\alpha$; kasus Cabinet ($s_y = 0{,}5$) pada skala $1:2$; kasus proyeksi isometri eksak pada skala $1:5$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika objek diproyeksikan dengan faktor pemendekan proyeksi $f_p$ (misal $\cos\alpha$ pada bidang miring ortogonal, $0{,}5$ pada kedalaman Cabinet, atau $\sqrt{2/3}$ pada proyeksi isometri sejati) dan digambar pada skala $S$, panjang garis pada kertas menjadi $L_{\text{kertas}} = S \cdot f_p \cdot L_{\text{nyata}}$ (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan gabungan: (1) kalikan $L_{\text{nyata}}$ dengan skala gambar $S$ terlebih dahulu; (2) terapkan faktor pemendekan proyeksi $f_p$ sesuai orientasi rusuk; (3) jangan pernah menerapkan $f_p$ pada tampak ortogonal di mana rusuk sejajar bidang gambar ($f_p = 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Balok berkedalaman nyata $200\text{ cm}$ digambar dengan proyeksi Cabinet ($f_p = 0{,}5$) pada skala $1:20$ ($S = 0{,}05$). Panjang rusuk kedalaman pada kertas adalah $0{,}05 \times 0{,}5 \times 200 = 5\text{ cm}$. Latihan: Pada skala $1:10$, batang miring sepanjang $100\text{ cm}$ yang membentuk sudut $60^\circ$ terhadap bidang tampak depan memiliki panjang proyeksi berapa sentimeter di kertas? Kunci: $0{,}1 \times \cos 60^\circ \times 100 = 0{,}1 \times 0{,}5 \times 100 = 5\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis kombinasi skala gambar dan pemendekan proyeksi. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori pemendekan (Bab 9B, 13B) dengan praktik penskalaan gambar kerja.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor pemendekan saat membaca panjang rusuk miring dari gambar berskala lalu menganggap hasil kali skala sebagai panjang sejati.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Pencantuman Dimensi Sejati pada Gambar Berskala</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan prinsip emas gambar teknik bahwa angka dimensi yang tertulis di gambar HARUS selalu merupakan ukuran sebenarnya, terlepas dari skala gambarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencantumkan angka ukuran yang benar pada gambar pengecilan, pembesaran, maupun gambar proyeksi miring.</p>
  <h4>Poin bahasan</h4><p>Angka dimensi = ukuran asli objek (dalam $\text{mm}$); garis batas dimensi dan anak panah; penulisan detail berskala berbeda di satu lembar.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut standar gambar teknik, seluruh angka dimensi yang dituliskan pada garis ukur proyeksi wajib menyatakan <strong>ukuran sebenarnya objek</strong> (biasanya dalam milimeter tanpa menulis satuan), tidak pernah ukuran panjang garis yang diukur di atas kertas (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencantuman ukuran: (1) gambar garis objek sesuai panjang skalanya; (2) tulis angka dimensi asli pada garis ukur; (3) bila terdapat satu gambar detail yang diperbesar (misal `Detail A, Skala 5:1`), tetap tulis angka dimensi aslinya dan beri label skala khusus di bawah detail tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat sepanjang $500\text{ mm}$ digambar pada skala $1:5$ sehingga panjang garis di kertas $100\text{ mm}$. Angka yang ditulis di atas garis ukur tetap `500` (bukan `100`). Latihan: Sebuah lubang berdiameter $6\text{ mm}$ digambar pada skala $2:1$ (lingkaran berdiameter $12\text{ mm}$ di kertas). Angka diameter berapakah yang harus ditulis pada gambar? Kunci: `Ø6` (ukuran lubang sesungguhnya, bukan `Ø12`).</p>
  <h4>Batas Cakupan</h4><p>Aturan pencantuman angka dimensi pada gambar kerja proyeksi. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Wajib diterapkan pada kajian kasus Bab 17E dan proyek mini Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan panjang garis hasil kali skala pada label dimensi sehingga tukang membuat benda $5$ kali terlalu kecil atau terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi Pembacaan dan Resolusi Garis Terkecil</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis batas keterbacaan detail kecil ketika skala pengecilan terlalu besar (misal $1:100$ atau $1:500$) dan dampak ketebalan pena gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran fisik minimum yang masih dapat digambar jelas pada suatu skala serta menentukan kapan gambar detail diperlukan.</p>
  <h4>Poin bahasan</h4><p>Ketebalan garis standar ($0{,}25\text{–}0{,}5\text{ mm}$); batas resolusi visual ($\approx 0{,}5\text{ mm}$ di kertas); penggunaan gambar detail berskala besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika resolusi jarak garis minimum agar tetap terpisah jelas di kertas adalah $\delta_{\text{kertas}}$ (umumnya $\approx 0{,}5\text{ mm}$), maka pada skala pengecilan $1:n$, detail fisik terkecil yang dapat tergambar adalah $\delta_{\text{nyata}} = n \cdot \delta_{\text{kertas}}$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji keterbacaan: (1) bagi ukuran fitur terkecil objek dengan faktor pengecilan $n$; (2) jika hasilnya $\lt 1\text{ mm}$ di kertas, fitur tersebut terlalu sempit untuk digambar pada skala utama; (3) pisahkan fitur tersebut ke dalam kotak gambar detail ber-skala lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Denah bangunan digambar dengan skala $1:200$. Tebal dinding $15\text{ cm}$ ($150\text{ mm}$) hanya berukuran $150/200 = 0{,}75\text{ mm}$ di kertas—masih bisa digambar, tetapi alur nat keramik selebar $5\text{ mm}$ hanya berukuran $0{,}025\text{ mm}$ (mustahil digambar di denah utama!). Latihan: Jika ketelitian pembacaan penggaris manual di kertas adalah $\pm 0{,}5\text{ mm}$, berapakah ketidakpastian ukuran lapangan pada peta berskala $1:1.000$? Kunci: $\pm 0{,}5\text{ mm} \times 1.000 = \pm 500\text{ mm} = \pm 0{,}5\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas resolusi grafis skala pengecilan gambar teknik dan peta dasar. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan perlunya proyeksi peta khusus (Bab 16) dan gambar detail teknik (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan skala $1:100$ untuk seluruh bagian bangunan termasuk detail sambungan baut $10\text{ mm}$.</p>
  </details>
  <details>
  <summary><h3>E. Konversi Cepat Ukuran Gambar ke Ukuran Nyata</h3></summary>
  <p><strong>Catatan:</strong> Memberikan metode praktis konversi dua arah antara satuan gambar (mm/cm) dan satuan nyata (mm/cm/m) di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi ukuran di gambar ke ukuran nyata maupun sebaliknya dengan cepat tanpa kesalahan satuan.</p>
  <h4>Poin bahasan</h4><p>Konversi satuan sejenis terlebih dahulu; penggunaan mistar skala segitiga; pengecekan kewajaran orde besaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada skala $1:n$, $1\text{ cm}$ pada gambar mewakili $n\text{ cm} = \frac{n}{100}\text{ m}$ ukuran nyata. Misalnya pada skala $1:50$, $1\text{ cm}$ di gambar sama dengan $0{,}5\text{ m}$ di lapangan, dan pada skala $1:20$, $1\text{ cm}$ sama dengan $0{,}2\text{ m}$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dua langkah anti-keliru: (1) kalikan atau bagi pada satuan yang SAMA terlebih dahulu ($\text{cm} \to \text{cm}$ atau $\text{mm} \to \text{mm}$); (2) baru konversikan ke satuan akhir yang diminta ($\text{cm} \to \text{m}$ atau $\text{mm} \to \text{cm}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panjang ruangan pada denah berskala $1:50$ adalah $12\text{ cm}$. Langkah 1: $12\text{ cm} \times 50 = 600\text{ cm}$. Langkah 2: $600\text{ cm} = 6\text{ m}$. Latihan: Sebaliknya, sebuah jembatan sepanjang $45\text{ m}$ akan digambar pada kertas dengan skala $1:250$. Berapa sentimeter panjangnya di kertas? Kunci: $45\text{ m} = 4.500\text{ cm}$; di kertas $= 4.500 / 250 = 18\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Konversi praktis skala gambar proyeksi linear. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dengan keterampilan operasional yang langsung dipakai di Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan angka dalam meter dengan faktor skala dalam sentimeter tanpa menyamakan satuan terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Inversi sebagai Alat Bukti</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan kekuatan inversi lingkaran dalam membuktikan teorema-teorema geometri olimpiade dan klasik—Teorema Ptolemeus, Rantai Steiner, Teorema Feuerbach, dan Rantai Pappus—yang sangat rumit bila dikerjakan dengan cara Euklides biasa.</p>
  <details>
  <summary><h3>A. Prinsip Memilih Pusat Inversi Strategis</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kaidah heuristik untuk memilih titik pusat inversi $O$ agar soal lingkaran yang rumit berubah menjadi konfigurasi garis lurus sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis diagram soal lingkaran dan menentukan titik paling efektif sebagai pusat inversi.</p>
  <h4>Poin bahasan</h4><p>Memilih titik yang dilalui paling banyak lingkaran/garis; memilih titik singgung dua lingkaran; memilih titik sudut segi empat tali busur; pemilihan jari-jari $R$ bebas (misal $R = 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan utama strategi inversi adalah menempatkan pusat inversi $O$ pada titik yang dilewati oleh sebanyak mungkin lingkaran dan garis dalam soal (atau pada titik singgung bersama dua lingkaran), karena setiap lingkaran melalui $O$ berubah menjadi garis lurus sedangkan garis melalui $O$ tetap lurus (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan pusat: (1) hitung berapa lingkaran melewati tiap titik kunci di gambar; (2) jika ada dua lingkaran bersinggungan yang mengapit lingkaran lain, jadikan titik singgungnya sebagai $O$; (3) tetapkan $R$ sembarang (biasanya $R = 1$) kecuali bila soal menuntut suatu lingkaran tetap invarian (pakai Bab 5C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan tiga lingkaran yang semuanya berpotongan di satu titik $P$, dan lingkaran keempat memotong ketiganya. Dengan memilih $P$ sebagai pusat inversi $O$, ketiga lingkaran pertama serentak berubah menjadi tiga garis lurus pembentuk sebuah segitiga biasa! Latihan: Jika suatu soal melibatkan empat titik $A, B, C, D$ pada satu lingkaran dan kita ingin membuktikan suatu relasi panjang atau kesegisan, titik mana yang sebaiknya dipilih sebagai $O$? Kunci: Salah satu dari empat titik itu (misal $A$), sehingga lingkaran luar menjadi garis lurus yang memuat $B', C', D'$ secara kolinear.</p>
  <h4>Batas Cakupan</h4><p>Strategi umum pemilihan pusat inversi untuk pembuktian Subbab 15B–15E. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh teori inversi Bab 1–7 menjadi metodologi pemecahan masalah.</p>
  <h4>Kesalahan umum</h4><p>Memilih pusat lingkaran utama sebagai pusat inversi pada soal pembuktian sehingga tidak ada satu pun lingkaran yang berubah menjadi garis lurus.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian Teorema Ptolemeus Melalui Inversi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Teorema Ptolemeus ($AB \cdot CD + BC \cdot AD = AC \cdot BD$ pada segi empat tali busur) hanya dalam tiga baris menggunakan inversi dan pertidaksamaan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan Teorema Ptolemeus dan Pertidaksamaan Ptolemeus secara lengkap menggunakan rumus jarak inversi Bab 2C.</p>
  <h4>Poin bahasan</h4><p>Inversi berpusat di simpul $D$; kolinearitas $A', B', C'$ saat $A, B, C, D$ konsiklik; substitusi rumus jarak $X'Y' = \frac{R^2}{DX \cdot DY} XY$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan segi empat tali busur $ABCD$ berurutan pada lingkaran. Pilih $D$ sebagai pusat inversi dengan jari-jari $R$. Karena lingkaran melalui $D$ berubah menjadi garis lurus, bayangan $A', B', C'$ segaris berurutan sehingga berlaku $A'B' + B'C' = A'C'$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian: (1) tulis $A'B' + B'C' = A'C'$ (atau $\ge$ bila tidak konsiklik); (2) substitusikan Bab 2C: $\frac{R^2}{DA \cdot DB}AB + \frac{R^2}{DB \cdot DC}BC = \frac{R^2}{DA \cdot DC}AC$; (3) bagi kedua ruas dengan $R^2$ lalu kalikan dengan $DA \cdot DB \cdot DC$ untuk memperoleh $AB \cdot DC + BC \cdot DA = AC \cdot DB$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji numerik pada persegi panjang $3 \times 4$ berdiagonal $5$ (merupakan segi empat tali busur): $AB \cdot CD + BC \cdot AD = 3(3) + 4(4) = 25$, tepat sama dengan $AC \cdot BD = 5 \times 5 = 25$. Latihan: Apa yang terjadi pada bukti di atas jika titik $D$ tidak berada pada lingkaran luar $ABC$ (sehingga $A', B', C'$ membentuk segitiga)? Kunci: Pertidaksamaan segitiga $A'B' + B'C' \gt A'C'$ langsung membuktikan Pertidaksamaan Ptolemeus: $AB \cdot CD + BC \cdot AD \gt AC \cdot BD$.</p>
  <h4>Batas Cakupan</h4><p>Bukti khusus Teorema dan Pertidaksamaan Ptolemeus dengan inversi. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 2C dan Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa urutan $A, B, C, D$ di lingkaran menjamin $B'$ terletak di antara $A'$ dan $C'$ pada garis bayangan.</p>
  </details>
  <details>
  <summary><h3>C. Rantai Lingkaran Steiner (Steiner's Porism)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Teorema Porisme Steiner bahwa bila sebuah rantai lingkaran yang mengapit dua lingkaran tak berpotongan menutup rapat, rantai itu akan tetap menutup dari posisi awal mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan membuktikan Porisme Steiner dengan mengubah kedua lingkaran pembatas menjadi konsentris.</p>
  <h4>Poin bahasan</h4><p>Dua lingkaran tak berpotongan $C_{\text{dalam}}, C_{\text{luar}}$; inversi menjadi dua lingkaran konsentris (Bab 5E); simetri rotasi di daerah cincin konsentris.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai Steiner adalah barisan lingkaran $K_1, K_2, \dots, K_n$ yang masing-masing bersinggungan dengan dua lingkaran tetap tak berpotongan $C_1, C_2$ serta dengan tetangganya. Dengan menginversikan $C_1, C_2$ menjadi dua lingkaran konsentris berjari-jari $r \lt R$ (Bab 5E), setiap $K_i'$ menjadi identik dan berpusat pada lingkaran berjari-jari $\frac{R+r}{2}$, sehingga penutupan rantai hanya bergantung pada sudut pusat $\arcsin\left(\frac{R-r}{R+r}\right)$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembuktian Steiner: (1) inversikan $C_1, C_2$ menjadi konsentris (Bab 5E); (2) amati bahwa pada cincin konsentris, ukuran semua lingkaran rantai $K_i'$ sama dan dapat diputar bebas sepanjang cincin; (3) karena inversi mengawetkan persinggungan (Bab 7D), bila menutup untuk satu posisi awal maka selalu menutup untuk posisi awal mana pun!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika di antara dua lingkaran konsentris terdapat rantai tepat $n = 6$ lingkaran identik yang menutup sempurna, maka sudut tiap lingkaran di pusat adalah $360^\circ / 6 = 60^\circ$, sehingga $\sin 30^\circ = \frac{R-r}{R+r} = \frac{1}{2} \Rightarrow R = 3r$. Latihan: Jika $R = 3r$ untuk dua lingkaran pembatas tak konsentris setelah dikonversi, berapa banyak lingkaran rantai Steiner yang dapat dimuat tanpa menyisakan celah? Kunci: Tepat $6$ lingkaran untuk posisi awal mana pun.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bukti geometris Porisme Steiner menggunakan transformasi ke cincin konsentris. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan teknik konsentris Bab 5E dan pengawetan persinggungan Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengira lingkaran-lingkaran pada rantai Steiner asli harus berukuran sama besar sebelum diinversikan.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Feuerbach Melalui Inversi (Gambaran Konseptual)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran strategis inversi dalam membuktikan bahwa lingkaran sembilan titik suatu segitiga selalu menyinggung lingkaran dalam dan tiga lingkaran singgung luarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami strategi inversi pada pembuktian Teorema Feuerbach tanpa terjebak dalam aljabar koordinat panjang.</p>
  <h4>Poin bahasan</h4><p>Lingkaran dalam ($I, r$) dan lingkaran singgung luar sisi $a$ ($I_a, r_a$); pemilihan titik tengah sisi $M_a$ sebagai pusat inversi; lingkaran inversi berkuasa $s_{\text{lingkaran}}^2 = \left(\frac{b-c}{2}\right)^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam pembuktian Teorema Feuerbach secara inversi, pusat inversi diletakkan di titik tengah $M$ salah satu sisi $\triangle ABC$ dengan jari-jari lingkaran acuan sama dengan panjang garis singgung persekutuan dalam dari $M$ ke lingkaran dalam dan lingkaran singgung luar ($\frac{|b-c|}{2}$). Inversi ini memetakan kedua lingkaran singgung ke dirinya sendiri (Bab 5C), mengubah garis sisi menjadi dirinya sendiri, dan memetakan lingkaran sembilan titik menjadi sebuah garis lurus (garis singgung kedua lingkaran!) (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti konseptual: (1) lingkaran sembilan titik melewati $M$, sehingga inversinya berpusat di $M$ menjadi garis lurus; (2) garis singgung persekutuan dalam kedua lingkaran (selain sisi $BC$) menyinggung keduanya dan ternyata berimpit dengan bayangan lingkaran sembilan titik; (3) karena inversi mengawetkan persinggungan, lingkaran sembilan titik pasti menyinggung keduanya!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada segitiga dengan panjang sisi $a = 7, b = 8, c = 5$, titik tengah sisi $a$ berjarak $\frac{|8-5|}{2} = 1{,}5$ dari titik singgung lingkaran dalam dan lingkaran singgung luar pada sisi $a$. Lingkaran acuan berjari-jari $1{,}5$ berpusat di $M$ langsung membuat kedua lingkaran tersebut invarian! Latihan: Mengapa lingkaran sembilan titik berubah menjadi garis lurus pada inversi berpusat di titik tengah sisi $M$? Kunci: Karena menurut definisinya, lingkaran sembilan titik selalu melewati ketiga titik tengah sisi segitiga, termasuk $M$.</p>
  <h4>Batas Cakupan</h4><p>Gambaran alur bukti strategis dan verifikasi syarat invarian tanpa menurunkan persamaan sudut lengkap. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4A, 5C, dan 7D pada salah satu teorema paling terkenal dalam geometri segitiga.</p>
  <h4>Kesalahan umum</h4><p>Mengira lingkaran dalam segitiga juga ikut berubah menjadi garis lurus (padahal tidak melewati titik tengah sisi $M$, kecuali segitiga sama sisi di mana $b=c$ dan jari-jari acuan nol).</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Jari-Jari Rantai Pappus Melalui Inversi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menghitung posisi dan jari-jari lingkaran ke-$n$ dalam konfigurasi arbelos (rantai Pappus) menggunakan pelurusan inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan inversi berpusat di sudut arbelos untuk menentukan jarak pusat lingkaran ke-$n$ terhadap garis alas.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi arbelos (tiga setengah lingkaran berujung $A, C, B$); inversi di titik sudut $A$ mengubah dua setengah lingkaran bersinggungan menjadi dua garis sejajar; barisan lingkaran berjari-jari sama di ruang sejajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada arbelos dengan dua lingkaran bersinggungan dalam di $A$ (berdiameter $AC$ dan $AB$), inversi berpusat di $A$ mengubah kedua lingkaran tersebut menjadi dua garis sejajar berjarak $h$, dan mengubah rantai lingkaran Pappus $K_1, K_2, \dots, K_n$ yang menyinggung keduanya menjadi tumpukan lingkaran berjari-jari sama $r' = h/2$ di atas lingkaran alas $K_0'$, sehingga jarak pusat $K_n'$ ke garis alas $AB$ adalah $y_n' = n \cdot h$ (Bogomolny, Cut-the-Knot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat Pappus: (1) lakukan inversi di $A$ dengan $R = AB$; (2) cari jarak $h$ antara dua garis sejajar hasil inversi kedua lingkaran induk; (3) tentukan posisi vertikal pusat lingkaran ke-$n$ ($y_n' = n h$) dan inversikan kembali ke koordinat asli untuk mendapat $h_n = 2 n r_n$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran besar berdiameter $AB = 12$ dan lingkaran sedang berdiameter $AC = 8$ bersinggungan di $A(0,0)$. Dengan inversi $R = 12$, lingkaran $AB$ menjadi garis $x = 12$ dan lingkaran $AC$ menjadi garis $x = 144/8 = 18$, sehingga lebar celah sejajarnya $h = 6$ dan tiap lingkaran rantai berjari-jari $r' = 3$ dengan pusat di $(15, 6n)$ untuk lingkaran ke-$n$ di atas $K_0'$ ($y_0'=0$)! Latihan: Jika sebuah lingkaran bayangan di antara dua garis sejajar memiliki jari-jari $r' = 3$ dan pusatnya berjarak $d' = \sqrt{15^2 + 6^2}$ dari $A(0,0)$ untuk $n=1$, apakah rumus jarak pusat Bab 4D langsung memberi jari-jari aslinya? Kunci: Ya! $r_1 = \frac{144}{(225 + 36) - 9} \times 3 = \frac{432}{252} = \frac{12}{7}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metode inversi rantai Pappus untuk kasus dasar setengah lingkaran. (Sumber: Bogomolny, Cut-the-Knot).</p>
  <h4>Keterkaitan</h4><p>Realisasi penuh dari strategi pelurusan yang diperkenalkan pada Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa lingkaran $K_0$ (setengah lingkaran kecil di sebelah kanan $CB$) juga masuk dalam rantai dasar di $n = 0$.</p>
  </details>
  <details>
  <summary><h3>F. Batas Metode Inversi dan Kapan Kembali ke Metode Biasa</h3></summary>
  <p><strong>Catatan:</strong> Mengulas keterbatasan transformasi inversi agar pembaca tidak memaksakannya pada soal yang justru menjadi lebih rumit setelah diinversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali ciri soal geometri yang cocok dipecahkan dengan inversi dan ciri soal yang lebih efektif memakai kesebangunan atau aljabar.</p>
  <h4>Poin bahasan</h4><p>Hilangnya kesejajaran dan rasio panjang garis; melengkungnya garis-garis segitiga yang tidak melewati $O$; soal berpusat pada titik tengah atau garis berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi sangat kuat untuk soal yang didominasi oleh <strong>lingkaran, garis singgung, sudut, dan titik konsiklik</strong>, namun kurang efektif untuk soal yang bergantung pada <strong>titik tengah ruas garis, garis berat, perbandingan luas, atau kesejajaran umum</strong> yang tidak bertemu di satu pusat $O$ (SchoolNova, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi metode: (1) cek apakah soal memuat banyak garis sejajar dan rasio segmen $\to$ tetap pakai kesebangunan/dilatasi; (2) cek apakah titik tengah atau titik berat adalah objek utama $\to$ hindari inversi; (3) jika banyak lingkaran bertemu atau bersinggungan di satu titik $\to$ gunakan inversi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membuktikan bahwa ketiga garis berat suatu segitiga berpotongan di satu titik berat dengan rasio $2:1$ jauh lebih mudah dengan kesebangunan atau vektor, karena inversi merusak titik tengah sisi dan mengubah garis berat menjadi lingkaran. Latihan: Mengapa membuktikan dua tali busur sama panjang sejajar di dalam satu lingkaran tidak memerlukan inversi? Kunci: Karena simetri lipat/refleksi dan kesebangunan sudah cukup tanpa harus melengkungkan garis.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi metodologis untuk menutup bagian pembuktian inversi Bab 15. (Sumber: SchoolNova, 2023).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian materi inversi dalam buku ini secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menginversikan soal yang penuh dengan syarat titik tengah dan kesejajaran hanya karena terlihat ada satu lingkaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Penerapan Proyeksi pada Peta</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan kedua tema besar buku—inversi dan proyeksi—melalui proyeksi stereografis dari permukaan bola ke bidang datar, lalu membahas jenis-jenis proyeksi peta dan distorsinya.</p>
  <details>
  <summary><h3>A. Proyeksi Stereografis sebagai Proyeksi Sentral dari Kutub Bola</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan proyeksi stereografis dari Kutub Utara bola satuan ke bidang ekuator (atau bidang singgung kutub selatan) dan menurunkan rumus koordinatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan titik koordinat bola $(x, y, z)$ ke bidang datar $(X, Y)$ menggunakan proyeksi stereografis dan menjelaskan kaitannya dengan inversi 3D.</p>
  <h4>Poin bahasan</h4><p>Kutub proyeksi $N(0,0,1)$; bidang ekuator $z = 0$; rumus $(X, Y) = \left(\frac{x}{1-z},\; \frac{y}{1-z}\right)$; pemetaan kutub utara ke $\infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi stereografis memetakan setiap titik $P(x, y, z)$ pada bola satuan $x^2+y^2+z^2=1$ (kecuali kutub utara $N(0,0,1)$) ke titik $P'(X, Y)$ di bidang ekuator $z = 0$ sebagai perpotongan garis $NP$ dengan bidang $z = 0$, diberikan oleh $X = \frac{x}{1-z}$ dan $Y = \frac{y}{1-z}$ (Casselman / UBC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koordinat: (1) pastikan titik berada di bola satuan ($x^2+y^2+z^2=1$); (2) hitung $1 - z$; (3) bagi $x$ dan $y$ dengan $1 - z$; (4) untuk pemetaan balik, gunakan $R^2 = X^2+Y^2$ dan $(x,y,z) = \left(\frac{2X}{1+R^2},\; \frac{2Y}{1+R^2},\; \frac{R^2-1}{R^2+1}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik kutub selatan $S(0, 0, -1)$ memetakan ke $X = 0, Y = 0$ (pusat bidang). Titik di belahan utara $P\left(\frac{3}{5}, 0, \frac{4}{5}\right)$ memiliki $1 - z = \frac{1}{5}$, sehingga terpetakan jauh ke luar lingkaran ekuator di $(X, Y) = (3, 0)$. Latihan: Ke manakah titik-titik tepat di lingkaran ekuator ($z = 0$) terpetakan? Kunci: Karena $1 - z = 1$, $(X, Y) = (x, y)$, yakni tetap berada di tempatnya pada lingkaran satuan!</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proyeksi stereografis bola satuan ke bidang ekuator. (Sumber: Casselman / UBC).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan proyeksi sentral (Bab 11F) dengan inversi pada ruang 3D (antipoda bola memetakan ke inversi pada bidang!).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh permukaan bola termasuk Kutub Utara dapat dipetakan ke titik terhingga pada bidang ekuator.</p>
  </details>
  <details>
  <summary><h3>B. Sifat Konformal dan Pemetaan Lingkaran pada Proyeksi Stereografis</h3></summary>
  <p><strong>Catatan:</strong> Mengulas dua sifat ajaib proyeksi stereografis: mengawetkan sudut (konformal) dan memetakan lingkaran di bola menjadi lingkaran atau garis di peta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa proyeksi stereografis menjaga bentuk lokal serta memetakan lingkaran besar/kecil di bola menjadi lingkaran atau garis.</p>
  <h4>Poin bahasan</h4><p>Pengawetan sudut lokal (konformalitas); lingkaran melalui kutub proyeksi $N$ menjadi garis lurus; lingkaran tidak melalui $N$ menjadi lingkaran di peta.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi stereografis bersifat <strong>konformal</strong> (mengawetkan sudut perpotongan dua kurva pada bola di bayangan petanya) dan memetakan setiap lingkaran pada permukaan bola menjadi lingkaran pada bidang datar, kecuali lingkaran yang melewati kutub proyeksi $N$ yang berubah menjadi garis lurus (Casselman / UBC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi peta stereografis: (1) seluruh garis meridian (yang melewati $N$) menjadi berkas garis lurus memancar dari pusat $(0,0)$; (2) seluruh garis lintang sejajar menjadi lingkaran konsentris berpusat di $(0,0)$; (3) pencerminan dua titik terhadap bidang ekuator pada bola menjadi inversi titik terhadap lingkaran ekuator di peta!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lingkaran lintang $30^\circ$ LU ($z = \sin 30^\circ = 0{,}5$, jari-jari lingkaran bola $r = \cos 30^\circ = \frac{\sqrt{3}}{2}$) memetakan menjadi lingkaran di peta berjari-jari $R_{\text{peta}} = \frac{\sqrt{3}/2}{1 - 0{,}5} = \sqrt{3} \approx 1{,}732$. Latihan: Berapakah jari-jari peta untuk lintang $30^\circ$ LS ($z = -0{,}5$)? Kunci: $R_{\text{peta}} = \frac{\sqrt{3}/2}{1 - (-0{,}5)} = \frac{\sqrt{3}}{3} \approx 0{,}577$ (tepat merupakan inversi $1/\sqrt{3}$ terhadap lingkaran satuan!).</p>
  <h4>Batas Cakupan</h4><p>Sifat utama proyeksi stereografis tanpa bukti geometri diferensial metrik penuh. (Sumber: Casselman / UBC).</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep inversi (Bab 3, 4, 7) dengan pemetaan permukaan bola (Subbab 16A).</p>
  <h4>Kesalahan umum</h4><p>Mengira proyeksi stereografis juga mengawetkan luas wilayah (padahal wilayah di dekat kutub proyeksi $N$ membesar tak terbatas).</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Proyeksi Peta: Silinder, Kerucut, dan Azimutal</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan sistem proyeksi kartografi berdasarkan bidang proyeksi terbentangkan yang menyinggung atau memotong bola bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tiga keluarga utama proyeksi peta beserta pola garis meridian dan paralelnya.</p>
  <h4>Poin bahasan</h4><p>Proyeksi silinder (meridian-paralel tegak lurus kotak); proyeksi kerucut (meridian memancar, paralel busur konsentris); proyeksi azimutal/planar (garis singgung bidang datar).</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan bentuk bidang proyeksinya, proyeksi peta dikelompokkan menjadi: (1) <strong>silinder</strong> (bola diproyeksikan ke selimut tabung yang dibuka datar—paralel dan meridian saling tegak lurus); (2) <strong>kerucut</strong> (ke selimut kerucut—meridian berupa garis lurus konvergen dan paralel berupa busur konsentris); serta (3) <strong>azimutal/planar</strong> (langsung ke bidang datar yang menyinggung satu titik, misalnya stereografis) (Casselman / UBC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi peta: (1) amati grid garis lintang dan bujur pada peta; (2) jika grid berbentuk kisi persegi panjang lurus $\to$ silinder; (3) jika berbentuk kipas juring $\to$ kerucut; (4) jika melingkar memancar dari satu titik pusat $\to$ azimutal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peta dunia Mercator (proyeksi silinder konformal) membuat jalur pelayaran berarah kompas tetap (<em>loxodrome</em>) tampak sebagai garis lurus sehingga populer untuk navigasi laut. Latihan: Mengapa proyeksi kerucut memetakan garis lintang menjadi busur lingkaran konsentris? Kunci: Karena ketika selimut kerucut dibentangkan menjadi juring datar, lingkaran-lingkaran sejajar alas kerucut berubah menjadi busur-busur konsentris berpusat di puncak juring.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi geometris proyeksi peta tanpa membahas proyeksi kompromi non-geometris (seperti Robinson). (Sumber: Casselman / UBC).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan sifat selimut tabung/kerucut (Buku 15) dengan konsep proyeksi buku ini.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua proyeksi silinder adalah proyeksi Mercator (ada silinder sama-luas seperti Gall-Peters dan silinder jarak sama).</p>
  </details>
  <details>
  <summary><h3>D. Distorsi Luas vs Distorsi Sudut pada Peta</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pertukaran (<em>trade-off</em>) mendasar dalam kartografi bahwa tidak ada peta datar yang mampu mempertahankan sudut (konformal) sekaligus luas (ekuivalen) secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peta konformal dari peta sama-luas dan memahami cara membaca elips distorsi (Indikatriks Tissot).</p>
  <h4>Poin bahasan</h4><p>Ketidakmungkinan peta isometrik eksak bola; konformal (elips Tissot tetap lingkaran, ukuran berubah); sama-luas/ekuivalen (luas elips tetap, bentuk memanjang).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena bola memiliki kelengkungan positif, setiap proyeksi ke bidang datar pasti mendistorsi jarak. Peta <strong>konformal</strong> mempertahankan bentuk lokal (lingkaran kecil di bumi tetap lingkaran di peta, tetapi luasnya membesar jauh dari garis singgung—misal Mercator memperbesar luas Greenland hingga tampak setara Afrika), sedangkan peta <strong>ekuivalen (sama-luas)</strong> menjaga luas tetap proporsional namun meregangkan sudut dan bentuk (Casselman / UBC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca distorsi pada peta: (1) cek perbandingan ukuran pulau lintang tinggi (Greenland) vs wilayah khatulistiwa (Afrika/Indonesia); (2) jika Greenland tampak raksasa tetapi bentuk garis pantainya akurat, itu peta konformal; (3) jika luasnya proporsional tetapi bentuk di lintang tinggi gepeng/tertarik, itu peta sama-luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada proyeksi Mercator, faktor skala linear pada lintang $\phi$ membesar sebesar $\sec\phi = \frac{1}{\cos\phi}$, sehingga faktor skala luas membesar sebesar $\sec^2\phi$. Pada lintang $60^\circ$ ($\cos 60^\circ = 0{,}5$), luas wilayah tampak $\sec^2 60^\circ = 4$ kali lebih besar daripada luas aslinya dibanding di khatulistiwa! Latihan: Berapa kali lipat pembesaran luas pada peta Mercator di lintang $45^\circ$? Kunci: $\sec^2 45^\circ = (\sqrt{2})^2 = 2$ kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan konseptual dan perhitungan faktor skala Mercator sederhana. (Sumber: Casselman / UBC).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 16B–16C dan menjadi dasar keputusan di Subbab 16E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan luas dua negara di lintang berbeda langsung dari peta Mercator.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Jenis Proyeksi Peta Sesuai Wilayah Geografis</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pedoman praktis memilih proyeksi peta terbaik berdasarkan letak lintang, bentang wilayah (timur-barat vs utara-selatan), dan tujuan peta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekomendasikan proyeksi peta (silinder, kerucut, atau azimutal; konformal atau sama-luas) yang paling tepat untuk kasus wilayah tertentu.</p>
  <h4>Poin bahasan</h4><p>Wilayah khatulistiwa seperti Indonesia (silinder normal / UTM); wilayah lintang sedang memanjang timur-barat (kerucut); wilayah kutub (azimutal polar); peta tematik kepadatan (sama-luas).</p>
  <h4>Definisi &amp; notasi</h4><p>Distorsi peta selalu minimum di sekitar garis atau titik singgung bidang proyeksi terhadap bola bumi; oleh karena itu proyeksi silinder optimal untuk sabuk ekuator, proyeksi kerucut untuk wilayah lintang sedang ($30^\circ\text{–}60^\circ$), dan proyeksi azimutal untuk kawasan kutub atau peta jarak dari satu kota pusat (Casselman / UBC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) tentukan lokasi lintang wilayah (khatulistiwa, sedang, kutub); (2) pilih kelas bidang singgung (silinder, kerucut, azimutal); (3) pilih sifat yang diutamakan menurut tujuan (konformal untuk navigasi/topografi; sama-luas untuk sensus/kehutanan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kepulauan Indonesia yang membentang di sekitar khatulistiwa ($6^\circ\text{ LU–}11^\circ\text{ LS}$) memiliki distorsi sangat kecil bila dipetakan menggunakan proyeksi silinder transversal (UTM) per zona $6^\circ$, sedangkan pemetaan benua Antartika paling akurat memakai proyeksi azimutal kutub. Latihan: Jika suatu lembaga ingin membuat peta sebaran luas hutan tropis dan hutan boreal dunia agar perbandingannya adil secara visual, sifat peta apa yang wajib dipilih? Kunci: Proyeksi sama-luas (ekuivalen), bukan Mercator konformal.</p>
  <h4>Batas Cakupan</h4><p>Panduan pemilihan proyeksi berbasis geometri bidang singgung. (Sumber: Casselman / UBC).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum masuk ke aplikasi gambar teknik pada Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Memakai proyeksi silinder normal untuk memetakan wilayah kutub utara atau kutub selatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kajian Kasus Gambar Teknik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kajian kasus terpadu penyusunan gambar kerja teknik sebuah komponen mekanik sederhana menggunakan standar proyeksi ortogonal tiga arah, etiket kuadran, dan gambar bantu isometri.</p>
  <details>
  <summary><h3>A. Analisis Geometri Komponen Mekanik Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Membongkar fitur geometris sebuah blok dudukan mekanik (alas persegi panjang, dinding tegak, rusuk miring penguat, dan lubang baut tembus).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendekomposisi komponen mekanik sederhana menjadi fitur-fitur primitif dan mengidentifikasi ukuran kunci yang harus tergambar.</p>
  <h4>Poin bahasan</h4><p>Dimensi terluar ($P \times L \times T$); fitur bertingkat (<em>step</em>); alur/ceruk (<em>slot</em>); lubang silinder berpusat jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis gambar kerja dimulai dengan menetapkan kotak pembungkus maksimum ($P_{\text{maks}} \times L_{\text{maks}} \times T_{\text{maks}}$) serta mencatat koordinat posisi setiap fitur negatif (lubang $\varnothing$, alur) dan fitur positif (dinding, rusuk) terhadap titik datum pojok (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inventarisasi komponen: (1) ukur atau catat dimensi kotak terluar; (2) daftar seluruh fitur potong/lubang beserta posisi pusatnya; (3) tentukan bidang-bidang mana yang sejajar sumbu utama dan mana yang miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blok dudukan berbahan baja berukuran terluar $80 \times 50 \times 40\text{ mm}$ memiliki alas setebal $15\text{ mm}$, dinding vertikal di sisi kiri setebal $20\text{ mm}$ hingga tinggi $40\text{ mm}$, serta satu lubang bor $\varnothing 16\text{ mm}$ di tengah pelat alas ($x = 50\text{ mm}, y = 25\text{ mm}$). Latihan: Fitur manakah pada blok dudukan tersebut yang akan tampak sebagai garis putus-putus pada tampak depan? Kunci: Dinding silinder lubang $\varnothing 16\text{ mm}$ yang menembus ketebalan pelat alas $15\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komponen mekanik sederhana tanpa ulir, toleransi suaian ISO, atau potongan belah kompleks. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Mengawali kajian kasus Bab 17 dengan menyiapkan spesifikasi objek untuk Subbab 17B–17E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar tampak tanpa menentukan titik acuan (datum) posisi lubang sehingga jarak antar-fitur tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Tampak Depan Paling Informatif dan Penentuan Tampak Samping</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip minimisasi garis tersembunyi untuk menentukan arah pandang terbaik sebagai tampak depan, atas, dan samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tampak depan paling informatif sehingga jumlah garis tersembunyi dan ruang kosong pada gambar teknik menjadi minimal.</p>
  <h4>Poin bahasan</h4><p>Kriteria tampak depan terbaik (profil terbanyak, garis tersembunyi tersedikit, dimensi terpanjang mendatar); penentuan apakah 2 atau 3 tampak dibutuhkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tampak depan yang ideal adalah pandangan ortogonal yang menampilkan siluet kontur paling khas dari komponen dalam posisi kerja alaminya dengan sesedikit mungkin garis tersembunyi (<em>hidden lines</em>) (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi pandangan: (1) uji dua atau tiga calon tampak depan terhadap komponen kasus 17A; (2) pilih pandangan yang paling memperlihatkan bentuk huruf-L bertingkat secara nyata; (3) tambahkan tampak atas untuk memperlihatkan bentuk bulat lubang $\varnothing 16\text{ mm}$ dan tampak samping untuk mengonfirmasi simetri lebar $50\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk blok dudukan huruf-L pada Subbab 17A, sisi memanjang $80 \times 40\text{ mm}$ dipilih sebagai tampak depan karena profil huruf-L langsung terlihat utuh tanpa garis tersembunyi pada tingkatannya. Tampak atas kemudian menampilkan posisi lubang $\varnothing 16\text{ mm}$ sebagai lingkaran penuh. Latihan: Mengapa sisi belakang huruf-L (dinding tegak polos $50 \times 40\text{ mm}$) buruk jika dipilih sebagai tampak depan? Kunci: Karena seluruh bentuk tangga pelat alas akan tersembunyi di belakang dan berubah menjadi garis putus-putus yang membingungkan.</p>
  <h4>Batas Cakupan</h4><p>Khusus kriteria pemilihan orientasi tampak utama pada kajian kasus. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan dasar Bab 12A pada kasus benda nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih tampak depan secara acak sehingga fitur penting terhalang oleh dinding tebal.</p>
  </details>
  <details>
  <summary><h3>C. Penerapan Proyeksi Kuadran I dan Etiket Gambar Teknik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tata letak tiga pandangan kasus 17A memakai standar Eropa (Kuadran I) beserta pengisian blok etiket resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menata posisi tampak depan, atas, dan samping kiri sesuai Kuadran I serta melengkapi etiket gambar (simbol, skala, satuan).</p>
  <h4>Poin bahasan</h4><p>Tata letak Kuadran I (tampak atas di bawah depan; tampak kiri di kanan depan); komponen etiket (judul, skala, satuan $\text{mm}$, simbol proyeksi).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gambar kerja standar ISO-E (Kuadran I) di Indonesia, tampak depan ditempatkan di kiri atas area gambar, tampak atas di bawahnya, dan tampak samping kiri di sebelah kanannya, disertai blok etiket di sudut kanan bawah yang memuat simbol kerucut terpancung proyeksi Eropa, skala $1:1$, dan satuan $\text{mm}$ (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata letak lembar A4: (1) gambar garis tepi dan kotak etiket di kanan bawah; (2) beri jarak bebas $15\text{–}20\text{ mm}$ antar-tampak untuk tempat garis dimensi; (3) proyeksikan antar-tampak memakai garis bantu tipis dan garis $45^\circ$ di kanan bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blok dudukan $80 \times 50 \times 40\text{ mm}$ muat digambar penuh pada skala $1:1$ di kertas A4 mendatar (total lebar area tiga tampak $\approx 80 + 20 + 50 = 150\text{ mm}$, tinggi $\approx 40 + 20 + 50 = 110\text{ mm}$). Latihan: Di manakah posisi dinding vertikal setebal $20\text{ mm}$ terlihat pada tampak samping kiri (yang diletakkan di kanan tampak depan pada Kuadran I)? Kunci: Terlihat di bagian penuh latar belakang; bila dilihat dari kiri, dinding $20\text{ mm}$ menutupi pelat alas $15\text{ mm}$ di belakangnya sehingga tepi atas pelat alas digambar sebagai garis putus-putus horizontal pada ketinggian $15\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyusunan tata letak Kuadran I dan etiket untuk kajian kasus komponen 17A. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan standar kuadran Bab 12B dan skala Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyisakan ruang antar-tampak sehingga angka dimensi berbenturan dengan garis benda.</p>
  </details>
  <details>
  <summary><h3>D. Penambahan Proyeksi Isometri sebagai Gambar Bantu</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi gambar kerja multiview dengan sketsa proyeksi isometri $1:1$ di sudut kanan atas lembar guna mempercepat pemahaman visual teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat gambar isometri blok dudukan lengkap dengan elips lubang $\varnothing 16\text{ mm}$ sebagai pelengkap tampak ortogonal.</p>
  <h4>Poin bahasan</h4><p>Penempatan gambar bantu isometri tanpa garis dimensi penuh; konstruksi kotak bertingkat isometri $80 \times 50 \times 40\text{ mm}$; elips lubang empat pusat di pelat alas.</p>
  <h4>Definisi &amp; notasi</h4><p>Gambar isometri pendamping ditempatkan pada sudut kosong (umumnya kanan atas di atas tampak samping) untuk memberi gambaran 3D instan bagi pembaca tanpa menggantikan fungsi pengukuran presisi gambar ortogonal (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tambahan gambar bantu: (1) bangun kotak isometri $80 \times 50 \times 40\text{ mm}$ (atau diperkecil $1:2$ bila ruang sempit, cantumkan label skala di bawahnya); (2) potong bagian depan atas untuk membentuk pelat alas $15\text{ mm}$; (3) konstruksi elips lubang $\varnothing 16\text{ mm}$ memakai belah ketupat $16 \times 16\text{ mm}$ pada ketinggian $15\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika lubang $\varnothing 16\text{ mm}$ berada pada pelat alas setebal $15\text{ mm}$, pada gambar isometri tampak elips atas penuh; bagian busur bawah lubang di ketinggian $0\text{ mm}$ tidak perlu digambar bila tersembunyi, karena konvensi gambar isometri umumnya menyembunyikan garis putus-putus demi kebersihan visual. Latihan: Mengapa gambar isometri bantu sebaiknya tidak dibebani garis-garis dimensi yang sama dengan tampak ortogonal? Kunci: Karena pencantuman ukuran ganda berisiko memicu kekeliruan saat revisi serta mengotori kejelasan visual 3D.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan isometri Bab 13 sebagai gambar bantu perakitan pada lembar kerja. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan keterampilan Bab 13A–13D ke dalam dokumen gambar teknik Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggambar lubang bor pada pelat isometri sebagai lingkaran bulat biasa menggunakan jangka alih-alih elips.</p>
  </details>
  <details>
  <summary><h3>E. Audit Konsistensi Proyeksi dan Kelengkapan Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa kendali mutu gambar teknik guna memastikan tidak ada ukuran hilang, berlebih (<em>over-dimensioning</em>), atau garis sumbu yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit gambar kerja tiga tampak terhadap kesesuaian proyektor, kelengkapan ukuran, dan ketiadaan dimensi ganda.</p>
  <h4>Poin bahasan</h4><p>Uji keselarasan tiga tampak; uji jumlah dimensi minimum-cukup (tanpa duplikasi); keberadaan garis sumbu dan simbol $\varnothing$ pada lubang.</p>
  <h4>Definisi &amp; notasi</h4><p>Gambar kerja dinyatakan lengkap dan valid secara geometris apabila setiap fitur memiliki koordinat ukuran panjang, lebar, tinggi, serta posisi sumbu yang unik tanpa pencantuman dimensi ganda yang dapat saling bertentangan (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit gambar kerja: (1) pastikan total panjang, lebar, dan tinggi utama tercantum tepat satu kali; (2) cek bahwa setiap lubang memiliki diameter ($\varnothing$) serta jarak pusat ke dua tepi datum; (3) periksa keselarasan seluruh garis putus-putus antar-tampak dengan mistar lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada blok dudukan $80\text{ mm}$ dengan dinding kiri $20\text{ mm}$, cukup cantumkan panjang total `80` dan tebal dinding `20` (sisa panjang alas `60` tidak perlu ditulis lagi agar tidak terjadi dimensi berlebih!). Latihan: Apa akibatnya jika kita mencantumkan `20`, `60`, dan `80` sekaligus pada satu deret ukuran dengan toleransi bengkel $\pm 0{,}5\text{ mm}$? Kunci: Terjadi konflik toleransi (*over-dimensioning*) karena $20{,}4 + 60{,}4 = 80{,}8 \gt 80{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa kendali mutu gambar teknik untuk kajian kasus Bab 17 dan proyek Bab 18. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan menjadi daftar periksa wajib untuk Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan dimensi yang sama di tampak depan dan tampak atas sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Proyek Mini Tampak Tiga Arah</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menantang pembaca menyelesaikan sebuah proyek mini mandiri: merancang objek 3D bersudut miring dan berlubang, menggambar proyeksi tiga arah dan isometrinya, lalu mengujinya lewat rekonstruksi buta.</p>
  <details>
  <summary><h3>A. Perancangan Objek 3D Komposit untuk Proyek</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan spesifikasi objek proyek yang cukup menantang—memuat minimal satu bidang miring, satu ceruk/tangga, dan satu fitur silindris/lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sketsa awal objek 3D proyek yang menggabungkan bidang ortogonal, bidang miring non-isometri, dan lubang.</p>
  <h4>Poin bahasan</h4><p>Kriteria kompleksitas objek (kotak induk $80\text{–}120\text{ mm}$, $1$ bidang miring, $1$ alur tembus, $1$ lubang); tabel koordinat simpul objek.</p>
  <h4>Definisi &amp; notasi</h4><p>Objek proyek didefinisikan sebagai gabungan aditif dan subtraktif dari balok dasar berukuran terluar bulat (kelipatan $10\text{ mm}$) dengan minimal satu bidang miring dan satu lubang silinder agar seluruh aturan garis nyata, garis tersembunyi, dan garis sumbu teruji (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan objek: (1) tentukan ukuran balok dasar (misal $100 \times 60 \times 50\text{ mm}$); (2) potong satu sudut menjadi bidang miring berujung bulat pada koordinat pasti; (3) tambahkan satu alur bawah dan satu lubang $\varnothing 20\text{ mm}$; (4) buat model fisik sederhana dari sabun/styrofoam atau sketsa kasar sebagai kunci rahasia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spesifikasi objek proyek "Braket Sudut Miring": balok dasar $100 \times 60 \times 50\text{ mm}$, potongan miring dari $(40, 0, 50)$ ke $(100, 0, 20)$ selebar penuh $60\text{ mm}$, alur dasar berukuran $40 \times 60 \times 10\text{ mm}$ di bagian tengah bawah, serta lubang vertikal $\varnothing 20\text{ mm}$ berpusat di $(20, 30)$ pada bagian atas datar. Latihan: Pada spesifikasi Braket Sudut Miring tersebut, berapakah panjang sejati bidang miring yang turun dari tinggi $50\text{ mm}$ ke $20\text{ mm}$ sepanjang $60\text{ mm}$? Kunci: $\sqrt{60^2 + 30^2} = \sqrt{4.500} \approx 67{,}08\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tahap perencanaan spesifikasi objek sebelum penggambaran proyeksi penuh. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Mengawali proyek akhir dengan mengintegrasikan konsep dimensi Bab 14 dan 17A.</p>
  <h4>Kesalahan umum</h4><p>Merancang objek yang terlalu sederhana (hanya balok polos) atau memiliki dimensi pecahan acak yang sulit digambar teliti.</p>
  </details>
  <details>
  <summary><h3>B. Pembuatan Gambar Tampak Atas, Depan, dan Samping Berskala</h3></summary>
  <p><strong>Catatan:</strong> Menuangkan objek proyek ke dalam gambar kerja tiga pandangan yang selaras dengan garis bantu $45^\circ$, garis tersembunyi, dan dimensi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan gambar ortogonal tiga tampak yang bersih, berskala, dan bebas kesalahan konvensi garis.</p>
  <h4>Poin bahasan</h4><p>Pemilihan skala pas kertas A4 ($1:1$ atau $1:2$); penyelarasan proyektor lewat garis $45^\circ$; penempatan garis tersembunyi alur dan lubang; pencantuman ukuran asli.</p>
  <h4>Definisi &amp; notasi</h4><p>Gambar kerja tiga arah proyek menyajikan tampak depan, tampak atas, dan tampak samping yang terhubung oleh proyektor ortogonal, menggunakan satu standar kuadran konsisten (Kuadran I atau Kuadran III) dan mencantumkan seluruh ukuran nyata dalam milimeter (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eksekusi gambar kerja: (1) gambar garis tipis konstruksi ketiga kotak batas tampak memakai garis $45^\circ$; (2) lukis fitur nyata dengan pensil $2B$/tebal (bidang miring tampak sebagai garis miring di depan, persegi panjang di atas dan samping); (3) tambahkan garis putus-putus dan garis sumbu; (4) lengkapi garis ukuran dan etiket.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Braket Sudut Miring ($100 \times 60 \times 50\text{ mm}$), bidang miring dari $x=40$ ke $x=100$ tampak pada tampak atas sebagai persegi panjang berukuran $60 \times 60\text{ mm}$ di sisi kanan, dan pada tampak samping kanan sebagai persegi panjang selebar $60\text{ mm}$ dan setinggi $30\text{ mm}$ (dari $z=20$ hingga $z=50$). Latihan: Di manakah garis batas alur bawah setinggi $10\text{ mm}$ terlihat sebagai garis nyata dan di mana sebagai garis tersembunyi? Kunci: Nyata di tampak depan (terpotong di dasar), dan garis putus-putus horizontal di tampak atas dan tampak samping.</p>
  <h4>Batas Cakupan</h4><p>Eksekusi gambar kerja ortogonal tiga arah untuk objek Subbab 18A. (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan secara penuh Bab 12, 14, dan 17B–C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggambar garis batas vertikal antara bidang datar atas dan awal bidang miring pada tampak atas.</p>
  </details>
  <details>
  <summary><h3>C. Penyusunan Gambar Proyeksi Isometri Pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membuat gambar isometri $30^\circ\text{–}30^\circ\text{–}90^\circ$ dari objek proyek pada lembar terpisah sebagai kunci visualisasi 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonstruksi gambar isometri lengkap dari objek proyek termasuk rusuk bidang miring non-isometri dan elips lubang.</p>
  <h4>Poin bahasan</h4><p>Metode kotak pembungkus $100 \times 60 \times 50\text{ mm}$; pemindahan titik koordinat bidang miring di sumbu $x$ dan $z$; metode empat pusat untuk lubang $\varnothing 20\text{ mm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gambar isometri pembanding memvalidasi objek proyek dalam pandangan tunggal 3D; garis miring non-isometri digambar dengan menghubungkan titik-titik ujung di rusuk kotak pembungkus, sedangkan lubang $\varnothing 20\text{ mm}$ pada bidang datar atas digambar sebagai elips empat pusat (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur isometri proyek: (1) bangun kotak isometri tipis $100 \times 60 \times 50\text{ mm}$; (2) tandai garis miring pada sisi depan dan sisi belakang kotak lalu hubungkan kedua garis miring tersebut untuk membentuk bidang miring 3D; (3) gambar alur bawah dan elips lubang atas; (4) tebalkan hanya garis tampak luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Braket Sudut Miring, dua titik potong bidang miring di muka depan adalah $(40,0,50)$ dan $(100,0,20)$, serta di muka belakang $(40,60,50)$ dan $(100,60,20)$. Menghubungkan keempat titik membentuk jajar genjang bidang miring yang paralel di gambar isometri. Latihan: Apakah kedua rusuk miring depan dan belakang pada gambar isometri tersebut tetap digambar sejajar satu sama lain? Kunci: Ya! Karena proyeksi isometri adalah proyeksi sejajar sehingga garis sejajar di 3D tetap sejajar di gambar.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan gambar isometri kunci untuk objek proyek Bab 18A. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung seluruh teknik Bab 13C–13D.</p>
  <h4>Kesalahan umum</h4><p>Menggambar rusuk miring depan dan belakang dengan kemiringan berbeda di gambar isometri sehingga bidang miring tampak melintir.</p>
  </details>
  <details>
  <summary><h3>D. Uji Baca Silang (Rekonstruksi Tanpa Melihat Model Asli)</h3></summary>
  <p><strong>Catatan:</strong> Melakukan eksperimen uji validasi komunikasi teknik: menukar gambar tiga tampak (tanpa gambar isometri) kepada rekan agar direkonstruksi ulang menjadi sketsa 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah gambar tampak tiga arah buatannya bebas ambiguitas dan dapat dipahami orang lain secara tunggal.</p>
  <h4>Poin bahasan</h4><p>Protokol tukar gambar tiga arah tanpa gambar 3D; rekonstruksi langkah demi langkah oleh rekan; pencatatan bagian yang menimbulkan keraguan.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji baca silang adalah verifikasi empiris ketunggalan representasi proyeksi: gambar tampak tiga arah dinyatakan memenuhi syarat komunikasi teknik apabila pembaca independen mampu merekonstruksi model 3D (sketsa isometri atau model fisik) yang identik dengan desain awal Bab 18A (Alloprof).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji baca silang: (1) serahkan hanya lembar gambar tiga tampak (Subbab 18B) kepada penguji; (2) minta penguji membuat sketsa isometri hasil tafsirannya memakai teknik Bab 12E; (3) bandingkan sketsa hasil tafsiran dengan gambar kunci (Subbab 18C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat diuji, rekan pembaca sempat bingung apakah alur $40 \times 60 \times 10\text{ mm}$ menembus dari depan ke belakang atau berhenti di tengah karena satu garis putus-putus pada tampak samping lupa digambar sampai tepi kiri-kanan. Uji baca silang langsung menangkap cacat proyeksi tersebut! Latihan: Jika hasil sketsa rekan menunjukkan lubang yang posisinya tertukar kiri-kanan terhadap gambar asli, kesalahan apa yang kemungkinan terjadi pada gambar kerja? Kunci: Penempatan tampak samping kiri dan kanan tidak konsisten dengan simbol Kuadran I / Kuadran III di etiket.</p>
  <h4>Batas Cakupan</h4><p>Protokol validasi komunikasi gambar proyeksi di tingkat kelas/studio. (Sumber: Alloprof).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan keterampilan membaca tampak Bab 12E dalam pengujian proyek nyata.</p>
  <h4>Kesalahan umum</h4><p>Memberikan petunjuk lisan atau memperlihatkan gambar isometri saat rekan sedang melakukan uji baca silang.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akurasi Proyeksi dan Refleksi Hasil Proyek</h3></summary>
  <p><strong>Catatan:</strong> Menutup proyek mini dan keseluruhan buku dengan audit akhir akurasi proyektor, kelengkapan garis, serta refleksi hubungan antara transformasi geometris (inversi) dan proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kualitas gambar proyeksi buatannya secara objektif serta menyimpulkan peran terpadu inversi dan proyeksi dalam geometri.</p>
  <h4>Poin bahasan</h4><p>Rubrik evaluasi proyek (akurasi proyektor, garis tersembunyi, skala, etiket, hasil uji baca); koreksi akhir; refleksi integratif Buku 21.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi proyek menilai lima aspek terukur: keselarasan tiga tampak ($\pm 0{,}5\text{ mm}$), kebenaran standar kuadran, kelengkapan garis nyata/tersembunyi/sumbu, ketepatan dimensi sejati, dan keberhasilan uji baca silang tanpa ambiguitas (Kemendikdasmen RI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan proyek: (1) periksa seluruh daftar cek Subbab 17E pada gambar revisi akhir; (2) dokumentasikan temuan dari uji baca silang 18D dan perbaikannya; (3) buat ringkasan perbedaan sifat invarian antara inversi (mengawetkan sudut dan keluarga lingkaran-garis) dan proyeksi sejajar (mengawetkan kesejajaran dan rasio segmen).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan refleksi proyek mencatat bahwa gambar awal memiliki $2$ kesalahan (kurang garis sumbu lubang di tampak samping dan lupa simbol kuadran di etiket), keduanya telah diperbaiki sehingga uji baca silang kedua menghasilkan rekonstruksi 3D tepat $100\%$. Latihan: Sebutkan satu sifat yang diawetkan oleh inversi namun dirusak oleh proyeksi miring, dan satu sifat yang diawetkan oleh proyeksi sejajar namun dirusak oleh inversi! Kunci: Inversi mengawetkan besar sudut antar-kurva (konformal) tetapi merusak kesejajaran garis; proyeksi sejajar mengawetkan kesejajaran garis tetapi merusak besar sudut.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi akhir dan sintesis penutup seluruh Buku 21 (Inversi dan Proyeksi). (Sumber: Kemendikdasmen RI).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 21 dan menandai peralihan dari Rumpun 05 (Transformasi, Inversi &amp; Proyeksi) ke Rumpun 06 (Geometri Modern).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan gambar proyek akhir tanpa melakukan perbaikan atas ambiguitas yang ditemukan saat uji baca silang.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bogomolny, Alexander. <em>Inversion: Reflection in a Circle &amp; Inversion Introduction</em>. Cut-the-Knot. <a href="https://www.cut-the-knot.org/Curriculum/Geometry/SymmetryInCircle.shtml">https://www.cut-the-knot.org/Curriculum/Geometry/SymmetryInCircle.shtml</a></li>
  <li>SchoolNova / Stony Brook University (2023). <em>Circle Inversion Geometry (Math 9A)</em>. <a href="https://schoolnova.org/sites/default/files/classes/6fb5jj90sb/ay2022/math9a/math9a-2023-05-14-file1.pdf">https://schoolnova.org/sites/default/files/classes/6fb5jj90sb/ay2022/math9a/math9a-2023-05-14-file1.pdf</a></li>
  <li>Casselman, Bill. <em>Essays on Automorphic Forms: Stereographic Projection</em>. University of British Columbia. <a href="https://personal.math.ubc.ca/~cass/research/pdf/Stereographic.pdf">https://personal.math.ubc.ca/~cass/research/pdf/Stereographic.pdf</a></li>
  <li>Kemendikdasmen RI. <em>Gambar Teknik 1: Proyeksi Ortogonal dan Proyeksi Isometri</em>. Repositori Kemendikdasmen. <a href="https://repositori.kemendikdasmen.go.id/9901/1/gambar-teknik-1.pdf">https://repositori.kemendikdasmen.go.id/9901/1/gambar-teknik-1.pdf</a></li>
  <li>Alloprof. <em>Types of Projections Used in Technical Drawings</em>. <a href="https://www.alloprof.qc.ca/en/students/vl/sciences/types-of-projections-used-in-technical-drawings-s1414">https://www.alloprof.qc.ca/en/students/vl/sciences/types-of-projections-used-in-technical-drawings-s1414</a></li>
  <li>Descriptive Geometry Reference. <em>Parallel Projection &amp; Monge's Method</em>. <a href="https://dokumen.pub/descriptive-geometry-9789855836118.html">https://dokumen.pub/descriptive-geometry-9789855836118.html</a></li>
</ul>
