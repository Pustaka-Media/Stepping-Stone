<h1>Geometri Transformasi Lanjut</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Buku "Geometri Transformasi Lanjut" membahas struktur aljabar dan sifat geometris transformasi pada bidang, meliputi grup transformasi pada bidang, sifat komposisi, transformasi identitas dan invers, grup simetri bangun datar (segitiga sama sisi, persegi, dan grup dihedral $D_n$), transformasi affine, matriks transformasi homogen $3 \times 3$, transformasi konformal, klasifikasi isometri bidang (translasi, rotasi, refleksi, dan refleksi geser), klasifikasi simetri pita (7 grup frieza), pola kristalografi bidang beserta pembatasan kristalografi, pengenalan 17 grup wallpaper, analisis geometris ornamen dan pola keramik berkala, invarian transformasi menurut program Erlangen, serta proyek mini katalog simetri. Buku-buku lain dalam kelompok 06. Geometri Modern, yakni Buku 22 (Geometri Non-Euclid Pengenalan), Buku 23 (Geometri Projektif), dan Buku 24 (Geometri Fraktal dan Topologi Awal), membahas pokoknya masing-masing dan tidak diulang di sini.</p>

<details>
<summary><h2>Bab 1: Grup transformasi pada bidang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas transformasi bijektif pada bidang, komposisi sebagai operasi, dan syarat agar kumpulan transformasi membentuk grup. Contoh utama menggunakan rotasi bidang dan simetri persegi; pembahasan tidak mencakup klasifikasi lengkap isometri, transformasi projektif, atau struktur geometri non-Euclid.</p>

<details>
<summary><h3>A. Himpunan transformasi</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menetapkan pengertian transformasi sebagai pemetaan bijektif bidang ke dirinya dan membedakannya dari sekadar fungsi koordinat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat mengidentifikasi domain dan kodomain transformasi, menentukan apakah suatu pemetaan merupakan transformasi bidang, serta mengenali transformasi identitas dan inversnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Transformasi bidang sebagai pemetaan dari $\mathbb{R}^2$ ke $\mathbb{R}^2$.</li>
<li>Syarat satu-satu dan onto yang bersama-sama menjamin adanya invers.</li>
<li>Perbedaan antara himpunan semua transformasi dan himpunan bagian yang dipilih berdasarkan sifat tertentu.</li>
<li>Transformasi identitas sebagai pemetaan yang membiarkan setiap titik tetap.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Transformasi bidang adalah pemetaan bijektif $T:\mathbb{R}^2\to\mathbb{R}^2$. Jika $P=(x,y)$, citra titik tersebut ditulis $T(P)$ atau $T(x,y)$. Identitas ditulis $I$ dan memenuhi $I(x,y)=(x,y)$. Karena $T$ bijektif, setiap transformasi memiliki invers $T^{-1}$ dengan $T^{-1}\circ T=T\circ T^{-1}=I$. Contoh transformasi mencakup translasi, rotasi, pencerminan, dan pemetaan afin invertibel. Sifat-sifat ini menjadi dasar pembahasan transformasi dan simetri dalam geometri transformasi (Martin, 1982; LibreTexts Geometry, Mark Fitch).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa apakah rumus $T(x,y)=(u(x,y),v(x,y))$ mendefinisikan transformasi bidang, tentukan apakah setiap keluaran memiliki tepat satu prapeta. Jika rumusnya linear, $T(\mathbf{x})=A\mathbf{x}$, pemetaan tersebut bijektif tepat ketika $\det A\ne 0$. Untuk pemetaan afin $T(\mathbf{x})=A\mathbf{x}+\mathbf{b}$, syarat bijektivitasnya juga $\det A\ne 0$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Tentukan apakah $T(x,y)=(x+2y,\,y)$ merupakan transformasi. Matriks linearnya ialah $A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$, sehingga $\det A=1\ne0$. Untuk mencari invers, tulis $u=x+2y$ dan $v=y$. Maka $y=v$ dan $x=u-2v$, jadi $T^{-1}(u,v)=(u-2v,v)$. Kesimpulannya, $T$ adalah transformasi bidang.</li>
<li><strong>Latihan 1:</strong> Periksa apakah $S(x,y)=(x,0)$ merupakan transformasi bidang. Jelaskan dengan menyebutkan apakah pemetaan itu satu-satu dan onto.</li>
<li><strong>Latihan 2:</strong> Tentukan invers dari $U(x,y)=(3x-y,\,x+y)$, atau jelaskan mengapa invers tidak ada.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas bijektivitas dan contoh koordinat dasar, bukan klasifikasi seluruh pemetaan kontinu atau analisis topologi bidang. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Komposisi dua transformasi akan dibahas pada subbab berikutnya. Keberadaan invers penting karena grup transformasi mensyaratkan setiap unsur memiliki invers di dalam himpunan yang sama.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap setiap rumus yang menghasilkan pasangan koordinat sebagai transformasi. Pemetaan seperti $(x,y)\mapsto(x,0)$ tidak bijektif karena banyak titik memiliki citra sama dan titik dengan koordinat kedua bukan nol tidak berada dalam hasilnya.</p>

</details>

<details>
<summary><h3>B. Operasi komposisi</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menjelaskan komposisi sebagai operasi yang menerapkan transformasi paling kanan terlebih dahulu.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat menghitung komposisi transformasi melalui rumus koordinat atau matriks serta menafsirkan urutan penerapannya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Notasi $S\circ T$ berarti menerapkan $T$ terlebih dahulu, kemudian $S$.</li>
<li>Komposisi transformasi tetap merupakan pemetaan bidang.</li>
<li>Komposisi bersifat asosiatif, tetapi pada umumnya tidak komutatif.</li>
<li>Representasi matriks memudahkan perhitungan transformasi linear.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk transformasi $T,S:\mathbb{R}^2\to\mathbb{R}^2$, komposisi $S\circ T$ didefinisikan oleh $(S\circ T)(P)=S(T(P))$. Dalam notasi matriks kolom, jika $T(\mathbf{x})=A\mathbf{x}$ dan $S(\mathbf{x})=B\mathbf{x}$, maka $(S\circ T)(\mathbf{x})=BA\mathbf{x}$. Urutan faktor matriks tersebut mencerminkan bahwa $A$ bekerja lebih dahulu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $S\circ T$, pertama-tama hitung $T(x,y)$, lalu masukkan hasilnya ke rumus $S$. Untuk komposisi matriks, kalikan matriks transformasi kedua di sebelah kiri matriks transformasi pertama. Uji urutan dengan membandingkan $S\circ T$ dan $T\circ S$; kedua hasil tidak harus sama.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan $T(x,y)=(x+1,y)$ dan $S(x,y)=(-y,x)$, yaitu rotasi $90^\circ$ berlawanan arah jarum jam terhadap titik asal. Maka $T(2,3)=(3,3)$ dan $(S\circ T)(2,3)=S(3,3)=(-3,3)$. Sebaliknya, $S(2,3)=(-3,2)$, sehingga $(T\circ S)(2,3)=(-2,2)$. Jadi, $S\circ T\ne T\circ S$.</li>
<li><strong>Latihan 1:</strong> Untuk $A(x,y)=(x,y+2)$ dan $B(x,y)=(2x,y)$, hitung $(B\circ A)(x,y)$ dan $(A\circ B)(x,y)$. Apakah keduanya sama?</li>
<li><strong>Latihan 2:</strong> Diberikan $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ dan $M=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$. Hitung $MR$ dan $RM$, lalu jelaskan perbedaannya sebagai komposisi transformasi.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Contoh matriks pada subbab ini berpusat pada transformasi linear dan transformasi sederhana. Representasi homogen untuk komposisi transformasi afin tidak dikembangkan. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Komposisi menyediakan operasi yang diperlukan untuk membentuk grup. Sifat asosiatifnya menjadi salah satu syarat grup, sedangkan urutan komposisi akan menentukan tabel operasi pada subbab E.</p>

<h4>Kesalahan umum</h4>
<p>Menafsirkan $S\circ T$ sebagai menerapkan $S$ lebih dahulu. Kesalahan lain adalah mengalikan matriks dalam urutan yang sama dengan urutan penerapan, padahal matriks transformasi pertama berada di sebelah kanan.</p>

</details>

<details>
<summary><h3>C. Sifat tertutup</h3></summary>

<p><strong>Catatan:</strong> Subbab ini memeriksa apakah hasil komposisi dua anggota suatu himpunan tetap menjadi anggota himpunan tersebut.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat menguji sifat tertutup pada himpunan transformasi dan menjelaskan mengapa ketertutupan saja belum cukup untuk menjamin bahwa himpunan itu merupakan grup.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Definisi ketertutupan terhadap komposisi.</li>
<li>Ketertutupan pada seluruh transformasi bijektif dan pada himpunan bagian tertentu.</li>
<li>Peran identitas, invers, dan asosiativitas dalam definisi grup.</li>
<li>Contoh himpunan transformasi yang tidak tertutup.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Himpunan transformasi $\mathcal{G}$ tertutup terhadap komposisi jika untuk setiap $S,T\in\mathcal{G}$ berlaku $S\circ T\in\mathcal{G}$. Grup transformasi adalah himpunan transformasi yang tertutup terhadap komposisi, memuat identitas, memiliki invers untuk setiap anggotanya, dan menggunakan operasi yang asosiatif. Himpunan semua transformasi bijektif pada bidang tertutup terhadap komposisi, tetapi memiliki tak terhingga banyak anggota.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji ketertutupan, ambil anggota umum atau periksa seluruh pasangan anggota bila himpunannya berhingga. Hitung komposisinya, lalu pastikan hasilnya memenuhi definisi keanggotaan himpunan. Setelah ketertutupan terbukti, periksa identitas dan invers secara terpisah; jangan menyimpulkan sifat grup dari ketertutupan saja.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pertimbangkan himpunan $\mathcal{S}=\{I,R\}$, dengan $I(x,y)=(x,y)$ dan $R(x,y)=(-y,x)$. Karena $(R\circ R)(x,y)=(-x,-y)$, diperoleh $R^2\notin\mathcal{S}$. Maka $\mathcal{S}$ tidak tertutup terhadap komposisi dan bukan grup. Jika himpunan diperluas menjadi $\{I,R,R^2,R^3\}$, komposisi memenuhi $R^i\circ R^j=R^{i+j\pmod 4}$, sehingga tertutup; setiap anggotanya juga memiliki invers di dalam himpunan.</li>
<li><strong>Latihan 1:</strong> Periksa ketertutupan $\{I,R^2\}$ untuk rotasi $R$ sebesar $90^\circ$ yang didefinisikan pada contoh. Tentukan identitas dan invers setiap anggotanya.</li>
<li><strong>Latihan 2:</strong> Apakah himpunan yang hanya terdiri atas semua translasi dengan vektor $(a,0)$, untuk $a\in\mathbb{R}$, tertutup terhadap komposisi? Tunjukkan dengan menjumlahkan vektor translasi.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas sifat grup pada kumpulan transformasi bidang. Pembahasan tidak mencakup pembuktian teorema klasifikasi grup simetri maupun struktur grup tak hingga yang lebih lanjut. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Ketertutupan menjadi penghubung antara operasi komposisi dan tabel grup. Grup simetri persegi yang dibahas dalam subbab D memberi contoh himpunan berhingga yang tertutup dan memiliki invers.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap himpunan tertutup otomatis merupakan grup. Contohnya, himpunan yang tertutup tetapi tidak memuat identitas atau tidak memuat invers belum memenuhi semua aksioma grup.</p>

</details>

<details>
<summary><h3>D. Contoh empat transformasi</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menggunakan empat rotasi berpusat di titik asal sebagai contoh konkret grup siklik berhingga.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat menghitung empat rotasi seperempat putaran, menuliskannya dalam bentuk koordinat dan matriks, serta menentukan hasil komposisinya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Rotasi terhadap titik asal dan orientasi positif berlawanan arah jarum jam.</li>
<li>Empat rotasi $I,R,R^2,R^3$ sebagai transformasi yang berbeda.</li>
<li>Relasi $R^4=I$ dan pengurangan pangkat modulo $4$.</li>
<li>Grup siklik yang dihasilkan oleh satu rotasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tetapkan $R(x,y)=(-y,x)$ sebagai rotasi $90^\circ$ berlawanan arah jarum jam. Empat transformasi yang dipakai ialah $I(x,y)=(x,y)$, $R(x,y)=(-y,x)$, $R^2(x,y)=(-x,-y)$, dan $R^3(x,y)=(y,-x)$. Dengan notasi matriks, $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, sedangkan $R^2=-I_2$ dan $R^3=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Himpunan $\{I,R,R^2,R^3\}$ adalah grup siklik berorde empat, yaitu $C_4$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $R^i\circ R^j=R^{i+j}$ dan sederhanakan pangkat dengan mengambil sisa pembagian oleh $4$. Sebagai contoh, $R^5=R^{4+1}=R$ karena $R^4=I$. Untuk menghitung citra titik, terapkan rumus koordinat sesuai banyaknya putaran seperempat lingkaran.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Hitung $R^3(2,-1)$ dan $R^2\circ R^3$. Dari rumus $R^3(x,y)=(y,-x)$, diperoleh $R^3(2,-1)=(-1,-2)$. Untuk komposisi, $R^2\circ R^3=R^5=R$, sehingga hasilnya adalah transformasi $(x,y)\mapsto(-y,x)$.</li>
<li><strong>Latihan 1:</strong> Hitung $R^2(-3,4)$ dan nyatakan sudut rotasi yang diwakili oleh $R^2$.</li>
<li><strong>Latihan 2:</strong> Tentukan $R^7$ dan invers dari $R^3$ dengan menggunakan pangkat modulo $4$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Keempat transformasi pada subbab ini adalah rotasi yang mempertahankan jarak dan orientasi. Refleksi tidak termasuk dalam himpunan $C_4$, dan grup simetri lengkap persegi memuat empat simetri tambahan. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menunjukkan bagaimana sifat tertutup dapat dibuktikan melalui aturan pangkat. Tabel komposisinya menjadi pola dasar untuk latihan tabel pada subbab berikutnya.</p>

<h4>Kesalahan umum</h4>
<p>Mencampuradukkan $R^2$ sebagai perkalian skalar dengan notasi pangkat komposisi. Di sini $R^2$ berarti $R\circ R$, yaitu rotasi $180^\circ$, bukan kuadrat setiap koordinat.</p>

</details>

<details>
<summary><h3>E. Latihan menyusun tabel komposisi</h3></summary>

<p><strong>Catatan:</strong> Subbab ini melatih penyusunan tabel Cayley dengan konvensi bahwa entri baris $g$, kolom $h$ adalah $g\circ h$.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat menyusun tabel komposisi grup rotasi seperempat putaran dan tabel grup simetri persegi, lalu menggunakannya untuk menemukan invers serta memeriksa ketertutupan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Baris dan kolom tabel mewakili unsur grup.</li>
<li>Setiap entri diperoleh dengan mengomposisikan unsur baris dengan unsur kolom.</li>
<li>Tabel grup $C_4$ dihitung dengan pangkat modulo $4$.</li>
<li>Tabel simetri persegi memuat rotasi dan refleksi, dengan komposisi yang umumnya tidak komutatif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tabel komposisi atau tabel Cayley mencatat hasil operasi untuk setiap pasangan unsur. Untuk $C_4=\{I,R,R^2,R^3\}$, entri pada baris $R^i$ dan kolom $R^j$ adalah $R^{i+j\pmod 4}$. Untuk grup simetri persegi, gunakan $r$ sebagai rotasi $90^\circ$ berlawanan arah jarum jam dan $s$ sebagai refleksi terhadap sumbu-$x$. Unsurnya adalah $\{e,r,r^2,r^3,s,rs,r^2s,r^3s\}$, dengan relasi $r^4=e$, $s^2=e$, dan $sr=r^{-1}s$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk tabel $C_4$, tambahkan eksponen baris dan kolom lalu ambil sisanya modulo $4$. Untuk grup persegi, sederhanakan komposisi memakai $r^4=e$, $s^2=e$, dan $sr=r^{-1}s$ hingga hasilnya menjadi salah satu dari delapan unsur. Pastikan setiap hasil berada di dalam himpunan. Unsur identitas memiliki baris dan kolom yang menyalin urutan unsur, sedangkan invers suatu unsur ditemukan pada entri yang menghasilkan $e$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Susun tabel untuk $C_4$. Dengan konvensi entri baris dikomposisikan dengan kolom, diperoleh:
$$
\begin{array}{c|cccc}
\circ & I & R & R^2 & R^3\\ \hline
I & I & R & R^2 & R^3\\
R & R & R^2 & R^3 & I\\
R^2 & R^2 & R^3 & I & R\\
R^3 & R^3 & I & R & R^2
\end{array}
$$
Sebagai pemeriksaan, entri baris $R^3$, kolom $R$ adalah $R^4=I$. Maka invers $R$ ialah $R^3$, dan setiap entri tabel tetap berada dalam $C_4$.</li>
<li><strong>Latihan 1:</strong> Lengkapi tabel komposisi untuk grup simetri persegi dengan unsur $\{e,r,r^2,r^3,s,rs,r^2s,r^3s\}$. Gunakan relasi pada definisi dan jelaskan konvensi urutan komposisi yang dipakai.</li>
<li><strong>Latihan 2:</strong> Dalam grup simetri persegi, hitung $s\circ r$ dan $r\circ s$. Gunakan relasi $sr=r^{-1}s$ untuk membandingkan hasilnya. Tentukan apakah kedua komposisi sama.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Latihan tabel dibatasi pada grup rotasi $C_4$ dan simetri persegi. Tidak dibahas tabel bagi seluruh grup permutasi atau klasifikasi grup simetri bidang yang lebih luas. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Tabel merangkum komposisi, ketertutupan, identitas, dan invers dalam satu representasi. Grup simetri persegi merupakan contoh grup dihedral yang menggabungkan rotasi dan refleksi, sebagaimana pembahasan grup dihedral dalam LibreTexts Abstract Algebra I.</p>

<h4>Kesalahan umum</h4>
<p>Menukar urutan komposisi, mengisi tabel dengan hasil di luar himpunan tanpa menyadari bahwa hal itu menandakan kegagalan ketertutupan, atau menganggap tabel harus simetris terhadap diagonal utama. Komposisi transformasi tidak selalu komutatif.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Komposisi transformasi dan sifatnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas urutan penerapan transformasi bidang, cara membandingkan hasil komposisi melalui rumus dan gambar, serta sifat grup pada himpunan isometri Euclidean. Fokusnya adalah transformasi yang dapat dinyatakan secara eksplisit, bukan klasifikasi lengkap semua transformasi atau pembahasan geometri non-Euclidean, projektif, maupun topologi.</p>

<details>
<summary><h3>A. Komposisi tidak selalu komutatif</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa menukar urutan dua transformasi dapat mengubah hasilnya, dengan membedakan urutan penerapan dari notasi komposisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menafsirkan $f\circ g$ dengan benar dan menguji apakah dua transformasi komutatif menggunakan titik uji atau rumus koordinat.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Dalam $f\circ g$, transformasi $g$ diterapkan lebih dahulu, kemudian hasilnya dikenai $f$.</li>
<li>Dua transformasi $f$ dan $g$ komutatif jika $f\circ g=g\circ f$ untuk setiap titik dalam bidang.</li>
<li>Kesamaan hasil pada satu titik saja belum membuktikan bahwa dua komposisi sama sebagai transformasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jika $f,g:\mathbb{R}^2\to\mathbb{R}^2$, komposisi $f\circ g$ didefinisikan oleh $(f\circ g)(P)=f(g(P))$. Komposisi tersebut komutatif dengan $g\circ f$ hanya jika kedua pemetaan memberikan hasil yang sama untuk semua $P$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji komutativitas, pilih titik $P$, hitung $f(g(P))$ dan $g(f(P))$ secara terpisah, lalu bandingkan. Jika ditemukan satu titik dengan hasil berbeda, kedua transformasi terbukti tidak komutatif. Untuk membuktikan komutativitas, diperlukan kesamaan pada semua titik, biasanya ditunjukkan melalui rumus umum.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan $f(x,y)=(x,-y)$ adalah pencerminan terhadap sumbu $x$ dan $g(x,y)=(x,y+1)$ adalah translasi satu satuan ke atas. Pada $P=(0,0)$, diperoleh $(f\circ g)(P)=f(0,1)=(0,-1)$, sedangkan $(g\circ f)(P)=g(0,0)=(0,1)$. Karena hasilnya berbeda, $f$ dan $g$ tidak komutatif.</li>
<li><strong>Latihan 1:</strong> Bandingkan $f\circ g$ dan $g\circ f$ jika $f(x,y)=(-x,y)$ dan $g(x,y)=(x+2,y)$. Tentukan apakah kedua transformasi komutatif.</li>
<li><strong>Latihan 2:</strong> Ambil rotasi $90^\circ$ berpusat di titik asal dan rotasi $180^\circ$ dengan pusat yang sama. Periksa apakah kedua rotasi komutatif dengan menuliskan matriksnya.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini memperkenalkan sifat komutatif atau ketidakkomutatifan melalui contoh dan pengujian langsung. Pembuktian klasifikasi semua pasangan transformasi yang komutatif tidak dibahas. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Gagasan urutan ini menjadi dasar perhitungan contoh pada subbab B dan C. Dalam teori grup, komposisi yang tidak komutatif merupakan ciri penting banyak grup simetri.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah membaca $f\circ g$ sebagai “terapkan $f$ lebih dahulu”, atau menyimpulkan dua transformasi sama hanya karena keduanya memberikan hasil sama untuk satu titik uji.</p>

</details>

<details>
<summary><h3>B. Contoh dua urutan berbeda</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menghitung secara eksplisit dua urutan transformasi pada titik yang sama agar dampak perubahan urutan terlihat pada koordinat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun rumus komposisi dari transformasi-translasi dan rotasi, serta menghitung hasil kedua urutan tanpa tertukar.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Rotasi berpusat di titik asal dapat ditulis sebagai perkalian matriks.</li>
<li>Translasi menambahkan vektor pada koordinat titik.</li>
<li>Komposisi transformasi affine dapat dihitung dengan menerapkan aturan terdalam lebih dahulu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan rotasi $R(x,y)=(-y,x)$, yaitu rotasi $90^\circ$ berlawanan arah jarum jam terhadap titik asal, dan translasi $T(x,y)=(x+1,y)$. Dengan notasi kolom, matriks rotasinya adalah $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk urutan $T\circ R$, rotasikan titik terlebih dahulu kemudian tambahkan vektor translasi. Untuk urutan $R\circ T$, translasi dilakukan terlebih dahulu lalu hasilnya diputar. Komposisi kedua urutan dapat dibandingkan dengan mengembangkan rumus umum atau mengevaluasi keduanya pada titik yang sama.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $P=(1,0)$. Untuk $T\circ R$, diperoleh $R(P)=(0,1)$ dan kemudian $T(0,1)=(1,1)$. Untuk $R\circ T$, diperoleh $T(P)=(2,0)$ dan kemudian $R(2,0)=(0,2)$. Jadi, $(T\circ R)(1,0)=(1,1)$, sedangkan $(R\circ T)(1,0)=(0,2)$.</li>
<li><strong>Latihan 1:</strong> Dengan $R(x,y)=(-y,x)$ dan $T(x,y)=(x,y+2)$, hitung $(T\circ R)(2,1)$ dan $(R\circ T)(2,1)$.</li>
<li><strong>Latihan 2:</strong> Tentukan rumus umum untuk $T\circ R$ dan $R\circ T$ pada contoh utama, lalu cari semua titik $P=(x,y)$ yang kebetulan memiliki hasil sama pada kedua urutan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada komposisi transformasi affine sederhana di bidang. Pembahasan numerik ini tidak mencakup pemodelan transformasi dengan koordinat homogen atau perangkat lunak geometri. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menerapkan aturan notasi pada subbab A dan menyediakan data koordinat yang dapat diperiksa secara visual pada subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menjumlahkan vektor translasi sebelum rotasi pada kedua urutan, padahal perubahan urutan mengubah vektor yang dikenai rotasi. Kesalahan lain adalah mengalikan matriks dalam urutan yang sama dengan urutan pembacaan dari kiri ke kanan tanpa memperhatikan bahwa faktor paling kanan bekerja lebih dahulu.</p>

</details>

<details>
<summary><h3>C. Hasil yang berbeda</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa perbedaan dua komposisi dapat dibuktikan sebagai perbedaan pemetaan, bukan sekadar sebagai perbedaan pada satu gambar atau satu titik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh rumus kedua komposisi, membandingkannya pada titik sembarang, dan mengidentifikasi titik-titik yang mungkin menjadi pengecualian.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Rumus umum mengungkapkan bagaimana setiap koordinat berubah pada seluruh bidang.</li>
<li>Satu titik dengan hasil berbeda cukup untuk membuktikan dua pemetaan tidak sama.</li>
<li>Dua pemetaan yang tidak sama masih dapat berimpit pada sejumlah titik tertentu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pakai kembali $f(x,y)=(x,-y)$ dan $g(x,y)=(x,y+1)$. Sebagai transformasi affine, keduanya memiliki rumus yang berlaku untuk setiap $(x,y)\in\mathbb{R}^2$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung kedua komposisi pada titik umum:
$$
(f\circ g)(x,y)=f(x,y+1)=(x,-y-1),
$$
$$
(g\circ f)(x,y)=g(x,-y)=(x,-y+1).
$$
Kedua hasil selalu berbeda pada koordinat kedua sebesar $2$, sehingga tidak ada titik di bidang yang membuat hasil keduanya sama.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $P=(3,2)$, diperoleh $(f\circ g)(P)=(3,-3)$ dan $(g\circ f)(P)=(3,-1)$. Selisih koordinat kedua adalah $-2$, sesuai dengan perbandingan rumus umum. Karena koordinat kedua berbeda untuk setiap $y$, kedua komposisi tidak berimpit pada titik mana pun.</li>
<li><strong>Latihan 1:</strong> Misalkan $a(x,y)=(x+1,y)$ dan $b(x,y)=(-x,y)$. Turunkan rumus $a\circ b$ dan $b\circ a$, kemudian tentukan titik-titik tempat kedua hasil sama.</li>
<li><strong>Latihan 2:</strong> Untuk $u(x,y)=(x+2,y)$ dan $v(x,y)=(x,y+3)$, hitung kedua urutan dan jelaskan mengapa hasilnya sama untuk semua titik.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada kesamaan rumus transformasi affine di bidang. Tidak dibahas persamaan umum untuk menentukan pusat atau sumbu transformasi dari data eksperimen. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Rumus umum memperkuat pengujian titik pada subbab A dan perhitungan khusus pada subbab B. Perbedaan aljabar yang ditemukan dapat dicocokkan dengan lintasan titik pada gambar.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyamakan “tidak komutatif” dengan “tidak pernah menghasilkan titik yang sama”. Pada pasangan transformasi lain, dua komposisi dapat berbeda sebagai pemetaan tetapi tetap berimpit pada titik-titik tertentu.</p>

</details>

<details>
<summary><h3>D. Memeriksa dengan gambar</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menggunakan gambar berkoordinat untuk memeriksa hasil komposisi, sementara pembuktian kesamaan transformasi tetap bertumpu pada koordinat atau rumus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membuat sketsa dua urutan transformasi dari titik-titik acuan dan menggunakan ukuran atau koordinat untuk memeriksa hasilnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Urutan transformasi perlu ditandai pada setiap tahap, misalnya $P\to g(P)\to f(g(P))$.</li>
<li>Segitiga atau bangun berlabel membantu melacak titik bersesuaian setelah transformasi.</li>
<li>Untuk isometri, panjang sisi dan besar sudut bangun dipertahankan, tetapi posisi dan orientasi dapat berubah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jika $P_1P_2P_3$ adalah segitiga, bayangannya oleh $h$ ditulis $h(P_1)h(P_2)h(P_3)$. Label titik dipertahankan agar urutan bayangan dapat dibedakan dari bentuk bangunnya saja.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih titik atau bangun dengan koordinat yang mudah digambar. Terapkan transformasi pertama pada setiap titik sudut, lalu terapkan transformasi kedua pada hasilnya. Ulangi untuk urutan yang ditukar. Periksa koordinat titik akhir dan, jika transformasinya isometri, cocokkan pula panjang sisi. Gambar adalah alat pemeriksaan, bukan pengganti pembuktian untuk semua titik.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil segitiga dengan $A=(0,0)$, $B=(1,0)$, dan $C=(0,1)$; gunakan $f(x,y)=(x,-y)$ dan $g(x,y)=(x,y+1)$. Untuk $f\circ g$, titik-titik bayangannya ialah $A'=(0,-1)$, $B'=(1,-1)$, dan $C'=(0,-2)$. Untuk $g\circ f$, hasilnya ialah $A''=(0,1)$, $B''=(1,1)$, dan $C''=(0,2)$. Kedua segitiga kongruen, tetapi terletak pada posisi berbeda. Panjang setiap sisi tetap, misalnya $|A'B'|=|A''B''|=1$.</li>
<li><strong>Latihan 1:</strong> Gambarkan persegi dengan titik sudut $(0,0)$, $(1,0)$, $(1,1)$, dan $(0,1)$. Terapkan pencerminan terhadap sumbu $x$ dan translasi $(2,0)$ dalam kedua urutan, lalu bandingkan posisi hasilnya.</li>
<li><strong>Latihan 2:</strong> Buat sketsa rotasi $90^\circ$ berpusat di titik asal dan translasi $(1,0)$ pada titik $(1,0)$ dalam kedua urutan. Cocokkan sketsa dengan koordinat hasil pada subbab B.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Sketsa berfungsi sebagai pemeriksaan intuitif dan tidak membahas teknik menggambar presisi atau penggunaan perangkat lunak. Kesamaan gambar secara kasatmata tidak diperlakukan sebagai bukti formal. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan visual menghubungkan hasil koordinat dari subbab B dan C dengan sifat geometri isometri, khususnya pelestarian jarak yang dibahas dalam kerangka transformasi Euclidean.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah membandingkan bentuk tanpa memperhatikan letak atau label titik, serta menganggap dua gambar yang tampak berimpit pasti sama secara matematis. Skala gambar yang tidak akurat juga dapat menyamarkan perbedaan koordinat.</p>

</details>

<details>
<summary><h3>E. Memeriksa sifat grup</h3></summary>

<p><strong>Catatan:</strong> Subbab ini memeriksa syarat grup untuk komposisi isometri Euclidean bidang dan menunjukkan bahwa sifat grup tidak mensyaratkan komutativitas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa identitas, invers, asosiativitas, dan ketertutupan pada himpunan isometri bidang, serta membedakan sifat-sifat tersebut dari komutativitas.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Isometri mempertahankan jarak, dan komposisi dua isometri tetap merupakan isometri.</li>
<li>Pemetaan identitas dan invers dari isometri bidang juga merupakan isometri.</li>
<li>Komposisi fungsi bersifat asosiatif, tetapi umumnya tidak komutatif.</li>
<li>Simetri suatu bangun membentuk grup jika komposisi yang dimaksud tetap berada dalam himpunan simetri bangun tersebut.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Suatu himpunan transformasi dengan operasi komposisi merupakan grup jika operasi itu tertutup, asosiatif, memiliki unsur identitas, dan setiap unsur memiliki invers dalam himpunan. Grup tidak harus komutatif. Untuk isometri $h$, sifat jarak ditulis $d(h(P),h(Q))=d(P,Q)$ untuk semua titik $P,Q$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa empat syarat grup secara berurutan. Ketertutupan mengikuti dari
$$
d((f\circ g)(P),(f\circ g)(Q))
=d(f(g(P)),f(g(Q)))
=d(g(P),g(Q))
=d(P,Q).
$$
Identitas adalah $\operatorname{id}(P)=P$. Untuk isometri bidang, inversnya juga mempertahankan jarak. Asosiativitas diperoleh dari sifat komposisi fungsi:
$$
(f\circ g)\circ h=f\circ(g\circ h).
$$
Urutan tanda kurung tidak mengubah hasil, tetapi menukar urutan fungsi belum tentu memberi hasil sama.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pertimbangkan simetri persegi yang berpusat di titik asal dengan titik sudut $(1,1)$, $(-1,1)$, $(-1,-1)$, dan $(1,-1)$. Rotasi $r(x,y)=(-y,x)$ serta pencerminan $s(x,y)=(x,-y)$ mempertahankan persegi. Keduanya memiliki invers di dalam himpunan simetri: $r^{-1}(x,y)=(y,-x)$ dan $s^{-1}=s$. Komposisinya juga simetri persegi. Sebagai pemeriksaan urutan, $(r\circ s)(1,1)=r(1,-1)=(1,1)$, sedangkan $(s\circ r)(1,1)=s(-1,1)=(-1,-1)$. Jadi, grup simetri persegi memenuhi sifat grup meskipun kedua unsur ini tidak komutatif.</li>
<li><strong>Latihan 1:</strong> Tunjukkan bahwa komposisi dua isometri bidang mempertahankan jarak dengan memakai definisi isometri.</li>
<li><strong>Latihan 2:</strong> Untuk rotasi $r(x,y)=(-y,x)$, tuliskan $r^2$, $r^3$, dan $r^4$. Tentukan identitas dan invers $r$ di antara rotasi-rotasi tersebut.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini memeriksa aksioma grup untuk isometri Euclidean dan contoh simetri persegi. Klasifikasi seluruh grup simetri bidang, grup wallpaper, dan teori representasi grup tidak dibahas. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Komposisi menjadi operasi grup, sedangkan ketidakkomutatifan pada subbab sebelumnya memperlihatkan bahwa aksioma grup tidak memaksa urutan transformasi dapat ditukar. Contoh persegi menghubungkan perhitungan koordinat dengan simetri bangun.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah mengira asosiativitas berarti komutativitas. Asosiativitas mengubah pengelompokan, seperti $(f\circ g)\circ h=f\circ(g\circ h)$; komutativitas menukar urutan, seperti $f\circ g=g\circ f$, dan sifat kedua ini tidak selalu berlaku.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Transformasi identitas dan invers</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas identitas sebagai transformasi yang mempertahankan setiap titik dan invers sebagai transformasi yang membatalkan suatu transformasi melalui komposisi. Pembahasan dibatasi pada transformasi bijektif di bidang, dengan penekanan pada translasi dan pemeriksaan hasil; transformasi yang tidak memiliki invers global tidak dibahas secara mendalam.</p>

<details>
<summary><h3>A. Identitas tidak mengubah titik</h3></summary>

<p><strong>Catatan:</strong> Subbab ini memperkenalkan transformasi identitas melalui pengaruhnya pada setiap titik dan kedudukannya dalam komposisi transformasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat menyatakan transformasi identitas dalam notasi fungsi dan koordinat, serta menjelaskan mengapa identitas bertindak sebagai unsur netral dalam komposisi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Identitas mempertahankan setiap titik pada bidang.</li>
<li>Komposisi dengan identitas tidak mengubah hasil transformasi lain.</li>
<li>Identitas pada bidang dapat ditulis sebagai fungsi koordinat atau matriks homogen.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Transformasi identitas pada bidang, ditulis $I$, didefinisikan oleh $I(P)=P$ untuk setiap titik $P$. Jika titik dinyatakan sebagai pasangan koordinat, maka $I(x,y)=(x,y)$. Dalam koordinat homogen, identitas dapat dinyatakan dengan matriks $\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap transformasi $T$ dan titik $P$, berlaku $(I\circ T)(P)=I(T(P))=T(P)$ dan $(T\circ I)(P)=T(I(P))=T(P)$. Jadi, urutan komposisi tetap perlu diperhatikan, tetapi identitas tidak mengubah hasil pada kedua sisi.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan $T(x,y)=(x+4,y-2)$ dan $P=(-1,3)$. Diperoleh $T(P)=(3,1)$. Selanjutnya, $(I\circ T)(P)=I(3,1)=(3,1)$ dan $(T\circ I)(P)=T(-1,3)=(3,1)$. Hasil akhirnya pada kedua komposisi adalah $(3,1)$.</li>
<li><strong>Latihan 1:</strong> Tuliskan hasil $I(7,-5)$ dan jelaskan mengapa titik tersebut tidak berpindah.</li>
<li><strong>Latihan 2:</strong> Jika $S(x,y)=(2x,y+1)$, hitung $(I\circ S)(3,2)$ dan $(S\circ I)(3,2)$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menetapkan sifat identitas dalam transformasi bidang. Pembahasan tidak mencakup klasifikasi semua transformasi atau struktur grup secara lengkap. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Identitas menjadi acuan untuk mengenali invers: komposisi sebuah transformasi dengan inversnya harus menghasilkan identitas. Sifat ini menjadi dasar subbab berikutnya.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap identitas sebagai transformasi yang menggeser titik sedikit atau hanya mempertahankan bentuk bangun. Identitas mempertahankan setiap titik tepat pada koordinat semula, bukan sekadar menjaga ukuran atau bentuk.</p>

</details>

<details>
<summary><h3>B. Invers mengembalikan posisi</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menjelaskan invers sebagai transformasi yang membatalkan pengaruh transformasi asal melalui komposisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat mengidentifikasi kapan suatu transformasi memiliki invers dan memeriksa apakah dua transformasi saling invers dengan menguji komposisinya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Invers mengembalikan citra suatu titik ke titik asalnya.</li>
<li>Transformasi harus bijektif agar memiliki invers sebagai fungsi pada bidang yang sama.</li>
<li>Komposisi transformasi dengan invers menghasilkan identitas pada kedua urutan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jika $T$ bijektif, inversnya ditulis $T^{-1}$ dan memenuhi $T^{-1}(T(P))=P$ serta $T(T^{-1}(P))=P$ untuk setiap titik $P$. Dengan notasi komposisi, syarat tersebut menjadi $T^{-1}\circ T=I$ dan $T\circ T^{-1}=I$. Pangkat $-1$ menunjukkan invers fungsi, bukan kebalikan setiap koordinat secara terpisah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari invers, tulis koordinat citra sebagai variabel, selesaikan persamaan untuk koordinat asal, lalu nyatakan koordinat asal sebagai fungsi koordinat citra. Setelah itu, substitusikan kedua komposisi untuk memastikan bahwa hasilnya identitas.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $T(x,y)=(2x+1,y-3)$. Misalkan $(u,v)=T(x,y)$, sehingga $u=2x+1$ dan $v=y-3$. Maka $x=(u-1)/2$ dan $y=v+3$, jadi $T^{-1}(u,v)=((u-1)/2,v+3)$. Pemeriksaan memberi $T^{-1}(T(x,y))=((2x+1-1)/2,y-3+3)=(x,y)$ dan $T(T^{-1}(u,v))=(u,v)$. Jadi inversnya benar.</li>
<li><strong>Latihan 1:</strong> Tentukan invers transformasi $R(x,y)=(x-5,3y)$ dan periksa satu komposisi.</li>
<li><strong>Latihan 2:</strong> Apakah $Q(x,y)=(x^2,y)$ memiliki invers sebagai fungsi dari seluruh bidang ke seluruh bidang? Jelaskan dengan mempertimbangkan titik-titik yang berbeda.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Fokus subbab ini adalah invers transformasi bijektif pada bidang. Transformasi yang hanya memiliki invers pada sebagian domain memerlukan pembatasan domain dan tidak menjadi pokok pembahasan di sini. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Definisi invers menggunakan identitas yang dibahas pada Subbab A. Cara menyelesaikan koordinat pada contoh ini juga menjadi landasan untuk menentukan invers translasi secara khusus.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah membalik tanda atau membagi koordinat tanpa menurunkan aturan dari persamaan transformasi. Kesalahan lain ialah memeriksa hanya satu komposisi atau menguji satu titik saja, padahal syarat invers berlaku untuk semua titik pada domain.</p>

</details>

<details>
<summary><h3>C. Contoh invers translasi</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menentukan invers translasi dengan membalik vektor perpindahan dan membuktikannya melalui komposisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat menuliskan invers suatu translasi, menerapkannya pada koordinat titik, dan menghubungkan pembalikan perpindahan dengan komposisi vektor.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Translasi oleh vektor tetap memindahkan semua titik dengan perpindahan yang sama.</li>
<li>Invers translasi menggunakan vektor yang berlawanan arah.</li>
<li>Dua translasi berkomposisi menjadi translasi oleh jumlah vektornya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Translasi oleh vektor $\mathbf{v}=(a,b)$ ditulis $T_{\mathbf{v}}$ dan didefinisikan oleh $T_{\mathbf{v}}(x,y)=(x+a,y+b)$. Translasi ini merupakan transformasi bijektif pada bidang.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Invers translasi adalah $T_{\mathbf{v}}^{-1}=T_{-\mathbf{v}}$, dengan $-\mathbf{v}=(-a,-b)$. Memang, $T_{-\mathbf{v}}(T_{\mathbf{v}}(x,y))=(x+a-a,y+b-b)=(x,y)$. Secara umum, $T_{\mathbf{u}}\circ T_{\mathbf{v}}=T_{\mathbf{u}+\mathbf{v}}$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Translasi $T(x,y)=(x+6,y-4)$ memiliki vektor $(6,-4)$. Vektor lawannya adalah $(-6,4)$, sehingga $T^{-1}(x,y)=(x-6,y+4)$. Untuk $P=(2,5)$, diperoleh $T(P)=(8,1)$ lalu $T^{-1}(8,1)=(2,5)$. Jadi titik kembali ke posisi awal.</li>
<li><strong>Latihan 1:</strong> Tentukan invers translasi $U(x,y)=(x-3,y+8)$ dan hitung $U^{-1}(-1,10)$.</li>
<li><strong>Latihan 2:</strong> Translasi pertama memiliki vektor $(4,-2)$ dan translasi kedua memiliki vektor $(-7,5)$. Tentukan vektor translasi komposisinya dan invers komposisi tersebut.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas translasi pada bidang Euclid dengan koordinat Kartesius. Translasi pada ruang berdimensi lebih tinggi dapat ditulis dengan pola serupa, tetapi tidak dikembangkan di sini. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Rumus invers translasi merupakan penerapan langsung definisi invers pada Subbab B. Penjumlahan vektor perpindahan juga memberi cara ringkas untuk memeriksa komposisi translasi.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah mempertahankan tanda kedua komponen vektor saat mencari invers. Invers harus membatalkan perpindahan pada setiap komponen, sehingga tanda kedua komponen berubah.</p>

</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>

<p><strong>Catatan:</strong> Subbab ini menyajikan pemeriksaan aljabar dan numerik untuk memastikan bahwa hasil komposisi benar-benar memulihkan titik asal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat memeriksa kandidat invers dengan komposisi simbolis dan menggunakan titik uji sebagai pemeriksaan tambahan, bukan sebagai pengganti pembuktian umum.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan utama dilakukan dengan menyederhanakan $T^{-1}\circ T$ dan $T\circ T^{-1}$.</li>
<li>Contoh koordinat dapat membantu menemukan kesalahan hitung atau tanda.</li>
<li>Kesamaan hasil pada satu titik saja belum membuktikan bahwa dua transformasi saling invers.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kandidat $S$ adalah invers dari $T$ jika $S\circ T=I$ dan $T\circ S=I$ pada domain yang dimaksud. Untuk transformasi bijektif pada himpunan yang sama, syarat tersebut menyatakan bahwa setiap titik dipulihkan pada kedua arah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan rumus $T(x,y)$ ke dalam $S$ untuk memperoleh $S(T(x,y))$, lalu sederhanakan. Berikutnya, substitusikan $S(x,y)$ ke dalam $T$ untuk memperoleh $T(S(x,y))$. Keduanya harus menyederhana menjadi $(x,y)$. Sebagai pemeriksaan tambahan, pilih satu atau lebih titik dan hitung lintasan titiknya secara langsung.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Diberikan $T(x,y)=(x+2y,3y)$ dan kandidat $S(u,v)=(u-2v/3,v/3)$. Komposisi pertama adalah $S(T(x,y))=S(x+2y,3y)=(x+2y-2(3y)/3,3y/3)=(x,y)$. Komposisi kedua adalah $T(S(u,v))=T(u-2v/3,v/3)=((u-2v/3)+2v/3,3v/3)=(u,v)$. Kedua komposisi merupakan identitas, sehingga $S=T^{-1}$.</li>
<li><strong>Latihan 1:</strong> Uji apakah $S(x,y)=(x+1,y-2)$ merupakan invers dari $T(x,y)=(x-1,y+2)$ dengan menghitung kedua komposisi.</li>
<li><strong>Latihan 2:</strong> Seseorang menyatakan bahwa invers $T(x,y)=(x+3,2y)$ adalah $S(x,y)=(x-3,y/2)$. Periksa pernyataan itu melalui kedua komposisi.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan dalam subbab ini menggunakan rumus eksplisit untuk transformasi bidang. Verifikasi numerik pada sejumlah titik saja tidak diperlakukan sebagai bukti kesetaraan fungsi untuk seluruh bidang. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Subbab ini mengoperasionalkan persamaan definisi invers dari Subbab B dan memeriksa contoh translasi dari Subbab C. Prosedurnya juga dapat digunakan untuk transformasi koordinat lain selama domain dan kodomainnya dinyatakan dengan jelas.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah memeriksa hanya $S\circ T$ lalu langsung menyimpulkan bahwa kandidat benar tanpa memastikan syarat bijektivitas atau memeriksa arah komposisi yang lain. Kesalahan hitung pecahan juga dapat tersamarkan bila hanya satu titik uji digunakan.</p>

</details>

<details>
<summary><h3>E. Menuliskan hasil</h3></summary>

<p><strong>Catatan:</strong> Subbab ini merangkum cara menyajikan transformasi, invers, komposisi, dan pemeriksaan secara terstruktur agar hasil dapat ditafsirkan tanpa ambiguitas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta dapat menulis jawaban transformasi dan invers dengan notasi yang konsisten, mencantumkan domain yang relevan, serta menyertakan bukti pemeriksaan yang memadai.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan transformasi dan invers sebagai aturan koordinat atau notasi vektor yang jelas.</li>
<li>Bedakan komposisi fungsi dari operasi pada koordinat.</li>
<li>Sertakan pemeriksaan komposisi agar klaim invers dapat diverifikasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Notasi $T^{-1}$ menyatakan fungsi invers dari $T$, sedangkan $T\circ S$ berarti menerapkan $S$ terlebih dahulu, kemudian $T$. Untuk translasi, bentuk $T_{\mathbf{v}}$ menandai vektor perpindahan, sedangkan $T_{-\mathbf{v}}$ menandai translasi yang membatalkannya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun hasil dalam urutan berikut: tulis aturan $T$, tentukan aturan kandidat $T^{-1}$, nyatakan alasan kandidat diperoleh, lalu verifikasi bahwa $T^{-1}\circ T=I$ dan $T\circ T^{-1}=I$. Untuk soal titik tertentu, tampilkan pula koordinat sebelum transformasi, sesudah transformasi, dan sesudah invers.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan $T_{\mathbf{v}}(x,y)=(x-5,y+2)$ dengan $\mathbf{v}=(-5,2)$. Maka $T_{\mathbf{v}}^{-1}=T_{-\mathbf{v}}$, sehingga $T_{\mathbf{v}}^{-1}(x,y)=(x+5,y-2)$. Untuk $P=(1,4)$, lintasannya ialah $(1,4)\mapsto(-4,6)\mapsto(1,4)$. Secara umum, $T_{\mathbf{v}}^{-1}(T_{\mathbf{v}}(x,y))=(x-5+5,y+2-2)=(x,y)$ dan $T_{\mathbf{v}}(T_{\mathbf{v}}^{-1}(x,y))=(x+5-5,y-2+2)=(x,y)$.</li>
<li><strong>Latihan 1:</strong> Tuliskan jawaban lengkap untuk invers $T(x,y)=(x+9,y-1)$, termasuk satu pemeriksaan komposisi.</li>
<li><strong>Latihan 2:</strong> Buat format jawaban singkat untuk menunjukkan bahwa sebuah kandidat $S$ merupakan invers dari $T$, lalu terapkan format itu pada $T(x,y)=(x-2,y+7)$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada notasi dan penyajian hasil transformasi bidang, bukan pada teori umum penulisan bukti atau klasifikasi grup transformasi. (Rujukan utama: Martin (1982); Fitch (2022, LibreTexts 4.1)).</p>

<h4>Keterkaitan</h4>
<p>Penyajian yang runtut menggabungkan definisi identitas, syarat invers, rumus invers translasi, dan metode pemeriksaan dari seluruh bab. Notasi komposisi ini juga menjadi dasar untuk membahas hubungan antartransformasi lebih lanjut.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menuliskan hasil akhir tanpa menyebut aturan transformasi yang digunakan, atau menulis urutan komposisi yang tidak sesuai dengan urutan penerapan. Periksa bahwa pembaca dapat mengikuti setiap perpindahan dari titik asal hingga kembali ke titik tersebut.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Grup simetri bangun datar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas simetri sebagai transformasi bidang yang mempertahankan suatu bangun, lalu memodelkannya dengan operasi komposisi dan tabel grup. Fokusnya adalah bangun datar berhingga, terutama persegi; pembahasan tidak mencakup klasifikasi lengkap semua grup simetri atau pola wallpaper.</p>

<details>
<summary><h3>A. Himpunan simetri bangun</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan bangun sebagai himpunan titik dan simetri sebagai transformasi yang mempertahankan himpunan tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan transformasi bidang mana yang merupakan simetri suatu bangun dan menuliskan himpunan simetrinya dengan notasi yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bangun datar dipandang sebagai himpunan titik $X\subseteq\mathbb{R}^2$.</li>
<li>Isometri mempertahankan jarak dan dapat berupa translasi, rotasi, refleksi, atau refleksi geser.</li>
<li>Simetri bangun adalah isometri yang memetakan seluruh bangun tepat ke dirinya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk bangun $X$, himpunan simetrinya adalah $\operatorname{Sym}(X)=\{f\mid f\text{ isometri bidang dan }f(X)=X\}$. Kesamaan $f(X)=X$ berarti setiap titik bangun dipetakan ke titik bangun dan seluruh bangun tercakup. Simetri tidak harus mempertahankan setiap titik secara individual. Simetri identitas, yang ditulis $e(x)=x$, selalu termasuk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji transformasi $f$, periksa bahwa $f$ merupakan isometri, lalu periksa kesamaan $f(X)=X$. Pada bangun berhingga yang ditentukan oleh titik sudut, cukup uji bahwa transformasi memetakan himpunan titik sudut ke himpunan titik sudut dan mempertahankan sisi serta bagian dalam bangun. Kesamaan ukuran atau bentuk saja tidak cukup: hasilnya harus berimpit dengan bangun semula.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk ruas dengan titik ujung $A=(0,0)$ dan $B=(2,0)$, refleksi terhadap sumbu $y$ mengirim $A$ ke $(0,0)$ dan $B$ ke $(-2,0)$. Citra ruasnya bukan ruas semula, sehingga refleksi tersebut bukan simetri ruas itu.</li>
<li><strong>Latihan 1:</strong> Tentukan apakah refleksi terhadap garis $y=x$ mempertahankan persegi dengan titik sudut $(1,1),(-1,1),(-1,-1),(1,-1)$.</li>
<li><strong>Latihan 2:</strong> Tentukan semua simetri persegi panjang dengan panjang dan lebar berbeda, lalu jelaskan mengapa rotasi seperempat putaran bukan salah satunya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Simetri yang dibahas di bab ini adalah isometri bidang. Pemetaan konformal dan transformasi afin umum tidak dimasukkan sebagai simetri, kecuali jika sekaligus merupakan isometri dan mempertahankan bangun. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Definisi ini menjadi dasar untuk memeriksa bahwa komposisi simetri tetap merupakan simetri pada Subbab B. Pengertian isometri selaras dengan pembahasan geometri transformasi pada Martin (1982) dan LibreTexts, bagian 7.4 tentang isometri.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap transformasi yang menghasilkan bangun kongruen sebagai simetri bangun asal. Simetri mensyaratkan citra tepat sama dengan bangun asal, bukan hanya kongruen dengannya.</p>
</details>

<details>
<summary><h3>B. Operasi komposisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan komposisi transformasi sebagai operasi grup pada himpunan simetri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung komposisi dua simetri, mengenali identitas dan invers, serta menggunakan urutan komposisi secara tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi dua simetri bangun kembali menghasilkan simetri bangun yang sama.</li>
<li>Komposisi bersifat asosiatif, tetapi umumnya tidak komutatif.</li>
<li>Setiap simetri memiliki invers yang juga merupakan simetri.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk transformasi $f$ dan $g$, komposisi $f\circ g$ berarti kerjakan $g$ terlebih dahulu, kemudian $f$: $(f\circ g)(x)=f(g(x))$. Pada $\operatorname{Sym}(X)$, operasi grup adalah komposisi fungsi. Identitasnya $e$, dan invers $f^{-1}$ memenuhi $f\circ f^{-1}=f^{-1}\circ f=e$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $f(X)=X$ dan $g(X)=X$, maka $(f\circ g)(X)=f(g(X))=f(X)=X$. Karena komposisi isometri tetap isometri, $f\circ g$ termasuk $\operatorname{Sym}(X)$. Untuk menghitung hasilnya pada titik, terapkan transformasi paling kanan terlebih dahulu. Untuk rotasi berpusat sama, sudut dijumlahkan modulo $360^\circ$; untuk refleksi, gunakan aturan koordinat atau pantulkan titik secara berurutan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pada persegi berpusat di asal, misalkan $r(x,y)=(-y,x)$ adalah rotasi $90^\circ$ berlawanan arah jarum jam, dan $s(x,y)=(x,-y)$ refleksi terhadap sumbu $x$. Maka $(r\circ s)(x,y)=r(x,-y)=(y,x)$, yaitu refleksi terhadap garis $y=x$.</li>
<li><strong>Latihan 1:</strong> Dengan $r$ dan $s$ pada contoh, hitung $(s\circ r)(x,y)$ dan bandingkan dengan $(r\circ s)(x,y)$.</li>
<li><strong>Latihan 2:</strong> Untuk rotasi $r$ sebesar $90^\circ$, tentukan $r^{-1}$ dan verifikasi kedua komposisi dengan invers menghasilkan $e$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Komposisi hanya dipakai untuk transformasi yang telah didefinisikan pada bidang dan dapat disusun. Notasi pada bab ini tidak mengubah konvensi bahwa transformasi di sebelah kanan dikerjakan lebih dahulu. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Operasi komposisi mengubah himpunan simetri menjadi grup, sebagaimana pengantar grup dihedral dalam LibreTexts, bagian 3.3. Komposisi juga menjadi aturan pengisian tabel pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Membaca $f\circ g$ sebagai “kerjakan $f$ dahulu”. Kesalahan ini membalik hasil pada banyak pasangan transformasi, terutama saat komposisi tidak komutatif.</p>
</details>

<details>
<summary><h3>C. Banyak anggota grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung banyak simetri melalui transformasi yang berbeda, bukan melalui banyak cara menggambarkan transformasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan orde grup simetri suatu bangun dari daftar transformasinya dan menghubungkannya dengan jenis grup yang relevan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Orde grup adalah banyak elemen berbeda di dalam grup.</li>
<li>Elemen perlu dibedakan sebagai pemetaan, bukan berdasarkan nama atau cara penulisannya.</li>
<li>Bangun berhingga tertentu memiliki grup simetri berhingga; bangun tak terbatas dapat memiliki tak terhingga banyak simetri.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Orde grup $G$ ditulis $|G|$. Untuk bangun $X$, orde grup simetrinya adalah $|\operatorname{Sym}(X)|$ jika himpunan tersebut berhingga. Grup dihedral $D_n$ dalam konvensi bab ini adalah grup simetri poligon beraturan bersisi $n$ dan memiliki $2n$ elemen: $n$ rotasi dan $n$ refleksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftarkan transformasi yang mempertahankan bangun, hapus pengulangan sebagai pemetaan, lalu hitung elemen yang tersisa. Untuk poligon beraturan dengan $n\geq 3$, rotasinya adalah $0, 360^\circ/n,\ldots,(n-1)360^\circ/n$ dan terdapat $n$ sumbu refleksi. Jadi $|D_n|=n+n=2n$. Rumus ini tidak langsung berlaku untuk bangun yang bukan poligon beraturan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Segitiga sama sisi memiliki $3$ rotasi dan $3$ refleksi, sehingga orde grup simetrinya $3+3=6$.</li>
<li><strong>Latihan 1:</strong> Gunakan rumus grup dihedral untuk menghitung orde grup simetri segi lima beraturan.</li>
<li><strong>Latihan 2:</strong> Tentukan orde grup simetri persegi panjang yang bukan persegi dengan mengidentifikasi transformasi yang mempertahankannya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Rumus $2n$ berlaku bagi grup simetri poligon beraturan, bukan bagi sembarang bangun yang memiliki $n$ sisi. Kasus persegi dibahas terpisah pada Subbab D. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Penghitungan ini memeriksa jumlah baris dan kolom tabel komposisi pada Subbab E. Notasi dan hitungan grup dihedral mengikuti pengantar LibreTexts, bagian 3.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung transformasi identitas sebagai sesuatu di luar rotasi, padahal identitas adalah rotasi sebesar $0^\circ$. Kesalahan lain adalah menghitung satu refleksi dua kali karena garisnya diberi nama berbeda.</p>
</details>

<details>
<summary><h3>D. Contoh persegi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan model koordinat dan seluruh elemen grup simetri persegi untuk dipakai pada tabel komposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan delapan simetri persegi sebagai pemetaan, menentukan hubungan dasarnya, dan memeriksa banyak elemennya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persegi dipusatkan di asal dengan titik sudut $(1,1),(-1,1),(-1,-1),(1,-1)$.</li>
<li>Simetrinya terdiri atas empat rotasi dan empat refleksi.</li>
<li>Perkalian simetri dapat dihitung melalui rumus koordinat tiap pemetaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tulis $r(x,y)=(-y,x)$ untuk rotasi $90^\circ$ berlawanan arah jarum jam, dan $s(x,y)=(x,-y)$ untuk refleksi terhadap sumbu $x$. Elemen grupnya adalah $e,r,r^2,r^3,s,rs,r^2s,r^3s$, dengan komposisi dari kanan ke kiri. Empat elemen terakhir merupakan refleksi. Misalnya $rs=r\circ s$ memetakan $(x,y)$ ke $(y,x)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rotasi memenuhi $r^4=e$, refleksi memenuhi $s^2=e$, dan $sr=r^{-1}s=r^3s$. Relasi ini merangkum bahwa empat rotasi menghasilkan $e,r,r^2,r^3$, sedangkan komposisi refleksi dengan rotasi menghasilkan empat refleksi berbeda. Karena itu grup persegi memiliki $4+4=8$ elemen dan merupakan grup dihedral $D_4$ dengan konvensi $|D_n|=2n$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> $r^2(x,y)=r(-y,x)=(-x,-y)$, sehingga $r^2$ adalah rotasi $180^\circ$. Selanjutnya $r^4(x,y)=(x,y)$, maka $r^4=e$.</li>
<li><strong>Latihan 1:</strong> Terapkan $s$ dua kali pada $(x,y)$ dan verifikasi $s^2=e$.</li>
<li><strong>Latihan 2:</strong> Hitung citra $(x,y)$ oleh $r^2s$ dan identifikasi garis refleksinya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Model ini menggunakan persegi berpusat di asal dan sisi sejajar sumbu koordinat. Pemindahan atau pemutaran letak persegi mengubah rumus koordinat, tetapi tidak mengubah struktur grup simetrinya. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Daftar elemen dan relasi pada subbab ini menyediakan aturan untuk mengisi tabel komposisi. Kajian transformasi dan simetri ini merupakan penerapan langsung konsep isometri serta grup dihedral.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $rs$ sama dengan $sr$. Dengan konvensi komposisi yang digunakan, $rs$ memetakan $(x,y)$ ke $(y,x)$, sedangkan $sr$ memetakan $(x,y)$ ke $(-y,-x)$; keduanya berbeda.</p>
</details>

<details>
<summary><h3>E. Latihan menyusun tabel komposisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pengisian tabel Cayley untuk grup simetri persegi dengan urutan komposisi yang dinyatakan secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tabel komposisi secara sistematis, menggunakan relasi grup untuk memeriksa hasil, dan membaca invers dari tabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Baris tabel menyatakan transformasi di sebelah kiri dan kolom menyatakan transformasi di sebelah kanan.</li>
<li>Entri pada baris $a$ dan kolom $b$ adalah $a\circ b$.</li>
<li>Setiap baris dan kolom memuat masing-masing elemen grup tepat satu kali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel komposisi, atau tabel Cayley, mencatat hasil operasi untuk setiap pasangan elemen. Gunakan urutan $e,r,r^2,r^3,s,rs,r^2s,r^3s$. Dengan konvensi ini, entri baris $a$, kolom $b$ adalah $ab=a\circ b$, sehingga $b$ dikerjakan terlebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengisi tabel, gunakan $r^4=e$, $s^2=e$, dan $sr=r^{-1}s$. Produk dua rotasi dihitung dengan menjumlahkan pangkat modulo $4$: $r^i r^j=r^{i+j\pmod 4}$. Untuk produk yang melibatkan refleksi, sederhanakan dengan relasi $sr=r^{-1}s$ hingga hasilnya berbentuk $r^k$ atau $r^ks$. Periksa bahwa baris dan kolom memuat semua delapan elemen satu kali; pada baris atau kolom identitas, hasil harus menyalin label lainnya. Invers $a^{-1}$ dikenali dari entri yang menghasilkan $e$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Entri baris $r$, kolom $s$ adalah $rs$, yaitu refleksi terhadap garis $y=x$. Entri baris $s$, kolom $r$ adalah $sr=r^{-1}s=r^3s$. Keduanya berbeda, jadi tabel menunjukkan bahwa komposisi tidak komutatif.</li>
<li><strong>Latihan 1:</strong> Isi tabel komposisi lengkap berukuran $8\times8$ dengan urutan elemen yang ditetapkan. Tunjukkan relasi yang dipakai pada setiap entri.</li>
<li><strong>Latihan 2:</strong> Dari tabel yang telah dibuat, tentukan invers setiap elemen dan periksa apakah setiap refleksi merupakan invers dirinya sendiri.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Latihan berfokus pada grup persegi $D_4$. Tabel grup lain tidak diminta, dan tabel tidak menggantikan pembuktian bahwa transformasi yang dicantumkan benar-benar mempertahankan persegi. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Tabel menyatukan definisi simetri, komposisi, orde grup, dan daftar elemen persegi dari subbab sebelumnya. Metode ini membantu memeriksa sifat operasi secara konkret tanpa mengubah komposisi fungsi menjadi operasi komutatif.</p>
<h4>Kesalahan umum</h4>
<p>Mengisi entri $ab$ sebagai $b\circ a$, atau memakai relasi $sr=rs$ yang salah. Tetapkan konvensi baris dan kolom sebelum menghitung, lalu uji entri dengan menerapkan transformasi pada titik atau dengan memakai relasi grup.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Grup simetri segitiga sama sisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun grup simetri segitiga sama sisi dari isometri yang mempertahankan segitiga, lalu menyatakan operasi komposisinya, menyusun tabel Cayley, dan memeriksa aksioma grup. Fokusnya terbatas pada simetri segitiga di bidang; transformasi yang tidak mempertahankan segitiga tidak termasuk dalam grup ini.</p>

<details>
<summary><h3>A. Tiga lipatan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengidentifikasi tiga pencerminan yang mempertahankan segitiga sama sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan sumbu-sumbu simetri segitiga sama sisi dan menyatakan pencerminan terhadap setiap sumbu sebagai transformasi pada himpunan titik sudut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap sumbu simetri melalui satu titik sudut dan titik tengah sisi di hadapannya.</li>
<li>Pencerminan mempertahankan jarak dan memetakan segitiga ke dirinya sendiri.</li>
<li>Ketiga pencerminan menukar sepasang titik sudut dan membiarkan titik sudut ketiga tetap.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan segitiga sama sisi memiliki titik sudut $1,2,3$. Tuliskan $s_1$ untuk pencerminan pada sumbu yang melalui titik sudut $1$, dan definisikan $s_2,s_3$ dengan cara serupa. Sebagai permutasi titik sudut, $s_1=(23)$, $s_2=(13)$, dan $s_3=(12)$. Notasi $(23)$ berarti menukar $2$ dengan $3$ dan membiarkan $1$ tetap. Pencerminan sebagai transformasi bidang memiliki sumbu berupa garis, sedangkan permutasi tersebut mencatat aksinya pada titik sudut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan pencerminan yang sesuai, identifikasi titik sudut yang tetap. Jika titik tetapnya $i$, sumbu pencerminan adalah garis melalui $i$ dan titik tengah sisi yang berhadapan dengannya. Pada notasi siklus, tukar dua label lainnya. Setiap pencerminan memenuhi $s_i^2=e$, dengan $e$ transformasi identitas, sebab pencerminan yang sama dilakukan dua kali mengembalikan setiap titik ke posisi semula.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pencerminan $s_1=(23)$ memberi $1\mapsto1$, $2\mapsto3$, dan $3\mapsto2$. Karena menerapkannya kembali menukar $2$ dan $3$ sekali lagi, $s_1^2=e$.</li>
<li><strong>Latihan 1:</strong> Tuliskan citra setiap titik sudut oleh $s_2=(13)$ dan tentukan titik yang tetap.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa pencerminan pada garis yang tidak melalui titik sudut dan titik tengah sisi yang berhadapan tidak mempertahankan segitiga sama sisi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengklasifikasikan seluruh garis pencerminan bidang atau membahas pencerminan yang mengirim segitiga ke posisi lain. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Ketiga pencerminan menjadi tiga unsur refleksi dalam grup beranggota enam. Komposisinya dengan rotasi dibahas pada subbab B dan dicatat dalam tabel pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan tiga sumbu pencerminan dengan tiga sisi segitiga. Sumbu merupakan garis melalui titik sudut dan titik tengah sisi di hadapannya. Jangan pula menganggap pencerminan sebagai rotasi: pencerminan membalik orientasi.</p>
</details>

<details>
<summary><h3>B. Tiga putaran</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menentukan rotasi yang mempertahankan segitiga dan relasi komposisinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali identitas dan dua rotasi taktrivial segitiga sama sisi, serta menghitung hasil komposisinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rotasi berpusat di pusat segitiga mempertahankan segitiga jika sudutnya kelipatan $120^\circ$.</li>
<li>Rotasi identitas bersudut $0^\circ$; dua lainnya bersudut $120^\circ$ dan $240^\circ$.</li>
<li>Komposisi rotasi menjumlahkan sudut modulo $360^\circ$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $r$ adalah rotasi berlawanan arah jarum jam sebesar $120^\circ$ terhadap pusat segitiga. Maka $r^2$ adalah rotasi sebesar $240^\circ$, dan $r^3=e$. Ketiga rotasi adalah $e,r,r^2$. Pada titik sudut, ambil orientasi label sehingga $r=(123)$, yakni $1\mapsto2$, $2\mapsto3$, dan $3\mapsto1$. Dengan demikian $r^2=(132)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk komposisi rotasi, gunakan $r^a\circ r^b=r^{a+b}$ dengan pangkat dihitung modulo $3$. Jadi $r^2\circ r=r^3=e$ dan $r\circ r=e$ tidak berlaku, melainkan $r\circ r=r^2$. Komposisi dibaca dari kanan ke kiri: pada $g\circ h$, terapkan $h$ lebih dahulu, lalu $g$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> $r^2\circ r=r^3=e$. Sudut totalnya $240^\circ+120^\circ=360^\circ$, sehingga setiap titik kembali ke posisi awal.</li>
<li><strong>Latihan 1:</strong> Tentukan citra $1,2,3$ oleh $r^2$ menggunakan $r=(123)$.</li>
<li><strong>Latihan 2:</strong> Hitung $r\circ r^2$ dan nyatakan hasilnya sebagai salah satu dari $e,r,r^2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Rotasi yang dibahas hanya rotasi yang memetakan segitiga ke dirinya sendiri. Rotasi dengan pusat atau sudut lain tetap merupakan isometri bidang, tetapi umumnya bukan simetri segitiga tersebut. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Rotasi membentuk subgrup siklik berorde tiga, $\{e,r,r^2\}$. Bersama tiga pencerminan pada subbab A, rotasi ini menghasilkan seluruh simetri yang dicatat pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghitung rotasi $360^\circ$ sebagai unsur baru: rotasi itu sama dengan $e$. Jangan pula mengacaukan $r^2$, yaitu rotasi $240^\circ$, dengan pencerminan.</p>
</details>

<details>
<summary><h3>C. Enam anggota grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyatukan rotasi dan pencerminan sebagai tepat enam simetri segitiga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan semua simetri sebagai permutasi titik sudut dan memahami representasinya sebagai grup dihedral segitiga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Suatu simetri harus mengirim titik sudut ke titik sudut dan mempertahankan jarak.</li>
<li>Enam simetri terdiri atas tiga rotasi dan tiga pencerminan.</li>
<li>Komposisi dua simetri tetap merupakan simetri segitiga.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan simetri segitiga ditulis $D_3=\{e,r,r^2,s_1,s_2,s_3\}$. Dengan pilihan $r=(123)$ dan $s_1=(23)$, unsur-unsurnya dapat ditulis sebagai $e$, $(123)$, $(132)$, $(23)$, $(13)$, dan $(12)$. Semua enam permutasi titik sudut tersebut berbeda. Notasi $D_3$ menyatakan grup dihedral segitiga, yang juga sering dinyatakan sebagai grup simetri segitiga sama sisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap simetri ditentukan oleh citra satu titik sudut dan citra salah satu titik sudut lain yang berdekatan. Ada $3$ pilihan untuk citra titik pertama dan $2$ pilihan untuk citra titik kedua; citra titik ketiga lalu ditentukan oleh jarak dan bentuk segitiga. Maka paling banyak ada $3\cdot2=6$ simetri. Enam transformasi yang telah didaftarkan memang berbeda dan mempertahankan segitiga, sehingga jumlahnya tepat enam. Relasi pentingnya adalah $r^3=e$, $s_1^2=e$, dan $s_1\circ r\circ s_1=r^{-1}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $s_1=(23)$, komposisi $s_1\circ r$ adalah $(23)\circ(123)=(13)=s_2$. Karena komposisi merupakan permutasi yang mempertahankan segitiga, hasilnya termasuk dalam $D_3$.</li>
<li><strong>Latihan 1:</strong> Tulis keenam anggota $D_3$ dalam notasi siklus, dengan konvensi $r=(123)$.</li>
<li><strong>Latihan 2:</strong> Gunakan citra titik sudut untuk menjelaskan mengapa simetri yang mempertahankan orientasi adalah $e,r,r^2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Penamaan $D_3$ di sini merujuk pada grup simetri segitiga. Bab ini tidak membahas grup dihedral untuk poligon umum, simetri ruang, atau klasifikasi grup hingga. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Representasi sebagai permutasi memudahkan penghitungan komposisi. Subbab D menyusun hasil tersebut dalam tabel, dan subbab E menggunakan tabel serta sifat transformasi untuk memeriksa aksioma grup.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghitung enam permutasi sebagai enam transformasi yang berbeda tanpa memastikan bahwa tiap transformasi mempertahankan bentuk segitiga. Dalam kasus segitiga sama sisi, keenam permutasi titik sudut memang terwujud sebagai isometri, tetapi hal itu tidak otomatis benar untuk bangun sembarang.</p>
</details>

<details>
<summary><h3>D. Menyusun tabel</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan seluruh hasil komposisi dalam tabel Cayley dengan konvensi yang dinyatakan secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca dan membangun tabel komposisi untuk keenam simetri, termasuk membedakan urutan komposisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Baris menyatakan transformasi di sebelah kiri tanda komposisi dan kolom menyatakan transformasi di sebelah kanan.</li>
<li>Entri tabel pada baris $g$ dan kolom $h$ adalah $g\circ h$.</li>
<li>Komposisi umumnya tidak komutatif, sehingga tabel tidak harus simetris terhadap diagonal utama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan urutan unsur $e,r,r^2,s_1,s_2,s_3$, dengan $r=(123)$, $s_1=(23)$, $s_2=(13)$, dan $s_3=(12)$. Tabel berikut memakai komposisi dari kanan ke kiri: entri baris $g$, kolom $h$ berarti terapkan $h$ dahulu, lalu $g$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung entri, ikuti citra tiap titik sudut secara berurutan dan cocokkan permutasi hasil dengan salah satu dari enam unsur. Sebagai contoh, $r\circ s_1=(123)\circ(23)=(12)=s_3$, sedangkan $s_1\circ r=(23)\circ(123)=(13)=s_2$. Perbedaan kedua hasil menunjukkan bahwa urutan komposisi penting.</p>
<table>
<thead><tr><th>$\circ$</th><th>$e$</th><th>$r$</th><th>$r^2$</th><th>$s_1$</th><th>$s_2$</th><th>$s_3$</th></tr></thead>
<tbody>
<tr><th>$e$</th><td>$e$</td><td>$r$</td><td>$r^2$</td><td>$s_1$</td><td>$s_2$</td><td>$s_3$</td></tr>
<tr><th>$r$</th><td>$r$</td><td>$r^2$</td><td>$e$</td><td>$s_3$</td><td>$s_1$</td><td>$s_2$</td></tr>
<tr><th>$r^2$</th><td>$r^2$</td><td>$e$</td><td>$r$</td><td>$s_2$</td><td>$s_3$</td><td>$s_1$</td></tr>
<tr><th>$s_1$</th><td>$s_1$</td><td>$s_2$</td><td>$s_3$</td><td>$e$</td><td>$r$</td><td>$r^2$</td></tr>
<tr><th>$s_2$</th><td>$s_2$</td><td>$s_3$</td><td>$s_1$</td><td>$r^2$</td><td>$e$</td><td>$r$</td></tr>
<tr><th>$s_3$</th><td>$s_3$</td><td>$s_1$</td><td>$s_2$</td><td>$r$</td><td>$r^2$</td><td>$e$</td></tr>
</tbody>
</table>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pada baris $s_1$ dan kolom $r$, tabel memberi $s_1\circ r=s_2$. Dalam notasi permutasi, $(23)\circ(123)=(13)$.</li>
<li><strong>Latihan 1:</strong> Baca tabel untuk menentukan $r^2\circ s_2$, lalu verifikasi hasilnya dengan permutasi titik sudut.</li>
<li><strong>Latihan 2:</strong> Bandingkan $r\circ s_1$ dengan $s_1\circ r$. Jelaskan ketidaksamaannya dengan menghitung citra titik $1$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Tabel mencatat operasi pada simetri segitiga saja. Tabel ini tidak menyatakan operasi penjumlahan sudut atau komposisi isometri sembarang di bidang. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Setiap entri adalah satu dari enam unsur yang telah ditentukan pada subbab C. Tabel memberi pemeriksaan langsung untuk identitas, invers, dan ketertutupan, sementara asosiativitas akan dibenarkan melalui komposisi transformasi.</p>
<h4>Kesalahan umum</h4>
<p>Jangan membaca entri sebagai $h\circ g$; konvensi tabel adalah baris $g$, kolom $h$, dengan hasil $g\circ h$. Jangan menyimpulkan komutativitas hanya karena setiap baris dan kolom memuat unsur yang sama.</p>
</details>

<details>
<summary><h3>E. Memeriksa sifat grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan bahwa enam simetri dengan komposisi membentuk grup dan menunjukkan sifat penting yang bukan aksioma grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa ketertutupan, asosiativitas, identitas, dan invers untuk $D_3$, serta membedakan sifat grup dari sifat komutatif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi dua simetri tetap merupakan simetri segitiga.</li>
<li>Komposisi transformasi asosiatif karena kesamaan fungsi pada setiap titik.</li>
<li>Identitas adalah $e$ dan setiap unsur memiliki invers di dalam himpunan.</li>
<li>Grup ini tidak komutatif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Grup adalah himpunan tak kosong dengan operasi biner yang memenuhi ketertutupan, asosiativitas, keberadaan identitas, dan keberadaan invers bagi setiap unsur. Untuk operasi $\circ$, asosiativitas berarti $(g\circ h)\circ k=g\circ(h\circ k)$. Komutativitas, yaitu $g\circ h=h\circ g$, bukan syarat grup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ketertutupan berlaku karena komposisi dua isometri yang masing-masing mempertahankan segitiga juga mempertahankannya; tabel subbab D memperlihatkan hasilnya selalu salah satu dari enam unsur. Asosiativitas diwarisi dari komposisi fungsi: untuk setiap titik $x$, kedua ruas $(g\circ h)\circ k$ dan $g\circ(h\circ k)$ memberi $g(h(k(x)))$. Identitas $e$ memenuhi $e\circ g=g\circ e=g$. Invers rotasi adalah $r^{-1}=r^2$ dan $(r^2)^{-1}=r$; setiap pencerminan memenuhi $s_i^{-1}=s_i$ karena $s_i^2=e$. Invers identitas adalah dirinya sendiri. Jadi semua aksioma grup terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Dari tabel, $r\circ s_1=s_3$, sedangkan $s_1\circ r=s_2$. Karena $s_2\ne s_3$, grup ini tidak komutatif.</li>
<li><strong>Latihan 1:</strong> Tentukan invers setiap unsur $D_3$ dan verifikasi hasilnya menggunakan tabel.</li>
<li><strong>Latihan 2:</strong> Periksa asosiativitas untuk satu pilihan konkret, misalnya $g=s_1$, $h=r$, dan $k=s_2$, dengan tabel. Jelaskan mengapa pemeriksaan satu kasus saja bukan bukti umum asosiativitas.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pembuktian memakai fakta dasar bahwa simetri adalah transformasi yang dapat dikomposisikan dan bahwa komposisi fungsi asosiatif. Bab ini tidak menguraikan aksioma grup abstrak lebih jauh atau membuktikan klasifikasi grup dihedral. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Keempat sifat grup dirangkum oleh himpunan dan tabel pada subbab C dan D. Relasi $s_1\circ r\ne r\circ s_1$ juga menghubungkan struktur grup dengan urutan penerapan transformasi.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap asosiativitas sama dengan komutativitas. Tanda kurung boleh diubah dalam komposisi berurutan, tetapi urutan transformasi tidak boleh ditukar. Jangan pula menganggap tabel yang tertutup saja sudah cukup untuk membuktikan semua aksioma grup.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Grup simetri persegi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas isometri yang memetakan persegi ke dirinya sendiri, komposisinya, dan cara menyatakan hasil komposisi. Fokus dibatasi pada grup dihedral persegi, bukan klasifikasi simetri bangun umum atau pola bidang.</p>

<details>
<summary><h3>A. Empat lipatan</h3></summary>
<p><strong>Catatan:</strong> Empat refleksi persegi ditentukan oleh dua diagonal dan dua garis yang menghubungkan titik tengah sisi-sisi berhadapan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi empat sumbu refleksi persegi dan menyatakan refleksi terhadap tiap sumbu sebagai transformasi bidang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua sumbu melalui titik tengah sisi berhadapan.</li>
<li>Dua sumbu melalui pasangan titik sudut berhadapan.</li>
<li>Refleksi mempertahankan jarak dan memetakan persegi ke dirinya sendiri.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambil persegi berpusat di titik asal dengan titik sudut $(1,1),(-1,1),(-1,-1),(1,-1)$. Refleksi pada sumbu horizontal, vertikal, dan dua diagonal berturut-turut dinotasikan $h,v,d_+,d_-$. Dalam koordinat, $h(x,y)=(x,-y)$, $v(x,y)=(-x,y)$, $d_+(x,y)=(y,x)$, dan $d_-(x,y)=(-y,-x)$. Keempat peta itu adalah refleksi, bukan empat lipatan fisik yang harus dilakukan berurutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa suatu refleksi, terapkan rumus koordinat pada keempat titik sudut. Hasilnya harus kembali berupa himpunan titik sudut persegi. Setiap refleksi memenuhi $f\circ f=e$, dengan $e(x,y)=(x,y)$; refleksi tidak mempertahankan orientasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Refleksi pada diagonal $y=x$ mengirim $(1,-1)$ ke $(-1,1)$, sebab $d_+(1,-1)=(-1,1)$. Kedua titik itu merupakan titik sudut persegi.</li>
<li><strong>Latihan 1:</strong> Tentukan bayangan keempat titik sudut oleh $v$ dan verifikasi bahwa hasilnya membentuk persegi yang sama.</li>
<li><strong>Latihan 2:</strong> Tentukan bayangan titik $(2,1)$ oleh $d_-$ dan hitung jaraknya dari titik asal sebelum dan sesudah refleksi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Refleksi yang dibahas hanya refleksi yang mempertahankan persegi berpusat di titik asal dengan orientasi sumbu koordinat yang ditetapkan. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Keempat refleksi ini, bersama empat rotasi, membentuk delapan simetri yang akan diberi struktur grup pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan sumbu diagonal $y=x$ dengan $y=-x$, atau menganggap refleksi sebagai rotasi. Periksa rumus koordinat dan arah sumbu secara terpisah.</p>
</details>

<details>
<summary><h3>B. Empat putaran</h3></summary>
<p><strong>Catatan:</strong> Rotasi persegi berpusat di pusatnya dan bersudut kelipatan $90^\circ$.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dan mengenali empat rotasi yang memetakan persegi ke dirinya sendiri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rotasi identitas dan rotasi bersudut $90^\circ$, $180^\circ$, serta $270^\circ$.</li>
<li>Komposisi rotasi setara dengan penjumlahan sudut modulo $360^\circ$.</li>
<li>Rotasi mempertahankan jarak dan orientasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $r$ adalah rotasi berlawanan arah jarum jam sebesar $90^\circ$ terhadap titik asal. Notasikan identitas dengan $e$, sehingga empat rotasi ialah $e,r,r^2,r^3$, dan $r^4=e$. Secara koordinat, $r(x,y)=(-y,x)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rotasi sebesar $\theta$ ditulis $R_\theta(x,y)=(x\cos\theta-y\sin\theta,\ x\sin\theta+y\cos\theta)$. Untuk mengomposisikan dua rotasi, jumlahkan sudutnya dan reduksi modulo $360^\circ$. Misalnya, $r^2=R_{180^\circ}$ dan $r^3=R_{270^\circ}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Karena $r(1,1)=(-1,1)$, maka $r^2(1,1)=r(-1,1)=(-1,-1)$. Titik sudut berpindah dua posisi berlawanan arah jarum jam.</li>
<li><strong>Latihan 1:</strong> Hitung $r^3(1,-1)$ menggunakan rumus koordinat.</li>
<li><strong>Latihan 2:</strong> Sederhanakan $r^5$ dan $r^{10}$ menjadi salah satu dari $e,r,r^2,r^3$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Rotasi berpusat selain di pusat persegi tidak termasuk simetri persegi ini. Sudut yang bukan kelipatan $90^\circ$ juga tidak memetakan persegi ke dirinya sendiri. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Rotasi membentuk subgrup siklik yang dihasilkan oleh $r$. Refleksi dari subbab A melengkapi rotasi menjadi grup dihedral.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyertakan rotasi $360^\circ$ sebagai anggota baru: rotasi itu sama dengan $e$. Bedakan pula rotasi aktif titik dari perubahan pasif sistem koordinat.</p>
</details>

<details>
<summary><h3>C. Delapan anggota grup</h3></summary>
<p><strong>Catatan:</strong> Aljabar $D_4$ dapat dinyatakan ringkas melalui bentuk baku $r^i s^a$ dan satu rumus perkalian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan bentuk baku dan rumus perkalian untuk menyatakan serta menghitung anggota grup simetri persegi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap anggota ditulis secara tunggal sebagai $r^i s^a$, dengan $i\in\{0,1,2,3\}$ dan $a\in\{0,1\}$.</li>
<li>Perkalian ditentukan oleh rumus semi-langsung dengan reduksi modulo $4$ dan modulo $2$.</li>
<li>Grup memiliki delapan anggota, yaitu empat rotasi dan empat refleksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambil $s=h$, yaitu refleksi pada sumbu horizontal, dan $r$ sebagai rotasi berlawanan arah jarum jam sebesar $90^\circ$. Bentuk baku setiap anggota adalah $r^i s^a$, dengan $i\in\{0,1,2,3\}$ dan $a\in\{0,1\}$. Dengan demikian, $a=0$ menyatakan rotasi $r^i$, sedangkan $a=1$ menyatakan refleksi $r^i s$. Notasi produk mengikuti komposisi fungsi, sehingga faktor paling kanan diterapkan lebih dahulu. Beberapa buku memakai notasi $D_8$ untuk grup yang sama, dengan menamai ordonya, yaitu banyak anggotanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengalikan dua anggota dalam bentuk baku, gunakan rumus
$(r^i s^a)(r^j s^b)=r^{(i+(-1)^a j)\bmod 4}s^{(a+b)\bmod 2}$.
Jika $a=0$, indeks rotasi dijumlahkan; jika $a=1$, indeks rotasi faktor kedua dikurangkan. Setelah itu, reduksi indeks rotasi modulo $4$ dan indeks refleksi modulo $2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $sr$, ambil $i=0,a=1,j=1,b=0$. Rumus menghasilkan $r^{(0-1)\bmod 4}s^{(1+0)\bmod 2}=r^3s$.</li>
<li><strong>Latihan 1:</strong> Hitung $(r^2s)(rs)$ menggunakan rumus perkalian dan tulis hasilnya dalam bentuk baku.</li>
<li><strong>Latihan 2:</strong> Gunakan rumus untuk menghitung $(r^2s)^2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bab ini membahas aljabar grup simetri persegi, bukan teori grup abstrak secara umum atau grup dihedral untuk poligon lain. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Bentuk baku dan rumus perkalian menjadi dasar tabel 8x8 pada subbab D serta penyederhanaan produk pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengabaikan pengaruh $s^a$ terhadap indeks rotasi faktor kedua. Ketika $a=1$, indeks tersebut dikurangkan, bukan dijumlahkan.</p>
</details>

<details>
<summary><h3>D. Contoh tabel</h3></summary>
<p><strong>Catatan:</strong> Tabel Cayley 8x8 merangkum hasil perkalian setiap pasangan anggota $D_4$ berdasarkan bentuk baku dan rumus semi-langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca tabel perkalian $D_4$ dan mengenali sifat-sifatnya tanpa menghitung setiap sel secara terpisah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Baris menunjukkan faktor kiri dan kolom menunjukkan faktor kanan.</li>
<li>Setiap sel memuat satu dari delapan anggota grup.</li>
<li>Baris dan kolom masing-masing memuat semua anggota tepat satu kali.</li>
<li>Tabel menunjukkan bahwa perkalian tidak komutatif secara umum.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan urutan anggota $e,r,r^2,r^3,s,rs,r^2s,r^3s$. Entri pada baris $x$ dan kolom $y$ adalah $xy=x\circ y$, dengan faktor paling kanan diterapkan lebih dahulu. Rumus untuk menghitung sel adalah $(r^i s^a)(r^j s^b)=r^{(i+(-1)^a j)\bmod 4}s^{(a+b)\bmod 2}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperoleh entri tabel, nyatakan kedua faktor sebagai $r^i s^a$ dan $r^j s^b$, lalu terapkan rumus perkalian. Ringkasan sifat tabel 8x8: baris dan kolom $e$ menyalin urutan anggota; setiap baris dan kolom merupakan permutasi kedelapan anggota, sesuai sifat pembatalan dalam grup; blok perkalian sesama rotasi mengikuti penjumlahan indeks modulo $4$; hasil kali rotasi dengan refleksi atau refleksi dengan rotasi berada di antara empat refleksi; dan hasil kali dua refleksi berada di antara empat rotasi. Tabel tidak simetris terhadap diagonal utama, misalnya $sr=r^3s$ sedangkan $rs=rs$, sehingga perkalian tidak komutatif.</p>
<table>
<thead><tr><th>$\cdot$</th><th>$e$</th><th>$r$</th><th>$r^2$</th><th>$r^3$</th><th>$s$</th><th>$rs$</th><th>$r^2s$</th><th>$r^3s$</th></tr></thead>
<tbody>
<tr><th>$e$</th><td>$e$</td><td>$r$</td><td>$r^2$</td><td>$r^3$</td><td>$s$</td><td>$rs$</td><td>$r^2s$</td><td>$r^3s$</td></tr>
<tr><th>$r$</th><td>$r$</td><td>$r^2$</td><td>$r^3$</td><td>$e$</td><td>$rs$</td><td>$r^2s$</td><td>$r^3s$</td><td>$s$</td></tr>
<tr><th>$r^2$</th><td>$r^2$</td><td>$r^3$</td><td>$e$</td><td>$r$</td><td>$r^2s$</td><td>$r^3s$</td><td>$s$</td><td>$rs$</td></tr>
<tr><th>$r^3$</th><td>$r^3$</td><td>$e$</td><td>$r$</td><td>$r^2$</td><td>$r^3s$</td><td>$s$</td><td>$rs$</td><td>$r^2s$</td></tr>
<tr><th>$s$</th><td>$s$</td><td>$r^3s$</td><td>$r^2s$</td><td>$rs$</td><td>$e$</td><td>$r^3$</td><td>$r^2$</td><td>$r$</td></tr>
<tr><th>$rs$</th><td>$rs$</td><td>$s$</td><td>$r^3s$</td><td>$r^2s$</td><td>$r$</td><td>$e$</td><td>$r^3$</td><td>$r^2$</td></tr>
<tr><th>$r^2s$</th><td>$r^2s$</td><td>$rs$</td><td>$s$</td><td>$r^3s$</td><td>$r^2$</td><td>$r$</td><td>$e$</td><td>$r^3$</td></tr>
<tr><th>$r^3s$</th><td>$r^3s$</td><td>$r^2s$</td><td>$rs$</td><td>$s$</td><td>$r^3$</td><td>$r^2$</td><td>$r$</td><td>$e$</td></tr>
</tbody>
</table>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pada baris $s$ dan kolom $r$, rumus menghasilkan $r^{(0-1)\bmod 4}s=r^3s$, sesuai entri tabel.</li>
<li><strong>Latihan 1:</strong> Gunakan tabel untuk menghitung $(r^2s)(rs)$, lalu verifikasi hasilnya dengan rumus perkalian.</li>
<li><strong>Latihan 2:</strong> Temukan semua anggota yang kuadratnya sama dengan $e$ menggunakan tabel.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Tabel ditulis untuk urutan anggota dan konvensi komposisi yang dinyatakan. Mengganti urutan baris atau kolom mengubah tampilannya, bukan grupnya. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Tabel menyediakan ringkasan hasil perkalian dan dapat digunakan untuk memeriksa produk berulang pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengambil entri dari baris dan kolom yang tertukar. Periksa konvensi $xy=x\circ y$ dan ingat bahwa produk pada umumnya tidak komutatif.</p>
</details>

<details>
<summary><h3>E. Menuliskan hasil</h3></summary>
<p><strong>Catatan:</strong> Hasil komposisi ditulis sebagai satu anggota grup dalam bentuk baku, bukan sebagai rangkaian kata tentang gerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyederhanakan komposisi simetri persegi menjadi bentuk tunggal $r^i$ atau $r^i s$ dan menafsirkan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi dibaca dari kanan ke kiri.</li>
<li>Pangkat $r$ direduksi modulo $4$ dan faktor $s$ dikumpulkan di kanan.</li>
<li>Bentuk baku memiliki tepat satu dari dua bentuk: $r^i$ atau $r^i s$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Produk $gh$ berarti $g\circ h$. Bentuk baku anggota $D_4$ adalah $r^i s^a$, dengan $0\leq i&lt;4$ dan $a\in\{0,1\}$. Untuk komposisi berurutan $g_1\circ g_2\circ\cdots\circ g_n$, transformasi paling kanan diterapkan terlebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari kanan, ganti setiap kemunculan $s^2$ dengan $e$, pindahkan $s$ ke kanan memakai $sr=r^{-1}s$, lalu reduksi pangkat rotasi modulo $4$. Sebagai alternatif, untuk faktor berurutan $r^{i_k}s^{a_k}$, gunakan rumus perkalian pada subbab C secara bertahap. Periksa hasil dengan tabel atau dengan menerapkan kedua komposisi pada titik uji.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Sederhanakan $(rs)(r^2s)$. Rumus produk memberi $r^{1-2}s^0=r^{-1}=r^3$. Jadi $(rs)(r^2s)=r^3$.</li>
<li><strong>Latihan 1:</strong> Tuliskan $srsr^2$ dalam bentuk baku, dengan menyatakan setiap penggunaan relasi.</li>
<li><strong>Latihan 2:</strong> Hitung $(r^3s)^{-1}$ dan verifikasi bahwa hasil kali dengan inversnya di kedua urutan adalah $e$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Prosedur ini berlaku untuk komposisi anggota $D_4$. Prosedur tidak menyederhanakan transformasi yang bukan simetri persegi atau produk dari transformasi yang tidak mempertahankan persegi. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Penulisan bentuk baku merangkum relasi grup, tabel komposisi, serta interpretasi geometris rotasi dan refleksi dalam satu notasi yang dapat dihitung.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mereduksi pangkat $r$ sebelum memperhitungkan pengaruh refleksi pada urutan faktor. Kesalahan umum lainnya ialah memperlakukan $sr$ sebagai $rs$; yang benar adalah $sr=r^{-1}s$.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Grup dihedral</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas simetri bangun beraturan sebagai grup transformasi bidang. Ruang lingkupnya meliputi putaran, pencerminan, notasi dan relasi grup dihedral, serta perhitungan komposisi; pembahasan tidak mencakup klasifikasi grup simetri bidang tak hingga.</p>

<details>
<summary><h3>A. Putaran beraturan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan putaran sebagai transformasi yang membentuk subgrup siklik pada simetri bangun beraturan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan putaran yang mempertahankan segi-$n$ beraturan, menyatakan sudutnya, dan menghitung komposisi serta orde putaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pusat, orientasi, dan sudut putaran.</li>
<li>Putaran dasar dan pangkatnya.</li>
<li>Identitas, invers, serta orde elemen putaran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk segi-$n$ beraturan berpusat di titik asal, tetapkan $r$ sebagai putaran positif sebesar $2\pi/n$. Putaran yang mempertahankan bangun ialah $e,r,r^2,\ldots,r^{n-1}$, dengan $e=r^0$ sebagai identitas. Pangkat dihitung modulo $n$, sehingga $r^n=e$ dan $r^{-1}=r^{n-1}$. Positif berarti berlawanan arah jarum jam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Putaran sebesar sudut $\theta$ terhadap titik asal memetakan $(x,y)$ ke $(x\cos\theta-y\sin\theta,\ x\sin\theta+y\cos\theta)$. Untuk mengomposisikan putaran, jumlahkan sudutnya, lalu reduksi modulo $2\pi$. Orde $r^k$ adalah $n/\gcd(n,k)$ untuk $k$ tidak kongruen dengan $0$ modulo $n$; orde identitas adalah $1$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pada segi enam, $r$ bersudut $60^\circ$. Maka $r^4$ bersudut $240^\circ$, $r^4r^3=r^7=r$, dan orde $r^2$ ialah $6/\gcd(6,2)=3$.</li>
<li><strong>Latihan 1:</strong> Untuk segi delapan, nyatakan sudut $r^3$ dan hitung orde $r^3$.</li>
<li><strong>Latihan 2:</strong> Pada segi lima, tentukan pangkat $r$ yang merupakan invers dari $r^2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Putaran dibahas hanya sebagai simetri bangun beraturan dengan pusat tetap. Putaran terhadap pusat lain dan transformasi yang tidak mempertahankan bangun berada di luar cakupan. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Pencerminan akan melengkapi putaran untuk membentuk seluruh grup dihedral. Pangkat putaran juga menjadi salah satu cara menyusun tabel komposisi.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan sudut putaran dengan nomor pangkat tanpa mengalikannya dengan $2\pi/n$. Jangan pula membedakan $r^n$ dari identitas: keduanya adalah transformasi yang sama.</p>
</details>

<details>
<summary><h3>B. Pencerminan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengidentifikasi sumbu pencerminan segi beraturan dan menjelaskan bagaimana pencerminan berinteraksi dengan putaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali pencerminan yang mempertahankan segi-$n$ beraturan, merepresentasikannya secara geometris, dan menggunakannya dalam komposisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sumbu simetri sebagai garis tetap.</li>
<li>Jumlah dan jenis sumbu pada segi beraturan.</li>
<li>Relasi antara pencerminan dan putaran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pencerminan adalah isometri terhadap suatu garis: setiap titik dan bayangannya berada pada garis yang tegak lurus sumbu, dengan sumbu sebagai pembagi tegak lurus ruas penghubung. Pada segi-$n$ beraturan terdapat $n$ sumbu simetri. Gunakan $s$ untuk satu pencerminan yang dipilih, misalnya pencerminan terhadap sumbu melalui satu titik sudut dan pusat bila $n$ ganjil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika sumbu melalui titik asal dan membentuk sudut $\alpha$ terhadap sumbu-$x$, pencerminan memetakan koordinat menurut matriks
$\begin{pmatrix}\cos 2\alpha &amp; \sin 2\alpha\\ \sin 2\alpha &amp; -\cos 2\alpha\end{pmatrix}$.
Pencerminan memenuhi $s^2=e$. Dengan pilihan $r$ dan $s$ yang konsisten, berlaku $sr=r^{-1}s$, setara dengan $srs=r^{-1}$. Relasi ini menyatakan bahwa pencerminan membalik arah putaran.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pada persegi, pilih $s$ sebagai pencerminan terhadap sumbu-$x$ dan $r$ sebagai putaran $90^\circ$ berlawanan arah jarum jam. Komposisi $sr$ setara dengan putaran $270^\circ$ diikuti pencerminan $s$; relasi $sr=r^{-1}s$ mengubah urutan faktor tanpa mengubah transformasi.</li>
<li><strong>Latihan 1:</strong> Gambar semua sumbu simetri segi enam beraturan dan kelompokkan menurut apakah sumbu melalui dua titik sudut atau dua sisi.</li>
<li><strong>Latihan 2:</strong> Gunakan relasi $sr=r^{-1}s$ untuk menuliskan $sr^3$ dalam bentuk $r^ks$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokusnya pencerminan yang menjadi simetri segi beraturan. Pencerminan pada garis sembarang dibahas hanya sejauh diperlukan untuk definisi dan rumus koordinat. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Pencerminan bukan putaran, tetapi bersama putaran menghasilkan seluruh simetri segi beraturan. Relasinya memungkinkan setiap elemen ditulis dalam bentuk standar.</p>
<h4>Kesalahan umum</h4>
<p>Urutan komposisi penting: pada notasi fungsi, $sr$ berarti lakukan $r$ terlebih dahulu, kemudian $s$. Jangan menganggap dua pencerminan berbeda menghasilkan transformasi yang sama tanpa memeriksa sumbunya.</p>
</details>

<details>
<summary><h3>C. Lambang grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan grup dihedral melalui elemen, operasi komposisi, relasi, dan bentuk standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan grup simetri segi-$n$ dengan notasi dihedral dan menyederhanakan komposisi menggunakan relasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Grup transformasi dan komposisi sebagai operasi.</li>
<li>Notasi $D_n$ serta konvensi orde.</li>
<li>Relasi pembentuk dan bentuk normal elemen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$D_n$ adalah grup simetri segi-$n$ beraturan, dengan operasi komposisi transformasi. Dalam bab ini, $D_n$ memiliki $2n$ elemen: $n$ putaran dan $n$ pencerminan. Elemen-elemen itu dapat ditulis unik sebagai $r^k$ atau $r^ks$, dengan $0\leq k&lt;n$. Sebagian sumber memakai konvensi berbeda untuk indeks grup dihedral; karena itu, orde grup dinyatakan eksplisit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penyajian grupnya ialah $D_n=\langle r,s\mid r^n=e,\ s^2=e,\ srs=r^{-1}\rangle$. Untuk mengalikan bentuk standar, gunakan $sr^j=r^{-j}s$, kemudian reduksi eksponen putaran modulo $n$. Secara khusus,
$r^a r^b=r^{a+b}$,
$r^a(r^b s)=r^{a+b}s$,
$(r^a s)r^b=r^{a-b}s$, dan
$(r^a s)(r^b s)=r^{a-b}$.
Setiap eksponen pada hasil dipahami modulo $n$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Dalam $D_5$, $(r^2s)(r^4s)=r^{2-4}=r^{-2}=r^3$. Hasilnya putaran, bukan pencerminan, karena dua pencerminan dikomposisikan.</li>
<li><strong>Latihan 1:</strong> Sederhanakan $(r^3s)r^2$ di $D_7$ menjadi bentuk standar.</li>
<li><strong>Latihan 2:</strong> Tunjukkan bahwa $D_4$ memiliki delapan elemen dengan mendaftar bentuk $r^k$ dan $r^ks$ untuk $0\leq k&lt;4$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Penyajian ini berlaku untuk grup simetri segi-$n$ beraturan, dengan $n\geq3$. Teori abstrak grup yang tidak diperlukan untuk operasi tersebut tidak dibahas. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Bentuk standar memberi aturan langsung untuk menyusun tabel komposisi. Ia juga menjadi notasi bersama bagi putaran dan pencerminan pada contoh bangun.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengubah urutan faktor tanpa memakai relasi grup. Jangan pula menyimpulkan bahwa $D_n$ selalu berorde $n$: pada konvensi bab ini, ordonya $2n$.</p>
</details>

<details>
<summary><h3>D. Contoh bangun segi banyak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan grup dihedral untuk membandingkan simetri beberapa segi banyak beraturan dan tidak beraturan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah transformasi tertentu mempertahankan bangun dan menghubungkan simetri bangun beraturan dengan $D_n$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kesamaan panjang sisi dan sudut sebagai petunjuk simetri.</li>
<li>Simetri segitiga, persegi, dan segi banyak beraturan.</li>
<li>Perbedaan banyaknya simetri pada bangun beraturan dan tidak beraturan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Simetri suatu bangun adalah isometri yang memetakan bangun itu ke dirinya sendiri. Himpunan seluruh simetrinya, dengan komposisi, membentuk grup. Untuk segi-$n$ beraturan grup ini adalah $D_n$ berorde $2n$. Segi banyak yang tidak beraturan tidak otomatis memiliki grup $D_n$; simetrinya bergantung pada bentuk dan ukuran sisi serta sudutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji kandidat simetri, cocokkan pusat dan jarak titik-titik sudut terhadap pusat, lalu pastikan urutan titik dan sisi setelah transformasi kembali membentuk bangun yang sama. Pada segi-$n$ beraturan, putaran yang mungkin memiliki sudut $2\pi k/n$ untuk $k=0,\ldots,n-1$, dan terdapat $n$ pencerminan. Jumlah keseluruhannya $2n$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Segitiga sama sisi memiliki tiga putaran, termasuk identitas, dan tiga pencerminan. Jadi grup simetrinya berorde $3+3=6$, yaitu $D_3$. Persegi memiliki empat putaran dan empat pencerminan, sehingga ordonya $8$ dan grupnya $D_4$.</li>
<li><strong>Latihan 1:</strong> Tentukan jumlah putaran, pencerminan, dan orde grup simetri segi delapan beraturan.</li>
<li><strong>Latihan 2:</strong> Sebuah segitiga sama kaki bukan sama sisi. Identifikasi simetri yang pasti dimilikinya dan jelaskan mengapa simpulan itu tidak memberi grup $D_3$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada segi banyak di bidang Euclid dan simetri isometrinya. Simetri warna, pola berulang, dan bangun ruang tidak menjadi pokok bahasan. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Contoh bangun memberi tafsir geometris untuk elemen $r^k$ dan $r^ks$. Daftar elemen tersebut dapat diubah menjadi tabel komposisi pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan istilah segi banyak dengan segi banyak beraturan. Jumlah sisi saja tidak menentukan grup simetri; bentuk geometrisnya juga harus diperiksa.</p>
</details>

<details>
<summary><h3>E. Latihan menyusun tabel komposisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memandu penyusunan tabel Cayley untuk $D_n$ dari aturan komposisi bentuk standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dan memeriksa tabel komposisi grup dihedral dengan urutan operasi yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Baris sebagai faktor kiri dan kolom sebagai faktor kanan.</li>
<li>Penggunaan relasi untuk menyederhanakan setiap hasil.</li>
<li>Pemeriksaan identitas, invers, dan penutupan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel komposisi atau tabel Cayley mencatat hasil kali setiap pasangan elemen. Di sini entri pada baris $g$ dan kolom $h$ adalah $gh$, yang berarti lakukan $h$ lebih dahulu, lalu $g$. Untuk $D_n$, urutkan elemen sebagai $e,r,\ldots,r^{n-1},s,rs,\ldots,r^{n-1}s$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap pasangan baris-kolom, kalikan simbolnya dan sederhanakan menggunakan $r^n=e$, $s^2=e$, serta $sr^j=r^{-j}s$. Reduksi eksponen modulo $n$. Periksa bahwa setiap hasil muncul dalam daftar elemen, baris dan kolom identitas tidak mengubah elemen, dan setiap elemen memiliki invers di tabel. Tabel komposisi grup umumnya tidak simetris terhadap diagonal, sebab komposisi tidak selalu komutatif.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pada $D_3$, urutan elemen $e,r,r^2,s,rs,r^2s$ memberi entri baris $rs$, kolom $r$ sebagai $(rs)r=r(sr)=r(r^{-1}s)=(rr^{-1})s=es=s$. Entri baris $r$, kolom $rs$ adalah $r(rs)=r^2s$. Karena $s\neq r^2s$, kedua entri berbeda, sehingga komposisi pada contoh ini tidak komutatif.</li>
<li><strong>Latihan 1:</strong> Susun seluruh tabel komposisi $D_3$ dengan urutan elemen $e,r,r^2,s,rs,r^2s$. Tandai baris dan kolom identitas.</li>
<li><strong>Latihan 2:</strong> Susun tabel $D_4$ menggunakan urutan $e,r,r^2,r^3,s,rs,r^2s,r^3s$. Periksa setiap baris dan kolom memuat semua elemen tepat satu kali.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Latihan berfokus pada tabel grup dihedral berhingga. Tidak diperlukan pengodean komputer atau pembahasan tabel grup umum. (Rujukan utama: Ernst (2022, LibreTexts 4.2); Mount Royal University (2026, LibreTexts 3.3)).</p>
<h4>Keterkaitan</h4>
<p>Tabel merangkum relasi dan aturan komposisi yang diperkenalkan pada subbab A sampai D. Tabel juga dapat digunakan untuk menemukan invers dan menguji apakah dua elemen berkomutasi.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menukar arti baris dan kolom di tengah perhitungan. Jangan menyederhanakan $sr^j$ menjadi $r^js$ tanpa mengubah eksponen; aturan yang benar ialah $sr^j=r^{-j}s$.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Transformasi affine</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemetaan bidang berbentuk $f(x)=Ax+b$, cara menghitungnya dengan matriks dan vektor, serta sifat kelurusan, skala, dan komposisi. Fokusnya transformasi affine pada bidang nyata; pembahasan tidak mencakup klasifikasi lengkap semua transformasi atau geometri proyekif.</p>

<details>
<summary><h3>A. Mempertahankan kelurusan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan bentuk affine dengan pemetaan garis, titik-titik segaris, dan kombinasi affine.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa transformasi affine memetakan garis ke garis dan mempertahankan rasio berarah pada satu garis, dengan syarat dinyatakan secara tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Representasi affine $f(x)=Ax+b$, dengan $A$ matriks $2\times2$ dan $b$ vektor translasi.</li>
<li>Garis parametrik, segmen, titik tengah, dan kombinasi affine.</li>
<li>Perbedaan antara mempertahankan kelurusan dan mempertahankan jarak atau sudut.</li>
<li>Peran keterbalikan $A$ dalam memetakan garis ke garis secara bijektif.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Titik bidang ditulis sebagai vektor kolom $x=(x_1,x_2)^T$. Pemetaan affine adalah $f(x)=Ax+b$, dengan $A\in\mathbb R^{2\times2}$ dan $b\in\mathbb R^2$. Garis melalui $p$ dengan arah $v\ne0$ ditulis $L=\{p+tv:t\in\mathbb R\}$. Untuk titik $x_i$ dan skalar $\lambda_i$ yang memenuhi $\sum_i\lambda_i=1$, kombinasi affine-nya adalah $\sum_i\lambda_i x_i$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap $t$, berlaku $f(p+tv)=Ap+b+tAv=f(p)+tAv$. Jadi citra garis terkandung pada garis melalui $f(p)$ dengan arah $Av$. Jika $\det A\ne0$, maka $Av\ne0$ untuk setiap $v\ne0$ dan $f$ bijektif; akibatnya garis dipetakan ke garis. Jika $A$ singular, arah tertentu dapat menjadi nol dan garis dapat runtuh menjadi satu titik. Selain itu, $f(\sum_i\lambda_i x_i)=\sum_i\lambda_i f(x_i)$ ketika $\sum_i\lambda_i=1$. Untuk $q=p+tv$, parameter $t$ tetap setelah transformasi, sehingga rasio berarah pada garis dipertahankan. Jarak dan sudut umumnya tidak dipertahankan.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Ambil $f(x,y)=(2x+y+1,\;x-y)$. Titik $p=(0,0)$ dan $q=(1,2)$ memberi $f(p)=(1,0)$ dan $f(q)=(5,-1)$. Titik tengah $m=(1/2,1)$ dipetakan ke $f(m)=(3,-1/2)$, tepat titik tengah citra $f(p)$ dan $f(q)$.</li>
<li><strong>Latihan 1:</strong> Buktikan bahwa citra titik $p+tv$ berada pada garis melalui $f(p)$ dengan arah $Av$, termasuk kasus $Av=0$.</li>
<li><strong>Latihan 2:</strong> Untuk $f(x,y)=(x+2y,3x+y)$, tentukan apakah garis $y=2x+1$ dipetakan ke garis. Jelaskan menggunakan determinan.</li>
</ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemetaan yang hanya mempertahankan kelurusan secara lokal, ataupun karakterisasi lengkap pemetaan kolineasi. Kesimpulan garis-ke-garis sebagai garis tak runtuh memakai syarat $\det A\ne0$. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Sifat kombinasi affine menjadi dasar perkalian matriks homogen pada Subbab B. Sumber rujukan yang relevan mencakup Martin (1982), LibreTexts 14.1 tentang transformasi affine, dan ETH Zurich (2023), Geometry 2023.</p>
<h4>Kesalahan umum</h4><p>Menyatakan bahwa setiap transformasi affine mempertahankan jarak, atau mengabaikan kemungkinan matriks singular yang meruntuhkan garis. Kelurusan tidak berarti kekongruenan.</p>
</details>

<details>
<summary><h3>B. Matriks dua kali dua</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyatakan bagian linear transformasi affine dengan matriks $2\times2$ dan mengaitkan determinan dengan luas serta keterbalikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung citra titik menggunakan matriks, menafsirkan kolom matriks, dan memeriksa apakah bagian linear dapat dibalik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perkalian matriks dengan vektor kolom.</li>
<li>Kolom matriks sebagai citra vektor basis standar.</li>
<li>Determinan, orientasi, luas, dan invers.</li>
<li>Representasi homogen untuk menyertakan translasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ dan $x=\begin{pmatrix}x_1\\x_2\end{pmatrix}$, diperoleh $Ax=\begin{pmatrix}ax_1+bx_2\\cx_1+dx_2\end{pmatrix}$. Transformasi linear ini mengirim $e_1=(1,0)^T$ ke kolom pertama dan $e_2=(0,1)^T$ ke kolom kedua. Transformasi affine menambahkan $b_0=(u,v)^T$, yaitu $f(x)=Ax+b_0$; notasi $b_0$ membedakannya dari entri matriks $b$.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung $Ax$ dengan mengalikan setiap baris matriks dengan vektor kolom, lalu tambahkan translasi. Determinan $\det A=ad-bc$. Jika $\det A\ne0$, maka $A^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ dan $f^{-1}(y)=A^{-1}(y-b_0)$. Nilai $|\det A|$ adalah faktor perubahan luas; tanda determinan menunjukkan apakah orientasi dipertahankan atau dibalik. Dalam koordinat homogen, $f$ direpresentasikan oleh $\begin{pmatrix}a&b&u\\c&d&v\\0&0&1\end{pmatrix}\begin{pmatrix}x_1\\x_2\\1\end{pmatrix}$.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk $A=\begin{pmatrix}2&1\\1&-1\end{pmatrix}$, $x=(3,2)^T$, dan $b_0=(1,0)^T$, hasilnya $Ax=(8,1)^T$ dan $f(x)=(9,1)^T$. Determinan $A=-3$, sehingga luas berubah dengan faktor $3$ dan orientasi dibalik.</li>
<li><strong>Latihan 1:</strong> Hitung citra $(2,-1)^T$ untuk $A=\begin{pmatrix}1&-2\\3&0\end{pmatrix}$ dan translasi $(-1,4)^T$.</li>
<li><strong>Latihan 2:</strong> Tentukan invers matriks $\begin{pmatrix}3&1\\2&1\end{pmatrix}$, lalu gunakan untuk menuliskan invers pemetaan affine dengan translasi $(2,-1)^T$.</li>
</ul>
<h4>Batas Cakupan</h4><p>Rumus invers hanya berlaku saat determinan tidak nol. Penafsiran determinan sebagai faktor luas tidak menyatakan bahwa semua panjang berubah dengan faktor yang sama. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Perkalian matriks menyediakan prosedur untuk komposisi pada Subbab F. Matriks homogen juga memudahkan perhitungan gabungan bagian linear dan translasi. Pembahasan matriks ini selaras dengan topik transformasi dan affine pada LibreTexts 4.1 dan 14.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap vektor sebagai baris tanpa mengubah aturan perkalian, melupakan translasi setelah menghitung $Ax$, atau menyimpulkan bahwa determinan negatif berarti transformasi tidak dapat dibalik.</p>
</details>

<details>
<summary><h3>C. Contoh geser dan skala</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan geser dan skala sebagai contoh konkret untuk membaca matriks, menghitung citra, dan memeriksa sifat affine.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi matriks geser dan skala, menghitung citra titik, serta membedakan efek keduanya pada bentuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Geser horizontal dan vertikal.</li>
<li>Skala terhadap sumbu koordinat dan terhadap pusat tertentu.</li>
<li>Komposisi geser dan skala tidak selalu saling dapat dipertukarkan.</li>
<li>Determinan sebagai pemeriksaan faktor luas dan keterbalikan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Geser horizontal dengan parameter $k$ adalah $S_k(x,y)=(x+ky,y)$, bermatriks $\begin{pmatrix}1&k\\0&1\end{pmatrix}$. Geser vertikal dengan parameter $h$ adalah $(x,y)\mapsto(x,y+hx)$. Skala berpusat di titik asal dengan faktor $s_x,s_y$ adalah $(x,y)\mapsto(s_xx,s_yy)$, bermatriks $\begin{pmatrix}s_x&0\\0&s_y\end{pmatrix}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan koordinat titik ke rumus transformasi, atau kalikan vektornya dengan matriks. Determinan geser horizontal adalah $1$, sehingga luas dan orientasi dipertahankan, tetapi sudut dan panjang umumnya berubah. Determinan skala adalah $s_xs_y$; transformasi dapat dibalik tepat ketika kedua faktor tak nol. Untuk skala berpusat di $c$, gunakan $f(x)=c+A(x-c)$, bukan sekadar $Ax$.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Geser horizontal $S_2$ mengirim $(1,3)$ ke $(7,3)$. Setelah itu skala $(x,y)\mapsto(2x,y)$ menghasilkan $(14,3)$. Urutan terbalik memberi $(8,3)$, jadi urutan komposisi berpengaruh.</li>
<li><strong>Latihan 1:</strong> Hitung citra $(2,-1)$ oleh geser vertikal berparameter $h=3$, kemudian oleh skala dengan faktor $(-1,2)$.</li>
<li><strong>Latihan 2:</strong> Skala dengan faktor $(3,1/2)$ berpusat di $(1,2)$. Tentukan citra titik $(3,4)$ dan faktor perubahan luas.</li>
</ul>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada geser dan skala koordinat. Rotasi, refleksi, serta skala seragam dibahas hanya jika diperlukan untuk perbandingan, bukan sebagai klasifikasi transformasi. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Contoh ini menerapkan rumus matriks Subbab B dan menunjukkan bahwa kelas transformasi affine lebih luas daripada isometri. LibreTexts 7.4 membahas isometri sebagai perbandingan yang relevan, sedangkan LibreTexts 14.1 membahas transformasi affine.</p>
<h4>Kesalahan umum</h4><p>Menerapkan urutan komposisi dari kiri ke kanan tanpa memeriksa konvensi, menyamakan geser dengan translasi, atau mengukur skala dari titik asal ketika pusatnya bukan titik asal.</p>
</details>

<details>
<summary><h3>D. Skala</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperjelas perbedaan skala seragam, skala tak seragam, dan dilatasi berpusat di titik selain asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan faktor panjang dan luas pada skala, serta membedakan keserupaan dari transformasi affine umum.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Skala seragam $sI$ dan skala berbeda menurut arah koordinat.</li>
<li>Pusat skala dan rumus perpindahan dari pusat.</li>
<li>Perubahan panjang, luas, orientasi, dan kasus faktor nol.</li>
<li>Perbedaan skala dengan geser dan transformasi linear umum.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Skala seragam berfaktor $s$ dan berpusat di $c$ adalah $D_{c,s}(x)=c+s(x-c)$. Untuk $c=0$, rumusnya menjadi $sx$. Skala koordinat tak seragam berpusat di asal ditulis $D(x,y)=(s_xx,s_yy)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk skala seragam, selisih dua citra memenuhi $D_{c,s}(x)-D_{c,s}(y)=s(x-y)$, sehingga setiap panjang dikalikan $|s|$ dan luas dikalikan $s^2$. Jika $s>0$, orientasi dipertahankan; jika $s<0$, orientasi bidang tetap dipertahankan karena determinan $s^2>0$, meskipun arah dari pusat berbalik. Jika $s=0$, semua titik runtuh ke pusat dan pemetaan tidak dapat dibalik. Untuk skala tak seragam, determinan $s_xs_y$ memberi faktor luas, tetapi panjang bergantung pada arah; jika $|s_x|\ne|s_y|$, sudut tidak selalu dipertahankan.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Skala berpusat di $c=(1,2)$ dengan $s=3$ mengirim $x=(2,4)$ ke $(1,2)+3(1,2)=(4,8)$. Jarak dari pusat menjadi tiga kali semula dan luas menjadi sembilan kali semula.</li>
<li><strong>Latihan 1:</strong> Skala berpusat di $(-1,1)$ dengan faktor $-2$. Hitung citra $(2,0)$ dan tentukan faktor perubahan luas.</li>
<li><strong>Latihan 2:</strong> Untuk $D(x,y)=(2x,5y)$, hitung panjang citra vektor $(1,1)$ dan tentukan apakah semua arah mengalami faktor panjang yang sama.</li>
</ul>
<h4>Batas Cakupan</h4><p>Rumus panjang dan luas berlaku pada bidang Euclidean. Pembahasan tidak menggeneralisasi skala ke ruang berdimensi lebih tinggi atau metrik non-Euclidean. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Skala seragam merupakan contoh transformasi yang mempertahankan bentuk sudut, sedangkan skala tak seragam pada umumnya tidak. Perbandingan ini menghubungkan topik affine dengan isometri pada LibreTexts 7.4 dan pemetaan konformal pada LibreTexts 11.1, tanpa mengembangkan teori konformal.</p>
<h4>Kesalahan umum</h4><p>Mengalikan luas dengan $|s|$ alih-alih $s^2$ untuk skala seragam, atau menganggap skala tak seragam mempertahankan semua sudut karena garis tetap dipetakan ke garis.</p>
</details>

<details>
<summary><h3>E. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi pemeriksaan aljabar dan geometri untuk menemukan kesalahan hitung pada transformasi affine.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji hasil transformasi melalui substitusi titik, konsistensi kombinasi affine, determinan, dan pemeriksaan invers yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusi langsung ke $Ax+b$.</li>
<li>Pemeriksaan titik asal dan vektor basis.</li>
<li>Pemeriksaan garis, titik tengah, dan kombinasi affine.</li>
<li>Pemeriksaan invers, determinan, dan faktor luas.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan hasil hitung yang diusulkan adalah $y=f(x)$ untuk $f(x)=Ax+b$. Vektor basis standar adalah $e_1=(1,0)^T$ dan $e_2=(0,1)^T$. Untuk titik $p,q$, titik tengahnya adalah $m=(p+q)/2$.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa berurutan: (1) hitung $Ax+b$ langsung dari koordinat; (2) cek $f(0)=b$ dan $f(e_i)=Ae_i+b$; (3) jika $\det A\ne0$, uji $f^{-1}(f(x))=x$ menggunakan $f^{-1}(y)=A^{-1}(y-b)$; (4) cek $f(m)=(f(p)+f(q))/2$; (5) bandingkan luas dengan faktor $|\det A|$. Jika klaim menyangkut panjang atau sudut, uji dengan dua vektor tak sejajar; determinan saja tidak cukup untuk memastikan sifat tersebut.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Ambil $g(x,y)=(x+2y-3,\;-y+4)$. Matriks bagian linearnya adalah $A=\begin{pmatrix}1&2\\0&-1\end{pmatrix}$, sehingga $\det A=-1$. Dari $g(x,y)=(u,v)$ diperoleh $g^{-1}(u,v)=(u+2v-5,\;-v+4)$. Maka $g^{-1}(g(x,y))=(x+2y-3+2(-y+4)-5,\;-(-y+4)+4)=(x,y)$. Jadi komposisi menghasilkan identitas dan faktor perubahan luasnya $|\det A|=1$.</li>
<li><strong>Latihan 1:</strong> Periksa apakah $f(x,y)=(x+2y,3x+y)$ mengirim titik tengah ruas antara $(1,0)$ dan $(0,1)$ ke titik tengah citra ujung-ujungnya.</li>
<li><strong>Latihan 2:</strong> Untuk $f(x,y)=(2x-y+1,x+3y-2)$, hitung citra $(1,2)$, determinan bagian linear, dan citra balik dari hasil tersebut.</li>
</ul>
<h4>Batas Cakupan</h4><p>Pemeriksaan numerik pada beberapa titik dapat menemukan kesalahan, tetapi tidak menggantikan bukti umum. Identitas pada tiga titik saja tidak membuktikan kesamaan dua pemetaan affine tanpa memastikan posisi titik cukup menentukan transformasi. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Prosedur ini memakai rumus dan notasi dari Subbab A sampai D, lalu menyiapkan pengujian komposisi serta invers pada Subbab F. Pemeriksaan geometri membantu membedakan transformasi affine dari isometri.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu titik uji cukup untuk memvalidasi pemetaan, memeriksa determinan tetapi tidak memeriksa translasi, atau menggunakan rumus invers saat matriks singular.</p>
</details>

<details>
<summary><h3>F. Memeriksa sifat grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji operasi komposisi, identitas, dan invers untuk transformasi affine yang dapat dibalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kelas transformasi affine yang membentuk grup terhadap komposisi dan memverifikasi rumus operasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi dua pemetaan affine.</li>
<li>Identitas dan invers.</li>
<li>Asosiativitas yang diwarisi dari komposisi fungsi.</li>
<li>Syarat bagian linear invertibel; pemetaan singular tidak memiliki invers affine.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tulis transformasi affine sebagai pasangan $(A,b)$ yang berarti $f(x)=Ax+b$. Komposisi dibaca $f\circ g$, artinya $g$ diterapkan lebih dahulu. Grup transformasi affine bidang terdiri atas pemetaan tersebut dengan $A\in GL(2,\mathbb R)$, yaitu $\det A\ne0$, dan $b\in\mathbb R^2$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika $f(x)=Ax+b$ dan $g(x)=Cx+d$, maka $(f\circ g)(x)=ACx+Ad+b$, sehingga $(A,b)\circ(C,d)=(AC,Ad+b)$. Identitas adalah $(I,0)$. Inversnya $(A,b)^{-1}=(A^{-1},-A^{-1}b)$, sebab substitusi memberi $A^{-1}(Ax+b-b)=x$. Komposisi bersifat asosiatif karena komposisi fungsi asosiatif. Dengan demikian, transformasi-transformasi invertibel tertutup terhadap komposisi, memiliki identitas, dan memiliki invers. Semua transformasi affine, termasuk yang singular, tertutup terhadap komposisi dan memuat identitas, tetapi bukan grup karena transformasi singular tidak memiliki invers.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Ambil $f(x)=\begin{pmatrix}1&1\\0&1\end{pmatrix}x+\begin{pmatrix}2\\0\end{pmatrix}$ dan $g(x)=2Ix+\begin{pmatrix}0\\1\end{pmatrix}$. Maka $f\circ g$ memiliki matriks bagian linear $\begin{pmatrix}2&2\\0&2\end{pmatrix}$ dan translasi $\begin{pmatrix}3\\1\end{pmatrix}$. Invers $f$ adalah $x\mapsto\begin{pmatrix}1&-1\\0&1\end{pmatrix}x+\begin{pmatrix}-2\\0\end{pmatrix}$.</li>
<li><strong>Latihan 1:</strong> Untuk $f(x)=2x+(1,0)^T$ dan $g(x)=\begin{pmatrix}1&0\\1&1\end{pmatrix}x+(0,2)^T$, hitung $f\circ g$ dan $g\circ f$.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa pemetaan $(x,y)\mapsto(x,0)$ tidak memiliki invers dan karena itu tidak termasuk grup transformasi affine invertibel.</li>
</ul>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa aksioma grup untuk komposisi transformasi affine bidang, bukan mengklasifikasikan subgrup seperti grup simetri poligon atau wallpaper. Kajian grup dihedral dan wallpaper hanya menjadi konteks perbandingan. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Komposisi matriks dan translasi menyatukan seluruh bab. Untuk konteks grup simetri, rujukan yang tersedia mencakup LibreTexts 3.3 Dihedral Groups dan 12.2 Symmetry &amp; Wallpaper Groups; pembahasan affine terkait LibreTexts 14.1 serta Martin (1982).</p>
<h4>Kesalahan umum</h4><p>Membalik urutan komposisi tanpa mengubah rumus translasi, menyebut semua pemetaan affine sebagai grup, atau memakai invers matriks ketika determinannya nol.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Matriks transformasi homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas representasi transformasi afin pada bidang dengan koordinat homogen, terutama cara memasukkan translasi ke dalam perkalian matriks. Cakupan dibatasi pada titik bidang, translasi, serta pemeriksaan hasil; transformasi perspektif dan koordinat homogen untuk geometri projektif tidak dibahas.</p>

<details>
<summary><h3>A. Menambah satu baris</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan koordinat homogen sebagai cara menyamakan bentuk penulisan transformasi afin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menuliskan titik dua dimensi dalam bentuk yang dapat dikenai matriks berukuran $3\times3$, termasuk ketika transformasinya memuat translasi.</p>
<h4>Poin bahasan</h4><ul><li>Perluasan koordinat kartesius menjadi koordinat homogen.</li><li>Representasi titik dan kesetaraan koordinat homogen.</li><li>Peran baris terakhir matriks afin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik $P=(x,y)$ direpresentasikan oleh vektor kolom homogen $\tilde P=(x,y,1)^T$. Secara lebih umum, $(X,Y,W)^T$ dengan $W\ne0$ menyatakan titik kartesius $(X/W,Y/W)$. Dalam bab ini, titik masukan selalu memakai $W=1$, dan matriks yang digunakan mempertahankan komponen terakhir bernilai $1$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika transformasi afin memiliki bagian linear $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ dan translasi $t=(p,q)^T$, tuliskan matriks homogen $H=\begin{pmatrix}a&b&p\\c&d&q\\0&0&1\end{pmatrix}$. Untuk titik $\tilde P=(x,y,1)^T$, hasilnya ialah $H\tilde P=(ax+by+p,cx+dy+q,1)^T$. Baris terakhir $(0,0,1)$ memastikan koordinat terakhir tetap $1$.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $H=\begin{pmatrix}2&0&3\\0&1&-1\\0&0&1\end{pmatrix}$ dan $\tilde P=(4,2,1)^T$, diperoleh $H\tilde P=(11,1,1)^T$, sehingga bayangan titiknya $(11,1)$.</li><li><strong>Latihan 1:</strong> Nyatakan titik $(-2,5)$ sebagai vektor homogen dan jelaskan koordinat kartesius yang diwakilinya.</li><li><strong>Latihan 2:</strong> Tentukan bayangan $(1,3)$ oleh $H=\begin{pmatrix}1&2&0\\-1&1&4\\0&0&1\end{pmatrix}$.</li></ul>
<h4>Batas Cakupan</h4><p>Kesetaraan vektor homogen hingga kelipatan skalar tidak digunakan untuk menelaah titik di tak hingga; fokusnya ialah representasi afin dengan komponen terakhir tetap $1$. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4><p>Koordinat homogen mengemas transformasi afin ke dalam perkalian matriks, sejalan dengan pembahasan transformasi dan transformasi afin dalam LibreTexts, khususnya bagian 4.1 dan 14.1.</p>
<h4>Kesalahan umum</h4><p>Jangan menghilangkan komponen ketiga sebelum perkalian matriks selesai. Jangan pula menganggap baris terakhir matriks transformasi afin bebas dipilih: dalam konvensi bab ini, baris itu adalah $(0,0,1)$.</p>
</details>

<details>
<summary><h3>B. Mengerjakan geser dengan matriks</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun translasi sebagai kolom ketiga matriks homogen dan menerapkannya pada titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membentuk matriks geser untuk vektor translasi tertentu dan menghitung bayangan satu atau beberapa titik secara konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Vektor translasi dan arah geser.</li><li>Matriks homogen translasi.</li><li>Penerapan matriks pada titik kolom.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Translasi oleh vektor $t=(p,q)^T$ memetakan $(x,y)$ menjadi $(x+p,y+q)$. Dalam koordinat homogen, titik ditulis sebagai kolom, sehingga transformasi bekerja dari kiri: $\tilde P'=T\tilde P$.</p>
<h4>Rumus &amp; prosedur</h4><p>Matriks translasi ialah $T(p,q)=\begin{pmatrix}1&0&p\\0&1&q\\0&0&1\end{pmatrix}$. Kalikan baris demi baris dengan $\tilde P=(x,y,1)^T$ untuk memperoleh $\tilde P'=(x+p,y+q,1)^T$. Untuk menerapkan transformasi berurutan, jika $T_1$ dilakukan lebih dahulu dan $T_2$ sesudahnya, hasilnya $T_2T_1\tilde P$.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Translasi oleh $(3,-2)$ memakai $T=\begin{pmatrix}1&0&3\\0&1&-2\\0&0&1\end{pmatrix}$. Titik $(-1,4)$ menjadi $T(-1,4,1)^T=(2,2,1)^T$, yaitu $(2,2)$.</li><li><strong>Latihan 1:</strong> Bentuk matriks translasi yang memindahkan setiap titik $5$ satuan ke kiri dan $2$ satuan ke atas.</li><li><strong>Latihan 2:</strong> Terapkan translasi $(-4,3)$ pada titik $(2,-1)$ dan tuliskan hasilnya dalam koordinat kartesius serta homogen.</li></ul>
<h4>Batas Cakupan</h4><p>Istilah geser pada subbab ini berarti translasi, yaitu perpindahan oleh satu vektor tetap, bukan shear yang mengubah bentuk dengan menggeser satu arah bergantung pada koordinat arah lain. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4><p>Translasi merupakan transformasi afin dan isometri bidang: jarak antartitik tetap, sedangkan posisi seluruh bangun berubah. Gagasan ini berkaitan dengan pembahasan transformasi afin dan isometri dalam LibreTexts 14.1 dan 7.4.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menukar tanda komponen translasi atau mengalikan matriks dari kanan pada vektor kolom. Periksa perubahan koordinat: geser ke kiri harus mengurangi koordinat $x$.</p>
</details>

<details>
<summary><h3>C. Contoh titik dua dimensi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan matriks homogen pada beberapa titik dan menunjukkan efek translasi terhadap suatu bangun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung bayangan titik-titik bidang dan membaca hasilnya sebagai titik atau bangun dalam koordinat kartesius.</p>
<h4>Poin bahasan</h4><ul><li>Perhitungan komponen hasil perkalian.</li><li>Translasi terhadap lebih dari satu titik.</li><li>Interpretasi bayangan titik dan segitiga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk titik $P_i=(x_i,y_i)$, gunakan $\tilde P_i=(x_i,y_i,1)^T$. Matriks translasi yang sama diterapkan pada setiap titik, sehingga semua titik berpindah oleh vektor yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk translasi $(p,q)$, hitung $T(p,q)\tilde P_i=(x_i+p,y_i+q,1)^T$ pada tiap titik. Setelah perkalian, baca dua komponen pertama sebagai koordinat bayangan. Jika titik-titik itu merupakan simpul bangun, hubungkan bayangannya dengan urutan yang sama seperti simpul asal.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Misalkan segitiga memiliki simpul $A=(0,1)$, $B=(2,1)$, dan $C=(1,3)$. Translasi $(2,-1)$ memakai $T=\begin{pmatrix}1&0&2\\0&1&-1\\0&0&1\end{pmatrix}$. Hasilnya $A'=(2,0)$, $B'=(4,0)$, dan $C'=(3,2)$, sebab setiap koordinat bertambah $(2,-1)$.</li><li><strong>Latihan 1:</strong> Translasi segitiga dengan simpul $(-1,0)$, $(1,0)$, dan $(0,2)$ oleh vektor $(-2,3)$. Tuliskan ketiga bayangannya.</li><li><strong>Latihan 2:</strong> Titik $P=(a,b)$ berpindah menjadi $P'=(a-3,b+4)$. Tulis matriks homogen translasi dan hitung bayangan $P=(2,-5)$.</li></ul>
<h4>Batas Cakupan</h4><p>Contoh hanya menuntut penerapan matriks pada titik yang koordinatnya diketahui atau dinyatakan secara simbolik. Pembuktian sifat bangun secara umum tidak menjadi sasaran utama. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4><p>Perhitungan pada simpul bangun menghubungkan representasi matriks dengan geometri transformasi: transformasi diterapkan pada titik, kemudian bentuk bayangannya dibaca dari kumpulan titik tersebut.</p>
<h4>Kesalahan umum</h4><p>Jangan menerapkan vektor translasi hanya pada satu simpul atau mengubah urutan simpul saat menuliskan bayangan. Untuk translasi, setiap simpul menerima tambahan koordinat yang sama.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberikan pemeriksaan aritmetika dan geometri untuk memastikan matriks serta bayangan titik sesuai dengan translasi yang dimaksud.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvalidasi matriks translasi, hasil perkalian, dan konsistensi perubahan koordinat tanpa mengulang seluruh uraian.</p>
<h4>Poin bahasan</h4><ul><li>Pemeriksaan bentuk matriks dan komponen homogen.</li><li>Pemeriksaan selisih koordinat sebelum dan sesudah transformasi.</li><li>Pemeriksaan jarak dan arah perpindahan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika $P=(x,y)$ dan $P'=(x',y')$ merupakan pasangan titik asal dan bayangan translasi, vektor perpindahannya adalah $P'-P=(x'-x,y'-y)$. Untuk translasi yang benar oleh $(p,q)$, vektor ini harus sama dengan $(p,q)$ bagi setiap titik.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa matriks berbentuk $\begin{pmatrix}1&0&p\\0&1&q\\0&0&1\end{pmatrix}$ dan bahwa komponen terakhir hasil tetap $1$. Lalu bandingkan $x'-x$ dengan $p$ dan $y'-y$ dengan $q$. Sebagai pemeriksaan tambahan, untuk dua titik $P,Q$ dan bayangannya $P',Q'$, pastikan $P'Q'=PQ$, sesuai sifat translasi sebagai isometri.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Klaim bahwa translasi $(1,3)$ membawa $(2,-1)$ ke $(3,2)$ benar karena $(3-2,2-(-1))=(1,3)$. Matriksnya memiliki baris terakhir $(0,0,1)$, dan untuk titik kedua apa pun selisih koordinatnya juga harus $(1,3)$.</li><li><strong>Latihan 1:</strong> Periksa apakah pemetaan $(4,2)\mapsto(1,5)$ dan $(0,-1)\mapsto(-3,2)$ merupakan translasi yang sama. Tentukan vektornya jika benar.</li><li><strong>Latihan 2:</strong> Sebuah matriks menghasilkan $(x',y',w')=(x+2,y-1,2)$. Jelaskan mengapa bentuk ini bukan hasil matriks translasi afin pada konvensi bab ini.</li></ul>
<h4>Batas Cakupan</h4><p>Pemeriksaan jarak digunakan sebagai verifikasi, bukan sebagai pengganti perhitungan matriks. Tidak dibahas pengujian numerik dengan galat pembulatan. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4><p>Pemeriksaan perpindahan tetap dan jarak mengaitkan bentuk aljabar matriks dengan sifat geometri translasi. Translasi termasuk isometri, sebagaimana kerangka umum isometri dalam LibreTexts 7.4.</p>
<h4>Kesalahan umum</h4><p>Kesamaan jarak satu pasang titik saja tidak cukup untuk membuktikan bahwa suatu pemetaan adalah translasi. Periksa juga bahwa semua titik mengalami vektor perpindahan yang sama dan matriks memiliki bentuk yang sesuai.</p>
</details>

<details>
<summary><h3>E. Menuliskan hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cara menyajikan matriks, langkah hitung, dan bayangan titik agar hasil dapat diperiksa dengan mudah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun jawaban transformasi homogen secara ringkas, dengan notasi dan urutan perkalian yang tidak ambigu.</p>
<h4>Poin bahasan</h4><ul><li>Penulisan vektor titik sebagai kolom homogen.</li><li>Penulisan matriks translasi dan perkalian.</li><li>Pelaporan bayangan dalam koordinat homogen dan kartesius.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gunakan $\tilde P=(x,y,1)^T$ untuk titik asal dan $\tilde P'=T(p,q)\tilde P$ untuk bayangannya. Simbol $P'$ menyatakan titik kartesius yang bersesuaian dengan dua komponen pertama $\tilde P'$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan jawaban dalam urutan: nyatakan vektor translasi, bentuk matriks $T(p,q)$, kalikan dengan vektor titik, lalu nyatakan kembali hasilnya sebagai titik kartesius. Untuk transformasi berurutan, tulis urutan perkalian secara eksplisit; transformasi yang dilakukan lebih dahulu berada lebih dekat dengan vektor titik. Akhiri dengan pemeriksaan singkat terhadap perubahan koordinat.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk menggeser $P=(3,0)$ oleh $(-2,4)$, tulis $\tilde P=(3,0,1)^T$ dan $T=\begin{pmatrix}1&0&-2\\0&1&4\\0&0&1\end{pmatrix}$. Maka $\tilde P'=T\tilde P=(1,4,1)^T$, sehingga $P'=(1,4)$. Selisihnya $P'-P=(-2,4)$, sesuai vektor translasi.</li><li><strong>Latihan 1:</strong> Sajikan secara lengkap hasil translasi titik $(5,-2)$ oleh $(0,3)$, termasuk matriks, perkalian, dan titik bayangan.</li><li><strong>Latihan 2:</strong> Translasi $(1,2)$ dilakukan lebih dahulu, kemudian translasi $(-3,0)$. Tuliskan hasil kali matriks dalam urutan yang benar dan tentukan vektor translasi gabungannya.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini berfokus pada format jawaban untuk translasi homogen; notasi matriks bagi rotasi, refleksi, dan transformasi komposit umum hanya disentuh jika diperlukan untuk menunjukkan urutan operasi. (Rujukan utama: Petrunin (2021, LibreTexts 14.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4><p>Penulisan yang konsisten menyiapkan pembaca untuk menggabungkan transformasi afin melalui perkalian matriks. Komposisi transformasi dan kajian simetri merupakan konteks lebih luas dalam geometri transformasi, termasuk Martin (1982) dan pembahasan grup dihedral LibreTexts 3.3.</p>
<h4>Kesalahan umum</h4><p>Hindari menuliskan hanya koordinat akhir tanpa menunjukkan translasi yang digunakan, menghilangkan komponen homogen sebelum perkalian, atau membalik urutan matriks pada komposisi. Pastikan satuan koordinat dan tanda translasi konsisten dari awal hingga akhir.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Transformasi konformal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transformasi bidang yang mempertahankan besar sudut lokal, dengan perhatian pada rotasi, dilatasi, inversi, dan komposisi. Pembahasan dibatasi pada rumus, domain, dan pemeriksaan sifat; tidak mencakup teori analisis kompleks secara mendalam.</p>

<details>
<summary><h3>A. Sudut tetap</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan arti konformal melalui perilaku sudut di sekitar titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kapan transformasi mempertahankan besar sudut antara kurva yang berpotongan, serta membedakan pelestarian besar sudut dari pelestarian panjang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut antara dua kurva diukur dari garis singgungnya pada titik potong.</li>
<li>Transformasi konformal mempertahankan besar sudut lokal pada titik-titik tempat transformasi terdefinisi dan turunannya tidak degenerat.</li>
<li>Transformasi dapat mempertahankan besar sudut tetapi mengubah panjang dan luas.</li>
<li>Konformal langsung mempertahankan orientasi, sedangkan konformal tak langsung membalik orientasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $F$ transformasi bidang yang terdiferensialkan di sekitar $p$. Untuk dua kurva halus yang berpotongan di $p$ dengan vektor singgung tak nol $u$ dan $v$, sudutnya adalah sudut antara $u$ dan $v$. Transformasi disebut konformal di $p$ jika sudut antara arah singgung hasil, $DF_p(u)$ dan $DF_p(v)$, sama besar dengan sudut semula untuk semua pasangan arah. Syarat lokal yang cukup dan perlu bagi transformasi terdiferensialkan dengan turunan invertibel ialah $DF_p=\lambda Q$, dengan $\lambda>0$ dan $Q$ matriks ortogonal. Jika $\det Q>0$, orientasi dipertahankan; jika $\det Q<0$, orientasi dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa kekonformalan secara lokal, hitung matriks Jacobian $DF_p$, lalu uji apakah kolom-kolomnya saling tegak lurus dan memiliki panjang sama. Secara ekuivalen, $DF_p^{\,T}DF_p=\lambda^2 I$ untuk suatu $\lambda>0$. Faktor $\lambda$ menyatakan perubahan skala lokal, bukan faktor yang harus sama di semua titik. Jika $\lambda=0$, turunan tidak invertibel dan uji sudut lokal tidak berlaku di titik tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $F(x,y)=(2x,2y)$, $DF=2I$ sehingga $DF^TDF=4I$. Transformasi ini konformal, mempertahankan orientasi, dan menggandakan panjang. Untuk $G(x,y)=(2x,y)$, $DG^TDG=\begin{pmatrix}4&0\\0&1\end{pmatrix}$, bukan kelipatan $I$; maka sudut umumnya tidak dipertahankan.</li>
<li><strong>Latihan 1:</strong> Uji apakah $H(x,y)=(-y,x)$ konformal. Tentukan faktor skala dan orientasinya.</li>
<li><strong>Latihan 2:</strong> Untuk $K(x,y)=(x,3y)$, periksa sudut antara vektor $(1,0)$ dan $(1,1)$ sebelum dan sesudah transformasi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Definisi menggunakan turunan pertama dan berlaku lokal pada titik reguler. Teorema analitik kompleks yang menghubungkan fungsi holomorfik dengan pemetaan konformal tidak dibuktikan di sini. (Rujukan utama: Orloff (2023, LibreTexts 11.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4>
<p>Uji Jacobian menjadi dasar untuk memeriksa rotasi, dilatasi, dan inversi pada subbab berikutnya. Pembahasan transformasi dan isometri dalam LibreTexts memberi konteks untuk membedakan pelestarian sudut dari pelestarian jarak.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap transformasi yang mempertahankan sudut juga mempertahankan panjang; menguji satu pasangan arah saja; atau menyebut transformasi konformal di titik ketika turunannya singular.</p>
</details>

<details>
<summary><h3>B. Contoh rotasi dan dilatasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan rotasi dan dilatasi sebagai contoh konformal dengan faktor skala yang mudah dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan rumus rotasi dan dilatasi, menentukan pusat, faktor skala, orientasi, serta efeknya terhadap sudut, panjang, dan luas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rotasi berpusat di titik asal dinyatakan dengan matriks ortogonal berorientasi positif.</li>
<li>Dilatasi berpusat di titik asal mengalikan semua vektor posisi dengan faktor skala.</li>
<li>Rotasi dan dilatasi dapat digabungkan; komposisinya tetap mempertahankan sudut.</li>
<li>Jika skala panjang adalah $s$, faktor perubahan luas adalah $s^2$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rotasi sudut $\theta$ terhadap titik asal ialah $R_\theta(x,y)=(x\cos\theta-y\sin\theta,\ x\sin\theta+y\cos\theta)$. Dilatasi berfaktor $s>0$ ialah $D_s(x,y)=(sx,sy)$. Bentuk gabungannya $F(x)=sR_\theta x$ memiliki skala panjang $s$ dan mempertahankan orientasi. Untuk pusat $c$, rumusnya menjadi $F(x)=c+sR_\theta(x-c)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matriks rotasi adalah $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$, dengan $R_\theta^TR_\theta=I$ dan $\det R_\theta=1$. Matriks gabungan $sR_\theta$ memenuhi $(sR_\theta)^T(sR_\theta)=s^2I$. Untuk menghitung bayangan terhadap pusat $c$, kurangi dahulu koordinat titik dengan $c$, terapkan rotasi dan skala, lalu tambahkan kembali $c$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Rotasikan $P=(1,2)$ sebesar $90^\circ$ berlawanan arah jarum jam, lalu dilatasikan dengan $s=2$ terhadap titik asal. Karena $R_{90^\circ}(1,2)=(-2,1)$, bayangannya ialah $(-4,2)$. Panjang setiap ruas menjadi dua kali dan luas setiap bangun menjadi empat kali.</li>
<li><strong>Latihan 1:</strong> Terapkan rotasi $180^\circ$ berpusat di $c=(1,-1)$ pada titik $P=(4,2)$. Nyatakan hasilnya dan jelaskan mengapa jarak ke pusat tetap.</li>
<li><strong>Latihan 2:</strong> Tentukan bayangan segitiga dengan titik sudut $(0,0)$, $(1,0)$, dan $(0,1)$ oleh $F(x)=3R_{30^\circ}x$. Berapa faktor perubahan panjang dan luas?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada transformasi bidang Euclidean dengan pusat tetap dan skala positif. Dilatasi berfaktor negatif dapat ditulis sebagai dilatasi positif disertai rotasi $180^\circ$. (Rujukan utama: Orloff (2023, LibreTexts 11.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4>
<p>Rotasi dan dilatasi merupakan isometri dan transformasi kesebangunan jika faktor skalanya satu atau positif. Sifat komposisi transformasi menjadi landasan penyusunan tabel pada Subbab E; pembahasan grup dihedral dalam LibreTexts memberi latar bagi komposisi simetri.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah tanda salah satu koordinat saat merotasi; menerapkan rumus pusat asal pada rotasi berpusat lain tanpa translasi; atau menggunakan $s$ sebagai faktor luas, padahal faktor luasnya $s^2$.</p>
</details>

<details>
<summary><h3>C. Contoh inversi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan inversi lingkaran, termasuk domain, efek pada jarak dari pusat, dan perilaku sudut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung bayangan titik oleh inversi, mengenali titik tetap dan lingkaran tetap, serta menjelaskan mengapa inversi mempertahankan besar sudut tetapi membalik orientasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inversi berpusat di $O$ dengan jari-jari $r$ menempatkan bayangan pada sinar yang sama dari $O$.</li>
<li>Hasil kali jarak titik dan bayangannya dari pusat adalah $r^2$.</li>
<li>Inversi tidak terdefinisi di pusat; titik pada lingkaran inversi tetap.</li>
<li>Inversi mempertahankan besar sudut lokal secara tak langsung pada domainnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $x\in\mathbb R^2\setminus\{0\}$, inversi berjari-jari $r>0$ terhadap lingkaran berpusat di asal didefinisikan oleh $I_r(x)=\dfrac{r^2x}{\|x\|^2}$. Jika $x$ berjarak $\rho$ dari pusat, bayangannya berjarak $r^2/\rho$ pada sinar yang sama. Inversi bersifat involutif: $I_r(I_r(x))=x$ untuk $x\ne0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk titik $x=(a,b)$, hitung $q=a^2+b^2$, lalu gunakan $I_r(a,b)=\left(\dfrac{r^2a}{q},\dfrac{r^2b}{q}\right)$, dengan syarat $q\ne0$. Turunannya ialah $DI_r(x)=\dfrac{r^2}{\|x\|^2}\left(I-2\dfrac{xx^T}{\|x\|^2}\right)$. Matriks dalam kurung adalah refleksi terhadap arah yang tegak lurus $x$; karena itu turunannya merupakan skala kali refleksi dan membalik orientasi, sementara mempertahankan besar sudut.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $r=2$ dan $P=(1,1)$, $\|P\|^2=2$, sehingga $I_2(P)=\left(\dfrac{4}{2},\dfrac{4}{2}\right)=(2,2)$. Jarak awal dari pusat ialah $\sqrt2$, sedangkan jarak bayangan ialah $2\sqrt2$; hasil kalinya $4=r^2$.</li>
<li><strong>Latihan 1:</strong> Hitung inversi berjari-jari $3$ terhadap titik $(0,2)$ dan $(3,0)$. Identifikasi titik yang tetap.</li>
<li><strong>Latihan 2:</strong> Tunjukkan dengan substitusi bahwa menerapkan $I_r$ dua kali mengembalikan setiap titik bukan pusat ke posisi semula.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Inversi dibahas pada bidang Euclidean tanpa menambahkan titik di tak hingga. Pernyataan konformal berlaku secara lokal di titik selain pusat, tempat turunannya terdefinisi dan invertibel. (Rujukan utama: Orloff (2023, LibreTexts 11.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4>
<p>Inversi memperluas kumpulan contoh konformal di luar transformasi afin, seperti rotasi dan dilatasi. Rumusnya mendukung pemeriksaan langsung pada Subbab D dan memberi bahan tambahan untuk menguji komposisi transformasi.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan vektor dengan $r^2/\|x\|$ alih-alih $r^2/\|x\|^2$; menganggap pusat memiliki bayangan berhingga; atau mengira inversi mempertahankan orientasi karena besar sudut tetap.</p>
</details>

<details>
<summary><h3>D. Memeriksa sifat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyediakan prosedur pemeriksaan sistematis untuk sudut, orientasi, titik tetap, dan perubahan panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji sifat transformasi dari rumus atau Jacobian tanpa menyimpulkan sifat global hanya dari satu contoh titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa domain dan titik tempat transformasi tidak terdefinisi.</li>
<li>Gunakan Jacobian untuk memeriksa skala lokal, pelestarian sudut, dan orientasi.</li>
<li>Gunakan persamaan $F(x)=x$ untuk mencari titik tetap.</li>
<li>Bedakan sifat lokal dari sifat global, seperti injektivitas dan surjektivitas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jacobian $DF_p$ adalah matriks turunan transformasi di titik $p$. Untuk turunan invertibel, bentuk $DF_p=\lambda Q$ dengan $\lambda>0$ dan $Q^TQ=I$ merupakan uji konformal lokal. Determinan positif menandakan orientasi dipertahankan, sedangkan determinan negatif menandakan orientasi dibalik. Titik tetap ialah titik $p$ yang memenuhi $F(p)=p$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan pemeriksaan berikut: tentukan domain; hitung $DF_p$; uji $DF_p^TDF_p=\lambda^2I$; periksa tanda $\det DF_p$; lalu selesaikan $F(p)=p$ jika titik tetap diperlukan. Untuk menguji pelestarian jarak secara global, bandingkan $\|F(p)-F(q)\|$ dengan $\|p-q\|$ untuk pasangan titik umum. Untuk transformasi nonlinear, faktor skala lokal boleh berubah menurut posisi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $F(x,y)=(x-y,x+y)$. Jacobian-nya $\begin{pmatrix}1&-1\\1&1\end{pmatrix}$ dan $DF^TDF=2I$, sehingga $F$ konformal dengan skala lokal $\sqrt2$. Determinannya $2>0$, jadi orientasi dipertahankan. Persamaan titik tetap memberi $x-y=x$ dan $x+y=y$, sehingga $x=y=0$.</li>
<li><strong>Latihan 1:</strong> Periksa kekonformalan dan orientasi $G(x,y)=(x+y,x-y)$. Tentukan faktor skala lokalnya.</li>
<li><strong>Latihan 2:</strong> Untuk $H(x,y)=(x^2-y^2,2xy)$, hitung Jacobian dan uji syarat konformal di titik $(1,0)$ serta $(0,0)$. Jelaskan perbedaan hasil pada kedua titik.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Prosedur ini memeriksa sifat diferensial lokal dan beberapa sifat aljabar dasar. Pemeriksaan lokal tidak dengan sendirinya membuktikan bahwa transformasi merupakan pemetaan satu-satu atau onto pada seluruh domain. (Rujukan utama: Orloff (2023, LibreTexts 11.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4>
<p>Uji yang sama dapat diterapkan pada rotasi dan dilatasi serta pada inversi di titik regulernya. Perspektif ini menghubungkan isometri, transformasi afin, dan pemetaan konformal tanpa menyamakan sifat-sifatnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap determinan positif sudah cukup untuk menyimpulkan konformal; lupa menguji kesamaan panjang kolom Jacobian; atau menguji titik tetap dengan menyelesaikan hanya salah satu persamaan koordinat.</p>
</details>

<details>
<summary><h3>E. Latihan menyusun tabel komposisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pencatatan komposisi transformasi secara konsisten melalui rumus dan tabel hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tabel komposisi untuk himpunan transformasi terbatas, menentukan identitas dan invers, serta memeriksa apakah hasil komposisi tetap berada dalam himpunan yang dipilih.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi $F\circ G$ berarti menerapkan $G$ terlebih dahulu, kemudian $F$.</li>
<li>Komposisi transformasi asosiatif, tetapi urutan faktor umumnya berpengaruh.</li>
<li>Tabel harus memuat hasil komposisi untuk setiap pasangan anggota himpunan.</li>
<li>Penutupan, identitas, dan invers menentukan apakah himpunan tersebut membentuk grup.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk transformasi $F$ dan $G$, komposisi didefinisikan oleh $(F\circ G)(x)=F(G(x))$. Identitas $e$ memenuhi $e\circ F=F\circ e=F$, sedangkan invers $F^{-1}$ memenuhi $F^{-1}\circ F=F\circ F^{-1}=e$. Tabel komposisi mencatat hasil operasi pada setiap pasangan berurutan; baris menyatakan transformasi di luar dan kolom transformasi di dalam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyusun tabel, tetapkan dahulu himpunan transformasi dan aturan komposisinya. Pilih rumus eksplisit untuk setiap anggota, hitung $F(G(x))$, lalu sederhanakan hingga cocok dengan salah satu anggota himpunan. Jika tidak cocok, himpunan itu tidak tertutup terhadap komposisi. Untuk matriks, gunakan $[F\circ G]=[F][G]$; urutan perkalian tidak boleh dibalik. Setelah tabel lengkap, periksa identitas dan cari pasangan yang hasilnya identitas.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil himpunan transformasi pada bidang kompleks $\{f_1,f_2,f_3,f_4\}$, dengan $f_1(z)=z$, $f_2(z)=2z$, $f_3(z)=iz$, dan $f_4(z)=2iz$. Masing-masing merupakan transformasi konformal karena turunannya tidak nol: $f_1'(z)=1$, $f_2'(z)=2$, $f_3'(z)=i$, dan $f_4'(z)=2i$. Sebagai contoh, $f_3\circ f_2(z)=2iz=f_4(z)$, tetapi $f_2\circ f_2(z)=4z$, yang tidak termasuk dalam himpunan tersebut. Jadi, himpunan ini tidak tertutup terhadap komposisi dan tidak membentuk grup. Saat menyusun tabel, tandai hasil komposisi yang tidak berada dalam himpunan, alih-alih menganggapnya sebagai salah satu anggotanya.</li>
<li><strong>Latihan 1:</strong> Tambahkan refleksi $s(x,y)=(x,-y)$ pada himpunan $\{e,r,r^2,r^3\}$. Hitung $s\circ r$ dan $r\circ s$, lalu tentukan apakah keduanya sama.</li>
<li><strong>Latihan 2:</strong> Susun tabel komposisi untuk $\{e,s\}$ dengan $s(x,y)=(x,-y)$. Periksa penutupan, identitas, dan invers setiap anggota.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Latihan tabel menggunakan himpunan transformasi berhingga yang dinyatakan secara eksplisit. Tabel tidak mencakup seluruh transformasi konformal bidang, yang membentuk keluarga jauh lebih besar dan dapat memiliki domain berbeda. (Rujukan utama: Orloff (2023, LibreTexts 11.1); ETH Zurich (2023)).</p>
<h4>Keterkaitan</h4>
<p>Komposisi menghubungkan rumus transformasi dengan struktur simetri. Tabel rotasi dan refleksi menjadi contoh grup dihedral yang dibahas dalam materi LibreTexts tentang grup dihedral dan grup wallpaper; cakupan bab ini berhenti pada perhitungan tabel sederhana.</p>
<h4>Kesalahan umum</h4>
<p>Membaca urutan komposisi terbalik; mencampuradukkan pangkat $r^k$ dengan perkalian skalar; atau mengisi tabel dengan transformasi yang tampak serupa tanpa membuktikan kesamaan rumusnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Isometri dan klasifikasinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas isometri pada bidang Euclidean, cara mengenali empat jenis utamanya, serta cara memeriksa apakah himpunan transformasi membentuk grup. Cakupan dibatasi pada transformasi bidang dan contoh elementer; klasifikasi menggunakan koordinat dan tidak mengembangkan teori grup ruang atau wallpaper secara mendalam.</p>

<details>
<summary><h3>A. Jarak tetap</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan definisi isometri dan sifat dasar yang dipakai dalam klasifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan isometri secara tepat, membedakannya dari transformasi yang sekadar mempertahankan bentuk secara lokal, dan menggunakan jarak untuk menguji transformasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jarak Euclidean dan pemetaan bidang.</li>
<li>Injektivitas, surjektivitas, serta pelestarian panjang ruas.</li>
<li>Representasi koordinat isometri sebagai bagian dari transformasi afin.</li>
<li>Invariansi sudut dan luas sebagai akibat, bukan definisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bidang Euclidean ditulis $\mathbb{R}^2$ dengan jarak $d(P,Q)=\|P-Q\|$. Pemetaan $f:\mathbb{R}^2\to\mathbb{R}^2$ disebut isometri jika $d(f(P),f(Q))=d(P,Q)$ untuk setiap $P,Q\in\mathbb{R}^2$. Isometri selalu injektif: jika $f(P)=f(Q)$, maka $d(P,Q)=0$, sehingga $P=Q$. Dalam bab ini transformasi bidang dianggap bijektif; klasifikasi yang digunakan berlaku bagi isometri bijektif pada seluruh bidang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap isometri bidang dapat ditulis $f(x)=Ax+b$, dengan $A^TA=I$ dan $b\in\mathbb{R}^2$. Syarat ortogonal tersebut setara dengan $\|A(x-y)\|=\|x-y\|$, sehingga $f$ mempertahankan semua jarak. Sebaliknya, pelestarian jarak pada seluruh bidang menghasilkan bentuk afin tersebut. Untuk menguji suatu rumus: ambil $x,y$, hitung $f(x)-f(y)$, lalu periksa apakah normanya sama dengan $\|x-y\|$. Determinan $A$ bernilai $1$ atau $-1$: nilai $1$ mempertahankan orientasi, sedangkan nilai $-1$ membalik orientasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $f(x,y)=(x+3,y-2)$, selisih citra dua titik sama dengan selisih asalnya. Jadi $\|f(P)-f(Q)\|=\|P-Q\|$ dan $f$ adalah isometri.</li>
<li><strong>Latihan 1:</strong> Uji apakah $g(x,y)=(2x,y)$ isometri dengan membandingkan jarak dua titik yang dipilih sendiri.</li>
<li><strong>Latihan 2:</strong> Buktikan bahwa isometri bijektif memiliki invers yang juga isometri.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Tidak dibahas pemetaan yang hanya mempertahankan jarak pada sebagian domain, isometri ruang berdimensi lebih tinggi, ataupun pembuktian lengkap teorema fundamental geometri Euclidean. (Rujukan utama: SUNY Schenectady (2023, LibreTexts 7.4); Fitch (2022, LibreTexts 4.1)).</p>
<h4>Keterkaitan</h4>
<p>Definisi ini menjadi dasar pengelompokan pada subbab B sampai D. Bentuk matriks ortogonal juga menghubungkan isometri dengan transformasi afin (LibreTexts, 14.1) dan pembahasan isometri (LibreTexts, 7.4; Martin, 1982).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu contoh jarak yang tetap sudah membuktikan isometri; syarat harus berlaku untuk setiap pasangan titik. Pelestarian panjang juga tidak sama dengan pelestarian orientasi.</p>
</details>

<details>
<summary><h3>B. Translasi dan rotasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan rumus, parameter, dan pengujian dasar bagi isometri yang mempertahankan orientasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung citra titik oleh translasi dan rotasi, menentukan titik tetap, serta mengenali rotasi sebagai transformasi dengan pusat tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Translasi oleh vektor dan sifat komposisinya.</li>
<li>Rotasi terhadap titik asal dan terhadap pusat umum.</li>
<li>Matriks rotasi, sudut, pusat, serta orientasi.</li>
<li>Perbedaan translasi nonnol dan rotasi nonidentitas dari segi titik tetap.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Translasi oleh $v=(a,b)$ ialah $T_v(x)=x+v$. Rotasi berpusat di $c$ dengan sudut $\theta$ ialah $R_{c,\theta}(x)=c+Q_\theta(x-c)$, dengan $Q_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$. Sudut positif diukur berlawanan arah jarum jam. Identitas adalah translasi oleh vektor nol, atau rotasi dengan sudut kelipatan $2\pi$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk translasi, $T_v(P)-T_v(Q)=P-Q$ dan $T_u\circ T_v=T_{u+v}$. Untuk rotasi berpusat di asal, kalikan koordinat dengan $Q_\theta$; untuk pusat $c$, kurangi $c$, rotasikan, lalu tambahkan kembali $c$. Matriks ini memenuhi $Q_\theta^TQ_\theta=I$ dan $\det Q_\theta=1$. Translasi nonnol tidak memiliki titik tetap. Rotasi dengan $\theta\not\equiv0\pmod{2\pi}$ memiliki tepat satu titik tetap, yaitu pusatnya. Setiap isometri bidang yang mempertahankan orientasi adalah translasi atau rotasi, termasuk identitas sebagai kasus batas.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Rotasi titik $P=(3,1)$ sebesar $90^\circ$ berpusat di $c=(1,1)$. Vektor relatifnya $(2,0)$ berubah menjadi $(0,2)$, sehingga citra $P'=(1,3)$. Jarak ke pusat tetap $2$.</li>
<li><strong>Latihan 1:</strong> Tentukan citra $(-1,4)$ oleh translasi $T_{(5,-2)}$, lalu verifikasi bahwa jarak ke $(0,0)$ tidak harus tetap.</li>
<li><strong>Latihan 2:</strong> Tentukan citra $(2,0)$ oleh rotasi $180^\circ$ berpusat di $(1,1)$, dan periksa jarak titik itu terhadap pusat sebelum dan sesudah transformasi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Rotasi dibahas dalam bidang Euclidean dengan sudut dalam radian atau derajat. Tidak dibahas interpolasi gerak, rotasi dalam ruang tiga dimensi, ataupun konstruksi geometris pusat dari data yang tidak lengkap. (Rujukan utama: SUNY Schenectady (2023, LibreTexts 7.4); Fitch (2022, LibreTexts 4.1)).</p>
<h4>Keterkaitan</h4>
<p>Translasi dan rotasi membentuk kelas isometri yang mempertahankan orientasi. Komposisi dan inversnya menjadi bahan pengujian grup pada subbab E; rotasi berorde hingga juga terkait dengan grup dihedral (LibreTexts, 3.3).</p>
<h4>Kesalahan umum</h4>
<p>Memutar koordinat terhadap asal ketika pusat rotasi bukan asal, atau menggunakan tanda sudut yang tidak konsisten. Translasi nonnol tidak mempunyai pusat rotasi tetap.</p>
</details>

<details>
<summary><h3>C. Refleksi dan geser cermin</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan refleksi dari refleksi geser melalui garis sumbu, komponen translasi, dan titik tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung refleksi terhadap garis, menyusun refleksi geser, dan mengenali pembalikan orientasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Refleksi terhadap garis sebagai transformasi ortogonal dengan determinan $-1$.</li>
<li>Refleksi pada sumbu koordinat dan garis umum.</li>
<li>Refleksi geser sebagai refleksi diikuti translasi sejajar sumbu.</li>
<li>Titik tetap sebagai pembeda refleksi dan refleksi geser.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Refleksi terhadap garis $L$ memetakan setiap titik ke bayangan cermin pada sisi berlawanan; garis $L$ menjadi himpunan titik tetap. Refleksi geser ialah komposisi refleksi terhadap $L$ dengan translasi sejajar $L$. Jika $L$ adalah sumbu-$x$, refleksi ialah $S(x,y)=(x,-y)$; refleksi geser dengan vektor $(a,0)$ ialah $G(x,y)=(x+a,-y)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Refleksi terhadap garis melalui titik $p$ dengan vektor normal satuan $n$ diberikan oleh $S(x)=x-2((x-p)\cdot n)n$. Rumus ini mengubah tanda komponen tegak lurus garis dan mempertahankan komponen sejajar. Untuk refleksi geser, lakukan refleksi lalu translasi sejajar garis. Pada contoh sumbu-$x$, $G^2(x,y)=(x+2a,y)$: kuadratnya translasi sejajar sumbu. Jika $a=0$, transformasi adalah refleksi dan memiliki seluruh garis sebagai titik tetap; jika $a\ne0$, refleksi geser tidak memiliki titik tetap. Keduanya membalik orientasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Refleksi $P=(2,3)$ terhadap garis $y=0$ memberi $(2,-3)$. Dengan geser $(4,0)$ sesudahnya, citranya menjadi $(6,-3)$. Pengulangan menghasilkan $(10,3)$, sama dengan translasi $(8,0)$ pada titik asal.</li>
<li><strong>Latihan 1:</strong> Gunakan rumus normal untuk merefleksikan $(3,1)$ terhadap garis $x=0$.</li>
<li><strong>Latihan 2:</strong> Untuk $G(x,y)=(x-2,-y)$, tentukan $G^2$ dan jelaskan mengapa $G$ tidak memiliki titik tetap.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Refleksi dibatasi pada garis lurus di bidang. Tidak dibahas refleksi terhadap kurva, transformasi antiruang, atau pola wallpaper sebagai klasifikasi lengkap. (Rujukan utama: SUNY Schenectady (2023, LibreTexts 7.4); Fitch (2022, LibreTexts 4.1)).</p>
<h4>Keterkaitan</h4>
<p>Refleksi dan refleksi geser adalah dua kemungkinan pembalikan orientasi dalam klasifikasi isometri bidang. Komposisi refleksi juga dapat menghasilkan rotasi atau translasi, gagasan penting dalam simetri dan grup dihedral (LibreTexts, 3.3 dan 12.2; Martin, 1982).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua isometri yang membalik orientasi adalah refleksi. Refleksi geser juga membalik orientasi, tetapi tidak memiliki titik tetap bila komponen gesernya tidak nol.</p>
</details>

<details>
<summary><h3>D. Contoh pengelompokan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengklasifikasikan transformasi dengan memeriksa bagian linear, determinan, dan titik tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan bentuk koordinat untuk menentukan jenis isometri tanpa hanya mengandalkan gambar atau dugaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah klasifikasi transformasi afin $f(x)=Ax+b$.</li>
<li>Penggunaan determinan untuk mengenali perilaku orientasi.</li>
<li>Persamaan titik tetap dan interpretasi solusinya.</li>
<li>Contoh rotasi, refleksi, translasi, dan refleksi geser.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk isometri afin, $A$ adalah matriks ortogonal dan $b$ vektor translasi. Titik tetap memenuhi $(I-A)x=b$. Jika $\det A=1$, transformasi mempertahankan orientasi dan merupakan translasi atau rotasi. Jika $\det A=-1$, transformasi membalik orientasi dan merupakan refleksi atau refleksi geser.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengelompokkan $f(x)=Ax+b$: pertama periksa $A^TA=I$; bila gagal, $f$ bukan isometri. Kedua hitung $\det A$. Jika nilainya $1$, selesaikan $(I-A)x=b$: tidak ada solusi menandakan translasi nonnol; satu solusi menandakan rotasi berpusat pada solusi itu; identitas diperiksa terpisah. Jika determinan $-1$, solusi berupa satu garis menandakan refleksi; tidak adanya solusi menandakan refleksi geser. Dalam dua dimensi, matriks ortogonal dengan determinan $-1$ memiliki arah sejajar garis sumbu yang tetap oleh bagian linearnya, sehingga komponen $b$ dapat diuraikan menjadi komponen sejajar dan tegak lurus sumbu tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $f(x,y)=(y+2,x+2)$. Matriks linear $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ ortogonal dan berdeterminan $-1$. Persamaan titik tetap memberi $x=y+2$ dan $y=x+2$, yang tidak konsisten. Maka $f$ adalah refleksi geser, bukan refleksi. Memang, ia merupakan refleksi terhadap $y=x$ disusul translasi $(2,2)$ sejajar garis itu.</li>
<li><strong>Latihan 1:</strong> Klasifikasikan $f(x,y)=(-y+1,x+2)$ dengan memeriksa determinan dan menyelesaikan persamaan titik tetap.</li>
<li><strong>Latihan 2:</strong> Klasifikasikan $g(x,y)=(x+3,-y+4)$ dan tentukan garis refleksi atau arah gesernya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Prosedur ini mengasumsikan bahwa pemetaan sudah ditulis dalam bentuk afin dan bahwa matriksnya dapat diuji secara eksak. Pengolahan data numerik dengan galat pembulatan tidak dibahas. (Rujukan utama: SUNY Schenectady (2023, LibreTexts 7.4); Fitch (2022, LibreTexts 4.1)).</p>
<h4>Keterkaitan</h4>
<p>Pengelompokan menyatukan definisi jarak tetap dengan empat jenis isometri yang diperkenalkan sebelumnya. Kerangka koordinat ini sejalan dengan sudut pandang transformasi afin, tetapi syarat ortogonal membatasi bagian linear agar panjang tetap terjaga (LibreTexts, 7.4 dan 14.1).</p>
<h4>Kesalahan umum</h4>
<p>Memakai determinan tanpa menguji ortogonalitas, atau menyimpulkan jenis transformasi hanya dari determinan. Determinan membedakan orientasi, tetapi persamaan titik tetap diperlukan untuk membedakan translasi dari rotasi dan refleksi dari refleksi geser.</p>
</details>

<details>
<summary><h3>E. Memeriksa sifat grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi uji langsung untuk memastikan himpunan isometri tertentu merupakan grup terhadap komposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa tertutup, asosiatif, identitas, dan invers pada himpunan transformasi, serta menghubungkan isometri dengan konsep simetri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operasi grup berupa komposisi pemetaan.</li>
<li>Empat aksioma grup dan pemeriksaan pada himpunan yang diberikan.</li>
<li>Rumus komposisi serta invers bagi transformasi afin.</li>
<li>Contoh grup rotasi dan peringatan tentang himpunan yang tidak tertutup.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan transformasi $G$ membentuk grup terhadap komposisi jika tertutup, komposisi asosiatif, memuat identitas, dan setiap unsurnya memiliki invers di $G$. Asosiativitas berlaku bagi semua pemetaan: $(f\circ g)\circ h=f\circ(g\circ h)$. Grup isometri suatu bangun adalah himpunan isometri yang memetakan bangun itu tepat ke dirinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk transformasi afin $f(x)=Ax+b$ dan $g(x)=Cx+d$, diperoleh $(f\circ g)(x)=ACx+Ad+b$. Jika $A$ ortogonal, inversnya $f^{-1}(x)=A^T(x-b)$. Untuk menguji calon grup, tentukan operasi terlebih dahulu; lalu periksa tertutup, identitas, dan invers di dalam himpunan yang sama. Asosiativitas dapat dirujuk dari komposisi fungsi. Jika unsur dinyatakan dengan pangkat suatu rotasi $r$, cek bahwa pangkat yang muncul tetap berada dalam himpunan. Grup rotasi beraturan berorde $n$ ialah $\{I,r,\ldots,r^{n-1}\}$ dengan $r^n=I$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Rotasi $r$ sebesar $90^\circ$ terhadap asal memenuhi $r^4=I$. Himpunan $\{I,r,r^2,r^3\}$ tertutup karena $r^i\circ r^j=r^{i+j}$ dan pangkat dapat direduksi modulo $4$. Identitasnya $I$ dan invers $r^k$ ialah $r^{4-k}$, dengan $r^0=I$.</li>
<li><strong>Latihan 1:</strong> Apakah $\{I,T_{(1,0)}\}$ grup terhadap komposisi? Periksa khususnya ketertutupan dan invers.</li>
<li><strong>Latihan 2:</strong> Untuk persegi, tuliskan empat rotasi simetrinya dan tentukan invers setiap rotasi. Jelaskan mengapa himpunan rotasi saja tertutup.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokusnya grup hingga atau contoh sederhana dari transformasi bidang. Tidak dibahas teori grup abstrak secara mendalam, aksi grup, presentasi grup, atau klasifikasi lengkap grup wallpaper. (Rujukan utama: SUNY Schenectady (2023, LibreTexts 7.4); Fitch (2022, LibreTexts 4.1)).</p>
<h4>Keterkaitan</h4>
<p>Simetri bangun merupakan isometri yang mempertahankan bangun, sehingga komposisi dan inversnya memberi struktur grup. Grup simetri poligon beraturan mengarah ke grup dihedral; pembahasan ini melengkapi pengantar simetri wallpaper tanpa mengklasifikasikan pola bidang (LibreTexts, 3.3 dan 12.2; Martin, 1982).</p>
<h4>Kesalahan umum</h4>
<p>Menguji hanya bahwa setiap unsur adalah isometri, lalu menyimpulkan himpunannya grup. Himpunan itu tetap harus tertutup dan memuat invers; misalnya dua translasi yang dipilih sembarang belum tentu membentuk himpunan tertutup yang diberikan.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Klasifikasi simetri bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan simetri isometrik pada pola yang berulang sepanjang satu arah atau dua arah. Fokusnya ialah mengenali translasi, refleksi, rotasi, dan refleksi geser, lalu menyatakan simetri yang ditemukan; klasifikasi rinci semua pola bidang tidak dibahas. Kerangka transformasi dan isometri mengikuti Martin (1982) serta LibreTexts, bagian 4.1, 7.4, dan 12.2.</p>

<details>
<summary><h3>A. Tujuh jenis pita</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengelompokkan pola pita berdasarkan isometri yang mempertahankan pola dan arah periodenya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi tujuh kelompok simetri pita dari simetri dasar yang dimilikinya, bukan hanya dari tampilan motifnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pita adalah pola bidang dengan satu arah translasi periodik dan pola yang terbatas pada arah melintang.</li>
<li>Setiap kelompok memuat translasi sepanjang pita; kelompok lain dapat pula memuat refleksi, rotasi setengah putaran, atau refleksi geser.</li>
<li>Notasi internasional yang lazim untuk tujuh kelompok ialah $p1$, $p11g$, $p1m1$, $p11m$, $p2$, $p2mg$, dan $p2mm$. Notasi ini melengkapi deskripsi verbal, bukan menggantikannya.</li>
<li>Refleksi geser adalah komposisi refleksi terhadap garis dan translasi sejajar garis tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $F\subset\mathbb{R}^2$ adalah himpunan titik atau motif pola pita. Grup simetrinya ialah $G(F)=\{g:g(F)=F,\ g\text{ isometri bidang}\}$. Translasi dasar $T_v(x)=x+v$, dengan $v\ne0$ sejajar pita, memenuhi $T_v(F)=F$. Sumbu pita disebut arah memanjang; garis refleksi dapat sejajar atau tegak lurus terhadap arah itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa berturut-turut: (1) translasi periodik; (2) refleksi pada sumbu sejajar pita; (3) refleksi pada sumbu tegak lurus pita; (4) rotasi $180^\circ$; (5) refleksi geser. Simetri yang ditemukan harus berlaku untuk seluruh pola, bukan hanya satu motif. Kelompok pita dibedakan oleh kombinasi simetri tersebut dan hubungan antarsumbunya. Sebagai ringkasan fitur, ketujuh kemungkinan memuat translasi dasar: hanya translasi; refleksi geser; refleksi sejajar; refleksi tegak lurus; rotasi setengah putaran; refleksi sejajar bersama refleksi geser; atau kedua arah refleksi beserta rotasi setengah putaran. Gunakan notasi $p1$, $p11g$, $p1m1$, $p11m$, $p2$, $p2mg$, dan $p2mm$ untuk mencatat tujuh kelas itu.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Susun motif identik pada titik $(2k,0)$ dan $(2k+1,0)$, $k\in\mathbb{Z}$, dengan bentuk tiap motif simetris terhadap sumbu horizontal, tetapi tidak simetris terhadap garis vertikal melalui pusat motif. Translasi $(2,0)$ mempertahankan pola dan refleksi horizontal juga mempertahankannya. Tidak ada refleksi vertikal atau rotasi setengah putaran menurut syarat bentuk tersebut, sehingga ciri yang teruji adalah translasi dan refleksi sejajar pita.</li>
<li><strong>Latihan 1:</strong> Buat sketsa pola pita yang hanya memiliki translasi dan refleksi geser, lalu nyatakan transformasi refleksi gesernya.</li>
<li><strong>Latihan 2:</strong> Tentukan simetri mana yang harus diuji untuk membedakan pola dengan refleksi tegak lurus pita dari pola dengan refleksi sejajar pita.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengenalkan tujuh kelas dan cara membedakan fiturnya; pembuktian lengkap bahwa tidak ada kelas kedelapan serta penurunan notasi kristalografis tidak dikerjakan. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Pengertian grup simetri dan isometri menjadi dasar untuk pola berkala bidang pada Subbab B. Konsep grup dihedral membantu memahami rotasi dan refleksi berhingga pada motif, tetapi pita juga memiliki translasi tak berhingga.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap kemiripan visual sebagai simetri, atau menyamakan refleksi geser dengan refleksi biasa. Refleksi geser memerlukan refleksi dan translasi sejajar sumbu; simetri harus mempertahankan keseluruhan pola.</p>
</details>

<details>
<summary><h3>B. Pola berkala bidang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan simetri pita dari simetri pola yang periodik dalam dua arah bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah pola memiliki dua translasi bebas dan memahami peran kisi translasi dalam klasifikasi pola bidang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola berkala bidang mengulang motif melalui dua vektor translasi yang tidak sejajar.</li>
<li>Semua translasi pola membentuk kisi; isometri lain dapat mempertahankan kisi dan motif.</li>
<li>Kelompok wallpaper adalah klasifikasi simetri pola periodik bidang; terdapat 17 kelompok kristalografis bidang.</li>
<li>Simetri motif tunggal tidak cukup untuk menentukan kelompok seluruh pola.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pola $F\subset\mathbb{R}^2$ berkala bidang jika terdapat vektor bebas linear $u,v$ sehingga $T_u(F)=F$ dan $T_v(F)=F$. Kisi translasi adalah $\Lambda=\{mu+nv:m,n\in\mathbb{Z}\}$. Grup simetri $G(F)$ terdiri atas isometri bidang yang memetakan $F$ ke dirinya. Istilah kelompok wallpaper mengacu pada grup simetri pola berkala bidang, bukan pada bentuk satu motif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa pola, cari dua periode independen $u,v$; tentukan kisi $\Lambda$; lalu uji refleksi, rotasi, dan refleksi geser yang kompatibel dengan pola. Rotasi yang mungkin dalam pola periodik kristalografis memiliki orde $1,2,3,4,$ atau $6$, sesuai teorema pembatasan kristalografi. Kelompok wallpaper menggabungkan jenis kisi dan simetri titik yang benar-benar mempertahankan seluruh pola. Jangan menyimpulkan kelompok hanya dari kisi persegi, segitiga, atau jajaran genjang, karena motif dapat mengurangi simetri kisi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil kisi persegi $\Lambda=\{(2m,2n):m,n\in\mathbb{Z}\}$. Pola titik pada kisi memiliki translasi $(2,0)$ dan $(0,2)$ yang bebas linear, sehingga periodik dalam dua arah. Kesimpulan ini menyatakan periodisitas, tetapi belum menentukan grup wallpaper tanpa pemeriksaan isometri lain.</li>
<li><strong>Latihan 1:</strong> Berikan dua vektor periode bebas linear untuk kisi yang dibangkitkan oleh $(3,0)$ dan $(1,2)$.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa pola dapat memiliki kisi persegi tetapi tidak memiliki refleksi diagonal.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menjelaskan definisi, uji dasar, dan jumlah kelompok wallpaper tanpa menguraikan tabel lengkap 17 kelompok atau bukti klasifikasinya. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Konsep isometri dari LibreTexts bagian 7.4 dan simetri kelompok wallpaper pada bagian 12.2 mendasari pemeriksaan pola. Subbab C menerapkan gagasan tersebut pada pola kain.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut pola sebagai wallpaper hanya karena motifnya berulang secara visual. Periodisitas bidang mensyaratkan dua translasi bebas linear yang mempertahankan keseluruhan pola.</p>
</details>

<details>
<summary><h3>C. Contoh pola kain</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan pola kain sebagai model untuk menguji simetri, tanpa mengklaim klasifikasi budaya atau asal-usul motif tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan susunan motif kain menjadi model geometri dan menyimpulkan simetri yang didukung oleh pola tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Motif berulang searah dapat dimodelkan sebagai pita; pengulangan dalam dua arah dapat dimodelkan sebagai pola bidang.</li>
<li>Orientasi motif, jarak pengulangan, dan sela di antara motif berpengaruh pada simetri total.</li>
<li>Rotasi atau refleksi yang berlaku bagi gambar motif belum tentu berlaku bagi susunan kain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model kain ideal dinyatakan sebagai himpunan motif $F=\bigcup_{(m,n)\in I} (M+mu+nv)$, dengan motif dasar $M$, vektor pengulangan $u,v$, dan indeks yang sesuai dengan susunannya. Untuk pita, cukup satu indeks $k$ dan satu periode $v$. Model ini mengabaikan serat, lipatan, variasi warna, dan cacat produksi kecuali jika unsur tersebut menjadi bagian dari pola yang dianalisis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih unit motif dan vektor periode berdasarkan pengulangan yang tampak. Bentuk model dengan menyalin motif melalui translasi. Uji setiap kandidat isometri $g$ dengan syarat $g(F)=F$, termasuk apakah $g$ mempertahankan warna dan orientasi motif. Jika warna dianggap sebagai bagian pola, pertukaran warna yang mengubah tampilan bukan simetri. Nyatakan hasil sebagai daftar simetri terverifikasi dan, bila datanya cukup, kelas pita atau kelompok wallpaper.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan motif berbentuk panah mengarah ke kanan ditempatkan pada pusat $(3k,0)$ untuk setiap $k\in\mathbb{Z}$. Translasi $(3,0)$ mempertahankan susunan. Refleksi terhadap sumbu vertikal membalik arah panah, sehingga bukan simetri jika panah merupakan bagian motif. Karena hanya satu arah pengulangan yang diberikan, model ini pita, bukan pola bidang.</li>
<li><strong>Latihan 1:</strong> Rancang susunan dua jenis motif berwarna pada kisi persegi. Catat dua translasi dasar dan periksa apakah rotasi $90^\circ$ mempertahankan warna.</li>
<li><strong>Latihan 2:</strong> Ambil pola pita dengan motif yang masing-masing simetris terhadap sumbu horizontal. Tentukan apakah kesimpulan itu cukup untuk membuktikan refleksi horizontal pada pola keseluruhan.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh bersifat matematis dan skematis. Tidak dibahas identifikasi motif tekstil autentik, teknik tenun, makna simbolik, ataupun atribusi geografis. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Model motif menghubungkan translasi dan isometri dengan objek visual. Prosedur pemeriksaannya diringkas pada Subbab D dan format pelaporannya dijelaskan pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan warna, arah, atau susunan sela saat menentukan simetri. Jika unsur tersebut terlihat dan menjadi bagian pola, transformasi harus mempertahankannya juga.</p>
</details>

<details>
<summary><h3>D. Memeriksa jenis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan prosedur sistematis untuk menguji kelas simetri dari representasi pola yang diberikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghasilkan klasifikasi yang dapat diperiksa ulang dengan memisahkan pengujian periode dari pengujian isometri tambahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periode harus dibuktikan dari pengulangan pola, bukan dari kemiripan lokal.</li>
<li>Setiap transformasi kandidat diuji pada seluruh unit pola, termasuk orientasi dan warna.</li>
<li>Data gambar terbatas dapat membuat beberapa jenis tidak dapat dibedakan secara pasti.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk isometri $g$, kondisi simetri ialah $g(F)=F$. Refleksi terhadap garis $L$ ditulis $r_L$. Rotasi berpusat di $c$ dengan sudut $\theta$ ditulis $R_{c,\theta}$. Refleksi geser dapat ditulis $g=T_w\circ r_L$, dengan $w$ sejajar $L$. Vektor periode ialah $v\ne0$ dengan $T_v(F)=F$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemeriksaan: (1) tentukan apakah pola berulang pada satu atau dua arah independen; (2) catat vektor periode minimum yang dapat dikenali; (3) uji refleksi sejajar dan tegak lurus terhadap arah pita, atau kandidat refleksi pola bidang; (4) uji rotasi, terutama $180^\circ$ untuk klasifikasi pita; (5) uji refleksi geser; (6) rangkum himpunan simetri yang terverifikasi dan cocokkan dengan kelas yang sesuai. Untuk data terbatas, gunakan pernyataan “konsisten dengan” jika simetri tambahan tidak dapat dipastikan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pola titik $F=\{(2k,0):k\in\mathbb{Z}\}$ mempunyai translasi periode $(2,0)$. Refleksi terhadap sumbu $x$ mempertahankan semua titik karena setiap titik berada pada sumbu itu. Rotasi $180^\circ$ terhadap titik asal juga mempertahankan pola, sebab $(2k,0)$ dipetakan ke $(-2k,0)$, yang termasuk $F$. Pemeriksaan ini membuktikan simetri tersebut, tetapi klasifikasi perlu mempertimbangkan bentuk motif bila titik diganti motif.</li>
<li><strong>Latihan 1:</strong> Untuk pola pita yang diberikan, buat tabel berisi translasi, refleksi sejajar, refleksi tegak lurus, rotasi setengah putaran, dan refleksi geser; isi dengan “ada”, “tidak ada”, atau “belum dapat dipastikan”.</li>
<li><strong>Latihan 2:</strong> Jelaskan pemeriksaan tambahan yang diperlukan sebelum menyebut suatu pola sebagai salah satu dari tujuh jenis pita.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Prosedur ini mengasumsikan pola ideal dan isometri Euclidean. Transformasi afin umum dapat mengubah jarak atau sudut dan tidak otomatis merupakan simetri; pemetaan konformal juga tidak menjadi bagian klasifikasi ini. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Gagasan isometri sejalan dengan LibreTexts bagian 7.4. Pembedaan dari transformasi afin dan pemetaan konformal mencegah penggunaan kelas transformasi yang terlalu luas untuk simetri jarak dan sudut.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu contoh titik yang cocok sudah membuktikan simetri seluruh pola. Uji transformasi pada semua motif dan semua sel yang relevan, serta bedakan “tidak ada” dari “tidak dapat dipastikan dari gambar”.</p>
</details>

<details>
<summary><h3>E. Menuliskan hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cara melaporkan klasifikasi secara singkat, konsisten, dan disertai alasan yang dapat diverifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan jenis pola beserta bukti periode dan simetri yang mendukung klasifikasi tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan apakah objek merupakan pita atau pola berkala bidang.</li>
<li>Laporkan periode atau kisi yang ditemukan dan arah sumbu yang digunakan.</li>
<li>Daftarkan simetri yang ada serta simetri yang ditolak bila relevan.</li>
<li>Gunakan nama atau notasi kelompok hanya jika pemeriksaan mencukupi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi kelompok menyatakan kelas simetri, bukan koordinat pola tertentu. Vektor $v$ dan pasangan $u,v$ menjelaskan periode; simbol $r_L$, $R_{c,\theta}$, dan $T_w\circ r_L$ dapat dipakai untuk menunjukkan transformasi yang diuji. “Sumbu sejajar pita” dan “sumbu tegak lurus pita” harus dinyatakan terhadap arah periode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun laporan dalam urutan: jenis periodisitas; vektor periode atau kisi; daftar simetri dengan arah atau pusatnya; nama kelas atau notasi; alasan singkat dan keterbatasan data. Contoh kerangka kalimat: “Pola merupakan pita dengan periode $v=\ldots$. Pola dipertahankan oleh translasi ..., refleksi ..., dan ...; pengujian ... tidak menemukan ... . Berdasarkan fitur tersebut, pola termasuk ... .” Jika hanya sebagian ciri tampak, laporkan ciri itu tanpa memaksakan nama kelompok.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $F=\{(2k,0):k\in\mathbb{Z}\}$, tulis: “Pola titik periodik sebagai pita dengan periode $(2,0)$. Pola dipertahankan oleh refleksi pada sumbu $x$ dan rotasi $180^\circ$ berpusat di $(0,0)$; keduanya dapat diverifikasi dari pemetaan $(2k,0)\mapsto(2k,0)$ dan $(2k,0)\mapsto(-2k,0)$. Pernyataan ini mengklasifikasikan pola titik, bukan pola bermotif yang belum ditentukan.”</li>
<li><strong>Latihan 1:</strong> Tulis laporan empat kalimat untuk pola pita yang telah diuji pada Subbab D, termasuk satu keterbatasan pengamatan.</li>
<li><strong>Latihan 2:</strong> Berikan alasan matematis mengapa notasi kelompok wallpaper belum layak diberikan jika hanya satu vektor periode yang diketahui.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pelaporan pada klasifikasi simetri bidang. Tidak diperlukan pembahasan lengkap tentang pewarnaan grup, klasifikasi ornamen historis, atau pembuktian teorema klasifikasi. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4>
<p>Format pelaporan merangkum definisi dan prosedur pada Subbab A sampai D. Rujukan Martin (1982) dan LibreTexts, bagian 3.3, 7.4, serta 12.2, memberi konteks bagi grup, isometri, dan simetri pola.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan nama kelompok tanpa menyebut periode atau ciri yang diuji, mencampur notasi pita dengan wallpaper, atau melaporkan dugaan sebagai kepastian. Pisahkan hasil yang terbukti dari hasil yang belum ditentukan.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Pola kristalografi bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas simetri pola periodik pada bidang Euclid melalui translasi, rotasi, refleksi, dan refleksi geser. Fokusnya adalah 17 grup wallpaper, cara menguji simetri pola, serta cara menyatakan komposisi transformasi. Pola yang tidak periodik, simetri warna, dan klasifikasi kristalografi tiga dimensi berada di luar cakupan.</p>

<details>
<summary><h3>A. Tujuh belas grup wallpaper</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan grup simetri pola periodik bidang dan batasan kristalografinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa terdapat tepat 17 jenis grup wallpaper dan mengenali notasi internasionalnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Grup wallpaper adalah grup isometri bidang yang memuat dua translasi independen, bersifat diskret, dan memiliki daerah fundamental berluas hingga.</li>
<li>Translasi pola membentuk kisi $\Lambda=\{m\mathbf{a}+n\mathbf{b}:m,n\in\mathbb{Z}\}$, dengan $\mathbf{a}$ dan $\mathbf{b}$ tidak sejajar.</li>
<li>Bagian linear simetri yang mempertahankan kisi membatasi orde rotasi menjadi $1,2,3,4,$ atau $6$. Inilah pembatasan kristalografi.</li>
<li>Notasi standar 17 grup: $p1,p2,pm,pg,cm,pmm,pmg,pgg,cmm,p4,p4m,p4g,p3,p3m1,p31m,p6,p6m$.</li>
<li>Huruf $p$ dan $c$ menandai kisi primitif dan berpusat; angka menyatakan orde rotasi yang hadir; huruf $m$ dan $g$ menunjukkan refleksi dan refleksi geser dalam notasi grup.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Isometri bidang berbentuk $g(x)=Ax+b$, dengan $A\in O(2)$ dan $b\in\mathbb{R}^2$. Kisi translasi grupnya ialah $\Lambda=\{t:g(x)=x+t\text{ merupakan simetri}\}$. Grup wallpaper mempertahankan kisi tersebut dan memiliki jumlah kelas simetri titik yang berhingga dalam satu sel fundamental. Simbol grup wallpaper mengklasifikasikan tipe simetri, bukan tampilan motif tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mengklasifikasikan pola, tentukan dahulu translasi independen terkecil yang mempertahankannya. Identifikasi sistem kisi dan simetri titik yang kompatibel dengannya, lalu periksa apakah ada sumbu refleksi atau refleksi geser. Cocokkan gabungan ciri tersebut dengan salah satu dari 17 simbol. Orde rotasi $r$ harus memenuhi $r\in\{1,2,3,4,6\}$; orde lain tidak kompatibel dengan kisi translasi periodik bidang.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Jika simetri rotasi terkecil berpola adalah $90^\circ$, maka rotasi itu berorde $4$, sebab $4(90^\circ)=360^\circ$. Kisi yang sesuai harus kompatibel dengan rotasi seperempat putaran; kandidat grupnya antara lain $p4,p4m,$ atau $p4g$. Untuk memilih di antaranya, periksa refleksi dan refleksi geser.</li>
<li><strong>Latihan 1:</strong> Jelaskan mengapa rotasi berorde $5$ tidak dapat menjadi simetri suatu pola wallpaper periodik.</li>
<li><strong>Latihan 2:</strong> Kelompokkan 17 simbol menurut orde rotasi maksimum yang ditunjukkan oleh angka pada notasinya.</li>
</ul>
<h4>Batas Cakupan</h4><p>Daftar simbol diberikan sebagai klasifikasi, bukan pembuktian lengkap bahwa setiap tipe berbeda dan seluruhnya dapat direalisasikan. Penentuan grup dari citra yang kabur atau berhingga memerlukan kehati-hatian tambahan. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Konsep isometri dan komposisi transformasi menjadi dasar untuk mengenali unsur grup. Kisi translasi menghubungkan klasifikasi wallpaper dengan geometri kisi dan simetri kristalografi (Martin, 1982; LibreTexts, 7.4 dan 12.2).</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap pola yang tampak berulang pasti mempunyai semua simetri yang terlihat pada satu ubin. Simetri harus mempertahankan keseluruhan pola. Jangan pula menyamakan simbol grup dengan bentuk ubin atau mengizinkan orde rotasi $5$.</p>
</details>

<details>
<summary><h3>B. Contoh pola ubin</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan geometri ubin dan motif berulang dengan transformasi yang membentuk pola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun model koordinat sederhana untuk pola ubin dan membedakan simetri kisi dari simetri motif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ubinkan bidang dengan menyalin sel fundamental menurut semua translasi kisi.</li>
<li>Sel fundamental adalah daerah yang, bersama salinan-salinannya, menutupi bidang tanpa tumpang tindih bagian dalam; bentuk sel tidak harus sama dengan motif ubin.</li>
<li>Motif di dalam sel dapat mengurangi simetri kisi: kisi persegi, misalnya, tidak menjamin simetri rotasi seperempat putaran pada motif.</li>
<li>Refleksi geser menggabungkan refleksi terhadap garis dan translasi sejajar garis tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk kisi persegi dengan panjang sisi $a$, gunakan $\mathbf{a}=(a,0)$ dan $\mathbf{b}=(0,a)$. Sel fundamental dapat dipilih sebagai $F=[0,a)\times[0,a)$. Salinan sel berindeks $(m,n)\in\mathbb{Z}^2$ diperoleh dengan translasi $T_{m,n}(x,y)=(x+ma,y+na)$. Motif adalah himpunan tanda atau bentuk yang ditempatkan dalam sel.</p>
<h4>Rumus &amp; prosedur</h4><p>Rancang pola dengan menetapkan kisi, memilih motif pada sel, lalu menerapkan transformasi yang dimaksudkan sebagai simetri. Untuk refleksi terhadap sumbu $x$, gunakan $M(x,y)=(x,-y)$. Contoh refleksi geser pada sumbu $x$ ialah $G(x,y)=(x+a/2,-y)$. Periksa apakah transformasi mempertahankan motif sekaligus mengirim kisi ke dirinya sendiri; jika tidak, transformasi tersebut bukan simetri pola.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk kisi persegi dengan $a=2$, translasi $T_{1,-2}$ mengirim titik $(1,3)$ ke $(1+2,3-4)=(3,-1)$. Translasi itu mempertahankan pola yang dibentuk dengan mengulang sel dan motif yang sama pada setiap titik kisi.</li>
<li><strong>Latihan 1:</strong> Gambarkan motif segitiga tak sama sisi dalam sel persegi. Tentukan simetri kisi yang pasti ada dan jelaskan mengapa rotasi $90^\circ$ belum tentu simetri motif.</li>
<li><strong>Latihan 2:</strong> Untuk $G(x,y)=(x+3,-y)$, hitung $G(1,2)$ dan jelaskan bagian refleksi serta bagian translasi gesernya.</li>
</ul>
<h4>Batas Cakupan</h4><p>Contoh menggunakan ubin dan motif dua dimensi ideal. Tidak dibahas pengisian bidang oleh ubin tak periodik, cacat material, atau teknik desain ornamen. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Penyusunan sel menjadi penerapan langsung translasi, refleksi, dan refleksi geser. Model koordinat ini juga memudahkan pengujian simetri pada subbab C dan pencatatan transformasi pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan pola memiliki simetri hanya karena bentuk luar sel memilikinya. Simetri sel tidak otomatis menjadi simetri motif, dan motif yang tampak cocok pada satu sel dapat gagal cocok pada sel tetangga.</p>
</details>

<details>
<summary><h3>C. Memeriksa simetri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi prosedur koordinat untuk menguji apakah suatu transformasi benar-benar mempertahankan pola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kandidat simetri dengan memeriksa aksi transformasi pada titik, motif, dan kisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simetri pola adalah transformasi yang memetakan seluruh himpunan pola tepat ke dirinya sendiri.</li>
<li>Transformasi harus mempertahankan jarak; karena itu matriks linearnya memenuhi $A^{T}A=I$.</li>
<li>Uji kandidat meliputi translasi, rotasi, refleksi, dan refleksi geser, dengan memeriksa seluruh struktur berulang.</li>
<li>Citra berhingga hanya mendukung dugaan: batas potongan dapat menyembunyikan atau menciptakan simetri semu.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan pola dinyatakan sebagai himpunan $P\subseteq\mathbb{R}^2$. Isometri $g$ adalah simetri tepat bila $g(P)=P$. Rotasi berpusat di $c$ dengan sudut $\theta$ berbentuk $R_{c,\theta}(x)=c+R_\theta(x-c)$, dengan $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$. Refleksi terhadap garis melalui titik asal dengan arah satuan $u$ memiliki matriks $2uu^T-I$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pola yang diberikan lewat motif dan kisi, uji transformasi dalam urutan berikut: (1) pastikan bagian linear memetakan kisi translasi ke dirinya; (2) petakan motif atau titik penanda pada sel; (3) periksa bahwa citra jatuh pada posisi dan orientasi motif yang sama; (4) ulangi pada sel bersebelahan untuk menolak kecocokan lokal semu. Untuk data titik berlabel, uji apakah setiap titik $(x,y)$ dipetakan ke titik pola dengan label dan bentuk yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Refleksi $M(x,y)=(x,-y)$ memenuhi $M^2(x,y)=(x,y)$, sehingga $M$ berorde $2$. Namun, refleksi itu menjadi simetri pola hanya jika setiap motif pada $(x,y)$ memiliki pasangan yang sesuai pada $(x,-y)$.</li>
<li><strong>Latihan 1:</strong> Uji apakah rotasi $R(x,y)=(-y,x)$ mempertahankan kisi persegi $\mathbb{Z}^2$. Berikan alasan menggunakan koordinat kisi.</li>
<li><strong>Latihan 2:</strong> Buat contoh pola dua motif berulang yang memiliki translasi horizontal tetapi tidak memiliki refleksi terhadap sumbu horizontal.</li>
</ul>
<h4>Batas Cakupan</h4><p>Prosedur mengasumsikan pola matematis ideal atau data yang cukup untuk mengenali periode. Toleransi kesalahan pengukuran pada foto dan algoritme pengenalan citra tidak dibahas. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Pengujian memakai bentuk umum isometri $g(x)=Ax+b$ dan sifat komposisinya. Pengertian tersebut menghubungkan simetri pola dengan teori grup dihedral dan isometri (LibreTexts, 3.3 dan 7.4).</p>
<h4>Kesalahan umum</h4><p>Menguji hanya satu ubin, bukan seluruh pola; mengabaikan orientasi motif; atau menerima kecocokan yang hanya berlaku pada gambar terpotong. Transformasi yang mempertahankan jarak belum tentu mempertahankan pola.</p>
</details>

<details>
<summary><h3>D. Membandingkan pola</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan pola berdasarkan grup simetrinya, bukan berdasarkan kemiripan visual semata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan dua pola dengan mengidentifikasi translasi, simetri titik, dan simetri refleksi masing-masing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Grup simetri yang lebih besar memuat lebih banyak transformasi, tetapi pola yang tampak rumit belum tentu memiliki grup lebih besar.</li>
<li>Dua pola dengan kisi sama dapat memiliki grup berbeda karena susunan motifnya berbeda.</li>
<li>Transformasi afin umum dapat mengubah panjang dan sudut; karena itu tidak semua transformasi afin mempertahankan simetri Euclid.</li>
<li>Perubahan skala seragam atau perubahan koordinat yang konsisten dapat membantu membandingkan gambar, tetapi harus dibedakan dari simetri pola.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Grup simetri pola $P$ ditulis $\operatorname{Sym}(P)=\{g:g(P)=P,\ g\text{ isometri bidang}\}$. Jika $\operatorname{Sym}(P_1)=\operatorname{Sym}(P_2)$ dalam kerangka koordinat yang sama, kedua pola memiliki grup simetri yang sama. Transformasi afin $f(x)=Bx+c$ dengan $B$ invertibel mempertahankan garis dan kesejajaran, tetapi mempertahankan jarak hanya jika $B^TB=I$.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan dengan kolom: kisi translasi, orde rotasi maksimum, keberadaan refleksi, keberadaan refleksi geser, dan simbol grup. Tentukan setiap ciri dari pola lengkap. Jika pola kedua diperoleh dari pola pertama melalui isometri $f$, grupnya berhubungan sebagai $\operatorname{Sym}(f(P))=f\,\operatorname{Sym}(P)\,f^{-1}$. Transformasi afin yang bukan isometri dapat mengubah sudut dan jarak, sehingga hasilnya tidak boleh langsung dianggap ekuivalen sebagai pola Euclid.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil pola kisi persegi dengan motif titik identik di setiap titik kisi. Rotasi $R(x,y)=(-y,x)$ mempertahankan pola karena $(m,n)\mapsto(-n,m)\in\mathbb{Z}^2$. Jika motif diganti panah yang semuanya mengarah ke kanan, rotasi tersebut tidak mempertahankan orientasi motif; translasi tetap menjadi simetri, tetapi simetri rotasi itu hilang.</li>
<li><strong>Latihan 1:</strong> Bandingkan ubin persegi kosong berulang dengan ubin yang diberi satu diagonal searah pada setiap sel. Catat simetri yang mungkin hilang.</li>
<li><strong>Latihan 2:</strong> Jelaskan apakah pemetaan $(x,y)\mapsto(2x,y)$ merupakan isometri. Sebutkan satu sifat geometri yang dipertahankannya dan satu yang tidak.</li>
</ul>
<h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada simetri Euclid pola periodik. Kesetaraan pola di bawah deformasi afin, perspektif, atau perubahan warna tidak menjadi klasifikasi tersendiri. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Perbandingan memanfaatkan klasifikasi 17 grup dan prosedur pengujian simetri. Perbedaan antara isometri dan transformasi afin menghindarkan penyamaan kesetaraan visual dengan kesetaraan metrik (LibreTexts, 14.1).</p>
<h4>Kesalahan umum</h4><p>Menganggap dua pola memiliki grup sama karena bentuk ubinnya sama, atau menganggap transformasi yang mempertahankan garis juga mempertahankan jarak dan sudut. Ciri grup ditentukan oleh seluruh motif dan transformasi yang benar-benar mempertahankannya.</p>
</details>

<details>
<summary><h3>E. Latihan menyusun tabel komposisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pencatatan dan perhitungan komposisi isometri yang muncul sebagai simetri pola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung komposisi transformasi dengan aturan urutan yang jelas dan menyusun tabel untuk subgrup simetri berhingga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi $g\circ h$ berarti terapkan $h$ lebih dahulu, kemudian $g$.</li>
<li>Komposisi dua simetri pola tetap merupakan simetri pola; invers setiap isometri simetri juga simetri.</li>
<li>Tabel komposisi mencatat hasil untuk setiap pasangan unsur, bukan hanya menggambarkan aksi geometrisnya.</li>
<li>Periksa identitas, invers, dan ketertutupan tabel sebagai pemeriksaan konsistensi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Gunakan pasangan $(A,b)$ untuk isometri $g(x)=Ax+b$. Jika $g(x)=Ax+b$ dan $h(x)=Cx+d$, maka $g\circ h$ memiliki pasangan $(AC,Ad+b)$. Identitas ditulis $e(x)=x$. Simbol $r$ dapat menyatakan rotasi dan $s$ refleksi; relasi grup harus sesuai dengan transformasi yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menyusun tabel, tetapkan urutan baris dan kolom serta konvensi komposisi. Hitung tiap entri dengan menerapkan transformasi kolom lebih dahulu, lalu transformasi baris. Pada grup siklik orde dua $\{e,s\}$ dengan $s^2=e$, tabelnya ialah
$\begin{array}{c|cc}\circ&e&s\\\hline e&e&s\\s&s&e\end{array}$.
Untuk grup dihedral, gunakan relasi $r^n=e$, $s^2=e$, dan $srs=r^{-1}$; relasi terakhir menunjukkan bahwa rotasi dan refleksi umumnya tidak komutatif.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $r(x,y)=(-y,x)$ dan $s(x,y)=(x,-y)$. Komposisi $s\circ r$ mengirim $(x,y)$ menjadi $(-y,-x)$, sedangkan $r\circ s$ mengirimnya menjadi $(y,x)$. Karena keduanya berbeda, $s\circ r\ne r\circ s$. Selain itu, $r^2(x,y)=(-x,-y)$ dan $r^4=e$.</li>
<li><strong>Latihan 1:</strong> Susun tabel komposisi untuk $\{e,s\}$ ketika $s(x,y)=(x,-y)$. Verifikasi bahwa setiap baris dan kolom memuat identitas dan invers yang sesuai.</li>
<li><strong>Latihan 2:</strong> Untuk $r(x,y)=(-y,x)$, hitung $r^3(x,y)$ dan $r^4(x,y)$. Dengan $s(x,y)=(x,-y)$, periksa relasi $srs=r^{-1}$ menggunakan komposisi fungsi.</li>
</ul>
<h4>Batas Cakupan</h4><p>Latihan tabel menggunakan subgrup berhingga, khususnya grup siklik dan dihedral. Tabel lengkap grup wallpaper tak berhingga tidak disusun; unsur translasi dalam grup tersebut dapat dinyatakan dengan indeks kisi. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4><p>Komposisi menjelaskan struktur aljabar simetri yang ditemukan saat memeriksa pola. Relasi grup dihedral menghubungkan rotasi dan refleksi dengan geometri poligon serta menjadi alat untuk membedakan urutan transformasi (LibreTexts, 3.3; Martin, 1982).</p>
<h4>Kesalahan umum</h4><p>Membalik urutan penerapan pada $g\circ h$, mencampuradukkan komposisi dengan penjumlahan vektor, atau menganggap semua pasangan komutatif. Selalu uji hasil pada titik umum $(x,y)$, bukan hanya pada titik yang kebetulan tetap.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Grup wallpaper pengenalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan simetri pola datar yang berulang dalam dua arah melalui translasi kisi, isometri tambahan, motif dasar, dan pemeriksaan aksioma grup. Pembahasan dibatasi pada konsep serta contoh elementer; klasifikasi lengkap 17 grup wallpaper dan pembuktiannya tidak dibahas.</p>

<details>
<summary><h3>A. Dua arah translasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membangun kisi translasi sebagai kerangka pengulangan pola wallpaper.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi translasi yang mengulang pola dalam dua arah bebas dan menuliskan semua translasi tersebut dengan koordinat kisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Vektor translasi dan komposisi translasi.</li>
<li>Dua vektor pembangkit yang tidak sejajar.</li>
<li>Kisi sebagai himpunan kombinasi bilangan bulat dari vektor pembangkit.</li>
<li>Sel kisi dan luasnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Translasi oleh vektor $v$ ditulis $T_v(x)=x+v$. Jika $a,b\in\mathbb{R}^2$ tidak sejajar, kisi yang dibangkitkannya ialah $\Lambda=\{ma+nb:m,n\in\mathbb{Z}\}$. Pola $P\subseteq\mathbb{R}^2$ berulang pada kisi itu apabila $P+v=P$ untuk setiap $v\in\Lambda$. Sel kisi dapat dipilih sebagai $F=\{sa+tb:0\leq s,t<1\}$, dengan luas $|\det(a,b)|$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari dua arah translasi: amati perpindahan terkecil yang membawa seluruh pola tepat ke pola semula; pilih dua vektor translasi bebas linear, misalnya $a=(a_1,a_2)$ dan $b=(b_1,b_2)$; nyatakan translasi umum sebagai $T_{ma+nb}$; lalu periksa bahwa motif, warna, dan batas pola semuanya ikut cocok. Komposisinya memenuhi $T_u\circ T_v=T_{u+v}$ dan inversnya $T_v^{-1}=T_{-v}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $a=(4,0)$ dan $b=(0,3)$. Translasi kisi berbentuk $T_{(4m,3n)}$, dengan $m,n\in\mathbb{Z}$. Luas selnya $|\det((4,0),(0,3))|=12$.</li>
<li><strong>Latihan 1:</strong> Untuk $a=(2,1)$ dan $b=(1,3)$, tuliskan vektor translasi ketika $(m,n)=(2,-1)$ dan hitung luas sel kisi.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa dua vektor translasi sejajar tidak menghasilkan pengulangan dalam dua arah bebas.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Kisi translasi dibahas untuk pola periodik ideal pada bidang tak berhingga. Pengulangan pada bidang terbatas atau pola yang hanya hampir periodik tidak termasuk. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Kisi translasi menjadi bagian dasar setiap grup wallpaper. Simetri tambahan pada subbab berikutnya harus mempertahankan pola beserta struktur translasi yang relevan.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyebut satu vektor translasi sebagai pengulangan dua arah. Jangan pula menganggap setiap sel kisi adalah sel terkecil: pilihan pembangkit yang berbeda dapat menghasilkan sel dengan luas berbeda.</p>
</details>

<details>
<summary><h3>B. Simetri tambahan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan translasi dengan isometri yang mempertahankan pola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali rotasi, refleksi, dan refleksi geser sebagai simetri pola, serta menjelaskan pengaruhnya terhadap kisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Isometri bidang mempertahankan jarak.</li>
<li>Rotasi, refleksi, dan refleksi geser.</li>
<li>Komposisi isometri sebagai operasi grup.</li>
<li>Bagian linear simetri harus mempertahankan kisi translasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Isometri bidang adalah pemetaan bijektif yang mempertahankan jarak antartitik. Rotasi berpusat di $c$ dengan sudut $\theta$ dapat ditulis $R_{c,\theta}(x)=c+Q_\theta(x-c)$, dengan $Q_\theta$ matriks rotasi. Refleksi mencerminkan titik pada suatu garis. Refleksi geser adalah komposisi refleksi terhadap garis dan translasi sejajar garis itu. Simetri pola $P$ ialah isometri $g$ dengan $g(P)=P$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap isometri bidang dapat dinyatakan dalam bentuk $g(x)=Ax+t$, dengan $A$ ortogonal ($A^{T}A=I$) dan $t\in\mathbb{R}^2$. Untuk memeriksa calon simetri, terapkan transformasi pada pola lengkap, bukan hanya satu bagian motif, lalu pastikan hasilnya sama dengan pola semula. Jika $g$ mempertahankan pola dan $T_v$ adalah translasi simetrinya, maka $gT_vg^{-1}=T_{Av}$ juga merupakan simetri; akibatnya, $A$ harus membawa kisi translasi ke dirinya sendiri.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk kisi persegi yang dibangkitkan $a=(2,0)$ dan $b=(0,2)$, rotasi $90^\circ$ memiliki matriks $A=\begin{pmatrix}0&amp;-1\\1&amp;0\end{pmatrix}$. Karena $Aa=b$ dan $Ab=-a$, rotasi tersebut mempertahankan kisi. Ini belum dengan sendirinya membuktikan bahwa motif di dalam pola juga mempertahankan rotasi.</li>
<li><strong>Latihan 1:</strong> Uji apakah pencerminan dengan matriks $A=\begin{pmatrix}1&amp;0\\0&amp;-1\end{pmatrix}$ mempertahankan kisi yang dibangkitkan $a=(3,0)$ dan $b=(0,2)$.</li>
<li><strong>Latihan 2:</strong> Berikan kriteria geometri untuk membedakan refleksi dari refleksi geser berdasarkan titik tetap.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengembangkan klasifikasi menyeluruh jenis grup wallpaper. Transformasi konformal atau afin umum bukan simetri wallpaper dalam pengertian isometri, kecuali transformasi tersebut juga mempertahankan jarak. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Gagasan isometri dan grup dihedral membantu menjelaskan simetri lokal suatu motif; grup wallpaper juga mencakup pengulangan translasi tak berhingga.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan suatu pola memiliki simetri hanya dari bentuk kisi. Motif, warna, orientasi, dan susunan seluruh salinan juga harus tetap cocok.</p>
</details>

<details>
<summary><h3>C. Contoh ubin dinding</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan translasi dan simetri pada pola dinding konkret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeskripsikan pola ubin melalui kisi dan menguji simetri yang terlihat tanpa mengabaikan detail motif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengulangan motif pada kisi persegi panjang.</li>
<li>Simetri ubin dibandingkan dengan simetri susunan keseluruhan.</li>
<li>Peran warna dan orientasi dalam menentukan simetri.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Anggap setiap ubin adalah salinan satu motif pada daerah sel kisi. Sebagai model, ambil kisi persegi panjang dengan pembangkit $a=(4,0)$ dan $b=(0,3)$. Tempatkan cakram identik berjari-jari $r&lt;1$ berpusat di setiap titik $(4m,3n)$, dengan $m,n\in\mathbb{Z}$. Susunan cakram ini merupakan pola $P$ yang periodik pada kedua arah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji simetri pola model: periksa lebih dulu bahwa transformasi membawa pusat cakram ke pusat cakram; pastikan jari-jari dan warna cakram tidak berubah; lalu periksa bahwa bagian bidang di luar cakram juga dipetakan sesuai. Translasi $(4,0)$ dan $(0,3)$ mempertahankan pola. Karena pusat-pusatnya membentuk kisi persegi panjang, pencerminan pada garis $x=0$ dan $y=0$ serta rotasi $180^\circ$ berpusat di $(0,0)$ juga mempertahankan pola.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Cakram berpusat di $(0,0)$ dipetakan oleh translasi $(4,0)$ ke cakram berpusat di $(4,0)$. Jarak pusat ke pusat tetap $4$, dan cakram berikutnya memiliki jari-jari yang sama. Pencerminan $x\mapsto -x$ menukar pusat $(4,0)$ dan $(-4,0)$, sehingga susunan tetap.</li>
<li><strong>Latihan 1:</strong> Warnai cakram dengan dua warna menurut paritas $m+n$. Tentukan apakah translasi $(4,0)$ dan $(0,3)$ tetap menjadi simetri pola berwarna. Jika tidak, cari translasi yang tetap.</li>
<li><strong>Latihan 2:</strong> Ganti cakram dengan motif berbentuk panah yang semuanya mengarah ke kanan. Simetri mana pada contoh yang masih mungkin dipertahankan? Jelaskan dengan memeriksa orientasi panah.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Model cakram dipilih agar pemeriksaan simetri mudah dan bukan deskripsi wajib bagi ubin dinding nyata. Pola yang terpotong oleh tepi dinding tidak memiliki seluruh simetri tak berhingga sebagai objek terbatas. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Contoh ini menghubungkan kisi pada Subbab A dengan isometri pada Subbab B. Penandaan motif dasar pada Subbab D membantu mencatat transformasi yang menghasilkan susunan tersebut.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa pola memiliki simetri rotasi hanya karena ubinnya sendiri memiliki simetri rotasi. Susunan dan pewarnaan seluruh ubin dapat menghilangkan simetri itu.</p>
</details>

<details>
<summary><h3>D. Menandai motif dasar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan cara memilih dan menandai bagian pola yang cukup untuk merekonstruksi seluruh pengulangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menandai sel kisi dan motif di dalamnya, serta membedakan sel translasi dari daerah fundamental untuk grup penuh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sel kisi sebagai unit pengulangan translasi.</li>
<li>Motif dasar, batas sel, dan aturan identifikasi sisi.</li>
<li>Daerah fundamental ketika terdapat simetri tambahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pembangkit $a,b$ yang tidak sejajar, sel setengah terbuka $F=\{sa+tb:0\leq s,t&lt;1\}$ memuat satu wakil bagi setiap titik modulo translasi kisi, dengan konvensi batas yang menghindari penghitungan ganda. Motif dasar adalah isi pola pada sel tersebut beserta aturan bagaimana motif diulang. Daerah fundamental bagi grup penuh memuat satu wakil bagi setiap orbit, dengan batas yang dapat diidentifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gambarkan $a$ dan $b$ dari satu titik pangkal, bentuk sel yang dibentang keduanya, lalu salin seluruh motif yang beririsan dengan sel secara konsisten. Tandai sisi berlawanan dengan pasangan translasi $x\mapsto x+a$ dan $x\mapsto x+b$. Jika pola mempunyai simetri tambahan, sel dapat dibagi menjadi beberapa bagian yang setara di bawah simetri itu; luas daerah fundamental grup penuh tidak boleh disamakan begitu saja dengan luas sel kisi translasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $a=(4,0)$ dan $b=(0,3)$, sel $0\leq x&lt;4$, $0\leq y&lt;3$ memiliki luas $12$. Pada pola cakram dari Subbab C, sel itu memuat satu pusat cakram pada $(0,0)$ menurut konvensi batas setengah terbuka; sisi kanan dan kiri, serta sisi atas dan bawah, tersambung melalui translasi.</li>
<li><strong>Latihan 1:</strong> Gambar sebuah motif tak simetris di dalam sel persegi panjang, kemudian tentukan bagian motif yang harus disalin agar pola periodik terdefinisi.</li>
<li><strong>Latihan 2:</strong> Untuk susunan yang memiliki pencerminan terhadap garis tengah sel, jelaskan bagaimana memilih setengah sel sebagai calon daerah fundamental grup penuh.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pemilihan sel tidak selalu unik. Penentuan daerah fundamental grup penuh secara formal untuk semua jenis grup wallpaper berada di luar cakupan pengantar ini. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Motif dasar merangkum data yang harus dipertahankan oleh simetri. Batas sel dan aturan salinannya menyediakan cara praktis untuk memeriksa dugaan pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memotong motif pada batas sel tanpa mencatat bagaimana pecahannya tersambung pada sel sebelah. Jangan pula mengira satu ubin fisik selalu sama dengan satu daerah fundamental.</p>
</details>

<details>
<summary><h3>E. Memeriksa sifat grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji apakah kumpulan transformasi yang diajukan benar-benar membentuk grup simetri pola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa penutupan, identitas, invers, dan asosiativitas untuk kumpulan transformasi, serta membedakan grup dari daftar simetri yang belum lengkap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Grup simetri sebagai kumpulan transformasi yang mempertahankan pola.</li>
<li>Empat aksioma grup dengan operasi komposisi.</li>
<li>Translasi kisi sebagai subgrup.</li>
<li>Pemeriksaan bahwa kandidat simetri dan inversnya tetap mempertahankan pola.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Grup wallpaper pola $P$ adalah grup semua isometri bidang $g$ yang memenuhi $g(P)=P$, dengan operasi komposisi. Aksioma grup ialah penutupan terhadap komposisi, adanya identitas, adanya invers untuk setiap unsur, dan asosiativitas komposisi. Himpunan translasi pola merupakan subgrup; untuk pola periodik dua arah, bagian translasi itu memuat kisi berperingkat dua.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kumpulan kandidat $G$, periksa: jika $g,h\in G$, apakah $g\circ h\in G$; apakah identitas $I(x)=x$ termasuk; apakah untuk setiap $g$ terdapat $g^{-1}\in G$; dan apakah komposisi memang asosiatif. Untuk transformasi bidang, asosiativitas komposisi sudah berlaku, tetapi penutupan dan kelengkapan kandidat tetap harus diperiksa. Secara khusus, simetri pola tertutup terhadap komposisi dan invers karena $g(P)=P$ mengakibatkan $g^{-1}(P)=P$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Himpunan translasi $H=\{T_{(4m,3n)}:m,n\in\mathbb{Z}\}$ adalah grup. Komposisi dua unsur memberi $T_{(4(m+p),3(n+q))}\in H$, identitas diperoleh saat $m=n=0$, dan invers $T_{(4m,3n)}^{-1}=T_{(-4m,-3n)}\in H$. Asosiativitas diwarisi dari penjumlahan vektor.</li>
<li><strong>Latihan 1:</strong> Periksa apakah himpunan $\{I,T_{(4,0)}\}$ merupakan grup terhadap komposisi. Jika tidak, tunjukkan operasi atau invers yang gagal.</li>
<li><strong>Latihan 2:</strong> Misalkan $r$ adalah rotasi $90^\circ$ yang mempertahankan suatu pola. Tuliskan beberapa unsur yang wajib muncul bersama $r$ agar bagian rotasi yang dibangkitkannya tertutup terhadap komposisi dan invers.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membuktikan klasifikasi grup wallpaper atau memberikan algoritme klasifikasi dari gambar. Pemeriksaan visual juga bukan pengganti pembuktian ketika pola atau datanya tidak dinyatakan secara tepat. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Aksioma grup merangkum operasi translasi dan simetri tambahan dari subbab sebelumnya. Konsep transformasi dan isometri sejalan dengan pembahasan geometri transformasi; struktur simetri wallpaper memperluas gagasan simetri hingga pola periodik pada bidang.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap daftar beberapa simetri otomatis merupakan grup: komposisi dapat menghasilkan transformasi yang belum dicantumkan. Jangan lupa bahwa yang diuji adalah pemetaan seluruh pola ke dirinya sendiri, bukan sekadar pemetaan satu motif.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Ornamen masjid dan pola berkala</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan pola ornamen sebagai himpunan titik atau bentuk bidang dan mengkaji pengulangan, simetri, motif, serta contoh susunan radial pada kubah. Pembahasan dibatasi pada transformasi isometri dan pola ideal; bahan, teknik konstruksi, sejarah, dan penafsiran keagamaan tidak dibahas.</p>

<details>
<summary><h3>A. Pola bintang berulang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan translasi dan rotasi untuk menyusun pola bintang yang berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan pola bintang sebagai salinan motif yang dipindahkan oleh transformasi, lalu menghitung posisi salinan dan periode translasi pada model satu dimensi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Motif bintang sebagai himpunan titik atau daerah tertutup $M\subset\mathbb{R}^2$.</li>
<li>Pengulangan sepanjang arah tetap, kisi dua dimensi, dan simetri lokal pada satu motif.</li>
<li>Perbedaan antara kesamaan bentuk, kesamaan orientasi, dan kekongruenan.</li>
<li>Kelompok simetri pola berkala sebagai himpunan transformasi yang mempertahankan keseluruhan pola.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Translasi oleh vektor $v=(a,b)$ ditulis $T_v(x)=x+v$. Jika motif dasar $M$ diulang dengan jarak $d>0$ pada arah satuan $u$, pola idealnya ialah $P=\bigcup_{k\in\mathbb{Z}}T_{kdu}(M)$. Untuk kisi dengan vektor bebas linear $u,v$, pola dapat ditulis $P=\bigcup_{m,n\in\mathbb{Z}}T_{mu+nv}(M)$. Simetri pola adalah isometri yang memetakan $P$ tepat ke $P$, bukan sekadar transformasi yang memetakan satu motif ke salinan lain yang bentuknya serupa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengulang motif: pilih titik acuan $p$ pada motif, tentukan vektor pengulangan $w$, lalu letakkan salinan ke-$k$ pada $M+kw$. Jarak antaracuan berturutan ialah $\lVert w\rVert$. Jika pusat bintang berada pada $p_0$ dan pola berjarak $d$ sepanjang sumbu $x$, pusat salinan ke-$k$ adalah $p_k=p_0+(kd,0)$. Rotasi sebesar $\theta$ terhadap pusat $c$ dihitung dengan $R_{\theta,c}(x)=c+R_\theta(x-c)$, dengan $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$. Translasi pengulangan tidak dengan sendirinya menjamin adanya simetri rotasi pada keseluruhan pola.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pusat bintang pertama di $(1,2)$ dan jarak pengulangan $3$ sepanjang sumbu $x$. Pusat salinan keempat, dengan indeks mulai $k=0$, ialah $(1,2)+(3\cdot3,0)=(10,2)$. Jarak antara pusat indeks $-1$ dan $2$ ialah $|2-(-1)|\cdot3=9$.</li>
<li><strong>Latihan 1:</strong> Motif diulang dengan vektor $w=(0,4)$. Tuliskan koordinat pusat salinan berindeks $k$ jika pusat awalnya $(2,-1)$.</li>
<li><strong>Latihan 2:</strong> Buat sketsa satu motif bintang dan dua salinannya pada kisi yang dibangkitkan oleh $u=(4,0)$ dan $v=(0,3)$. Tentukan translasi yang membawa pusat motif ke salinan diagonal terdekat.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Model menganggap motif dan jarak pengulangan ideal, tanpa toleransi gambar, ketebalan garis, atau distorsi permukaan. Pembahasan tidak mengklasifikasikan seluruh kelompok wallpaper. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Pengulangan menghasilkan translasi yang menjadi dasar pembahasan pola berkala dan kelompok wallpaper. Simetri dalam motif tunggal dibahas lebih lanjut pada subbab B dan C. Gagasan transformasi mengikuti pengantar geometri transformasi dan simetri, antara lain Martin (1982) serta materi LibreTexts tentang transformasi, isometri, dan kelompok wallpaper.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pola berulang otomatis memiliki sumbu cermin, menyamakan rotasi satu motif dengan simetri pola keseluruhan, atau menggunakan jarak antarujung bintang sebagai jarak translasi padahal vektor pengulangan menghubungkan titik-titik sepadan.</p>
</details>

<details>
<summary><h3>B. Sumbu simetri ornamen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji simetri cermin dengan memeriksa apakah refleksi mempertahankan bentuk ornamen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan sumbu simetri suatu motif melalui refleksi, serta membedakan simetri motif dari simetri susunan ornamen secara keseluruhan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Refleksi sebagai isometri yang membalik orientasi dan mempertahankan jarak.</li>
<li>Sumbu simetri sebagai garis titik tetap refleksi.</li>
<li>Uji pencerminan menggunakan koordinat atau pencocokan bagian motif.</li>
<li>Hubungan refleksi dengan rotasi dalam simetri dihedral pada motif beraturan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Refleksi terhadap garis $\ell$ ditulis $S_\ell$. Garis $\ell$ merupakan sumbu simetri $M$ jika $S_\ell(M)=M$. Untuk garis melalui titik asal dengan vektor satuan $u$, refleksi dapat ditulis $S(x)=2(x\cdot u)u-x$. Khusus sumbu $x$, $S(x,y)=(x,-y)$; khusus sumbu $y$, $S(x,y)=(-x,y)$. Sumbu harus memetakan keseluruhan motif ke dirinya, termasuk batas dan bagian dalam yang relevan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji kandidat sumbu: (1) nyatakan titik-titik atau fitur motif dalam koordinat; (2) terapkan rumus refleksi terhadap garis kandidat; (3) cocokkan hasil dengan himpunan titik atau fitur semula. Untuk garis $y=x$, refleksi adalah $(x,y)\mapsto(y,x)$. Untuk garis $ax+by+c=0$, refleksi titik $p=(x,y)$ dapat dihitung dengan $p'=p-2\frac{ax+by+c}{a^2+b^2}(a,b)$. Jika sebuah poligon memiliki $n$ sisi sama dan sudut sama, simetri-simetri putarnya dan refleksinya membentuk kelompok dihedral $D_n$ menurut konvensi yang menyatakan orde kelompoknya $2n$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Motif berupa empat titik $M=\{(1,0),(-1,0),(0,1),(0,-1)\}$. Refleksi terhadap sumbu $y$ menukar $(1,0)$ dengan $(-1,0)$ dan mempertahankan dua titik lainnya, sehingga $S_y(M)=M$ dan sumbu $y$ adalah sumbu simetri. Refleksi terhadap garis $y=x$ juga mempertahankan himpunan tersebut.</li>
<li><strong>Latihan 1:</strong> Uji apakah himpunan titik $\{(1,1),(-1,1),(1,-1),(-1,-1)\}$ simetris terhadap garis $y=x$.</li>
<li><strong>Latihan 2:</strong> Gambar ornamen berbentuk panah dengan ujung hanya di satu sisi. Tentukan sumbu simetri yang mungkin, lalu jelaskan mengapa refleksi terhadap sumbu tegak belum tentu mempertahankan motif.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Simetri ditentukan untuk bentuk matematis ideal. Perbedaan warna, tekstur, atau hiasan tambahan dapat mengurangi simetri walaupun garis luarnya tampak simetris. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Refleksi adalah isometri, sehingga panjang dan sudut tetap terjaga. Untuk motif dengan simetri putar dan refleksi, notasi dihedral merangkum komposisi transformasinya. Rujukan terkait ialah Martin (1982) dan LibreTexts, bagian isometri serta kelompok dihedral.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut garis sebagai sumbu hanya karena membelah motif menjadi dua bagian dengan luas sama, mengabaikan detail kecil, atau menyimpulkan simetri dari satu pasangan titik tanpa memeriksa seluruh motif.</p>
</details>

<details>
<summary><h3>C. Motif dasar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memilih dan mendeskripsikan satu motif dasar sebelum motif itu disalin menjadi ornamen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan motif dasar secara matematis dengan titik, ukuran, transformasi, dan aturan pengulangan yang cukup untuk merekonstruksi pola.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Motif sebagai bentuk geometris, bukan nama dekoratif semata.</li>
<li>Representasi dengan koordinat, poligon, lingkaran, atau gabungan bentuk.</li>
<li>Penentuan pusat, orientasi, skala, dan parameter pengulangan.</li>
<li>Perbedaan motif dasar, unit fundamental, dan salinan transformasinya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Motif dasar $M$ adalah bentuk yang dipilih sebagai satuan penyusun pola; pilihan tersebut bergantung pada aturan penyusunan dan tidak selalu tunggal. Unit fundamental ialah daerah yang salinan transformasinya menutupi pola tanpa celah atau tumpang tindih interior, sesuai pola yang dikaji. Dilatasi berpusat di $c$ dengan faktor $s>0$ ialah $D_{c,s}(x)=c+s(x-c)$. Jika $s=1$, bentuk tidak berubah ukuran; jika $s\ne1$, dilatasi bukan isometri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Deskripsikan motif dengan urutan berikut: tentukan sistem koordinat dan satuan; berikan titik sudut atau persamaan batas; nyatakan pusat dan sumbu jika relevan; tetapkan transformasi salinan; lalu nyatakan indeks salinan. Contoh poligon ialah $M=\operatorname{conv}\{p_1,\ldots,p_r\}$, dengan $\operatorname{conv}$ menyatakan selubung konveks titik-titik tersebut. Jika setiap salinan diputar lalu ditranslasikan, tulis $M_k=T_{kw}(R_{\theta,c}(M))$. Pastikan transformasi dan urutan komposisinya jelas, sebab umumnya $T_w\circ R_\theta\ne R_\theta\circ T_w$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil motif segitiga $M=\operatorname{conv}\{(0,0),(2,0),(1,1)\}$. Luasnya $\frac12\cdot2\cdot1=1$. Setelah translasi oleh $w=(3,0)$, titik sudut salinan menjadi $(3,0),(5,0),(4,1)$; luas dan panjang sisi tetap.</li>
<li><strong>Latihan 1:</strong> Definisikan motif belah ketupat dengan titik sudut yang Anda pilih. Nyatakan pusatnya dan satu transformasi yang menghasilkan salinan kongruen.</li>
<li><strong>Latihan 2:</strong> Gunakan motif segitiga pada contoh dan dilatasi berpusat di $(0,0)$ dengan faktor $2$. Tuliskan titik sudut baru serta faktor perubahan luas.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokusnya ialah representasi geometris dan penyusunan. Tidak dibahas optimasi desain, pengukuran ornamen dari foto, atau rekonstruksi bentuk tiga dimensi. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Motif menjadi masukan bagi operasi pada subbab A dan pengujian sumbu pada subbab B. Isometri mempertahankan ukuran, sedangkan transformasi afin dapat mengubah ukuran dan sudut tetapi mempertahankan garis lurus serta kesejajaran. Perbedaan ini sejalan dengan materi LibreTexts tentang isometri dan transformasi afin.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kata “motif” tanpa menyatakan bentuknya, mencampur perubahan ukuran dengan isometri, tidak menetapkan pusat rotasi atau dilatasi, dan menganggap satu pilihan unit fundamental merupakan satu-satunya pilihan yang sah.</p>
</details>

<details>
<summary><h3>D. Contoh kubah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan model bidang untuk menganalisis ornamen radial yang ditempatkan pada kubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung posisi motif pada susunan melingkar dan mengenali simetri putar ideal yang mempertahankan susunan tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pusat kubah sebagai pusat susunan radial pada model bidang.</li>
<li>Penempatan $n$ motif pada jarak radial tetap dengan selang sudut sama.</li>
<li>Simetri putar berorde $n$ dan refleksi yang mungkin dimiliki susunan.</li>
<li>Batas antara model bidang dan permukaan kubah yang melengkung.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pusat $c=(a,b)$, radius $r>0$, dan jumlah motif $n\ge2$, posisi pusat motif ke-$j$ pada lingkaran adalah $p_j=c+r(\cos\theta_j,\sin\theta_j)$, dengan $\theta_j=\theta_0+\frac{2\pi j}{n}$ dan $j=0,\ldots,n-1$. Sudut antarposisi berturutan ialah $\frac{2\pi}{n}$ radian. Susunan pusat tersebut memiliki simetri putar sebesar $\frac{2\pi}{n}$; bentuk motif yang ditempelkan harus ikut cocok terhadap rotasi itu agar seluruh ornamen simetris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan pusat $c$, radius $r$, orientasi awal $\theta_0$, jumlah salinan $n$, dan orientasi masing-masing motif. Hitung koordinat $p_j$ menggunakan rumus lingkaran. Rotasi sebesar $\phi$ terhadap $c$ mengirim indeks $j$ ke indeks $j+k$ apabila $\phi=\frac{2\pi k}{n}$, dengan indeks dihitung modulo $n$. Jika semua motif berorientasi sama, susunan pusat yang simetris belum tentu membuat motif lengkap simetris; periksa bahwa rotasi membawa setiap motif ke motif yang sama persis. Untuk model tiga dimensi, koordinat pada permukaan memerlukan parameterisasi permukaan dan tidak dapat disimpulkan hanya dari rumus lingkaran bidang.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $c=(0,0)$, $r=2$, $n=4$, dan $\theta_0=0$. Pusat motif ialah $(2,0),(0,2),(-2,0),(0,-2)$. Selang sudutnya $\frac{2\pi}{4}=\frac{\pi}{2}$, atau $90^\circ$. Rotasi $90^\circ$ terhadap pusat memetakan setiap pusat ke pusat berikutnya.</li>
<li><strong>Latihan 1:</strong> Untuk $c=(1,1)$, $r=3$, $n=6$, dan $\theta_0=0$, tuliskan koordinat keenam pusat secara eksak.</li>
<li><strong>Latihan 2:</strong> Pada susunan dengan enam pusat merata, setiap motif panah mengarah ke luar. Apakah rotasi $60^\circ$ mempertahankan seluruh ornamen? Jelaskan dengan memeriksa arah motif setelah rotasi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Kubah diproyeksikan ke bidang dan permukaannya dianggap tidak mengubah bentuk motif. Model ini tidak menghitung distorsi perspektif, kelengkungan, ukuran aktual, maupun teknik pemasangan pada permukaan lengkung. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Susunan radial menggunakan rotasi dari subbab A dan pengujian kesamaan motif dari subbab B. Untuk permukaan lengkung, geometri dan pemetaan tambahan diperlukan; pemetaan konformal menjaga sudut lokal tetapi tidak secara umum menjaga panjang. Materi LibreTexts tentang pemetaan konformal menjadi konteks, bukan alat untuk menyamakan model bidang dengan permukaan kubah.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap simetri pusat-pusat motif sudah membuktikan simetri seluruh ornamen, memakai selang sudut dalam derajat pada rumus yang mengharapkan radian, atau menganggap proyeksi bidang mempertahankan semua ukuran pada kubah.</p>
</details>

<details>
<summary><h3>E. Menuliskan hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun laporan analisis pola dengan notasi transformasi, perhitungan, dan batas model yang eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan deskripsi pola yang dapat diperiksa dan direkonstruksi, serta membedakan hasil hitung dari asumsi visual atau model.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Data motif, sistem koordinat, dan transformasi yang digunakan.</li>
<li>Perhitungan parameter pengulangan atau simetri.</li>
<li>Pernyataan hasil dengan alasan yang dapat diuji.</li>
<li>Asumsi, batas model, dan istilah yang perlu dibedakan secara konsisten.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Deskripsi matematis pola setidaknya menyebutkan motif $M$, transformasi, parameter, dan aturan indeks salinan. Gunakan $T_v$ untuk translasi, $R_{\theta,c}$ untuk rotasi, dan $S_\ell$ untuk refleksi terhadap garis $\ell$. Notasi $g(M)$ berarti citra motif oleh transformasi $g$; komposisi $g\circ h$ berarti menerapkan $h$ terlebih dahulu, kemudian $g$. Klaim “simetri” berarti kesamaan himpunan setelah transformasi, bukan kemiripan visual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis hasil dengan urutan: (1) nyatakan objek dan model, misalnya pola bidang $P$; (2) definisikan motif dan parameternya; (3) tulis transformasi dan aturan indeks; (4) tunjukkan satu perhitungan contoh; (5) nyatakan simetri yang terbukti dengan persamaan seperti $g(P)=P$; (6) sebutkan asumsi serta hal yang belum diuji. Untuk pengulangan translasi, persamaan yang dapat diperiksa ialah $T_w(P)=P$. Untuk refleksi, gunakan $S_\ell(P)=P$. Jangan menyatakan kesimpulan untuk pola nyata lebih luas daripada yang didukung model dan data.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan pusat motif pada pola satu dimensi adalah $p_k=(1+3k,2)$ untuk $k\in\mathbb{Z}$. Translasi $T_{(3,0)}$ memberi $T_{(3,0)}(p_k)=(4+3k,2)=p_{k+1}$. Jadi himpunan pusat dipertahankan oleh translasi tersebut. Kesimpulan ini hanya mengenai pusat; simetri seluruh motif perlu diperiksa terpisah.</li>
<li><strong>Latihan 1:</strong> Tuliskan deskripsi matematis pola enam motif pada lingkaran berjari-jari $2$ dengan pusat asal. Cantumkan rumus pusat dan sudut antarposisi.</li>
<li><strong>Latihan 2:</strong> Perbaiki klaim “ornamen ini simetris karena terlihat seimbang” dengan menyatakan transformasi kandidat dan kriteria matematis yang harus diperiksa.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini memberi kerangka penulisan hasil geometri, bukan standar dokumentasi konservasi atau metode pengukuran lapangan. Ketelitian klaim bergantung pada ketepatan data dan asumsi model. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Penulisan hasil merangkum notasi pola berkala, refleksi, motif dasar, dan susunan radial. Kerangka transformasi dan isometri merujuk pada topik LibreTexts 4.1 dan 7.4; simetri dihedral dan wallpaper berkaitan dengan 3.3 dan 12.2. Rujukan tersebut memberi konteks istilah, sedangkan perhitungan dalam bab ini diturunkan langsung dari definisi yang dinyatakan.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan satuan dan pusat transformasi, mencampur indeks mulai nol dengan indeks mulai satu, menyatakan simetri tanpa menunjukkan transformasi yang mempertahankan pola, serta tidak membedakan hasil perhitungan dari asumsi tentang ornamen nyata.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Invarian dalam transformasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan besaran yang tetap di bawah tiga kelas transformasi: jarak pada isometri, sudut pada pemetaan konformal, dan rasio silang pada transformasi projektif di garis projektif. Pembahasan dibatasi pada definisi, pemeriksaan contoh, dan pencatatan hasil komposisi; tidak membahas pembuktian klasifikasi lengkap transformasi tersebut.</p>

<details>
<summary><h3>A. Jarak pada isometri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji pelestarian jarak sebagai ciri dasar isometri pada bidang Euclid.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah transformasi mempertahankan jarak, lalu menggunakan sifat itu untuk menurunkan pelestarian panjang ruas dan keliling bangun.</p>
<h4>Poin bahasan</h4><ul>
<li>Jarak Euclid antara dua titik.</li>
<li>Isometri sebagai pemetaan yang mempertahankan seluruh jarak.</li>
<li>Contoh isometri: translasi, rotasi, refleksi, dan komposisinya.</li>
<li>Pembedaan antara mempertahankan jarak dan mempertahankan posisi atau orientasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk titik $P=(x_1,y_1)$ dan $Q=(x_2,y_2)$ di bidang, jaraknya adalah $d(P,Q)=\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$. Pemetaan $T$ disebut isometri jika $d(T(P),T(Q))=d(P,Q)$ untuk setiap pasangan titik $P,Q$. Persamaan ini menyatakan pelestarian jarak, bukan bahwa setiap titik harus tetap pada tempatnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa isometri, ambil titik umum $P,Q$, hitung koordinat $T(P)$ dan $T(Q)$, lalu sederhanakan $d(T(P),T(Q))^2$. Jika hasilnya sama dengan $d(P,Q)^2$ untuk semua $P,Q$, maka $T$ isometri. Menggunakan kuadrat jarak menghindari akar. Sebagai contoh, untuk translasi $T(x,y)=(x+a,y+b)$, selisih koordinat bayangan adalah $(x_1-x_2,y_1-y_2)$ sehingga jarak tetap. Panjang ruas dan keliling poligon juga tetap karena masing-masing tersusun dari jarak antartitik.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk $P=(1,2)$ dan $Q=(4,6)$, $d(P,Q)=\sqrt{3^2+4^2}=5$. Rotasi seperempat putaran berpusat di titik asal, $T(x,y)=(-y,x)$, memberi $T(P)=(-2,1)$ dan $T(Q)=(-6,4)$. Jarak bayangannya $\sqrt{(-4)^2+3^2}=5$, sesuai dengan pelestarian jarak.</li>
<li><strong>Latihan 1:</strong> Periksa apakah $T(x,y)=(x+3,y-2)$ isometri. Buktikan dengan dua titik umum, bukan hanya satu pasangan.</li>
<li><strong>Latihan 2:</strong> Untuk $S(x,y)=(2x,2y)$, bandingkan jarak antara dua titik sebelum dan sesudah transformasi. Nyatakan apakah $S$ isometri.</li>
</ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengklasifikasikan semua isometri atau membahas isometri pada ruang berdimensi lebih tinggi. Rumus berlaku pada bidang Euclid dengan jarak yang telah didefinisikan. (Rujukan utama: ETH Zurich (2023); Petrunin (2021, LibreTexts 14.1)).</p>
<h4>Keterkaitan</h4><p>Pelestarian jarak mengakibatkan pelestarian panjang sisi dan, pada segitiga, besar sudut. Isometri merupakan kasus khusus transformasi yang lebih umum, tetapi tidak setiap transformasi yang mempertahankan sudut juga mempertahankan jarak.</p>
<h4>Kesalahan umum</h4><p>Menguji satu pasangan titik saja tidak cukup untuk membuktikan suatu pemetaan isometri. Refleksi mempertahankan jarak walaupun membalik orientasi, sedangkan dilatasi berfaktor selain $1$ umumnya mengubah jarak.</p>
</details>

<details>
<summary><h3>B. Sudut pada konformal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan pelestarian sudut lokal oleh pemetaan konformal dari pelestarian jarak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan makna konformal pada titik reguler dan memeriksa contoh sederhana melalui turunan fungsi kompleks.</p>
<h4>Poin bahasan</h4><ul>
<li>Sudut antara dua kurva atau arah singgung di titik perpotongan.</li>
<li>Pemetaan konformal mempertahankan sudut lokal pada titik reguler.</li>
<li>Turunan kompleks tak nol sebagai kriteria lokal untuk fungsi holomorfik.</li>
<li>Perbedaan pelestarian sudut dari pelestarian panjang.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Secara lokal, pemetaan konformal mempertahankan besar sudut antara kurva mulus yang berpotongan, pada titik ketika pemetaan reguler. Untuk fungsi kompleks holomorfik $f$, syarat $f'(z_0)\ne 0$ menjamin konformitas lokal di $z_0$. Di sekitar titik tersebut, pendekatan linear utamanya adalah perkalian dengan bilangan kompleks $f'(z_0)$, yang terdiri atas rotasi dan penskalaan seragam.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa konformitas lokal fungsi holomorfik, hitung $f'(z)$ dan tentukan titik tempat $f'(z)\ne0$. Perkalian dengan $f'(z_0)$ mengubah panjang lokal dengan faktor $|f'(z_0)|$ dan memutar arah sebesar $\arg f'(z_0)$, sehingga besar sudut antarah tetap. Pada $f(z)=z^2$, turunan $f'(z)=2z$ tidak nol jika $z\ne0$, maka fungsi konformal lokal di titik-titik tersebut. Di $z=0$, kriteria ini tidak berlaku; jangan menyimpulkan konformitas reguler di sana dari rumus turunan.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Di $z_0=1+i$, untuk $f(z)=z^2$ diperoleh $f'(z_0)=2+2i$. Faktor skala lokalnya $|2+2i|=2\sqrt{2}$ dan rotasinya $\arg(2+2i)=\pi/4$. Dua arah yang membentuk sudut $\pi/3$ tetap membentuk sudut $\pi/3$ setelah transformasi lokal, meskipun panjangnya berubah.</li>
<li><strong>Latihan 1:</strong> Tentukan titik reguler fungsi $f(z)=z^3$ dengan menggunakan turunannya. Nyatakan di titik mana uji konformal lokal tersebut berlaku.</li>
<li><strong>Latihan 2:</strong> Bandingkan sifat sudut dan jarak pada pemetaan $f(z)=2z$. Jelaskan mengapa hasilnya dapat konformal tetapi bukan isometri.</li>
</ul>
<h4>Batas Cakupan</h4><p>Uraian ini memakai fungsi holomorfik pada bidang kompleks dan membahas konformitas lokal di titik dengan turunan tak nol. Pemetaan yang mempertahankan sudut pada seluruh daerah, perilaku di titik singular, dan pembuktian teorema pemetaan konformal tidak dibahas. (Rujukan utama: ETH Zurich (2023); Petrunin (2021, LibreTexts 14.1)).</p>
<h4>Keterkaitan</h4><p>Isometri mempertahankan jarak dan karena itu mempertahankan sudut. Konformalitas hanya menjamin pelestarian sudut lokal, sehingga perubahan skala dapat terjadi. Pembedaan ini membantu memilih invarian yang tepat saat menguji transformasi.</p>
<h4>Kesalahan umum</h4><p>Konformal tidak berarti jarak atau luas tetap. Syarat $f'(z_0)\ne0$ penting untuk kriteria yang digunakan; titik dengan turunan nol tidak boleh diperlakukan sebagai titik reguler berdasarkan kriteria tersebut.</p>
</details>

<details>
<summary><h3>C. Rasio silang pada projektif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan rasio silang empat titik segaris sebagai invarian transformasi projektif pada garis projektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio silang dan menggunakannya untuk memeriksa pelestarian oleh transformasi projektif satu dimensi.</p>
<h4>Poin bahasan</h4><ul>
<li>Rasio silang empat titik berbeda pada garis projektif.</li>
<li>Representasi transformasi projektif dengan fungsi pecahan linear.</li>
<li>Invariansi rasio silang dan batas penggunaannya.</li>
<li>Perbedaan sifat projektif dari pelestarian jarak atau sudut.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk empat bilangan berbeda $x_1,x_2,x_3,x_4$ pada garis real, gunakan konvensi $[x_1,x_2;x_3,x_4]=\frac{(x_1-x_3)(x_2-x_4)}{(x_1-x_4)(x_2-x_3)}$. Rasio ini tidak berubah jika keempat titik dikenai transformasi projektif satu dimensi $g(x)=\frac{ax+b}{cx+d}$ dengan $ad-bc\ne0$, dengan titik tak hingga ditangani melalui koordinat projektif atau limit.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa klaim invariansi, hitung rasio silang sebelum dan sesudah transformasi dengan urutan titik yang sama. Substitusi $g(x_i)$ ke rumus, lalu gunakan identitas $g(u)-g(v)=\frac{(ad-bc)(u-v)}{(cu+d)(cv+d)}$. Faktor-faktor pembilang dan penyebut saling menghapus sehingga rasio silang tetap. Urutan titik harus dipertahankan karena pertukaran urutan dapat mengubah nilai rasio. Pernyataan ini berlaku pada satu garis projektif; tidak menyatakan bahwa transformasi mempertahankan jarak atau sudut.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk titik $0,1,2,3$, diperoleh $[0,1;2,3]=\frac{(0-2)(1-3)}{(0-3)(1-2)}=\frac{4}{3}$. Transformasi $g(x)=2x+1$ mengirim titik-titik tersebut ke $1,3,5,7$. Rasio bayangannya $\frac{(1-5)(3-7)}{(1-7)(3-5)}=\frac{16}{12}=\frac{4}{3}$.</li>
<li><strong>Latihan 1:</strong> Hitung $[1,2;4,8]$, kemudian verifikasi nilainya setelah transformasi $g(x)=\frac{x}{x+1}$.</li>
<li><strong>Latihan 2:</strong> Untuk $g(x)=\frac{3x+1}{x+2}$, tentukan nilai $g(x)$ bagi empat titik $0,1,2,4$, lalu bandingkan rasio silang sebelum dan sesudah transformasi. Pastikan penyebut tidak nol pada titik yang dipakai.</li>
</ul>
<h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada rasio silang titik-titik pada garis projektif dan transformasi pecahan linear yang terdefinisi sebagai transformasi projektif. Tidak dibahas koordinat homogen secara lengkap, geometri insidensi bidang projektif, atau generalisasi rasio silang ke dimensi lebih tinggi. (Rujukan utama: ETH Zurich (2023); Petrunin (2021, LibreTexts 14.1)).</p>
<h4>Keterkaitan</h4><p>Rasio silang memberi invarian yang lebih sesuai untuk transformasi projektif daripada jarak, sebab transformasi projektif umumnya tidak mempertahankan jarak dan sudut. Perbandingan dengan dua subbab sebelumnya menunjukkan bahwa jenis transformasi menentukan besaran yang dapat diandalkan.</p>
<h4>Kesalahan umum</h4><p>Mengubah urutan titik tanpa mengubah rumus dapat menghasilkan nilai berbeda dan bukan pemeriksaan invariansi yang sah. Rasio silang juga tidak didefinisikan oleh rumus affine di atas ketika penyebutnya nol; titik tak hingga harus ditangani dalam kerangka garis projektif.</p>
</details>

<details>
<summary><h3>D. Memeriksa contoh</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun prosedur untuk mengidentifikasi invarian yang tepat dan memeriksanya pada transformasi konkret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji klaim pelestarian besaran tanpa mencampur sifat isometri, konformal, dan projektif.</p>
<h4>Poin bahasan</h4><ul>
<li>Menentukan kelas transformasi dan domain objek yang diuji.</li>
<li>Memilih besaran yang relevan: jarak, sudut, atau rasio silang.</li>
<li>Membedakan pemeriksaan numerik dari pembuktian umum.</li>
<li>Mencatat kondisi titik reguler dan titik tempat rumus tidak terdefinisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Invarian untuk transformasi $T$ adalah besaran $I$ yang memenuhi $I(T(X))=I(X)$ pada objek dan kondisi yang ditentukan. Dalam bab ini, $X$ dapat berupa pasangan titik untuk jarak, dua arah singgung untuk sudut, atau empat titik segaris untuk rasio silang. Klaim invariansi selalu merujuk pada kelas transformasi dan domain yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan urutan pemeriksaan berikut: (1) tuliskan transformasi dan domainnya; (2) pilih besaran yang diklaim tetap; (3) hitung nilai awal; (4) transformasikan objek; (5) hitung kembali besaran dengan konvensi yang sama; (6) nyatakan kesimpulan beserta syaratnya. Satu contoh dapat menyangkal klaim universal jika nilai berubah, tetapi satu contoh yang berhasil tidak membuktikan klaim untuk semua objek. Untuk pembuktian umum, gunakan titik atau arah variabel dan sederhanakan persamaannya.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Pada $T(x,y)=(2x,2y)$, jarak antara $(0,0)$ dan $(1,0)$ berubah dari $1$ menjadi $2$, sehingga $T$ bukan isometri. Namun, sebagai penskalaan seragam, transformasi ini mempertahankan sudut. Pemeriksaan ini menunjukkan bahwa perubahan jarak tidak meniadakan pelestarian sudut.</li>
<li><strong>Latihan 1:</strong> Untuk refleksi $R(x,y)=(x,-y)$, uji pelestarian jarak bagi titik umum $(x_1,y_1)$ dan $(x_2,y_2)$. Sebutkan apakah refleksi mempertahankan orientasi.</li>
<li><strong>Latihan 2:</strong> Gunakan empat titik $0,1,2,3$ dan transformasi $g(x)=\frac{x+1}{x+2}$. Hitung rasio silang sebelum dan sesudah, serta catat bahwa semua citra terdefinisi.</li>
</ul>
<h4>Batas Cakupan</h4><p>Contoh dipakai untuk melatih verifikasi, bukan untuk menyimpulkan klasifikasi lengkap suatu grup transformasi. Tidak dibahas metode numerik untuk mengukur invarian dari data yang mengandung galat. (Rujukan utama: ETH Zurich (2023); Petrunin (2021, LibreTexts 14.1)).</p>
<h4>Keterkaitan</h4><p>Prosedur ini menggabungkan kriteria pada Subbab A sampai C. Pilihan invarian menjadi alat untuk membedakan transformasi dan untuk memeriksa konsistensi perhitungan pada tabel komposisi.</p>
<h4>Kesalahan umum</h4><p>Menguji satu konfigurasi lalu menganggap sifat itu berlaku universal adalah kekeliruan logis. Kesalahan lain ialah memakai rumus yang tidak terdefinisi, membandingkan urutan titik yang berbeda, atau mengklaim pelestarian jarak hanya karena sudut tetap.</p>
</details>

<details>
<summary><h3>E. Latihan menyusun tabel komposisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pencatatan komposisi transformasi dan pelacakan invarian yang tetap pada hasil komposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung komposisi transformasi sederhana, menyajikannya secara teratur, dan memeriksa sifat hasilnya menggunakan invarian yang sesuai.</p>
<h4>Poin bahasan</h4><ul>
<li>Notasi komposisi $S\circ T$, dengan $T$ diterapkan lebih dahulu.</li>
<li>Perhitungan citra titik atau bentuk aljabar transformasi.</li>
<li>Tabel komposisi dengan baris dan kolom yang berlabel jelas.</li>
<li>Pelestarian jarak oleh komposisi isometri.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Komposisi $S\circ T$ didefinisikan oleh $(S\circ T)(P)=S(T(P))$. Untuk daftar transformasi $T_1,\ldots,T_n$, tabel komposisi memuat hasil setiap pasangan, dengan urutan operasi dinyatakan secara eksplisit. Jika $S$ dan $T$ isometri, maka $S\circ T$ juga isometri karena $d(S(T(P)),S(T(Q)))=d(T(P),T(Q))=d(P,Q)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mengisi tabel, tetapkan konvensi bahwa label baris menyatakan transformasi yang diterapkan lebih dahulu dan label kolom menyatakan transformasi yang diterapkan sesudahnya, atau nyatakan konvensi alternatif secara eksplisit. Hitung komposisi pada titik umum, sederhanakan rumus, lalu cocokkan dengan transformasi dalam daftar. Periksa beberapa titik sebagai pemeriksaan hitung, bukan sebagai pengganti penyederhanaan aljabar. Setelah tabel terisi, uji invarian berdasarkan kelas hasil: misalnya jarak untuk komposisi isometri. Jangan menyamakan komposisi yang berbeda urutan, sebab umumnya $S\circ T\ne T\circ S$.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Ambil rotasi $R(x,y)=(-y,x)$ dan refleksi $F(x,y)=(x,-y)$. Maka $(F\circ R)(x,y)=(-y,-x)$, sedangkan $(R\circ F)(x,y)=(y,x)$. Keduanya mempertahankan jarak karena masing-masing merupakan komposisi isometri, tetapi hasilnya berbeda. Pada titik $(1,0)$, hasil pertama $(0,-1)$ dan hasil kedua $(0,1)$, sehingga urutan komposisi teruji secara konkret.</li>
<li><strong>Latihan 1:</strong> Susun tabel komposisi untuk identitas $I(x,y)=(x,y)$, refleksi $F(x,y)=(x,-y)$, dan rotasi setengah putaran $H(x,y)=(-x,-y)$. Isi setiap sel sebagai rumus koordinat dan tentukan elemen yang menjadi invers tiap transformasi.</li>
<li><strong>Latihan 2:</strong> Buat tabel untuk dua refleksi terhadap sumbu koordinat, $F_x(x,y)=(x,-y)$ dan $F_y(x,y)=(-x,y)$, bersama identitas dan rotasi setengah putaran. Tunjukkan dari tabel bahwa $F_x\circ F_y=H$ dan periksa pelestarian jarak pada hasil tersebut.</li>
</ul>
<h4>Batas Cakupan</h4><p>Latihan menggunakan transformasi bidang yang diberikan melalui rumus koordinat. Tidak diminta mengklasifikasikan semua grup dihedral, wallpaper, atau grup projektif; tabel hanya mencakup himpunan transformasi yang ditetapkan dalam soal. (Rujukan utama: ETH Zurich (2023); Petrunin (2021, LibreTexts 14.1)).</p>
<h4>Keterkaitan</h4><p>Komposisi memungkinkan pemeriksaan apakah sifat transformasi bertahan setelah beberapa langkah. Sifat isometri tertutup terhadap komposisi; untuk transformasi konformal atau projektif, pemeriksaan harus tetap dilakukan pada domain dan objek yang sesuai.</p>
<h4>Kesalahan umum</h4><p>Kesalahan paling umum adalah membaca urutan komposisi terbalik, mengisi tabel dengan hasil perkalian bilangan biasa, atau tidak menyebutkan konvensi baris dan kolom. Menguji hasil hanya pada satu titik dapat luput membedakan transformasi, sehingga sertakan rumus umum atau titik uji tambahan.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Kajian kasus pola keramik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mendeskripsikan dan menguji simetri pola keramik dari data visual. Kesimpulan hanya berlaku pada pola ideal yang dinyatakan, kecuali batas pengamatan dan ketidakpastian pengukuran turut diperhitungkan.</p>

<details>
<summary><h3>A. Mendata motif keramik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan data visual dan koordinat yang diperlukan sebelum analisis simetri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun deskripsi pola yang dapat diperiksa ulang, termasuk bentuk motif, warna, susunan, dan batas area pengamatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bedakan satu ubin fisik, gambar motif pada ubin, dan susunan berulang yang dibentuk banyak ubin.</li>
<li>Catat ukuran ubin, orientasi pemasangan, warna, garis tepi, celah nat, serta bagian pola yang terpotong oleh batas foto.</li>
<li>Gunakan koordinat bidang: titik $P=(x,y)$ dinyatakan relatif terhadap asal dan satuan panjang yang dipilih.</li>
<li>Bedakan pola ideal tak terbatas dari sampel berhingga yang benar-benar diamati.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $S\subseteq\mathbb{R}^2$ adalah himpunan titik atau daerah berwarna yang mewakili pola ideal. Sampel foto pada daerah $W\subset\mathbb{R}^2$ hanya memperlihatkan $S\cap W$. Sebuah motif adalah unsur visual yang dikenali sebagai satuan berulang; motif tidak harus sama dengan ubin fisik atau sel terkecil pengulangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih dua sumbu tegak lurus dan skala, misalnya panjang sisi ubin dijadikan $1$. Untuk setiap motif, rekam titik acuan, arah utama, batas, warna, serta posisi pusatnya $(x_i,y_i)$. Buat sketsa berkoordinat atau tabel $(x_i,y_i,\text{orientasi},\text{warna})$. Tandai bagian yang tidak terlihat; jangan menyimpulkan ketakteraturan hanya dari pola yang tertutup atau terpotong.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Foto memperlihatkan 4 kolom dan 3 baris ubin persegi bersisi $20$ cm. Dengan asal di sudut kiri bawah dan satuan ubin, pusat ubin berada pada $x=0{,}5,1{,}5,2{,}5,3{,}5$ dan $y=0{,}5,1{,}5,2{,}5$. Data ini mencatat lokasi pusat, bukan membuktikan periode pola.</li>
<li><strong>Latihan 1:</strong> Susun daftar atribut yang perlu dicatat untuk pola ubin persegi bermotif bunga dua warna.</li>
<li><strong>Latihan 2:</strong> Pada foto yang hanya menampilkan sebagian ubin di tepi, tandai informasi yang dapat dan tidak dapat dipastikan.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menentukan kelompok simetri dan tidak mengasumsikan motif yang tampak identik benar-benar kongruen sebelum ukuran serta orientasinya dibandingkan. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Data koordinat dan deskripsi motif menjadi masukan untuk memilih satuan berulang pada Subbab B dan menguji transformasi pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan batas ubin dengan batas motif dasar, mengabaikan warna atau nat, serta memperlakukan sampel foto berhingga sebagai bukti lengkap tentang pola tak terbatas.</p>
</details>

<details>
<summary><h3>B. Menentukan motif dasar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan satu motif visual dari unit translasi yang menghasilkan seluruh pola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kandidat motif dasar dan, bila pola periodik, sel fundamental yang dapat membangkitkan pola melalui translasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Motif dasar adalah satuan visual yang dipakai untuk menyusun deskripsi, bukan istilah yang selalu menunjuk satu ubin.</li>
<li>Translasi menggeser setiap titik dengan vektor tetap tanpa mengubah jarak atau arah.</li>
<li>Sel fundamental adalah daerah yang salinan translasinya menutupi bidang tanpa tumpang tindih bagian dalam, kecuali pada batas.</li>
<li>Pola dapat memiliki beberapa pilihan sel fundamental; pilihan terkecil memerlukan bukti pengulangan, bukan sekadar dugaan dari tampilan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Translasi oleh vektor $v=(a,b)$ ditulis $T_v(x)=x+v$. Dua vektor tak segaris $u,v$ membentuk kisi translasi $\Lambda=\{mu+nv:m,n\in\mathbb{Z}\}$. Untuk pola $S$, translasi merupakan simetri jika $S+v=S$. Sel fundamental $F$ memenuhi bahwa salinan $F+\lambda$, untuk $\lambda\in\Lambda$, mengisi bidang sesuai aturan batasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan beberapa motif bertetangga dengan translasi, bukan hanya kemiripan bentuk. Cari dua arah perpindahan berulang yang tidak sejajar, lalu catat vektornya $u$ dan $v$. Periksa bahwa warna, orientasi, garis tepi, dan hubungan antarmotif tetap cocok setelah pergeseran. Jika hanya satu arah pengulangan teramati, nyatakan kandidat periode satu arah saja; jangan menetapkan kisi dua dimensi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pusat bunga berulang pada $(i,j)$ untuk $i,j\in\mathbb{Z}$ dalam satuan ubin. Vektor $u=(1,0)$ dan $v=(0,1)$ menghasilkan kisi $\Lambda=\{(m,n):m,n\in\mathbb{Z}\}$. Persegi satuan dapat dipilih sebagai sel fundamental dengan luas $|\det(u,v)|=1$.</li>
<li><strong>Latihan 1:</strong> Untuk pusat motif di $(2i,0)$, dengan $i\in\mathbb{Z}$, tentukan translasi yang terlihat dan jelaskan mengapa data itu belum menyatakan kisi dua dimensi.</li>
<li><strong>Latihan 2:</strong> Berikan alasan mengapa satu ubin bermotif panah dapat bukan sel fundamental pola yang tersusun dari pasangan ubin.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Penentuan sel fundamental berlaku bagi pola yang memang periodik dan lengkap; pola dengan variasi, kerusakan, atau batas pemasangan perlu dianalisis terpisah. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Kandidat motif dan kisi translasi membatasi transformasi yang perlu diuji pada Subbab C serta menjadi dasar menilai pengulangan pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap motif yang paling menonjol pasti paling kecil, atau menganggap setiap translasi yang memindahkan satu ubin juga mempertahankan seluruh pola.</p>
</details>

<details>
<summary><h3>C. Memeriksa simetri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguji apakah transformasi isometri mempertahankan pola beserta atribut yang telah ditetapkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali translasi, rotasi, refleksi, dan refleksi geser yang benar-benar membawa pola ke dirinya sendiri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Isometri bidang mempertahankan jarak; empat jenis yang diperiksa ialah identitas, translasi, rotasi, refleksi, dan refleksi geser.</li>
<li>Simetri harus mempertahankan seluruh pola, termasuk warna dan orientasi, jika keduanya dianggap bagian dari pola.</li>
<li>Rotasi berpusat di $c$ dengan sudut $\theta$ memetakan $x$ menjadi $c+R_\theta(x-c)$.</li>
<li>Refleksi pada garis dapat mengubah orientasi; bentuk yang sama belum tentu cocok jika warna atau arah motif berubah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi $g$ adalah simetri pola $S$ jika $g(S)=S$. Matriks rotasi sudut $\theta$ adalah $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$. Refleksi pada garis merupakan isometri yang membalik orientasi. Refleksi geser adalah komposisi refleksi dan translasi sejajar garis refleksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ajukan transformasi kandidat, tentukan pusat atau sumbu serta parameter pergeserannya, kemudian cocokkan titik acuan dan warna sebelum dan sesudah transformasi. Untuk rotasi, uji apakah sudut dan pusat membawa susunan motif ke posisi yang sama. Untuk refleksi, periksa pasangan titik yang berjarak sama terhadap sumbu. Pada sampel terbatas, tandai hasil sebagai cocok pada daerah teramati, bukan bukti simetri global.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Empat motif identik berada pada $(1,0),(0,1),(-1,0),(0,-1)$ dan pola yang dinyatakan hanya terdiri atas empat titik ini. Rotasi $90^\circ$ terhadap asal memetakan $(1,0)$ ke $(0,1)$ dan memutar keempat titik, sehingga pola titik tersebut tetap. Jika tiap motif memiliki panah yang mengarah radial, simetri itu juga mempertahankan arah panah.</li>
<li><strong>Latihan 1:</strong> Uji refleksi terhadap sumbu-$y$ untuk pola titik $(1,0)$ dan $(-1,0)$ yang masing-masing diberi warna berbeda.</li>
<li><strong>Latihan 2:</strong> Pada pola panah berulang, jelaskan data yang perlu dibandingkan untuk menguji rotasi $180^\circ$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pengujian visual hanya memberi bukti sekuat data yang tersedia. Tidak dibahas pengenalan otomatis pola dari citra atau estimasi galat pengukuran secara komputasional. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Transformasi yang lolos uji menjadi kandidat anggota grup simetri pada Subbab E; pola translasi yang lolos juga dinilai keberulangannya pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menguji bentuk luar saja, mengabaikan warna dan arah, atau menyebut rotasi sebagai simetri karena satu motif tunggal tampak cocok tanpa memeriksa semua motif.</p>
</details>

<details>
<summary><h3>D. Menilai pengulangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengukur keteraturan pengulangan dan membedakan periodisitas dari kemiripan lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah pola berulang dalam satu atau dua arah dan menghitung ukuran dasar pengulangannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periode adalah translasi tak nol yang mempertahankan pola.</li>
<li>Dua periode tak sejajar memungkinkan kisi translasi dua dimensi.</li>
<li>Luas sel kisi dihitung dari determinan pasangan vektor periode.</li>
<li>Pengulangan yang tampak pada cuplikan harus dibedakan dari periodisitas pola ideal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan translasi pola ialah $L=\{v\in\mathbb{R}^2:S+v=S\}$. Jika $u,v\in L$ tidak sejajar, kisi yang dibangkitkan keduanya adalah $\mathbb{Z}u+\mathbb{Z}v$. Luas jajaran genjang selnya ialah $A=|\det(u,v)|=|u_xv_y-u_yv_x|$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi perpindahan antarpusat motif yang berulang, lalu uji apakah pergeseran mempertahankan keseluruhan susunan, termasuk warna dan arah. Catat dua vektor periode terkecil yang dapat dipastikan dan hitung determinannya. Bandingkan beberapa salinan berturutan, bukan hanya dua motif. Bila periode terkecil tidak dapat ditentukan dari cuplikan, laporkan periode kandidat dan rentang pengamatan secara eksplisit.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $u=(2,0)$ dan $v=(1,1)$ sebagai periode. Maka $A=|2\cdot1-0\cdot1|=2$ satuan luas. Hal ini menyatakan luas sel untuk kisi yang dibangkitkan kedua vektor tersebut, bukan bahwa keduanya pasti periode terkecil pola.</li>
<li><strong>Latihan 1:</strong> Hitung luas sel untuk $u=(3,0)$ dan $v=(0,2)$, lalu nyatakan satuannya jika koordinat diukur dalam sentimeter.</li>
<li><strong>Latihan 2:</strong> Sebuah foto menunjukkan empat pengulangan motif yang serupa. Jelaskan mengapa pengamatan itu belum membuktikan bahwa pola berlanjut tanpa batas.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini mencakup pengulangan translasi pada bidang; tidak mengklasifikasikan seluruh tipe grup wallpaper atau pola tak periodik. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Vektor periode yang diperoleh membantu menetapkan sel fundamental dan menyediakan translasi yang diuji sebagai elemen grup pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut satu vektor perpindahan sebagai bukti periodisitas dua dimensi, atau menghitung luas sel tanpa memastikan kedua vektor tidak sejajar.</p>
</details>

<details>
<summary><h3>E. Memeriksa sifat grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa apakah himpunan simetri pola memenuhi aksioma grup melalui komposisi transformasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan identitas, penutupan, invers, dan asosiativitas untuk menata transformasi simetri sebagai grup.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operasi grup simetri adalah komposisi transformasi: $(g\circ h)(x)=g(h(x))$.</li>
<li>Identitas mempertahankan setiap titik; invers membatalkan transformasi.</li>
<li>Komposisi asosiatif, dan komposisi dua simetri pola tetap merupakan simetri pola.</li>
<li>Grup dihedral $D_n$ menggambarkan simetri suatu bangun beraturan bersisi $n$, bukan otomatis seluruh simetri pola ubin tak terbatas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Grup adalah himpunan tak kosong $G$ dengan operasi biner yang tertutup dan asosiatif, memiliki identitas $e$, serta setiap $g\in G$ memiliki invers $g^{-1}\in G$. Himpunan semua isometri yang memenuhi $g(S)=S$ membentuk grup di bawah komposisi. Untuk simetri persegi sebagai bangun, grup dihedral $D_4$ memiliki $8$ unsur: empat rotasi dan empat refleksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftarkan transformasi yang telah diuji, termasuk identitas. Komposisikan pasangan transformasi dan pastikan hasilnya masih dalam daftar. Periksa invers tiap unsur dan gunakan asosiativitas komposisi fungsi. Untuk rotasi seperempat putaran persegi, tulis $r^4=e$; untuk refleksi $s$, berlaku $s^2=e$. Relasi ini membantu mengenali struktur dihedral, tetapi tidak menggantikan pemeriksaan bahwa daftar unsur lengkap.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pada persegi berpusat di asal, misalkan $r$ rotasi $90^\circ$ dan $s(x,y)=(x,-y)$. Maka $r^4=e$ dan $s^2=e$. Selain itu, $srs=r^{-1}$, sehingga komposisi rotasi dan refleksi menghasilkan simetri persegi yang termasuk dalam $D_4$.</li>
<li><strong>Latihan 1:</strong> Untuk himpunan transformasi $\{e,r,r^2,r^3\}$ dengan $r^4=e$, tentukan invers dari $r$ dan identifikasi grupnya.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa dua transformasi yang masing-masing cocok pada cuplikan foto belum cukup untuk membuktikan bahwa seluruh simetri pola ideal membentuk daftar yang lengkap.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini memeriksa struktur grup secara elementer; klasifikasi lengkap grup wallpaper, pembuktian seluruh teorema klasifikasi, dan pemetaan konformal tidak dibahas. (Rujukan utama: Judson (2024, LibreTexts 12.2); Martin (1982)).</p>
<h4>Keterkaitan</h4>
<p>Hasil pendataan, pemilihan motif dasar, pengujian isometri, dan penilaian periode pada Subbab A sampai D menyediakan kandidat unsur grup yang diuji di sini.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap banyak simetri yang terlihat berarti daftar lengkap, mencampur operasi komposisi dengan penjumlahan vektor, atau menerapkan $D_n$ pada pola tak terbatas tanpa menetapkan objek yang disimetrikan.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Proyek mini katalog simetri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan katalog simetri untuk tiga bangun datar berhingga melalui pemilihan objek, penghitungan isometri yang mempertahankan bangun, pencatatan komposisi, dan penyajian hasil. Fokusnya pada simetri objek, bukan klasifikasi seluruh grup hingga, wallpaper, pemetaan konformal, atau transformasi afin umum.</p>

<details>
<summary><h3>A. Memilih tiga bangun</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan objek dan aturan pengamatan agar perbandingan simetri dapat diuji secara konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih tiga bangun datar dengan kelompok simetri yang dapat ditentukan secara eksplisit, lalu menyatakan asumsi tentang bentuk dan dimensinya.</p>
<h4>Poin bahasan</h4><ul>
<li>Simetri bangun didefinisikan relatif terhadap himpunan titik yang membentuk bangun, bukan terhadap gambar yang kebetulan tampak serupa.</li>
<li>Pilih segitiga sama sisi, persegi, dan persegi panjang yang bukan persegi. Ketiganya memiliki simetri yang berbeda dan dapat dipetakan melalui titik sudut.</li>
<li>Anggap sisi bangun tidak diberi warna, pola, atau arah. Penanda tambahan dapat mengurangi simetri dan harus dinyatakan sebagai objek yang berbeda.</li>
<li>Gunakan isometri bidang: transformasi yang mempertahankan jarak. Untuk katalog bangun terbatas, uji transformasi yang membawa seluruh bangun tepat ke dirinya sendiri.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk bangun $X\subset\mathbb{R}^2$, grup simetrinya adalah $G(X)=\{g:g\text{ isometri bidang dan }g(X)=X\}$. Simbol $e$ menyatakan identitas. Rotasi ditulis $r_\theta$, dengan pusat yang dinyatakan atau dipahami sebagai pusat bangun; refleksi ditulis $s_\ell$, dengan sumbu $\ell$. Untuk persegi panjang bukan persegi, panjang sisi-sisinya diasumsikan berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu objek geometris $X$, termasuk ukuran relatif dan penanda yang ada. Buat daftar kandidat isometri: rotasi, refleksi, dan, bila relevan, simetri luncur. Uji setiap kandidat dengan syarat $g(X)=X$. Isometri yang hanya memindahkan bangun ke posisi lain pada kertas, tetapi tidak mempertahankan $X$ sebagai himpunan, tidak masuk $G(X)$. Catat pusat dan sumbu yang membuat uji dapat diulang.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Ambil segitiga sama sisi dengan pusat di asal dan titik sudut pada sudut polar $0,2\pi/3,4\pi/3$. Rotasi $r_{2\pi/3}$ mengirim setiap sudut ke sudut berikutnya, sehingga mempertahankan ketiga titik sudut dan seluruh segitiga. Refleksi pada garis melalui satu titik sudut dan titik tengah sisi di hadapannya juga mempertahankan segitiga. Keduanya adalah kandidat anggota $G(X)$.</li>
<li><strong>Latihan 1:</strong> Pilih persegi panjang dengan sisi $a=4$ dan $b=2$. Nyatakan semua data yang perlu dicatat agar uji simetrinya tidak keliru dianggap sebagai uji persegi.</li>
<li><strong>Latihan 2:</strong> Tambahkan satu titik berwarna pada salah satu sudut persegi. Jelaskan mengapa grup objek bertanda dapat berbeda dari grup persegi tanpa tanda.</li>
</ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas bangun dengan batas tak berhingga, pola berulang, atau simetri aproksimatif akibat gambar tangan. Simetri harus tepat, bukan sekadar tampak hampir sama. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4><p>Pilihan objek menentukan himpunan yang diuji pada Subbab B. Untuk pengertian transformasi dan isometri, gunakan pembahasan LibreTexts 4.1, 7.4 dan Martin (1982); pengantar grup dihedral relevan untuk segitiga sama sisi dan persegi.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan simetri objek dengan kesamaan ukuran bangun, mengabaikan tanda atau pola yang telah ditambahkan, serta menyebut perpindahan pada kertas sebagai simetri tanpa memeriksa syarat $g(X)=X$.</p>
</details>

<details>
<summary><h3>B. Menghitung anggota grup</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung semua simetri tiap bangun dengan argumen yang menyingkirkan kemungkinan anggota yang terlewat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan orde grup simetri segitiga sama sisi, persegi, dan persegi panjang bukan persegi, serta menyebutkan jenis anggotanya.</p>
<h4>Poin bahasan</h4><ul>
<li>Rotasi yang mempertahankan segitiga sama sisi adalah rotasi berpusat di pusatnya dengan sudut kelipatan $2\pi/3$.</li>
<li>Persegi memiliki empat rotasi dan empat refleksi, sehingga grupnya dihedral berorde delapan.</li>
<li>Persegi panjang bukan persegi hanya memiliki rotasi setengah putaran dan dua refleksi pada garis tengahnya, selain identitas.</li>
<li>Orde grup adalah banyaknya transformasi berbeda, bukan banyaknya cara menggambarkan transformasi yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Orde grup ditulis $|G|$. Grup dihedral $D_n$ di sini berarti grup simetri suatu poligon beraturan bersisi $n$, termasuk rotasi dan refleksi, sehingga $|D_n|=2n$. Notasi ini dinyatakan eksplisit karena konvensi penamaan $D_n$ dapat berbeda antar sumber. Untuk grup simetri persegi panjang bukan persegi digunakan daftar anggotanya secara langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap objek, identifikasi pusat, sudut rotasi, dan sumbu refleksi. Daftarkan transformasi sebagai fungsi, lalu buang duplikasi. Segitiga sama sisi memiliki $3$ rotasi, yaitu $e,r_{2\pi/3},r_{4\pi/3}$, dan $3$ refleksi, maka $|G|=6$. Persegi memiliki $4$ rotasi dan $4$ refleksi, maka $|G|=8$. Persegi panjang bukan persegi memiliki $e$, rotasi $\pi$, dan dua refleksi pada garis tengah horizontal dan vertikal, maka $|G|=4$. Tidak ada refleksi diagonal pada persegi panjang tersebut karena menukar sisi-sisi dengan panjang berbeda.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk persegi panjang dengan titik sudut $(\pm a,\pm b)$, $a\ne b$, transformasi $(x,y)\mapsto(-x,-y)$ mempertahankan keempat titik. Refleksi $(x,y)\mapsto(x,-y)$ dan $(x,y)\mapsto(-x,y)$ juga mempertahankannya. Bersama identitas, daftar ini berisi empat transformasi berbeda. Rotasi $\pi/2$ mengirim titik $(a,b)$ ke $(-b,a)$, yang bukan titik sudut persegi panjang jika $a\ne b$.</li>
<li><strong>Latihan 1:</strong> Tuliskan keenam anggota grup segitiga sama sisi dalam bentuk rotasi dan refleksi. Jelaskan mengapa tidak ada rotasi lain.</li>
<li><strong>Latihan 2:</strong> Buktikan dengan panjang diagonal atau koordinat bahwa refleksi diagonal mempertahankan persegi tetapi tidak mempertahankan persegi panjang bukan persegi.</li>
</ul>
<h4>Batas Cakupan</h4><p>Penghitungan ini berlaku untuk bangun ideal dengan ukuran tepat dan tanpa hiasan. Tidak dibahas simetri yang hanya mempertahankan kerangka berwarna atau bangun berlabel. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4><p>Hasil orde menjadi pemeriksaan awal untuk tabel komposisi pada Subbab C. Struktur segitiga sama sisi dan persegi sejalan dengan grup dihedral dalam LibreTexts 3.3 dan pembahasan transformasi simetri oleh Martin (1982).</p>
<h4>Kesalahan umum</h4><p>Menghitung sudut rotasi $0$ dan $2\pi$ sebagai dua anggota, menganggap setiap poligon memiliki semua refleksi, atau memakai rumus $|D_n|=2n$ sebelum memastikan bangun benar-benar poligon beraturan.</p>
</details>

<details>
<summary><h3>C. Menyusun tabel simetri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merekam komposisi simetri dengan konvensi operasi yang dinyatakan jelas dan dapat diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat tabel Cayley untuk grup yang dipilih atau menyajikan tabel aksi yang lebih ringkas, lalu memeriksa konsistensi hasilnya.</p>
<h4>Poin bahasan</h4><ul>
<li>Operasi grup adalah komposisi transformasi. Tetapkan konvensi, misalnya $ab=a\circ b$, yang berarti $b$ dilakukan lebih dahulu.</li>
<li>Tabel Cayley memuat satu baris dan satu kolom untuk setiap anggota, dengan entri hasil komposisi.</li>
<li>Untuk grup berorde enam atau delapan, tabel penuh dapat disertai tabel aksi pada titik sudut agar makna geometri terlihat.</li>
<li>Uji identitas, penutupan, invers, dan konsistensi komposisi sebelum tabel dimasukkan ke katalog.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tabel Cayley grup $G$ pada entri baris $a$ dan kolom $b$ berisi $ab$. Identitas memenuhi $ea=ae=a$. Invers $a^{-1}$ memenuhi $aa^{-1}=a^{-1}a=e$. Ambil grup persegi panjang bukan persegi dengan $G=\{e,h,v,q\}$, dengan $h(x,y)=(x,-y)$, $v(x,y)=(-x,y)$, dan $q(x,y)=(-x,-y)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun urutan label tetap pada baris dan kolom. Hitung setiap entri melalui komposisi fungsi, bukan melalui dugaan dari gambar. Untuk empat simetri persegi panjang tersebut, $h^2=v^2=q^2=e$, $hv=vh=q$, $hq=qh=v$, dan $vq=qv=h$. Karena itu tabelnya adalah:<br/>$\begin{array}{c|cccc} \circ&e&h&v&q\\\hline e&e&h&v&q\\h&h&e&q&v\\v&v&q&e&h\\q&q&v&h&e\end{array}$<br/>Periksa bahwa setiap baris dan kolom memuat seluruh anggota tepat sekali. Untuk grup dihedral, gunakan aturan $r^n=e$, $s^2=e$, dan $sr=r^{-1}s$ untuk membangun tabel, dengan urutan operasi yang sama.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Dengan konvensi $hv=h\circ v$, titik $(x,y)$ terlebih dahulu dipetakan oleh $v$ menjadi $(-x,y)$, kemudian oleh $h$ menjadi $(-x,-y)$. Jadi $hv=q$. Perhitungan sebaliknya juga memberi $vh=q$, sehingga kedua refleksi ini komutatif dalam grup persegi panjang tersebut.</li>
<li><strong>Latihan 1:</strong> Buat tabel Cayley untuk $\{e,r,r^2\}$ dengan $r^3=e$, menggunakan urutan $e,r,r^2$.</li>
<li><strong>Latihan 2:</strong> Pada persegi, pilih rotasi seperempat putaran $r$ dan refleksi $s$. Verifikasi $srs=r^{-1}$ dengan menerapkan kedua ruas pada keempat titik sudut.</li>
</ul>
<h4>Batas Cakupan</h4><p>Tabel hanya mencatat komposisi simetri objek yang telah dipastikan anggotanya. Tabel tidak menggantikan bukti bahwa daftar transformasi tersebut lengkap, dan tidak memuat semua isometri bidang. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4><p>Tabel mengubah hasil penghitungan Subbab B menjadi struktur aljabar yang bisa dibandingkan. Relasi dihedral menghubungkan geometri poligon dengan grup pada LibreTexts 3.3; pengujian komposisi memakai gagasan transformasi dan isometri.</p>
<h4>Kesalahan umum</h4><p>Membalik urutan komposisi tanpa mengubah konvensi, mengisi tabel hanya dari pola visual, atau menghasilkan entri di luar daftar anggota grup. Kesalahan satu entri dapat membuat tabel tidak konsisten dengan aksi transformasi.</p>
</details>

<details>
<summary><h3>D. Memamerkan katalog</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan temuan dalam format visual yang memisahkan objek, transformasi, bukti, dan hasil hitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun katalog yang memungkinkan pembaca mengenali setiap bangun, memeriksa simetrinya, dan membandingkan hasil tanpa menebak notasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Untuk tiap bangun, tampilkan gambar berlabel, pusat rotasi, sumbu refleksi, daftar anggota, dan orde grup.</li>
<li>Bedakan transformasi dengan warna atau kode yang konsisten; sertakan legenda dan arah rotasi positif.</li>
<li>Masukkan satu tabel komposisi penuh atau tabel ringkas yang relevan, serta contoh verifikasi melalui koordinat.</li>
<li>Gunakan gambar sebagai ilustrasi, bukan sebagai satu-satunya pembuktian. Keterangan harus menyatakan ukuran relatif dan asumsi tanpa penanda.</li>
<li>Bandingkan tiga grup melalui orde dan jenis simetri, bukan melalui kesan bahwa gambar tertentu “lebih simetris”.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Katalog adalah kumpulan entri terstruktur; setiap entri memuat objek $X$, grup $G(X)$, representasi visual, dan justifikasi. Label seperti $r$ dan $s$ hanya berlaku di dalam entri yang bersangkutan kecuali disepakati sebaliknya. Sumbu refleksi ditulis sebagai garis, sedangkan rotasi dilengkapi sudut dan pusat.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan urutan tetap: (1) gambar dan definisi objek, (2) daftar simetri beserta pusat atau sumbu, (3) orde $|G(X)|$, (4) tabel atau aturan komposisi, (5) satu pemeriksaan eksplisit, dan (6) catatan batas. Untuk penggambaran titik sudut, pilih koordinat sederhana. Persegi dapat memakai $(\pm1,\pm1)$; rotasi seperempat putaran adalah $(x,y)\mapsto(-y,x)$. Cantumkan bahwa arah rotasi positif diukur berlawanan arah jarum jam.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Entri persegi dapat menyatakan $G=D_4$, dengan konvensi $|D_4|=8$: rotasi $0,\pi/2,\pi,3\pi/2$ dan refleksi pada dua diagonal serta dua garis tengah. Untuk titik $(1,1)$, rotasi $\pi/2$ menghasilkan $(-1,1)$, yang tetap titik sudut persegi. Entri mencatat $|G|=4+4=8$.</li>
<li><strong>Latihan 1:</strong> Buat rancangan satu halaman untuk ketiga bangun. Pastikan setiap garis refleksi dapat dibedakan dan tetap terbaca dalam cetak hitam putih.</li>
<li><strong>Latihan 2:</strong> Tukar katalog dengan pembaca lain. Minta pembaca mengidentifikasi satu anggota grup dari gambar dan memeriksa satu komposisi tanpa penjelasan lisan.</li>
</ul>
<h4>Batas Cakupan</h4><p>Proyek ini tidak menuntut perangkat lunak geometri, animasi, atau pengelompokan pola wallpaper. Tampilan digital boleh digunakan, tetapi simbol dan klaim matematis tetap harus dapat dibaca serta diverifikasi. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4><p>Representasi gambar dan daftar transformasi menerapkan gagasan isometri pada LibreTexts 7.4. Pembahasan grup wallpaper dalam LibreTexts 12.2 hanya menjadi konteks pembeda: katalog ini mengkaji simetri bangun tunggal, bukan pola periodik.</p>
<h4>Kesalahan umum</h4><p>Membuat gambar tidak sebanding sehingga persegi tampak persegi panjang, menyembunyikan pusat atau sumbu, memberi label berbeda untuk transformasi yang sama, serta menampilkan tabel tanpa menjelaskan urutan operasi.</p>
</details>

<details>
<summary><h3>E. Menuliskan hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengarahkan penulisan kesimpulan yang merangkum bukti, membandingkan grup, dan menyatakan batas proyek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menulis laporan singkat yang menyatakan objek, hasil penghitungan, aturan komposisi, serta alasan matematis di balik perbedaan simetrinya.</p>
<h4>Poin bahasan</h4><ul>
<li>Laporkan jumlah dan jenis simetri tiap objek, lalu dukung dengan daftar atau tabel yang dapat dicek.</li>
<li>Bedakan pengamatan dari bukti: gambar memberi petunjuk, sedangkan koordinat, jarak, dan pemetaan titik mendukung klaim.</li>
<li>Bandingkan sifat grup: orde, keberadaan refleksi, dan apakah komposisi komutatif.</li>
<li>Sebutkan asumsi idealisasi, termasuk sisi tepat sama atau berbeda, ketiadaan penanda, dan penggunaan isometri eksak.</li>
<li>Rujuk sumber untuk konsep yang digunakan tanpa mengklaim bahwa sumber membahas hasil spesifik proyek ini.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Hasil proyek adalah pernyataan yang didukung prosedur dan bukti terukur. Isomorfisme grup berarti korespondensi bijektif yang mempertahankan operasi; dua katalog dapat menyebut grup yang isomorfik walaupun label transformasinya berbeda. Kesimpulan tidak boleh menyamakan kesamaan orde dengan isomorfisme tanpa pemeriksaan operasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun laporan dengan urutan: definisi tiga objek; metode uji $g(X)=X$; daftar anggota dan orde; tabel komposisi; perbandingan; keterbatasan; sumber. Simpulkan secara spesifik: segitiga sama sisi memiliki orde $6$, persegi orde $8$, dan persegi panjang bukan persegi orde $4$. Untuk menguji sifat komutatif, bandingkan $ab$ dengan $ba$ pada pasangan yang dipilih. Grup persegi panjang bukan persegi pada contoh ini komutatif; grup persegi tidak komutatif, sebagaimana terlihat dari relasi $sr=r^{-1}s$ untuk rotasi seperempat putaran dan refleksi yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Kesimpulan yang dapat dipertanggungjawabkan: “Dengan asumsi bangun tidak bertanda, diperoleh orde simetri $6$, $8$, dan $4$ berturut-turut untuk segitiga sama sisi, persegi, dan persegi panjang bukan persegi. Persegi panjang memiliki dua refleksi pada garis tengah dan rotasi setengah putaran; persegi memiliki tambahan refleksi diagonal dan rotasi seperempat putaran. Tabel komposisi persegi panjang menunjukkan operasi komutatif, sedangkan relasi dihedral pada persegi menunjukkan bahwa komposisi secara umum tidak komutatif.”</li>
<li><strong>Latihan 1:</strong> Tulis kesimpulan maksimal 120 kata yang membandingkan ketiga grup dan mencantumkan satu bukti koordinat.</li>
<li><strong>Latihan 2:</strong> Periksa draf laporan: tandai klaim yang hanya didukung gambar, perbaiki notasi, dan tambahkan asumsi yang belum disebutkan.</li>
</ul>
<h4>Batas Cakupan</h4><p>Laporan tidak menggeneralisasi hasil tiga contoh menjadi pernyataan untuk semua bangun. Pemetaan konformal dan transformasi afin umum tidak diperlukan untuk klasifikasi simetri isometrik pada proyek ini. (Rujukan utama: Martin (1982); Judson (2024, LibreTexts 12.2)).</p>
<h4>Keterkaitan</h4><p>Martin (1982) dan LibreTexts 3.3, 4.1, serta 7.4 mendukung bahasa transformasi, isometri, dan grup dihedral yang dipakai dalam laporan. LibreTexts 11.1 dan 14.1 membahas kelas pemetaan lain, sedangkan LibreTexts 12.2 memperluas konteks ke pola periodik; semuanya berada di luar klaim hasil katalog bangun tunggal. ETH Zurich (2023), Geometry 2023, dapat digunakan sebagai konteks pembelajaran geometri tanpa menggantikan pembuktian proyek.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan semua bangun berorde sama mempunyai grup yang sama, menulis “simetris” tanpa menyebut transformasi, mengutip sumber seolah-olah sumber telah menghitung objek pilihan, atau mengabaikan bahwa penambahan warna dan label dapat mengubah grup.</p>
</details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Martin, G. E. (1982). <em>Transformation Geometry: An Introduction to Symmetry</em>. New York: Springer.</li>
  <li>Ernst, D. C. (2022). <em>An Inquiry-Based Approach to Abstract Algebra: 4.2 Dihedral Groups</em>. Mathematics LibreTexts. <a href="https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/An_Inquiry-Based_Approach_to_Abstract_Algebra_(Ernst)/04%3A_Families_of_Groups/4.02%3A_Dihedral_Groups">https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/An_Inquiry-Based_Approach_to_Abstract_Algebra_(Ernst)/04%3A_Families_of_Groups/4.02%3A_Dihedral_Groups</a></li>
  <li>Fitch, M. (2022). <em>An IBL Introduction to Geometries: 4.1 Transformation</em>. Mathematics LibreTexts. <a href="https://math.libretexts.org/Bookshelves/Geometry/An_IBL_Introduction_to_Geometries_(Mark_Fitch)/04%3A_Transformational_Geometry/4.01%3A_New_Page">https://math.libretexts.org/Bookshelves/Geometry/An_IBL_Introduction_to_Geometries_(Mark_Fitch)/04%3A_Transformational_Geometry/4.01%3A_New_Page</a></li>
  <li>Judson, T. W. (2024). <em>Abstract Algebra: Theory and Applications, Section 12.2 Symmetry</em>. Mathematics LibreTexts. <a href="https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra%3A_Theory_and_Applications_(Judson)/12%3A_Matrix_Groups_and_Symmetry/12.02%3A_Symmetry">https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra%3A_Theory_and_Applications_(Judson)/12%3A_Matrix_Groups_and_Symmetry/12.02%3A_Symmetry</a></li>
  <li>Mount Royal University (2026). <em>Abstract Algebra I: 3.3 Dihedral Groups (Group of Symmetries)</em>. Mathematics LibreTexts. <a href="https://math.libretexts.org/Courses/Mount_Royal_University/Abstract_Algebra_I/Chapter_3%3A_Permutation_Groups/3.3%3A_Dihedral_Groups_(Group_of_Symmetries)">https://math.libretexts.org/Courses/Mount_Royal_University/Abstract_Algebra_I/Chapter_3%3A_Permutation_Groups/3.3%3A_Dihedral_Groups_(Group_of_Symmetries)</a></li>
  <li>Orloff, J. (2023). <em>Complex Variables with Applications: 11.1 Geometric Definition of Conformal Mappings</em>. Mathematics LibreTexts. <a href="https://math.libretexts.org/Bookshelves/Analysis/Complex_Variables_with_Applications_(Orloff)/11%3A_Conformal_Transformations/11.01%3A_Geometric_Definition_of_Conformal_Mappings">https://math.libretexts.org/Bookshelves/Analysis/Complex_Variables_with_Applications_(Orloff)/11%3A_Conformal_Transformations/11.01%3A_Geometric_Definition_of_Conformal_Mappings</a></li>
  <li>Petrunin, A. (2021). <em>Euclidean Plane and its Relatives: 14.1 Affine transformations</em>. Mathematics LibreTexts. <a href="https://math.libretexts.org/Bookshelves/Geometry/Euclidean_Plane_and_its_Relatives_(Petrunin)/14%3A_Affine_Geometry/14.01%3A_Affine_transformations">https://math.libretexts.org/Bookshelves/Geometry/Euclidean_Plane_and_its_Relatives_(Petrunin)/14%3A_Affine_Geometry/14.01%3A_Affine_transformations</a></li>
  <li>SUNY Schenectady (2023). <em>A First Journey Through Linear Algebra: 7.4 Isometries</em>. Mathematics LibreTexts. <a href="https://math.libretexts.org/Courses/SUNY_Schenectady_County_Community_College/A_First_Journey_Through_Linear_Algebra/07%3A_Inner_Product_Spaces/7.04%3A_Isometries">https://math.libretexts.org/Courses/SUNY_Schenectady_County_Community_College/A_First_Journey_Through_Linear_Algebra/07%3A_Inner_Product_Spaces/7.04%3A_Isometries</a></li>
  <li>ETH Zurich (2023). <em>Geometry 2023 Lecture Notes</em>. <a href="https://metaphor.ethz.ch/x/2023/fs/401-2534-00L/lib/geometrie.2023.script-post-9jun23.pdf">https://metaphor.ethz.ch/x/2023/fs/401-2534-00L/lib/geometrie.2023.script-post-9jun23.pdf</a></li>
</ul>
