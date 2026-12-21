<h1>Grafika 3D: Vertex, Matrix, dan Pipeline</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Grafika 3D (sistem koordinat dan vektor 3D, koordinat homogen 4D, transformasi matriks 4×4: model, view, projection; rotasi Euler dan quaternion; clip space, perspective divide, viewport transform; rasterization pipeline berbasis edge function dan interpolasi korektif perspektif; depth buffer / z-buffer, presisi non-linear, reversed-Z; stencil buffer; culling; instancing dan optimasi cache vertex; aplikasi game, CAD, dan visualisasi ilmiah; serta pengujian/debugging pipeline). TIDAK membahas grafika 2D/kurva Bézier/compositing 2D (dibahas di Buku 01) dan TIDAK membahas rendering, model pencahayaan PBR, BRDF, shadow mapping, atau ray tracing (dibahas di Buku 05).</p>

<p><strong>Catatan:</strong> Blueprint ini ditulis dalam Bahasa Indonesia baku untuk memproduksi ebook teknis standar Amazon KDP dan Google Play Books. Setiap subbab dilengkapi rumus terverifikasi, contoh numerik terhitung, batas cakupan yang tegas, rujukan pustaka industri, serta daftar kesalahan umum yang sering muncul pada implementasi pipeline grafika 3D.</p>

<details>
<summary><h2>Bab 1: Fondasi Ruang 3D dan Representasi Geometri</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan arsitektur ruang tiga dimensi dari titik koordinat hingga mesh segitiga terindeks, menetapkan konvensi sumbu kanan-kiri serta tata letak memori vertex.</p>

  <details>
  <summary><h3>A. Sistem koordinat Kartesius 3D: tangan kanan dan tangan kiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan konvensi tangan kanan dan tangan kiri serta memilih satu standar sumbu bagi seluruh pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi sumbu +X, +Y, +Z menurut aturan tangan kanan (OpenGL, Vulkan) dan tangan kiri (Direct3D).</li>
    <li>Dampak pembalikan arah sumbu Z terhadap arah putar positif dan hasil cross product.</li>
    <li>Strategi konversi antar-konvensi saat mengimpor aset dari Blender ke mesin game.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis ortonormal $(\hat{i},\hat{j},\hat{k})$ dengan $\hat{i}\times\hat{j}=\hat{k}$ (tangan kanan) atau $-\hat{k}$ (tangan kiri); titik $P=(x,y,z)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi titik dari ruang tangan kanan ke tangan kiri: $P'=(x,y,-z)$ dan matriks refleksi $S_z=\mathrm{diag}(1,1,-1)$ dengan $\det(S_z)=-1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik $(3, 4, -5)$ pada ruang tangan kanan (sumbu $+Z$ keluar layar) dipetakan ke $(3, 4, 5)$ pada ruang tangan kiri; nilai $|P|=\sqrt{9+16+25}=\sqrt{50}\approx 7{,}071$ tetap konstan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sistem koordinat 3D; transformasi afin 2D dibahas di Buku 01 dan shading permukaan di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke Subbab 1.B tentang vektor dan operasi aljabar 3D. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, Bab 2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur matriks proyeksi tangan kanan dengan data aset tangan kiri sehingga model tampil terbalik depan-belakang.</p>

  </details>

  <details>
  <summary><h3>B. Vektor 3D: dot product, cross product, dan normalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang, sudut, proyeksi, serta vektor tegak lurus pada ruang tiga dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi dot product untuk sudut dan uji menghadap-depan.</li>
    <li>Cross product untuk membangun normal segitiga dan basis lokal.</li>
    <li>Pencegahan pembagian nol saat normalisasi vektor degenerat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor $\mathbf{u}=(u_x,u_y,u_z)$, norma $\|\mathbf{u}\|=\sqrt{u_x^2+u_y^2+u_z^2}$, satuan $\hat{u}=\mathbf{u}/\|\mathbf{u}\|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{u}\cdot\mathbf{v}=u_xv_x+u_yv_y+u_zv_z$; $\mathbf{u}\times\mathbf{v}=(u_yv_z-u_zv_y,\,u_zv_x-u_xv_z,\,u_xv_y-u_yv_x)$. Jaga $\|\mathbf{u}\|>\varepsilon$ ($10^{-6}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathbf{u}=(2,0,0)$ dan $\mathbf{v}=(0,3,4)$: $\mathbf{u}\cdot\mathbf{v}=0$ (sudut $90^\circ$), $\mathbf{u}\times\mathbf{v}=(0,-8,6)$, dengan panjang $\|\mathbf{u}\times\mathbf{v}\|=10$ (luas jajaran genjang).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas aljabar vektor 3D geometris; perhitungan pencahayaan berbasis $\mathbf{N}\cdot\mathbf{L}$ dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai hasil cross product Subbab 1.B untuk normalisasi segitiga di Subbab 1.D. Sumber: <em>Lengyel (2016), Foundations of Game Engine Development Vol. 1, Bab 1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menormalisasi vektor nol pada segitiga kolinear sehingga memicu nilai NaN di seluruh pipeline vertex.</p>

  </details>

  <details>
  <summary><h3>C. Titik, vektor, dan koordinat homogen 4D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan translasi, arah, dan titik tak hingga secara seragam dengan komponen keempat $w$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan titik ($w=1$) dan vektor arah ($w=0$) dalam transformasi afin.</li>
    <li>Makna geometris ruang proyektif $\mathbb{RP}^3$ dan dehomogenisasi $(x/w,y/w,z/w)$.</li>
    <li>Pemanfaatan $w$ pada titik di tak hingga untuk cahaya direksional dan proyeksi perspektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor homogen $P_h=(x,y,z,w)^T\in\mathbb{R}^4$; untuk titik $w=1$, untuk arah $w=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Translasi $T(\mathbf{t})P_h=(x+t_x w,\,y+t_y w,\,z+t_z w,\,w)^T$. Titik terpengaruh $\mathbf{t}$, sedangkan arah ($w=0$) kebal translasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\mathbf{t}=(5,-2,1)$, titik $(1,3,0,1)^T$ berpindah ke $(6,1,1,1)^T$, sedangkan arah $(1,0,0,0)^T$ tetap $(1,0,0,0)^T$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi homogen 4D; koordinat homogen 2D (3×3) dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat utama untuk matriks 4×4 di Bab 2. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, Bab 10</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan vektor normal dengan $w=1$ ke matriks model sehingga normal ikut tergeser oleh komponen translasi.</p>

  </details>

  <details>
  <summary><h3>D. Representasi mesh segitiga dan aturan winding order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun permukaan 3D dari daftar vertex, indeks segitiga, dan orientasi sisi depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan segitiga (selalu planar dan konveks) dibanding quad atau n-gon.</li>
    <li>Aturan winding order berlawanan arah jarum jam (CCW) dan searah jarum jam (CW).</li>
    <li>Penghematan memori memakai indexed triangle list dibanding non-indexed list.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesh $M=(V,I)$ dengan array vertex $V$ dan triple indeks $(i_0,i_1,i_2)\in I$; normal segitiga $\mathbf{n}=(v_1-v_0)\times(v_2-v_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran indexed cube: $8$ vertex $\times 12\text{ B}=96\text{ B}$ + $36$ indeks $\times 2\text{ B}=72\text{ B} = 168\text{ B}$; non-indexed: $36\times 12\text{ B}=432\text{ B}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kubus berindeks menghemat $(432-168)/432=61{,}1\%$ memori posisi dibanding segitiga non-indeks (bahkan lebih besar bila atribut UV dan normal ikut disimpan).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan struktur mesh dasar; optimasi cache GPU dibahas khusus di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk Vertex Buffer Object (Subbab 1.E). Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, Bab 16</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar dua indeks segitiga secara tidak sengaja sehingga winding order terbalik dan sisi depan hilang akibat culling.</p>

  </details>

  <details>
  <summary><h3>E. Atribut vertex dan tata letak memori: AoS vs SoA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang struktur buffer vertex (posisi, normal, UV, warna) agar efisien dibaca oleh GPU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan Array of Structures (AoS/interleaved) dan Structure of Arrays (SoA/non-interleaved).</li>
    <li>Perhitungan stride, offset, dan alignment 4-byte/16-byte.</li>
    <li>Dampak pemisahan buffer posisi saat depth-only pre-pass.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stride $S=\sum \mathrm{sizeof}(a_k)$ byte; offset atribut ke-$k$ adalah $O_k=\sum_{j<k}\mathrm{sizeof}(a_j)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Layout interleaved P3f-N3f-UV2f: $S=(3+3+2)\times 4=32\text{ B}$; offset posisi $0$, normal $12$, UV $24$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $100.000$ vertex, AoS berukuran $3.200.000\text{ B}\approx 3{,}05\text{ MiB}$. Saat depth-only pass, SoA hanya membaca $1.200.000\text{ B}$ (hemat bandwidth $62{,}5\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas layout buffer di CPU/GPU; alur programmable shader dibahas di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup fondasi ruang 3D sebelum memasuki aljabar matriks 4×4 di Bab 2. Sumber: <em>Khronos Group, Vulkan 1.3 Specification, Vertex Input Descriptions</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan padding alignment pada struct vertex sehingga GPU membaca komponen normal dan UV dalam posisi tergeser.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Matriks Transformasi Afin 4×4</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun matriks 4×4 untuk translasi, skala, rotasi dasar, dan shear, termasuk konvensi urutan perkalian vektor kolom vs baris.</p>

  <details>
  <summary><h3>A. Konvensi matriks: column-major vs row-major dan urutan perkalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan transpose dengan membedakan tata letak memori array dan urutan perkalian vektor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tata letak column-major (OpenGL, GLM) versus row-major (HLSL/Direct3D default).</li>
    <li>Perbedaan matematis vektor kolom ($M\mathbf{v}$) dan vektor baris ($\mathbf{v}^T M$).</li>
    <li>Komposisi transformasi berantai dari ruang lokal ke ruang dunia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elemen matriks $M_{rc}$ (baris $r$, kolom $c$); untuk vektor kolom $(AB)\mathbf{v}=A(B\mathbf{v})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila $M$ ditulis untuk vektor kolom, elemen translasi $(t_x,t_y,t_z)$ berada di kolom ke-4 (indeks flat column-major: $12,13,14$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan urutan $M=T\cdot R\cdot S$, skala $S$ diterapkan lebih dulu, lalu rotasi $R$, baru translasi $T$. Membalik menjadi $S\cdot R\cdot T$ ikut menskalakan offset translasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus matriks 4×4 ruang 3D; transformasi 3×3 ruang 2D sudah dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar semua matriks di Subbab 2.B–2.E dan transformasi kamera di Bab 4. Sumber: <em>Marschner & Shirley (2021), Bab 6</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan matriks translasi di sebelah kanan saat memakai konvensi vektor kolom sehingga objek mengorbit titik asal.</p>

  </details>

  <details>
  <summary><h3>B. Matriks translasi dan skala seragam maupun non-seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun matriks penggeseran dan penskalaan serta memeriksa sifat determinan dan inversnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku $T(t_x,t_y,t_z)$ dan $S(s_x,s_y,s_z)$.</li>
    <li>Efek skala negatif (refleksi) yang membalik determinan dan winding order.</li>
    <li>Perhitungan invers cepat tanpa eliminasi Gauss penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T(\mathbf{t})$ memiliki diagonal $1$ dan kolom terakhir $(t_x,t_y,t_z,1)^T$; $S(\mathbf{s})=\mathrm{diag}(s_x,s_y,s_z,1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$T(\mathbf{t})^{-1}=T(-\mathbf{t})$; $S(\mathbf{s})^{-1}=S(1/s_x,1/s_y,1/s_z)$ untuk $s_i\neq 0$; $\det(S)=s_xs_ys_z$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $S(2,3,1)$ pada titik $(1,2,4,1)^T$ dihasilkan $(2,6,4,1)^T$; bila $s_x=-1,s_y=1,s_z=1$, $\det(S)=-1$ sehingga seluruh segitiga perlu pembalikan winding.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada transformasi linier/afin 3D; animasi squash-and-stretch dibahas di cabang Animasi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai bersama matriks rotasi di Subbab 2.C untuk menyusun matriks Model di Bab 2.E. Sumber: <em>Dunn & Parberry (2011), 3D Math Primer, Bab 5</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan nol saat menghitung invers matriks skala yang salah satu sumbunya bernilai nol.</p>

  </details>

  <details>
  <summary><h3>C. Matriks rotasi sumbu utama (X, Y, Z) dan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan matriks rotasi $R_x(\theta), R_y(\theta), R_z(\theta)$ dan memverifikasi kelestarian panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan rotasi $R_x, R_y, R_z$ pada sistem tangan kanan.</li>
    <li>Sifat matriks ortogonal: $R^T R = I$, $\det(R)=+1$, dan $R^{-1}=R^T$.</li>
    <li>Preservasi jarak dan sudut (isometri murni).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$R_z(\theta)$ memutar bidang $XY$; $R_y(\theta)$ memutar $ZX$; $R_x(\theta)$ memutar $YZ$ sebesar sudut $\theta$ radian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $R_y(\theta)$: baris pertama $(\cos\theta,0,\sin\theta,0)$, baris ketiga $(-\sin\theta,0,\cos\theta,0)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik $(1,0,0,1)^T$ diputar $R_y(90^\circ)$ menghasilkan $(0,0,-1,1)^T$ dengan panjang tetap $\sqrt{0+0+1}=1$ dan $\det(R_y)=\cos^2\theta+\sin^2\theta=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas rotasi matriks dasar; representasi quaternion dibahas mendalam di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan komposisi transformasi di Subbab 2.E dan rotasi kamera di Bab 4. Sumber: <em>Lengyel (2016), Bab 2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis tanda minus yang salah pada $\sin\theta$ di $R_y(\theta)$ sehingga rotasi sumbu Y berlawanan arah.</p>

  </details>

  <details>
  <summary><h3>D. Matriks shear dan dekomposisi TRS (polar/affine)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami transformasi geser (shear) serta cara mengekstrak translasi, rotasi, dan skala dari matriks 4×4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk matriks shear $H_{xy}(k)$ dan kemunculannya akibat skala non-seragam pada hierarki.</li>
    <li>Dekomposisi cepat matriks afin bebas-shear menjadi $\mathbf{t}$, $\mathbf{s}$, dan $R$.</li>
    <li>Kapan perlu dekomposisi Gram-Schmidt atau polar decomposition.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks afin $M=[\mathbf{c}_0\;\mathbf{c}_1\;\mathbf{c}_2\;\mathbf{t}]$, panjang kolom $\|\mathbf{c}_i\|$ menyatakan skala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{t}=(M_{03},M_{13},M_{23})$; $s_i=\|\mathbf{c}_i\|_2$; kolom rotasi $r_i=\mathbf{c}_i/s_i$ (asumsi tanpa shear).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\mathbf{c}_0=(2,0,0),\mathbf{c}_1=(0,3,0),\mathbf{c}_2=(0,0,1)$ dan $\mathbf{t}=(4,5,6)$, maka $s=(2,3,1)$ dan $R=I_3$. Jika $\mathbf{c}_0\cdot\mathbf{c}_1\neq 0$, terdapat komponen shear.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada matriks afin geometris; blending matriks skinning dibahas di cabang Animasi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam transformasi normal pada Subbab 2.E. Sumber: <em>Akenine-Möller et al. (2018), Bab 4</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap matriks 4×4 bebas shear lalu menormalisasi kolom tanpa mengecek ortogonalitas.</p>

  </details>

  <details>
  <summary><h3>E. Matriks normal (inverse-transpose) untuk vektor normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar vektor normal tetap tegak lurus terhadap permukaan segitiga setelah skala non-seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan matematis mengapa $\mathbf{n}'=M\mathbf{n}$ gagal pada skala non-seragam.</li>
    <li>Penurunan $\mathbf{n}'=(M_3^{-1})^T\mathbf{n}$ dari syarat $\mathbf{n}^T\mathbf{t}=0$.</li>
    <li>Penyederhanaan menjadi $M_3$ saja saat transformasi bersifat ortogonal atau skala seragam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tangen $\mathbf{t}$ dan normal $\mathbf{n}$: $\mathbf{n}'^T (M_3\mathbf{t})=0\implies \mathbf{n}'=(M_3^{-1})^T\mathbf{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $S=\mathrm{diag}(2,1,1)$: $(S^{-1})^T=\mathrm{diag}(0{,}5,1,1)$. Matriks ini hanya bagian $3\times 3$ atas-kiri dari Model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada permukaan miring dengan tangen $\mathbf{t}=(1,1,0)$ dan normal $\mathbf{n}=(-1,1,0)$: setelah $S(2,1,1)$, $\mathbf{t}'=(2,1,0)$. Memakai $S\mathbf{n}=(-2,1,0)$ memberi dot $-3\neq 0$; memakai $(S^{-1})^T\mathbf{n}=(-0{,}5,1,0)$ memberi dot $-1+1=0$ (tegak lurus).</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada transformasi geometris vektor normal; penggunaan normal pada model BRDF dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian transformasi Model sebelum membahas rotasi 3D lanjut di Bab 3. Sumber: <em>Marschner & Shirley (2021), Bab 6.2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan matriks ModelView langsung untuk transformasi normal pada objek yang diskalakan tidak seragam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Rotasi 3D Lanjut: Sudut Euler, Axis-Angle, dan Quaternion</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan tiga representasi rotasi 3D, membedah fenomena gimbal lock, dan merumuskan konversi serta interpolasi SLERP yang stabil.</p>

  <details>
  <summary><h3>A. Sudut Euler (pitch, yaw, roll) dan urutan rotasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan orientasi benda kaku menggunakan tiga sudut berturutan serta mengenali ambiguitas urutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan rotasi ekstrinsik (sumbu dunia) dan intrinsik (sumbu lokal).</li>
    <li>Konvensi populer Y-X-Z (game), Z-Y-X (penerbangan), dan X-Y-Z.</li>
    <li>Mengapa kombinasi sudut berbeda dapat menghasilkan orientasi yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rotasi komposit Euler: $R=R_y(\psi)R_x(\theta)R_z(\phi)$ untuk yaw $\psi$, pitch $\theta$, roll $\phi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan matriks dibaca dari kanan ke kiri pada vektor kolom: roll dahulu, lalu pitch, terakhir yaw.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rotasi $R_x(90^\circ)R_y(90^\circ)$ membawa $(1,0,0)$ ke $(0,1,0)$, sedangkan $R_y(90^\circ)R_x(90^\circ)$ membawa $(1,0,0)$ ke $(0,0,-1)$ — membuktikan non-komutativitas rotasi 3D.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada matematika orientasi untuk grafika; kendali rig karakter dibahas di cabang Animasi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke masalah gimbal lock di Subbab 3.B. Sumber: <em>Dunn & Parberry (2011), Bab 8</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sudut Euler dapat dijumlahkan per komponen layaknya vektor posisi 3D.</p>

  </details>

  <details>
  <summary><h3>B. Gimbal lock dan keterbatasan interpolasi sudut Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kondisi degenerasi hilangnya satu derajat kebebasan (DoF) saat sumbu tengah berputar $\pm 90^\circ$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme matematis runtuhnya dua sumbu rotasi menjadi kolinear pada pitch $\pm 90^\circ$.</li>
    <li>Fenomena lintasan melengkung tak terduga saat interpolasi linier sudut Euler.</li>
    <li>Kapan sudut Euler tetap cocok (kamera FPS terbatas pitch $[-89^\circ,89^\circ]$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $R=R_y(\psi)R_x(90^\circ)R_z(\phi)$, sudut $\psi$ dan $\phi$ bergabung menjadi satu fungsi $\sin(\psi+\phi)$ dan $\cos(\psi+\phi)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $\theta=\pi/2$, matriks menjadi fungsi tunggal $(\psi\pm\phi)$ sehingga mengubah yaw dan roll memutar benda pada sumbu dunia yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $(\psi=0^\circ,\theta=90^\circ,\phi=0^\circ)$ ke $(\psi=30^\circ,\theta=90^\circ,\phi=-30^\circ)$, hasil akhir identik dengan posisi awal karena $\psi+\phi=0^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi analisis pada representasi rotasi pipeline; kinematika terbalik dibahas di cabang Animasi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Mendorong penggunaan rumus Rodrigues (Subbab 3.C) dan quaternion (Subbab 3.D). Sumber: <em>Lengyel (2016), Bab 2.7</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan lerp langsung pada sudut yaw dari $350^\circ$ ke $10^\circ$ sehingga objek berputar $340^\circ$ ke arah yang salah.</p>

  </details>

  <details>
  <summary><h3>C. Rotasi axis-angle dan rumus Rodrigues</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun rotasi sebesar sudut $\theta$ mengelilingi sembarang sumbu satuan $\hat{k}$ di ruang 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi vektor $\mathbf{v}$ menjadi komponen sejajar dan tegak lurus terhadap $\hat{k}$.</li>
    <li>Bentuk vektor dan bentuk matriks $3\times 3$ dari rumus Rodrigues.</li>
    <li>Kelebihan untuk memutar objek mengelilingi sumbu engsel atau normal permukaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu satuan $\hat{k}=(k_x,k_y,k_z)$, $\|\hat{k}\|=1$, sudut $\theta$ radian, matriks skew-symmetric $K=[\hat{k}]_\times$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{v}'=\mathbf{v}\cos\theta+(\hat{k}\times\mathbf{v})\sin\theta+\hat{k}(\hat{k}\cdot\mathbf{v})(1-\cos\theta)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\hat{k}=(0,0,1),\theta=90^\circ,\mathbf{v}=(1,0,0)$: $\mathbf{v}'=(0)+((0,1,0))(1)+(0)=(0,1,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penurunan axis-angle; penerapannya pada dinamika benda tegar dibahas di cabang Simulasi Fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Mengait langsung ke konstruksi quaternion satuan di Subbab 3.D. Sumber: <em>Marschner & Shirley (2021), Bab 6.1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sumbu $\hat{k}$ yang belum dinormalisasi ke rumus Rodrigues sehingga menghasilkan distorsi skala.</p>

  </details>

  <details>
  <summary><h3>D. Aljabar quaternion satuan untuk rotasi 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mewakili rotasi bebas gimbal lock hanya dengan 4 bilangan skalar menggunakan aljabar Hamilton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen skalar-vektor $q=(w,x,y,z)=[\cos(\theta/2),\hat{k}\sin(\theta/2)]$.</li>
    <li>Perkalian Hamilton, konjugat $q^*$, dan rotasi vektor $\mathbf{v}'=q\mathbf{v}q^*$.</li>
    <li>Kesamaan ganda (double cover): $q$ dan $-q$ mewakili rotasi 3D yang persis sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Quaternion satuan memenuhi $w^2+x^2+y^2+z^2=1$; konjugat $q^*=(w,-x,-y,-z)=q^{-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sumbu $\hat{k}$ dan sudut $\theta$: $q=(\cos(\theta/2),\,k_x\sin(\theta/2),\,k_y\sin(\theta/2),\,k_z\sin(\theta/2))$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rotasi $90^\circ$ sumbu Z: $q=(\cos 45^\circ,0,0,\sin 45^\circ)=(0{,}7071,0,0,0{,}7071)$. Diterapkan pada $\mathbf{v}=(1,0,0)$ menghasilkan $(0,1,0)$ dengan galat $<10^{-4}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas aljabar quaternion untuk pipeline 3D; kurva animasi spline dibahas di cabang Animasi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan utama untuk interpolasi SLERP dan konversi matriks di Subbab 3.E. Sumber: <em>Akenine-Möller et al. (2018), Bab 4.3</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan normalisasi berkala setelah ratusan perkalian quaternion sehingga matriks rotasi ikut membesar atau mengecil.</p>

  </details>

  <details>
  <summary><h3>E. Konversi quaternion ke matriks 4×4 dan interpolasi NLERP/SLERP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah quaternion satuan ke matriks transformasi GPU serta menginterpolasi dua orientasi secara mulus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus konversi cepat quaternion satuan ke matriks rotasi $3\times 3$/$4\times 4$.</li>
    <li>Perbandingan kecepatan NLERP (normalized linear) dan kecepatan sudut konstan SLERP.</li>
    <li>Uji shortest-path ($q_1\cdot q_2 < 0 \implies$ balik tanda $q_2$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dot product $c=q_1\cdot q_2$, sudut antar-quaternion $\Omega=\arccos(c)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathrm{SLERP}(q_1,q_2,t)=\frac{\sin((1-t)\Omega)}{\sin\Omega}q_1+\frac{\sin(t\Omega)}{\sin\Omega}q_2$; fallback NLERP bila $\Omega<10^{-3}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $q_1=(1,0,0,0)$ dan $q_2=(0{,}7071,0,0,0{,}7071)$ pada $t=0{,}5$: $\Omega=45^\circ$, hasil $\mathrm{SLERP}=(0{,}9239,0,0,0{,}3827)$ yang setara rotasi tepat $45^\circ$ sumbu Z (dengan setengah-sudut $\theta/2 = 22{,}5^\circ$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada rumus konversi dan interpolasi dasar; blending skeletal multi-bone dibahas di cabang Animasi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan orientasi objek di Bab 3 dengan kamera di Bab 4. Sumber: <em>Shoemake (1985), Animating Rotation with Quaternion Curves</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak membalik tanda $q_2$ saat $q_1\cdot q_2 < 0$ sehingga rotasi mengambil lintasan panjang ($>180^\circ$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Hierarki Scene Graph, Ruang Lokal, dan Kamera (View Matrix)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkai matriks Model berjenjang dalam scene graph dan menurunkan matriks View kamera dari posisi, target, dan vektor atas dunia.</p>

  <details>
  <summary><h3>A. Rantai transformasi ruang: local, world, view, clip, NDC, screen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perjalanan koordinat vertex melewati enam ruang standar pipeline 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisis dan rentang koordinat tiap ruang dari ruang objek lokal hingga piksel layar.</li>
    <li>Pemisahan matriks Model ($M$), View ($V$), dan Projection ($P$).</li>
    <li>Mengapa pencahayaan umumnya dilakukan di ruang dunia atau ruang kamera (sebelum proyeksi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur koordinat: $\mathbf{v}_{\text{clip}}=P\cdot V\cdot M\cdot\mathbf{v}_{\text{local}}$, lalu $\mathbf{v}_{\text{ndc}}=\mathbf{v}_{\text{clip}}/w_c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koordinat lokal $\xrightarrow{M}$ Dunia $\xrightarrow{V}$ Kamera/View $\xrightarrow{P}$ Clip $\xrightarrow{\div w}$ NDC $\xrightarrow{\text{viewport}}$ Layar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik $(0,0,0,1)$ dengan $M$ translasi $(2,0,-5)$, $V=I$, dan $P$ perspektif berpindah dari asal objek ke $(2,0,-5)$ di ruang kamera sebelum diproyeksikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada transformasi ruang geometris; model pencahayaan di view/world space dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan keseluruhan bagi Bab 4–7. Sumber: <em>Akenine-Möller et al. (2018), Bab 2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua titik pasca-proyeksi sudah berada di rentang $[-1,1]$ sebelum pembagian perspektif oleh $w_c$.</p>

  </details>

  <details>
  <summary><h3>B. Hierarki scene graph dan perkalian matriks parent-child</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung transformasi dunia node anak melalui perkalian berantai matriks induk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur pohon node: setiap node menyimpan matriks lokal $M_{\text{local}}$.</li>
    <li>Traversal depth-first untuk menghitung $M_{\text{world}}=M_{\text{parent}}\cdot M_{\text{local}}$.</li>
    <li>Optimasi dirty flag agar tidak menghitung ulang sub-pohon statis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rantai $k$ node: $M_{\text{world}}^{(k)}=M_{\text{local}}^{(0)}\cdot M_{\text{local}}^{(1)}\cdots M_{\text{local}}^{(k)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat parent bertranslasi $\mathbf{t}_p$ dan berotasi $R_p$, posisi dunia child adalah $\mathbf{p}_w=R_p\mathbf{p}_c+\mathbf{t}_p$ (asumsi skala $1$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bahu di $(0,2,0)$ berotasi $R_z(90^\circ)$ dengan siku lokal $(1,0,0)$ menempatkan siku di dunia $(0,3,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas struktur pohon transformasi umum; manajemen rig tulang karakter dibahas di cabang Animasi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kamera yang terpasang pada objek bergerak (Subbab 4.D). Sumber: <em>Hughes et al. (2013), Bab 11</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $M_{\text{local}}\cdot M_{\text{parent}}$ secara terbalik sehingga anak mengorbit pusat dunia, bukan engsel induk.</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi basis ortonormal kamera dan matriks lookAt</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan matriks View $V$ dari posisi mata $\mathbf{e}$, titik target $\mathbf{a}$, dan vektor up $\mathbf{u}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan tiga sumbu satuan kamera: forward/backward ($\mathbf{f}$), right ($\mathbf{r}$), dan true up ($\mathbf{v}$).</li>
    <li>Pengertian bahwa matriks View adalah invers dari transformasi kamera di ruang dunia.</li>
    <li>Penanganan kasus singular saat garis pandang sejajar dengan vektor up dunia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\hat{z}=\mathrm{norm}(\mathbf{e}-\mathbf{a})$, $\hat{x}=\mathrm{norm}(\mathbf{u}\times\hat{z})$, $\hat{y}=\hat{z}\times\hat{x}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks View $V=\begin{bmatrix}\hat{x}^T & -\hat{x}\cdot\mathbf{e}\\ \hat{y}^T & -\hat{y}\cdot\mathbf{e}\\ \hat{z}^T & -\hat{z}\cdot\mathbf{e}\\ 0 & 1\end{bmatrix}$ (tangan kanan, kamera melihat ke $-\hat{z}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kamera di $\mathbf{e}=(0,0,5)$ menatap $\mathbf{a}=(0,0,0)$ dengan $\mathbf{u}=(0,1,0)$ menghasilkan $\hat{z}=(0,0,1),\hat{x}=(1,0,0),\hat{y}=(0,1,0)$, dan baris translasi $(0,0,-5)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penurunan matematis lookAt; efek depth-of-field lensa dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk memindahkan scene ke kamera di Bab 5. Sumber: <em>Marschner & Shirley (2021), Bab 7.1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan posisi kamera $+\mathbf{e}$ tanpa tanda minus sehingga seluruh dunia bergerak menjauh dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>D. Kamera orbit, FPS, dan free-look (yaw/pitch clamp)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan parameter kontrol pengguna ke dalam posisi dan orientasi matriks View.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kamera orbit memakai koordinat bola $(r,\theta,\phi)$ mengitari titik pusat.</li>
    <li>Kamera FPS dengan yaw tak terbatas dan pitch terjaga di $[-89^\circ,+89^\circ]$.</li>
    <li>Pencegahan roll tak diinginkan pada kamera orang pertama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Posisi orbit: $x=r\cos\phi\sin\theta$, $y=r\sin\phi$, $z=r\cos\phi\cos\theta$ relatif ke target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah yaw/pitch diperbarui, hitung ulang vektor forward $\mathbf{d}=(\cos\phi\sin\psi,\,\sin\phi,\,-\cos\phi\cos\psi)$ lalu panggil lookAt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $r=10$, pitch $\phi=30^\circ$, yaw $\psi=0^\circ$: kamera berada di $(0,5,8{,}66)$ menghadap $(0,0,0)$ dengan jarak tepat $\sqrt{25+75}=10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada matematika kamera 3D; integrasi input gamepad/mouse dibahas di pengembangan mesin game.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga orientasi agar tetap stabil sebelum memasuki kamera virtual CAD (Subbab 4.E). Sumber: <em>Dunn & Parberry (2011), Bab 10</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pitch mencapai tepat $\pm 90^\circ$ sehingga $\mathbf{u}\times\hat{z}=\mathbf{0}$ dan kamera hilang akibat NaN.</p>

  </details>

  <details>
  <summary><h3>E. Presisi kamera dunia luas (floating-point origin shifting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah getaran (jitter) vertex pada jarak ribuan kilometer dari titik asal dunia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan mantissa 23-bit pada float32 saat koordinat melewati $10^5$ meter.</li>
    <li>Teknik camera-relative rendering dengan menyimpan posisi dunia dalam float64.</li>
    <li>Pengurangan posisi kamera di CPU sebelum membentuk matriks ModelView float32.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi float32 di sekitar $x$ kira-kira $x\cdot 2^{-23}\approx 1{,}19\times 10^{-7}|x|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\mathbf{t}_{\text{rel}}=\mathbf{p}_{\text{obj}}^{(64)}-\mathbf{p}_{\text{cam}}^{(64)}$ dalam double, baru cast ke float32 untuk matriks $MV$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak $10^6\text{ m}$ ($1000\text{ km}$), galat kuantisasi float32 mencapai $\approx 0{,}0625\text{ m}$ ($6{,}25\text{ cm}$) sehingga mesh bergetar. Dengan camera-relative rendering, galat dekat kamera turun menjadi $<10^{-5}\text{ m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kestabilan numerik koordinat View/Model; isu presisi depth buffer dibahas khusus di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum membahas transformasi proyeksi di Bab 5. Sumber: <em>Cozzi & Ring (2011), 3D Engine Design for Virtual Globes, Bab 5</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim matriks Model dan View terpisah dalam float32 untuk objek planet/simulasi skala besar.</p>

  </details>

  <details>
  <summary><h3>F. Invers matriks rigid-body dan transformasi arah pandangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung invers transformasi tanpa kehilangan akurasi sekaligus memperoleh sinar (ray) dari kamera.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Invers cepat matriks rigid-body $[R\;\mathbf{t};\;0\;1]^{-1}=[R^T\;-R^T\mathbf{t};\;0\;1]$.</li>
    <li>Konversi klik layar $(x_s,y_s)$ ke arah ray di ruang dunia melalui unprojection.</li>
    <li>Pemanfaatan untuk object picking di aplikasi CAD dan editor 3D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $M$ ortonormal, $M^{-1}$ cukup membutuhkan transpose $R^T$ dan satu perkalian matriks-vektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Unproject titik NDC $(x_n,y_n,-1,1)$ via $P^{-1}$ lalu bagi $w$, transformasikan dengan $V^{-1}$ untuk mendapatkan arah pandang dunia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $R=R_z(90^\circ)$ dan $\mathbf{t}=(3,0,0)$: $R^T\mathbf{t}=(0,-3,0)$, sehingga posisi kamera di ruang objek adalah $(0,3,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada invers rigid-body dan picking geometris; ray tracing optik dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai lagi pada pengujian ray-triangle dan viewport di Bab 7 & 16. Sumber: <em>Lengyel (2016), Bab 3.3</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus invers rigid-body pada matriks yang masih mengandung skala non-seragam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Proyeksi Ortografis dan Perspektif</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformulasikan matriks proyeksi 4×4 yang memetakan volume pandang (kotak atau frustum) ke ruang Clip dan NDC.</p>

  <details>
  <summary><h3>A. Proyeksi ortografis: matriks kotak pandang (l, r, b, t, n, f)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan balok pandang sejajar sumbu ke kubus NDC tanpa efek pengecilan jarak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam bidang batas: left ($l$), right ($r$), bottom ($b$), top ($t$), near ($n$), far ($f$).</li>
    <li>Ciri garis paralel tetap paralel — sangat penting untuk gambar teknik CAD dan shadow map.</li>
    <li>Perbedaan rentang $z_{\text{ndc}}$: $[-1,1]$ (OpenGL) vs $[0,1]$ (Vulkan/Direct3D).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi kotak: $W=r-l$, $H=t-b$, $D=f-n$ (dengan jarak positif $0<n<f$ sepanjang $-Z$ kamera).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rentang NDC $[-1,1]$: diagonal $(2/W,\,2/H,\,-2/D,\,1)$ dan translasi $(-(r+l)/W,\,-(t+b)/H,\,-(f+n)/D)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $l=-10,r=10,b=-5,t=5,n=1,f=101$: titik $(5,2{,}5,-51)$ dipetakan ke $(0{,}5,\,0{,}5,\,0)$ di NDC.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas proyeksi ortografis murni; efek pencahayaan shadow mapping dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung bagi proyeksi perspektif di Subbab 5.B. Sumber: <em>Marschner & Shirley (2021), Bab 7.2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan $n=f$ atau $l=r$ sehingga terjadi pembagian nol pada matriks proyeksi.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan proyeksi perspektif dari kesebangunan segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan $x_p=-n\cdot x/z$ dan menyimpan $-z$ ke dalam komponen homogen $w_c$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model kamera lubang jarum (pinhole) dan bidang proyeksi pada jarak $n$.</li>
    <li>Mengapa pembagian oleh $z$ tidak linier namun dapat ditulis sebagai matriks $4\times 4$ ditambah tahap perspective divide.</li>
    <li>Pemetaan ulang rentang kedalaman agar urutan Z tetap terjaga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem tangan kanan (melihat $-Z$): $x_p=n\frac{x}{-z}$, $y_p=n\frac{y}{-z}$, $w_c=-z$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baris ke-4 matriks perspektif standar adalah $(0,0,-1,0)$ sehingga $w_c=-z_e$ (bernilai positif untuk titik di depan kamera).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $n=1$, titik $A=(2,1,-2)$ memproyeksikan ke $x_p=1{,}0, y_p=0{,}5$; titik $B=(2,1,-4)$ memproyeksikan ke $x_p=0{,}5, y_p=0{,}25$ (separuh ukuran layar).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri frustum; efek bokeh/lensa fisik dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar matriks FOV pada Subbab 5.C. Sumber: <em>Akenine-Möller et al. (2018), Bab 4.7</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai $n=0$ sehingga seluruh frustum kolaps dan tidak dapat dibedakan secara kedalaman.</p>

  </details>

  <details>
  <summary><h3>C. Parameter FOV, aspect ratio, dan variasi API (OpenGL vs Vulkan/D3D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks perspektif dari sudut pandang vertikal ($\text{fov}_y$), rasio aspek ($a$), near ($n$), dan far ($f$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $\text{fov}_y$, $a=W/H$, dan $\text{fov}_x=2\arctan(a\tan(\text{fov}_y/2))$.</li>
    <li>Perbandingan formula baris $Z$ antara OpenGL ($[-1,1]$) dan Direct3D/Vulkan ($[0,1]$).</li>
    <li>Pengaturan flip sumbu $Y$ pada Vulkan clip space.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$g=1/\tan(\text{fov}_y/2)$; elemen $P_{00}=g/a$, $P_{11}=g$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $z_{\text{ndc}}\in[0,1]$ (Vulkan/D3D tangan kanan): $P_{22}=-\frac{f}{f-n}$, $P_{23}=-\frac{nf}{f-n}$, $P_{32}=-1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\text{fov}_y=90^\circ, a=16/9\approx 1{,}778, n=0{,}1, f=100$: $g=1{,}0$, $P_{00}=0{,}5625$, $\text{fov}_x\approx 121{,}3^\circ$, dan $P_{22}\approx -1{,}001$.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus proyeksi perspektif standar; proyeksi VR stereo dibahas pada modul XR.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan output clip space ke tahap clipping di Bab 6. Sumber: <em>Khronos Group, Vulkan Coordinate System Notes</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rasio aspek $a$ saat ukuran jendela berubah sehingga objek bulat tampil lonjong.</p>

  </details>

  <details>
  <summary><h3>D. Frustum asimetris (off-center) dan proyeksi miring (oblique)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat frustum tidak simetris untuk stereo 3D, multi-monitor cave, atau pemotongan planar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum matriks perspektif dengan $l\neq -r$ dan $b\neq -t$.</li>
    <li>Aplikasi pada rendering stereo paralel (zero parallax plane) tanpa toe-in distorsi.</li>
    <li>Pengenalan oblique near-plane untuk refleksi cermin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elemen $P_{02}=(r+l)/(r-l)$ dan $P_{12}=(t+b)/(t-b)$ menggeser pusat proyeksi secara linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mata kiri/kanan pada stereo, geser $l,r$ sebesar $\mp d_{\text{eye}}/2$ dengan mempertahankan $f,n$ identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $l=-2,r=4,n=1$: $r-l=6$, sehingga $P_{00}=2(1)/6=0{,}333$ dan offset geser $P_{02}=2/6=0{,}333$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pada geometri matriks frustum; rendering pantulan cermin penuh dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan diskusi parameter near/far di Subbab 5.E. Sumber: <em>Lengyel (2016), Bab 4.6</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memutar dua kamera stereo saling menoleh (toe-in) sehingga memicu distorsi vertikal di sudut layar.</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan rasio far/near dan infinite far plane</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh rasio $f/n$ terhadap akurasi kedalaman dan batas jarak pandang langit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa memperkecil $n$ jauh lebih merusak presisi dibanding memperbesar $f$.</li>
    <li>Penurunan matriks infinite far plane ($f\to\infty$).</li>
    <li>Hubungan langsung dengan teknik reversed-Z di Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas infinite OpenGL: $P_{22}=-1, P_{23}=-2n$; batas infinite $[0,1]$: $P_{22}=-1, P_{23}=-n$ (reversed-Z: $P_{22}=0, P_{23}=n$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setengah dari total bit kedalaman presisi berada di rentang $[n,\,2n]$ pada proyeksi standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $n=0{,}01\text{ m}$ dan $f=1000\text{ m}$ ($f/n=10^5$), setengah rentang angka Z terbuang antara $1\text{ cm}$ dan $2\text{ cm}$ dari kamera. Menaikkan $n$ ke $0{,}5\text{ m}$ memperbaiki resolusi jarak jauh sekitar $50\times$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konstruksi matriks proyeksi; analisis bit depth buffer penuh ada di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum masuk ke Clip Space dan Clipping di Bab 6. Sumber: <em>Akenine-Möller et al. (2018), Bab 4.7.2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang near plane $n=0{,}001$ sebagai nilai default sehingga seluruh dinding jauh mengalami z-fighting.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Clip Space, Clipping 3D, dan Perspective Divide</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah tahap penyaringan primitif di ruang homogen 4D sebelum pembagian oleh $w_c$, mencegah distorsi geometri yang melewati belakang kamera.</p>

  <details>
  <summary><h3>A. Persamaan enam bidang batas frustum di ruang klip homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan posisi titik terhadap frustum tanpa harus melakukan pembagian oleh $w_c$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertidaksamaan clip space: $-w_c\le x_c\le w_c$, $-w_c\le y_c\le w_c$, dan $-w_c\le z_c\le w_c$ (atau $0\le z_c\le w_c$).</li>
    <li>Alasan matematis mengapa clipping wajib dilakukan sebelum pembagian perspektif.</li>
    <li>Pengelompokan titik ke dalam kode bit (outcodes).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $w_c>0$: $x_c+w_c\ge 0$ (left), $w_c-x_c\ge 0$ (right), dst. Titik di dalam bila seluruh 6 uji $\ge 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi jarak bertanda $d_i=\mathbf{p}_c\cdot\mathbf{h}_i$ terhadap 6 bidang kanonik $\mathbf{h}_i$ di clip space.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik $(3, 1, 2, 4)^T$ berada di dalam frustum ($|3|\le 4, |1|\le 4, 0\le 2\le 4$). Titik $(5, 0, 1, 4)^T$ gagal uji bidang right karena $w_c-x_c=-1<0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus clipping 3D homogen; clipping garis 2D Cohen-Sutherland dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemotongan segitiga di Subbab 6.B. Sumber: <em>Hughes et al. (2013), Bab 14</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan perspective divide terlebih dahulu pada titik $z_e>0$ ($w_c<0$) sehingga posisi layar terbalik menembus kamera.</p>

  </details>

  <details>
  <summary><h3>B. Algoritma clipping segitiga Sutherland-Hodgman di clip space</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memotong segitiga yang melintasi bidang batas frustum menjadi satu atau lebih segitiga baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan tiap sisi $(A,B)$ terhadap satu bidang: inside-inside, inside-outside, outside-inside, outside-outside.</li>
    <li>Perhitungan parameter perpotongan $t$ di ruang 4D homogen.</li>
    <li>Interpolasi seluruh atribut vertex (UV, warna, normal) pada titik potong.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika jarak bertanda $d_A$ dan $d_B$ berbeda tanda, parameter potong $t=\frac{d_A}{d_A-d_B}\in(0,1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Vertex baru $V_{\text{new}}=(1-t)V_A+tV_B$ untuk keempat komponen $(x_c,y_c,z_c,w_c)$ maupun atribut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terhadap bidang near ($z_c\ge 0$): $A=(0,0,2,4)$ ($d_A=2$), $B=(0,0,-2,2)$ ($d_B=-2$). Diperoleh $t=2/(2-(-2))=0{,}5$, menghasilkan $V_{\text{new}}=(0,0,0,3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada clipping di pipeline 3D; operasi boolean CSG antar-mesh dibahas pada pemodelan CAD.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemrosesan hasil potong ke guard-band clipping di Subbab 6.D. Sumber: <em>Marschner & Shirley (2021), Bab 8.1.3</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menginterpolasi atribut memakai rasio jarak ruang layar pasca-proyeksi alih-alih $t$ di ruang homogen.</p>

  </details>

  <details>
  <summary><h3>C. Perspective divide, pemetaan ke NDC, dan singularitas $w_c=0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah koordinat homogen 4D menjadi koordinat Kartesius NDC 3D dengan pembagian $1/w_c$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi $(x_n,y_n,z_n)=(x_c/w_c,y_c/w_c,z_c/w_c)$ dan penyimpanan nilai $1/w_c$.</li>
    <li>Mengapa $w_c=0$ tidak mungkin lolos bila near plane $n>0$ sudah di-clip.</li>
    <li>Transformasi ruang pandang menjadi kubus satuan NDC.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpan $r_w=1/w_c$ untuk menghemat pembagian berulang dan menyiapkan interpolasi korektif perspektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik hasil clipping dekat memiliki $z_c\ge 0$ (atau $\ge -w_c$) dan $w_c\ge n>0$, menjamin $r_w$ terhingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik clip $(2, -1, 3, 4)^T$ menghasilkan $r_w=0{,}25$ dan koordinat NDC $(0{,}5, -0{,}25, 0{,}75)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pada pembagian homogen; pemetaan ke piksel layar dibahas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai $r_w=1/w_c$ diteruskan langsung ke interpolasi atribut di Bab 9. Sumber: <em>Akenine-Möller et al. (2018), Bab 2.3</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang nilai $w_c$ setelah pembagian sehingga interpolasi tekstur di Bab 9 menjadi terdistorsi.</p>

  </details>

  <details>
  <summary><h3>D. Guard-band clipping pada perangkat keras GPU modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghemat pemotongan segitiga berbiaya tinggi di luar layar dengan memperluas batas rasterisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan frustum layar dengan area guard-band (misalnya $\pm 4096$ hingga $\pm 32768$ piksel).</li>
    <li>Mengapa hanya bidang near (dan far bila aktif) yang wajib dipotong secara geometris.</li>
    <li>Pengurangan ledakan jumlah segitiga (triangle fan) akibat clipping samping.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Guard-band memeriksa apakah seluruh kotak pembatas segitiga di layar masih berada di dalam rentang koordinat fixed-point rasterizer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $x_s,y_s\in[-G,G]$ dan $w_c>n$, segitiga langsung dilewatkan ke rasterizer tanpa dipotong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada resolusi $1920\times 1080$ dengan guard-band $G=8192$ piksel, garis di sepanjang tepi layar yang meluap $500$ piksel tetap di-rasterisasi tanpa membuat 1 segitiga ekstra pun; potongan piksel di luar viewport dibuang oleh scissor.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas strategi hardware GPU; clipping software murni tetap membutuhkan pemotongan lengkap Subbab 6.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani tahap clip space ke viewport dan rasterisasi di Bab 7–8. Sumber: <em>Fatahalian & Houston (2008), A Closer Look at GPUs</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan segitiga sangat besar di dekat kamera tanpa batas guard-band sehingga koordinat fixed-point overflow.</p>

  </details>

  <details>
  <summary><h3>E. Clip planes kustom (user clip planes) dan clipping berbasis shader</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan bidang pemotong sembarang seperti permukaan air atau potongan melintang CAD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan bidang $\mathbf{p}\cdot\mathbf{n}+d\ge 0$ di ruang dunia atau kamera.</li>
    <li>Penggunaan `gl_ClipDistance` (OpenGL/Vulkan) dibanding `discard` di fragment shader.</li>
    <li>Dampak performa early-Z saat memakai `discard`.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak bertanda ke bidang potong: $s=\mathrm{dot}(\mathbf{p}_{\text{world}},\mathbf{n})+d$; buang area dengan $s<0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung `gl_ClipDistance[0]` di vertex shader sehingga GPU melakukan clipping geometris sebelum rasterisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bidang potong horizontal $y=2$ dengan normal $(0,-1,0)$ dan $d=2$: titik $(0,5,0)$ memiliki $s=-3<0$ (terpotong), sedangkan $(0,1,0)$ memiliki $s=1\ge 0$ (tetap dirender).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemotongan geometris; efek pencahayaan air atau refraksi dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum memetakan NDC ke layar di Bab 7. Sumber: <em>Khronos Group, OpenGL 4.6 Core Profile Spec, Bab 13.7</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `discard` untuk memotong separuh model besar sehingga menonaktifkan optimasi early-Z di seluruh mesh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Viewport Transform dan Koordinat Layar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan koordinat NDC menjadi indeks piksel framebuffer integer dan menetapkan aturan konvensi pusat piksel serta rentang kedalaman.</p>

  <details>
  <summary><h3>A. Matriks viewport transform: dari NDC ke koordinat jendela</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan rentang $[-1,1]$ sumbu $X,Y$ dan rentang $Z$ ke dimensi piksel viewport $(x_0,y_0,W,H)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan linier $x_w, y_w$, dan $z_w$ untuk rentang depth $[z_{\text{near}}, z_{\text{far}}]$.</li>
    <li>Konvensi Y-up (OpenGL) vs Y-down (Direct3D/Vulkan).</li>
    <li>Pemanfaatan multi-viewport untuk layar terbelah (split-screen).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$x_w = x_0 + (x_n+1)\frac{W}{2}$; $y_w = y_0 + (y_n+1)\frac{H}{2}$ (Y-up) atau $y_0+(1-y_n)\frac{H}{2}$ (Y-down).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk depth NDC $[0,1]$: $z_w = z_{\text{near}} + z_n(z_{\text{far}}-z_{\text{near}})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada viewport $(0,0,1280,720)$ konvensi Y-down, titik NDC $(0{,}5, -0{,}5, 0{,}2)$ dipetakan ke $(960, 540, 0{,}2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada transformasi viewport 3D ke jendela; koordinat UI 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan koordinat langsung untuk triangle setup di Bab 8. Sumber: <em>Khronos Group, OpenGL 4.6 Spec, Bab 13.8</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui parameter viewport saat pengguna mengubah ukuran jendela sehingga tampilan terpotong atau kabur.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi pusat piksel (half-pixel center) dan koordinat fragmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari pergeseran setengah piksel antara segitiga geometris dan sampel framebuffer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat pusat piksel di $(i+0{,}5,\,j+0{,}5)$ pada OpenGL, Direct3D 11+, dan Vulkan.</li>
    <li>Alasan mengapa koordinat integer $(i,j)$ merepresentasikan sudut kiri-bawah/kiri-atas piksel.</li>
    <li>Pengaruh terhadap teks tajam dan garis batas piksel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Piksel diskrit indeks $(i,j)$ mencakup area $[i,i+1)\times[j,j+1)$ dengan pusat sampel di $(i+0{,}5,j+0{,}5)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik uji rasterizer selalu dievaluasi tepat pada koordinat $(i+0{,}5,j+0{,}5)$, bukan $(i,j)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah segmen vertikal berada tepat di $x=10{,}0$, pusat piksel kolom $9$ berada di $9{,}5$ dan kolom $10$ berada di $10{,}5$; tidak ada ambiguitas pergeseran bila offset $+0{,}5$ diterapkan konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas aturan sampel rasterisasi 3D; hinting glif font dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada aturan pengisian piksel di Subbab 8.C. Sumber: <em>Direct3D 11 Functional Specification, Coordinate Systems</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur sampel sudut piksel $(i,j)$ dengan pusat piksel $(i+0{,}5,j+0{,}5)$ sehingga gambar bergeser $0{,}5$ piksel.</p>

  </details>

  <details>
  <summary><h3>C. Scissor test dan batas gambar persegi panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membatasi area penulisan ke framebuffer menggunakan kotak piksel tanpa mengubah matriks proyeksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan scissor test (membuang fragmen di luar kotak) dan viewport transform (menskalakan gambar).</li>
    <li>Penggunaan untuk panel UI terpotong, split-screen, dan shadow atlas.</li>
    <li>Posisi scissor test dalam urutan tahap operasi per-fragmen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kotak scissor $R=[x_s,x_s+W_s)\times[y_s,y_s+H_s)$; fragmen $(i,j)$ lolos jika $(i,j)\in R$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan scissor sebelum fragment shader berat bila hardware mendukungnya agar mengurangi beban komputasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Viewport penuh $1920\times 1080$ dengan scissor $(0,0,960,1080)$ hanya mengizinkan penulisan ke paruh kiri layar ($1.036.800$ piksel), tanpa mengubah aspect ratio kamera.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas scissor pada pipeline 3D; tata letak DOM/CSS 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Bekerja berdampingan dengan uji depth dan stencil di Bab 12–13. Sumber: <em>Akenine-Möller et al. (2018), Bab 2.5</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengubah scissor otomatis memperkecil rasio aspek gambar seperti halnya viewport.</p>

  </details>

  <details>
  <summary><h3>D. Multi-sampling lokasi titik (MSAA sample patterns) dan resolusi layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan lokasi sub-piksel untuk antialiasing tepi geometri segitiga di ruang layar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola sebaran rotated-grid 4× MSAA dibanding grid beraturan.</li>
    <li>Perbedaan biaya: coverage dievaluasi per sub-sampel, fragment shader cukup sekali per piksel.</li>
    <li>Hubungan dengan buffer depth/stencil yang juga berukuran multi-sampel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $4\times$ MSAA, tiap piksel menyimpan $4$ sampel warna/depth dengan koordinat offset khusus di dalam $[0,1)^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh offset rotated-grid: $(-0{,}125,-0{,}375)$, $(0{,}375,-0{,}125)$, $(-0{,}375,0{,}125)$, $(0{,}125,0{,}375)$ relatif pusat piksel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Resolusi $1920\times 1080$ dengan $4\times$ MSAA membutuhkan memori depth float32 sebesar $1920\times 1080\times 4\times 4\text{ B}=33.177.600\text{ B}\approx 31{,}64\text{ MiB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri sampel tepi segitiga; antialiasing garis 2D dibahas di Buku 01 dan TAA/FXAA dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi pengujian depth di Bab 12. Sumber: <em>Akenine-Möller et al. (2018), Bab 5.4.2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan MSAA juga menghilangkan aliasing akibat shader atau tekstur frekuensi tinggi di dalam segitiga.</p>

  </details>

  <details>
  <summary><h3>E. Koordinat layar ke ray (unprojection) dan verifikasi bounding box layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah titik piksel kembali ke ruang 3D dan memperkirakan cakupan piksel sebuah objek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus invers viewport dari $(x_w,y_w,z_w)$ ke NDC $(x_n,y_n,z_n)$.</li>
    <li>Perkiraan diameter proyeksi bounding sphere di layar untuk pemilihan Level of Detail (LOD).</li>
    <li>Pengujian kewajaran koordinat terhadap rasio piksel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$x_n=2\frac{x_w-x_0}{W}-1$; tinggi proyeksi bola radius $r$ di jarak $d$: $h_p\approx\frac{r\cdot H}{d\tan(\text{fov}_y/2)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $h_p$ di layar untuk memutuskan apakah mesh layak memakai LOD tinggi atau cukup proxy sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bola $r=1\text{ m}$ pada jarak $d=20\text{ m}$, $H=1080$, $\text{fov}_y=60^\circ$ ($\tan 30^\circ\approx 0{,}5774$) memiliki tinggi proyeksi $h_p\approx\frac{1080}{20\times 0{,}5774}\approx 93{,}5\text{ piksel}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemetaan geometris layar; algoritma penyederhanaan mesh dibahas pada pemodelan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum memasuki inti rasterisasi segitiga di Bab 8. Sumber: <em>Marschner & Shirley (2021), Bab 7.3</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda sumbu $Y$ saat unproject koordinat mouse Windows/Web ke ruang NDC OpenGL.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Triangle Setup, Edge Function, dan Rasterisasi Segitiga</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah algoritma inti rasterizer modern berbasis fungsi tepi (half-space), bounding box 2D, aturan top-left fill, dan pemrosesan blok piksel 2×2.</p>

  <details>
  <summary><h3>A. Fungsi tepi (edge function) Pineda dan uji dalam-segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu pusat piksel berada di dalam segitiga memakai tiga persamaan garis berorientasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi determinan 2D $E_{ab}(P)=(b_x-a_x)(P_y-a_y)-(b_y-a_y)(P_x-a_x)$.</li>
    <li>Hubungan tanda $E$ dengan orientasi CCW/CW segitiga.</li>
    <li>Keunggulan paralelisme SIMD/GPU dibanding scanline klasik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk segitiga $(v_0,v_1,v_2)$ CCW: titik $P$ di dalam bila $E_{01}(P)\ge 0$, $E_{12}(P)\ge 0$, dan $E_{20}(P)\ge 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Luas bertanda ganda $2A=E_{01}(v_2)$; jika $2A\le 0$, segitiga menghadap belakang atau degenerat (area nol).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga $v_0=(0,0),v_1=(4,0),v_2=(0,4)$ ($2A=16$) diuji di $P=(1,1)$: $E_{01}=4, E_{12}=8, E_{20}=4$ (semua positif $\implies$ di dalam).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas rasterisasi segitiga pipeline 3D; rasterisasi garis/lingkaran 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi koordinat barycentric di Bab 9. Sumber: <em>Pineda (1988), A Parallel Algorithm for Polygon Rasterization</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji segitiga CW tanpa membalik tanda persamaan sehingga seluruh piksel bagian dalam terbuang.</p>

  </details>

  <details>
  <summary><h3>B. Bounding box 2D segitiga dan evaluasi inkremental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempersempit area uji piksel dan mempercepat perhitungan edge function lewat penjumlahan konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $x_{\min},x_{\max},y_{\min},y_{\max}$ yang dipotong (clamp) terhadap batas viewport.</li>
    <li>Turunan parsial $\partial E/\partial x=b_y-a_y$ dan $\partial E/\partial y=-(b_x-a_x)$.</li>
    <li>Evaluasi tile-based ($8\times 8$ atau $16\times 16$) untuk menolak blok kosong lebih awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$E(x+1,y)=E(x,y)+\Delta y$; $E(x,y+1)=E(x,y)-\Delta x$ tanpa perkalian dalam loop dalam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E$ sekali pada sudut bounding box $(x_{\min}+0{,}5,y_{\min}+0{,}5)$ lalu geser per langkah piksel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga dengan bbox $[10,20]\times[15,25]$ hanya menguji $10\times 10=100$ piksel, hemat $99{,}995\%$ dibanding memindai seluruh layar $1920\times 1080$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada setup segitiga 2D pasca-proyeksi; percepatan BVH untuk ray tracing dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Bekerja langsung dengan aturan isi tepi di Subbab 8.C. Sumber: <em>Akenine-Möller et al. (2018), Bab 2.4</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak melakukan clamp bounding box terhadap viewport sehingga terjadi penulisan di luar alokasi memori framebuffer.</p>

  </details>

  <details>
  <summary><h3>C. Aturan pengisian top-left fill dan pencegahan celah (cracks)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan piksel yang jatuh tepat pada tepi bersama dua segitiga digambar tepat satu kali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa dua segitiga bersebelahan bisa mengalami double-drawing atau lubang jika memakai $\ge 0$ polos.</li>
    <li>Definisi tepi top (horizontal, $\Delta y=0$ dan $\Delta x>0$) dan tepi left ($\Delta y<0$ pada Y-down).</li>
    <li>Bias aturan: tepi top-left diuji $\ge 0$, tepi lainnya diuji $> 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $E_{ab}(P)=0$: piksel diterima hanya bila sisi $ab$ adalah top edge atau left edge.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada praktik integer/fixed-point, cukup kurangkan bias $1$ dari nilai awal $E$ untuk tepi non-top-left.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dua segitiga yang berbagi sisi vertikal dari $(5,0)$ ke $(5,10)$, pusat piksel tepat di tepi itu hanya memenuhi syarat left edge pada satu segitiga sehingga tidak pernah tergambar dua kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus aturan rasterisasi segitiga 3D; blending transparansi UI dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas siluet mesh sebelum interpolasi atribut di Bab 9. Sumber: <em>Direct3D 11 Functional Specification, Rasterization Rules</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan aturan tie-breaking sehingga muncul bintik celah berkedip pada sambungan dua segitiga transparan.</p>

  </details>

  <details>
  <summary><h3>D. Fixed-point sub-pixel snapping (8-bit / 4-bit fractional)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga konsistensi tepi segitiga dan mencegah celah T-junction akibat galat float32.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi koordinat layar float32 ke bilangan bulat bertanda format sub-piksel (mis. $28.4$ atau $24.8$).</li>
    <li>Resolusi snap $1/16$ atau $1/256$ piksel dan batas overflow ukuran segitiga.</li>
    <li>Pengaruh terhadap perhitungan edge function eksak tanpa galat pembulatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k$ bit pecahan: $x_{\text{fp}}=\mathrm{round}(x_s\cdot 2^k)$. Pada $k=4$, langkah minimum adalah $0{,}0625$ piksel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perkalian dua bilangan fixed-point $(W+k)$-bit membutuhkan akumulator integer $64$-bit agar tidak overflow.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik $(10{,}12, 5{,}88)$ pada format $4$-bit pecahan ($\times 16$) menjadi $(162, 94)$, yaitu $(10{,}125, 5{,}875)$ — selisih maksimum $0{,}03125$ piksel namun menjamin tepi konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas representasi numerik rasterizer; Q16.16 untuk grafika 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi presisi rasterisasi software di Bab 18. Sumber: <em>Khronos Group, Vulkan 1.3 Specification, Rasterization Precision</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua koordinat fixed-point dalam integer 32-bit bertanda sehingga meluap pada segitiga besar.</p>

  </details>

  <details>
  <summary><h3>E. Helper pixels dan eksekusi blok quad 2×2 untuk turunan layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa GPU selalu memproses fragmen dalam satuan kuadrat $2\times 2$ piksel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegunaan fungsi `dFdx` dan `dFdy` dalam shader untuk memilih tingkat mipmap tekstur.</li>
    <li>Pengertian helper invocation (piksel tetangga di luar segitiga yang ikut dihitung lalu dibuang).</li>
    <li>Fenomena quad overdraw pada segitiga sangat tipis (sliver triangles).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada quad $2\times 2$: $\frac{\partial u}{\partial x}=u_{10}-u_{00}$ dan $\frac{\partial u}{\partial y}=u_{01}-u_{00}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Meskipun hanya $1$ dari $4$ piksel yang berada di dalam segitiga, GPU tetap mengeksekusi $4$ jalur SIMD untuk membentuk turunan spasial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah segitiga kecil hanya menutup $1$ piksel per quad, efisiensi utilitas fragmen turun menjadi $1/4=25\%$ ($300\%$ pemborosan komputasi sebagai helper pixels).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur eksekusi rasterizer; algoritma filtering tekstur anisotropik dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mengait langsung ke optimasi mesh mikro dan culling di Bab 14–15. Sumber: <em>Akenine-Möller et al. (2018), Bab 23.1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat jutaan segitiga sub-piksel tanpa LOD sehingga GPU habis waktu mengeksekusi helper pixels.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Koordinat Barycentric dan Interpolasi Korektif Perspektif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan bobot barycentric untuk memadukan atribut di permukaan segitiga serta membuktikan mengapa interpolasi linier layar gagal tanpa koreksi $1/w_c$.</p>

  <details>
  <summary><h3>A. Definisi dan sifat koordinat barycentric $(\alpha,\beta,\gamma)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan posisi piksel $P$ di dalam segitiga sebagai kombinasi konveks ketiga sudutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $\alpha,\beta,\gamma$ langsung dari rasio fungsi tepi terhadap luas ganda $2A$.</li>
    <li>Syarat normalisasi $\alpha+\beta+\gamma=1$ dan kondisi dalam segitiga $\alpha,\beta,\gamma\ge 0$.</li>
    <li>Simpan dua bobot dan hitung bobot ketiga sebagai $\gamma=1-\alpha-\beta$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha=E_{12}(P)/2A$, $\beta=E_{20}(P)/2A$, $\gamma=E_{01}(P)/2A$, sehingga $P=\alpha v_0+\beta v_1+\gamma v_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membatasi galat float, pastikan $|2A|>\varepsilon$ sebelum membagi; tolak segitiga degenerat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga $(0,0),(4,0),(0,4)$ ($2A=16$) dan titik $P=(1,1)$: $\alpha=8/16=0{,}5$, $\beta=4/16=0{,}25$, $\gamma=4/16=0{,}25$ (jumlah $=1{,}0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpolasi segitiga 3D; interpolasi kurva Bézier 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung untuk seluruh atribut fragmen di Subbab 9.B–9.D. Sumber: <em>Marschner & Shirley (2021), Bab 2.11</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan bobot sehingga $\alpha$ dikalikan dengan $v_1$ alih-alih $v_0$ dan mengacak koordinat tekstur.</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan interpolasi linier ruang layar (affine distortion)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara kuantitatif mengapa menginterpolasi UV atau warna secara linier di layar menghasilkan gambar bengkok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pemetaan perspektif bersifat proyeksi non-linier sehingga garis lurus di ruang 3D tidak lagi terbagi rata di ruang layar.</li>
    <li>Ilustrasi klasik distorsi papan catur (texture swimming) pada lantai miring.</li>
    <li>Kapan interpolasi linier masih valid (proyeksi ortografis atau `noperspective`).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua titik berada di kedalaman berbeda $z_0\neq z_1$, titik tengah layar ($t_s=0{,}5$) tidak sesuai dengan titik tengah dunia ($t_w=0{,}5$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan parameter: $t_w=\frac{t_s/z_1}{(1-t_s)/z_0+t_s/z_1}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tepi segitiga dari $z_0=1$ ($u_0=0$) ke $z_1=10$ ($u_1=1$), interpolasi linier di tengah layar memberi $u=0{,}5$. Nilai korektif sebenarnya adalah $u=\frac{0{,}5/10}{0{,}5/1+0{,}5/10}=\frac{0{,}05}{0{,}55}\approx 0{,}0909$ (galat $0{,}409$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada matematika interpolasi atribut; metode anti-aliasing tekstur dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mendorong penurunan rumus korektif perspektif penuh di Subbab 9.C. Sumber: <em>Low (2002), Perspective-Correct Interpolation</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan atribut `noperspective` pada tekstur UV lantai sehingga garis kotak terlihat patah di diagonal segitiga.</p>

  </details>

  <details>
  <summary><h3>C. Penurunan interpolasi korektif perspektif dengan $1/w_c$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai atribut dunia sebenarnya di fragmen menggunakan interpolasi linier $a/w_c$ dan $1/w_c$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat bahwa besaran $1/w_c$ dan $a/w_c$ tetap bersifat afin (linier) di ruang layar.</li>
    <li>Tahap pra-hitung di vertex shader, interpolasi rasterizer, dan satu pembagian per piksel.</li>
    <li>Verifikasi ulang contoh lantai miring Subbab 9.B.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk atribut $a_i$ pada sudut $i$ dengan komponen homogen $w_i$: $\hat{a}=\frac{\sum b_i(a_i/w_i)}{\sum b_i(1/w_i)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi bobot barycentric layar $(\alpha,\beta,\gamma)$: $r_w=\alpha/w_0+\beta/w_1+\gamma/w_2$, lalu $a=(\alpha a_0/w_0+\beta a_1/w_1+\gamma a_2/w_2)/r_w$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $w_0=2, w_1=4, w_2=4$, $a_0=0, a_1=1, a_2=0$, dan $(\alpha,\beta,\gamma)=(0{,}5,0{,}25,0{,}25)$: $r_w=0{,}25+0{,}0625+0{,}0625=0{,}375$, sehingga $a=0{,}0625/0{,}375\approx 0{,}1667$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas rumus umum interpolasi; optimasi hardware per-span dibahas di arsitektur GPU.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur wajib pada fragment interpolator di Subbab 9.D. Sumber: <em>Akenine-Möller et al. (2018), Bab 23.1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $r_w$ tanpa memastikan $w_i>0$ dari hasil clipping near plane di Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Interpolasi nilai kedalaman ($z_n$ dan $z_{\text{view}}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan interpolasi kedalaman layar yang linier ($z_n$) dengan kedalaman ruang kamera yang non-linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan $z_{\text{ndc}}$ diinterpolasi secara linier langsung tanpa koreksi $1/w_c$.</li>
    <li>Pemulihan kedalaman linier ruang kamera via $z_{\text{view}}=-1/r_w$ (saat $w_c=-z_e$).</li>
    <li>Kegunaan untuk efek kabut jarak atau rekonstruksi posisi 3D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$z_n=\alpha z_{n,0}+\beta z_{n,1}+\gamma z_{n,2}$; untuk perspektif standar $1/z_{\text{view}}$ juga linier di layar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $z_{\text{ndc}}$ langsung untuk pengujian depth buffer cepat di Bab 12.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua sudut memiliki $z_{\text{ndc}}=0{,}2$ dan $0{,}8$, titik tengah layar tepat memiliki $z_{\text{ndc}}=0{,}5$ meskipun jarak dunia sebenarnya bukan rata-rata kedua titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpolasi kedalaman dasar; rekonstruksi G-buffer/SSAO dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung hasil rasterizer ke pengujian Z-buffer di Bab 12. Sumber: <em>Hughes et al. (2013), Bab 14.3</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai `gl_FragCoord.z` dapat dikalikan langsung dengan `far` untuk memperoleh jarak meter.</p>

  </details>

  <details>
  <summary><h3>E. Interpolasi mode flat, smooth, dan centroid sampling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih perilaku interpolasi atribut untuk mencegah kebocoran warna atau artefak tepi pada MSAA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode `flat` (tanpa interpolasi, memakai provoking vertex).</li>
    <li>Mode `smooth` (korektif perspektif default) vs `noperspective`.</li>
    <li>Mode `centroid` agar interpolator tidak jatuh di luar segitiga saat MSAA aktif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Provoking vertex default di OpenGL adalah vertex terakhir segitiga, di Vulkan/Direct3D adalah vertex pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `centroid` pada UV atlas atau normal map untuk mencegah pembacaan nilai di luar rentang $[0,1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah piksel MSAA hanya memiliki 1 sub-sampel di dalam segitiga, pusat piksel $(0{,}5,0{,}5)$ bisa berada di luar sehingga bobot $\alpha=-0{,}15$ (ekstrapolasi); mode `centroid` menggeser evaluasi ke dalam segitiga sehingga $\alpha\ge 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas spesifikasi interpolator pipeline; efek shading lanjutan dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum mengulas arsitektur keseluruhan pipeline GPU di Bab 10. Sumber: <em>Khronos Group, GLSL 4.60 Specification, Bab 4.5</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan provoking vertex yang berbeda antara OpenGL dan Vulkan tanpa menetapkan konvensi secara eksplisit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Arsitektur Pipeline Rasterisasi Modern (Hardware & Software)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh tahapan dari input assembly hingga output merger, membandingkan jalur tetap dan terprogram serta arsitektur immediate-mode vs tile-based.</p>

  <details>
  <summary><h3>A. Tahapan end-to-end: Input Assembly hingga Output Merger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan aliran data lengkap beserta pemisahan antara tahap terprogram dan tahap fungsi tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan baku: IA $\to$ VS $\to$ (Tess/GS) $\to$ Clipper $\to$ Rasterizer $\to$ FS $\to$ Output Merger.</li>
    <li>Manfaat pemisahan stage terprogram (shader) dan hardware fixed-function.</li>
    <li>Aliran register per-vertex vs per-fragment.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Throughput pipeline dibatasi oleh stage terlambat: $T_{\text{frame}}=\max(T_{\text{VS}},T_{\text{Rast}},T_{\text{FS}},T_{\text{OM}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis apakah frame bersifat vertex-bound, raster-bound, fragment-bound, atau memory-bandwidth-bound.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $T_{\text{VS}}=2\text{ ms}$, $T_{\text{Rast}}=1\text{ ms}$, dan $T_{\text{FS}}=12\text{ ms}$, mengoptimalkan vertex shader hanya menghemat $0\text{ ms}$ waktu total frame (tetap $12\text{ ms}$ / $83\text{ FPS}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur pipeline rasterisasi; pipeline ray tracing (DXR/VK_KHR_ray_tracing) dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mengait ke detail shader stage di Bab 11. Sumber: <em>Akenine-Möller et al. (2018), Bab 2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memangkas poligon mesh padahal profiling menunjukkan beban utama berada di fragment shader dan fill-rate.</p>

  </details>

  <details>
  <summary><h3>B. Model eksekusi SIMT (warp/wavefront) dan latensi memori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana GPU mengeksekusi puluhan vertex/fragmen secara bersamaan untuk menyembunyikan latensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran warp (32 thread NVIDIA) dan wavefront (32/64 thread AMD).</li>
    <li>Biaya divergensi cabang (`if/else`) saat dua piksel dalam satu warp memilih jalur berbeda.</li>
    <li>Konsep occupancy untuk menutupi latensi baca DRAM ratusan siklus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu eksekusi warp bercabang sama dengan jumlah waktu kedua cabang yang diambil oleh minimal satu thread.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Usahakan ekspresi uniform atau branchless (`step`, `mix`) pada jalur kritis fragment shader.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 31 piksel mengambil jalur cepat ($10$ siklus) dan 1 piksel mengambil jalur lambat ($100$ siklus), seluruh warp 32 piksel memerlukan $110$ siklus ($11\times$ beban jalur cepat).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip eksekusi shader grafis; pemrograman komputasi CUDA umum dibahas di cabang Sistem Paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung optimasi vertex/fragment shader di Bab 11. Sumber: <em>Pharr & Fernando (2005), GPU Gems 2, Bab 31</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan cabang dinamis berat berdasarkan data acak per piksel sehingga menurunkan occupancy shader.</p>

  </details>

  <details>
  <summary><h3>C. Immediate-Mode Rendering (IMR) vs Tile-Based Deferred Rendering (Tile-Based Deferred)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan arsitektur GPU desktop (IMR) dengan GPU seluler/Apple Silicon (Tile-Based Deferred).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran IMR: segitiga langsung dirasterisasi ke memori utama VRAM melalui cache L2.</li>
    <li>Aliran Tile-Based Deferred: layar dibagi tile (mis. $16\times 16$/$32\times 32$), geometri di-bin lalu dirender di SRAM on-chip.</li>
    <li>Keunggulan Tile-Based Deferred dalam membuang objek tertutup (Hidden Surface Removal) dan hemat daya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lalu lintas memori frame IMR sangat dipengaruhi oleh faktor overdraw $k_{\text{over}}$, sedangkan Tile-Based Deferred menulis warna tile ke RAM hanya sekali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di Tile-Based Deferred, selalu gunakan `LOAD_OP_CLEAR`/`DONT_CARE` dan buang lampiran depth transien (`STORE_OP_DONT_CARE`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada layar $2560\times 1440$ RGBA8 ($14{,}75\text{ MB}$) dengan overdraw $4\times$: IMR memindahkan hingga $4\times$ baca-tulis warna + depth, sedangkan Tile-Based Deferred menyimpan tile warna di SRAM internal sehingga hanya menulis akhir $14{,}75\text{ MB}$ ke DRAM.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur rasterisasi perangkat keras; teknik deferred shading dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi strategi depth pre-pass di Bab 12. Sumber: <em>ARM Mali GPU Best Practices Guide</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan isi attachment depth di Tile-Based Deferred antar-pass padahal tidak dibutuhkan sehingga memicu bandwidth tulis DRAM.</p>

  </details>

  <details>
  <summary><h3>D. Draw call, state change, dan biaya submission CPU-GPU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur overhead persiapan perintah gambar oleh CPU sebelum dieksekusi GPU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur render state (PSO/Pipeline State Object, descriptor set, vertex binding).</li>
    <li>Pengurutan draw call dari state termahal (shader/target) hingga termurah (uniform/transform).</li>
    <li>Konsep command buffer paralel di Vulkan/Direct3D 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran waktu CPU per frame $16{,}67\text{ ms}$ ($60\text{ FPS}$): bila 1 draw call memakan $5\,\mu\text{s}$, $2000$ draw call sudah memakai $10\text{ ms}$ ($60\%$ anggaran CPU).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan objek dengan shader dan material sama; gunakan buffer dinamis atau instancing (Bab 15).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengurangi $3000$ draw call menjadi $300$ melalui batching/instancing menurunkan waktu CPU thread render dari $15\text{ ms}$ menjadi $1{,}5\text{ ms}$ ($10\times$ lebih cepat).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas submission pipeline dasar; arsitektur ECS mesin game dibahas di cabang Rekayasa Perangkat Lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke instancing dan indirect drawing di Bab 15. Sumber: <em>Akenine-Möller et al. (2018), Bab 18.4</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat ulang pipeline dan shader yang sama untuk setiap benda kecil di dalam loop render.</p>

  </details>

  <details>
  <summary><h3>E. Double/triple buffering, V-Sync, dan frame pacing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur pertukaran swapchain framebuffer untuk menghindari robekan layar (screen tearing).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme front buffer (sedang dipindai monitor) dan back buffer (sedang dirender).</li>
    <li>Perbedaan V-Sync double buffer (turun tajam $60\to 30\text{ FPS}$) vs triple buffer/mailbox.</li>
    <li>Pengertian Variable Refresh Rate (VRR/FreeSync/G-Sync).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada monitor $60\text{ Hz}$ ($16{,}67\text{ ms}$), bila frame selesai di $18\text{ ms}$, V-Sync double buffer menahan tampilan hingga $33{,}33\text{ ms}$ ($30\text{ FPS}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan triple buffering agar CPU/GPU tetap bisa menggambar frame baru ke buffer ketiga sambil menunggu interval V-blank.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga swapchain image RGBA8 resolusi $1920\times 1080$ membutuhkan VRAM sebesar $3\times 1920\times 1080\times 4\text{ B}=24.883.200\text{ B}\approx 23{,}73\text{ MiB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada mekanisme swapchain output merger; latensi audio/input game tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil akhir pipeline ke pengujian frame time di Bab 18. Sumber: <em>Khronos Group, Vulkan WSI & Swapchain Guide</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai single buffering sehingga gambar setengah jadi langsung terbaca oleh layar dan memicu kedipan.</p>

  </details>

  <details>
  <summary><h3>F. Sinkronisasi pipeline: fence, semaphore, dan memory barrier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin urutan baca-tulis yang benar antara CPU-GPU maupun antar-tahap GPU tanpa race condition.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan semaphore (GPU-GPU), fence (GPU-CPU), dan pipeline barrier (stage/access mask).</li>
    <li>Bahaya read-after-write (RAW) dan write-after-read (WAR) pada buffer dinamis.</li>
    <li>Strategi frame-in-flight ($N=2$ atau $3$) agar CPU tidak menunggu GPU menganggur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Minimal siapkan $N$ salinan uniform buffer dinamis jika mengizinkan $N$ frame berjalan paralel dalam antrean.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang barrier eksplisit saat berpindah dari `TRANSFER_DST` ke `VERTEX_BUFFER` atau `DEPTH_WRITE` ke `SHADER_READ`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa double-buffering uniform buffer pada $2$ frame-in-flight, CPU yang menulis matriks frame $k+1$ dapat menimpa matriks frame $k$ yang sedang dibaca vertex shader GPU.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas sinkronisasi grafika dasar; primitif konkurensi OS dibahas di cabang Sistem Operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum memasuki pembahasan terprogram shader di Bab 11. Sumber: <em>Khronos Group, Vulkan 1.3 Synchronization Examples</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil `DeviceWaitIdle` setiap akhir frame sehingga menghapus seluruh paralelisme CPU-GPU.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tahap Terprogram: Vertex Shader, Tessellation, dan Geometry Stage</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah peran vertex shader dan tahap geometri opsional dalam mengubah atribut objek menjadi posisi clip space yang siap dirasterisasi.</p>

  <details>
  <summary><h3>A. Arsitektur Vertex Shader dan kontrak input/output</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang fungsi transformasi per-vertex yang menerima atribut mesh dan menghasilkan `gl_Position` serta varying.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lokasi atribut (`layout(location=...)`), variabel seragam (`uniform`/push constant), dan output interpolasi.</li>
    <li>Penggunaan matriks $MVP$ pra-hitung di CPU dibanding perkalian berulang di shader.</li>
    <li>Pemanfaatan indeks `gl_VertexIndex` dan `gl_InstanceIndex`.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran wajib vertex shader: `gl_Position` $= M_{MVP}\cdot(p_x,p_y,p_z,1)^T$ dalam ruang clip homogen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $M_{MVP}=P\cdot V\cdot M$ sekali per draw call di CPU, lalu cukup lakukan 1 perkalian matriks-vektor ($16$ FMA) per vertex.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesh $100.000$ vertex, mengalikan $P\cdot V\cdot M$ di dalam shader memboroskan $2\times 64=128$ perkalian ekstra per vertex ($12{,}8\text{ juta}$ FLOP terbuang per frame).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada transformasi geometris vertex shader; perhitungan pencahayaan vertex/pixel dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang menuju tahap opsional tessellation (Subbab 11.B). Sumber: <em>Khronos Group, GLSL 4.60 Specification, Bab 7.1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis logika berat atau lookup tekstur besar di vertex shader pada mesh sangat padat padahal bisa dikomputasi per objek.</p>

  </details>

  <details>
  <summary><h3>B. Konsep Vertex Transform Cache (Post-TnL Cache)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa GPU menyimpan hasil vertex shader terakhir agar vertex bersama tidak diproses ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran FIFO/LRU post-transform cache (umumnya 16–32 entri).</li>
    <li>Pengertian Average Cache Miss Ratio (ACMR) dari $3{,}0$ (terburuk) hingga $\approx 0{,}5$ (ideal).</li>
    <li>Peran urutan indeks segitiga terhadap efisiensi cache.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{ACMR}=\frac{\text{Jumlah eksekusi VS}}{\text{Jumlah segitiga}}$; ideal pada grid reguler besar mendekati $0{,}5$ vertex/segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun indeks segitiga secara lokalitas spasial (mis. algoritma Forsyth/Tipsify) sebelum diunggah ke GPU.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesh $10.000$ segitiga dengan urutan acak ($\text{ACMR}\approx 2{,}8$), VS dijalankan $28.000$ kali. Setelah pengurutan ulang ($\text{ACMR}\approx 0{,}65$), VS hanya dijalankan $6.500$ kali ($4{,}3\times$ lebih cepat).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip cache vertex; detail algoritma pengurutan ulang indeks dibahas di Subbab 15.B.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan optimasi mesh di Bab 15. Sumber: <em>Forsyth (2006), Linear-Speed Vertex Cache Optimisation</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua segitiga yang berbagi vertex otomatis hanya menjalankan VS sekali meski letak indeksnya berjauhan.</p>

  </details>

  <details>
  <summary><h3>C. Tessellation Control dan Evaluation Shader (ringkas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui cara GPU memecah patch kontrol menjadi segitiga halus secara dinamis berdasarkan jarak kamera.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran: Patch $\to$ TCS (menentukan tingkat subdivisi) $\to$ Fixed Tessellator $\to$ TES (posisi vertex baru).</li>
    <li>Faktor subdivisi dalam (inner) dan luar (outer) agar sambungan dua patch tidak robek (cracks).</li>
    <li>Kapan tessellation lebih baik daripada menyimpan mesh tinggi di memori.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor tepi luar $L_{\text{outer}}$ harus identik bagi dua patch yang berbagi sisi bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $L_{\text{outer}}$ memakai jarak titik tengah sisi ke kamera agar konsisten antar-patch tetangga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu quad patch dengan $L_{\text{inner}}=L_{\text{outer}}=8$ menghasilkan $8\times 8\times 2=128$ segitiga di GPU hanya dari $4$ vertex input memori.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas konsep mekanisme stage tessellation; displacement shading permukaan dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Bandingkan efisiensi subdivisi ini dengan geometry shader di Subbab 11.D. Sumber: <em>Akenine-Möller et al. (2018), Bab 17.6</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $L_{\text{outer}}$ dari jarak pusat patch (bukan titik tengah sisi) sehingga muncul celah T-junction di perbatasan.</p>

  </details>

  <details>
  <summary><h3>D. Geometry Shader dan alternatif modern Mesh Shader</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran pembangkitan primitif per segitiga serta alasan industri beralih ke Task/Mesh Shader.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemampuan Geometry Shader mengeluarkan 0 hingga $N$ primitif baru dari 1 primitif input.</li>
    <li>Hambatan seri/bottleneck memori pada Geometry Shader untuk ekspansi besar.</li>
    <li>Gambaran singkat arsitektur Meshlet (64 vertex, 124–126 segitiga) pada Task + Mesh Shader.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aliran mesh modern: Task Shader (culling kelompok meshlet) $\to$ Mesh Shader (output vertex/indeks langsung secara paralel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari Geometry Shader untuk ekstrusi massal; gunakan instancing atau compute/mesh shader.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah meshlet standar menyimpan hingga $64$ vertex dan $126$ segitiga; satu workgroup GPU dapat memproses culling dan transformasinya serentak tanpa membaca ulang indeks global.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada evolusi pipeline geometri; algoritma PBR berbasis cluster dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup tahapan pembangkitan geometri sebelum membahas fragment stage di Subbab 11.E. Sumber: <em>NVIDIA Developer (2018), Introduction to Turing Mesh Shaders</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Geometry Shader untuk menggandakan jutaan rumput sehingga GPU mengalami stalling parah.</p>

  </details>

  <details>
  <summary><h3>E. Kontrak Fragment Shader dan tahap pasca-rasterisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur keluaran dari interpolator ke warna target dan nilai kedalaman per piksel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan bawaan (`gl_FragCoord`, `gl_FrontFacing`) dan masukan varying dari vertex shader.</li>
    <li>Keluaran warna target (Multiple Render Targets / MRT) dan penulisan opsional `gl_FragDepth`.</li>
    <li>Bahaya memodifikasi `gl_FragDepth` terhadap optimasi early-Z.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika fragment shader menulis `gl_FragDepth` secara bebas, GPU harus menonaktifkan early-Z test dan menjalankan shader penuh terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `layout(depth_greater)` atau `depth_less` (conservative depth) bila hanya menggeser kedalaman satu arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah adegan dengan $4\times$ overdraw yang memakai `gl_FragDepth` sembarangan kehilangan manfaat early-Z sehingga mengeksekusi fragment shader $4\times$ lebih banyak ($400\%$ beban).</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pada kontrak input/output fragment stage; algoritma pencahayaan PBR dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terhubung ke pengujian depth/z-buffer di Bab 12. Sumber: <em>Khronos Group, OpenGL 4.6 Spec, Bab 15.2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `gl_FragDepth = gl_FragCoord.z;` tanpa perlu sehingga secara diam-diam mematikan early-Z hardware.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Depth Buffer (Z-Buffer): Prinsip, Presisi Non-Linear, dan Reversed-Z</h2></summary>

<p><strong>Catatan:</strong> Bab inti buku ini mengupas algoritma Catmull z-buffer, distribusi bit kedalaman non-linear, fenomena z-fighting, serta solusi modern reversed-Z dengan float32.</p>

  <details>
  <summary><h3>A. Algoritma Z-Buffer Catmull dan uji kedalaman per-fragmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah permukaan tersembunyi (hidden surface removal) secara paralel per piksel tanpa mengurutkan segitiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisialisasi buffer depth ke nilai terjauh ($1{,}0$ pada standar, $0{,}0$ pada reversed-Z).</li>
    <li>Fungsi pembanding depth (`LESS`, `LEQUAL`, `GREATER`, `GEQUAL`) dan penulisan kondisional (`depthWrite`).</li>
    <li>Mengapa z-buffer cocok untuk objek padat (opaque) tetapi gagal langsung pada objek transparan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fragmen $(i,j,z_f)$: lolos bila $\mathrm{cmp}(z_f, D[i,j])$ benar; jika lolos dan `depthWrite` aktif, perbarui $D[i,j]\leftarrow z_f$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar objek opaque terlebih dahulu dengan `depthWrite=true`; gambar objek transparan terurut belakang-ke-depan dengan `depthWrite=false`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada piksel $(100,200)$, depth awal $D=1{,}0$. Segitiga A datang dengan $z=0{,}6$ (lolos $\implies D=0{,}6$); segitiga B dengan $z=0{,}8$ (gagal, dibuang); segitiga C dengan $z=0{,}3$ (lolos $\implies D=0{,}3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada algoritma depth buffer 3D; pengurutan layer UI 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan kelebihan z-buffer dengan Painter's Algorithm di Bab 17. Sumber: <em>Catmull (1974), A Subdivision Algorithm for Computer Display of Curved Surfaces</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan penulisan depth pada partikel transparan sehingga memotong partikel lain di belakangnya.</p>

  </details>

  <details>
  <summary><h3>B. Distribusi non-linear $z_{\text{ndc}}$ pada proyeksi perspektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan kurva pemetaan $z_{\text{view}}\to z_{\text{ndc}}$ dan membuktikan konsentrasi presisi di dekat near plane.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk hiperbolik $z_n = A + B/z_e$ untuk format NDC $[0,1]$ dan $[-1,1]$.</li>
    <li>Turunan sensitivitas $|\partial z_n/\partial z_e|\propto 1/z_e^2$ yang menjelaskan anjloknya resolusi di jarak jauh.</li>
    <li>Visualisasi mengapa $z_n=0{,}9$ biasanya berada sangat jauh di ujung frustum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $[0,1]$ (D3D/Vulkan): $z_n = \frac{f}{f-n}\left(1 - \frac{n}{-z_e}\right)$ dengan $d=-z_e>0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jarak minimum terbedakan di kedalaman $d$ adalah $\Delta d \approx \frac{d^2}{n\cdot 2^b}$ untuk depth integer $b$-bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $n=0{,}1\text{ m}, f=100\text{ m}$, titik di $d=0{,}2\text{ m}$ sudah menghasilkan $z_n\approx 0{,}5005$; artinya separuh seluruh rentang depth habis pada jarak $10\text{ cm}$ pertama ($0{,}1$–$0{,}2\text{ m}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada distribusi matematis kedalaman; penggunaan depth untuk SSAO/fog dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari diagnosis kuantitatif z-fighting di Subbab 12.C. Sumber: <em>Akenine-Möller et al. (2018), Bab 23.7</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai depth buffer $0{,}5$ berarti titik berada tepat di tengah antara jarak near dan far.</p>

  </details>

  <details>
  <summary><h3>C. Fenomena z-fighting: penyebab dan mitigasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ambang pemisahan minimum antar dua permukaan paralel serta menerapkan polygon offset bila perlu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab utama: dua poligon koplanar/hampir koplanar jatuh ke nilai bit depth yang sama.</li>
    <li>Peningkatan $n$, penurunan $f$, dan jarak pisah fisik (bias) pada decal/lantai.</li>
    <li>Penggunaan `glPolygonOffset` / depth bias (constant + slope-scaled).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $b=24$ bit integer ($2^{24}=16.777.216$), resolusi $\Delta d\approx \frac{d^2(f-n)}{nf\cdot 2^{24}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jarak dua permukaan koplanar $> 2\cdot\Delta d$, atau terapkan bias kemiringan sesuai sudut pandang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=0{,}1, f=1000$ ($24$-bit), di jarak $d=500\text{ m}$ diperoleh $\Delta d\approx\frac{250000}{0{,}1\times 16{,}77\times 10^6}\approx 0{,}149\text{ m}$. Dua dinding terpisah $5\text{ cm}$ akan berkedip parah (z-fighting).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mitigasi z-fighting pada geometri umum; shadow acne/bias khusus shadow map dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menuju solusi arsitektural terbaik berupa Reversed-Z di Subbab 12.D. Sumber: <em>Reed (2015), Depth Precision Visualized</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah `polygonOffset` konstan sangat besar untuk semua mesh sehingga permukaan jauh menembus dinding depan.</p>

  </details>

  <details>
  <summary><h3>D. Reversed-Z dengan depth buffer floating-point 32-bit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan kepadatan eksponen float32 di dekat angka $0$ untuk menyeimbangkan distribusi presisi kedalaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa float32 menyimpan presisi paling rapat di sekitar $0{,}0$ (berkebalikan dengan proyeksi standar yang menaruh jauh di $1{,}0$).</li>
    <li>Pemetaan near $\to 1{,}0$, far $\to 0{,}0$ dengan `glClipControl` (`ZERO_TO_ONE`) dan fungsi uji `GREATER`.</li>
    <li>Kombinasi ideal Reversed-Z + Infinite Far Plane ($P_{22}=0, P_{23}=n$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan infinite far reversed-Z ($[0,1]$): $z_n = n / (-z_e)$; clear value $=0{,}0$; compare $=\text{GREATER}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan format `D32_SFLOAT` (bukan `D24_UNORM`), karena reversed-Z tanpa float32 tidak memberikan keuntungan presisi eksponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=0{,}1\text{ m}$ dan jarak $d=1000\text{ m}$: $z_n=10^{-4}$. Karena presisi float32 pada $10^{-4}$ sekitar $10^{-11}$, resolusi $\Delta d\approx 10^{-4}\text{ m}$ ($0{,}1\text{ mm}$), ribuan kali lebih presisi daripada `D24_UNORM` standar!</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemetaan depth buffer modern; rendering atmosfer skala planet dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali pemilihan infinite far plane di Subbab 5.E. Sumber: <em>Upchurch & Desbrun (2012), Tightening the Precision of Perspective Rendering</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan matriks reversed-Z namun lupa mengubah fungsi uji depth dari `LESS` ke `GREATER` sehingga layar kosong.</p>

  </details>

  <details>
  <summary><h3>E. Early-Z, Depth Pre-Pass, dan Hierarchical Z (Hi-Z)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempercepat penolakan fragmen tertutup sebelum fragment shader dieksekusi oleh GPU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat hardware menjalankan early-Z: tanpa `discard` dan tanpa tulis bebas `gl_FragDepth`.</li>
    <li>Teknik depth pre-pass (Z-prepass) untuk merender hanya posisi pada pass ke-1 lalu warna dengan `EQUAL` pada pass ke-2.</li>
    <li>Piramida Hi-Z (depth mipmap maksimum/minimum) untuk menolak seluruh blok piksel atau objek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Z-prepass menghilangkan overdraw fragment shader dari $k$ menjadi $1$, penghematan bersih terjadi bila $T_{\text{prepass}} < (k-1)T_{\text{FS}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan objek opaque dari depan ke belakang (front-to-back) untuk memaksimalkan efisiensi early-Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada adegan $4\times$ overdraw dengan $T_{\text{FS}}=12\text{ ms}$ ($3\text{ ms}$ per layer) dan biaya Z-prepass $1{,}5\text{ ms}$, total waktu turun dari $12\text{ ms}$ menjadi $1{,}5+3{,}0=4{,}5\text{ ms}$ ($2{,}67\times$ lebih cepat).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada optimasi depth buffer; teknik occlusion query berbasis GPU dibahas lebih lanjut di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum membahas buffer tambahan stencil di Bab 13. Sumber: <em>Akenine-Möller et al. (2018), Bab 23.7</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai `depth_prepass` pada adegan vertex-bound sederhana yang justru menambah beban ganda transformasi geometri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Stencil Buffer, Depth-Stencil, dan Masking Per-Fragmen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah penggunaan buffer stencil 8-bit yang berpasangan dengan depth buffer untuk masking area, portal, outline objek, dan pemotongan CAD.</p>

  <details>
  <summary><h3>A. Format memori packed Depth-Stencil (D24S8 vs D32S8)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih format gabungan depth dan stencil berdasarkan kebutuhan presisi serta efisiensi VRAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur `D24_UNORM_S8_UINT` (4 byte/piksel) dibanding `D32_SFLOAT_S8_UINT` (5–8 byte/piksel terpadding).</li>
    <li>Penggunaan bitmask baca/tulis pada nilai stencil 8-bit ($0$–$255$).</li>
    <li>Kesesuaian dengan reversed-Z (membutuhkan `D32_SFLOAT_S8_UINT`).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total memori framebuffer depth-stencil: $W\times H\times B_{\text{ds}}$ byte.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `D24S8` hanya jika memori ketat dan proyeksi standar cukup; gunakan `D32S8` untuk reversed-Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $1920\times 1080$: `D24S8` (4 B) memakai $8{,}29\text{ MB}$, sedangkan `D32S8` terpadding 8 B memakai $16{,}59\text{ MB}$ (selisih $8{,}29\text{ MB}$ per target).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas alokasi buffer depth-stencil; shadow volume stencil dibahas sekilas sebagai rujukan klasik di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke uji stencil per-fragmen di Subbab 13.B. Sumber: <em>Khronos Group, Vulkan 1.3 Format Compatibility</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalokasikan `D24S8` bersama matriks reversed-Z sehingga kehilangan seluruh keuntungan float32.</p>

  </details>

  <details>
  <summary><h3>B. Operasi uji stencil: func, ref, mask, dan aksi (sfail, dpfail, dppass)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengontrol penulisan dan pengujian nilai stencil untuk setiap kombinasi lulus/gagal uji stencil dan depth.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus uji: `(ref & readMask) OP (stencilValue & readMask)`.</li>
    <li>Tiga kasus aksi: `sfail` (gagal stencil), `dpfail` (lolos stencil, gagal depth), `dppass` (lolos keduanya).</li>
    <li>Operasi umum: `KEEP`, `ZERO`, `REPLACE`, `INCR`, `DECR`, `INVERT`.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan evaluasi output merger: Scissor $\to$ Stencil Test $\to$ Depth Test $\to$ Blending.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konfigurasikan `writeMask` ke `0x00` saat hanya membaca stencil agar isi buffer tidak rusak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan `stencil=0`, `ref=1`, `readMask=0xFF`, `func=EQUAL`: fragmen gagal uji (`sfail`). Jika diset `func=ALWAYS, dppass=REPLACE`, seluruh piksel yang lolos depth akan menulis nilai `1`.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika output merger stencil; masking CSS/SVG 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada kasus portal dan outline objek di Subbab 13.C–13.D. Sumber: <em>OpenGL 4.6 Core Spec, Bab 17.3.5</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `ref` bernilai $256$ pada stencil 8-bit sehingga terbungkus (wrap) menjadi $0$.</p>

  </details>

  <details>
  <summary><h3>C. Masking portal, cermin planar, dan jendela potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membatasi rendering dunia sekunder hanya di dalam poligon portal atau permukaan cermin menggunakan stencil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: gambar geometri pintu portal hanya ke stencil (`colorMask=false, depthWrite=false`).</li>
    <li>Langkah 2: bersihkan depth (bila perlu) dan gambar adegan tujuan dengan syarat `stencil==1`.</li>
    <li>Langkah 3: kembalikan depth portal agar objek di depan pintu tetap menutupi adegan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan nilai `ref` bertingkat (`1, 2, 3, ...`) untuk portal rekursif agar tidak saling menimpa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup kembali `stencilTest` setelah pass portal selesai sebelum menggambar sisa scene.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah portal berukuran $400\times 600$ piksel hanya mengisi $240.000$ piksel dari $2.073.600$ piksel ($11{,}6\%$ layar); pass adegan sekunder tidak akan menulis ke $88{,}4\%$ area luar portal.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pada masking geometris stencil; pantulan PBR penuh dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan clipping plane kustom (Subbab 6.E). Sumber: <em>Lengyel (2016), Foundations of Game Engine Development</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mematikan `colorMask` saat menulis poligon portal ke stencil sehingga layar tertutup warna solid.</p>

  </details>

  <details>
  <summary><h3>D. Teknik outline seleksi objek (two-pass stencil)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat garis tepi warna tegas di sekeliling objek terpilih di editor CAD atau game strategi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pass 1: gambar objek normal sekaligus tulis nilai `1` ke stencil.</li>
    <li>Pass 2: perbesar objek sedikit (skala atau ekstrusi normal), matikan `depthTest`, gambar warna solid di piksel `stencil != 1`.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala tipis $s=1{,}03$ hanya bekerja mulus untuk objek cembung berpusat di asal; gunakan ekstrusi normal untuk bentuk kompleks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua pass memakai kamera $V,P$ identik dan bersihkan stencil sebelum seleksi baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Objek selebar $100$ piksel yang diekstrusi $3$ piksel di tiap arah membentuk bingkai outline konstan setebal $3$ piksel di sekeliling siluet tanpa menyentuh interiornya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi stencil pipeline; deteksi tepi post-processing Sobel dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemanfaatan stencil untuk penampang CAD di Subbab 13.E. Sumber: <em>de Vries, LearnOpenGL: Stencil Testing</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai skala seragam $1{,}05$ pada bentuk huruf L atau cincin sehingga outline meleset tidak sejajar.</p>

  </details>

  <details>
  <summary><h3>E. Penampang irisan solid CAD (stencil cap trick)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup lubang rongga pada mesh tertutup ketika dipotong oleh user clip plane.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mesh tertutup yang dipotong clip plane tampak berlubang seperti cangkang tipis.</li>
    <li>Trik `INCR_WRAP` untuk sisi belakang (back-face) dan `DECR_WRAP` untuk sisi depan (front-face) tanpa depth test.</li>
    <li>Menggambar quad bidang potong dengan warna solid di piksel bernilai stencil $\neq 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah sinar piksel menembus permukaan dalam lebih banyak dari permukaan luar ($n_{\text{back}}-n_{\text{front}}>0$), piksel berada di dalam irisan solid.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib memastikan mesh CAD bersifat watertight (tertutup rapat tanpa lubang atau normal terbalik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bola yang terpotong bidang $y=0$, sinar yang menembus bagian bawah menghasilkan $+1$ (back-face) dan $0$ (front-face terpotong), sehingga quad penutup hanya digambar tepat pada cakram lingkaran irisan.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus teknik penutupan irisan stencil; operasi CSG geometris eksak dibahas pada pemodelan CAD.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum membahas seluruh jenis culling di Bab 14. Sumber: <em>Akenine-Möller et al. (2018), Bab 19.7</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan trik stencil cap pada mesh terbuka (non-manifold) sehingga seluruh layar terisi warna tutup.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Culling: Back-Face, Frustum, dan Occlusion</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan teknik pembuangan geometri tak terlihat sedini mungkin di CPU maupun GPU agar beban transformasi dan rasterisasi tetap efisien.</p>

  <details>
  <summary><h3>A. Back-face culling berbasis winding order dan luas bertanda layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuang setengah segitiga pada mesh tertutup yang membelakangi kamera secara otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tanda luas ganda $2A$ pada koordinat layar (setelah transformasi viewport).</li>
    <li>Konvensi `GL_BACK` vs `GL_FRONT` dan `GL_CCW` vs `GL_CW`.</li>
    <li>Kapan back-face culling harus dimatikan (daun tipis, kain dua sisi, jendela).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk segitiga layar CCW: $2A=(x_1-x_0)(y_2-y_0)-(y_1-y_0)(x_2-x_0)$; jika $2A\le 0$, buang segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan apakah transformasi model mengandung skala negatif ($\det(M_3)<0$), yang membalik orientasi segitiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bola padat tertutup berisi $2.000$ segitiga, back-face culling langsung membuang sekitar $1.000$ segitiga ($\approx 50\%$) sebelum tahap rasterisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada culling sisi belakang; two-sided shading normal flip dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Bersinergi dengan frustum culling CPU di Subbab 14.B. Sumber: <em>Marschner & Shirley (2021), Bab 8.2</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan skala $(-1,1,1)$ untuk mencerminkan karakter tanpa membalik aturan `FrontFace` sehingga karakter tampak dalam-luar.</p>

  </details>

  <details>
  <summary><h3>B. Ekstraksi 6 bidang frustum dari matriks View-Projection (Gribb-Hartmann)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendapatkan persamaan keenam bidang batas frustum kamera langsung dari baris-baris matriks $VP$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Gribb-Hartmann untuk rentang klip $[-w,w]$ dan $[0,w]$.</li>
    <li>Normalisasi tiap bidang $(a,b,c,d)$ dengan membagi $\sqrt{a^2+b^2+c^2}$ agar jarak terukur dalam meter.</li>
    <li>Penyimpanan keenam bidang dalam array untuk uji cepat CPU.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $M=P\cdot V$ (baris $R_0,R_1,R_2,R_3$, OpenGL): left $=R_3+R_0$, right $=R_3-R_0$, bottom $=R_3+R_1$, top $=R_3-R_1$, near $=R_3+R_2$, far $=R_3-R_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk Vulkan/D3D ($z\in[0,w]$), bidang near cukup menggunakan baris $R_2$ langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bidang hasil ekstraksi adalah $(2,0,0,10)$, normalisasinya dibagi $\|(2,0,0)\|=2$ menjadi $(1,0,0,5)$; titik $(-6,0,0)$ memiliki jarak bertanda $-1<0$ (di luar frustum).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas matematika ekstraksi frustum; pemotongan geometris segitiga ada di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan uji bounding volume di Subbab 14.C. Sumber: <em>Gribb & Hartmann (2001), Fast Extraction of Viewing Frustum Planes</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai bidang yang belum dinormalisasi saat menguji jarak radius bola sehingga objek besar terbuang lebih awal.</p>

  </details>

  <details>
  <summary><h3>C. Uji frustum terhadap Bounding Sphere dan AABB (p-vertex / n-vertex)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah sebuah objek berada di luar, sebagian di dalam, atau sepenuhnya di dalam frustum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji bola: jarak pusat ke bidang $<-r \implies$ tolak.</li>
    <li>Uji AABB cepat memakai positive vertex (p-vertex) searah normal bidang.</li>
    <li>Pengurangan false positive dibanding uji 8 sudut kotak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kotak $[\mathbf{b}_{\min},\mathbf{b}_{\max}]$ dan normal bidang $\mathbf{n}$: pilih $p_i=b_{\max,i}$ bila $n_i\ge 0$, selainnya $b_{\min,i}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $\mathbf{n}\cdot\mathbf{p}+d<0$ pada salah satu dari $6$ bidang, seluruh AABB pasti di luar frustum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menguji $1.000$ objek dengan bola/AABB membutuhkan $\le 6$ dot product per objek ($<0{,}05\text{ ms}$ di CPU) dan bisa memangkas $70\%$ draw call yang berada di belakang kamera.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengujian frustum objek; struktur BVH/Octree besar diulas di Subbab 14.D.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah submission draw call tak berguna sebelum mencapai GPU. Sumber: <em>Akenine-Möller et al. (2018), Bab 22.14</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak AABB hanya karena salah satu sudutnya keluar bidang, padahal bagian lain masih terlihat di layar.</p>

  </details>

  <details>
  <summary><h3>D. Hierarki akselerasi spasial (BVH / Octree) untuk frustum culling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ribuan objek sekaligus secara logaritmik melalui struktur pohon bounding volume.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip early-accept (seluruh node di dalam $\implies$ tidak perlu uji anak) dan early-reject (node di luar $\implies$ buang seluruh sub-pohon).</li>
    <li>Perbandingan Octree (pembagian ruang seragam) vs BVH (pembagian mengikuti klaster objek).</li>
    <li>Biaya pembaruan pohon untuk objek dinamis vs statis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas traversal frustum pada pohon seimbang mendekati $O(\log N + k)$ dengan $k$ jumlah objek terlihat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan pohon statis (dibangun sekali saat load) dan daftar/pohon dinamis ringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $10.000$ pohon statis di hutan, uji linear butuh $10.000$ pengecekan; dengan BVH 4-ary dan $12\%$ pohon terlihat, traversal cukup menyentuh sekitar $1.400$ node.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas struktur spasial untuk culling; penggunaan BVH ray-triangle dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mengait ke culling objek tertutup (occlusion) di Subbab 14.E. Sumber: <em>Ericson (2004), Real-Time Collision Detection, Bab 6</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun ulang seluruh BVH adegan statis setiap frame di CPU.</p>

  </details>

  <details>
  <summary><h3>E. Occlusion culling: hardware queries, PVS, dan Hi-Z GPU culling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuang objek yang berada di dalam frustum namun tertutup rapat oleh dinding atau bangunan di depannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Potentially Visible Set (PVS) pra-hitung untuk arsitektur dalam ruang (ruangan/portal).</li>
    <li>Hardware occlusion query (risiko latensi baca balik CPU-GPU) dan conditional rendering.</li>
    <li>Modern GPU-driven Hi-Z occlusion culling memakai `compute shader` + `DrawIndexedIndirect`.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksikan AABB objek ke layar dan bandingkan kedalaman terdekatnya ($z_{\text{min}}$) dengan mipmap kedalaman maksimum Hi-Z area tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu simpan mipmap Hi-Z konservatif (nilai terjauh/terkecil sesuai standar atau reversed-Z) agar tidak pernah membuang objek yang sebenarnya tampak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam koridor kota padat, frustum culling tetap meloloskan $800$ objek; occlusion culling Hi-Z dapat membuang $650$ objek tertutup sehingga GPU hanya menggambar $150$ objek ($5{,}3\times$ pengurangan beban).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada occlusion culling geometri; ambient occlusion pencahayaan dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum masuk ke optimasi throughput GPU di Bab 15. Sumber: <em>Shopf et al. (2008), March of the Froblins: Hi-Z GPU Culling</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca hasil occlusion query secara sinkron di frame yang sama sehingga memicu stall CPU-GPU.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Optimasi Throughput: Instancing, Vertex Cache, dan LOD</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum strategi perangkat keras dan pengorganisasian data mesh untuk memaksimalkan kecepatan gambar ratusan ribu objek dan jutaan segitiga.</p>

  <details>
  <summary><h3>A. Geometry Instancing dan per-instance buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar ribuan salinan mesh identik hanya dengan satu draw call dan array transformasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan buffer vertex (step rate per-vertex) dan buffer instance (step rate per-instance).</li>
    <li>Penggunaan `gl_InstanceIndex` untuk membaca matriks model atau warna dari SSBO/UBO.</li>
    <li>Perhitungan penghematan overhead submission CPU.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah segitiga total $T_{\text{total}}=N_{\text{inst}}\times T_{\text{mesh}}$, dengan hanya $1$ draw call.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan instancing untuk pohon, batu, rumput, baut CAD, atau prajurit yang berbagi mesh sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggambar $5.000$ baut pada model mesin CAD sebagai draw call terpisah memakan $\approx 25\text{ ms}$ CPU; dengan 1 instanced draw call, biaya CPU turun menjadi $<0{,}02\text{ ms}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas instancing geometri dasar; sistem animasi kerumunan diulas di cabang Animasi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Diperkuat oleh pengurutan ulang cache vertex di Subbab 15.B. Sumber: <em>Akenine-Möller et al. (2018), Bab 18.4.3</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirimkan buffer matriks per-instance statis ulang setiap frame padahal posisinya tidak berubah.</p>

  </details>

  <details>
  <summary><h3>B. Optimasi Pre-TnL dan Post-TnL Vertex Cache (Algoritma Forsyth)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menata ulang indeks segitiga dan urutan vertex agar locality cache memori GPU optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: overdraw optimization (opsional) dengan menjaga urutan lokal.</li>
    <li>Tahap 2: pengurutan indeks segitiga dengan skor valence + posisi di cache LRU (Forsyth).</li>
    <li>Tahap 3: vertex fetch optimization (menempatkan vertex di array sesuai urutan kemunculan pertama).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik keberhasilan: ACMR mendekati $0{,}5$ dan ATVR (Average Transform-to-Vertex Ratio) mendekati $1{,}0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan optimasi ini secara offline di pipeline aset (build time), bukan saat runtime.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesh karakter $30.000$ segitiga ($15.000$ vertex): indeks teracak menghasilkan $\text{ACMR}\approx 2{,}4$ ($72.000$ VS runs); setelah optimasi Forsyth, $\text{ACMR}\approx 0{,}62$ ($18.600$ VS runs, hemat $74\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada tata letak indeks/vertex; kompresi geometri Draco dibahas pada transmisi web.</p>

  <h4>Keterkaitan</h4>
  <p>Memaksimalkan kinerja Post-TnL Cache dari Subbab 11.B. Sumber: <em>Kapoulkni (2019), meshoptimizer Library Documentation</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan indeks tetapi lupa menata ulang array vertex sehingga pre-TnL memory fetch tetap melompat-lompat.</p>

  </details>

  <details>
  <summary><h3>C. Indeks 16-bit vs 32-bit dan restart primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih lebar integer indeks minimum untuk memangkas bandwidth memori dan cache footprint.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas indeks `uint16` ($65.535$ vertex unik) dibanding `uint32` ($4{,}29\times 10^9$).</li>
    <li>Pemanfaatan nilai `0xFFFF` untuk primitive restart pada triangle strip.</li>
    <li>Pemecahan mesh besar menjadi sub-mesh di bawah $65.536$ vertex.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memori indeks `uint16` tepat $50\%$ lebih kecil dari `uint32`: $2\text{ B}$ vs $4\text{ B}$ per indeks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `uint16` untuk semua mesh standar ($\le 65.535$ vertex) kecuali benar-benar diperlukan `uint32`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesh $60.000$ segitiga ($180.000$ indeks): `uint32` memakai $720\text{ KB}$, sedangkan `uint16` cukup $360\text{ KB}$ (hemat $360\text{ KB}$ bandwidth per draw call).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada lebar data indeks; teknik kuantisasi posisi vertex dibahas di Subbab 15.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan beban memori sebelum memasuki kompresi atribut vertex di Subbab 15.D. Sumber: <em>Khronos Group, glTF 2.0 Best Practices</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `uint16` pada mesh $70.000$ vertex sehingga indeks meluap dan menarik segitiga acak melintasi layar.</p>

  </details>

  <details>
  <summary><h3>D. Kuantisasi atribut vertex (half-float, UNORM/SNORM, octahedral normal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkecil ukuran struct vertex hingga separuhnya tanpa penurunan visual yang terasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpanan UV dalam `float16` (`half2`: 4 B) vs `float32` (`vec2`: 8 B).</li>
    <li>Pengkodean vektor normal 3D menjadi 2 komponen octahedral `snorm16x2` (4 B) atau `snorm8x2` (2 B).</li>
    <li>Pengaruh terhadap bandwidth fetch vertex shader dan ukuran file aset.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada format `octahedral snorm16x2`, galat sudut rata-rata normal biasanya $<0{,}01^\circ$ dengan ukuran hanya $4\text{ B}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan posisi dalam `float32` (atau `int16` berskala AABB lokal); kompresi normal dan UV aman untuk mayoritas aset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas struct vertex dari `P3f(12)+N3f(12)+T4f(16)+UV2f(8)=48 B` menjadi `P3f(12)+N2sn16(4)+T2sn16(4)+UV2f16(4)=24 B` menghemat tepat $50\%$ VRAM dan bandwidth vertex.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kuantisasi memori vertex; format kompresi tekstur BCn/ASTC dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mengait langsung ke throughput cache di Subbab 15.B. Sumber: <em>Cigolle et al. (2014), A Survey of Efficient Representations for Independent Unit Vectors</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkuantisasi UV ke `float16` pada atlas tekstur raksasa berulang ($u>100$) sehingga muncul pergeseran piksel.</p>

  </details>

  <details>
  <summary><h3>E. Level of Detail (LOD) diskrit dan pencegahan popping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menukar mesh beresolusi tinggi dengan versi lebih sederhana ketika objek menjauh dari kamera.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan LOD berdasarkan tinggi proyeksi layar (Subbab 7.E) atau rasio luas bounding sphere.</li>
    <li>Histeresis ambang batas jarak agar tidak berkedip bolak-balik di perbatasan LOD.</li>
    <li>Teknik alpha dithering/cross-fade untuk transisi mulus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio umum reduksi: $\text{LOD}_k$ memiliki sekitar $50\%$ segitiga dari $\text{LOD}_{k-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan margin histeresis $\pm 5\%$ pada ambang jarak pergantian agar stabil saat kamera berhenti di batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Objek berjarak $5\text{ m}$ memakai $\text{LOD}_0$ ($16.000$ segitiga), di $20\text{ m}$ memakai $\text{LOD}_1$ ($4.000$), dan di $60\text{ m}$ memakai $\text{LOD}_2$ ($1.000$) — beban puncak turun $16\times$ di kejauhan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan dan manajemen LOD runtime; algoritma edge-collapse Quadric Error Metrics dibahas di pemodelan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep screen-space coverage Subbab 7.E. Sumber: <em>Luebke et al. (2002), Level of Detail for 3D Graphics</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar LOD tanpa histeresis sehingga mesh berganti-ganti setiap frame ketika kamera bergetar di jarak ambang.</p>

  </details>

  <details>
  <summary><h3>F. Multi-Draw Indirect (MDI) dan GPU-driven pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiarkan compute shader mengisi daftar perintah draw call langsung di VRAM tanpa campur tangan CPU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur perintah `VkDrawIndexedIndirectCommand` (indexCount, instanceCount, firstIndex, vertexOffset, firstInstance).</li>
    <li>Penggabungan ratusan mesh ke dalam satu giant vertex/index buffer (megabuffer).</li>
    <li>Integrasi culling frustum + Hi-Z langsung di compute shader.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap perintah indirect hanya berukuran $20\text{ B}$; $10.000$ perintah membutuhkan buffer hanya $200\text{ KB}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan seluruh aset mesh yang memakai layout vertex sama agar dapat dieksekusi dengan 1 panggilan MDI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $4.000$ objek berbeda dapat di-cull dan dirender melalui 1 compute dispatch + 1 panggilan `DrawIndexedIndirectCount`, menurunkan overhead driver CPU ke mendekati nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip indirect drawing pipeline; arsitektur cluster virtualized geometry (seperti Nanite) dibahas di riset rendering mutakhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebelum memasuki studi aplikasi di Bab 16. Sumber: <em>Khronos Group, Vulkan Indirect Drawing Guide</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan perintah indirect tanpa menguji batas kapasitas buffer `maxDrawCount` sehingga memicu crash GPU.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Pipeline 3D: Game, CAD, dan Visualisasi Ilmiah</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah perbedaan prioritas rekayasa pipeline grafika 3D pada tiga ranah industri utama: game real-time, perangkat lunak CAD, dan visualisasi data ilmiah.</p>

  <details>
  <summary><h3>A. Pipeline 3D untuk game real-time (anggaran 16,67 ms / 60 FPS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan jumlah draw call, LOD agresif, dan presisi visual demi kestabilan frame time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target latensi ketat: $16{,}67\text{ ms}$ ($60\text{ FPS}$) atau $8{,}33\text{ ms}$ ($120\text{ FPS}$).</li>
    <li>Prioritas frustum/Hi-Z culling, instancing vegetasi, dan kuantisasi memori aset.</li>
    <li>Toleransi aproksimasi visual kecil selama tidak tampak saat gerak cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran vertex/transformasi hanya sebagian kecil (umumnya $10$–$25\%$) dari total anggaran frame.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan reversed-Z + frustum culling + LOD + megabuffer agar GPU tidak idle menunggu CPU.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada target $60\text{ FPS}$, bila simulasi fisika & AI memakan $4\text{ ms}$ dan post-processing $3\text{ ms}$, maka keseluruhan pipeline geometri + shading hanya menyisakan $9{,}67\text{ ms}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kebutuhan pipeline geometri game; pencahayaan/PBR real-time dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan kebutuhan presisi CAD di Subbab 16.B. Sumber: <em>Gregory (2018), Game Engine Architecture, 3rd ed.</em></p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan ketelitian NURBS mentah atau float64 penuh di semua tahap runtime game sehingga frame rate jatuh.</p>

  </details>

  <details>
  <summary><h3>B. Pipeline 3D untuk CAD dan rekayasa teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempertahankan akurasi dimensi sub-milimeter, proyeksi ortografis bebas distorsi, dan seleksi tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan proyeksi ortografis isometrik/tampak depan serta kamera origin-shifting (double precision).</li>
    <li>Penekanan pada garis tepi tajam (crease/wireframe overlay), clip plane penampang, dan stencil cap.</li>
    <li>Interaksi picking objek/titik/sisi dengan akurat (unprojection ray-mesh).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat model CAD sering disimpan dalam float64 lalu dipusatkan relatif ke origin sebelum tessellation float32.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan `polygonOffset` saat menumpuk garis tepi wireframe di atas permukaan solid agar tidak terjadi z-fighting.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model jembatan sepanjang $1.200\text{ m}$ dengan baut $10\text{ mm}$, rasio ukuran mencapai $120.000:1$; kombinasi origin-shifting + reversed-Z menjaga baut tetap tajam tanpa getaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pipeline visualisasi CAD; algoritma pemodelan parametrik B-Rep/NURBS dibahas di literatur CAD.</p>

  <h4>Keterkaitan</h4>
  <p>Bandingkan dengan kebutuhan visualisasi ilmiah di Subbab 16.C. Sumber: <em>Farin (2002), Curves and Surfaces for CAGD</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan garis dimensi wireframe tepat pada depth yang sama dengan permukaan solid tanpa depth bias.</p>

  </details>

  <details>
  <summary><h3>C. Pipeline 3D untuk visualisasi ilmiah dan data volumetrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menampilkan jutaan titik data, isosurface mesh, dan garis alir (streamline) secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan vertex instancing/point sprite untuk plot jutaan titik (point cloud).</li>
    <li>Pemetaan nilai skalar ke koordinat tekstur palet warna (colormap lookup 1D) yang bebas bias.</li>
    <li>Manajemen transparansi dan irisan penampang (slicing plane) data medis/CT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada data $N$ titik dalam buffer float32 $(x,y,z,s)$ berukuran $16\text{ B/titik}$, $10^7$ titik membutuhkan $160\text{ MB}$ VRAM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kamera presisi tinggi dan sumbu skala bebas (non-uniform scale) bila dimensi fisika $(x,y,z)$ berbeda skala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Visualisasi suhu laut $1000\text{ km}\times 1000\text{ km}\times 5\text{ km}$ memerlukan faktor eksagerasi vertikal $20\times$ (dan koreksi matriks normal) agar variasi kedalaman terlihat jelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada representasi pipeline geometri ilmiah; volume ray-marching dan pencahayaan volumetrik dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani ke pemilihan API grafika modern di Subbab 16.D. Sumber: <em>Schroeder et al. (2006), The Visualization Toolkit (VTK)</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pemetaan warna yang seragam perseptual (seperti Viridis) sehingga struktur data menyesatkan pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan konvensi API grafis: OpenGL, Direct3D 12, Vulkan, dan WebGPU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel pemetaan konvensi koordinat dan depth antar-API agar kode lintas-platform tidak meleset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan rentang clip $Z$: OpenGL $[-1,1]$ vs Vulkan/D3D12/WebGPU $[0,1]$.</li>
    <li>Arah sumbu $Y$ clip space: Vulkan Y-down (tanpa flip) vs OpenGL/D3D12/WebGPU Y-up.</li>
    <li>Lokasi asal tekstur UV dan aturan provoking vertex.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks konversi OpenGL clip ke Vulkan/D3D: $z'=0{,}5z+0{,}5w$ (baris Z diskalakan $0{,}5$ dan digeser $0{,}5$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pusatkan abstraksi proyeksi dalam satu fungsi utilitas yang menerima flag `clipSpace` dan `yFlip`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memakai matriks proyeksi GLM default (OpenGL $[-1,1]$) langsung di Vulkan memotong tepat separuh depan frustum ($z_n<0$) karena Vulkan langsung membuang semua titik dengan $z_c<0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbedaan matematis pipeline; sintaks inisialisasi perangkat/instance dibahas di dokumentasi masing-masing API.</p>

  <h4>Keterkaitan</h4>
  <p>Penting bagi portabilitas lintas-platform di Subbab 16.E. Sumber: <em>Khronos Group, Vulkan/OpenGL/WebGPU Specifications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah viewport height menjadi negatif untuk membalik sumbu Y Vulkan tanpa mengecek ulang aturan back-face winding.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus alur transformasi penuh satu segitiga 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri angka nyata satu segitiga dari ruang objek lokal hingga piksel framebuffer layar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: input 3 vertex lokal + matriks $M,V,P$.</li>
    <li>Langkah 2: clip space, perspective divide, NDC, viewport transform.</li>
    <li>Langkah 3: edge function, bobot barycentric, dan pengujian nilai $z_{\text{ndc}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan kamera sederhana di $(0,0,5)$ menatap asal, $\text{fov}_y=90^\circ, a=1, n=1, f=10$, viewport $800\times 800$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada tahap yang terlewat dan verifikasi bahwa setiap angka berada di rentang legal ruang masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Vertex lokal $(0,1,0,1)$ dengan $M=I$ menjadi view $(0,1,-5,1)$. Dengan $g=1$, clip space menghasilkan $(0, 1, 3{,}89, 5)$ (OpenGL $[-1,1]$) $\to$ NDC $(0, 0{,}2, 0{,}778)$ $\to$ layar $(400, 480)$ dengan kedalaman $z_w=0{,}889$.</p>

  <h4>Batas Cakupan</h4>
  <p>Merangkum seluruh alur matematis Buku 02 dalam satu contoh terpadu; tanpa menambahkan shader pencahayaan Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur pengujian unit untuk software rasterizer di Bab 18. Sumber: <em>Marschner & Shirley (2021), Bab 7–8</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan kesalahan tanda pada $z_e=-5$ sehingga $w_c=-5$ dan seluruh segitiga menghilang di belakang kamera.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Perbandingan Pendekatan Penentuan Permukaan Terlihat (HSR)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan Z-buffer terhadap alternatif historis dan modern seperti Painter's Algorithm, BSP Tree, dan OIT/A-Buffer untuk transparansi.</p>

  <details>
  <summary><h3>A. Painter's Algorithm dan kegagalan poligon saling menembus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi teknik pengurutan belakang-ke-depan beserta kasus batas yang tidak bisa diselesaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip dasar: urutkan semua poligon dari terjauh ke terdekat lalu timpa ke framebuffer.</li>
    <li>Dua kegagalan klasik: siklus tumpang tindih (cyclic overlap) dan segitiga saling berpotongan.</li>
    <li>Kapan tetap berguna (UI 2D datar dan partikel transparan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas pengurutan $O(N\log N)$ per frame dan tetap tidak memiliki urutan valid untuk siklus 3 segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan gunakan Painter's Algorithm untuk mesh 3D padat; simpan hanya untuk pengurutan objek transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga segitiga $A, B, C$ yang masing-masing menutupi sebagian yang lain membentuk siklus $A>B>C>A$; tidak ada urutan gambar tunggal yang benar tanpa memotong segitiga secara fisik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterbatasan HSR; kompositing warna transparan 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan historis lahirnya Z-buffer (Bab 12). Sumber: <em>Hughes et al. (2013), Bab 36</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurutkan mesh besar hanya berdasarkan jarak titik pusat objek sehingga objek panjang tampil menembus lantai.</p>

  </details>

  <details>
  <summary><h3>B. Binary Space Partitioning (BSP Tree) untuk ruang statis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempelajari bagaimana pembelahan ruang biner memberikan urutan pandang eksak dari sembarang posisi kamera.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi pohon dengan memilih bidang pemisah dan membelah poligon yang terpotong.</li>
    <li>Traversal in-order relatif terhadap posisi kamera ($\mathbf{e}\cdot\mathbf{n}+d$).</li>
    <li>Kelebihan untuk level klasik statis vs kelemahan pada adegan dinamis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kamera di sisi depan bidang pemisah, gambar sub-pohon belakang dahulu, lalu poligon node, lalu sub-pohon depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari membangun BSP dinamis setiap frame; hanya cocok untuk struktur ruangan statis atau deteksi tabrakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $1$ dari $100$ dinding memotong $10$ poligon lain saat pembangunan BSP, total poligon dapat membengkak $1{,}5\times$–$3\times$ demi menjaga urutan eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas HSR berbasis BSP; pemanfaatan BSP untuk AI navigasi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Bandingkan memori dan fleksibilitasnya dengan Z-buffer di Subbab 17.E. Sumber: <em>Fuchs, Kedem, Naylor (1980), On Visible Surface Generation by A Priori Tree Structures</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih bidang pemisah buruk yang membelah sebagian besar geometri sehingga pohon BSP sangat dalam dan tidak seimbang.</p>

  </details>

  <details>
  <summary><h3>C. A-Buffer dan Order-Independent Transparency (OIT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas cara menangani banyak lapisan transparan per piksel tanpa pengurutan CPU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur linked-list per piksel (A-buffer) di VRAM menggunakan atomic counter.</li>
    <li>Proses pengurutan daftar pendek lapisan di pass resolusi akhir.</li>
    <li>Alternatif hemat memori: Weighted Blended OIT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila layar rata-rata memiliki $k$ lapisan transparan per piksel, memori A-buffer $\approx W\times H\times k\times S_{\text{node}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan batas maksimum node per piksel (mis. $16$ atau $32$) agar VRAM tidak meluap saat overdraw ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $1920\times 1080$ dengan rata-rata $4$ lapisan ($8\text{ B/node}$: warna terkompresi + depth + pointer), alokasi buffer mencapai $1920\times 1080\times 4\times 8\text{ B}\approx 63{,}28\text{ MiB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mekanisme HSR transparan; pencahayaan kaca/refraksi fisik dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterbatasan Z-buffer untuk transparansi di Bab 12. Sumber: <em>Carpenter (1984), The A-buffer, an Antialiased Hidden Surface Method</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan linked-list tak terbatas sehingga satu pemandangan penuh kabut memenuhi seluruh memori GPU.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan konseptual Rasterisasi vs Ray Casting / Visibility Buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami posisi rasterisasi segitiga dibanding metode pengujian sinar dan pendekatan hybrid visibility buffer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan loop luar: Rasterisasi mengiterasi segitiga lalu piksel; Ray Casting mengiterasi piksel lalu objek.</li>
    <li>Konsep Visibility Buffer (hanya menyimpan `triangleID` dan `instanceID` per piksel).</li>
    <li>Keunggulan memory bandwidth Visibility Buffer pada adegan padat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format Visibility Buffer cukup menyimpan $32$-bit ID (`uint32` = $4\text{ B/piksel}$), jauh lebih ringkas daripada G-buffer penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasterisasi standar untuk proyeksi cepat dan pertimbangkan Visibility Buffer saat mengelola overdraw sangat tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada resolusi $2560\times 1440$, Visibility Buffer `R32_UINT` membutuhkan $14{,}75\text{ MB}$, sedangkan multi-target G-buffer $4\times$ RGBA16F membutuhkan $117{,}96\text{ MB}$ ($8\times$ lebih besar).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan penentuan visibilitas permukaan; path tracing/pencahayaan global dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mengait ke optimasi pipeline di Bab 15. Sumber: <em>Burns & Hunt (2013), The Visibility Buffer: A Cache-Friendly Approach</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Visibility Buffer menghilangkan kebutuhan akan depth buffer saat rasterisasi.</p>

  </details>

  <details>
  <summary><h3>E. Matriks pemilihan metode HSR berdasarkan kebutuhan proyek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kriteria pengambilan keputusan teknis antara Z-buffer, reversed-Z, OIT, dan Visibility Buffer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan biaya memori, kestabilan presisi, dukungan transparansi, dan performa dinamis.</li>
    <li>Rekomendasi default untuk game 3D, CAD, dan visualisasi web.</li>
    <li>Pola hybrid: opaque dengan Reversed-Z + transparan terurut atau Weighted OIT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi trade-off empat dimensi: waktu CPU, bandwidth GPU, VRAM, dan dukungan perangkat keras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode paling sederhana yang memenuhi presisi dan target frame rate tanpa over-engineering.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aplikasi CAD skala $5\text{ km}$ dengan target $60\text{ FPS}$: kombinasi **Reversed-Z `D32_SFLOAT`** (opaque) + **Sorted Painter's** (kaca/transparan) memberikan rasio kualitas/kompleksitas terbaik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan penentuan visibilitas pipeline; tidak mengevaluasi teknik pencahayaan Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum masuk ke pengujian dan debugging pipeline di Bab 18. Sumber: <em>Akenine-Möller et al. (2018), Bab 23.7</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan algoritma A-buffer berat pada perangkat seluler hanya untuk beberapa partikel asap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pengujian, Debugging, dan Validasi Numerik Pipeline 3D</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan praktik verifikasi matematis, inspeksi frame GPU, visualisasi buffer perantara, dan pengujian regresi untuk menangkap bug transformasi sejak dini.</p>

  <details>
  <summary><h3>A. Unit test matriks, quaternion, dan transformasi ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan rumus aljabar 3D bebas kesalahan tanda dan transpose melalui pengujian otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian identitas invers: $M\cdot M^{-1}=I$ dan $R\cdot R^T=I$ dalam toleransi $\varepsilon=10^{-5}$.</li>
    <li>Verifikasi ekivalensi konversi Euler $\leftrightarrow$ Quaternion $\leftrightarrow$ Matriks $4\times 4$.</li>
    <li>Pengujian kasus degenerat: skala nol, sumbu normal nol, dan pitch $\pm 90^\circ$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan galat maksimum komponen $\|M\cdot M^{-1}-I\|_\infty < \varepsilon$ sebagai syarat lulus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sudut batas ($0^\circ, 90^\circ, 180^\circ, -90^\circ, 270^\circ$) karena bug tanda sinus/kosinus paling sering muncul di kuadran tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika `lookAt` diuji dengan mata di $(0,0,5)$ dan titik tengah kubus di $(0,0,0)$, pastikan hasil $V\cdot M$ menempatkan pusat kubus tepat di $(0,0,-5)$ dengan deviasi $<10^{-6}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengujian logika transformasi 3D; pengujian visual golden image 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi debugging runtime dengan RenderDoc di Subbab 18.B. Sumber: <em>Dunn & Parberry (2011), Bab 6</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan perbandingan `==` eksak pada bilangan float32 sehingga test gagal palsu karena galat pembulatan $10^{-7}$.</p>

  </details>

  <details>
  <summary><h3>B. Inspeksi frame GPU (RenderDoc): VS output, mesh viewer, dan depth view</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak letak objek yang hilang dengan memeriksa data setiap tahap pipeline secara interaktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek tab Mesh Viewer: perbandingan input vertex vs post-VS clip space.</li>
    <li>Visualisasi kanal depth buffer dan stencil buffer untuk melihat apakah objek terpotong near/far.</li>
    <li>Memeriksa state aktif: face culling, scissor rect, blending, dan fungsi perbandingan depth.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa cepat "segitiga hilang": (1) $w_c\le 0$? (2) di luar frustum? (3) ter-cull winding order? (4) gagal depth/stencil? (5) scissor $0$?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tangkap 1 frame dan telusuri draw call bermasalah dari input hingga output merger satu per satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika post-VS menunjukkan $(x_c,y_c,z_c,w_c)=(0,0,-2,1)$ pada OpenGL/Vulkan, maka posisi objek terpotong oleh bidang near; segera cek arah kamera dan urutan matriks $MVP$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas debugging geometri dan state pipeline; profiling ray-tracing dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan bersama visualisasi debug warna di Subbab 18.C. Sumber: <em>RenderDoc Official Documentation, Mesh & Pipeline Viewer</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menebak kode shader rusak tanpa memverifikasi terlebih dahulu isi vertex buffer dan matriks di inspektur frame.</p>

  </details>

  <details>
  <summary><h3>C. Visualisasi buffer debug: normal, barycentric, depth linier, dan overdraw</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan data internal geometris ke warna RGB agar bug visual terlihat dalam hitungan detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal map debug: $\mathbf{c}=0{,}5\mathbf{n}+0{,}5$ untuk mengecek normal terbalik atau skala non-seragam.</li>
    <li>Linierisasi depth untuk inspeksi rentang kamera $d=\frac{nf}{f-z_n(f-n)}$ (OpenGL/D3D).</li>
    <li>Heatmap overdraw menggunakan additive blending `+1` per fragmen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk visualisasi warna overdraw: gunakan warna dasar $(0{,}1,0{,}0,0{,}0)$ dengan blending `ONE, ONE`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan toggle mode debug di menu pengembang agar mudah memeriksa setiap aset baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada heatmap additive $+0{,}1$ kanal merah, area yang menyala merah penuh ($1{,}0$) berarti mengalami overdraw $\ge 10\times$ (perlu perbaikan culling atau penataan objek).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada debug visual geometri/pipeline; profil warna sRGB/HDR dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pengukuran kinerja di Subbab 18.D. Sumber: <em>Akenine-Möller et al. (2018), Bab 18.3</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan `gl_FragCoord.z` mentah ke layar sehingga hampir seluruh adegan tampak putih polos sulit dibedakan.</p>

  </details>

  <details>
  <summary><h3>D. Profiling CPU/GPU timestamp query dan deteksi bottleneck</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur waktu eksekusi sebenarnya di perangkat keras GPU secara asinkron tanpa mengganggu frame rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa `std::chrono` di CPU tidak mengukur waktu GPU yang berjalan asinkron.</li>
    <li>Pemakaian GPU timestamp query (`vkCmdWriteTimestamp` / `GL_TIME_ELAPSED`) dan frame timeline.</li>
    <li>Membedakan CPU-bound, vertex-bound, fragment-bound, dan bandwidth-bound.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih timestamp GPU: $T_{\text{pass}}=(t_{\text{end}}-t_{\text{start}})\times\text{timestampPeriod}$ dalam nanodetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca hasil query dengan jeda minimal $2$–$3$ frame agar tidak memicu stall pipeline.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika resolusi layar diperkecil $50\%$ (jumlah piksel turun $4\times$) dan waktu GPU turun dari $16\text{ ms}$ ke $4{,}5\text{ ms}$, maka aplikasi tersebut sangat **fragment/fill-rate bound**.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi profiling pipeline; tuning khusus driver vendor dibahas pada panduan vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian otomatis di Subbab 18.E. Sumber: <em>GPUOpen / NVIDIA Nsight Graphics Profiling Guide</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan `glFinish()` di sekitar draw call saat profiling sehingga merusak antrean paralel dan menyesatkan angka FPS.</p>

  </details>

  <details>
  <summary><h3>E. Validasi silang software rasterizer vs hardware GPU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun uji regresi otomatis untuk memastikan output rasterizer referensi cocok dengan spesifikasi API.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjalankan satu set segitiga uji (garis batas, sudut tipis, skala negatif, near clip) di kedua implementasi.</li>
    <li>Metrik selisih piksel absolut maksimum dan jumlah piksel berbeda di luar batas tepi sub-piksel.</li>
    <li>Penggunaan untuk verifikasi pembelajaran maupun pengujian shader CI.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas toleransi tepi: perbedaan $\le 1\%$ piksel tepat pada garis tepi segitiga akibat variasi aturan tie-breaking float vs fixed-point.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kamera deterministik dan ukuran viewport kecil (mis. $256\times 256$) agar pengujian CI selesai cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $65.536$ piksel pada uji satu quad diagonal, software rasterizer fixed-point $4$-bit dan GPU Vulkan harus memiliki $0$ perbedaan pada interior solid dan $<15$ piksel transisi di sepanjang tepi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi matematis rasterisasi 3D; perbandingan kompresi gambar PSNR 2D dibahas di Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 menuju sintesis jembatan ke Buku 05 di Bab 19. Sumber: <em>Khronos Group, Vulkan Conformance Test Suite Overview</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih piksel tanpa mematikan antialiasing/multisampling sehingga angka galat tepi membengkak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Arsitektur dan Jembatan menuju Rendering & Shading (Buku 05)</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkum prinsip emas pipeline 3D dari vertex hingga depth buffer, menyoroti masalah terbuka industri, dan membuka jembatan konseptual ke pencahayaan di Buku 05.</p>

  <details>
  <summary><h3>A. Daftar periksa arsitektur pipeline 3D siap produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun panduan keputusan tunggal untuk memulai proyek 3D baru tanpa jebakan koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan satu standar konvensi sumbu (tangan kanan, Y-up, CCW front-face).</li>
    <li>Standar kedalaman default: clip space $[0,1]$, `D32_SFLOAT`, reversed-Z, infinite far plane.</li>
    <li>Tata letak memori: indexed mesh `uint16`, vertex terkuantisasi, AoS/SoA sesuai pass.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima keputusan wajib di hari pertama: handedness, up-axis, winding order, clip-Z range, dan depth format.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan kelima keputusan tersebut dalam satu berkas header/konfigurasi bersama di repositori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu ketidaksesuaian (mis. aset Blender Z-up tanpa konversi ke Y-up) dapat menggeser gravitasi, kamera, dan pencahayaan sekaligus — biaya perbaikan naik $10\times$ bila terlambat dideteksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Merangkum standar pipeline geometri Buku 02; tidak menyertakan konfigurasi PBR/shadow map Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kerangka bersih sebelum membaca jembatan shading di Subbab 19.E. Sumber: <em>Akenine-Möller et al. (2018), Bab 2 & 4</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai pengembangan shader pencahayaan sebelum kontrak koordinat dan depth buffer diuji tuntas.</p>

  </details>

  <details>
  <summary><h3>B. Rangkuman jebakan numerik utama di pipeline geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari empat sumber bug paling sering pada implementasi grafika 3D dari nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Perkalian matriks $T,R,S$ terbalik atau mencampur row-major dan column-major.</li>
    <li>2. Transformasi normal tanpa matriks inverse-transpose pada skala non-seragam.</li>
    <li>3. Interpolasi UV linier layar tanpa koreksi $1/w_c$ atau lupa `centroid` di MSAA.</li>
    <li>4. Memasang near plane terlalu kecil tanpa reversed-Z float32.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat bug ini memiliki gejala khas: objek mengorbit pusat, cahaya miring aneh, tekstur bengkok, dan dinding berkedip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan unit test Bab 18.A dan RenderDoc Bab 18.B untuk memeriksa setiap gejala secara sistematis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perbandingan `D24_UNORM` ($n=0{,}01, f=1000$) vs Reversed-Z `D32_SFLOAT` ($n=0{,}1, f=\infty$), presisi jarak $500\text{ m}$ meningkat lebih dari $100.000\times$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada jebakan numerik geometri/rasterisasi; artifact BRDF/fireflies dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mengait langsung ke contoh evaluasi Bab 18. Sumber: <em>Reed (2015), Depth Precision Visualized</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan z-fighting dengan terus memperkecil far plane hingga memotong pemandangan langit.</p>

  </details>

  <details>
  <summary><h3>C. Evolusi pipeline: fixed-function hingga GPU-driven meshlets</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perjalanan sejarah arsitektur grafika 3D dari OpenGL 1.x hingga standar modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Era 1990-an: fixed-function TnL dan matriks global `glPushMatrix`.</li>
    <li>Era 2000-an: shader terprogram (VS/FS) dan unified shader cores.</li>
    <li>Era 2020-an: GPU-driven rendering, Task/Mesh Shader, dan ray-tracing hybrid.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tren jangka panjang: memindahkan logika culling, LOD, dan pengisian perintah draw dari CPU ke GPU.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami pondasi matriks, clipping, dan depth buffer klasik karena semuanya tetap aktif di dalam arsitektur modern.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan dari fixed-function (1998) ke pipeline GPU-driven modern meningkatkan jumlah segitiga interaktif per frame dari puluhan ribu menjadi ratusan juta.</p>

  <h4>Batas Cakupan</h4>
  <p>Memberikan konteks evolusi pipeline geometri; detail teknik global illumination terbaru ada di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan wawasan arah riset terbuka di Subbab 19.D. Sumber: <em>Kilgard & Bolz (2012), GPU-accelerated Path Rendering & History Notes</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dasar matematika klasik dengan alasan semuanya sudah ditangani otomatis oleh mesin game.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka: mikro-poligon, antialiasing geometri, dan transparansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyoroti tantangan aktif dalam riset rasterisasi 3D yang belum memiliki solusi tunggal sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas efisiensi quad $2\times 2$ ketika ukuran segitiga mengecil hingga sub-piksel.</li>
    <li>Beban memori dan sinkronisasi untuk Order-Independent Transparency akurat pada jutaan partikel.</li>
    <li>Keseimbangan energi dan latensi antara rasterisasi tradisional dengan software/hardware ray tracing.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk segitiga luas $<1$ piksel, rasterisasi berbasis quad kehilangan minimal $75\%$ efisiensi karena helper invocations.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti perkembangan spesifikasi Vulkan/Direct3D untuk cluster-based culling dan visibilitas sub-piksel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada proyeksi $4\text{K}$ ($8{,}29\text{ juta}$ piksel), menggambar $20\text{ juta}$ segitiga berarti rata-rata terdapat $>2{,}4$ segitiga per piksel — wilayah tempat visibility buffer dan compute rasterizer mulai bersaing dengan hardware rasterizer.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada tantangan geometri/visibilitas; tantangan noise path-tracing dibahas di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pintu masuk ke pembahasan rendering/shading di Subbab 19.E. Sumber: <em>Karis (2021), Nanite: A Deep Dive (SIGGRAPH)</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan satu arsitektur tunggal selalu unggul di semua skala resolusi dan platform.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan ke Buku 05: dari fragmen geometris menuju rendering & shading</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan keluaran akhir Buku 02 (posisi, normal, UV, kedalaman, visibilitas) sebagai masukan utama Buku 05.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data yang sudah siap dari Buku 02: fragmen terlihat lolos z-buffer dengan atribut terinterpolasi korektif.</li>
    <li>Hal yang baru akan dimulai di Buku 05: persamaan reflektansi (BRDF), pencahayaan langsung/tak langsung, PBR, shadow mapping, dan ray tracing.</li>
    <li>Ringkasan batas disiplin antar buku dalam kelompok Grafika Komputer dan Rendering.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontrak Buku 02 $\to$ Buku 05: `(p_world, n_world, uv, z_view, triangleID) \mapsto L_o(\omega_o)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh normal sudah dinormalisasi ulang di fragment shader karena interpolasi linier memendekkan panjang vektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua normal satuan $\mathbf{n}_0=(1,0,0)$ dan $\mathbf{n}_1=(0,1,0)$ saat diinterpolasi di tengah ($0{,}5,0{,}5$) menghasilkan vektor $(0{,}5,0{,}5,0)$ dengan panjang $\sqrt{0{,}5}\approx 0{,}7071$ (bukan $1{,}0$) sehingga wajib dinormalisasi ulang sebelum masuk rumus pencahayaan Buku 05.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 02 secara tegas pada batas geometri/pipeline; seluruh materi shading, cahaya, dan tekstur lanjut dilanjutkan di Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan resmi dari <strong>Grafika Komputer dan Rendering — Buku 02</strong> menuju <strong>Buku 05 (Rendering & Shading)</strong> dan cabang <strong>Buku 01 (Grafika 2D)</strong>. Sumber: <em>Marschner & Shirley (2021), Bab 10 & 13</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan normalisasi ulang normal hasil interpolasi sehingga permukaan melengkung tampak gelap pada bagian tengah.</p>

  </details>

</details>
