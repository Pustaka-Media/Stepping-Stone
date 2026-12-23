<h1>Pengantar Dinamika Multibody dan Simulasi Mekanisme</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN &nbsp;|&nbsp; <strong>Cabang:</strong> Konstruksi dan Perancangan Mekanikal &nbsp;|&nbsp; <strong>Rumpun:</strong> Kinematika dan Dinamika Mesin &nbsp;|&nbsp; <strong>Nomor Buku:</strong> 58</p>

<p><strong>Batas Cakupan:</strong> Konsep sistem multibody (rigid body dynamics); perumusan persamaan gerak multi-benda (Newton–Euler dan pengantar Lagrange); pengantar simulasi kinematik dan dinamik mekanisme berbasis perangkat lunak; kontak dan gesekan sederhana; mekanisme angkut material; validasi sederhana hasil simulasi terhadap perhitungan manual; deteksi kendala berlebih; ekspor beban sekilas; penalaan langkah waktu benturan; dokumentasi asumsi model; batas benda kaku; serta studi penutup mekanisme pintu berpegas. TIDAK membahas metodologi simulasi multibody mendalam (seperti koordinat rekursif/Kane penuh atau solver DAE indeks-3 tingkat lanjut), optimasi mekanisme berbasis simulasi (di luar cakupan seri ini), dan tidak membahas integrasi maupun prosedur meshing/analisis tegangan FEA penuh (milik Buku 23 Konstruksi dan Perancangan Mekanikal). Penurunan poligon gaya analitis klasik tetap menjadi domain Buku 56.</p>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S1]</strong> Shabana, A. A. (2020). <em>Dynamics of Multibody Systems</em> (ed. 5). Cambridge University Press. ISBN 978-1-108-48564-7.</li>
<li><strong>[S2]</strong> Nikravesh, P. E. (1988). <em>Computer-Aided Analysis of Mechanical Systems</em>. Prentice Hall. ISBN 978-0-13-164220-1.</li>
<li><strong>[S3]</strong> Haug, E. J. (1989). <em>Computer Aided Kinematics and Dynamics of Mechanical Systems, Vol. I: Basic Methods</em>. Allyn and Bacon. ISBN 978-0-205-11669-0.</li>
<li><strong>[S4]</strong> Norton, R. L. (2020). <em>Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines</em> (ed. 6). McGraw-Hill Education. ISBN 978-1-260-11331-0.</li>
<li><strong>[S5]</strong> Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2017). <em>Theory of Machines and Mechanisms</em> (ed. 5). Oxford University Press. ISBN 978-0-19-026448-2.</li>
<li><strong>[S6]</strong> Greenwood, D. T. (1988). <em>Principles of Dynamics</em> (ed. 2). Prentice Hall. ISBN 978-0-13-709981-8.</li>
</ol>

<h2>Daftar Bab Buku 58</h2>

<details>
<summary><h2>Bab 1: Konsep Sistem Multibody Benda Kaku dan Sendi Antar Benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan arsitektur dasar sistem multibody benda kaku, pemisahan antara benda dasar (ground) dan benda bergerak, serta klasifikasi sendi kinematik sebagai fondasi seluruh pemodelan mekanisme pada buku ini [S1][S2].</p>
  <details>
  <summary><h3>A. Definisi Sistem Multibody dan Asumsi Benda Kaku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Definisi Sistem Multibody dan Asumsi Benda Kaku&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan sistem multibody secara operasional dan menilai kapan asumsi benda kaku sah dipakai dalam rekayasa mesin.</p>
  <h4>Poin bahasan</h4><p>Pengertian sistem multibody (multi-body system); sifat jarak antar-titik konstan pada benda kaku; perbedaan mekanisme terhubung versus partikel bebas; peranan kerangka referensi inersia (ground) dan badan bergerak; contoh mekanisme industri (engkol-peluncur, lengan angkut, gerbang otomatis) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Benda kaku $B_i$ didefinisikan oleh pasangan titik $P, Q \in B_i$ yang memenuhi $\|\mathbf{r}_P - \mathbf{r}_Q\| = c_{PQ}$ (konstan); $n_b$ menyatakan jumlah benda termasuk ground $B_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi kelayakan benda kaku: (1) hitung kekakuan lentur atau aksial elemen; (2) estimasi deformasi elastis statik $\delta = FL/(EA)$ atau defleksi balok; (3) bandingkan $\delta / L$; jika $\delta / L \lt 10^{-3}$ untuk lintasan kinematik maka asumsi benda kaku memadai sebagai model awal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang baja ($E = 200\text{ GPa}$, $L = 0{,}60\text{ m}$, $A = 4{,}0 \times 10^{-4}\text{ m}^2$) menerima gaya aksial $F = 2000\text{ N}$. Regangan $\delta / L = F/(EA) = 2000 / (8{,}0 \times 10^7) = 2{,}5 \times 10^{-5} \ll 10^{-3}$, sehingga sah dimodelkan kaku. Latihan: Tentukan rasio $\delta / L$ untuk batang aluminium ($E = 70\text{ GPa}$) dengan beban dan penampang yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas benda kaku tiga dimensi dan planar; deformasi elastis terdistribusi dan analisis tegangan dibahas pada FEA (Buku 23) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi Bab 1B (taksonomi sendi) dan Bab 2 (koordinat umum).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua komponen baja otomatis kaku pada frekuensi tinggi atau beban kejut tanpa memeriksa rasio deformasi $\delta/L$.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Sendi Kinematik Rendah dan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Klasifikasi Sendi Kinematik Rendah dan Tinggi&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan pasangan kinematik bawah (lower pair) dan atas (higher pair) beserta derajat kebebasan yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kontak permukaan (lower pair) dan kontak titik/garis (higher pair); sendi putar (revolute, R), geser (prismatic, P), ulir (helical, H), silinder (C), bola (S), dan planar (E); roda gigi dan nok sebagai pasangan tinggi [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Sendi $J_k$ menghilangkan $c_k$ derajat kebebasan relatif antar dua benda yang terhubung; untuk gerak planar tiap benda bebas memiliki $3$ DoF, sedangkan ruang 3D memiliki $6$ DoF [S2][S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi sendi: (1) tentukan dimensi ruang kerja ($2$D atau $3$D); (2) petakan translasi dan rotasi relatif yang diizinkan; (3) catat jumlah kendala $c_k = d_{\text{ruang}} - f_k$ (di mana $f_k$ adalah DoF relatif sendi) [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gerak planar ($d_{\text{ruang}} = 3$), sendi revolute (R) mengizinkan $f_R = 1$ rotasi dan memasang $c_R = 2$ kendala; pada ruang 3D ($d_{\text{ruang}} = 6$), sendi revolute memasang $c_R = 5$ kendala. Latihan: Tentukan $f_k$ dan $c_k$ untuk sendi bola (S) dan sendi silinder (C) dalam 3D.</p>
  <h4>Batas Cakupan</h4><p>Membahas sendi ideal tanpa kelonggaran (clearance) dan tanpa gesekan; efek gesekan sederhana ditunda ke Bab 7.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi perhitungan mobilitas Grubler-Kutzbach pada subbab 1C dan persamaan kendala Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan nilai $c_k$ untuk sendi revolute planar ($2$) dan sendi revolute spasial ($5$).</p>
  </details>
  <details>
  <summary><h3>C. Graf Topologi Mekanisme dan Derajat Kebebasan (Grubler-Kutzbach)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Graf Topologi Mekanisme dan Derajat Kebebasan (Grubler-Kutzbach)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun graf topologi (benda sebagai simpul, sendi sebagai sisi) dan menghitung mobilitas mekanisme dengan rumus Grubler-Kutzbach.</p>
  <h4>Poin bahasan</h4><p>Representasi graf struktur terbuka (serial) dan tertutup (closed loop); rumus Grubler planar dan spasial; interpretasi $M \gt 0$, $M = 0$ (struktur), dan $M \lt 0$ (statis tak tentu) [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Mobilitas planar: $M = 3(n - 1) - 2j_1 - j_2$, dengan $n$ jumlah benda (termasuk ground), $j_1$ jumlah pasangan rendah $1$-DoF, dan $j_2$ jumlah pasangan tinggi $2$-DoF [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) gambar graf koneksi benda-sendi; (2) pastikan setiap sendi majemuk (yang menghubungkan $p$ benda) dihitung sebagai $p - 1$ sendi biner; (3) substitusikan ke persamaan Grubler dan verifikasi terhadap gerak fisik yang diharapkan [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mekanisme empat batang (four-bar linkage) memiliki $n = 4$, $j_1 = 4$, $j_2 = 0$, sehingga $M = 3(4 - 1) - 2(4) = 9 - 8 = 1$ DoF. Engkol-peluncur (3 sendi R, 1 sendi P) juga menghasilkan $M = 3(3) - 2(4) = 1$. Latihan: Hitung mobilitas mekanisme lima batang dengan lima sendi R.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengecualian geometri khusus (overconstrained linkages seperti Bennett) secara mendalam; cukup ditandai sebagai anomali rumus Grubler (dibahas pula pada Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemetaan struktur mekanisme (Bab 1B) dengan pemilihan jumlah koordinat independen (Bab 2C).</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu sendi majemuk yang menyatukan tiga batang sebagai satu sendi tunggal sehingga nilai $M$ keliru.</p>
  </details>
  <details>
  <summary><h3>D. Kerangka Referensi Global, Lokal, dan Transformasi Rotasi Planar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kerangka Referensi Global, Lokal, dan Transformasi Rotasi Planar&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan posisi titik pada benda kaku menggunakan koordinat lokal yang ditransformasikan ke kerangka referensi global.</p>
  <h4>Poin bahasan</h4><p>Kerangka inersia global $(X, Y)$ dan kerangka lokal $(x_i', y_i')$ yang menempel di pusat massa $G_i$; vektor posisi origin lokal $\mathbf{r}_i$; matriks rotasi ortogonal planar $\mathbf{A}(\theta_i)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik $P$ dengan koordinat lokal $\mathbf{u}_P' = [u_x', u_y']^T$: $\mathbf{r}_P = \mathbf{r}_i + \mathbf{A}(\theta_i)\mathbf{u}_P'$, dengan $\mathbf{A}(\theta_i) = \begin{bmatrix} \cos\theta_i & -\sin\theta_i \\ \sin\theta_i & \cos\theta_i \end{bmatrix}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah transformasi: (1) pastikan sudut $\theta_i$ diukur berlawanan arah jarum jam dari sumbu $+X$ global; (2) kalikan $\mathbf{A}(\theta_i)\mathbf{u}_P'$; (3) jumlahkan dengan posisi origin $\mathbf{r}_i$; (4) periksa ortogonalitas $\mathbf{A}^T\mathbf{A} = \mathbf{I}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\mathbf{r}_i = [1{,}0,\; 0{,}5]^T\text{ m}$, $\theta_i = 30^\circ$, dan $\mathbf{u}_P' = [0{,}4,\; 0{,}2]^T\text{ m}$, maka $\mathbf{A}(30^\circ)\mathbf{u}_P' = [0.2464,\; 0.3732]^T\text{ m}$, sehingga $\mathbf{r}_P = [1.2464,\; 0.8732]^T\text{ m}$. Latihan: Hitung ulang untuk $\theta_i = -45^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada transformasi planar $2$D; parameter Euler (quaternion) untuk rotasi 3D hanya dirujuk sebagai konsep lanjutan [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi alat aljabar utama bagi penurunan persamaan kendala (Bab 2) dan kinematika perangkat lunak (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sudut dalam derajat langsung ke fungsi trigonometri perangkat lunak yang menuntut radian.</p>
  </details>
  <details>
  <summary><h3>E. Peta Pemodelan Multibody: Dari Sketsa Fisik ke Model Numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Peta Pemodelan Multibody: Dari Sketsa Fisik ke Model Numerik&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun alur pemodelan awal yang menerjemahkan sistem mekanik nyata menjadi model multibody terdokumentasi.</p>
  <h4>Poin bahasan</h4><p>Tahap abstraksi fisik (geometri, massa, inersia, sendi, gaya luar); identifikasi masukan penggerak (driver) versus gaya bebas; peran skema benda bebas (FBD) sebelum menyusun persamaan atau membuka perangkat lunak simulasi [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor keadaan model awal: $\mathcal{M} = (\mathcal{B}, \mathcal{J}, \mathbf{m}, \mathbf{I}, \mathbf{F}_{\text{ext}})$, masing-masing himpunan benda, sendi, massa, inersia, dan beban luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemodelan 5 langkah: (1) tetapkan tujuan analisis (posisi, gaya sendi, atau waktu siklus); (2) sketsa topologi benda dan sendi; (3) verifikasi $M$ dengan Grubler; (4) kumpulkan data geometri, massa, dan inersia SI; (5) tandai asumsi penyederhanaan (tanpa kelonggaran, tanpa lenturan) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk lengan angkut pintu gudang ($n = 4$, 4 sendi R, $M = 1$), penggerak tunggal berupa sudut engkol $\theta_2(t)$ sudah cukup untuk analisis kinematik. Latihan: Susun tabel inventaris benda dan sendi untuk mekanisme dongkrak gunting sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antarmuka spesifik satu merek perangkat lunak CAD/MBD; fokus pada prinsip model yang portabel lintas alat.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 sekaligus menjembatani pembaca menuju koordinat umum pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Langsung membangun model di perangkat lunak tanpa terlebih dahulu menetapkan apakah analisis memerlukan input gerak (kinematik) atau input gaya (dinamik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Koordinat Umum dan Kendala Sendi dalam Perumusan Gerak Multi Benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan vektor koordinat umum (generalized coordinates) serta persamaan kendala aljabar holonomik dan non-holonomik yang membatasi gerak sistem multibody planar [S1][S2].</p>
  <details>
  <summary><h3>A. Vektor Koordinat Umum Planar dan Koordinat Independen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Vektor Koordinat Umum Planar dan Koordinat Independen&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun vektor koordinat umum $\mathbf{q}$ untuk mekanisme planar dan membedakan koordinat absolut (Cartesian) dari koordinat relatif (sendi).</p>
  <h4>Poin bahasan</h4><p>Koordinat absolut $\mathbf{q}_i = [x_i, y_i, \theta_i]^T$ per benda; perbandingan ringkas terhadap koordinat relatif/minimal; kelebihan koordinat absolut dalam penyusunan otomatis oleh perangkat lunak simulasi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n_b$ benda bergerak planar dalam koordinat absolut, ukuran vektor adalah $\mathbf{q} \in \mathbb{R}^{3n_b}$; jika terdapat $m$ kendala independen, jumlah DoF bebas adalah $n_f = 3n_b - m$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) nomori benda bergerak $1, 2, \dots, n_b$ (ground indeks $0$); (2) tetapkan pusat massa $G_i$ sebagai origin lokal; (3) susun $\mathbf{q} = [\mathbf{q}_1^T, \mathbf{q}_2^T, \dots, \mathbf{q}_{n_b}^T]^T$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engkol-peluncur memiliki 3 benda bergerak (engkol, batang hubung, peluncur), sehingga $\mathbf{q} \in \mathbb{R}^9$. Karena ada $m = 8$ kendala sendi, DoF tersisa $n_f = 9 - 8 = 1$. Latihan: Tentukan dimensi $\mathbf{q}$ dan $m$ untuk mekanisme empat batang planar.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan koordinat absolut planar dan pengantar koordinat minimal; koordinat spasial 3D ber-quaternion berada di luar cakupan [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemodelan topologi Bab 1C dan menyiapkan vektor bagi persamaan kendala Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ukuran vektor $\mathbf{q}$ selalu sama dengan jumlah derajat kebebasan $M$.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Kendala Aljabar untuk Sendi Revolute dan Prismatic</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Persamaan Kendala Aljabar untuk Sendi Revolute dan Prismatic&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan kendala vektor $\mathbf{\Phi}(\mathbf{q}) = \mathbf{0}$ untuk sendi putar (R) dan sendi geser (P) dalam koordinat absolut.</p>
  <h4>Poin bahasan</h4><p>Kondisi titik berimpit pada sendi revolute; kondisi paralelitas dan kolinearitas sumbu pada sendi prismatic; kendala penggerak (driving constraint) untuk analisis kinematik [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sendi revolute antara benda $i$ dan $j$: $\mathbf{\Phi}^R = \mathbf{r}_i + \mathbf{A}_i\mathbf{u}_P'^i - (\mathbf{r}_j + \mathbf{A}_j\mathbf{u}_P'^j) = \mathbf{0}$ ($2$ persamaan skalar). Sendi prismatic menambahkan kendala ortogonalitas $\mathbf{v}_i^T \mathbf{d}_{ij} = 0$ dan rotasi konstan $\theta_i - \theta_j - c = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perakitan kendala: (1) definisikan titik lokal sendi $\mathbf{u}_P'^i, \mathbf{u}_P'^j$; (2) tulis ekspresi global kedua titik; (3) kurangkan menjadi nol; (4) verifikasi jumlah persamaan skalar sama dengan total $c_k$ sendi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engkol terhubung ke ground di $(0,0)$ dengan ujung lokal $[-r/2, 0]^T$ menghasilkan $x_2 - (r/2)\cos\theta_2 = 0$ dan $y_2 - (r/2)\sin\theta_2 = 0$. Latihan: Tulis dua persamaan kendala sendi revolute yang menghubungkan ujung engkol dengan pangkal batang hubung.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kendala geometris ideal (tanpa kelonggaran atau deformasi pegas pada sendi).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung bagi perhitungan matriks Jacobian pada subbab 2C dan 2D.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda negatif pada perkalian $\mathbf{A}_j\mathbf{u}_P'^j$ ketika memindahkan suku antar ruas.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Jacobian Kendala, Kecepatan, dan Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Matriks Jacobian Kendala, Kecepatan, dan Percepatan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung matriks Jacobian $\mathbf{\Phi}_{\mathbf{q}}$ serta menurunkan persamaan kecepatan dan percepatan sistem terkendala.</p>
  <h4>Poin bahasan</h4><p>Turunan waktu pertama dan kedua dari $\mathbf{\Phi}(\mathbf{q}, t) = \mathbf{0}$; arti fisis suku sebelah kanan percepatan $\mathbf{\gamma}$ (suku sentripetal dan Coriolis) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kecepatan: $\mathbf{\Phi}_{\mathbf{q}}\dot{\mathbf{q}} = -\mathbf{\Phi}_t = \mathbf{\nu}$. Persamaan percepatan: $\mathbf{\Phi}_{\mathbf{q}}\ddot{\mathbf{q}} = -(\mathbf{\Phi}_{\mathbf{q}}\dot{\mathbf{q}})_{\mathbf{q}}\dot{\mathbf{q}} - 2\mathbf{\Phi}_{\mathbf{q}t}\dot{\mathbf{q}} - \mathbf{\Phi}_{tt} = \mathbf{\gamma}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah derivasi: (1) diferensiasikan tiap baris $\mathbf{\Phi}$ terhadap $\mathbf{q}$ untuk membentuk matriks Jacobian berukuran $m \times 3n_b$; (2) hitung $\mathbf{\nu} = -\mathbf{\Phi}_t$; (3) turunkan kembali terhadap waktu untuk memperoleh vektor $\mathbf{\gamma}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kendala ground-engkol $\Phi_1 = x_2 - (r/2)\cos\theta_2 = 0$, turunan terhadap $\theta_2$ adalah $+(r/2)\sin\theta_2$; turunan waktu kedua menghasilkan suku sentripetal $-(r/2)\dot{\theta}_2^2\cos\theta_2$ di sisi kanan $\gamma_1$. Latihan: Hitung baris Jacobian dan $\gamma_2$ untuk $\Phi_2 = y_2 - (r/2)\sin\theta_2 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi matriks jarang (sparse matrix factorization) untuk sistem ratusan benda [S3].</p>
  <h4>Keterkaitan</h4><p>Prasyarat utama bagi penyelesaian posisi-kecepatan-percepatan numerik Bab 5 dan pengali Lagrange Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku sentripetal $\dot{\theta}_i^2$ dalam vektor $\mathbf{\gamma}$ sehingga percepatan linear tidak konsisten dengan rotasi.</p>
  </details>
  <details>
  <summary><h3>D. Kendala Holonomik vs Non-Holonomik dan Kendala Skleronomik vs Reonomik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kendala Holonomik vs Non-Holonomik dan Kendala Skleronomik vs Reonomik&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kategori kendala untuk memilih metode formulasi persamaan gerak yang tepat.</p>
  <h4>Poin bahasan</h4><p>Kendala holonomik (dapat diintegrasikan ke posisi) vs non-holonomik (hanya dalam kecepatan, mis. roda menggelinding tanpa selip dalam 3D); skleronomik (tak bergantung waktu eksplisit) vs reonomik (bergantung $t$, mis. penggerak motor $\theta_2(t) = \omega t$) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Holonomik: $\mathbf{\Phi}(\mathbf{q}, t) = \mathbf{0}$; non-holonomik linier: $\mathbf{B}(\mathbf{q})\dot{\mathbf{q}} + \mathbf{b}(\mathbf{q}, t) = \mathbf{0}$ yang tak dapat diintegrasikan ke bentuk posisi [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji klasifikasi: (1) periksa apakah variabel waktu $t$ muncul eksplisit (reonomik vs skleronomik); (2) periksa apakah persamaan kecepatan dapat diintegrasikan tepat (uji Frobenius/integrabilitas sederhana) [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engkol dengan putaran konstan $\theta_2 - \omega t = 0$ adalah holonomik-reonomik. Roda cakram yang menggelinding tanpa selip di bidang datar memiliki kendala kecepatan $\dot{x} - R\dot{\theta}\cos\psi = 0$ yang bersifat non-holonomik. Latihan: Klasifikasikan kendala pendulum sederhana dengan panjang tali konstan.</p>
  <h4>Batas Cakupan</h4><p>Sistem non-holonomik hanya dikenalkan secara konseptual; perancangan kontroler non-holonomik di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan syarat validitas formulasi Lagrange standar pada Bab 4 dan metode pengali Lagrange pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan semua kendala kecepatan sebagai kendala holonomik dengan mengintegrasikannya secara paksa.</p>
  </details>
  <details>
  <summary><h3>E. Pendeteksian Awal Kendala Redundan dan Singularitas Geometris</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pendeteksian Awal Kendala Redundan dan Singularitas Geometris&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali gejala kendala redundan dan posisi singularitas (dead center) melalui peringkat (rank) matriks Jacobian.</p>
  <h4>Poin bahasan</h4><p>Peringkat matriks $\operatorname{rank}(\mathbf{\Phi}_{\mathbf{q}})$; perbedaan kendala redundan (baris bergantung linier sepanjang gerak) versus singularitas konfigurasi (hilang peringkat pada sudut tertentu); contoh titik mati (toggle position) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem $m$ persamaan kendala, syarat kendala independen adalah $\operatorname{rank}(\mathbf{\Phi}_{\mathbf{q}}) = m$; apabila $\operatorname{rank}(\mathbf{\Phi}_{\mathbf{q}}) \lt m$, matriks $\mathbf{\Phi}_{\mathbf{q}}\mathbf{\Phi}_{\mathbf{q}}^T$ menjadi singular [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnostik: (1) bentuk $\mathbf{\Phi}_{\mathbf{q}}$ pada konfigurasi target; (2) periksa determinan atau nilai singular terkecil ($\sigma_{\min}$); (3) jika $\sigma_{\min} \approx 0$, identifikasi baris kendala yang saling sejajar atau titik mati mekanisme [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada engkol-peluncur saat sudut engkol $\theta_2 = 0^\circ$ dan $\theta_2 = 180^\circ$, batang hubung dan engkol segaris; meskipun penggerak sudut masih mengontrol posisi, kendala translasi sejajar mengalami perubahan rasio kecepatan maksimum. Latihan: Identifikasi konfigurasi toggle pada mekanisme empat batang saat dua batang segaris.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik mendalam tentang mekanisme terkunci akibat kesalahan pemodelan dibahas khusus pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aljabar kendala Bab 2 dengan pemecahan numerik Newton-Raphson pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai determinan kecil dengan mempercayai angka gaya tak wajar hasil inversi matriks mendekati singular.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Gerak Newton-Euler untuk Sistem Multi Benda Terkendala</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun persamaan gerak Newton-Euler untuk setiap benda kaku planar dan merakitnya ke dalam sistem persamaan diferensial-aljabar (DAE) dengan pengali Lagrange [S1][S2].</p>
  <details>
  <summary><h3>A. Hukum Newton-Euler untuk Satu Benda Kaku Planar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Hukum Newton-Euler untuk Satu Benda Kaku Planar&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis tiga persamaan dinamika Newton-Euler planar pada pusat massa $G_i$ setiap benda kaku.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya translasi $\sum \mathbf{F} = m\mathbf{a}_G$; keseimbangan momen rotasi $\sum M_G = I_G \ddot{\theta}$; arti fisis gaya inersia dan kopel inersia (D'Alembert) [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk benda $i$: $m_i \ddot{x}_i = F_{ix}$, $m_i \ddot{y}_i = F_{iy}$, dan $I_{Gi} \ddot{\theta}_i = \tau_{Gi}$, dengan satuan SI $m_i$ ($\text{kg}$), $I_{Gi}$ ($\text{kg}\cdot\text{m}^2$), gaya ($\text{N}$), dan torsi ($\text{N}\cdot\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur FBD: (1) isolasi benda $i$; (2) gambar gaya berat $m_i g$ di $G_i$, gaya eksternal, dan gaya reaksi sendi; (3) jumlahkan komponen $X$, $Y$, dan momen terhadap $G_i$; (4) samakan dengan $m_i\ddot{x}_i$, $m_i\ddot{y}_i$, dan $I_{Gi}\ddot{\theta}_i$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang berputar dengan massa $m = 4{,}0\text{ kg}$ dalam kondisi setimbang statis ($\ddot{x} = \ddot{y} = 0$) menopang beban vertikal luar $200\text{ N}$. Gaya reaksi vertikal total yang harus ditanggung sendi adalah $R_y = 200 + 4{,}0(9{,}81) = 239.24\text{ N}$. Latihan: Hitung reaksi jika batang mengalami percepatan ke atas $\ddot{y} = 2{,}5\text{ m/s}^2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup gerak planar; persamaan Euler tiga dimensi dengan suku giroskopik $\boldsymbol{\omega} \times (\mathbf{I}\boldsymbol{\omega})$ tidak diturunkan penuh di sini [S1][S6].</p>
  <h4>Keterkaitan</h4><p>Menjadi blok bangunan matriks massa $\mathbf{M}$ pada subbab 3B dan perbandingan D'Alembert pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan persamaan momen terhadap titik sembarang $P \neq G_i$ tanpa menambahkan suku $m_i(\mathbf{r}_G - \mathbf{r}_P) \times \mathbf{a}_P$.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Massa dan Momen Inersia Massa (Teorema Sumbu Sejajar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Matriks Massa dan Momen Inersia Massa (Teorema Sumbu Sejajar)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung momen inersia massa komponen standar dan menggesernya dengan teorema sumbu sejajar sebelum merakit matriks massa sistem $\mathbf{M}$.</p>
  <h4>Poin bahasan</h4><p>Momen inersia batang ramping, pelat persegi, dan silinder pejal; teorema sumbu sejajar (Steiner); bentuk diagonal matriks massa planar $\mathbf{M} = \operatorname{diag}(m_1, m_1, I_{G1}, \dots)$ [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema sumbu sejajar: $I_O = I_G + m d^2$, dengan $d$ jarak tegak lurus antara sumbu pusat massa $G$ dan sumbu sejajar $O$. Untuk batang seragam panjang $L$: $I_G = \frac{1}{12}mL^2$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) bagi benda kompleks menjadi segmen geometris dasar; (2) hitung $m_k$ dan $I_{Gk}$ tiap segmen dalam satuan SI; (3) geser ke pusat massa gabungan $G_i$ menggunakan $I_G + md^2$; (4) susun ke diagonal matriks $\mathbf{M}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang ramping seragam ($m = 1{,}5\text{ kg}$, $L = 0{,}60\text{ m}$) memiliki $I_G = \frac{1}{12}(1{,}5)(0{,}60)^2 = 0.0450\text{ kg}\cdot\text{m}^2$. Terhadap ujungnya ($d = 0{,}30\text{ m}$): $I_O = 0.0450 + 1{,}5(0{,}09) = 0.1800\text{ kg}\cdot\text{m}^2$. Latihan: Tentukan $I_O$ jika poros berada $0{,}15\text{ m}$ dari pusat massa.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan massa terdistribusi homogen; penentuan inersia dari model CAD 3D dibahas pada Bab 6B.</p>
  <h4>Keterkaitan</h4><p>Menyediakan matriks $\mathbf{M}$ untuk formulasi DAE Bab 3C dan energi kinetik Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa dalam gram atau panjang dalam milimeter saat mengisi matriks inersia sehingga hasil torsi meleset faktor $10^3$–$10^9$.</p>
  </details>
  <details>
  <summary><h3>C. Pengali Lagrange dan Bentuk Persamaan Diferensial-Aljabar (DAE)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengali Lagrange dan Bentuk Persamaan Diferensial-Aljabar (DAE)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun sistem persamaan gerak Newton-Euler terkendala dalam bentuk DAE indeks-3 dan indeks-1.</p>
  <h4>Poin bahasan</h4><p>Arti fisis gaya kendala $\mathbf{Q}_c = -\mathbf{\Phi}_{\mathbf{q}}^T \boldsymbol{\lambda}$; perakitan matriks saddle-point (augmented matrix); perbedaan sistem indeks-3 (posisi) versus indeks-1 (percepatan) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem gerak terkendala: $\mathbf{M}\ddot{\mathbf{q}} + \mathbf{\Phi}_{\mathbf{q}}^T \boldsymbol{\lambda} = \mathbf{Q}_a$, dengan bentuk matriks blok $\begin{bmatrix} \mathbf{M} & \mathbf{\Phi}_{\mathbf{q}}^T \\ \mathbf{\Phi}_{\mathbf{q}} & \mathbf{0} \end{bmatrix} \begin{bmatrix} \ddot{\mathbf{q}} \\ \boldsymbol{\lambda} \end{bmatrix} = \begin{bmatrix} \mathbf{Q}_a \\ \mathbf{\gamma} \end{bmatrix}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perakitan: (1) susun matriks diagonal $\mathbf{M}$; (2) masukkan Jacobian $\mathbf{\Phi}_{\mathbf{q}}$ dan transposenya; (3) kumpulkan gaya luar terapan $\mathbf{Q}_a$ (gravitasi, pegas, torsi motor); (4) tempatkan vektor $\mathbf{\gamma}$ dari Bab 2C di blok bawah; (5) pecahkan secara linier untuk $\ddot{\mathbf{q}}$ dan $\boldsymbol{\lambda}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk satu partikel bebas bermassa $m$ yang dikendala pada sumbu $Y$ ($\Phi = y = 0$), $\mathbf{\Phi}_{\mathbf{q}} = [0, 1]$, sehingga persamaan baris kedua adalah $m\ddot{y} + \lambda = -mg$. Dengan $\ddot{y} = 0$, diperoleh $\lambda = -mg$, gaya normal tepat sebesar berat partikel. Latihan: Tulis matriks blok lengkap untuk batang tunggal yang dipasak pada ujungnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik integrasi DAE indeks-3 implisit tingkat lanjut (seperti HHT-$\alpha$ atau BDF penuh) [S1][S3].</p>
  <h4>Keterkaitan</h4><p>Menjadi inti matematis di balik solver dinamik pada perangkat lunak simulasi (Bab 6) dan validasi manual (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan tanda gaya reaksi sendi karena lupa apakah persamaan memakai $+\mathbf{\Phi}_{\mathbf{q}}^T\boldsymbol{\lambda}$ atau $-\mathbf{\Phi}_{\mathbf{q}}^T\boldsymbol{\lambda}$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Gaya Reaksi Sendi Fisik dari Pengali Lagrange</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung Gaya Reaksi Sendi Fisik dari Pengali Lagrange&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi nilai numerik pengali Lagrange $\boldsymbol{\lambda}$ menjadi gaya reaksi sendi aktual dalam komponen global maupun lokal.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\mathbf{F}_{\text{sendi}}^{(i)} = -\mathbf{\Phi}_{\mathbf{q}_i}^{k,T} \boldsymbol{\lambda}_k$; pemeriksaan keseimbangan aksi-reaksi antar dua benda yang terhubung; verifikasi satuan $\lambda_k$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kendala revolute berupa $\Phi_x = x_P^i - x_P^j = 0$ dan $\Phi_y = y_P^i - y_P^j = 0$, maka komponen gaya reaksi pada benda $i$ adalah $R_x^{(i)} = -\lambda_x$ dan $R_y^{(i)} = -\lambda_y$, sedangkan pada benda $j$ bernilai $+\lambda_x, +\lambda_y$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur interpretasi: (1) identifikasi blok $\boldsymbol{\lambda}_k$ milik sendi $k$; (2) evaluasi $-\mathbf{\Phi}_{\mathbf{q}_i}^{k,T}\boldsymbol{\lambda}_k$ untuk memperoleh $(R_x, R_y, M_R)$; (3) transformasikan ke kerangka lokal benda jika ingin mengekspor beban aksial/geser (Bab 14) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila kendala revolute menghasilkan $\lambda_x = 120\text{ N}$ dan $\lambda_y = -45\text{ N}$, maka gaya reaksi yang dirasakan benda $i$ adalah $\mathbf{R}^{(i)} = [-120,\; 45]^T\text{ N}$, dengan resultan $\|\mathbf{R}\| = \sqrt{120^2 + 45^2} = 128{,}16\text{ N}$. Latihan: Tentukan komponen gaya reaksi pada benda $j$ dan buktikan hukum ketiga Newton terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Gaya reaksi dihitung sebagai beban terkonsentrasi pada pusat sendi ideal; distribusi tekanan kontak bantalan dibahas pada Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung saat memvalidasi keluaran perangkat lunak (Bab 9) dan mengekspor beban untuk analisis kekuatan (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh elemen $\boldsymbol{\lambda}$ otomatis bersatuan Newton, padahal pengali kendala sudut bersatuan $\text{N}\cdot\text{m}$.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Numerik dan Pengantar Stabilisasi Baumgarte</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Stabilitas Numerik dan Pengantar Stabilisasi Baumgarte&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan penyebab penyimpangan (drift) kendala posisi selama integrasi numerik dan cara memperbaikinya dengan stabilisasi Baumgarte.</p>
  <h4>Poin bahasan</h4><p>Akar masalah drift: integrasi hanya memaksa $\mathbf{\Phi}_{\mathbf{q}}\ddot{\mathbf{q}} = \mathbf{\gamma}$ sehingga kesalahan numerik terakumulasi pada $\mathbf{\Phi}$ dan $\dot{\mathbf{\Phi}}$; modifikasi Baumgarte $\ddot{\mathbf{\Phi}} + 2\alpha\dot{\mathbf{\Phi}} + \beta^2\mathbf{\Phi} = \mathbf{0}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan percepatan termodifikasi: $\mathbf{\Phi}_{\mathbf{q}}\ddot{\mathbf{q}} = \mathbf{\gamma} - 2\alpha\dot{\mathbf{\Phi}} - \beta^2\mathbf{\Phi}$, dengan $\alpha, \beta \gt 0$ parameter redaman dan kekakuan koreksi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) pantau norma pelanggaran kendala $\|\mathbf{\Phi}\|$ terhadap waktu; (2) aktifkan koreksi Baumgarte dengan pemilihan teredam kritis $\alpha = \beta$ (misalnya $5$–$50\text{ s}^{-1}$ tergantung langkah waktu $\Delta t$); (3) periksa agar produk $\alpha \Delta t$ tetap kecil agar tidak memicu kekakuan numerik [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\alpha = \beta = 20\text{ s}^{-1}$ dan langkah integrasi $\Delta t = 0{,}005\text{ s}$, maka $\alpha\Delta t = 0.10$ (aman untuk koreksi posisi). Latihan: Jelaskan gejala yang muncul pada grafik energi total bila nilai $\alpha = \beta$ dipilih terlalu besar.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konsep dasar stabilisasi Baumgarte; metode proyeksi koordinat (coordinate partitioning) dan integrasi geometris hanya disebut sebagai alternatif [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penting saat menala langkah waktu dan toleransi solver pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih konstanta Baumgarte yang sangat besar ($\alpha \gt 10^3$) tanpa memperkecil $\Delta t$ sehingga simulasi menjadi kaku dan tidak stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengantar Perumusan Lagrange untuk Mekanisme Satu Derajat Kebebasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pendekatan energi Euler-Lagrange sebagai alternatif elegan untuk menurunkan persamaan gerak mekanisme satu derajat kebebasan tanpa memunculkan gaya reaksi sendi internal [S1][S6].</p>
  <details>
  <summary><h3>A. Energi Kinetik, Energi Potensial, dan Fungsi Lagrangian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Energi Kinetik, Energi Potensial, dan Fungsi Lagrangian&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun fungsi Lagrangian $L = T - V$ untuk mekanisme satu derajat kebebasan yang terdiri dari benda kaku translasi dan rotasi.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik translasi pusat massa dan rotasi benda kaku; energi potensial gravitasi dan pegas linier/torsi; definisi Lagrangian $L(q, \dot{q})$ [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk benda kaku planar: $T_i = \frac{1}{2}m_i v_{Gi}^2 + \frac{1}{2}I_{Gi}\dot{\theta}_i^2$; $V_i = m_i g y_{Gi} + \frac{1}{2}k(\Delta s)^2$; dan $L = \sum T_i - \sum V_i$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) pilih satu koordinat bebas $q$ (misalnya sudut engkol $\theta$); (2) nyatakan posisi $y_{Gi}(q)$ dan kecepatan $v_{Gi}(q, \dot{q})$ tiap benda dalam $q$ dan $\dot{q}$; (3) susun $T$, $V$, lalu $L = T - V$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pendulum kaku sederhana ($m = 2.0\text{ kg}$, $L = 0.5\text{ m}$, $I_O = 0.50\text{ kg}\cdot\text{m}^2$) pada $\theta = 30^\circ$ dan $\dot{\theta} = 2.0\text{ rad/s}$ memiliki $T = 1.000\text{ J}$ dan $V = 1.314\text{ J}$, sehingga $L = -0.314\text{ J}$. Latihan: Hitung $T$ dan $V$ jika ditambahkan pegas torsi $k_t = 5\text{ N}\cdot\text{m/rad}$ di engsel.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada mekanisme konservatif atau dengan gaya non-konservatif yang dinyatakan terpisah sebagai gaya umum $Q$.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemodelan inersia Bab 3B dan menjadi bahan baku persamaan Euler-Lagrange pada Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung energi kinetik rotasi memakai $I_G$ ketika kecepatan yang dipakai adalah sudut terhadap engsel tetap tanpa menambahkan $\frac{1}{2}mv_G^2$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Persamaan Euler-Lagrange Tanpa Gaya Kendala</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penurunan Persamaan Euler-Lagrange Tanpa Gaya Kendala&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan operator Euler-Lagrange untuk memperoleh persamaan diferensial gerak tunggal bagi sistem 1-DoF.</p>
  <h4>Poin bahasan</h4><p>Persamaan Euler-Lagrange dengan gaya umum non-konservatif $Q_q$; prinsip kerja maya yang menghilangkan gaya reaksi sendi ideal; reduksi aljabar ke bentuk $M_{\text{eq}}(q)\ddot{q} + C(q,\dot{q})\dot{q} + G(q) = Q_q$ [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}}\right) - \frac{\partial L}{\partial q} = Q_q$, dengan gaya umum $Q_q$ dihitung dari kerja maya $\delta W_{\text{nc}} = Q_q \delta q$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah derivasi: (1) hitung $\partial L / \partial \dot{q}$; (2) diferensiasikan hasil tersebut secara total terhadap waktu $t$; (3) hitung $\partial L / \partial q$; (4) susun persamaan dan masukkan torsi motor atau redaman sebagai $Q_q$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pendulum kaku ($L = \frac{1}{2}m\ell^2\dot{\theta}^2 - mg\ell(1-\cos\theta)$), diperoleh $m\ell^2\ddot{\theta} + mg\ell\sin\theta = 0$, sehingga $\ddot{\theta} = -(g/\ell)\sin\theta$. Pada $\theta = 30^\circ$, $\ddot{\theta} = -9.810\text{ rad/s}^2$. Latihan: Tambahkan redaman viskos $c\dot{\theta}$ pada engsel sebagai $Q_\theta$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem multi-DoF kopel penuh maupun kendala non-holonomik (yang memerlukan pengali Lagrange di dalam formulasi energi).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding analitis langsung bagi persamaan Newton-Euler (Bab 3) dan pemeriksaan energi simulasi (Bab 6C).</p>
  <h4>Kesalahan umum</h4><p>Melakukan turunan parsial $\partial/\partial t$ saja pada langkah $\frac{d}{dt}(\partial L / \partial \dot{q})$ dan melupakan aturan rantai untuk $q(t)$ dan $\dot{q}(t)$.</p>
  </details>
  <details>
  <summary><h3>C. Reduksi Inersia dan Torsi Ekivalen pada Mekanisme Engkol-Peluncur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Reduksi Inersia dan Torsi Ekivalen pada Mekanisme Engkol-Peluncur&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan inersia efektif $I_{\text{eq}}(\theta)$ yang bergantung sudut pada mekanisme tertutup satu derajat kebebasan.</p>
  <h4>Poin bahasan</h4><p>Konsep massa dan inersia tereduksi (reduced inertia); ekspresi rasio kecepatan geometris $J_i(\theta) = \partial s_i / \partial \theta$; suku inersia kuadratik kecepatan $\frac{1}{2}\frac{dI_{\text{eq}}}{d\theta}\dot{\theta}^2$ [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>$T = \frac{1}{2}I_{\text{eq}}(\theta)\dot{\theta}^2$, sehingga persamaan Lagrange menghasilkan $I_{\text{eq}}(\theta)\ddot{\theta} + \frac{1}{2}\frac{dI_{\text{eq}}}{d\theta}\dot{\theta}^2 + \frac{\partial V}{\partial \theta} = Q_\theta$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) turunkan rasio kecepatan linier dan sudut tiap benda terhadap $\dot{\theta}$; (2) jumlahkan kontribusi kuadratiknya menjadi $I_{\text{eq}}(\theta)$; (3) hitung turunannya $dI_{\text{eq}}/d\theta$; (4) substitusikan ke persamaan gerak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penggerak piston tunggal massa $m_p$ yang digerakkan engkol $I_2$ ($v_p \approx -r\dot{\theta}\sin\theta$), inersia ekivalennya $I_{\text{eq}}(\theta) \approx I_2 + m_p r^2\sin^2\theta$ dan $\frac{1}{2}dI_{\text{eq}}/d\theta \approx m_p r^2\sin\theta\cos\theta$. Latihan: Evaluasi suku inersia kuadratik pada $\theta = 45^\circ$ untuk $m_p = 1{,}2\text{ kg}$, $r = 0{,}05\text{ m}$, $\dot{\theta} = 20\text{ rad/s}$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan inersia ekivalen diutamakan untuk estimasi torsi penggerak awal, bukan untuk menghitung beban gaya di dalam pin batang hubung.</p>
  <h4>Keterkaitan</h4><p>Menjembatani metode energi Bab 4 dengan perbandingan amplitudo torsi pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku $\frac{1}{2}(dI_{\text{eq}}/d\theta)\dot{\theta}^2$ dengan menganggap inersia efektif selalu konstan terhadap sudut engkol.</p>
  </details>
  <details>
  <summary><h3>D. Linierisasi di Sekitar Titik Setimbang dan Frekuensi Alami Kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Linierisasi di Sekitar Titik Setimbang dan Frekuensi Alami Kecil&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melinierisasi persamaan gerak Lagrange di sekitar posisi setimbang stabil untuk mendapatkan frekuensi alami sistem.</p>
  <h4>Poin bahasan</h4><p>Kriteria kesetimbangan $\partial V / \partial q = 0$; stabilitas dari tanda $\partial^2 V / \partial q^2$; pendekatan sudut kecil $\sin\theta \approx \theta$, $\cos\theta \approx 1 - \theta^2/2$ [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan linier: $M_{\text{eq}}(q_0)\ddot{\tilde{q}} + K_{\text{eq}}\tilde{q} = 0$, dengan $K_{\text{eq}} = \left.\frac{\partial^2 V}{\partial q^2}\right|_{q_0}$ dan frekuensi alami $\omega_n = \sqrt{K_{\text{eq}} / M_{\text{eq}}(q_0)}$ ($\text{rad/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah linierisasi: (1) cari $q_0$ yang memenuhi $\partial V/\partial q = 0$; (2) periksa $K_{\text{eq}} \gt 0$ (stabil); (3) uraikan deret Taylor hingga orde satu pada $\tilde{q} = q - q_0$; (4) hitung $\omega_n$ dan periode $T_n = 2\pi/\omega_n$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pendulum kaku $\ell = 0.5\text{ m}$ di sekitar $\theta_0 = 0$ memiliki $\omega_n = \sqrt{9{,}81 / 0{,}5} = 4.429\text{ rad/s}$ ($T_n = 1.419\text{ s}$). Latihan: Bandingkan periode analitis sudut kecil dengan periode untuk sudut awal $\theta = 5^\circ$ dan $\theta = 45^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk simpangan kecil di sekitar titik kesetimbangan; dinamika getaran multi-DoF dan resonansi dibahas penuh pada rumpun Getaran Mekanik (Buku 25–35).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan validasi langkah waktu simulasi (Bab 15) dan model pintu berpegas (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\sin\theta \approx \theta$ pada sudut besar seperti $60^\circ$ tanpa memeriksa kesalahan relatifnya.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Strategis: Kapan Memakai Newton-Euler vs Lagrange</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Perbandingan Strategis: Kapan Memakai Newton-Euler vs Lagrange&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih formulasi Newton-Euler atau Euler-Lagrange secara sadar sesuai keluaran desain yang dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan jumlah persamaan, keberadaan gaya reaksi sendi, kemudahan otomatisasi komputer, dan kecepatan perhitungan tangan untuk mekanisme 1-DoF [S1][S2][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Newton-Euler menghasilkan sistem $(3n_b + m)$ persamaan dengan $\boldsymbol{\lambda}$ eksplisit; Lagrange minimal menghasilkan $n_f$ persamaan skalar tanpa $\boldsymbol{\lambda}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: (1) pilih Lagrange minimal bila hanya butuh hubungan torsi-gerak, frekuensi alami, atau simulasi cepat 1-DoF; (2) pilih Newton-Euler DAE bila butuh gaya reaksi setiap sendi untuk perancangan pin/bantalan atau perakitan otomatis di perangkat lunak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memilih daya motor engkol penggerak sabuk (butuh profil torsi), Lagrange reduksi inersia lebih ringkas. Untuk menghitung diameter pin batang hubung terhadap beban puncak (butuh gaya sendi), Newton-Euler atau solver DAE wajib dipakai. Latihan: Tentukan formulasi terbaik untuk menghitung periode ayun pintu garasi berpegas.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keputusan pemodelan rekayasa tingkat pengantar; metode Kane dan koordinat rekursif tidak dibandingkan mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi teoritis Bab 1–4 sebelum memasuki alur simulasi perangkat lunak di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari gaya reaksi pin secara langsung dari persamaan gerak Lagrange minimal tanpa menurunkan ulang FBD Newton-Euler.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Alur Simulasi Kinematik Mekanisme Berbasis Perangkat Lunak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana perangkat lunak multibody memecahkan masalah kinematika posisi, kecepatan, dan percepatan secara numerik dari sebuah input penggerak [S2][S3].</p>
  <details>
  <summary><h3>A. Input Penggerak (Motion Driver) dan Syarat Determinasi Kinematik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Input Penggerak (Motion Driver) dan Syarat Determinasi Kinematik&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan sistem mekanisme bersifat kinematik deterministik sebelum menjalankan solver kinematik.</p>
  <h4>Poin bahasan</h4><p>Pengertian analisis kinematik (gerak murni ditentukan oleh driver, bukan gaya); syarat jumlah penggerak sama dengan mobilitas ($n_{\text{driver}} = M$); profil gerak konstan, harmonik, dan polinomial [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah total persamaan kendala termasuk driver adalah $m_{\text{tot}} = m_{\text{sendi}} + n_{\text{driver}}$; syarat determinasi kinematik: $m_{\text{tot}} = 3n_b$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan: (1) hitung mobilitas mekanisme $M$; (2) pasang tepat $M$ penggerak posisi/kecepatan (misalnya $\theta_2(t) = \theta_0 + \omega t$); (3) pastikan tidak ada driver yang bertentangan dengan kendala sendi; (4) verifikasi ukuran matriks Jacobian menjadi persegi $3n_b \times 3n_b$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engkol-peluncur ($M = 1$) dengan penggerak kecepatan engkol $\omega_2 = 10\text{ rad/s}$ memiliki $m_{\text{tot}} = 8 + 1 = 9 = 3(3)$ sehingga unik secara kinematik. Latihan: Apa yang terjadi bila seorang pengguna menambahkan driver kecepatan linier pada piston sekaligus kecepatan sudut pada engkol?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kinematika gerak yang ditentukan sepenuhnya (fully constrained); gerak bebas di bawah gaya dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan persamaan kendala Bab 2B ke tahap solusi numerik Newton-Raphson pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan dua driver pada mekanisme 1-DoF dengan harapan perangkat lunak memilih salah satunya secara otomatis.</p>
  </details>
  <details>
  <summary><h3>B. Metode Newton-Raphson untuk Solusi Posisi Non-Linier</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Metode Newton-Raphson untuk Solusi Posisi Non-Linier&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan algoritma Newton-Raphson dalam menyelesaikan persamaan posisi $\mathbf{\Phi}(\mathbf{q}, t) = \mathbf{0}$ pada setiap langkah waktu.</p>
  <h4>Poin bahasan</h4><p>Pendugaan awal (initial guess) dari langkah sebelumnya; koreksi iteratif $\Delta\mathbf{q}$; kriteria konvergensi residu posisi dan ukuran langkah; risiko melompat ke cabang perakitan (assembly branch) lain [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi ke-$k$: $\mathbf{\Phi}_{\mathbf{q}}(\mathbf{q}^{(k)}, t)\Delta\mathbf{q}^{(k)} = -\mathbf{\Phi}(\mathbf{q}^{(k)}, t)$, diikuti pembaruan $\mathbf{q}^{(k+1)} = \mathbf{q}^{(k)} + \Delta\mathbf{q}^{(k)}$ hingga $\|\mathbf{\Phi}\| \lt \varepsilon_{\text{pos}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur numerik: (1) gunakan konfigurasi awal yang valid sebagai $\mathbf{q}^{(0)}$; (2) evaluasi $\mathbf{\Phi}$ dan $\mathbf{\Phi}_{\mathbf{q}}$; (3) selesaikan sistem linier untuk $\Delta\mathbf{q}$; (4) perbarui $\mathbf{q}$; (5) ulangi hingga $\|\Delta\mathbf{q}\| \lt 10^{-8}$ atau residu $\|\mathbf{\Phi}\| \lt 10^{-9}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada simulasi empat batang dengan langkah waktu $\Delta t = 0{,}01\text{ s}$, konfigurasi awal langkah $t_{n+1}$ diambil dari solusi terkonvergensi di $t_n$ sehingga Newton-Raphson biasanya konvergen dalam $2$–$4$ iterasi. Latihan: Sebutkan akibat bila langkah waktu terlalu besar sehingga tebakan awal melampaui titik mati mekanisme.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik continuation/homotopy untuk sistem sangat non-linier; fokus pada pemakaian solver standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin hitung posisi di balik analisis kecepatan-percepatan Bab 5C dan kurva lintasan Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan 'assembly failure' atau tidak memeriksa cabang perakitan (elbow-up vs elbow-down) setelah konvergensi.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Linier Kecepatan dan Percepatan dari Matriks Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Solusi Linier Kecepatan dan Percepatan dari Matriks Jacobian&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kecepatan dan percepatan seluruh titik penting segera setelah posisi $\mathbf{q}$ terkonvergensi.</p>
  <h4>Poin bahasan</h4><p>Sifat linier persamaan kecepatan dan percepatan (tanpa iterasi); faktorisasi LU tunggal untuk dipakai bersama; keluaran kecepatan linier/sudut dan percepatan linier/sudut [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap langkah $t_n$: $\dot{\mathbf{q}} = \mathbf{\Phi}_{\mathbf{q}}^{-1}\mathbf{\nu}$ dan $\ddot{\mathbf{q}} = \mathbf{\Phi}_{\mathbf{q}}^{-1}\mathbf{\gamma}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) gunakan posisi terkonvergensi $\mathbf{q}(t_n)$; (2) bentuk $\mathbf{\Phi}_{\mathbf{q}}$ dan vektor $\mathbf{\nu}$; (3) selesaikan untuk $\dot{\mathbf{q}}$; (4) evaluasi $\mathbf{\gamma}(\mathbf{q}, \dot{\mathbf{q}}, t_n)$; (5) selesaikan untuk $\ddot{\mathbf{q}}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engkol-peluncur ($r = 0.05\text{ m}$, $\ell = 0.15\text{ m}$, $\omega_2 = 10\text{ rad/s}$, $\theta_2 = 60^\circ$) menghasilkan posisi piston $x_p = 0.1686\text{ m}$, kecepatan piston $v_p = -0.5084\text{ m/s}$, dan pendekatan percepatan $a_p \approx -1.667\text{ m/s}^2$. Latihan: Verifikasi tanda negatif $v_p$ sesuai gerak piston mendekati titik mati bawah.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan percepatan Coriolis pada kontak meluncur antar-benda bergerak tidak dijabarkan secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi data acuan untuk validasi manual satu kedudukan pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai beda hingga (finite difference) kasar dari posisi untuk menghitung percepatan padahal solusi analitis Jacobian jauh lebih akurat.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Lintasan (Coupler Curve), Amplop Gerak, dan Deteksi Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kurva Lintasan (Coupler Curve), Amplop Gerak, dan Deteksi Gangguan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengekstrak kurva lintasan titik jejak dan memeriksa potensi tabrakan (interference) geometris sepanjang siklus.</p>
  <h4>Poin bahasan</h4><p>Kurva penggandeng (coupler curve) pada batang penghubung; amplop ruang gerak (swept volume); pemeriksaan jarak bebas minimum (clearance) terhadap rangka tetap [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan titik jejak $T$ pada benda $i$: $\mathcal{C}_T = \{\mathbf{r}_i(t) + \mathbf{A}(\theta_i(t))\mathbf{u}_T'^i \mid t \in [0, T_{\text{siklus}}]\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah inspeksi: (1) definisikan titik jejak penting (ujung penjepit, tepi luar batang); (2) plot lintasan selama satu siklus penuh; (3) periksa kecepatan/percepatan titik tersebut terhadap batas desain; (4) jalankan deteksi tabrakan geometris antar benda [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mekanisme pengangkat sampah, kurva lintasan ujung lengan diplot selama $0 \le t \le 4\text{ s}$ untuk memastikan tidak menyentuh bingkai pintu dengan margin jarak bebas minimal $25\text{ mm}$. Latihan: Jelaskan perbedaan kurva lintasan pada langkah $\Delta t = 0{,}2\text{ s}$ versus $\Delta t = 0{,}01\text{ s}$ di sekitar tikungan tajam.</p>
  <h4>Batas Cakupan</h4><p>Pendeteksian tabrakan kinematik murni hanya melaporkan tumpang tindih geometris, bukan gaya tumbukan fisik (dibahas singkat di Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan verifikasi geometris sebelum menambahkan massa dan inersia pada simulasi dinamik Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lintasan yang mulus pada interval sampling besar otomatis bebas tabrakan di antara dua frame sampel.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Mutu Hasil Kinematik: Residu, Satuan, dan Kelancaran Kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pemeriksaan Mutu Hasil Kinematik: Residu, Satuan, dan Kelancaran Kurva&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan audit cepat terhadap keluaran simulasi kinematik sebelum melanjutkan ke tahap dinamik.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kelanjutan (continuity) kurva posisi, kecepatan, dan percepatan; identifikasi lonjakan buatan (numerical spike); verifikasi konsistensi satuan panjang/sudut/waktu [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator numerik dasar: $\max_n \|\mathbf{\Phi}(\mathbf{q}_n)\| \lt 10^{-8}\text{ m}$ dan konsistensi integral numerik $\int_{t_a}^{t_b} v(t)\,dt \approx x(t_b) - x(t_a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist QA kinematik: (1) cek residu kendala maksimum; (2) periksa grafik $v(t)$ apakah halus atau bergerigi; (3) uji integral kecepatan terhadap selisih posisi; (4) periksa posisi titik mati mekanisme [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika posisi piston berubah dari $0{,}20\text{ m}$ ke $0{,}10\text{ m}$ dalam $0{,}314\text{ s}$, kecepatan rata-rata harus sekitar $-0{,}318\text{ m/s}$; apabila grafik menunjukkan $-318\text{ mm/s}$ tanpa label satuan, ada risiko salah baca faktor $10^3$. Latihan: Terapkan uji turunan numerik pada grafik sudut batang hubung terhadap waktu.</p>
  <h4>Batas Cakupan</h4><p>Audit ini hanya memverifikasi kebenaran kinematik; keseimbangan gaya dan energi diperiksa pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang mutu sebelum pengguna mengaktifkan solver dinamik pada Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan simulasi dinamik meskipun kurva percepatan kinematik masih memperlihatkan lonjakan akibat driver tak halus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Alur Simulasi Dinamik: Massa, Inersia, Gravitasi, dan Gaya Luar Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan langkah-langkah pengaturan simulasi dinamik (forward dynamics), termasuk pengisian properti inersia, gaya luar, pilihan integrator waktu, dan pemeriksaan kekekalan energi [S1][S2].</p>
  <details>
  <summary><h3>A. Perbedaan Dinamika Maju (Forward) dan Dinamika Balik (Inverse)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Perbedaan Dinamika Maju (Forward) dan Dinamika Balik (Inverse)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kebutuhan pemodelan antara dinamika balik (input gerak, cari torsi/gaya) dan dinamika maju (input gaya/torsi, cari gerak).</p>
  <h4>Poin bahasan</h4><p>Forward dynamics (memecahkan ODE/DAE untuk posisi-kecepatan di bawah gaya luar) versus inverse dynamics (menghitung gaya penggerak untuk menghasilkan gerak yang ditentukan); peran motor ideal versus kurva torsi-kecepatan motor nyata [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada inverse dynamics: $\mathbf{q}(t), \dot{\mathbf{q}}(t), \ddot{\mathbf{q}}(t)$ diketahui lalu dicari $\boldsymbol{\lambda}$ dan torsi driver $\tau_d$. Pada forward dynamics: $\mathbf{Q}_a(\mathbf{q}, \dot{\mathbf{q}}, t)$ diketahui lalu diintegrasikan untuk memperoleh $\mathbf{q}(t)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan mode: (1) gunakan inverse dynamics untuk menentukan ukuran motor atau profil torsi dari target siklus; (2) gunakan forward dynamics untuk menguji respons nyata mekanisme terhadap torsi motor terbatas, gravitasi, atau beban jatuh [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menentukan daya motor pengangkat gerbang untuk membuka $90^\circ$ dalam $3\text{ s}$ adalah masalah inverse dynamics; melihat bagaimana gerbang menutup saat listrik padam di bawah gravitasi adalah forward dynamics. Latihan: Klasifikasikan simulasi jatuhnya lengan mekanik akibat pegas putus.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan dinamika kontrol PID terintegrasi di dalam co-simulation mekatronika.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kinematika terpenggerak Bab 5 dengan analisis gaya dan integrator waktu Bab 6B–6E.</p>
  <h4>Kesalahan umum</h4><p>Memasang driver posisi sekaligus menerapkan torsi bebas pada derajat kebebasan yang sama tanpa memahami konflik keduanya.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Massa, Pusat Massa, dan Tensor Inersia dari CAD atau Hitungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penentuan Massa, Pusat Massa, dan Tensor Inersia dari CAD atau Hitungan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menginput dan memverifikasi properti inersia benda kaku yang diekstrak dari CAD maupun hitungan analitis manual.</p>
  <h4>Poin bahasan</h4><p>Densitas material homogen ($\rho$ baja $\approx 7850\text{ kg/m}^3$, aluminium $\approx 2700\text{ kg/m}^3$); letak pusat massa $G_i$ relatif terhadap origin lokal; momen inersia utama $I_{xx}, I_{yy}, I_{zz}$ dan tanda konvensi produk inersia [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Massa: $m = \rho V$; untuk benda planar seragam tebal $t$ dan luas $A$, $I_{Gzz} = \rho t \int_A (x^2 + y^2)\,dA$ ($\text{kg}\cdot\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist input inersia: (1) pastikan densitas material telah diterapkan di model CAD; (2) cek total massa mekanisme apakah masuk akal secara fisik; (3) pastikan tensor inersia dievaluasi di pusat massa dan dinyatakan pada sumbu yang sesuai; (4) cek tidak ada benda bermassa nol yang menyebabkan matriks $\mathbf{M}$ singular [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat baja persegi ($0{,}50\text{ m} \times 0{,}20\text{ m} \times 0{,}01\text{ m}$, $\rho = 7850\text{ kg/m}^3$) memiliki massa $m = 7{,}85\text{ kg}$ dan $I_{Gzz} = \frac{1}{12}(7{,}85)(0{,}50^2 + 0{,}20^2) = 0{,}1897\text{ kg}\cdot\text{m}^2$. Latihan: Hitung massa dan $I_{Gzz}$ bila material diganti aluminium ($2700\text{ kg/m}^3$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas benda padat homogen; perhitungan material komposit berlapis berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memberi data numerik bagi matriks massa $\mathbf{M}$ pada sistem DAE Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengimpor model geometri CAD berstatus 'cangkang kosong' (surface body) atau memakai densitas default air ($1000\text{ kg/m}^3$).</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan Gravitasi, Pegas, Peredam, dan Torsi Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pemodelan Gravitasi, Pegas, Peredam, dan Torsi Penggerak&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan vektor gravitasi dan elemen gaya pasif/aktif (pegas linier, pegas torsi, peredam viskos, torsi langkah) pada model simulasi.</p>
  <h4>Poin bahasan</h4><p>Arah vektor gravitasi $\mathbf{g} = [0, -9{,}81]^T\text{ m/s}^2$; hukum Hooke linier dan torsi; peredam viskos linier; pemilihan fungsi halus (smooth step/ramp) untuk mencegah kejutan numerik pada torsi awal [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pegas-peredam translasi sepanjang vektor satuan $\hat{\mathbf{e}}$: $F_s = -k(s - s_0) - c\dot{s}$. Torsi pegas-peredam putar: $\tau_s = -k_t(\theta - \theta_0) - c_t\dot{\theta}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemasangan gaya: (1) periksa tanda arah sumbu $Y$ (ke atas positif $\Rightarrow g_y = -9{,}81\text{ m/s}^2$); (2) definisikan panjang bebas $s_0$ dan kekakuan $k$ dalam satuan SI; (3) terapkan profil torsi mulai secara halus (mis. ramp $0{,}1\text{ s}$) bila tidak mensimulasikan beban kejut [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pegas torsi engsel dengan $k_t = 12\text{ N}\cdot\text{m/rad}$, sudut bebas $\theta_0 = 0$, dan peredam $c_t = 0{,}8\text{ N}\cdot\text{m}\cdot\text{s/rad}$ pada $\theta = 0{,}5\text{ rad}$, $\dot{\theta} = 2\text{ rad/s}$ menghasilkan torsi pemulih $\tau_s = -12(0{,}5) - 0{,}8(2) = -7{,}6\text{ N}\cdot\text{m}$. Latihan: Hitung gaya tarik pegas linier ($k = 400\text{ N/m}$, $s_0 = 0{,}25\text{ m}$) saat diregangkan ke $0{,}31\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Model gaya aktuator hidrolik atau elektromagnetik detail tidak dimodelkan; torsi/gaya diperlakukan sebagai fungsi waktu atau keadaan sederhana.</p>
  <h4>Keterkaitan</h4><p>Dipergunakan kembali secara langsung pada studi pintu berpegas di Bab 19 dan lengan pengangkut di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang gravitasi bernilai $+9{,}81$ padahal sumbu vertikal lokal mengarah ke atas sehingga benda 'jatuh' ke langit.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Integrator Waktu Eksplisit vs Implisit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengantar Integrator Waktu Eksplisit vs Implisit&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan cara kerja dasar integrator eksplisit (Euler, RK4) dan implisit (trapezoidal/Newmark) serta memilihnya untuk mekanisme halus atau kaku.</p>
  <h4>Poin bahasan</h4><p>Konsep pembaruan keadaan pada ruang waktu diskrit; akurasi orde-1 (Euler) vs orde-4 (RK4); daerah stabilitas; sifat sistem kaku (stiff) akibat pegas sangat keras atau redaman tinggi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Metode Euler eksplisit: $\mathbf{y}_{n+1} = \mathbf{y}_n + \Delta t\,\mathbf{f}(t_n, \mathbf{y}_n)$. Batas stabilitas untuk osilator harmonik murni menuntut $\omega_n \Delta t \ll 1$ (untuk akurasi energi Euler eksplisit tidak stabil tanpa redaman) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi solver: (1) mulai dari solver RK4 atau adaptif untuk sistem halus; (2) bila terdapat pegas keras atau kontak cepat, beralih ke solver implisit (mis. GSTIFF/BDF/trapezoidal); (3) lakukan uji sensitivitas dengan memperkecil $\Delta t$ setengahnya dan bandingkan kurva puncak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pendulum dengan $\omega_n = 4.429\text{ rad/s}$, aturan kasar langkah awal RK4 adalah $\Delta t \le 0{,}2 / \omega_n \approx 0.045\text{ s}$ (gunakan $\Delta t = 0{,}01\text{ s}$ untuk resolusi baik). Latihan: Mengapa integrator eksplisit Euler selalu menambah energi secara buatan pada osilator tanpa redaman?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tabel Butcher atau analisis stabilitas A-stability/L-stability secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual bagi penalaan langkah waktu benturan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil simulasi pada satu nilai $\Delta t$ default tanpa melakukan uji konvergensi langkah waktu.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Kekekalan Energi Mekanik sebagai Validasi Internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pemeriksaan Kekekalan Energi Mekanik sebagai Validasi Internal&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan kurva energi total sistem untuk mendeteksi kesalahan numerik, kehilangan energi akibat redaman buatan, atau kesalahan definisi gaya.</p>
  <h4>Poin bahasan</h4><p>Neraca energi mekanik: $\Delta(T + V) = W_{\text{nc}}$; deteksi energi tak fisik yang melonjak naik pada sistem konservatif; perbandingan kerja motor terhadap perubahan energi kinetik [S2][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem konservatif ($W_{\text{nc}} = 0$): $E_{\text{tot}}(t) = T(t) + V(t) = E_0 = \text{konstan}$, dengan galat relatif $\varepsilon_E(t) = |E_{\text{tot}}(t) - E_0| / E_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit energi: (1) jalankan uji singkat tanpa gesekan dan tanpa penggerak aktif; (2) plot $T(t)$, $V(t)$, dan $E_{\text{tot}}(t)$; (3) pastikan $\varepsilon_E \lt 1\%$ selama rentang simulasi; (4) jika $E_{\text{tot}}$ berubah drastis, perkecil $\Delta t$ atau perbaiki toleransi residu [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pendulum dilepas dari diam pada $E_0 = 2{,}00\text{ J}$. Jika setelah $10\text{ s}$ simulasi konservatif menunjukkan $E_{\text{tot}} = 2{,}14\text{ J}$ ($\varepsilon_E = 7\%$), maka solver mengalami penumpukan galat numerik dan langkah waktu wajib diperkecil. Latihan: Apa interpretasi fisik jika $E_{\text{tot}}$ justru menurun mulus sebesar $0{,}25\text{ J}$?</p>
  <h4>Batas Cakupan</h4><p>Uji kekekalan energi berlaku murni bila seluruh gaya eksternal non-konservatif dan peredam telah dimatikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pemeriksaan sebelum mempercayai angka gaya puncak pada Bab 9 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa gaya non-konservatif (gesekan, redaman, torsi motor) memang mengubah $E_{\text{tot}}$, sehingga salah menyalahkan solver saat sistem sengaja diredam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kontak dan Gesekan Sederhana dalam Simulasi Mekanisme Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model kontak dan gesekan tingkat pengantar (Coulomb sederhana dan pegas-peredam kontak) serta memperingatkan batasan akurasinya dalam perangkat lunak multibody [S1][S4].</p>
  <details>
  <summary><h3>A. Model Gesekan Kering Coulomb dan Regulasi Kecepatan Nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Model Gesekan Kering Coulomb dan Regulasi Kecepatan Nol&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan koefisien gesek statik/kinetik Coulomb serta memahami mengapa perangkat lunak menghaluskan fungsi tanda di sekitar kecepatan nol.</p>
  <h4>Poin bahasan</h4><p>Hukum gesek kering $F_f = \mu N$; perbedaan $\mu_s$ dan $\mu_k$; masalah diskontinuitas fungsi $\operatorname{sgn}(v)$ pada $v = 0$; penghalusan memakai fungsi $\tanh(v/v_s)$ atau zona linier [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Model gesek mulus: $F_f(v) = -\mu_k N \tanh(v / v_s)$ atau interpolasi kubik dengan kecepatan transisi $v_s$ kecil (mis. $10^{-3}\text{ m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) masukkan koefisien gesek $\mu_k$ dari tabel material yang relevan; (2) tetapkan kecepatan transisi $v_s$ cukup kecil agar tidak mengaburkan slip tetapi cukup besar agar solver tidak berosilasi (chattering); (3) periksa arah gaya gesek selalu berlawanan arah gerak relatif [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blok baja pada rel baja ($N = 100\text{ N}$, $\mu_k = 0{,}15$, $v_s = 0{,}01\text{ m/s}$) saat bergerak $v = 0{,}05\text{ m/s}$ menerima gaya gesek $F_f = -15\tanh(5) = -14{,}999\text{ N}$. Latihan: Hitung nilai $F_f$ pada $v = 0{,}005\text{ m/s}$ untuk melihat efek penghalusan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model gesekan dinamis kompleks seperti LuGre atau Stribeck penuh [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi suplemen sederhana untuk gaya pasif Bab 6C dan peringatan kekakuan numerik Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $v_s = 10^{-10}\text{ m/s}$ sehingga solver membuang waktu komputasi akibat lonjakan tanda tak henti di sekitar diam.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Kontak Pegas-Peredam (Penalty Method) pada Tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Konsep Kontak Pegas-Peredam (Penalty Method) pada Tumbukan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan prinsip metode penalti (penalty contact) yang menggantikan kontak kaku dengan penetrasi kecil imajiner.</p>
  <h4>Poin bahasan</h4><p>Hubungan gaya normal kontak dengan kedalaman penetrasi $\delta$; pegas kontak $k_c$ dan redaman kontak $c_c$ (model Hunt-Crossley sederhana); kompromi antara penetrasi kecil dan kekakuan numerik [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Model penalti linier sederhana: $F_n = k_c \delta^e + c_c \dot{\delta}$ untuk $\delta \gt 0$, dan $F_n = 0$ untuk $\delta \le 0$ (dengan $e = 1$ untuk linier atau $e = 1{,}5$ untuk Hertzian) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penalaan awal: (1) pastikan tidak ada tumpang tindih awal saat $t = 0$; (2) pilih kekakuan kontak awal $k_c$ yang menghasilkan penetrasi maksimum kecil ($\delta_{\max} \lt 0{,}1\text{ mm}$); (3) tambahkan redaman kontak $c_c$ moderat (mis. $0{,}1$–$1\%$ kekakuan efektif); (4) perkecil langkah waktu selama fase kontak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tumbukan stopper karet dengan $k_c = 10^5\text{ N/m}$, gaya puncak $F_{\max} = 50\text{ N}$ menghasilkan penetrasi imajiner $\delta = 50 / 10^5 = 0{,}5\text{ mm}$. Latihan: Berapa nilai $k_c$ yang dibutuhkan agar penetrasi turun menjadi $0{,}05\text{ mm}$ untuk gaya puncak yang sama?</p>
  <h4>Batas Cakupan</h4><p>Fokus sekilas pada kontak makroskopis mekanisme; tidak menggantikan analisis tegangan kontak Hertzian mendalam atau FEA eksplisit (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber perubahan langkah waktu pada simulasi berbenturan cepat (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya puncak kontak sangat tepat padahal angkanya sangat sensitif terhadap pilihan $k_c$ dan $c_c$.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien Restitusi dan Estimasi Kehilangan Energi Tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Koefisien Restitusi dan Estimasi Kehilangan Energi Tumbukan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai koefisien restitusi $e$ sebagai pemeriksa kewajaran (sanity check) hasil simulasi tumbukan sederhana.</p>
  <h4>Poin bahasan</h4><p>Definisi koefisien restitusi Newton $e = (v_2' - v_1')/(v_1 - v_2)$; tumbukan lenting sempurna ($e=1$) hingga tak lenting ($e=0$); hubungan dengan energi kinetik yang terdisipasi [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tumbukan benda terhadap dinding diam: $e = |v_{\text{pantul}} / v_{\text{datang}}|$ dan fraksi energi yang hilang adalah $\Delta T / T_0 = 1 - e^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) catat kecepatan tepat sebelum ($v^-$) dan sesudah ($v^+$) kontak pada grafik simulasi; (2) hitung rasio $e_{\text{sim}} = |v^+/v^-|$; (3) bandingkan dengan nilai tipikal pasangan material; (4) sesuaikan redaman kontak bila $e_{\text{sim}}$ tidak realistis [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Benda menghantam stopper baja dengan $v^- = 2{,}0\text{ m/s}$ dan memantul $v^+ = 1{,}2\text{ m/s}$, sehingga $e_{\text{sim}} = 0{,}60$ dan energi kinetik hilang sebesar $1 - 0{,}60^2 = 64\%$. Latihan: Hitung kecepatan pantul yang diharapkan bila material karet menyerap $84\%$ energi kinetik.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk tumbukan sentral satu dimensi tanpa rotasi eksentrik.</p>
  <h4>Keterkaitan</h4><p>Memberi tolok ukur fisik bagi parameter redaman penalti di subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan parameter redaman bernilai terlalu besar sehingga benda menempel pada dinding ($e \approx 0$) padahal kontak seharusnya memantul.</p>
  </details>
  <details>
  <summary><h3>D. Gesekan pada Sendi Revolute dan Prismatic dalam Model Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Gesekan pada Sendi Revolute dan Prismatic dalam Model Pengantar&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami penyederhanaan torsi gesek pada sendi putar dan gaya gesek pada rel geser tanpa memperumit matriks kendala.</p>
  <h4>Poin bahasan</h4><p>Torsi gesek sendi putar $M_f \approx \mu r_{\text{pin}} R$; gaya gesek pada rel linier $F_f \approx \mu N$; pengaruh iterasi gaya reaksi (loop aljabar) dalam solver [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi torsi gesek pin jari-jari $r_{\text{pin}}$ akibat resultan gaya reaksi $R = \sqrt{R_x^2 + R_y^2}$: $M_f = \mu_k r_{\text{pin}} R$ ($\text{N}\cdot\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi awal: (1) jalankan simulasi tanpa gesekan sendi untuk memperoleh gaya reaksi puncak $R$; (2) hitung taksiran torsi gesek $M_f = \mu_k r_{\text{pin}} R$; (3) bandingkan $M_f$ terhadap torsi penggerak utama $\tau_d$; (4) aktifkan model gesek sendi hanya jika $M_f / \tau_d \gt 0{,}05$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engkol dengan jari-jari pin $r_{\text{pin}} = 0{,}01\text{ m}$, gaya reaksi $R = 500\text{ N}$, dan $\mu_k = 0{,}08$ menghasilkan $M_f = 0{,}40\text{ N}\cdot\text{m}$. Bila torsi motor $\tau_d = 40\text{ N}\cdot\text{m}$, gesekan pin hanya $1\%$ sehingga dapat diabaikan pada tahap awal. Latihan: Kapan gesekan pin wajib dimasukkan bila bantalan luncur kering ($\mu_k = 0{,}25$) dipakai?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelumasan hidrodinamik atau keausan (dibahas pada rumpun Tribologi dan Pelumasan).</p>
  <h4>Keterkaitan</h4><p>Menghindari model berlebihan sebelum validasi dasar dilakukan pada Bab 9 dan Bab 19F.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan gesekan pada seluruh sendi tanpa menguji pengaruhnya terhadap konvergensi dan waktu hitung.</p>
  </details>
  <details>
  <summary><h3>E. Batas Validitas Model Kontak Sederhana Multibody</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Batas Validitas Model Kontak Sederhana Multibody&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memutuskan kapan model kontak dan gesekan pengantar sudah tidak memadai dan harus dirujuk ke analisis spesialis.</p>
  <h4>Poin bahasan</h4><p>Gejala kegagalan model penalti (penetrasi berlebihan, osilasi gaya kontak tajam); keterbatasan asumsi benda kaku saat terjadi deformasi lokal permanen; rekomendasi peralihan ke FEA eksplisit [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria indikasi batas: rasio penetrasi terhadap tebal fitur $\delta / t \gt 0{,}01$ atau gaya kontak berfrekuensi tinggi yang memicu getaran tak teredam pada benda kaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar evaluasi batas: (1) cek apakah deformasi kontak lokal sebanding dengan gerak global; (2) cek apakah kelelahan/retak akibat tumbukan menjadi perhatian utama; (3) jika ya, gunakan gaya puncak kasar dari MBD sekadar sebagai masukan batas awal dan alihkan evaluasi rinci ke FEA (Buku 23) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Simulasi kontak roda gigi plastik beban tinggi memperlihatkan lenturan gigi $0{,}2\text{ mm}$ yang hampir menyamai modul kelonggaran; pada kondisi ini asumsi kontak benda kaku tidak akurat lagi. Latihan: Sebutkan dua kasus mekanisme lain yang tetap aman memakai kontak penalti sederhana.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas cakupan pengantar sesuai aturan Buku 58; bukan panduan analisis kontak FEA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dengan pembahasan batas benda kaku pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka tegangan puncak dari gaya kontak penalti benda kaku tanpa peringatan bahwa kekakuan lokal sebenarnya jauh lebih kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Mekanisme Angkut Material sebagai Studi Simulasi Multi Benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat mekanisme pengangkutan material (lengan pemindah dan mekanisme empat batang pengangkut) sebagai kasus utuh pemodelan sistem multi-benda dalam lingkungan industri ringan [S4][S5].</p>
  <details>
  <summary><h3>A. Anatomi Mekanisme Angkut Material: Lengan Pemindah dan Konveyor Pendorong</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Anatomi Mekanisme Angkut Material: Lengan Pemindah dan Konveyor Pendorong&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan fungsi kinematik dan komponen utama pada lengan pemindah empat batang (four-bar loader) serta pendorong kotak (pusher).</p>
  <h4>Poin bahasan</h4><p>Tahap siklus kerja: ambil (pick), angkat (lift), geser (transfer), dan lepas (release); peranan rangka tetap, engkol penggerak, batang penghubung, dan pengikut; penentuan beban muatan (payload) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Total massa beban bergerak efektif pada lengan: $m_{\text{eff}} = m_{\text{lengan}} + m_{\text{muatan}}(t)$, dengan perubahan massa diskrit saat muatan dilepas (bila disimulasikan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur definisi masalah: (1) petakan jarak pindah horizontal dan tinggi angkat; (2) tentukan waktu siklus total $T_{\text{siklus}}$; (3) susun daftar seluruh benda dan sendi; (4) pisahkan skenario kosong (unloaded) dan bermuatan penuh (loaded) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan pemindah kotak mengangkat muatan $m_p = 15\text{ kg}$ setinggi $0{,}40\text{ m}$ dan sejauh $0{,}80\text{ m}$ dalam waktu siklus $4{,}0\text{ s}$ (kecepatan rata-rata angkat $\bar{v}_y = 0{,}10\text{ m/s}$). Latihan: Buat diagram blok topologi benda-sendi untuk mekanisme pendorong kotak tipe engkol-peluncur.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas mekanisme rigid-link pengangkut beban diskrit; aliran curah/granular tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus terpadu yang terus disimulasikan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pusat massa beban muatan dengan pusat massa lengan tanpa memperhitungkan pergeseran titik tangkap gravitasi.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Beban Kerja, Gravitasi, dan Momen Muatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penentuan Beban Kerja, Gravitasi, dan Momen Muatan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan profil gaya dan momen eksternal yang bekerja pada ujung lengan pengangkut selama satu siklus operasi.</p>
  <h4>Poin bahasan</h4><p>Beban statis gravitasi muatan; beban inersia akibat percepatan pengangkatan/pengereman; skenario lepas beban halus versus mendadak [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya vertikal total pada titik pegang muatan: $F_{y,p}(t) = m_p (g + a_{y,p}(t))$; momen terhadap sendi bahu: $M_{\text{bahu}} = x_p F_{y,p} - y_p F_{x,p}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung koordinat relatif $(x_p, y_p)$ muatan dari sendi bahu; (2) tentukan percepatan maksimum $(a_{x,p}, a_{y,p})$ dari kinematika; (3) hitung gaya inersia dan gravitasi gabungan; (4) tandai posisi sudut saat $M_{\text{bahu}}$ mencapai puncak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Muatan $m_p = 15\text{ kg}$ diangkat dengan percepatan $a_{y,p} = 1{,}5\text{ m/s}^2$ pada jarak horizontal $x_p = 0{,}80\text{ m}$. Gaya vertikal total $F_y = 15(9{,}81 + 1{,}5) = 169{,}65\text{ N}$ dan momen statik-dinamik $M = 169{,}65(0{,}80) = 135{,}72\text{ N}\cdot\text{m}$. Latihan: Hitung penurunan momen saat lengan mulai mengerem ($a_{y,p} = -1{,}5\text{ m/s}^2$).</p>
  <h4>Batas Cakupan</h4><p>Hambatan udara (drag) diabaikan karena kecepatan gerak mekanisme industri ringan relatif rendah.</p>
  <h4>Keterkaitan</h4><p>Memberi masukan beban terapan $\mathbf{Q}_a$ bagi simulasi dinamik Bab 6 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mendesain kekuatan lengan hanya dari berat statis $m_p g$ tanpa menambahkan faktor percepatan $m_p a_p$.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan Profil Gerak Halus (Trapezoidal vs Sinusoidal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pemodelan Profil Gerak Halus (Trapezoidal vs Sinusoidal)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih profil kecepatan penggerak yang meminimalkan hentakan (jerk) dan beban inersia puncak pada mekanisme angkut.</p>
  <h4>Poin bahasan</h4><p>Profil kecepatan trapesium (percepatan konstan bertangga) versus profil sikloid/sinusoidal (percepatan kontinu); pengertian jerk ($j = da/dt$) sebagai pemicu getaran struktur [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Profil angkat sikloid untuk perpindahan $h$ selama durasi $T$: $s(t) = h\left[\frac{t}{T} - \frac{1}{2\pi}\sin\left(\frac{2\pi t}{T}\right)\right]$, dengan percepatan puncak $a_{\max} = \frac{2\pi h}{T^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi profil: (1) hitung jarak $h$ dan waktu $T$; (2) bandingkan percepatan puncak profil sikloid terhadap profil akselerasi konstan; (3) periksa kontinuitas $a(t)$ di awal ($t=0$) dan akhir ($t=T$) gerak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk perpindahan $h = 0{,}80\text{ m}$ dalam $T = 2{,}0\text{ s}$, profil sikloid memiliki $a_{\max} = 2\pi(0{,}80)/4{,}0 = 1.257\text{ m/s}^2$ dengan nilai awal dan akhir tepat nol. Latihan: Hitung percepatan konstan yang dibutuhkan untuk profil bang-bang (setengah akselerasi, setengah deselerasi) dengan $h$ dan $T$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis spline B-spline atau profil optimalisasi waktu-energi multi-titik.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada driver input simulasi lengan pengangkut Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi langkah kecepatan (step velocity) di perangkat lunak yang secara teoritis menuntut gaya dan torsi tak terhingga saat $t = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Identifikasi Titik Kritis Gaya Sendi dan Torsi Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Identifikasi Titik Kritis Gaya Sendi dan Torsi Penggerak&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca grafik waktu simulasi untuk mengekstrak beban puncak (peak load) dan torsi rata-rata (RMS torque) pada mekanisme angkut.</p>
  <h4>Poin bahasan</h4><p>Lokasi sudut kritis saat percepatan dan lengan momen maksimum beriringan; perbedaan torsi puncak (untuk keamanan struktural) versus torsi RMS (untuk ukuran termal motor) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi RMS selama satu siklus $T$: $\tau_{\text{RMS}} = \sqrt{\frac{1}{T}\int_0^T \tau(t)^2\,dt}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis hasil: (1) plot $\tau_d(t)$ dan $\|\mathbf{R}_k(t)\|$ sepanjang satu siklus penuh; (2) catat nilai maksimum, minimum, dan sudut terjadinya; (3) hitung $\tau_{\text{RMS}}$ secara numerik; (4) simpan timestamp beban puncak untuk ekspor FEA (Bab 14) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu lengan pengangkut mengalami torsi $80\text{ N}\cdot\text{m}$ selama $1\text{ s}$ saat mengangkat, $20\text{ N}\cdot\text{m}$ selama $2\text{ s}$ saat menggeser, dan $0\text{ N}\cdot\text{m}$ selama $1\text{ s}$ saat kembali. Torsi RMS siklus $4\text{ s}$ adalah $\sqrt{(80^2 \cdot 1 + 20^2 \cdot 2 + 0)/4} = \sqrt{1800} = 42{,}43\text{ N}\cdot\text{m}$. Latihan: Tentukan rasio torsi puncak terhadap torsi RMS.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kelelahan termal motor dan pemilihan gearbox detail merujuk pada rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metrik utama yang akan divalidasi dengan hitungan manual pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran motor hanya berdasarkan torsi rata-rata aritmatika, bukan torsi RMS yang mencerminkan pemanasan $I^2 R$.</p>
  </details>
  <details>
  <summary><h3>E. Skenario Sensitivitas Massa Muatan dan Kecepatan Siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Skenario Sensitivitas Massa Muatan dan Kecepatan Siklus&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan studi parametrik sederhana untuk mengetahui seberapa peka gaya sendi terhadap peningkatan kecepatan atau massa muatan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh linier massa muatan versus pengaruh kuadratik kecepatan sudut ($\propto \omega^2$) pada gaya inersia; identifikasi kondisi operasi paling berisiko [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Skala gaya inersia: $F_{\text{inersia}} \propto m \omega^2 r$; menggandakan kecepatan siklus akan melipatgandakan beban inersia menjadi $4$ kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji parametrik: (1) tetapkan konfigurasi dasar (100% beban, 100% kecepatan); (2) buat matriks uji kecil (mis. beban 50%, 100%, 125%; kecepatan 80%, 100%, 120%); (3) bandingkan lonjakan $\tau_{\max}$ dan $R_{\max}$; (4) dokumentasikan batas aman operasi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika beban inersia mendominasi pada kecepatan awal ($80\text{ N}$ dari total $100\text{ N}$), menaikkan kecepatan siklus sebesar $20\%$ ($1{,}2\times$) meningkatkan bagian inersia menjadi $80 \times 1{,}44 = 115{,}2\text{ N}$ (kenaikan total $35{,}2\%$). Latihan: Hitung kenaikan beban inersia bila kecepatan diturunkan $15\%$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji variasi skala operasi diskrit; optimasi topologi dimensi batang otomatis di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman studi kasus sebelum masuk ke validasi manual Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan kecepatan $2\times$ hanya menaikkan gaya sendi $2\times$, padahal percepatan sentripetal naik $4\times$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Validasi Sederhana Hasil Simulasi terhadap Perhitungan Manual Satu Kedudukan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan protokol wajib verifikasi numerik dengan membandingkan hasil simulasi multibody pada satu posisi terpilih terhadap perhitungan tangan D'Alembert dan energi [S2][S4].</p>
  <details>
  <summary><h3>A. Pemilihan Satu Kedudukan Uji (Benchmark Position) yang Informatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pemilihan Satu Kedudukan Uji (Benchmark Position) yang Informatif&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih posisi sudut uji yang mudah dihitung manual sekaligus mampu menyingkap kesalahan arah gaya, tanda sudut, atau inersia.</p>
  <h4>Poin bahasan</h4><p>Hindari posisi simetris trivial (mis. $0^\circ$ atau $90^\circ$ di mana komponen $\sin/\cos$ menjadi nol dan menyembunyikan salah tanda); pilih sudut miring seperti $30^\circ$ atau $60^\circ$; gunakan titik saat kecepatan dan percepatan tidak nol [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik uji representatif $\theta^* \notin \{0^\circ, 90^\circ, 180^\circ, 270^\circ\}$ sehingga komponen proyeksi $x$ dan $y$ keduanya non-trivial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) periksa grafik keluaran simulasi; (2) pilih satu waktu $t^*$ saat kecepatan $\dot{\theta}$ dan percepatan $\ddot{\theta}$ terukur jelas; (3) catat semua koordinat $\mathbf{q}(t^*)$, kecepatan, percepatan, dan gaya sendi dari perangkat lunak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk engkol-peluncur ($\omega_2 = 10\text{ rad/s}$), sudut $\theta_2 = 60^\circ$ dipilih karena $\cos 60^\circ = 0{,}50$ dan $\sin 60^\circ = 0{,}866$ keduanya bernilai besar dan berbeda, sehingga kesalahan tukar $\sin/\cos$ langsung terbongkar. Latihan: Jelaskan mengapa $\theta_2 = 45^\circ$ kurang efektif untuk mendeteksi kesalahan tertukarnya fungsi $\sin$ dan $\cos$.</p>
  <h4>Batas Cakupan</h4><p>Validasi satu kedudukan bukan bukti menyeluruh atas semua rentang waktu; lengkapi dengan pengecekan kontinuitas Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pembuka bagi protokol verifikasi tangan di subbab 9B–9D.</p>
  <h4>Kesalahan umum</h4><p>Hanya memvalidasi model saat kecepatan nol (statis) sehingga kesalahan pada massa, inersia, dan suku sentripetal tak pernah terdeteksi.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Kinematik Manual: Posisi, Kecepatan, dan Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Verifikasi Kinematik Manual: Posisi, Kecepatan, dan Percepatan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung secara manual posisi, kecepatan, dan percepatan benda pada titik uji $\theta^*$ dan mencocokkannya dengan nilai simulasi.</p>
  <h4>Poin bahasan</h4><p>Persamaan penutupan vektor loop (vector loop closure) planar; proyeksi komponen $X$ dan $Y$; penghitungan galat relatif terhadap keluaran perangkat lunak [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif: $\varepsilon = \frac{|y_{\text{sim}} - y_{\text{manual}}|}{|y_{\text{manual}}|} \times 100\%$. Ambang lulus verifikasi kinematik ideal adalah $\varepsilon \lt 0{,}1\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit kinematik: (1) tulis ulang persamaan loop vektor untuk mekanisme; (2) hitung $(x_G, y_G, \theta)$ dan turunannya di $\theta^*$; (3) tabulasikan hasil manual vs simulasi; (4) selidiki bila $\varepsilon \ge 0{,}1\%$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\theta_2 = 60^\circ$ ($r = 0{,}05\text{ m}$, $\ell = 0{,}15\text{ m}$, $\omega_2 = 10\text{ rad/s}$), hasil exact analitis memberi $x_p = 0.1686\text{ m}$ dan $v_p = -0.5084\text{ m/s}$. Jika simulasi membaca $0{,}1685\text{ m}$, maka $\varepsilon = |0{,}1685 - 0{,}1686| / 0{,}1686 \times 100\% \approx 0{,}06\% \lt 0{,}1\%$ (LULUS). Latihan: Hitung galat relatif bila simulasi membaca $v_p = -0{,}480\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya diterapkan pada mekanisme planar 1-DoF sederhana agar hitungan tangan tetap praktis dan minim salah aljabar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak sebelum memeriksa gaya sendi (Bab 9C) karena percepatan yang salah pasti menghasilkan gaya yang salah.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda positif/negatif kecepatan ketika membandingkan magnitudo, sehingga salah arah gerak luput terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Dinamik Manual dengan Skema Benda Bebas D'Alembert</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Verifikasi Dinamik Manual dengan Skema Benda Bebas D'Alembert&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun ulang keseimbangan gaya-momen D'Alembert pada titik uji $\theta^*$ untuk memverifikasi gaya reaksi sendi dan torsi penggerak simulasi.</p>
  <h4>Poin bahasan</h4><p>Gaya inersia $-m_i\mathbf{a}_{Gi}$ dan kopel inersia $-I_{Gi}\ddot{\theta}_i$ yang ditempatkan di pusat massa $G_i$; sistem persamaan linier keseimbangan statik semu untuk gaya sendi [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan D'Alembert benda $i$: $\sum \mathbf{F}_{\text{ext}} + \sum \mathbf{R} - m_i\mathbf{a}_{Gi} = \mathbf{0}$ dan $\sum M_{G,\text{ext}} + \sum M_R - I_{Gi}\ddot{\theta}_i = 0$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit gaya: (1) gambar FBD tiap benda bergerak lengkap dengan vektor $-m\mathbf{a}_G$ dan $-I_G\ddot{\theta}$; (2) selesaikan keseimbangan dari benda ujung (paling sedikit tak diketahui) mundur ke engkol; (3) bandingkan $\mathbf{R}_k$ dan torsi input $\tau_d$ terhadap keluaran simulasi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada piston ($m_p = 1{,}0\text{ kg}$, $a_p = -3{,}33\text{ m/s}^2$, gaya gas $0$), gaya horizontal batang hubung harus bernilai $F_{34,x} = m_p a_p = -3{,}33\text{ N}$. Jika simulasi menunjukkan $-33{,}3\text{ N}$, terindikasi kesalahan faktor $10$ pada input massa. Latihan: Tentukan gaya normal dinding silinder bila sudut batang hubung $\phi = 16{,}78^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Validasi mengasumsikan model tanpa gesekan/kontak lunak; bila terdapat peredam kontak, pisahkan dulu pengujian tanpa kontak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan amplitudo gaya sendi sepanjang siklus pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda gaya inersia saat memindahkannya ke sisi kiri persamaan keseimbangan D'Alembert.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Kriteria Lulus/Gagal dan Pelacakan Akar Masalah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Tabel Kriteria Lulus/Gagal dan Pelacakan Akar Masalah&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks verifikasi terstruktur dan menelusuri sumber deviasi paling umum ketika hasil manual dan simulasi berselisih.</p>
  <h4>Poin bahasan</h4><p>Ambang toleransi galat: posisi ($\lt 0{,}1\%$), kecepatan/percepatan ($\lt 0{,}5\%$), gaya sendi/torsi ($\lt 1\%\text{–}2\%$); daftar akar masalah klasik (satuan, arah gravitasi, lokasi $G_i$, inersia) [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori deviasi: galat faktor $10^3$ (mm vs m atau g vs kg), faktor $9{,}81$ (gravitasi), faktor $2$ atau $\frac{1}{12}$ (momen inersia), serta beda tanda ($180^\circ$ sumbu lokal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur troubleshooting: (1) uji rasio $y_{\text{sim}} / y_{\text{manual}}$; (2) bila rasio mendekati $10^3$, periksa satuan; (3) bila negatif persis, periksa orientasi sendi/gravitasi; (4) bila selisih konstan, periksa berat sendiri benda; (5) ulangi simulasi setelah perbaikan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rasio torsi simulasi terhadap manual adalah $1{,}00 \times 10^3$ menandakan perangkat lunak mengekspor $\text{N}\cdot\text{mm}$ sedangkan pembaca mengira $\text{N}\cdot\text{m}$. Latihan: Diagnosa kemungkinan penyebab jika rasio massa benar tetapi rasio torsi inersia batang adalah $4{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Tabel kriteria ini berlaku untuk model benda kaku terkendala ideal; simulasi fleksibel/kontak memiliki toleransi berbeda.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai lembar periksa wajib dalam dokumentasi model Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengubah konstanta massa atau gravitasi secara sembarangan demi 'memaksa' angka simulasi cocok dengan hitungan manual yang belum dicek ulang.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Gerak Bebas Sederhana (Uji Jatuh dan Uji Ayun)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Validasi Gerak Bebas Sederhana (Uji Jatuh dan Uji Ayun)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang dua eksperimen virtual cepat (uji jatuh bebas dan uji ayun pendulum) untuk memverifikasi orientasi gravitasi dan skala waktu solver.</p>
  <h4>Poin bahasan</h4><p>Uji jatuh bebas 1 benda ($y(t) = y_0 - \frac{1}{2}gt^2$); uji ayun kecil ($T_n = 2\pi\sqrt{I_O/(mgd)}$); verifikasi sebelum seluruh sambungan mekanisme dipasang [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak jatuh dalam waktu $t = 0{,}5\text{ s}$ adalah $s = \frac{1}{2}(9{,}81)(0{,}5)^2 = 1{,}226\text{ m}$ dan kecepatan akhir $v = 4{,}905\text{ m/s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji singkat: (1) matikan driver dan lepas sementara satu benda; (2) jalankan $0{,}5\text{ s}$ simulasi; (3) bandingkan perpindahan terhadap $1{,}226\text{ m}$; (4) untuk benda berengsel, ukur periode satu ayunan kecil dan cocokkan dengan $T_n$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang seragam $L = 0{,}60\text{ m}$ yang digantung pada ujungnya ($I_O = 0.1800\text{ kg}\cdot\text{m}^2$, $d = 0{,}30\text{ m}$, $m = 1{,}5\text{ kg}$) memiliki periode $T_n = 2\pi\sqrt{0.1800/(1{,}5 \cdot 9{,}81 \cdot 0{,}30)} = 1.269\text{ s}$. Latihan: Prediksi periode bila engsel dipindah ke $0{,}15\text{ m}$ dari pusat massa.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai uji kewajaran pengaturan lingkungan (gravitasi, satuan, inersia), bukan pengganti validasi seluruh mekanisme.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan memberi kepercayaan penuh untuk mendeteksi kendala berlebih pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji dasar lingkungan hingga menghabiskan jam kerja mencari bug di persamaan sendi yang ternyata disebabkan arah sumbu gravitasi terbalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan Kendala Berlebih dalam Model Simulasi yang Mengunci Gerak Mekanisme</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan masalah paling umum dalam pemodelan mekanisme nyata di perangkat lunak multibody, yaitu kendala berlebih (overconstrained) yang membuat mekanisme terkunci atau gaya sendi menjadi tak tentu secara statik [S2][S4][S5].</p>
  <details>
  <summary><h3>A. Pengertian Kendala Redundan dan Mekanisme Terkunci</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengertian Kendala Redundan dan Mekanisme Terkunci&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan antara mekanisme terkunci penuh (struktur $M \le 0$) dan mekanisme dengan kendala redundan yang tetap bergerak tetapi memiliki gaya reaksi tak unik.</p>
  <h4>Poin bahasan</h4><p>Contoh pemasangan dua sendi revolute sejajar pada satu engsel lebar (2 kendala ekstra di planar atau 5 di 3D); konsekuensi rank-deficiency pada matriks Jacobian $\mathbf{\Phi}_{\mathbf{q}}$ [S2][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Defisit peringkat (rank deficiency): $r_d = m - \operatorname{rank}(\mathbf{\Phi}_{\mathbf{q}})$; jika $r_d \gt 0$, terdapat $r_d$ kendala berlebih dan solusi $\boldsymbol{\lambda}$ tidak unik [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) bandingkan mobilitas teoritis Grubler $M_{\text{Grubler}}$ terhadap gerak nyata $M_{\text{fisik}}$; (2) periksa laporan 'redundant constraints' dari solver; (3) telusuri loop tertutup tempat sendi sejenis dipasang ganda [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pintu dengan dua engsel putar (revolute) dalam model 3D memberikan $n = 2$, $j_1 = 2$ ($c = 5$ masing-masing), sehingga $M = 6(1) - 2(5) = -4$. Secara fisik pintu masih berputar ($1$ DoF), tetapi ada $5$ kendala redundan sehingga pembagian gaya aksial antar-engsel menjadi tak tentu dalam model benda kaku. Latihan: Hitung $M$ jika engsel bawah diganti sendi silinder (C, $c = 4$) dan engsel atas sendi bola (S, $c = 3$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada pemodelan benda kaku; pada benda nyata yang sedikit lentur, distribusi gaya antar-engsel dapat dihitung memakai FEA (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti syarat peringkat matriks Jacobian pada Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan redundant constraints di perangkat lunak selama animasi masih bergerak, lalu memakai angka gaya sendi yang secara matematis tidak unik.</p>
  </details>
  <details>
  <summary><h3>B. Konflik Sendi pada Mekanisme Planar yang Dimodelkan dalam Ruang 3D</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Konflik Sendi pada Mekanisme Planar yang Dimodelkan dalam Ruang 3D&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghindari jebakan paling sering saat mengimpor mekanisme planar 2D dari CAD ke solver multibody 3D.</p>
  <h4>Poin bahasan</h4><p>Empat batang planar yang dimodelkan 3D dengan empat sendi revolute menghasilkan $M = 6(3) - 4(5) = -2$ (terkunci atau 3 kendala redundan); solusi penggantian sendi menggunakan kombinasi R-S-S atau R-C-U [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mengubah empat batang 3D agar tidak berlebih kendala: gunakan 2 sendi revolute (pada engkol dan rocker), 1 sendi bola (S, $c=3$), dan 1 sendi universal (U, $c=4$), sehingga $M = 6(3) - (5+5+3+4) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan topologi 3D: (1) pastikan sumbu putar semua batang benar-benar sejajar sempurna; (2) periksa laporan redundant constraints; (3) relaksasi satu atau dua sendi batang penghubung dengan sendi S atau U sesuai derajat kebebasan yang memang tak diperlukan untuk menahan gaya di luar bidang [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti kedua sendi pada batang hubung dari R ($c=5$) menjadi S ($c=3$) memberi $M = 6(3) - (5+5+3+3) = 2$ (1 DoF gerak utama + 1 DoF putar batang hubung terhadap sumbunya sendiri). Salah satunya cukup diganti U ($c=4$) agar putaran lokal hilang dan $M = 1$. Latihan: Tentukan kombinasi sendi non-redundan untuk engkol-peluncur dalam ruang 3D.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pemodelan mekanisme rigid planar dalam perangkat lunak 3D.</p>
  <h4>Keterkaitan</h4><p>Sangat relevan saat pengguna mengekspor beban 3D menuju FEA pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan solver menghapus kendala redundan secara acak tanpa mengetahui sendi mana yang kehilangan kemampuan memikul beban aksial.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi Posisi Awal dan Penguncian Akibat Kesalahan Gambar CAD</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Toleransi Posisi Awal dan Penguncian Akibat Kesalahan Gambar CAD&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi kegagalan perakitan (assembly failure) yang disebabkan ketidaklurusan kecil sumbu engsel pada gambar CAD.</p>
  <h4>Poin bahasan</h4><p>Beda tipis sudut sumbu $0{,}1^\circ$ atau offset $0{,}5\text{ mm}$ sudah cukup mengunci model benda kaku yang kaku absolut; pentingnya presisi kendala mate/joint di CAD sebelum ekspor [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalignment sumbu engsel $\Delta\alpha = 0{,}2^\circ$ pada jarak $L = 0{,}50\text{ m}$ menciptakan penyimpangan ujung $\Delta y = L\sin\Delta\alpha \approx 1{,}75\text{ mm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) periksa seluruh kendala koaksial/paralel pada assembly CAD; (2) gunakan referensi bidang datum bersama; (3) uji gerak manual di CAD sebelum mengimpor ke solver MBD; (4) selaraskan sumbu koordinat sendi secara numerik jika diperlukan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pintu berengsel ganda dengan misalignment jarak sumbu $1{,}0\text{ mm}$ tidak akan mampu menutup pada simulasi rigid tanpa pelanggaran kendala yang gagal konvergen. Latihan: Jelaskan perbedaan dampak misalignment $1\text{ mm}$ pada engsel fisik (ada kelonggaran) versus engsel rigid ideal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis toleransi statistik GD&T secara formal (dibahas pada Gambar Teknik, CAD, dan Simulasi).</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian tak terpisahkan dari persiapan model simulasi pada Bab 5B dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar toleransi residu solver menjadi $10^{-2}\text{ m}$ demi 'memaksa' assembly cacat tetap berjalan.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Relaksasi Kendala Tanpa Mengorbankan Fisika Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Strategi Relaksasi Kendala Tanpa Mengorbankan Fisika Utama&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengganti atau merelaksasi kendala berlebih secara selektif sehingga model menjadi isostatik (tepat kendala) tanpa merusak jalur gaya utama.</p>
  <h4>Poin bahasan</h4><p>Prinsip jalur beban tunggal (single load path) pada sistem benda kaku; kapan memakai sendi planar (E), inline, atau bushing sangat kaku; verifikasi keseimbangan gaya setelah relaksasi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada model isostatik: $m = \operatorname{rank}(\mathbf{\Phi}_{\mathbf{q}}) = 3n_b - M_{\text{fisik}}$, sehingga solusi pengali Lagrange $\boldsymbol{\lambda} = (\mathbf{\Phi}_{\mathbf{q}}\mathbf{M}^{-1}\mathbf{\Phi}_{\mathbf{q}}^T)^{-1}(\dots)$ terjamin unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur relaksasi: (1) gambar ulang alur beban dominan; (2) identifikasi kendala sekunder yang menduplikasi kendala primer; (3) turunkan kelas sendi sekunder (mis. R $\to$ C atau R $\to$ S); (4) bandingkan ulang kurva kinematik dan torsi penggerak sebelum vs sesudah relaksasi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pintu dengan dua engsel, ubah engsel atas menjadi sendi revolute penahan berat aksial (R) dan engsel bawah menjadi sendi silinder (C) agar gaya aksial tidak tak tentu. Latihan: Evaluasi kembali pembagian gaya radial antara kedua engsel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Jika pembagian gaya aksial aktual di antara dua engsel sangat krusial bagi desain, gunakan bushing fleksibel berkoefisien kekakuan terukur atau beralih ke FEA.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman hubungan simulasi multibody dan FEA pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Merelaksasi sendi penggerak utama sehingga mekanisme kehilangan kontrol gerak dan meluncur bebas.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Pesan Diagnostik Solver tentang Singularitas dan Redundansi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Membaca Pesan Diagnostik Solver tentang Singularitas dan Redundansi&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan pesan kesalahan khas solver multibody ('singular matrix', 'redundant constraints removed', 'jacobian ill-conditioned') menjadi tindakan perbaikan konkret.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi tiga kelompok error solver: error topologi awal (redundant constraint), error posisi (assembly/locking failure), dan error numerik saat gerak (toggle/singular Jacobian) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Angka kondisi matriks Jacobian $\kappa(\mathbf{\Phi}_{\mathbf{q}}) = \sigma_{\max} / \sigma_{\min}$; nilai $\kappa \gt 10^8$ mengindikasikan kondisi hampir singular (ill-conditioned).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon keputusan error: (1) jika gagal di $t = 0$ $\to$ cek misalignment CAD dan tebakan awal; (2) jika muncul peringatan redundant $\to$ relaksasi sendi loop tertutup; (3) jika berhenti di tengah simulasi $\to$ cek titik mati mekanisme (toggle) atau benturan tanpa peredam [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pesan 'Redundant constraint equation removed at Joint_3_Rz' pada mekanisme empat batang 3D menunjukkan bahwa sumbu rotasi z sudah dibatasi oleh kombinasi sendi lain dan aman untuk direlaksasi menjadi sendi bola. Latihan: Susun langkah perbaikan bila muncul 'Singular Jacobian at t = 1.42 s' pada engkol-peluncur.</p>
  <h4>Batas Cakupan</h4><p>Istilah pesan error bersifat umum lintas perangkat lunak komersial dan sumber terbuka (seperti ADAMS, Motion, atau MBDyn).</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar periksa pemecahan masalah saat menjalankan studi kasus pada Bab 12 dan Bab 19F.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol abaikan (ignore warning) berulang kali hingga menerima gaya reaksi bernilai ribuan kiloNewton yang tidak realistis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hubungan Simulasi Multibody dengan Analisis Gaya Buku 56 dan FEA Buku 23</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan pembagian peran yang jelas antara perhitungan gaya mekanisme klasik (Buku 56), simulasi dinamika multibody (Buku 58), dan analisis elemen hingga/FEA (Buku 23) dalam alur desain mesin terintegrasi [S1][S4].</p>
  <details>
  <summary><h3>A. Pembagian Peran Tiga Lapis Analisis Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pembagian Peran Tiga Lapis Analisis Mekanik&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menempatkan kapan memakai analisis gaya analitis, simulasi multibody (MBD), dan analisis elemen hingga (FEA) pada proyek desain.</p>
  <h4>Poin bahasan</h4><p>Perbedaan keluaran utama: MBD menghasilkan sejarah waktu gerak dan gaya reaksi sendi global; FEA menghasilkan distribusi tegangan, regangan, dan defleksi lokal; metode Buku 56 menyediakan solusi analitis mekanisme dasar [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Alur sekuensial satu arah: $\text{Buku 56 (estimasi tangan)} \to \text{Buku 58 (MBD sistem)} \to \text{Buku 23 (FEA komponen)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) gunakan Buku 56 untuk mekanisme 1-DoF sederhana saat perancangan konsep awal; (2) gunakan Buku 58 bila ada banyak benda, profil motor berubah-ubah, atau butuh sejarah beban satu siklus; (3) kirim beban puncak dari Buku 58 ke Buku 23 untuk mengecek faktor keamanan material [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lengan ekskavator kecil, MBD menghitung gaya silinder dan gaya pin bahu saat menggali tanah; FEA kemudian memakai gaya pin puncak itu untuk mencari konsentrasi tegangan di sekitar lubang pin. Latihan: Tentukan tahap mana yang bertanggung jawab memverifikasi tegangan von Mises pada batang hubung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas co-simulation dua arah (flexible multibody dynamics / FMBD) yang menggabungkan MBD dan FEA secara simultan [S1].</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan terhadap Buku 23 dan Buku 56 sekaligus menyiapkan konteks ekspor beban Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memodelkan seluruh mekanisme engkol-peluncur bergerak dalam FEA statik tunggal untuk menghemat waktu, padahal mengabaikan gaya inersia dinamis.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga Konsistensi Asumsi Antar Buku 56, Buku 58, dan Buku 23</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menjaga Konsistensi Asumsi Antar Buku 56, Buku 58, dan Buku 23&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan daftar asumsi utama (massa, inersia, gesekan, arah gaya) saat berpindah dari hitungan tangan ke simulasi MBD lalu ke FEA.</p>
  <h4>Poin bahasan</h4><p>Risiko putus rantai asumsi (missing load path); penyelarasan sistem koordinat global-lokal; pengecekan ulang massa total antar tiga tahap analisis [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Invariant neraca gaya saat handoff: $\sum \mathbf{F}_{\text{MBD}}(t^*) = \sum \mathbf{F}_{\text{FEA, reaksi}}$ dan momen resultante harus cocok dalam selisih numerik $\lt 1\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar selaras 4 butir: (1) pastikan densitas dan massa benda identik; (2) cocokkan lokasi pusat massa $G_i$; (3) selaraskan sumbu lokal benda di MBD dengan orientasi mesh di FEA; (4) verifikasi gravitasi tidak terhitung dua kali [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat mengekspor beban pin dari Buku 58 ke Buku 23, jika percepatan gravitasi sudah termasuk dalam gaya reaksi MBD namun gravitasi juga diaktifkan ulang di FEA tanpa memperhitungkan percepatan inersia, maka keseimbangan benda bebas rusak. Latihan: Sebutkan dua perbedaan hasil apabila seorang analis memakai baja ($7850\text{ kg/m}^3$) di MBD namun aluminium ($2700\text{ kg/m}^3$) di FEA.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konsistensi handoff satu arah; prosedur meshing dan tipe elemen FEA tetap menjadi domain Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan tata kelola data sebelum ekspor beban pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai gaya puncak dari tiap sendi pada waktu $t$ yang berbeda lalu menerapkannya bersamaan ke satu model statik FEA.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Analisis Gaya Buku 56 Lebih Unggul dari Simulasi MBD</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kapan Analisis Gaya Buku 56 Lebih Unggul dari Simulasi MBD&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali situasi ketika persamaan tertutup Buku 56 memberikan wawasan desain lebih cepat dan minim kesalahan dibanding membangun model MBD.</p>
  <h4>Poin bahasan</h4><p>Studi mekanisme empat batang atau engkol-peluncur standar; kebutuhan ekspresi simbolik untuk memahami pengaruh rasio $r/\ell$; verifikasi cepat di ruang rapat [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk engkol-peluncur standar ($\lambda = r/\ell$), rasio percepatan puncak harmonik kedua terhadap primer adalah langsung $\lambda = r/\ell$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria cepat: (1) jika $n \le 4$ benda, planar, tanpa kontak rumit, gunakan rumus Buku 56; (2) bangun model MBD hanya bila geometri berulang, ada profil gerak kompleks, atau perlu animasi gangguan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menentukan bahwa memperpanjang batang hubung dari $r/\ell = 0{,}33$ ke $0{,}20$ langsung menekan percepatan harmonik kedua sebesar $39\%$ cukup dilakukan dengan satu baris rumus Buku 56 dalam hitungan detik. Latihan: Berikan satu contoh kasus lain yang lebih cepat diselesaikan dengan hitungan tangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menduplikasi derivasi poligon gaya atau superposisi Buku 56; hanya merujuknya sebagai tolok ukur.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan keputusan berhenti simulasi pada Bab 19F.</p>
  <h4>Kesalahan umum</h4><p>Memakai perangkat lunak MBD berat selama berjam-jam hanya untuk memeriksa satu gaya statik engkol sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Antarmuka Beban dari MBD ke Model Elemen Hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyiapkan Antarmuka Beban dari MBD ke Model Elemen Hingga&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami konsep pelepasan keseimbangan (inertia relief) saat memindahkan gaya dinamis dari MBD ke analisis komponen tunggal di FEA.</p>
  <h4>Poin bahasan</h4><p>Komponen bergerak yang tidak bertumpu statis; perlunya menyertakan gaya inersia $-m\mathbf{a}_G$ dan $-I_G\ddot{\theta}$ agar komponen berada dalam keseimbangan semu (D'Alembert) di dalam FEA [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan ekspor komponen $i$ pada waktu $t^*$: $\sum \mathbf{R}_{\text{sendi}}(t^*) + m_i\mathbf{g} - m_i\mathbf{a}_{Gi}(t^*) = \mathbf{0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konseptual handoff: (1) pilih waktu beban puncak $t^*$; (2) ekspor seluruh gaya dan momen sendi yang menempel di benda $i$; (3) ekspor vektor percepatan linier $\mathbf{a}_{Gi}(t^*)$ dan sudut $\ddot{\theta}_i(t^*)$ ke koordinat lokal benda; (4) verifikasi gaya reaksi tumpuan semu FEA mendekati nol [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang hubung yang sedang melayang berkecepatan tinggi tidak memiliki tumpuan diam; di FEA, gaya pin kiri ($+500\text{ N}$), pin kanan ($-420\text{ N}$), dan gaya inersia ($-80\text{ N}$) harus berjumlah tepat nol agar model tidak bergeser tak terhingga. Latihan: Jelaskan apa yang terjadi bila analis lupa menyertakan gaya inersia $-80\text{ N}$ tersebut.</p>
  <h4>Batas Cakupan</h4><p>Prosedur klik-menu ekspor spesifik per perangkat lunak tidak dicakup karena bergantung pada vendor.</p>
  <h4>Keterkaitan</h4><p>Merupakan dasar teoritis dari prosedur praktis ekspor beban pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengekspor hanya gaya sendi pada satu lubang pin sambil memasang tumpuan jepit tetap (fixed support) tak realistis di lubang pin lainnya.</p>
  </details>
  <details>
  <summary><h3>E. Studi Pemetaan Alur Kerja Rekayasa Terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Studi Pemetaan Alur Kerja Rekayasa Terintegrasi&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun diagram alir proyek sederhana yang mengintegrasikan perhitungan konsep, simulasi MBD, validasi manual, dan penyerahan beban ke tim FEA.</p>
  <h4>Poin bahasan</h4><p>Gerbang tinjauan desain (design gate); dokumen spesifikasi beban; penelusuran ulang (traceability) bila dimensi diubah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks ketertelusuran sederhana: $(\text{ID Komponen},\; t^*,\; \mathbf{R}_{\text{lokal}},\; \mathbf{a}_G,\; \text{Status Validasi Bab 9})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur 5 gerbang: (1) konsep & Buku 56; (2) model MBD kinematik (Bab 5); (3) model MBD dinamik (Bab 6); (4) validasi manual satu kedudukan (Bab 9); (5) paket beban FEA (Bab 14) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika revisi desain mempertebal lengan angkut sebesar $20\%$, massa naik $20\%$ sehingga Gerbang 3–5 wajib diulang agar tim FEA tidak memakai gaya lama yang lebih kecil. Latihan: Tulis tiga metrik kunci yang wajib tercantum di lembar serah terima dari tim MBD ke tim FEA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen siklus hidup produk (PLM) enterprise.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan naratif menuju simulasi terpadu pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyebarkan file beban ke tim analisis struktur tanpa keterangan waktu $t^*$ atau status apakah gesekan telah aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Penutup: Simulasi Lengan Pengangkut dan Engkol Peluncur dalam Satu Paket Perangkat Lunak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan dua studi proyek simulasi lengkap dari penyiapan geometri hingga pembacaan hasil (lengan pengangkut material dan engkol-peluncur) dengan alur kerja portabel lintas paket perangkat lunak multibody [S2][S4].</p>
  <details>
  <summary><h3>A. Arsitektur Proyek Studi 1: Lengan Pengangkut Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Arsitektur Proyek Studi 1: Lengan Pengangkut Material&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang setup lengkap simulasi dinamik untuk lengan pengangkut satu derajat kebebasan bermuatan diskrit.</p>
  <h4>Poin bahasan</h4><p>Definisi parameter geometri, massa lengan ($m_{\text{arm}}$), panjang ($L$), massa muatan ($m_{\text{load}}$), sendi revolute ke rangka, gravitasi, dan torsi angkat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $m_{\text{arm}} = 6.0\text{ kg}$, $L = 0.80\text{ m}$, dan $m_{\text{load}} = 12.0\text{ kg}$, inersia massa total terhadap engsel bahu adalah $I_O = \frac{1}{3}m_{\text{arm}}L^2 + m_{\text{load}}L^2 = 1.280 + 7.680 = 8.960\text{ kg}\cdot\text{m}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah setup: (1) buat rangka ground dan lengan; (2) pasang sendi revolute di bahu; (3) tempatkan massa muatan di ujung lengan; (4) aktifkan gravitasi $-9{,}81\text{ m/s}^2$; (5) pasang driver sudut atau torsi angkat; (6) jalankan durasi $2\text{ s}$ dengan $\Delta t = 0{,}005\text{ s}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat lengan berada tepat mendatar ($\theta = 0^\circ$) dan dipercepat ke atas $\alpha = 1.2\text{ rad/s}^2$, torsi angkat total yang dibutuhkan adalah $\tau = (m_{\text{arm}}L/2 + m_{\text{load}}L)g + I_O\alpha = 128.47\text{ N}\cdot\text{m}$. Latihan: Hitung penurunan torsi angkat ketika lengan telah naik ke $\theta = 60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Lengan dimodelkan sebagai satu batang kaku tunggal; aktuator hidrolik diwakili oleh torsi langsung pada engsel bahu.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan pemodelan beban Bab 8 dengan setup dinamik Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan inersia titik massa muatan $m_{\text{load}}L^2$ saat memasang muatan sebagai benda terpisah atau menempelnya di ujung.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Proyek Studi 2: Mekanisme Engkol-Peluncur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Arsitektur Proyek Studi 2: Mekanisme Engkol-Peluncur&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyiapkan model simulasi engkol-peluncur planar dalam perangkat lunak dengan pemeriksaan bebas kendala berlebih.</p>
  <h4>Poin bahasan</h4><p>Definisi 3 benda bergerak (engkol, batang hubung, peluncur), 3 sendi revolute, 1 sendi prismatic, penggerak kecepatan konstan engkol, dan beban gaya gas/tekan opsional pada piston [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Mobilitas planar $M = 3(4-1) - 2(4) = 1$. Parameter acuan: $r = 0{,}04\text{ m}$, $\ell = 0{,}16\text{ m}$ ($\lambda = r/\ell = 0{,}25$), $\omega_2 = 50\text{ rad/s}$, massa piston $m_p = 0{,}8\text{ kg}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah setup: (1) posisikan titik awal engkol pada $\theta_2 = 0^\circ$; (2) pasang sendi R-R-R-P (atau padanan 3D bebas redundan Bab 10B); (3) terapkan driver $\omega_2 = 50\text{ rad/s}$; (4) jalankan minimal dua putaran penuh ($T = 2\pi/50 \approx 0{,}1257\text{ s}$ per putaran) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada durasi $0{,}26\text{ s}$ dengan $\Delta t = 0{,}001\text{ s}$, diperoleh $260$ titik sampel (sekitar $126$ titik per putaran) yang sangat halus untuk membaca puncak percepatan piston. Latihan: Tentukan jumlah titik sampel per putaran bila $\omega_2$ dinaikkan menjadi $100\text{ rad/s}$ dengan $\Delta t$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Gaya tekanan gas pembakaran tidak dimodelkan detail; fokus pada dinamika inersia mekanisme murni.</p>
  <h4>Keterkaitan</h4><p>Menjadi dataset uji langsung bagi perbandingan D'Alembert pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai langkah waktu terlalu besar (mis. $\Delta t = 0{,}02\text{ s}$ untuk putaran $0{,}126\text{ s}$) sehingga satu putaran hanya terwakili $6$ titik.</p>
  </details>
  <details>
  <summary><h3>C. Eksekusi Simulasi, Pengumpulan Data, dan Plot Keluaran Inti</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Eksekusi Simulasi, Pengumpulan Data, dan Plot Keluaran Inti&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih variabel keluaran paling bermakna dan menyajikannya dalam grafik waktu yang terbaca jelas.</p>
  <h4>Poin bahasan</h4><p>Keluarga grafik wajib: posisi/sudut terhadap waktu, kecepatan/percepatan, torsi penggerak, dan komponen/resultan gaya reaksi setiap sendi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga metrik wajib per studi: nilai puncak absolut $\max|y(t)|$, waktu terjadinya $t_{\max}$, dan nilai RMS untuk beban siklik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengambilan data: (1) aktifkan probe/sensor pada engsel utama dan ujung gerak; (2) ekspor tabel CSV dengan header bersatuan SI; (3) periksa tidak ada nilai `NaN` atau lonjakan di luar nalar; (4) simpan plot resolusi tinggi untuk laporan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada studi engkol-peluncur, grafik gaya pin piston $F_{34,x}(t)$ harus menunjukkan periodisitas tepat setiap $0{,}1257\text{ s}$, dengan puncak terbesar di titik mati atas ($\theta_2 = 0^\circ, 360^\circ$). Latihan: Sebutkan dua grafik tambahan yang wajib diperiksa untuk studi lengan pengangkut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pasca-pemrosesan frekuensi FFT (dibahas pada rumpun Getaran Mekanik).</p>
  <h4>Keterkaitan</h4><p>Menghasilkan berkas data CSV yang dipakai ulang di Bab 13, Bab 14, dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya memotret tampilan layar animasi 3D tanpa mengekspor angka gaya reaksi dan waktu puncaknya.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Silang Dua Studi terhadap Hitungan Energi dan Titik Mati</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Verifikasi Silang Dua Studi terhadap Hitungan Energi dan Titik Mati&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan verifikasi cepat pada kedua studi kasus segera setelah grafik keluaran diperoleh.</p>
  <h4>Poin bahasan</h4><p>Pengecekan kesimetrian puncak gaya engkol-peluncur antara setengah siklus maju dan mundur; pengecekan daya mekanik input sama dengan laju perubahan energi total pada lengan pengangkut [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca daya sesaat: $P_{\text{in}}(t) = \tau_d(t)\,\omega_d(t) = \frac{d}{dt}(T + V) + P_{\text{rugi}}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji silang: (1) cek kesimetrian gaya engkol-peluncur terhadap $\theta_2 = 180^\circ$; (2) bandingkan torsi lengan pada saat berhenti di $\theta = 0^\circ$ dengan berat statisnya; (3) cek integral daya $W = \int \tau_d\omega_d\,dt$ terhadap kenaikan energi potensial muatan $\Delta V = m_{\text{load}} g \Delta h$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lengan pengangkut, menaikkan muatan $12\text{ kg}$ dan lengan $6\text{ kg}$ (pusat massa di $0{,}40\text{ m}$) dari mendatar ke vertikal ($90^\circ$) membutuhkan kerja gravitasi $\Delta V = (12 \cdot 0{,}80 + 6 \cdot 0{,}40)(9{,}81) = 117.72\text{ J}$. Latihan: Jika gerakan berhenti diam di atas, berapa seharusnya nilai $\int \tau_d\omega_d\,dt$ tanpa gesekan?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi daya mengasumsikan penggerak ideal tanpa rugi-rugi gearbox.</p>
  <h4>Keterkaitan</h4><p>Memperkuat protokol validasi Bab 9 dalam konteks dua proyek lengkap.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan simulasi lengan pengangkut meski kerja input motor lebih kecil dari perubahan energi potensial gravitasi yang terjadi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Kompleksitas Dua Studi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Ringkasan Perbandingan Kompleksitas Dua Studi&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan kebutuhan pemodelan, waktu hitung, dan potensi kesalahan antara studi loop terbuka (lengan) dan loop tertutup (engkol-peluncur).</p>
  <h4>Poin bahasan</h4><p>Perbedaan derajat kekendalaan (terbuka vs tertutup); sensitivitas terhadap misalignment CAD; risiko kendala berlebih dan titik mati [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan struktur: lengan angkut ($n_b = 1$, $m = 2$, tanpa loop tertutup) versus engkol-peluncur ($n_b = 3$, $m = 8$, $1$ loop tertutup).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi pelajaran: (1) bandingkan jumlah pesan warning solver; (2) bandingkan sensitivitas terhadap $\Delta t$; (3) susun tabel pelajaran kunci bagi mekanisme industri yang akan dimodelkan selanjutnya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engkol-peluncur (loop tertutup) sangat sensitif terhadap posisi awal assembly dan membutuhkan penggerak tepat satu sumbu, sedangkan lengan pengangkut (loop terbuka) hampir tidak pernah mengalami locking tetapi sangat peka terhadap ketepatan lokasi pusat massa beban. Latihan: Tentukan jenis loop pada mekanisme ekskavator dan mekanisme wiper mobil.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan dua arsitektur dasar sebagai representasi kelas mekanisme.</p>
  <h4>Keterkaitan</h4><p>Menutup studi pembangunan model sebelum memasuki perbandingan gaya D'Alembert pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teknik setup mekanisme rantai terbuka pasti berjalan lancar tanpa modifikasi pada mekanisme loop tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Membandingkan Amplitudo Gaya Sendi Simulasi versus Hitungan D'Alembert</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan kuantitatif terpandu untuk membandingkan amplitudo gaya reaksi sendi hasil simulasi engkol-peluncur dan lengan pengangkut terhadap perhitungan tangan D'Alembert [S4][S5].</p>
  <details>
  <summary><h3>A. Perhitungan Amplitudo Gaya Inersia Piston di Titik Mati Atas dan Bawah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Perhitungan Amplitudo Gaya Inersia Piston di Titik Mati Atas dan Bawah&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung secara manual gaya inersia puncak piston di TDC ($0^\circ$) dan BDC ($180^\circ$) sebagai patokan amplitudo simulasi.</p>
  <h4>Poin bahasan</h4><p>Pendekatan percepatan harmonik primer dan sekunder piston; asimetri gaya antara TDC dan BDC akibat rasio $\lambda = r/\ell$; pembacaan amplitudo pada grafik waktu [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan percepatan piston: $a_p(\theta) \approx -r\omega^2(\cos\theta + \lambda\cos 2\theta)$. Pada TDC ($\theta = 0^\circ$): $|a_p| = r\omega^2(1 + \lambda)$. Pada BDC ($\theta = 180^\circ$): $|a_p| = r\omega^2(1 - \lambda)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) hitung $r\omega^2$ dalam $\text{m/s}^2$; (2) evaluasi $|F_{\text{TDC}}|$ dan $|F_{\text{BDC}}|$ untuk massa piston $m_p$; (3) baca nilai puncak maksimum dan minimum pada kurva simulasi; (4) hitung persentase selisih kedua amplitudo [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $m_p = 0.8\text{ kg}$, $r = 0.04\text{ m}$, $\ell = 0.16\text{ m}$ ($\lambda = 0{,}25$), $\omega = 50\text{ rad/s}$: di TDC $|F_p| = 100.0\text{ N}$, sedangkan di BDC $|F_p| = 60.0\text{ N}$ (selisih asimetri $40\text{ N}$). Latihan: Bandingkan bila rasio diperkecil menjadi $\lambda = 0{,}20$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan massa batang hubung pada hitungan cepat; untuk perbandingan penuh gunakan subbab 13B.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan dataset studi engkol-peluncur dari Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus harmonik sederhana $m_p r \omega^2$ saja sehingga mengharapkan puncak TDC dan BDC bernilai sama besar.</p>
  </details>
  <details>
  <summary><h3>B. Memasukkan Kontribusi Massa Batang Hubung (Lumped Mass Approximation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Memasukkan Kontribusi Massa Batang Hubung (Lumped Mass Approximation)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperbaiki taksiran D'Alembert manual dengan membagi massa batang hubung ke ujung piston dan ujung engkol.</p>
  <h4>Poin bahasan</h4><p>Metode dua massa ekuivalen (reciprocating vs rotating mass); syarat kesetaraan massa total dan pusat massa; batas akurasi metode terhadap simulasi benda kaku penuh [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian massa batang hubung ($m_3$) dengan pusat massa berjarak $a$ dari engkol dan $b$ dari piston ($a + b = \ell$): $m_{3,p} = m_3 \frac{a}{\ell}$ (translasi piston) dan $m_{3,c} = m_3 \frac{b}{\ell}$ (rotasi engkol) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi manual: (1) bagi $m_3$ ke kedua ujung sendi; (2) tambahkan $m_{3,p}$ ke massa piston $m_p$; (3) hitung ulang gaya puncak TDC dan BDC; (4) bandingkan selisih terhadap hasil simulasi penuh (tanpa lumped mass) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika batang hubung $m_3 = 0{,}60\text{ kg}$ memiliki pusat massa di tengah ($a/\ell = 0{,}50$), maka $m_{3,p} = 0{,}30\text{ kg}$. Massa resiprokal total menjadi $0{,}80 + 0{,}30 = 1{,}10\text{ kg}$, sehingga gaya TDC naik dari $100{,}0\text{ N}$ ke $137{,}5\text{ N}$. Latihan: Jelaskan sumber selisih kecil ($\sim 1\text{–}3\%$) yang mungkin tersisa dibanding simulasi kaku penuh (perbedaan momen inersia $I_{G3}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan lumped mass hanya tepat untuk gaya translasi utama dan bukan untuk torsi kopel inersia eksak.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca menjelaskan selisih kecil antara buku teks dasar dan hasil solver modern pada Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan seluruh massa batang hubung $100\%$ ke massa piston sehingga gaya puncak terlalu besar secara berlebihan.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan Gaya Normal Dinding Silinder dan Beban Pin Tengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Membandingkan Gaya Normal Dinding Silinder dan Beban Pin Tengah&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguji amplitudo gaya normal piston ($F_N$) pada dinding silinder yang berubah tanda dua kali setiap putaran.</p>
  <h4>Poin bahasan</h4><p>Geometri sudut batang hubung $\phi$; hubungan $F_N = F_{34,x}\tan\phi$; titik di mana $F_N$ mendekati puncak (sekitar $\theta_2 \approx 70^\circ\text{–}80^\circ$ dan $280^\circ\text{–}290^\circ$) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sin\phi = \lambda\sin\theta_2$, dan gaya normal dinding (tanpa tekanan gas): $F_N(\theta_2) \approx m_{p,\text{eff}}\,a_p(\theta_2)\,\tan\phi(\theta_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) evaluasi $a_p$ dan $\phi$ pada $\theta_2 = 30^\circ, 60^\circ, 90^\circ$; (2) hitung $F_N$ manual pada ketiga sudut tersebut; (3) cocokkan kurva terhadap grafik gaya reaksi sendi prismatic di perangkat lunak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\theta_2 = 60^\circ$ ($\lambda = 0{,}25$, $\omega = 50\text{ rad/s}$, $r = 0{,}04\text{ m}$), $\phi = \arcsin(0{,}25\cdot 0{,}866) = 12{,}50^\circ$, $a_p \approx -37{,}5\text{ m/s}^2$, sehingga untuk $m_p = 0{,}8\text{ kg}$, $|F_N| \approx 0{,}8(37{,}5)\tan(12{,}50^\circ) = 6{,}65\text{ N}$. Latihan: Buktikan bahwa di titik mati atas ($\theta_2 = 0^\circ$), $F_N = 0$ tepat meskipun percepatan piston maksimum.</p>
  <h4>Batas Cakupan</h4><p>Gesekan dinding silinder dinonaktifkan saat pengujian perbandingan murni ini.</p>
  <h4>Keterkaitan</h4><p>Memeriksa komponen tegak lurus sendi prismatic yang sering terlewat pada validasi satu arah.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya samping dinding silinder mencapai puncak di titik mati atas (padahal $\phi = 0^\circ$).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Diskrepansi Amplitudo: Kapan Selisih Berasal dari Inersia vs Numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Analisis Diskrepansi Amplitudo: Kapan Selisih Berasal dari Inersia vs Numerik&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendiagnosis apakah selisih amplitudo ($\gt 3\%$) berasal dari penyederhanaan model manual atau kesalahan input/numerik di perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Daftar penyebab sistematis: perbedaan inersia rotasi $I_{G3}$, lokasi pusat massa batang hubung tidak tepat di tengah, penyaring frekuensi (filter) pada plot, atau langkah waktu terlalu besar yang 'memotong' puncak [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konvergensi puncak: $\Delta F_{\text{grid}} = |F_{\max}(\Delta t/2) - F_{\max}(\Delta t)| / F_{\max}(\Delta t/2) \lt 0{,}5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis: (1) periksa apakah puncak grafik simulasi terpancung karena $\Delta t$ jarang; (2) periksa kembali apakah simulasi menyertakan gravitasi sementara hitungan tangan mengabaikannya; (3) periksa apakah $I_{G3}$ di MBD cocok dengan asumsi lumped mass; (4) catat semua sumber deviasi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada putaran $50\text{ rad/s}$, gravitasi $m_p g = 7{,}85\text{ N}$ adalah $7{,}85\%$ dari gaya TDC $100\text{ N}$; jika sumbu silinder vertikal dan hitungan tangan lupa gravitasi, akan muncul selisih konsisten sebesar $\pm 7{,}85\text{ N}$. Latihan: Rancang uji cepat untuk memisahkan kontribusi gravitasi dari kontribusi inersia di perangkat lunak.</p>
  <h4>Batas Cakupan</h4><p>Menekankan diagnostik praktis tingkat insinyur desain tanpa statistik inferensial kompleks.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kriteria toleransi Bab 9D dan menjadi bukti audit pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan solver sebagai 'tidak akurat' padahal hitungan manual sendiri mengabaikan berat komponen dan inersia rotasi.</p>
  </details>
  <details>
  <summary><h3>E. Lembar Kerja Rekonsiliasi Gaya Sendi (D'Alembert vs Simulasi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Lembar Kerja Rekonsiliasi Gaya Sendi (D'Alembert vs Simulasi)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengisi tabel rekonsiliasi formal yang siap dilampirkan sebagai bukti validasi teknis.</p>
  <h4>Poin bahasan</h4><p>Format kolom standar: Lokasi Sendi, Sudut/Waktu Uji, Komponen Manual ($\text{N}$), Komponen Simulasi ($\text{N}$), Selisih Absolut, Galat Relatif ($\text{\%}$), Status (Lulus/Tinjau) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat tanda tangan rekonsiliasi: seluruh baris uji kritis memiliki galat $\lt 2\%$ (atau penjelasan tertulis alasan beda pemodelan seperti kontribusi $I_{G3}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengisian: (1) pilih minimal 3 titik uji (TDC, mid-stroke $60^\circ$, BDC); (2) isi gaya $R_x, R_y$, dan torsi driver $\tau_d$; (3) hitung persentase galat; (4) arsipkan bersama file model MBD [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tabel rekonsiliasi 6 baris untuk engkol-peluncur memverifikasi $F_{34,x}$ di $0^\circ$ ($100{,}0$ vs $99{,}8\text{ N}$, $0{,}2\%$), $F_N$ di $60^\circ$ ($6{,}65$ vs $6{,}69\text{ N}$, $0{,}6\%$), dan $F_{34,x}$ di $180^\circ$ ($60{,}0$ vs $59{,}9\text{ N}$, $0{,}17\%$). Latihan: Tambahkan baris untuk torsi penggerak engkol $\tau_2$ pada $\theta_2 = 60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku sebagai lembar periksa model pengantar; standar sertifikasi dirgantara/otomotif memerlukan protokol verifikasi lebih ketat.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan sebagai lampiran wajib pada Bab 16 (Dokumentasi Model).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan lembar kerja tanpa mencantumkan nama versi file simulasi yang diuji sehingga sulit ditelusuri kembali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Ekspor Hasil Simulasi sebagai Beban untuk Analisis Komponen Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengekspor sejarah gaya sendi dari simulasi multibody menjadi paket beban terstruktur bagi analisis kekuatan komponen secara sekilas (bukan tutorial FEA mendalam) [S4].</p>
  <details>
  <summary><h3>A. Memilih Timestamp Beban Kritis dari Sejarah Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Memilih Timestamp Beban Kritis dari Sejarah Waktu&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyeleksi beberapa waktu kritis ($t^*$) yang mewakili kondisi beban paling berat tanpa mengekspor ribuan frame yang tidak perlu.</p>
  <h4>Poin bahasan</h4><p>Identifikasi puncak resultan gaya $\|\mathbf{R}\|_{\max}$, puncak momen lentur/torsi, dan arah ekstrem (bolak-balik maksimum-minimum untuk pemeriksaan kelelahan kasar) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan titik kritis: $\mathcal{T}^* = \{\arg\max_t R_k(t),\; \arg\max_t |\tau_d(t)|,\; \arg\max_t F_{\text{kontak}}(t)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) periksa kurva seluruh sendi pada benda target; (2) tandai waktu saat masing-masing sendi memuncak; (3) ambil maksimal $2$–$4$ kasus beban (load cases) representatif; (4) catat semua komponen vektor gaya secara serentak pada tiap timestamp tersebut [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lengan angkut, kasus beban 1 diambil saat awal pengangkatan ($t = 0{,}20\text{ s}$, percepatan dan torsi maksimum) dan kasus beban 2 saat lengan mendatar penuh ($t = 1{,}10\text{ s}$, momen gravitasi maksimum). Latihan: Mengapa mengekspor hanya satu gaya maksimum tanpa pasangan gaya sendi lain pada waktu yang sama adalah kesalahan fatal?</p>
  <h4>Batas Cakupan</h4><p>Pendekatan berbasis timestamp statik-ekivalen; analisis spektrum kelelahan acak (PSD/rainflow) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemetaan alur kerja Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur komponen $F_x$ maksimum dari $t = 0{,}1\text{ s}$ dengan $F_y$ maksimum dari $t = 0{,}8\text{ s}$ menjadi satu beban palsu yang tak pernah terjadi bersamaan.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi Gaya Sendi dari Kerangka Global ke Kerangka Lokal Komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Transformasi Gaya Sendi dari Kerangka Global ke Kerangka Lokal Komponen&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memutar vektor gaya sendi global hasil simulasi ke sumbu lokal benda agar selaras dengan arah sumbu komponen saat dianalisis.</p>
  <h4>Poin bahasan</h4><p>Penggunaan transpos matriks rotasi planar $\mathbf{A}^T(\theta_i)$ untuk memperoleh komponen aksial (sepanjang batang) dan geser (tegak lurus batang) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{R}' = \mathbf{A}^T(\theta_i)\mathbf{R} = \begin{bmatrix} \cos\theta_i & \sin\theta_i \\ -\sin\theta_i & \cos\theta_i \end{bmatrix} \begin{bmatrix} R_x \\ R_y \end{bmatrix}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah transformasi: (1) catat sudut orientasi benda $\theta_i(t^*)$ terhadap sumbu global $X$; (2) kalikan $\mathbf{A}^T(\theta_i)$ dengan vektor $\mathbf{R}(t^*)$; (3) periksa apakah magnitudo tetap kekal ($\|\mathbf{R}'\| = \|\mathbf{R}\|$) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang hubung miring $\theta_i = 30^\circ$ menerima gaya global $\mathbf{R} = [300,\; 100]^T\text{ N}$. Gaya lokal menjadi $R_x' = 300(0{,}866) + 100(0{,}5) = 309{,}8\text{ N}$ (aksial) dan $R_y' = -300(0{,}5) + 100(0{,}866) = -63{,}4\text{ N}$ (geser). Cek norma: $\sqrt{309{,}8^2 + (-63{,}4)^2} = 316{,}2\text{ N} = \sqrt{300^2 + 100^2}$. Latihan: Transformasikan ulang jika $\theta_i = -60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas transformasi 2D; prinsip sama berlaku untuk matriks arah kosinus 3D $3\times 3$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali aljabar transformasi Bab 1D dalam konteks pasca-proses.</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai matriks transpos $\mathbf{A}^T$ dan malah memakai $\mathbf{A}(\theta_i)$ sehingga gaya terputar ke arah dua kali lipat sudutnya.</p>
  </details>
  <details>
  <summary><h3>C. Format Tabel Paket Beban (Load Table) yang Siap Pakai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Format Tabel Paket Beban (Load Table) yang Siap Pakai&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tabel ekspor CSV/Markdown ringkas yang berisi semua informasi yang diperlukan tim analisis komponen.</p>
  <h4>Poin bahasan</h4><p>Kolom esensial: Load Case ID, Waktu $t^*$ ($\text{s}$), Nama Sendi/Titik Tangkap, $F_x', F_y', F_z'$ ($\text{N}$), $M_x', M_y', M_z'$ ($\text{N}\cdot\text{m}$), dan Percepatan Inersia ($\mathbf{a}_G, \ddot{\theta}$) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi tanda eksplisit wajib tertera di header: 'Gaya bekerja PADA komponen target dalam kerangka lokal benda'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist paket beban: (1) cantumkan satuan SI pada tiap header; (2) nyatakan apakah aksi atau reaksi yang ditulis; (3) sertakan gambar kecil penomoran titik pin dan arah sumbu lokal; (4) simpan sumber file MBD beserta versi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baris load table untuk pin A lengan angkut: `LC1 | t=0.20s | Pin_A | Fx'=-120 N | Fy'=450 N | Mz'=0 N·m | aGx=-0.5 m/s² | aGy=1.2 m/s²`. Latihan: Rancang header tabel serupa untuk batang hubung engkol-peluncur pada dua kasus beban.</p>
  <h4>Batas Cakupan</h4><p>Format tabel bersifat netral vendor agar mudah diimpor manual ke spreadsheet maupun preprocessor FEA.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian lampiran wajib dokumentasi model Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengirim angka gaya positif/negatif tanpa gambar penunjuk arah sumbu lokal komponen.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Awal Tegangan Lentur/Aksial dari Beban Ekspor (Sanity Check)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Estimasi Awal Tegangan Lentur/Aksial dari Beban Ekspor (Sanity Check)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan pemeriksaan cepat orde besar tegangan menggunakan rumus kekuatan bahan dasar sebelum membuka perangkat lunak FEA.</p>
  <h4>Poin bahasan</h4><p>Taksiran kasar momen lentur $M = F\cdot L$ dan tegangan normal $\sigma = M y / I + F_{\text{aksial}}/A$ untuk mendeteksi beban tak masuk akal atau komponen yang jelas terlalu tipis [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk balok kantilever sederhana panjang $L$ yang menerima beban ujung $F$: $M_{\max} = F L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah sanity check: (1) pakai gaya lokal hasil ekspor Bab 14B; (2) hitung momen lentur kasar dan tegangan normal nominal; (3) bandingkan dengan tegangan luluh material ($\sigma_y$ baja karbon $\approx 250\text{ MPa}$); (4) bila tegangan awal sudah $5\times$ melampaui $\sigma_y$, periksa kembali apakah gaya ekspor terlalu besar atau penampang perlu diubah sebelum FEA [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gaya pin $F = 450\text{ N}$ di ujung lengan sepanjang $L = 0.35\text{ m}$ menimbulkan momen lentur kasar $M = 157.5\text{ N}\cdot\text{m}$. Pada penampang persegi padat $20\text{ mm} \times 40\text{ mm}$ ($S = bh^2/6 = 5{,}33 \times 10^{-6}\text{ m}^3$), tegangan lentur nominal $\sigma \approx 29.5\text{ MPa}$ (aman terhadap baja $250\text{ MPa}$). Latihan: Prediksi tegangan bila ketebalan diperkecil setengahnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pemeriksaan orde besar (sekilas); konsentrasi tegangan di sekitar lubang pin dan kelelahan wajib diselesaikan di FEA (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Menghindari pemborosan waktu menjalankan FEA pada desain yang secara kasar sudah jelas gagal.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan desain aman hanya dari tegangan nominal tanpa mengecek konsentrasi tegangan di sekitar lubang pin.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Keseimbangan Beban Ekspor Sebelum Diserahkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Verifikasi Keseimbangan Beban Ekspor Sebelum Diserahkan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa paket gaya ekspor yang dikirim ke tim lain benar-benar setimbang secara Newton-Euler.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan jumlah gaya ekspor + berat sendiri + gaya inersia = 0 pada benda yang dianalisis; pemeriksaan jumlah momen terhadap pusat massa = 0 [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Residu keseimbangan ekspor: $\mathbf{r}_F = \sum \mathbf{F}_{\text{ekspor}} + m\mathbf{g} - m\mathbf{a}_G$; target lulus $\|\mathbf{r}_F\| / \max|\mathbf{F}| \lt 0{,}01$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tutup paket: (1) masukkan baris tabel ke spreadsheet sederhana; (2) jumlahkan semua komponen gaya dan momen; (3) jika residu besar, cek apakah ada satu gaya sendi, pegas, atau gravitasi yang terlewat saat ekspor; (4) tanda tangani lembar handoff [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila jumlah komponen $F_y'$ menghasilkan sisa $+117{,}7\text{ N}$ pada benda bermassa $12\text{ kg}$, hal itu persis sama dengan berat benda $12 \times 9{,}81 = 117{,}72\text{ N}$ yang lupa dicantumkan. Latihan: Diagnosa kemungkinan sumber jika selisih momen tersisa $15\text{ N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada komponen tunggal tanpa deformasi besar.</p>
  <h4>Keterkaitan</h4><p>Menutup rantai handoff MBD ke FEA yang diperkenalkan sejak Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan beban ekspor yang belum dicek keseimbangannya sehingga tim FEA harus menebak arah beban yang hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Penalaan Langkah Waktu Simulasi untuk Mekanisme Berbenturan Cepat Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberi panduan praktis tingkat pengantar untuk memilih dan menala langkah waktu (\Delta t$) serta toleransi numerik pada mekanisme yang memuat peristiwa tumbukan atau kontak cepat [S1][S2].</p>
  <details>
  <summary><h3>A. Skala Waktu Gerak Global vs Skala Waktu Benturan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Skala Waktu Gerak Global vs Skala Waktu Benturan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan durasi siklus mekanisme global terhadap durasi kontak benturan yang jauh lebih singkat.</p>
  <h4>Poin bahasan</h4><p>Rasio skala waktu (stiffness ratio): siklus mekanisme ($\sim 1\text{ s}$) versus kontak baja-baja ($\sim 10^{-4}$–$10^{-3}\text{ s}$); risiko 'melompati' objek (tunneling) bila $\Delta t$ terlalu besar [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi pulsa kontak elastis linier sederhana (setengah sinus): $T_c = \pi\sqrt{m_{\text{eff}} / k_c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi awal: (1) taksir massa efektif $m_{\text{eff}}$ dan kekakuan kontak $k_c$; (2) hitung $T_c$; (3) tetapkan langkah waktu minimum selama kontak sekitar $\Delta t_c \le T_c / 20$ hingga $T_c / 30$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Massa $m = 2.0\text{ kg}$ menumbuk stopper berkekakuan $k_c = 2e+05\text{ N/m}$ memiliki frekuensi lokal $\omega_n = 316.2\text{ rad/s}$ dan durasi kontak $T_c = 9.93\text{ ms}$. Agar kurva gaya kontak terekam mulus, gunakan $\Delta t \le T_c / 30 \approx 0.331\text{ ms}$ ($3{,}3 \times 10^{-4}\text{ s}$). Latihan: Berapa $T_c$ jika kekakuan dinaikkan $100\times$ lipat?</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini bersifat orde besar untuk mekanisme pengantar; perambatan gelombang kejut elastis tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemodelan kontak penalti dari Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Memakai langkah waktu tetap $0{,}01\text{ s}$ untuk tumbukan $3\text{ ms}$ sehingga benda menembus stopper tanpa pernah terdeteksi.</p>
  </details>
  <details>
  <summary><h3>B. Langkah Waktu Tetap (Fixed Step) vs Langkah Waktu Adaptif (Variable Step)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Langkah Waktu Tetap (Fixed Step) vs Langkah Waktu Adaptif (Variable Step)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan integrator adaptif yang otomatis memperkecil $\Delta t$ saat benturan dan memperbesarnya saat gerak bebas.</p>
  <h4>Poin bahasan</h4><p>Perbedaan efisiensi fixed-step versus variable-step (error-controlled); pengaturan parameter `max step size`, `min step size`, dan `output interval` (jangan dicampur dengan langkah hitung internal) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kontrol galat lokal: $|\hat{e}_n| \le \text{ATOL} + \text{RTOL} \cdot |y_n|$, dengan $\text{RTOL}$ toleransi relatif (tipikal $10^{-5}$ hingga $10^{-6}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi pengaturan: (1) aktifkan solver adaptif; (2) kunci `max step size` cukup kecil agar kontak pertama tak terlompati; (3) biarkan solver mengecilkan $\Delta t$ secara otomatis saat benturan; (4) bedakan interval penyimpanan grafik dari langkah hitung internal [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada simulasi pintu jatuh yang membanting kusen setelah $1{,}2\text{ s}$, solver adaptif menghitung dengan $\Delta t \approx 0{,}005\text{ s}$ selama ayunan bebas lalu otomatis turun ke $10^{-5}\text{ s}$ tepat saat pintu menghantam stopper karet. Latihan: Jelaskan mengapa mengatur `output interval` terlalu kasar membuat puncak gaya kontak tidak tampak di grafik meskipun solver telah menghitungnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail algoritma kontrol langkah PI/PID internal solver.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep integrator eksplisit/implisit dari Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memperhalus `output interval` grafik otomatis meningkatkan akurasi numerik solver.</p>
  </details>
  <details>
  <summary><h3>C. Uji Konvergensi Langkah Waktu Tiga Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Uji Konvergensi Langkah Waktu Tiga Tingkat&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan protokol uji tiga tingkat ($\Delta t$, $\Delta t/2$, $\Delta t/4$) untuk membuktikan bahwa puncak gaya benturan tidak lagi bergantung pada pilihan $\Delta t$.</p>
  <h4>Poin bahasan</h4><p>Pengertian independensi grid waktu (time-step independence); perbandingan bentuk pulsa gaya kontak dan nilai puncak; kapan iterasi dipersempit dapat dihentikan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria konvergensi praktis: $\frac{|F_{\text{peak}}(\Delta t/2) - F_{\text{peak}}(\Delta t)|}{F_{\text{peak}}(\Delta t/2)} \lt 2\%$ (untuk kontak cepat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji 3 tingkat: (1) jalankan dengan $\Delta t_1$ acuan dan catat $F_{\text{peak},1}$; (2) ulangi dengan $\Delta t_2 = \Delta t_1/2$; (3) jika deviasi masih $\gt 2\%$, ulangi dengan $\Delta t_3 = \Delta t_1/4$; (4) pilih langkah terbesar yang sudah memenuhi kriteria agar waktu hitung efisien [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah simulasi pengait pegas memberikan gaya puncak $185\text{ N}$ pada $\Delta t = 1\text{ ms}$, $212\text{ N}$ pada $0{,}5\text{ ms}$ (beda $12{,}7\%$), dan $214\text{ N}$ pada $0{,}25\text{ ms}$ (beda $0{,}9\%$). Maka $\Delta t = 0{,}5\text{ ms}$ sudah memadai secara praktis. Latihan: Mengapa kurva puncak cenderung naik dulu sebelum mendatar saat $\Delta t$ diperkecil?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi numerik; tidak menggantikan verifikasi nilai kekakuan kontak $k_c$ terhadap eksperimen nyata.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian wajib protokol QA untuk model kontak di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan nilai $\Delta t$ secara acak tanpa mencatat tabel perbandingan perubahan puncak gaya.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Gejala Osilasi Numerik (Ringing) Setelah Kontak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menangani Gejala Osilasi Numerik (Ringing) Setelah Kontak&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali osilasi berfrekuensi tinggi yang muncul tepat setelah peristiwa benturan dan mengatasinya tanpa merusak fisika utama.</p>
  <h4>Poin bahasan</h4><p>Membedakan osilasi fisik asli (getaran pantulan) versus osilasi numerik akibat redaman terlalu kecil, kekakuan $k_c$ kelewat tinggi, atau toleransi terlalu longgar; peranan peredaman numerik ringan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda ringing numerik: frekuensi osilasi berubah saat $\Delta t$ diubah, atau energi kinetik pasca-kontak melampaui energi pra-kontak ($e_{\text{sim}} \gt 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) cek uji kekekalan/penurunan energi melewati tumbukan; (2) perketat toleransi $\text{RTOL}$ (mis. dari $10^{-3}$ ke $10^{-6}$); (3) perhalus nilai kekakuan kontak $k_c$ ke tingkat wajar; (4) tambahkan redaman kontak $c_c$ kecil bila osilasi muncul akibat kontak tanpa redaman [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika bola baja yang jatuh membanting lantai menunjukkan kecepatan pantul $10\%$ lebih cepat dari kecepatan datang ($e = 1{,}10$), itu adalah ketidakstabilan numerik yang melanggar hukum termodinamika, bukan fisika nyata. Latihan: Sebutkan dua parameter solver yang sebaiknya diperiksa terlebih dahulu bila gejala ini muncul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik filtering sinyal pasca-proses secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas numerik Bab 3E dengan model kontak Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan filter low-pass berat untuk menyembunyikan ringing numerik agar grafik tampak halus tanpa memperbaiki akar masalah solver.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Integrasi Eksplisit Berdurasi Pendek vs FEA Eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kapan Memilih Integrasi Eksplisit Berdurasi Pendek vs FEA Eksplisit&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghentikan penalaan MBD yang tidak efisien bila peristiwa tumbukan melibatkan gelombang tegangan atau deformasi plastis besar.</p>
  <h4>Poin bahasan</h4><p>Batasan praktis kecepatan benturan tinggi (mis. tabrakan kendaraan, penempaan logam); perbandingan waktu komputasi dan fidelity model [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator peralihan: durasi kontak $\lt 0{,}1\text{ ms}$ disertai deformasi permanen lokal atau kebutuhan peta retak/tegangan kejut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar putus: (1) untuk kontak stopper mekanisme kecepatan rendah ($v \lt 5\text{ m/s}$, elastis), MBD dengan $\Delta t$ terukur cukup; (2) untuk impak kecepatan tinggi atau deformasi plastis, alihkan ke FEA eksplisit [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gerbang ayun yang menyentuh bantalan karet pada $0{,}8\text{ m/s}$ sangat cocok disimulasikan dalam MBD. Sebaliknya, uji tabrak bumper mobil pada $15\text{ m/s}$ yang melibatkan tekukan pelat besar wajib memakai FEA eksplisit. Latihan: Klasifikasikan kasus jatuh palu kecil pada landasan baja elastis.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi panduan pemilahan skala masalah tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keputusan batas penggunaan simulasi pada Bab 17 dan Bab 19F.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan berhari-hari menala langkah waktu MBD untuk peristiwa impak yang secara fisik menuntut deformasi plastis elemen hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Dokumentasi Asumsi Model Simulasi agar Dapat Diulang Orang Lain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan standar dokumentasi reproducibility model multibody agar setiap insinyur lain dapat mengulang, mengaudit, dan memodifikasi simulasi tanpa menebak asumsi tersembunyi [S2][S4].</p>
  <details>
  <summary><h3>A. Anatomi Lembar Spesifikasi Model (Model Spec Sheet)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Anatomi Lembar Spesifikasi Model (Model Spec Sheet)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun satu halaman ringkas berisi identitas model, versi perangkat lunak, satuan, gravitasi, dan tujuan simulasi.</p>
  <h4>Poin bahasan</h4><p>Metadata wajib: judul, nomor revisi, penulis, tanggal, nama & versi perangkat lunak solver, sistem satuan (SI), arah vektor gravitasi, dan batasan cakupan model [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Template kunci: $\text{ModelID} + \text{Versi} + \text{Solver} + \text{Satuan} + \text{Datum Global}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengisian: (1) catat nama file CAD sumber beserta revisinya; (2) tulis orientasi sumbu $(X,Y,Z)$ dan nilai $(g_x, g_y, g_z)$; (3) nyatakan tegas apakah gesekan, kelonggaran, dan lenturan diaktifkan atau diabaikan; (4) simpan di folder yang sama dengan berkas simulasi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `MBD-Loader-v1.2 | Solver: Implisit BDF | Satuan: m-kg-s-N | Gravitasi: [0, -9.81, 0] m/s² | Gesekan sendi: OFF | Kontak stopper: ON (k=1e5 N/m)`. Latihan: Lengkapi metadata ini untuk model engkol-peluncur Bab 12B.</p>
  <h4>Batas Cakupan</h4><p>Bersifat praktis untuk tim teknik kecil hingga menengah; bukan sistem manajemen mutu ISO 9001 penuh.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh parameter yang dimasukkan sejak Bab 1 hingga Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyimpan file simulasi dengan nama `final_beneran_v2.bin` tanpa satu baris pun catatan asumsi atau versi.</p>
  </details>
  <details>
  <summary><h3>B. Log Daftar Asumsi dan Justifikasi Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Log Daftar Asumsi dan Justifikasi Rekayasa&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencatat setiap penyederhanaan model beserta alasan teknis mengapa penyederhanaan tersebut diterima atau berisiko.</p>
  <h4>Poin bahasan</h4><p>Tabel asumsi 4 kolom: Asumsi yang Dipakai, Alasan/Dasar, Dampak Bila Melanggar, dan Rencana Verifikasi/Rujukan (mis. FEA atau uji fisik) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh asumsi klasik: 'Benda dianggap kaku' ($\delta/L \lt 10^{-3}$), 'Sendi tanpa kelonggaran', 'Torsi motor konstan ideal'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencatatan: (1) kumpulkan semua asumsi dari tahap sketsa hingga solver; (2) kelompokkan menjadi asumsi geometri, material/inersia, gaya/kontak, dan numerik; (3) tandai asumsi paling berisiko (high sensitivity) agar mudah ditinjau atasan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baris log asumsi: `Gesekan pin diabaikan | Estimasi awal Mf/tau = 1% (Bab 7D) | Torsi motor sedikit lebih rendah (underestimate) | Verifikasi ulang jika beban naik >2x`. Latihan: Tulis satu baris log asumsi untuk pengabaian hambatan udara pada lengan pengangkut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen FMEA keselamatan penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung transparansi batas model pada Bab 17 dan Bab 19F.</p>
  <h4>Kesalahan umum</h4><p>Menulis asumsi dengan kalimat kabur seperti 'dibuat standar saja' tanpa nilai ambang atau alasan yang bisa diuji.</p>
  </details>
  <details>
  <summary><h3>C. Pencatatan Parameter Solver dan Konfigurasi Numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pencatatan Parameter Solver dan Konfigurasi Numerik&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merekam seluruh pengaturan numerik sehingga orang lain memperoleh grafik dan puncak gaya yang identik saat menekan tombol jalankan.</p>
  <h4>Poin bahasan</h4><p>Jenis integrator, langkah waktu maksimum/minimum, toleransi `RTOL`/`ATOL`, stabilisasi Baumgarte (bila ada), serta kondisi awal posisi dan kecepatan ($\mathbf{q}_0, \dot{\mathbf{q}}_0$) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Reproducibility menuntut kesamaan vektor keadaan awal $\mathbf{y}(0) = [\mathbf{q}_0^T, \dot{\mathbf{q}}_0^T]^T$ dan seluruh parameter integrasi $\mathbf{p}_{\text{solver}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist parameter numerik: (1) catat nama integrator persis seperti tertulis di software; (2) salin nilai `dt_max`, `dt_min`, `RTOL`, `ATOL`; (3) catat metode kontak dan konstanta $k_c, c_c$; (4) sertakan tangkapan layar pengaturan solver sebagai arsip tambahan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seorang rekan menjalankan file yang sama namun menggunakan default `dt_max = 0.05 s` alih-alih `0.001 s` akibat tidak terdokumentasi, puncak gaya benturan dapat meleset $40\%$. Latihan: Daftar 5 parameter solver minimum yang wajib dicatat untuk simulasi berbenturan.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan spesifik vendor diungkapkan secara konseptual agar berlaku lintas perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menutup kebutuhan parameter hasil penalaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka default perangkat lunak bersifat tetap lintas versi software atau antar komputer rekan kerja.</p>
  </details>
  <details>
  <summary><h3>D. Menyertakan Bukti Validasi dan Arsip Hasil Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyertakan Bukti Validasi dan Arsip Hasil Uji&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melampirkan ringkasan validasi (uji jatuh, uji energi, rekonsiliasi D'Alembert) langsung ke dalam paket dokumentasi.</p>
  <h4>Poin bahasan</h4><p>Kumpulan bukti wajib: hasil uji kekekalan energi (Bab 6E), rekonsiliasi satu kedudukan D'Alembert (Bab 9 & 13E), dan hasil uji konvergensi langkah waktu (Bab 15C) [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Status paket model: `TERVERIFIKASI` hanya jika ketiga bukti kuantitatif tersebut dilampirkan lengkap dengan galat terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur paket arsip: (1) buat satu folder `03_Validasi`; (2) simpan spreadsheet rekonsiliasi dan gambar grafik energi/konvergensi; (3) cantumkan nomor versi model pada setiap grafik; (4) tulis simpulan singkat 'layak untuk estimasi beban konsep / belum untuk sertifikasi' [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket dokumentasi menyertakan tabel `Galat Energi = 0.18%`, `Galat TDC D'Alembert = 0.20%`, dan `Beda Grid dt/2 vs dt = 0.9%` sehingga peninjau langsung yakin model tidak cacat input. Latihan: Tentukan bukti mana yang harus diperbarui apabila panjang engkol diubah $10\%$.</p>
  <h4>Batas Cakupan</h4><p>Bukan laporan sertifikasi resmi pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keluaran verifikasi dari Bab 6E, 9D, 13E, dan 15C.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan grafik cantik hasil akhir saja tanpa menyimpan bukti bahwa model telah melewati validasi dasar.</p>
  </details>
  <details>
  <summary><h3>E. Struktur Folder Arsip dan Konvensi Penamaan Revisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Struktur Folder Arsip dan Konvensi Penamaan Revisi&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan struktur folder sederhana agar model, data masukan, skrip, dan hasil ekspor tetap rapi untuk kolaborasi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan berkas mentah CAD, model simulasi, data hasil CSV, dan laporan dokumentasi; aturan penamaan semantik `PROYEK_KOMPONEN_vX.Y_YYYYMMDD` [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur baku: `01_Input_CAD/`, `02_Model_MBD/`, `03_Validasi/`, `04_Output_CSV/`, `05_Laporan/`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah rapikan proyek: (1) jangan pernah menimpa file versi yang sudah dikirim ke tim FEA; (2) naikkan versi minor (`v1.1`) untuk perubahan parameter solver, versi mayor (`v2.0`) untuk perubahan geometri/massa; (3) simpan catatan perubahan (`CHANGELOG.md`) singkat [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `LOADER_MBD_v2.0_20261223` jelas memisahkan perubahan desain lengan baru dari revisi parameter langkah waktu `LOADER_MBD_v1.1_20261220`. Latihan: Beri nama yang benar saat mengubah kekakuan pegas pintu dari $18$ ke $22\text{ N}\cdot\text{m/rad}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem Git LFS atau repositori PDM kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keteraturan aset sebelum membahas batas benda kaku pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaruh puluhan file CSV, CAD, dan laporan PDF dalam satu folder datar tanpa penanda tanggal atau versi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas Benda Kaku untuk Batang Lentur dan Sambungan Berkelonggaran Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua realitas mekanik paling sering melanggar asumsi benda kaku ideal—yaitu kelenturan batang (defleksi elastis) dan kelonggaran sendi (joint clearance)—beserta indikator kuantitatif kapan model kaku mulai tidak sah [S1][S4].</p>
  <details>
  <summary><h3>A. Indikator Kelenturan Batang: Kapan Defleksi Mengubah Kinematika</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Indikator Kelenturan Batang: Kapan Defleksi Mengubah Kinematika&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan defleksi ujung batang akibat beban puncak hasil simulasi MBD dan menilai apakah asumsi benda kaku masih layak.</p>
  <h4>Poin bahasan</h4><p>Rumus defleksi balok kantilever dan tumpuan sederhana sebagai uji cepat; perbandingan rasio $\delta_{\max}/L$; efek pergeseran titik tangkap gaya akibat lenturan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi ujung balok kantilever seragam: $\delta = \frac{FL^3}{3EI}$, dengan $E$ modulus elastisitas ($\text{Pa}$) dan $I = \frac{bh^3}{12}$ momen inersia penampang ($\text{m}^4$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) ambil beban lentur puncak $F$ dari keluaran MBD; (2) hitung taksiran $\delta$; (3) evaluasi $\delta/L$ dan bandingkan $\delta$ dengan jarak bebas (clearance) mekanisme; (4) jika $\delta/L \gt 0{,}005$ atau mendekati jarak bebas mekanisme, tandai sebagai kandidat batang lentur [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan baja pipih ($L = 0.50\text{ m}$, $b = 0{,}02\text{ m}$, $h = 0{,}01\text{ m}$, $E = 200\text{ GPa}$) menerima beban ujung $F = 150\text{ N}$ mengalami defleksi $\delta = 18.75\text{ mm}$, sehingga $\delta/L = 0.0375$ ($3{,}75\%$). Asumsi kaku mulai tidak akurat untuk penentuan posisi presisi! Latihan: Hitung defleksi jika tinggi penampang $h$ digandakan menjadi $0{,}02\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan teori balok statik Euler-Bernoulli sederhana; getaran lentur dinamis kontinu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas kriteria awal benda kaku dari Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen berbahan baja selalu kaku sempurna padahal geometri tipis dan panjang memiliki nilai $I$ sangat kecil.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Kelonggaran Sendi (Joint Clearance) terhadap Lonjakan Gaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Dampak Kelonggaran Sendi (Joint Clearance) terhadap Lonjakan Gaya&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa kelonggaran kecil di lubang pin menyebabkan tumbukan mikro berulang dan lonjakan gaya puncak melebihi model ideal.</p>
  <h4>Poin bahasan</h4><p>Kehilangan kontak sementara saat gaya sendi melewati nol (force reversal); benturan pin terhadap dinding bushing; perbedaan antara kelonggaran radial $c_r$ dan backlash roda gigi [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kelonggaran radial sendi revolute: $c_r = R_{\text{bushing}} - R_{\text{pin}}$ (tipikal mekanisme umum $0{,}05$–$0{,}5\text{ mm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi risiko: (1) periksa grafik komponen gaya sendi $R_x(t), R_y(t)$ apakah sering memotong nol; (2) perhatikan apakah terdapat perubahan percepatan mendadak saat gaya berbalik arah; (3) jika ya, tandai bahwa gaya puncak aktual di pin berpotensi lebih tinggi dari prediksi sendi ideal [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engkol-peluncur memiliki pembalikan arah gaya di dekat titik mati dan tengah langkah; pada kecepatan tinggi, kelonggaran $0{,}2\text{ mm}$ dapat menyebabkan pin menghantam sisi lubang dan memicu suara ketukan serta gaya kejut singkat hingga $1{,}5\times$–$2\times$ gaya ideal. Latihan: Mengapa mekanisme dengan beban gravitasi satu arah konstan jauh lebih tahan terhadap efek ketukan kelonggaran?</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kontak silinder-pin kelonggaran penuh (yang membutuhkan model Lankarani-Nikravesh kompleks).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pembahasan batas kontak sederhana Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Menjamin umur lelah pin hanya berdasarkan gaya halus dari sendi ideal tanpa mempertimbangkan potensi beban kejut akibat kelonggaran.</p>
  </details>
  <details>
  <summary><h3>C. Penyederhanaan Batang Lentur dengan Metode Pseudo-Rigid-Body (PRB)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penyederhanaan Batang Lentur dengan Metode Pseudo-Rigid-Body (PRB)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenal konsep model pseudo-rigid-body sebagai jembatan sederhana untuk mendekati batang lentur di dalam solver benda kaku.</p>
  <h4>Poin bahasan</h4><p>Memotong satu batang panjang menjadi dua segmen kaku yang dihubungkan sendi revolute dan pegas torsi ekuivalen ($k_t$); keuntungan praktis tanpa harus beralih ke solver fleksibel penuh [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk balok kantilever dibagi di tengah dengan kekakuan ekuivalen sederhana: $k_t \approx \gamma K_\Theta \frac{EI}{L}$ (orde besar $\sim 2EI/L$ untuk pendekatan kasar dua segmen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aproksimasi kasar: (1) bagi batang menjadi 2–3 segmen kaku; (2) pasang sendi revolute berpegas torsi di titik tengah; (3) periksa defleksi statik ujung terhadap rumus $\frac{FL^3}{3EI}$ untuk menala $k_t$; (4) jalankan simulasi dinamik untuk melihat pengaruh fleksibilitas kasar terhadap getaran ujung [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan pemindah yang sedikit membal saat berhenti tiba-tiba dapat didekati dengan 2 batang kaku + pegas torsi di tengah agar perancang dapat melihat orde frekuensi goyangan ujung lengan. Latihan: Sebutkan keterbatasan utama model 2-segmen dibanding analisis elemen hingga fleksibel.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pengenalan konseptual metode PRB; tidak menurunkan koefisien kekakuan presisi Howell.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan pegas torsi Bab 6C dengan keterbatasan benda kaku.</p>
  <h4>Kesalahan umum</h4><p>Menganggap model 2-segmen berpegas mampu menggantikan analisis modus getar tinggi dan tegangan lentur lokal.</p>
  </details>
  <details>
  <summary><h3>D. Peran Kekakuan Struktur Rangka dan Bantalan pada Hasil Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Peran Kekakuan Struktur Rangka dan Bantalan pada Hasil Nyata&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengingat bahwa rangka mesin (ground) dan bantalan nyata tidak pernah memiliki kekakuan tak terhingga seperti definisi model ideal.</p>
  <h4>Poin bahasan</h4><p>Efek defleksi dudukan motor dan poros terhadap ketidaklurusan (misalignment) saat berbeban; perbedaan gaya ukur sel beban nyata vs prediksi rangka kaku [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan seri sistem: $\frac{1}{k_{\text{tot}}} = \frac{1}{k_{\text{batang}}} + \frac{1}{k_{\text{bantalan}}} + \frac{1}{k_{\text{rangka}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan praktis: (1) tanyakan apakah rangka terbuat dari pelat tipis yang mudah bergetar; (2) catat bahwa kelenturan rangka umumnya memperpanjang durasi benturan dan menurunkan frekuensi alami terukur dibanding simulasi kaku; (3) beri margin keamanan bila pengujian prototipe belum tersedia [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kekakuan batang $10^7\text{ N/m}$ namun dudukan rangka hanya $2 \times 10^6\text{ N/m}$, maka kekakuan total sistem $k_{\text{tot}} = 1{,}67 \times 10^6\text{ N/m}$ didominasi oleh rangka yang lebih lunak, bukan batangnya. Latihan: Hitung pengaruh kekakuan seri bila bantalan juga memiliki kekakuan $5 \times 10^6\text{ N/m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa panduan kehati-hatian desain; detail kekakuan bantalan gelinding ada di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas pemodelan sebelum keputusan stop-simulasi pada Bab 19F.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan frekuensi getaran terukur pada prototipe fisik sama persis hingga dua desimal dengan model benda kaku berangka mutlak.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keputusan: Tetap Rigid, PRB, atau Pindah ke Flexible Multibody</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Matriks Keputusan: Tetap Rigid, PRB, atau Pindah ke Flexible Multibody&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih tingkat kompleksitas pemodelan yang paling proporsional sesuai target presisi proyek.</p>
  <h4>Poin bahasan</h4><p>Tiga tingkatan fidelity: Rigid MBD (cepat, gaya global), PRB/lumped (sedang, efek lentur dominan orde 1), dan Flexible MBD/FEA (berat, tegangan & modus getar tinggi) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter penentu: rasio $\delta/L$, keberadaan kelonggaran signifikan, serta frekuensi kerja terhadap frekuensi alami struktur pertama ($\omega_{\text{kerja}} / \omega_{n,1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan: (1) jika $\delta/L \lt 0{,}001$ dan $\omega_{\text{kerja}} \lt 0{,}2\omega_{n,1}$ $\to$ Rigid MBD; (2) jika butuh goyangan awal ujung lengan $\to$ PRB; (3) jika tegangan dinamis, resonansi, atau getaran tinggi menentukan kegagalan $\to$ Flexible MBD/FEA [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk engkol mesin tempa berdinding tebal putaran rendah, Rigid MBD sudah cukup tepat. Untuk lengan robot pengecat panjang ramping berkecepatan tinggi, pemodelan fleksibel diperlukan agar presisi ujung terjaga. Latihan: Tentukan tingkat pemodelan ideal bagi engsel pintu lemari rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada keputusan strategis rekayasa, bukan tutorial software flexible multibody.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan ilmiah bagi diskusi penghentian simulasi pada Bab 19F.</p>
  <h4>Kesalahan umum</h4><p>Selalu melompat ke pemodelan fleksibel termahal sejak hari pertama proyek ketika dimensi dasar bahkan belum stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penyajian Hasil Simulasi sebagai Animasi yang Dapat Diperiksa Ulang Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembuatan animasi dan visualisasi teknis mekanisme yang informatif, jujur secara skala, dan mudah diperiksa ulang oleh rekan teknik maupun pengambil keputusan [S4].</p>
  <details>
  <summary><h3>A. Prinsip Animasi Teknis vs Animasi Presentasi Kosmetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Prinsip Animasi Teknis vs Animasi Presentasi Kosmetik&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan animasi untuk pemeriksaan rekayasa (engineering review) dari animasi pemasaran yang sering menyamarkan cacat kinematik.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan sudut pandang ortogonal/isometrik stabil tanpa kamera bergerak liar; skala waktu nyata (real-time 1:1) versus slow-motion berlabel; transparansi warna untuk melihat sendi dalam [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor skala waktu pemutaran: $s_t = T_{\text{video}} / T_{\text{fisik}}$ (mis. $s_t = 10\times$ berarti $1\text{ s}$ simulasi diputar dalam $10\text{ s}$ video).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist animasi review: (1) gunakan kamera tetap (fixed view) agar gerak mudah dibandingkan; (2) tampilkan grid/skala ukuran fisik; (3) beri label rasio kecepatan putar (mis. `0.2x Slow Motion`); (4) aktifkan jejak lintasan (trace) titik kritis [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada simulasi engkol-peluncur berputar $50\text{ rad/s}$ ($8\text{ putaran/detik}$), video real-time akan tampak kabur; dengan label `0.05x (5% Real-Time)`, satu putaran berlangsung $2{,}5\text{ s}$ sehingga gerak batang hubung dan posisi titik mati teramati jelas. Latihan: Sebutkan dua elemen visual yang harus dimatikan agar perhatian peninjau fokus pada pin sendi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik rendering fotorealistik, pencahayaan sinematik, atau penyuntingan video komersial.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kurva lintasan dari Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan kecepatan pemutaran sehingga penonton mengira mekanisme lambat dan halus padahal aslinya bergerak sangat cepat dan berhentak.</p>
  </details>
  <details>
  <summary><h3>B. Menampilkan Vektor Gaya, Kecepatan, dan Jejak Lintasan secara Bersamaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menampilkan Vektor Gaya, Kecepatan, dan Jejak Lintasan secara Bersamaan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyertakan panah vektor terukur (gaya sendi/kecepatan) pada animasi untuk mempermudah verifikasi arah secara visual.</p>
  <h4>Poin bahasan</h4><p>Tampilan panah vektor dinamis pada pusat massa atau pin; penskalaan panjang panah yang proporsional (tanpa memotong layar); sinkronisasi grafik waktu di sisi animasi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Skala visual gaya: $L_{\text{panah}} = k_v \|\mathbf{R}(t)\|$, dengan satuan faktor skala yang dicantumkan (mis. $1\text{ cm} = 200\text{ N}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah overlay visual: (1) aktifkan tampilan panah gaya reaksi hanya pada 1–2 sendi kritis agar tak menumpuk; (2) aktifkan garis sinkronisasi (playhead) pada grafik $\tau(t)$ atau $R(t)$ di samping animasi; (3) bekukan frame tepat pada saat vektor memanjang maksimum untuk tangkapan layar laporan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Animasi lengan pengangkut dengan panah gaya pin bahu dan garis playhead pada grafik torsi memperlihatkan secara seketika bahwa panah membesar saat lengan tepat mendatar. Latihan: Bagaimana cara mengecek kebenaran arah vektor gaya inersia piston secara visual saat melewati titik mati?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sekilas sebagai prinsip komunikasi hasil rekayasa lintas perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data numerik Bab 12C dengan komunikasi hasil kepada tim desain.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan puluhan panah warna-warni sekaligus tanpa legenda skala sehingga penonton tak tahu mana gaya dan mana kecepatan.</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi Cacat Model yang Sering Tertangkap Mata di Animasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mendeteksi Cacat Model yang Sering Tertangkap Mata di Animasi&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan pemutaran frame-by-frame sebagai filter inspeksi visual cepat untuk menangkap kesalahan fatal pemodelan.</p>
  <h4>Poin bahasan</h4><p>Gejala cacat visual khas: benda saling menembus (clipping), arah putar berlawanan konvensi, getaran tak wajar pada diam, benda melayang jatuh bebas akibat sendi lupa dipasang [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan putar frame inspeksi ideal: $\le 10\text{ fps}$ atau geser manual frame-by-frame pada zona belokan tajam dan kontak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah inspeksi mata 4 titik: (1) periksa $t = 0$ apakah assembly sudah utuh; (2) periksa saat titik balik/titik mati; (3) periksa jarak bebas minimum antara batang dan rangka; (4) periksa apakah arah gerak sesuai niat desain [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah lengan pemindah tampak bekerja baik pada grafik gaya, namun animasi samping menunjukkan batang penghubung menembus rangka vertikal $15\text{ mm}$ di tengah siklus karena deteksi tabrakan belum diaktifkan. Latihan: Sebutkan satu cacat pemodelan yang TIDAK bisa ditangkap hanya dengan menonton animasi.</p>
  <h4>Batas Cakupan</h4><p>Inspeksi visual tidak pernah menggantikan validasi angka manual (Bab 9) maupun uji energi (Bab 6E).</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap visual dari audit numerik Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Terlalu cepat merasa puas karena animasi 'terlihat bergerak mulus' tanpa pernah memeriksa angka torsi dan gaya reaksi.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Paket Tangkapan Layar Kunci (Storyboard Statis) untuk Laporan PDF</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyiapkan Paket Tangkapan Layar Kunci (Storyboard Statis) untuk Laporan PDF&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum animasi dinamis ke dalam 4–6 gambar diam berurutan (storyboard) agar tetap terbaca jelas di dokumen cetak atau PDF.</p>
  <h4>Poin bahasan</h4><p>Pemilihan frame kunci: awal ($t=0$), pertengahan gerak maju, beban puncak ($t^*$), titik balik/ekstrem, dan posisi akhir; penomoran sudut dan keterangan singkat di bawah tiap panel [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian panel representatif: $\{t_0,\; t_{\text{naik}},\; t^*,\; t_{\text{ekstrem}},\; t_{\text{akhir}}\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuatan: (1) gunakan sudut pandang kamera yang sama persis untuk seluruh panel; (2) cantumkan stempel waktu dan sudut engkol pada tiap gambar; (3) tandai panel beban puncak dengan bingkai tipis; (4) sandingkan dengan satu grafik waktu ringkas [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan mekanisme pintu berpegas memuat 4 panel: terbuka penuh ($90^\circ, t=0$), bergerak menutup ($45^\circ, t=0{,}8\text{ s}$), mendekati kusen ($5^\circ, t=1{,}7\text{ s}$), dan menutup tenang ($0^\circ, t=2{,}1\text{ s}$). Latihan: Pilih 4 panel kunci yang paling informatif untuk satu putaran engkol-peluncur.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada efektivitas komunikasi teknis di laporan statis.</p>
  <h4>Keterkaitan</h4><p>Mendukung kelengkapan arsip laporan pada Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah posisi zoom kamera antar-panel sehingga pembaca salah mengira panjang batang berubah saat bergerak.</p>
  </details>
  <details>
  <summary><h3>E. Etika Transparansi Visual: Menandai Asumsi dan Skala Deformasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Etika Transparansi Visual: Menandai Asumsi dan Skala Deformasi&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan bahwa penyajian visual tidak menyesatkan peninjau non-teknis mengenai tingkat presisi maupun batas model.</p>
  <h4>Poin bahasan</h4><p>Kewajiban mencantumkan catatan kaki 'Model Benda Kaku Tanpa Kelonggaran'; larangan membesar-besarkan skala efek visual tanpa label; konsistensi judul dengan kondisi uji (kosong vs bermuatan) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Label wajib di sudut frame video/gambar: `[Mode] | [Beban] | [Skala Waktu] | [Rigid/No Clearance]`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist transparansi: (1) tulis status beban (kosong atau penuh); (2) nyatakan apakah gesekan/kontak aktif; (3) tulis faktor perbesaran jika ada visualisasi defleksi; (4) cantumkan nomor versi model [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Animasi lengan angkut kosong akan bergerak jauh lebih ringan daripada saat mengangkat $15\text{ kg}$; memberi label `Skenario: Bermuatan Penuh 15 kg` mencegah salah tafsir tim pengadaan motor. Latihan: Tulis satu kalimat keterangan label untuk animasi pengujian pintu berpegas Bab 19.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur standar komunikasi teknis internal rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas profesional laporan sebelum masuk ke studi kasus pintu berpegas Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan animasi uji tanpa beban lalu mengklaim bahwa mekanisme siap diproduksi untuk beban maksimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Model Multi Benda untuk Pintu dan Engsel Berpegas Sekelas Mekanisme Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab terakhir berbasis kasus ini memodelkan mekanisme kecil yang akrab sehari-hari—pintu dan engsel berpegas teredam—untuk menyatukan konsep inersia, pegas torsi, redaman kritis, kontak stopper kusen, serta batas gerak secara utuh [S4][S6].</p>
  <details>
  <summary><h3>A. Topologi, Massa, dan Momen Inersia Daun Pintu terhadap Sumbu Engsel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Topologi, Massa, dan Momen Inersia Daun Pintu terhadap Sumbu Engsel&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun model benda kaku satu derajat kebebasan untuk daun pintu beserta engsel ganda tanpa kendala berlebih.</p>
  <h4>Poin bahasan</h4><p>Pendekatan satu sumbu revolute ekivalen (menghindari redundant constraint 3D Bab 10A); perhitungan momen inersia daun pintu persegi panjang seragam terhadap sumbu tepi engsel [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk daun pintu seragam lebar $w$ dan massa $m$: $I_O = \frac{1}{3}mw^2$. Dengan $m = 15.0\text{ kg}$ dan $w = 0.90\text{ m}$, diperoleh $I_O = \frac{1}{3}(15.0)(0.90)^2 = 4.050\text{ kg}\cdot\text{m}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) definisikan kusen sebagai ground; (2) definisikan daun pintu dengan pusat massa di jarak $w/2$ dari engsel; (3) pasang satu sendi revolute ekivalen vertikal (sumbu $Y$); (4) verifikasi gravitasi sejajar sumbu engsel sehingga tidak menimbulkan torsi buka/tutup pada pintu vertikal sempurna [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Daun pintu kayu ($m = 15.0\text{ kg}$, $w = 0.90\text{ m}$) berputar murni pada bidang horizontal dengan $I_O = 4.050\text{ kg}\cdot\text{m}^2$. Latihan: Hitung peningkatan $I_O$ jika pintu dilebarkan dari $0{,}90\text{ m}$ menjadi $1{,}20\text{ m}$ pada massa tetap.</p>
  <h4>Batas Cakupan</h4><p>Asumsi sumbu engsel tegak lurus sempurna terhadap lantai; efek kemiringan kusen sedikit dibahas singkat sebagai catatan sensitivitas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pelajaran anti-redundansi dari Bab 10A dan inersia Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua engsel revolute 3D sejajar tanpa relaksasi sehingga simulasi memunculkan peringatan kendala berlebih pada pintu sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan Pegas Torsi Engsel dan Sudut Prategang (Preload)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pemodelan Pegas Torsi Engsel dan Sudut Prategang (Preload)&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memodelkan torsi pemulih engsel pegas termasuk sudut prategang awal agar pintu tetap tertutup rapat saat berada di kusen ($\theta = 0^\circ$).</p>
  <h4>Poin bahasan</h4><p>Definisi sudut bebas $\theta_0 \lt 0$ (di belakang kusen); torsi pegas $\tau_p(\theta) = -k_t(\theta - \theta_0)$; perhitungan torsi penahan awal saat $\theta = 0^\circ$ [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $k_t = 18\text{ N}\cdot\text{m/rad}$ dan sudut prategang $\theta_0 = -0{,}15\text{ rad}$ ($-8{,}6^\circ$), torsi penutup saat pintu tertutup ($\theta = 0$) adalah $\tau_p(0) = -18(0 - (-0{,}15)) = -2{,}70\text{ N}\cdot\text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) pastikan tanda negatif menarik pintu ke arah $\theta = 0$; (2) evaluasi torsi saat terbuka penuh ($\theta = \pi/2 = 1{,}571\text{ rad}$); (3) periksa apakah gaya dorong tangan manusia yang diperlukan terasa ergonomis ($F_{\text{tangan}} = |\tau|/w$) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pintu terbuka penuh $90^\circ$, $\tau_p = -18(1{,}571 + 0{,}15) = -30{,}97\text{ N}\cdot\text{m}$. Gaya dorong pada gagang berjarak $0{,}85\text{ m}$ dari engsel adalah $30{,}97 / 0{,}85 = 36{,}4\text{ N}$. Latihan: Berapa kekakuan pegas maksimum agar gaya pegang tangan saat $90^\circ$ tidak melebihi $45\text{ N}$?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kekakuan geser pegas koil; hanya memodelkan hubungan torsi-sudut linier ideal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan elemen gaya pasif dari Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengatur sudut bebas tepat $\theta_0 = 0^\circ$ sehingga pintu mudah berayun terbuka sedikit akibat hembusan angin ringan.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan Redaman Penutup (Door Closer) dan Rasio Redaman Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pemodelan Redaman Penutup (Door Closer) dan Rasio Redaman Kritis&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung koefisien redaman viskos kritis ($c_c$) agar pintu menutup cepat tanpa membanting kusen atau berosilasi.</p>
  <h4>Poin bahasan</h4><p>Persamaan gerak linier $I_O\ddot{\theta} + c_t\dot{\theta} + k_t\theta = k_t\theta_0$; frekuensi alami $\omega_n$; rasio redaman $\zeta = c_t / c_c$; respons underdamped, critically damped, dan overdamped [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $I_O = 4.050\text{ kg}\cdot\text{m}^2$ dan $k_t = 18.0\text{ N}\cdot\text{m/rad}$: $\omega_n = \sqrt{k_t / I_O} = 2.108\text{ rad/s}$, redaman kritis $c_c = 2\sqrt{k_t I_O} = 17.076\text{ N}\cdot\text{m}\cdot\text{s/rad}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penalaan: (1) hitung $c_c$; (2) pilih $\zeta \approx 0{,}8$–$1{,}2$ untuk penutupan mantap tanpa banting; (3) uji simulasi forward dynamics dari $\theta(0) = 90^\circ$, $\dot{\theta}(0) = 0$; (4) periksa kecepatan sudut tepat saat menyentuh kusen ($\theta = 0^\circ$) [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika dipasang peredam ringan $c_t = 6.0\text{ N}\cdot\text{m}\cdot\text{s/rad}$, maka $\zeta = 0.351$ (underdamped!) sehingga pintu akan membanting kusen dengan cepat. Untuk teredam kritis ($\zeta = 1{,}0$), tingkatkan $c_t$ menjadi sekitar $17.08\text{ N}\cdot\text{m}\cdot\text{s/rad}$. Latihan: Jelaskan gejala gerak pintu bila dipasang redaman berlebih ($\zeta = 2{,}5$).</p>
  <h4>Batas Cakupan</h4><p>Peredam door closer hidrolik nyata memiliki katup dua tahap (sweep dan latch speed) yang disederhanakan di sini menjadi peredam viskos linier tunggal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep linierisasi dan frekuensi alami dari Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan nilai redaman secara asal tanpa menghitung $c_c$ sehingga pintu membutuhkan puluhan detik hanya untuk menutup celah terakhir.</p>
  </details>
  <details>
  <summary><h3>D. Kontak Stopper Kusen sebagai Pembatas Gerak Satu Arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kontak Stopper Kusen sebagai Pembatas Gerak Satu Arah&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasang model kontak penalti satu arah di $\theta = 0^\circ$ untuk mencegah pintu menembus kusen pada simulasi forward dynamics.</p>
  <h4>Poin bahasan</h4><p>Pemasangan pegas-peredam stopper hanya saat $\theta \lt 0$ (torsi kontak bernilai positif menahan ayunan negatif); pemilihan langkah waktu kecil saat pintu mendekati kusen [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi stopper kusen: $\tau_{\text{kusen}} = k_{\text{st}}(-\theta) + c_{\text{st}}(-\dot{\theta})$ jika $\theta \lt 0$, dan $0$ jika $\theta \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah setup kontak: (1) pastikan koordinat $\theta = 0$ tepat saat permukaan pintu menyentuh karet stopper; (2) pilih $k_{\text{st}}$ tinggi (mis. $5000\text{ N}\cdot\text{m/rad}$) agar penetrasi sudut sangat kecil; (3) perkecil $\Delta t$ di sekitar waktu benturan; (4) ukur gaya puncak bantingan di stopper [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila pintu masih memiliki kecepatan sisa saat membanting sehingga menghasilkan torsi kontak puncak $250\text{ N}\cdot\text{m}$, sudut penetrasi imajiner stopper adalah $250/5000 = 0{,}05\text{ rad}$ ($2{,}86^\circ$ — agak besar, naikkan $k_{\text{st}}$ bila perlu). Latihan: Sebutkan akibat bila peredam stopper $c_{\text{st}}$ disetel nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deformasi elastis kusen kayu; kontak diwakili oleh torsi penalti satu titik.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kontak penalti Bab 7B dengan penalaan langkah waktu Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang kontak dua arah atau lupa kondisi `if theta < 0` sehingga pintu tertahan oleh pegas tak kasat mata saat dibuka.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Manual dan Studi Variasi Gaya Hembusan Angin Singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Validasi Manual dan Studi Variasi Gaya Hembusan Angin Singkat&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi kecepatan tutup pintu tanpa redaman terhadap kekekalan energi dan menguji respons pintu terhadap gaya angin impulsif.</p>
  <h4>Poin bahasan</h4><p>Uji kekekalan energi murni ($c_t = 0$) dari $\theta_1 = 90^\circ$ ke $\theta = 0^\circ$; simulasi pulsa torsi angin eksternal selama $0{,}3\text{ s}$ [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $c_t = 0$ dan $\theta_0 = 0$: $\frac{1}{2}I_O\dot{\theta}^2 = \frac{1}{2}k_t\theta_1^2 \implies \dot{\theta}(0) = -\theta_1\sqrt{k_t / I_O}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) matikan sementara $c_t$ dan stopper; (2) lepas pintu dari $90^\circ$ ($1{,}571\text{ rad}$); (3) cocokkan kecepatan sudut saat melewati $0^\circ$ dengan rumus energi; (4) aktifkan kembali $c_t$, stopper, dan berikan pulsa torsi angin $40\text{ N}\cdot\text{m}$ selama $0{,}3\text{ s}$ untuk melihat sudut bukaan maksimum [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa redaman dan prategang ($\theta_0 = 0$), dilepas dari $90^\circ$, kecepatan sudut pintu tepat di $\theta = 0$ adalah $|\dot{\theta}| = 1{,}571 \times 2.108 = 3.312\text{ rad/s}$ (energi kinetik awal ke akhir $= 0{,}5 \cdot 18 \cdot 1{,}571^2 = 22.21\text{ J}$). Latihan: Bandingkan kecepatan banting saat $c_t = 0$ versus saat $c_t = 17.08\text{ N}\cdot\text{m}\cdot\text{s/rad}$.</p>
  <h4>Batas Cakupan</h4><p>Gaya angin dimodelkan sebagai torsi pulsa sederhana tanpa simulasi CFD fluida.</p>
  <h4>Keterkaitan</h4><p>Menerapkan validasi energi Bab 6E secara nyata pada model mekanisme kecil.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji tanpa redaman sehingga salah memasang nilai inersia $I_O$ atau konstanta $k_t$ tak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>F. Penutup Seri: Kapan Simulasi Multibody Dihentikan dan Kembali ke Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penutup Seri: Kapan Simulasi Multibody Dihentikan dan Kembali ke Hitungan Tangan&rdquo; dalam kerangka pemodelan dinamika multibody benda kaku dan simulasi mekanisme pada satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai batas manfaat rekayasa (diminishing returns) dalam simulasi mekanisme kecil dan membuat keputusan berhenti simulasi yang matang.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan biaya waktu simulasi versus kepastian data desain; gejala over-modeling (menambahkan parameter yang datanya hanya tebakan); kriteria 'cukup baik untuk keputusan berikutnya' (fit for purpose) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip keputusan: Hentikan penambahan detail simulasi bila ketidakpastian data masukan ($\Delta k, \Delta \mu, \Delta m$) sudah jauh lebih besar dari galat model ($\Delta_{\text{model}} \ll \Delta_{\text{input}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist penghentian simulasi 5 pertanyaan: (1) Apakah tujuan desain (ukuran motor/pegas/pin) sudah terjawab? (2) Apakah validasi dasar (energi, D'Alembert, langkah waktu) sudah lulus? (3) Apakah perubahan parameter berikutnya hanya menggeser hasil $\lt 5\%$? (4) Apakah data fisik nyata yang dibutuhkan belum tersedia? (5) Apakah sudah lebih cepat membangun prototipe fisik atau kembali ke hitungan tangan? [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pintu berpegas, bila nilai koefisien gesek engsel aktual bervariasi antara $0{,}10$–$0{,}30$ akibat debu dan pelumasan, menghabiskan dua hari memodelkan bentuk geometri 3D ulir pegas di perangkat lunak tidak akan memperbaiki akurasi prediksi waktu tutup; satu uji langsung atau hitungan tangan $c_c$ jauh lebih andal. Latihan: Tentukan tiga kondisi di proyek mekanisme lain saat Anda wajib menghentikan simulasi dan kembali ke hitungan kertas.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kriteria penghentian simulasi tingkat pengantar; analisis pengambilan keputusan berbasis risiko kuantitatif lanjutan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh alur pembelajaran Buku 58 dari fondasi benda kaku (Bab 1) hingga kearifan pemodelan rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Mengejar kompleksitas simulasi tanpa batas padahal parameter input dasar (kekakuan karet, gesekan lapangan) belum pernah diukur.</p>
  </details>
</details>
