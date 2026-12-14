<h1>Teori Representasi: Representasi Grup Terhingga, Karakter, dan Dekomposisi</h1>
<h2>Daftar Bab Buku 31</h2>
<details>
<summary><h2>Bab 1: Representasi Grup sebagai Aksi Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas representasi grup berhingga, termasuk karakter, dekomposisi, dan teorema dasar. Representasi aljabar Lie dibahas di Buku 30, sedangkan teori modul pendukung dibahas di Buku 23. Sebelum membahas dekomposisi, tetapkan medan dan dimensi: kecuali dinyatakan lain, G adalah grup berhingga, V ruang vektor berdimensi hingga atas ℂ, dan ρ: G → GL(V) homomorfisme. Teori grup di Buku 12–16 dan teori modul di Buku 23 merupakan prasyarat.</p>

<details>
<summary><h3>A. Homomorfisme Aksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa syarat ρ(1) = I dan ρ(gh) = ρ(g)ρ(h), menggunakan pembangkit dan relasi presentasi grup, serta menurunkan rumus untuk invers.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa citra identitas dan hasil kali; menggunakan relasi pembangkit; memperoleh citra invers; membedakan konvensi aksi kiri dan aksi kanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi linear G pada V adalah homomorfisme ρ: G → GL(V), dengan GL(V) grup operator linear yang dapat dibalik pada V. Syarat homomorfisme ialah ρ(1) = I dan ρ(gh) = ρ(g)ρ(h) untuk setiap g,h ∈ G. Dengan urutan komposisi ini, ρ merupakan aksi kiri. Notasi ρ(g) menyatakan operator yang diberikan kepada g, sedangkan I menyatakan operator identitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan operator untuk setiap pembangkit dan pastikan operator itu dapat dibalik. Langkah 2: Uji relasi presentasi pada operator; khususnya, jika g³ = 1, operator A = ρ(g) harus memenuhi A³ = I. Langkah 3: Gunakan ρ(gh) = ρ(g)ρ(h) dan substitusi h = g⁻¹ untuk memperoleh ρ(g⁻¹) = ρ(g)⁻¹.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk grup siklik C₃ = ⟨g: g³ = 1⟩, ambil V = ℂ dan tetapkan ρ(g)z = ωz, dengan ω = e^(2πi/3). Karena ω³ = 1, relasi terpenuhi. Untuk g², ρ(g²)z = ω²z, sedangkan ρ(g)ρ(g)z = ω²z; jadi perkalian terjaga. Selain itu, ρ(1)z = z dan ρ(g⁻¹)z = ω²z = ρ(g)⁻¹z. Latihan: jika ρ(g) = −1 untuk C₃, apakah penetapan itu memenuhi relasi? (Kunci: Tidak, sebab (−1)³ = −1 ≠ 1.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada grup berhingga dan ruang berdimensi hingga. Relasi pembangkit memberi pemeriksaan untuk presentasi tertentu; relasi itu tidak menggantikan definisi homomorfisme untuk semua unsur grup.</p>
<h4>Keterkaitan</h4>
<p>Alat: teori grup dari Buku 12–16; Pemakai: subbab B, C, dan D; Keterkaitan: perubahan basis, kernel, dan representasi permutasi semuanya menggunakan syarat homomorfisme. Subbab berikutnya memakai pula notasi operator dan identitas yang ditetapkan di sini.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1–§1.2; James &amp; Liebeck (2001) Bab 1–3.</p>
</details>

<details>
<summary><h3>B. Matriks dan Basis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung matriks representasi setelah perubahan basis dan memeriksa bahwa perubahan tersebut menghasilkan representasi yang ekuivalen.</p>
<h4>Poin bahasan</h4>
<p>Koordinat terhadap basis baru; rumus konjugasi oleh matriks perubahan basis; kesamaan operator abstrak di dalam koordinat yang berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan basis lama V telah dipilih dan P adalah matriks dapat dibalik yang kolom-kolomnya menyatakan basis baru dalam koordinat lama. Jika v_lama = P v_baru, maka matriks operator ρ(g) dalam basis baru ialah P⁻¹ρ(g)P. Matriks P yang sama harus digunakan untuk setiap g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis matriks basis baru P dalam koordinat basis lama dan pastikan det(P) ≠ 0. Langkah 2: Hitung P⁻¹. Langkah 3: Untuk setiap g, hitung ρ_baru(g) = P⁻¹ρ_lama(g)P, lalu periksa relasi grup pada matriks hasil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada C₂ = {1,s}, ambil ρ(s) = A = diag(1,−1) dan P = [[1,1],[0,1]]. Inversnya P⁻¹ = [[1,−1],[0,1]]. Perkalian memberi P⁻¹AP = [[1,2],[0,−1]]. Verifikasi: [[1,2],[0,−1]]² = [[1,0],[0,1]], sehingga relasi s² = 1 tetap berlaku. Latihan: gunakan P = [[1,0],[1,1]] pada A yang sama dan hitung P⁻¹AP. (Kunci: [[1,0],[−2,−1]]; kuadratnya I.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini berlaku untuk perubahan basis pada ruang yang sama dan memakai matriks P yang dapat dibalik. Kesamaan bentuk matriks dalam basis berbeda tidak berarti basis atau matriksnya identik.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A; Pemakai: subbab D; Keterkaitan: perubahan basis membantu membaca representasi permutasi dalam koordinat, tetapi definisi aksi pada himpunan tetap ditentukan oleh pemetaan unsur-unsur himpunan.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1–§1.2; James &amp; Liebeck (2001) Bab 1–3.</p>
</details>

<details>
<summary><h3>C. Representasi Trivial dan Setia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan kernel representasi serta membedakan representasi trivial dari representasi setia.</p>
<h4>Poin bahasan</h4>
<p>Kernel sebagai himpunan unsur yang bertindak sebagai identitas; representasi trivial; syarat kesetiaan; contoh ketika kernel bukan hanya identitas grup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kernel ρ ialah ker(ρ) = {g ∈ G: ρ(g) = I}. Representasi disebut setia jika ker(ρ) = {1}, atau, secara ekuivalen, jika ρ injektif. Representasi trivial pada V mengirim setiap g ke I. Jika V bukan ruang nol, representasi trivial hanya setia ketika G adalah grup trivial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Catat operator ρ(g) untuk unsur-unsur grup atau gunakan sifatnya pada pembangkit. Langkah 2: Tentukan semua g yang memenuhi ρ(g) = I. Langkah 3: Bandingkan himpunan tersebut dengan {1}; jika sama, representasi setia, dan jika tidak, representasi tidak setia.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil grup simetris S₃ dan representasi tanda ε: S₃ → {1,−1}, yang bernilai 1 pada permutasi genap dan −1 pada permutasi ganjil. Unsur S₃ adalah 1, (12), (13), (23), (123), dan (132). Citra identitas dan dua siklus panjang tiga bernilai 1, sehingga ker(ε) = {1,(123),(132)} = A₃. Karena |A₃| = 3, kernel bukan {1}; representasi ini tidak setia. Verifikasi tambahan: ε((12)) = −1, jadi (12) bukan anggota kernel. Latihan: tentukan apakah representasi trivial S₃ pada ℂ setia. (Kunci: Tidak; kernelnya seluruh S₃.)</p>
<h4>Batas Cakupan</h4>
<p>Kernel ditentukan untuk homomorfisme representasi yang diberikan. Kesetiaan tidak menyatakan bahwa representasi tak tereduksi; kedua sifat tersebut menjawab pertanyaan yang berbeda.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A; Pemakai: subbab D; Keterkaitan: representasi permutasi dapat diuji kesetiaannya dengan mencari unsur yang menetapkan setiap vektor basis. Jangan menyamakan kernel representasi dengan kernel aksi pada himpunan sebelum ruang representasi ditetapkan.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1–§1.2; James &amp; Liebeck (2001) Bab 1–3.</p>
</details>

<details>
<summary><h3>D. Representasi Permutasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun representasi linear dari aksi grup pada himpunan berhingga dan memeriksa hukum perkaliannya pada vektor basis.</p>
<h4>Poin bahasan</h4>
<p>Aksi kiri pada himpunan; ruang vektor dengan basis berindeks unsur himpunan; operator yang mengubah vektor basis; dimensi dan kesetiaan pada contoh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan G bertindak di kiri pada himpunan berhingga X. Bentuk ruang V dengan basis {eₓ: x ∈ X}, sehingga dimensi V = |X|. Definisikan ρ(g)eₓ = e_{g·x} dan perluas secara linear. Matriks ρ(g) adalah matriks permutasi terhadap basis tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan himpunan X dan aturan aksi kiri g·x. Langkah 2: Untuk setiap basis eₓ, tetapkan ρ(g)eₓ = e_{g·x}. Langkah 3: Verifikasi ρ(g)ρ(h)eₓ = e_{g·(h·x)} = e_{(gh)·x} = ρ(gh)eₓ dan ρ(1)eₓ = eₓ; karena berlaku pada setiap basis, operatornya memenuhi hukum representasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: S₃ bertindak pada X = {1,2,3} dengan permutasi biasa. Pada basis (e₁,e₂,e₃), ρ((12)) menukar e₁ dan e₂ serta menetapkan e₃. Matriksnya [[0,1,0],[1,0,0],[0,0,1]]. Kuadrat matriks ini ialah I, sesuai dengan (12)² = 1. Selain itu, ρ((23))e₂ = e₃ dan ρ((12))ρ((23))e₁ = e₂, sama dengan ρ((12)(23))e₁. Latihan: hitung ρ((23))e₂ dan ρ((23))²e₂. (Kunci: e₃ dan e₂.)</p>
<h4>Batas Cakupan</h4>
<p>Dimensi ruang representasi ini adalah |X|, bukan selalu |G|. Aksi grup harus memenuhi 1·x = x dan g·(h·x) = (gh)·x; pemetaan sembarang pada X belum tentu menghasilkan representasi.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan B; Pemakai: subbab E; Keterkaitan: hukum komposisi yang sama membedakan aksi grup dari aksi aljabar Lie. Matriks permutasi memberi contoh konkret, tetapi bukan syarat bagi semua representasi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1–§1.2; James &amp; Liebeck (2001) Bab 1–3.</p>
</details>

<details>
<summary><h3>E. Aksi Grup Bukan Representasi Aljabar Lie</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan syarat representasi grup dari syarat representasi aljabar Lie, terutama perlakuan terhadap unsur identitas dan unsur nol.</p>
<h4>Poin bahasan</h4>
<p>Identitas grup dipetakan ke operator identitas; unsur nol aljabar Lie dipetakan ke operator nol; perbedaan operasi grup dan kurung Lie; batas analogi antara kedua teori.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi grup ρ mengirim identitas 1 ke I. Representasi aljabar Lie φ mengirim unsur nol aljabar Lie ke operator nol dan memenuhi φ([x,y]) = [φ(x),φ(y)], dengan [A,B] = AB − BA. Identitas grup 1 dan unsur nol aljabar Lie 0 merupakan unsur dari struktur berbeda; keduanya tidak boleh dipertukarkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Identifikasi apakah masukan berasal dari grup atau aljabar Lie. Langkah 2: Untuk representasi grup, uji ρ(1) = I dan ρ(gh) = ρ(g)ρ(h); untuk representasi aljabar Lie, uji pelestarian kurung Lie. Langkah 3: Periksa citra unsur khusus: ρ(1) = I, sedangkan φ(0) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil V = ℂ, yang bukan ruang nol. Pemetaan grup yang mengirim 1 ke operator nol tidak dapat menjadi representasi, sebab syarat identitas mengharuskan ρ(1) = I, sedangkan pada ℂ operator nol berbeda dari I. Sebaliknya, untuk aljabar Lie apa pun, pemetaan φ(x) = 0 bagi setiap x adalah representasi trivial: kedua sisi φ([x,y]) = [0,0] bernilai 0. Verifikasi ini menunjukkan bahwa operator nol sesuai sebagai citra unsur nol aljabar Lie, bukan sebagai citra identitas grup. Latihan: apakah pemetaan C₂ → GL(ℂ) yang mengirim identitas ke 1 dan unsur s ke 0 merupakan representasi? (Kunci: Tidak; 0 bukan operator yang dapat dibalik dan 0² ≠ 1.)</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini hanya membedakan definisi dasar kedua jenis representasi. Hubungan lebih lanjut antara grup dan aljabar Lie memerlukan hipotesis serta hasil tersendiri dan tidak disimpulkan dari contoh ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A, C, dan D; Pemakai: tidak ada; Keterkaitan: subbab ini menutup pengenalan representasi grup dan mempersiapkan pembahasan berikutnya tentang pemetaan ekuivarian. Syarat representasi grup yang telah diperiksa tetap menjadi dasar bagi pembahasan tersebut.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1–§1.2; James &amp; Liebeck (2001) Bab 1–3.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Pemetaan Ekuivarian dan Ekuivalensi</h2></summary>

<p><strong>Catatan:</strong> Peta antarrepresentasi harus ekuivarian terhadap seluruh aksi grup. Definisi Bab: T:V→W linear dengan Tρ(g)=σ(g)T; Hom<sub>G</sub>(V, W) ialah ruang pemetaan ekuivarian. Batas Bab: Pemetaan ekuivarian tak nol tidak otomatis menjadi isomorfisme untuk representasi tereduksi.</p>
<details>
<summary><h3>A. Persamaan Pemetaan Ekuivarian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun dan menyelesaikan sistem linear untuk pemetaan ekuivarian pada pembangkit grup, lalu menjelaskan mengapa persamaan tersebut berlaku pada seluruh grup.</p>

<h4>Poin bahasan</h4>
<p>Menuliskan persamaan pemetaan pada pembangkit; mengubahnya menjadi persamaan antarentri matriks; memperluas persamaan dari pembangkit ke setiap unsur grup melalui hasil kali.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan ρ:G→GL(V) dan σ:G→GL(W) adalah representasi. Peta linear T:V→W disebut pemetaan ekuivarian jika Tρ(g)=σ(g)T untuk setiap g∈G. Ruang semua peta demikian dinotasikan Hom<sub>G</sub>(V,W). Untuk himpunan pembangkit S, persamaan pada setiap s∈S cukup diperiksa untuk memperoleh persamaan pada seluruh G.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih basis V dan W, tulis matriks T dengan entri tak diketahui, lalu bentuk persamaan Tρ(s)=σ(s)T untuk setiap pembangkit s. Langkah 2: Samakan entri di kedua sisi dan selesaikan sistem linear yang dihasilkan. Langkah 3: Gunakan induksi pada panjang kata dalam pembangkit dan inversnya; dari persamaan untuk faktor-faktor, diperoleh Tρ(g)=σ(g)T untuk setiap g. Persamaan untuk s⁻¹ juga mengikuti dengan mengalikan persamaan Tρ(s)=σ(s)T menggunakan matriks representasi yang dapat dibalik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil G=C₂={e,s}, dengan s²=e. Pada ℂ, ambil ρ(s)=1 dan σ(s)=−1. Peta T berupa perkalian oleh t∈ℂ. Persamaan pemetaan ekuivarian memberi t=−t, sehingga 2t=0 dan t=0. Jadi Hom<sub>G</sub>(ρ,σ)={0}; pemeriksaan pada s juga cukup karena e bertindak sebagai identitas. Latihan: Untuk ρ(s)=σ(s)=1 pada ℂ, tentukan Hom<sub>G</sub>(ρ,σ). (Kunci: Semua peta perkalian oleh t∈ℂ memenuhi persamaan, sehingga ruangnya berdimensi satu.)</p>

<h4>Batas Cakupan</h4>
<p>Contoh menggunakan grup siklik berorde dua dan medan ℂ. Persamaan pada pembangkit menentukan pemetaan ekuivarian, tetapi pemetaan tak nol tidak selalu dapat dibalik apabila representasi dapat direduksi.</p>

<h4>Keterkaitan</h4>
<p>Alat: tidak ada (subbab pembuka); Pemakai: B31-02B, B31-02C, B31-02D, B31-02E. Pada B31-02B, persamaan ekuivarian digunakan untuk membuktikan bahwa kernel dan citra merupakan subruang invarian. Bekal utama subbab ini ialah pemeriksaan persamaan pada pembangkit dan perluasannya ke seluruh grup.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1, §2.2; James &amp; Liebeck (2001) Bab 4–5.</p>
</details>

<details>
<summary><h3>B. Kernel dan Citra Invarian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa kernel dan citra pemetaan ekuivarian merupakan subruang invarian, serta mengenali representasi yang diwariskan oleh kedua subruang tersebut.</p>

<h4>Poin bahasan</h4>
<p>Menggunakan persamaan ekuivarian pada vektor di kernel; menunjukkan bahwa citra tertutup terhadap aksi grup; mengidentifikasi pembatasan aksi pada subruang invarian.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk T:V→W, kernel adalah ker T={v∈V:T(v)=0} dan citra adalah Im T={T(v):v∈V}. Subruang U⊆V invarian jika ρ(g)U⊆U untuk setiap g∈G. Jika Tρ(g)=σ(g)T, aksi ρ pada ker T dan aksi σ pada Im T membatasi representasi pada masing-masing subruang.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil v∈ker T. Untuk setiap g∈G, diperoleh Tρ(g)v=σ(g)T(v)=0, sehingga ρ(g)v∈ker T. Langkah 2: Ambil w∈Im T dan tulis w=T(v). Maka σ(g)w=σ(g)T(v)=Tρ(g)v∈Im T. Langkah 3: Simpulkan bahwa kernel dan citra invarian, lalu batasi representasi asal atau sasaran pada subruang tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil C₂ dengan aksi ρ(s)=diag(1,−1) pada ℂ², dan definisikan T(a,b)=a. Karena Tρ(s)(a,b)=a=T(a,b), T ekuivarian menuju representasi trivial pada ℂ. Kernel T={(0,b):b∈ℂ} invarian, sebab ρ(s)(0,b)=(0,−b); citranya ℂ dan juga invarian. Verifikasi dimensi: dim ker T=1 dan dim Im T=1, sehingga jumlahnya 2=dim ℂ². Latihan: Untuk aksi yang sama, uji apakah garis yang direntang oleh (1,1) invarian. (Kunci: Tidak, karena (1,1) dipetakan menjadi (1,−1), yang bukan kelipatan skalar dari (1,1).)</p>

<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku bagi setiap pemetaan ekuivarian; tidak diperlukan asumsi bahwa T bijektif atau bahwa representasi terurai menjadi jumlah langsung. Kesamaan dimensi kernel dan citra dengan rumus dimensi menggunakan ruang berdimensi hingga.</p>

<h4>Keterkaitan</h4>
<p>Alat: B31-02A; Pemakai: B31-02C, B31-02D, B31-02E. Pada B31-02C, sifat kernel dan citra membantu memahami kapan pemetaan ekuivarian dapat dibalik. Pada B31-02D, gagasan subruang invarian digunakan untuk menafsirkan jumlah langsung.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1, §2.2; James &amp; Liebeck (2001) Bab 4–5.</p>
</details>

<details>
<summary><h3>C. Ekuivalensi Representasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji ekuivalensi dua representasi menggunakan satu pemetaan ekuivarian yang bijektif dan membuktikan bahwa inversnya juga ekuivarian.</p>

<h4>Poin bahasan</h4>
<p>Membedakan kesamaan bentuk matriks dari ekuivalensi representasi; memeriksa satu peta untuk semua unsur grup; menggunakan invers pemetaan ekuivarian bijektif.</p>

<h4>Definisi &amp; notasi</h4>
<p>Representasi ρ pada V dan σ pada W ekuivalen jika terdapat isomorfisme linear T:V→W sehingga Tρ(g)=σ(g)T untuk setiap g∈G. Dengan kata lain, semua matriks aksi harus dihubungkan oleh satu perubahan basis yang sama, bukan oleh pilihan matriks berbeda untuk tiap unsur grup.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Cari pemetaan linear T yang memenuhi Tρ(g)=σ(g)T untuk semua g, atau cukup untuk pembangkit yang telah ditentukan. Langkah 2: Periksa bahwa T bijektif, misalnya dengan menghitung determinannya pada ruang berdimensi sama. Langkah 3: Kalikan persamaan dengan T⁻¹ pada sisi yang sesuai untuk memperoleh ρ(g)T⁻¹=T⁻¹σ(g); jadi inversnya juga pemetaan ekuivarian dan kedua representasi ekuivalen.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk C₂, ambil ρ(s)=diag(1,−1), σ(s)=diag(−1,1), dan P=[[0,1],[1,0]]. Perhitungan memberi Pρ(s)=[[0,−1],[1,0]] dan σ(s)P=[[0,−1],[1,0]], sehingga Pρ(s)=σ(s)P. Selain itu det P=−1, jadi P dapat dibalik dan P⁻¹=P. Kedua representasi ekuivalen. Latihan: Untuk matriks umum T=[[a,b],[c,d]], tentukan syarat Tρ(s)=σ(s)T dan syarat tambahan agar T dapat dibalik. (Kunci: Persamaan memaksa a=d=0; T dapat dibalik tepat ketika bc≠0.)</p>

<h4>Batas Cakupan</h4>
<p>Contoh memakai representasi dua dimensi atas ℂ. Kesamaan jejak atau karakter tidak digunakan sebagai kriteria di sini; syarat langsung yang diperiksa ialah adanya satu pemetaan ekuivarian bijektif.</p>

<h4>Keterkaitan</h4>
<p>Alat: B31-02A, B31-02B; Pemakai: B31-02E. Subbab ini membedakan pemetaan ekuivarian umum dari isomorfisme representasi. Pada B31-02E, komposisi pemetaan ekuivarian digunakan untuk membentuk aljabar endomorfisme.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1, §2.2; James &amp; Liebeck (2001) Bab 4–5.</p>
</details>

<details>
<summary><h3>D. Aksi Jumlah Langsung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membentuk representasi jumlah langsung dan memeriksa bahwa penyisipan serta proyeksi pada tiap komponen merupakan pemetaan ekuivarian.</p>

<h4>Poin bahasan</h4>
<p>Menyusun matriks blok diagonal; memeriksa hukum representasi pada tiap blok; mengenali komponen sebagai subruang invarian.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ρ:G→GL(V) dan σ:G→GL(W), representasi jumlah langsung pada V⊕W didefinisikan oleh (ρ⊕σ)(g)(v,w)=(ρ(g)v,σ(g)w). Dalam basis gabungan, matriksnya berbentuk diag(ρ(g),σ(g)).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan aksi masing-masing representasi pada V dan W untuk setiap g∈G. Langkah 2: Susun aksi gabungan sebagai matriks blok diag(ρ(g),σ(g)); hukum representasi berlaku karena setiap blok memenuhi hukum yang sama. Langkah 3: Periksa penyisipan v↦(v,0) dan w↦(0,w), serta proyeksi (v,w)↦v dan (v,w)↦w; semuanya komutatif dengan aksi grup, sehingga komponen merupakan subruang invarian.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk C₂, ambil representasi trivial dan representasi tanda pada ℂ. Aksi jumlah langsungnya pada ℂ² ialah ρ(s)=diag(1,−1). Pada vektor (2,3), aksi s menghasilkan (2,−3). Penyisipan komponen pertama mempertahankan aksi trivial, sedangkan komponen kedua berubah tanda; hasil ini memverifikasi bentuk blok dan kestabilan kedua sumbu koordinat. Latihan: Hitung aksi s pada (2,3) untuk jumlah langsung dua salinan representasi tanda pada ℂ². (Kunci: Matriksnya diag(−1,−1), sehingga hasilnya (−2,−3).)</p>

<h4>Batas Cakupan</h4>
<p>Jumlah langsung menggunakan dekomposisi ruang yang dipilih. Tidak setiap subruang dari V⊕W harus sama dengan salah satu komponen atau harus invarian.</p>

<h4>Keterkaitan</h4>
<p>Alat: B31-02A, B31-02B; Pemakai: B31-02E. Jumlah langsung menyediakan contoh konkret subruang invarian dan peta penyisipan serta proyeksi. Pada subbab berikutnya, pemetaan ekuivarian dari ruang ke dirinya sendiri dibahas sebagai aljabar.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1, §2.2; James &amp; Liebeck (2001) Bab 4–5.</p>
</details>

<details>
<summary><h3>E. Aljabar Endomorfisme</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan persamaan yang mendefinisikan aljabar endomorfisme ekuivarian serta menghitung dimensinya pada contoh jumlah langsung.</p>

<h4>Poin bahasan</h4>
<p>Menutup himpunan peta ekuivarian terhadap penjumlahan dan perkalian skalar; memeriksa komposisi dan identitas; membedakan aljabar endomorfisme dari pusat grup.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ pada V, End<sub>G</sub>(V)={T∈End(V):Tρ(g)=ρ(g)T untuk setiap g∈G}. Himpunan ini merupakan aljabar atas medan dasar: operasinya mencakup penjumlahan, perkalian skalar, dan komposisi peta. Identitasnya ialah peta identitas pada V.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis matriks tak diketahui T dan bentuk persamaan Tρ(s)=ρ(s)T pada setiap pembangkit s. Langkah 2: Selesaikan persamaan entri untuk memperoleh semua unsur End<sub>G</sub>(V). Langkah 3: Verifikasi bahwa jika T dan U memenuhi persamaan, maka T+U dan cT juga memenuhinya; selanjutnya (TU)ρ(g)=Tρ(g)U=ρ(g)TU, sehingga komposisi tetap berada dalam End<sub>G</sub>(V).</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil representasi C₂ pada ℂ² dengan ρ(s)=diag(1,−1). Untuk T=[[a,b],[c,d]], persamaan Tρ(s)=ρ(s)T memberikan b=0 dan c=0. Jadi End<sub>G</sub>(V) terdiri atas semua diag(a,d), dengan a,d∈ℂ, dan berdimensi 2. Verifikasi: hasil kali diag(a,d)diag(u,v)=diag(au,dv) masih berbentuk sama, dan matriks identitas juga termasuk. Latihan: Tentukan dimensi End<sub>G</sub>(V) apabila aksi C₂ pada ℂ² trivial. (Kunci: Setiap matriks 2×2 komutatif dengan identitas aksi, sehingga seluruh M₂(ℂ) menjadi aljabar endomorfisme dan dimensinya 4.)</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan berlaku untuk representasi berdimensi hingga atas ℂ. Aljabar ini bukan pusat grup: unsur-unsurnya ialah peta linear yang komutatif dengan aksi representasi, bukan unsur dari G.</p>

<h4>Keterkaitan</h4>
<p>Alat: B31-02A, B31-02B, B31-02C, B31-02D; Pemakai: B31-08E. Aljabar endomorfisme menyatukan persamaan pemetaan ekuivarian dengan operasi komposisi. Dalam pembahasan komutator pada B31-08E, struktur ini dapat dianalisis berdasarkan kemunculan berulang komponen tak tereduksi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1, §2.2; James &amp; Liebeck (2001) Bab 4–5.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Subrepresentasi dan ruang kuosien</h2></summary>
<p><strong>Catatan:</strong> Komplemen invarian merupakan hasil yang perlu dibuktikan dan tidak boleh diasumsikan untuk setiap medan. Subruang W ⊆ V invarian jika ρ(g)W ⊆ W untuk setiap g ∈ G. Aksi pada ruang kuosien ditetapkan dengan g(v + W) = ρ(g)v + W. Medan umum digunakan untuk definisi; teorema Maschke dibahas kemudian.</p>

<details>
<summary><h3>A. Menguji subrepresentasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung ρ(s)wᵢ untuk setiap pembangkit s dan inversnya, lalu memeriksa apakah hasilnya berada dalam W.</p>

<h4>Poin bahasan</h4>
<p>• Menguji matriks pembangkit pada basis W. • Memeriksa pembangkit dan inversnya. • Menyimpulkan invariansi terhadap seluruh grup.</p>

<h4>Definisi &amp; notasi</h4>
<p>Subruang W ⊆ V disebut subrepresentasi jika ρ(g)W ⊆ W untuk setiap g ∈ G. Di sini ρ : G → GL(V) adalah representasi dan W = span(w₁, …, wᵣ). Jika W invarian, pembatasan ρ(g)|W memberikan representasi pada W. Untuk membuktikan invariansi cukup memeriksa himpunan pembangkit grup beserta inversnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan setiap vektor basis W dalam basis V. Langkah 2: Hitung ρ(s)wᵢ untuk setiap pembangkit s dan setiap i; tuliskan hasilnya sebagai kombinasi linear vektor basis W. Langkah 3: Ulangi untuk invers pembangkit. Jika semua hasil berada dalam W, setiap hasil kali pembangkit juga menjaga W, sehingga ρ(g)W ⊆ W untuk semua g ∈ G. Karena g⁻¹ juga termasuk, diperoleh ρ(g)W = W.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan S₃ bertindak pada ℂ³ dengan mengubah urutan koordinat, dan W = span((1, 1, 1)). Untuk pembangkit s = (12), diperoleh ρ(s)(1, 1, 1) = (1, 1, 1). Hal yang sama berlaku bagi pembangkit t = (23), sehingga keduanya menjaga W; invers keduanya sama dengan dirinya sendiri. Karena s dan t membangkitkan S₃, W merupakan subrepresentasi. Verifikasi: setiap permutasi mengirim (1, 1, 1) ke dirinya sendiri. Latihan: Periksa apakah span((1, −1, 0)) invarian di bawah (12). (Kunci: Ya, sebab (12)(1, −1, 0) = (−1, 1, 0) = −(1, −1, 0).)</p>

<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk grup yang diberikan oleh pembangkit dan representasi berdimensi hingga. Tidak diasumsikan bahwa setiap subrepresentasi mempunyai komplemen invarian.</p>

<h4>Keterkaitan</h4>
<p>Bekal untuk subbab B adalah uji invariansi ruang W. Invariansi tersebut menjadi syarat agar aksi pada ruang kuosien tidak bergantung pada pilihan wakil.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3; James &amp; Liebeck (2001) Bab 4, Bab 7.</p>
</details>

<details>
<summary><h3>B. Aksi pada ruang kuosien terdefinisi dengan baik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa aksi grup pada V/W tidak bergantung pada wakil yang dipilih untuk suatu kelas kuosien.</p>

<h4>Poin bahasan</h4>
<p>• Mengganti wakil v dengan v + w. • Menggunakan invariansi W. • Memeriksa hukum aksi grup pada ruang kuosien.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk subrepresentasi W ⊆ V, kelas v + W terdiri atas semua v + w dengan w ∈ W. Pemetaan kuosien q : V → V/W diberikan oleh q(v) = v + W. Aksi yang diusulkan adalah g(v + W) = ρ(g)v + W.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil dua wakil kelas yang sama, yaitu v dan v + w dengan w ∈ W. Langkah 2: Hitung ρ(g)(v + w) = ρ(g)v + ρ(g)w; karena W invarian, ρ(g)w ∈ W, sehingga kedua hasil berada dalam kelas yang sama. Langkah 3: Periksa identitas dan komposisi: e(v + W) = v + W dan g(h(v + W)) = (gh)(v + W). Jadi rumus tersebut mendefinisikan representasi pada V/W.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil V = ℚ², W = span((1, 0)), dan grup C₂ = {e, s} yang bertindak melalui ρ(s) = diag(1, −1). Ruang W invarian. Kelas (a, b) + W hanya ditentukan oleh koordinat b. Aksi s mengirim kelas itu ke (a, −b) + W = (a, −b) + W. Jika wakil diganti menjadi (a + c, b), hasilnya tetap memiliki koordinat kedua −b. Verifikasi: selisih hasil dari kedua wakil adalah (c, 0) ∈ W. Latihan: Untuk aksi yang sama, tentukan aksi s pada kelas (3, 5) + W. (Kunci: s((3, 5) + W) = (3, −5) + W.)</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian ini memerlukan invariansi W. Tanpa syarat tersebut, rumus pada kelas kuosien belum tentu bebas dari pilihan wakil.</p>

<h4>Keterkaitan</h4>
<p>Subbab A menyediakan cara menguji invariansi W. Hasil subbab ini memungkinkan representasi pada V diturunkan menjadi representasi pada V/W.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3; James &amp; Liebeck (2001) Bab 4, Bab 7.</p>
</details>

<details>
<summary><h3>C. Jumlah dan irisan subrepresentasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa jumlah dan irisan subrepresentasi tetap invarian serta menggunakan fakta tersebut untuk membentuk subruang baru.</p>

<h4>Poin bahasan</h4>
<p>• Menjaga jumlah dua subruang. • Menjaga irisan dua subruang. • Membedakan jumlah dari jumlah langsung.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk subruang U, W ⊆ V, jumlahnya adalah U + W = {u + w : u ∈ U, w ∈ W}, sedangkan irisannya adalah U ∩ W. Keduanya merupakan subruang V. Jika U dan W invarian, aksi grup juga menjaga kedua subruang tersebut.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil x = u + w ∈ U + W. Langkah 2: Untuk setiap g ∈ G, hitung ρ(g)x = ρ(g)u + ρ(g)w; kedua suku berada berturut-turut dalam U dan W, sehingga hasil berada dalam U + W. Langkah 3: Jika x ∈ U ∩ W, maka ρ(g)x berada dalam U dan W sekaligus, jadi berada dalam U ∩ W. Penerapan pada g⁻¹ memberi kesamaan ρ(g)(U ∩ W) = U ∩ W.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil aksi S₃ pada ℚ³ dengan permutasi koordinat. Misalkan U = span((1, 1, 1)) dan W = {(x, y, z) ∈ ℚ³ : x + y + z = 0}. Kedua ruang invarian: permutasi tidak mengubah jumlah koordinat, dan mempertahankan vektor (1, 1, 1). Irisannya hanya {0}, sebab c(1, 1, 1) berada dalam W hanya jika 3c = 0, sehingga c = 0. Dimensi U + W adalah 1 + 2 = 3, maka U + W = ℚ³. Verifikasi: U ∩ W = {0} dan setiap vektor dapat ditulis sebagai jumlah unsur U dan W. Latihan: Tentukan U + W dan U ∩ W untuk U = span((1, 1, 1)) dan W yang sama. (Kunci: U + W = ℚ³ dan U ∩ W = {0}.)</p>

<h4>Batas Cakupan</h4>
<p>Hasil berlaku untuk subrepresentasi dalam representasi yang sama. Jumlah U + W tidak selalu merupakan jumlah langsung; hal itu memerlukan U ∩ W = {0}.</p>

<h4>Keterkaitan</h4>
<p>Subruang yang dibentuk melalui jumlah dapat dipakai untuk menggabungkan beberapa subrepresentasi. Gagasan ini kelak membantu pengelompokan salinan representasi tak tereduksi yang sejenis.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3; James &amp; Liebeck (2001) Bab 4, Bab 7.</p>
</details>

<details>
<summary><h3>D. Ketereduksian tidak menjamin pemecahan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan adanya subrepresentasi sejati dari adanya komplemen invarian, khususnya ketika karakteristik medan membagi orde grup.</p>

<h4>Poin bahasan</h4>
<p>• Menemukan subruang invarian sejati. • Menguji calon komplemen. • Menghindari asumsi ketereduksian penuh tanpa syarat.</p>

<h4>Definisi &amp; notasi</h4>
<p>Representasi disebut tereduksi jika mempunyai subrepresentasi sejati selain {0}. Representasi dapat diuraikan sebagai jumlah langsung dua subrepresentasi jika terdapat komplemen invarian bagi subrepresentasi tersebut. Ketereduksian saja tidak menjamin pemecahan seperti itu. Contoh berikut menggunakan medan 𝔽₃ berkarakteristik 3.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan grup C₃ = ⟨s⟩ pada V = 𝔽₃² dengan ρ(s) = J = [[1, 1], [0, 1]]. Langkah 2: Periksa J³ = I atas 𝔽₃ dan bahwa garis W = rentang((1, 0)) invarian. Langkah 3: Uji garis selain W yang direntang oleh (a, 1) untuk a ∈ 𝔽₃: J(a, 1) = (a + 1, 1) tidak sejajar dengan (a, 1). Maka W tidak mempunyai komplemen invarian.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk matriks J di atas atas 𝔽₃, J(1, 0) = (1, 0), sehingga W = rentang((1, 0)) invarian. Calon garis komplemen lainnya berbentuk rentang((a, 1)) dengan a ∈ {0, 1, 2}; namun J(0, 1) = (1, 1), J(1, 1) = (2, 1), dan J(2, 1) = (0, 1), tidak satu pun berada di garis asalnya. Verifikasi: ruang 𝔽₃² hanya memiliki empat garis (satu W dan tiga garis berbentuk rentang((a, 1))), sehingga seluruh calon komplemen telah gugur. Latihan: Hitung J³ atas 𝔽₃ dan simpulkan bahwa ρ mendefinisikan aksi C₃. (Kunci: J³ = [[1, 3], [0, 1]] ≡ [[1, 0], [0, 1]] = I (mod 3), sehingga s³ = e terpenuhi.)</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini hanya menunjukkan kegagalan pemecahan pada satu representasi dalam karakteristik yang membagi orde grup. Contoh ini bukan uraian menyeluruh tentang representasi modular.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menjelaskan mengapa keberadaan subrepresentasi tidak boleh disamakan dengan ketereduksian penuh. Teorema Maschke dan syarat karakteristiknya dibahas pada bagian lain.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3; James &amp; Liebeck (2001) Bab 4, Bab 7.</p>
</details>

<details>
<summary><h3>E. Invarian tidak sama dengan tetap titik demi titik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan subruang yang dipertahankan oleh grup dari subruang yang setiap vektornya tetap oleh semua unsur grup.</p>

<h4>Poin bahasan</h4>
<p>• Menafsirkan ρ(g)W = W. • Mengenali vektor tetap. • Menghindari penyamaan invariansi dengan tindakan trivial.</p>

<h4>Definisi &amp; notasi</h4>
<p>Subruang W invarian jika ρ(g)W = W untuk setiap g ∈ G. Sebaliknya, grup bertindak tetap titik demi titik pada W jika ρ(g)w = w untuk setiap g ∈ G dan setiap w ∈ W. Syarat kedua lebih kuat daripada invariansi. Ruang vektor tetap seluruh V ditulis Vᴳ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih unsur g ∈ G dan vektor tak nol w ∈ W. Langkah 2: Periksa apakah ρ(g)w merupakan kelipatan tak nol dari w; jika demikian, garis yang direntang w dapat tetap invarian meskipun w berubah. Langkah 3: Untuk menguji tindakan tetap titik demi titik pada W, periksa persamaan ρ(g)w = w bagi setiap vektor basis W dan setiap pembangkit g.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil grup S₃ yang bertindak pada garis W = span((1, −1, 0)) ⊆ ℂ³ dengan permutasi koordinat. Transposisi (12) mengirim (1, −1, 0) ke (−1, 1, 0), yaitu negatif vektor semula. Karena itu garis W dipertahankan, tetapi vektor (1, −1, 0) tidak tetap oleh (12). Verifikasi: hasilnya berada dalam W, sedangkan hasilnya tidak sama dengan vektor semula. Latihan: Untuk aksi tanda pada garis ℂ dengan transposisi yang bertindak melalui perkalian −1, apakah garis itu invarian dan apakah tindakannya tetap titik demi titik? (Kunci: Garisnya invarian, tetapi tindakan tidak tetap titik demi titik karena setiap vektor tak nol berubah tanda.)</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan membedakan invariansi ruang dari titik tetap bagi tindakan grup. Tidak dibahas klasifikasi seluruh ruang vektor tetap untuk representasi umum.</p>

<h4>Keterkaitan</h4>
<p>Pembedaan ini penting ketika membahas ruang Vᴳ dan tindakan pada hasil kali tensor. Invariansi suatu faktor tidak dengan sendirinya berarti setiap vektornya tetap oleh grup.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3; James &amp; Liebeck (2001) Bab 4, Bab 7.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Dual dan Perataan Uniter</h2></summary>
<p><strong>Catatan:</strong> Untuk menjaga urutan perkalian pada aksi dual, rumusnya memakai invers grup. Dalam bab ini, ρ*(g)φ = φ ∘ ρ(g⁻¹). Hasil kali dalam kompleks yang digunakan bersifat positif definit. Perataan uniter dibahas khusus untuk grup terhingga G atas ℂ.</p>

<details>
<summary><h3>A. Aksi Kontragradien</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun aksi kontragradien pada ruang dual dan menjelaskan mengapa invers grup diperlukan agar rumus tersebut memenuhi hukum representasi.</p>

<h4>Poin bahasan</h4>
<p>Aksi grup pada ruang dual; pembalikan urutan oleh invers; verifikasi hukum perkalian; hubungan rumus abstrak dengan matriks.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan ρ: G → GL(V) suatu representasi dan V* ruang semua fungsional linear V → ℂ. Aksi kontragradien ditetapkan oleh ρ*(g)φ = φ ∘ ρ(g⁻¹). Jadi, untuk v ∈ V, berlaku (ρ*(g)φ)(v) = φ(ρ(g⁻¹)v). Notasi GL(V) menyatakan grup operator linear yang dapat dibalik pada V.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan operator ρ*(h) lebih dahulu, lalu ρ*(g), dan evaluasi hasilnya pada v. Langkah 2: Gunakan definisi untuk memperoleh (ρ*(g)ρ*(h)φ)(v) = φ(ρ(h⁻¹)ρ(g⁻¹)v). Langkah 3: Karena h⁻¹g⁻¹ = (gh)⁻¹, hasil itu sama dengan (ρ*(gh)φ)(v), sehingga ρ*(g)ρ*(h) = ρ*(gh).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil G = C₃, dengan pembangkit g dan representasi satu dimensi ρ(g) = ζ, tempat ζ³ = 1 dan ζ ≠ 1. Pada ruang dual satu dimensi, ρ*(g) = ζ⁻¹ = ζ². Karena g² juga berorde tiga, ρ*(g²) = ζ⁻² = ζ. Maka ρ*(g)ρ*(g²) = ζ²ζ = 1 = ρ*(1), sesuai hukum perkalian. Dalam basis yang dipilih, rumus matriks dual adalah (ρ(g⁻¹))ᵀ, bukan negatif dari ρ(g)ᵀ. Latihan: Untuk ρ(g) = diag(ζ, 1), hitung ρ*(g) dan ρ*(g²), lalu verifikasi hasil kalinya. (Kunci: ρ*(g) = diag(ζ², 1), ρ*(g²) = diag(ζ, 1), dan hasil kalinya I.)</p>

<h4>Batas Cakupan</h4>
<p>Contoh memakai ruang kompleks berdimensi satu atau dua dan grup C₃. Rumus kontragradien berlaku pada ruang dual aljabar; contoh matriks hanya menggambarkan rumus dalam basis tertentu.</p>

<h4>Keterkaitan</h4>
<p>Alat: Definisi representasi dan ruang dual. Pemakai: Subbab B, C, dan D. Pada subbab B, definisi ini digunakan untuk menghitung pasangan evaluasi setelah aksi simultan. Pada subbab C, ruang representasi yang sama dilengkapi hasil kali dalam invarian. Catatan matriks merupakan ilustrasi, bukan pengganti bukti hukum perkalian.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3, §1.5; James &amp; Liebeck (2001) Bab 8, Bab 10.</p>
</details>

<details>
<summary><h3>B. Evaluasi Invarian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa pasangan evaluasi antara kovektor dan vektor tidak berubah apabila keduanya dikenai aksi grup yang bersesuaian.</p>

<h4>Poin bahasan</h4>
<p>Pemetaan evaluasi; aksi kontragradien pada kovektor; pembatalan aksi invers dengan aksi vektor; perbedaan pasangan bilinear dan bentuk Hermitian.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pemetaan evaluasi adalah ev: V* × V → ℂ dengan ev(φ, v) = φ(v). Pasangan ini bilinear: tidak ada konjugasi kompleks pada salah satu masukan. Aksi pada V* menggunakan ρ*(g), sedangkan aksi pada V menggunakan ρ(g).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil φ ∈ V*, v ∈ V, dan g ∈ G. Langkah 2: Substitusikan definisi aksi dual ke dalam evaluasi untuk memperoleh ev(ρ*(g)φ, ρ(g)v) = φ(ρ(g⁻¹)ρ(g)v). Langkah 3: Gunakan ρ(g⁻¹)ρ(g) = I; hasilnya φ(v), sehingga evaluasi invarian terhadap aksi simultan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₂, misalkan s bertindak pada ℂ² melalui diag(1, −1). Ambil v = (4, 5) dan φ(x, y) = 2x + 3y. Sebelum aksi, φ(v) = 8 + 15 = 23. Kovektor hasil aksi adalah ρ*(s)φ = 2x − 3y, sedangkan ρ(s)v = (4, −5). Evaluasinya 2·4 + (−3)(−5) = 23. Jadi pasangan tetap. Jika hanya kovektor yang dikenai aksi, nilainya menjadi 8 − 15 = −7. Latihan: Untuk φ(x, y) = x + 2y dan v = (3, 1), hitung evaluasi sebelum dan sesudah aksi simultan s. (Kunci: Nilai awal 5; kovektor menjadi x − 2y dan vektor menjadi (3, −1), sehingga nilai akhir 5.)</p>

<h4>Batas Cakupan</h4>
<p>Kovektor adalah fungsional linear, dan pasangan evaluasi yang digunakan bersifat bilinear. Pasangan ini bukan hasil kali dalam Hermitian, yang bersifat seskuilinear pada satu masukan.</p>

<h4>Keterkaitan</h4>
<p>Alat: Aksi kontragradien pada subbab A. Pemakai: Subbab C dan E. Sifat pembatalan aksi menjadi pola dasar untuk memahami invariansi bentuk lain. Jangan menyamakan evaluasi bilinear dengan hasil kali dalam yang akan dirata-ratakan pada subbab C.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3, §1.5; James &amp; Liebeck (2001) Bab 8, Bab 10.</p>
</details>

<details>
<summary><h3>C. Membentuk Hasil Kali Dalam Invarian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun hasil kali dalam invarian melalui perataan atas grup terhingga dan membuktikan bahwa hasilnya tetap positif definit.</p>

<h4>Poin bahasan</h4>
<p>Perataan atas semua unsur grup; penggantian indeks; invariansi terhadap aksi; kepositifan definit; peran faktor 1/|G|.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan ⟨·, ·⟩₀ adalah hasil kali dalam positif definit pada V. Untuk G terhingga, tetapkan ⟨v, w⟩<sub>G</sub> = (1/|G|)∑<sub>g∈G</sub>⟨ρ(g)v, ρ(g)w⟩₀. Konvensi tentang masukan yang seskuilinear mengikuti konvensi hasil kali dalam awal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Jumlahkan ⟨ρ(g)v, ρ(g)w⟩₀ untuk seluruh g ∈ G dan kalikan dengan 1/|G|. Langkah 2: Untuk h ∈ G, ganti indeks jumlah dengan k = gh; karena perkalian kanan oleh h mengacak unsur G, jumlahnya tidak berubah ketika v dan w diganti oleh ρ(h)v dan ρ(h)w. Langkah 3: Jika v ≠ 0, setiap ρ(g)v ≠ 0 karena ρ(g) dapat dibalik; setiap suku ⟨ρ(g)v, ρ(g)v⟩₀ positif, sehingga jumlahnya positif.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℂ², biarkan s menukar koordinat dan G = {1, s}. Mulai dari matriks hasil kali dalam H₀ = diag(1, 5). Matriks pertukaran P memenuhi PᵀH₀P = diag(5, 1). Rata-ratanya adalah (H₀ + PᵀH₀P)/2 = diag(3, 3), yang invarian terhadap P. Verifikasi: Pᵀ(3I)P = 3I. Latihan: Ulangi perataan untuk H₀ = diag(2, 8), lalu hitung nilai hasil kali dalam baru pada v = (1, i). (Kunci: Matriks rata-rata 5I; ⟨v, v⟩<sub>G</sub> = 5|1|² + 5|i|² = 10.)</p>

<h4>Batas Cakupan</h4>
<p>Perataan ini memerlukan G terhingga dan hasil kali dalam awal yang positif definit. Faktor 1/|G| digunakan di ℂ; konstruksi ini tidak menyatakan bahwa hasil serupa berlaku tanpa syarat pada setiap medan.</p>

<h4>Keterkaitan</h4>
<p>Alat: Representasi pada ruang V dan hasil kali dalam positif definit. Pemakai: Subbab D dan E. Invariansi hasil kali dalam menjadi dasar untuk memperoleh subruang ortogonal yang invarian. Perataan juga menjelaskan mengapa representasi atas ℂ dapat diperlakukan dengan operator uniter setelah bentuk yang sesuai dipilih.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3, §1.5; James &amp; Liebeck (2001) Bab 8, Bab 10.</p>
</details>

<details>
<summary><h3>D. Nilai Eigen Merupakan Akar Satuan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa nilai eigen operator yang mewakili unsur berorde terhingga adalah akar satuan, lalu menyimpulkan hubungan antara karakter unsur dan karakter inversnya.</p>

<h4>Poin bahasan</h4>
<p>Orde unsur; polinom minimal; pemisahan akar polinom Xᵐ − 1 di ℂ; nilai eigen ber modulus satu; hubungan jejak dan konjugat kompleks.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan g ∈ G berorde m dan A = ρ(g). Maka Aᵐ = I. Karakter representasi didefinisikan oleh χ(g) = tr(ρ(g)), dengan tr menyatakan jejak matriks. Notasi λ dipakai untuk nilai eigen A.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Dari Aᵐ = I, simpulkan bahwa polinom minimal A membagi Xᵐ − 1. Langkah 2: Di ℂ, polinom Xᵐ − 1 mempunyai akar berbeda, sehingga A dapat didiagonalkan dan setiap nilai eigennya λ memenuhi λᵐ = 1. Langkah 3: Karena |λ| = 1, berlaku λ⁻¹ = λ̄; menjumlahkan nilai eigen menunjukkan χ(g⁻¹) = χ̄(g).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₄, ambil representasi ρ(g) = diag(i, −1). Maka χ(g) = i − 1. Untuk invers, ρ(g⁻¹) = diag(−i, −1), sehingga χ(g⁻¹) = −i − 1. Ini sama dengan konjugat kompleks χ(g), yaitu −i − 1. Verifikasi dilakukan langsung dengan menjumlahkan kedua nilai eigen pada masing-masing matriks. Latihan: Hitung χ(g²) dan χ((g²)⁻¹), lalu periksa hubungan konjugasinya. (Kunci: ρ(g²) = diag(−1, 1), sehingga χ(g²) = 0; g² adalah invers dirinya sendiri dan χ((g²)⁻¹) = 0.)</p>

<h4>Batas Cakupan</h4>
<p>Kesimpulan nilai eigen sebagai akar satuan memakai orde unsur yang terhingga dan medan ℂ. Pernyataan tentang modulus dan konjugat kompleks tidak dapat dipindahkan begitu saja ke medan umum.</p>

<h4>Keterkaitan</h4>
<p>Alat: Representasi grup terhingga atas ℂ. Pemakai: Bab tentang karakter representasi dual dan hasil kali tensor. Hubungan χ(g⁻¹) = χ̄(g) menjelaskan mengapa karakter dual berkaitan dengan konjugat karakter. Pembuktian ini memakai jejak, bukan anggapan bahwa setiap matriks representasi sejak awal diagonal.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3, §1.5; James &amp; Liebeck (2001) Bab 8, Bab 10.</p>
</details>

<details>
<summary><h3>E. Komplemen Ortogonal Invarian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa komplemen ortogonal subruang invarian juga invarian apabila ruang dilengkapi hasil kali dalam invarian.</p>

<h4>Poin bahasan</h4>
<p>Komplemen ortogonal; pemindahan operator melalui hasil kali dalam; penggunaan invers; penurunan invariansi; hubungan dengan ketereduksian penuh.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk subruang W ⊆ V, komplemen ortogonalnya adalah W⊥ = {v ∈ V: ⟨v, w⟩ = 0 untuk setiap w ∈ W}. Hasil kali dalam diasumsikan invarian, yakni ⟨ρ(g)v, ρ(g)w⟩ = ⟨v, w⟩ untuk g ∈ G. Subruang W disebut invarian apabila ρ(g)W ⊆ W bagi setiap g.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil v ∈ W⊥, g ∈ G, dan w ∈ W. Langkah 2: Dari invariansi hasil kali dalam, diperoleh ⟨ρ(g)v, w⟩ = ⟨v, ρ(g⁻¹)w⟩. Langkah 3: Karena W invarian, ρ(g⁻¹)w ∈ W; ruas kanan bernilai nol. Maka ρ(g)v ∈ W⊥, sehingga W⊥ invarian. Positif definit memberi V = W ⊕ W⊥.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℂ² dengan hasil kali dalam standar, grup C₂ bertindak dengan menukar koordinat. Ambil W = span{(1, 1)}. Vektor tegak lurusnya memenuhi x + y = 0, jadi W⊥ = span{(1, −1)}. Pertukaran koordinat menetapkan (1, 1) dan mengirim (1, −1) ke (−1, 1), yang tetap berada di W⊥. Verifikasi ini menunjukkan bahwa kedua garis tersebut invarian dan ℂ² merupakan jumlah langsungnya. Latihan: Untuk aksi permutasi S₃ pada ℂ³, ambil W sebagai garis yang direntang (1, 1, 1). Tentukan W⊥ dan verifikasi invariansinya. (Kunci: W⊥ = {(x, y, z): x + y + z = 0}; permutasi koordinat mempertahankan jumlah koordinat.)</p>

<h4>Batas Cakupan</h4>
<p>Bukti memerlukan hasil kali dalam positif definit yang invarian dan subruang W yang invarian. Tanpa invariansi hasil kali dalam, komplemen ortogonal terhadap bentuk awal belum tentu invarian. Untuk grup terhingga atas ℂ, subbab C menyediakan hasil kali dalam yang memenuhi syarat tersebut.</p>

<h4>Keterkaitan</h4>
<p>Alat: Perataan hasil kali dalam pada subbab C dan definisi subruang invarian. Pemakai: Pembahasan ketereduksian penuh dan pemisahan representasi menjadi jumlah langsung. Komplemen ortogonal memberi cara membangun suplemen invarian dalam kasus kompleks ini. Hasil tersebut tidak menggantikan pembuktian untuk medan umum dengan karakteristik yang tidak membagi orde grup.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3, §1.5; James &amp; Liebeck (2001) Bab 8, Bab 10.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Tensor, Hom, dan invarian</h2></summary>
<p><strong>Catatan:</strong> Aksi hasil kali tensor grup merupakan hasil kali dua operator. Definisi Bab: g(v⊗w)=ρ(g)v⊗σ(g)w dan g·T=σ(g)Tρ(g⁻¹) pada Hom(V, W). Batas Bab: Aljabar linear tensor pada Buku 29 dirujuk dan tidak diulang.</p>

<details>
<summary><h3>A. Aksi tensor terdefinisi dengan baik</h3></summary>
<p><strong>Catatan:</strong> Tetapkan aksi pada V⊗W melalui aksi pada masing-masing faktor dan periksa hukum komposisi grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan peta terinduksi ρ(g)⊗σ(g) dan memeriksa bahwa aksi tensor memenuhi hukum grup.</p>
<h4>Poin bahasan</h4>
<p>Aksi pada tensor, hukum komposisi, dan dimensi hasil kali ruang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ pada V dan σ pada W, tetapkan T<sub>g</sub>=ρ(g)⊗σ(g), sehingga g(v⊗w)=ρ(g)v⊗σ(g)w. Dimensi V⊗W adalah dim V dikali dim W.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung T<sub>g</sub>T<sub>h</sub>=(ρ(g)ρ(h))⊗(σ(g)σ(h)). Langkah 2: Gunakan hukum representasi pada setiap faktor untuk memperoleh T<sub>g</sub>T<sub>h</sub>=T<sub>gh</sub>. Langkah 3: Karena T<sub>1</sub> = I, peta g↦T<sub>g</sub> adalah representasi pada V⊗W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk grup S₃, hasil kali tensor dua representasi tanda berdimensi satu adalah trivial: transposisi bertindak dengan (−1)(−1)=1, sehingga T<sub>g</sub>=1 untuk semua g. Latihan: Jika dim V=2 dan dim W=3, tentukan dim V⊗W. (Kunci: 6.)</p>
<h4>Batas Cakupan</h4>
<p>Grup G berhingga, V dan W berdimensi hingga atas ℂ, dan aksi pada tensor adalah hasil kali operator dari kedua faktor.</p>
<h4>Keterkaitan</h4>
<p>Bekal aljabar linear tensor tersedia pada B29-06A; bagian ini menjadi dasar untuk aksi Hom, identifikasi tensor-Hom, dan vektor tetap pada bagian berikutnya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.5; James &amp; Liebeck (2001) Bab 10, Bab 19.</p>
</details>

<details>
<summary><h3>B. Aksi Hom sebagai konjugasi</h3></summary>
<p><strong>Catatan:</strong> Aksi pada ruang pemetaan menggabungkan aksi pada kodomain dan aksi invers pada domain; pemetaan tetapnya adalah pemetaan ekuivarian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung aksi berturut-turut pada A∈Hom(V,W) dan mengenali pemetaan ekuivarian sebagai vektor tetap.</p>
<h4>Poin bahasan</h4>
<p>Aksi g·A, invers hasil kali grup, serta kaitan vektor tetap dengan pemetaan ekuivarian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ pada V dan σ pada W, definisikan g·A=σ(g)Aρ(g⁻¹). Ruang Hom(V,W) menjadi representasi dengan aksi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan h pada A, sehingga h·A=σ(h)Aρ(h⁻¹). Langkah 2: Terapkan g dan gunakan definisi aksi untuk memperoleh g·(h·A)=σ(g)σ(h)Aρ(h⁻¹)ρ(g⁻¹). Langkah 3: Karena (gh)⁻¹=h⁻¹g⁻¹, hasilnya sama dengan σ(gh)Aρ((gh)⁻¹); A tetap tepat ketika σ(g)A=Aρ(g) untuk setiap g.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil V=W sebagai representasi tanda S₃ dan A sebagai perkalian skalar dengan 2. Kedua faktor tanda saling menghapus dalam aksi Hom, jadi g·A=A untuk setiap g. Latihan: Untuk g=h sebagai transposisi, hitung g·(h·A) ketika A adalah perkalian skalar dengan 3. (Kunci: 3, sebab g²=1 dan kedua tanda berkalikan menjadi 1.)</p>
<h4>Batas Cakupan</h4>
<p>Grup G berhingga; V dan W berdimensi hingga atas ℂ; aksi Hom menggunakan operator ρ(g⁻¹) pada domain.</p>
<h4>Keterkaitan</h4>
<p>Bagian A menyediakan aksi tensor yang menjadi dasar; hasil ini digunakan pada identifikasi V*⊗W dengan Hom(V,W) dan perataan representasi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.5; James &amp; Liebeck (2001) Bab 10, Bab 19.</p>
</details>

<details>
<summary><h3>C. Identifikasi tensor dual dengan Hom</h3></summary>
<p><strong>Catatan:</strong> Jika V berdimensi hingga, tensor V*⊗W dapat diidentifikasi dengan ruang pemetaan dari V ke W, dan identifikasi itu menghormati aksi grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan identifikasi Φ:V*⊗W→Hom(V,W) dan memeriksa bahwa Φ ekuivarian.</p>
<h4>Poin bahasan</h4>
<p>Identifikasi tensor-Hom, aksi dual, dan kemunculan invers pada faktor dual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tetapkan Φ(φ⊗w)(v)=φ(v)w, lalu perluas secara linear. Aksi dual pada V* adalah (g·φ)(v)=φ(ρ(g⁻¹)v), sedangkan aksi W diberikan oleh σ(g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Aksi tensor membawa φ⊗w ke (φ∘ρ(g⁻¹))⊗σ(g)w. Langkah 2: Terapkan Φ pada v untuk memperoleh φ(ρ(g⁻¹)v)σ(g)w. Langkah 3: Ini sama dengan σ(g)Φ(φ⊗w)ρ(g⁻¹)(v), sehingga Φ ekuivarian dan merupakan isomorfisme saat V berdimensi hingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil V=ℂ² dengan basis e₁,e₂, W=ℂ, dan φ₁ dual terhadap e₁; Φ(φ₁⊗1) adalah pemetaan (x,y)↦x. Latihan: Tentukan dim V*⊗W jika dim V=2 dan dim W=3. (Kunci: 6, sama dengan dim Hom(V,W).)</p>
<h4>Batas Cakupan</h4>
<p>V harus berdimensi hingga agar pemetaan Φ menjadi isomorfisme; aksi dual menggunakan invers dan semua ruang dianggap berdimensi hingga atas ℂ.</p>
<h4>Keterkaitan</h4>
<p>Identifikasi ini menghubungkan aksi tensor pada bagian A dengan aksi Hom pada bagian B, serta membantu membaca invarian sebagai pemetaan ekuivarian.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.5; James &amp; Liebeck (2001) Bab 10, Bab 19.</p>
</details>

<details>
<summary><h3>D. Vektor tetap pada tensor</h3></summary>
<p><strong>Catatan:</strong> Tensor dua vektor tetap selalu memberi vektor tetap, tetapi ruang semua vektor tetap pada tensor dapat lebih besar daripada hasil kali tensor ruang tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan V<sup>G</sup>⊗W<sup>G</sup> dari (V⊗W)<sup>G</sup> dan menunjukkan bahwa inklusi di antara keduanya dapat ketat.</p>
<h4>Poin bahasan</h4>
<p>Inklusi alami ruang tetap, representasi tanda, dan vektor tetap yang muncul melalui pasangan faktor.</p>
<h4>Definisi &amp; notasi</h4>
<p>V<sup>G</sup> adalah subruang v∈V yang memenuhi g·v=v untuk semua g∈G; definisi serupa berlaku pada W dan V⊗W. Pemetaan v⊗w↦v⊗w memberi inklusi V<sup>G</sup>⊗W<sup>G</sup> ke dalam (V⊗W)<sup>G</sup>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil G=S₃ dan V=W sebagai representasi tanda berdimensi satu. Langkah 2: Transposisi bertindak dengan −1, sehingga V<sup>G</sup>=W<sup>G</sup>=0. Langkah 3: Pada V⊗W, transposisi bertindak dengan (−1)(−1)=1, sehingga (V⊗W)<sup>G</sup> berdimensi satu dan inklusi tadi ketat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada contoh S₃ tersebut, dim(V<sup>G</sup>⊗W<sup>G</sup>)=0, sedangkan dim((V⊗W)<sup>G</sup>)=1. Latihan: Jika kedua faktor diganti representasi trivial berdimensi satu, tentukan kedua dimensi ruang tetap itu. (Kunci: Keduanya 1.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan representasi kompleks berdimensi satu untuk G=S₃; “tetap” berarti tetap oleh setiap unsur grup.</p>
<h4>Keterkaitan</h4>
<p>Bagian A memberi aksi tensor yang dipakai untuk menghitung ruang tetap; bagian E menggunakan operator perataan untuk memproyeksikan ke ruang tetap.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.5; James &amp; Liebeck (2001) Bab 10, Bab 19.</p>
</details>

<details>
<summary><h3>E. Operator perataan untuk invarian</h3></summary>
<p><strong>Catatan:</strong> Rata-rata operator representasi menghasilkan proyeksi ke subruang vektor tetap, asalkan orde grup dapat dibagi di medan yang digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan E, membuktikan bahwa citranya adalah V<sup>G</sup>, dan menyimpulkan E²=E.</p>
<h4>Poin bahasan</h4>
<p>Rata-rata atas grup, citra operator, aksi pada vektor tetap, dan sifat idempoten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ pada V, tetapkan E=(1/|G|)Σ<sub>g∈G</sub>ρ(g). Operator ini merata-ratakan semua aksi grup pada suatu vektor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk h∈G, susun ulang penjumlahan dengan mengganti g oleh hg; diperoleh ρ(h)E=E, sehingga setiap vektor dalam citra E tetap. Langkah 2: Jika v∈V<sup>G</sup>, maka Ev=(1/|G|)|G|v=v. Langkah 3: Karena E bernilai di V<sup>G</sup> dan identitas pada V<sup>G</sup>, diperoleh Im E=V<sup>G</sup> dan E²=E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S₃ pada representasi tanda, jumlah nilai representasi adalah 1+3(−1)+2(1)=0, sehingga E=0 dan citranya sama dengan V<sup>G</sup>=0. Latihan: Jika ρ trivial berdimensi dua, tentukan E dan jejaknya. (Kunci: E=I, jejak E=2.)</p>
<h4>Batas Cakupan</h4>
<p>G berhingga dan medan memiliki karakteristik nol, sehingga |G| dapat dibagi; penjumlahan yang digunakan selalu berhingga.</p>
<h4>Keterkaitan</h4>
<p>Operator ini merangkum ruang tetap yang dibahas pada bagian D dan menjadi alat dasar untuk mereduksi representasi dalam bagian-bagian berikutnya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.5; James &amp; Liebeck (2001) Bab 10, Bab 19.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Perataan Proyeksi Maschke</h2></summary>
<p><strong>Catatan:</strong> Proyeksi biasa dibuat ekuivarian dengan perataan atas seluruh grup. Definisi Bab: k medan dengan |G| dapat dibalik; W invarian, P:V→W retraksi linear; P̄ = (1/|G|)Σρ(g)Pρ(g⁻¹). Batas Bab: Syarat karakteristik k tidak membagi |G| bersifat wajib.</p>
<p>Misalkan ρ: G → GL(V) representasi, W subrepresentasi, dan P: V → W retraksi linear. Definisikan P̄ = (1/|G|)Σ<sub>g∈G</sub>ρ(g)Pρ(g<sup>−1</sup>); teorema Maschke menyatakan bahwa setiap subrepresentasi memiliki komplemen invarian jika karakteristik k tidak membagi |G|.</p>
<details>
<summary><h3>A. Memilih Retraksi Linear</h3></summary>
<p><strong>Catatan:</strong> Langkah awal ialah membangun retraksi linear P yang identik pada W. P belum harus ekuivarian; perataan pada subbab berikutnya yang menghasilkan sifat tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memperluas basis W menjadi basis V dan menentukan P dengan melengkapi W secara linear. Ilustrasi basis di sini mengandaikan V berdimensi hingga.</p>
<h4>Poin bahasan</h4>
<p>Perluas basis W ke V, lalu tetapkan P identik pada W dan nol pada vektor basis tambahan. Konstruksi itu memberi P|<sub>W</sub> = id<sub>W</sub>, tetapi umumnya belum ekuivarian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Retraksi linear P: V → W memenuhi P(w) = w untuk setiap w ∈ W. Dalam teorema Maschke, W invarian dan |G| dapat dibalik di k; perataan P didefinisikan sebagai P̄ = (1/|G|)Σ<sub>g∈G</sub>ρ(g)Pρ(g<sup>−1</sup>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih basis W dan perluas menjadi basis V. Langkah 2: Kirim setiap vektor basis W ke dirinya sendiri dan setiap vektor tambahan ke nol. Langkah 3: Perluas secara linear; periksa bahwa P|<sub>W</sub> = id<sub>W</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk V = k² dan W = span{(1,1)}, pilih basis V berupa (1,1), (0,1); definisikan P(1,1) = (1,1) dan P(0,1) = 0. Dalam basis standar, P(1,0) = P((1,1)−(0,1)) = (1,1) dan P(0,1) = (0,0), sehingga P = [[1,0],[1,0]], P² = P, dan citranya W, tetapi P belum tentu komutatif dengan aksi grup. Latihan: Tentukan P jika vektor basis tambahan dipilih (1,0) dengan P(1,0) = 0 dan P(1,1) = (1,1). (Kunci: P(0,1) = (1,1), sehingga P = [[0,1],[0,1]].)</p>
<h4>Batas Cakupan</h4>
<p>Pemilihan basis dan perluasannya berlaku langsung untuk ruang berdimensi hingga; keberadaan komplemen linear juga berlaku bagi ruang vektor umum dengan menggunakan basis Hamel. Hasil ini belum menjamin komplemen invarian.</p>
<h4>Keterkaitan</h4>
<p>Retraksi ini menjadi masukan bagi perataan pada subbab B. Sifat W invarian dan |G| dapat dibalik diperlukan untuk membuktikan sifat-sifat P̄.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3–§1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>
<details>
<summary><h3>B. Citra dan Pembatasan P̄</h3></summary>
<p><strong>Catatan:</strong> Setiap konjugat P memiliki citra di W dan bertindak sebagai identitas pada W. Karena itu, rata-ratanya tetap merupakan retraksi ke W.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa citra setiap konjugat P berada di W dan bahwa setiap konjugat membatasi diri sebagai identitas pada W. Kedua sifat ini menunjukkan bahwa P̄ juga retraksi.</p>
<h4>Poin bahasan</h4>
<p>Tulis P<sub>g</sub> = ρ(g)Pρ(g<sup>−1</sup>). Invariansi W memastikan P<sub>g</sub>(V) ⊆ W dan, untuk w ∈ W, P<sub>g</sub>(w) = w.</p>
<h4>Definisi &amp; notasi</h4>
<p>Konjugat P<sub>g</sub> ialah operator ρ(g)Pρ(g<sup>−1</sup>). Perataan P̄ = (1/|G|)Σ<sub>g∈G</sub>P<sub>g</sub> terdefinisi apabila |G| dapat dibalik di k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk v ∈ V, P(ρ(g<sup>−1</sup>)v) berada di W. Langkah 2: Karena W invarian, ρ(g) membawa hasil itu kembali ke W; untuk w ∈ W, P<sub>g</sub>(w) = w. Langkah 3: Rata-ratakan, lalu simpulkan Im P̄ ⊆ W dan P̄|<sub>W</sub> = id<sub>W</sub>, sehingga P̄² = P̄.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk C₂ yang menukar koordinat pada k², ambil W = span{(1,1)} dan P = [[1,0],[1,0]]. Jika S = [[0,1],[1,0]], maka SPS = [[0,1],[0,1]] dan P̄ = (P + SPS)/2 = [[1,1],[1,1]]/2; citranya W dan P̄ bertindak identik pada W. Latihan: Tunjukkan P̄(1,1) = (1,1). (Kunci: P̄(1,1) = (1,1), sebab jumlah kedua koordinat dibagi dua.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen memerlukan W invarian, P retraksi, dan |G| dapat dibalik di k. Identitas P̄² = P̄ merupakan akibat dari citra P̄ yang berada di W dan pembatasannya sebagai identitas, bukan asumsi terpisah.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan retraksi linear yang dirata-ratakan di sini. Sifat-sifat P̄ yang telah dibuktikan dipakai untuk menghitung invariansi terhadap aksi grup pada subbab C.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3–§1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>
<details>
<summary><h3>C. Ekuivariansi Rata-Rata</h3></summary>
<p><strong>Catatan:</strong> Penggantian indeks dalam jumlah atas G membuktikan bahwa P̄ komutatif dengan seluruh aksi grup. Inilah alasan perataan mengubah retraksi linear menjadi pemetaan ekuivarian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonjugasi P̄ oleh ρ(h) dan mengganti indeks penjumlahan. Hasilnya berlaku untuk setiap h ∈ G.</p>
<h4>Poin bahasan</h4>
<p>Hitung ρ(h)P̄ρ(h<sup>−1</sup>), lalu gunakan bahwa g ↦ hg merupakan permutasi G. Dengan demikian jumlahnya tidak berubah dan P̄ ekuivarian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan P̄ = (1/|G|)Σ<sub>g∈G</sub>ρ(g)Pρ(g<sup>−1</sup>). Pemetaan P̄ ekuivarian jika ρ(h)P̄ = P̄ρ(h) untuk setiap h ∈ G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Konjugasikan jumlah, sehingga ρ(h)P̄ρ(h<sup>−1</sup>) = (1/|G|)Σ<sub>g∈G</sub>ρ(hg)Pρ((hg)<sup>−1</sup>). Langkah 2: Ganti indeks dengan x = hg; ketika g menjelajahi G, x juga menjelajahi G. Langkah 3: Jumlah menjadi P̄, maka ρ(h)P̄ρ(h<sup>−1</sup>) = P̄.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk C₂ = {1,s}, rata-rata P adalah (P + SPS)/2. Mengonjugasi hasil itu oleh S menukar suku P dan SPS, sehingga S P̄ S = P̄; pada contoh [[1,0],[1,0]], hasilnya [[1,1],[1,1]]/2. Latihan: Hitung S P̄ S untuk matriks hasil tersebut. (Kunci: [[1,1],[1,1]]/2, sebab matriks itu tidak berubah ketika baris dan kolom ditukar serentak.)</p>
<h4>Batas Cakupan</h4>
<p>Grup harus terhingga agar jumlah konjugat yang digunakan terdefinisi sebagai jumlah berhingga. Pembagian dengan |G| mensyaratkan |G| dapat dibalik di k.</p>
<h4>Keterkaitan</h4>
<p>Subbab B membuktikan bahwa P̄ merupakan retraksi, sedangkan subbab ini membuktikan ekuivariansi. Kedua sifat tersebut menghasilkan komplemen invarian melalui kernel pada subbab D.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3–§1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>
<details>
<summary><h3>D. Komplemen Invariant dari Kernel</h3></summary>
<p><strong>Catatan:</strong> Kernel retraksi ekuivarian invarian terhadap G. Setiap v ∈ V terurai sebagai jumlah unsur W dan unsur kernel, sehingga V merupakan jumlah langsung kedua subrepresentasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa U = ker P̄ invarian dan bahwa V = W ⊕ U. Ini menyelesaikan konstruksi komplemen invarian bagi W.</p>
<h4>Poin bahasan</h4>
<p>Ekuivariansi memastikan bahwa aksi grup mempertahankan kernel. Sifat retraksi memastikan bahwa irisannya dengan W nol dan setiap vektor memiliki uraian yang diperlukan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tetapkan U = ker P̄, dengan P̄ ekuivarian serta P̄|<sub>W</sub> = id<sub>W</sub>. Simbol W ⊕ U menyatakan jumlah langsung, yaitu V = W + U dan W ∩ U = {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Jika u ∈ U, maka P̄ρ(g)u = ρ(g)P̄u = 0, sehingga ρ(g)u ∈ U. Langkah 2: Tulis v = P̄v + (v − P̄v); suku pertama berada di W dan suku kedua di U. Langkah 3: Jika w ∈ W ∩ U, maka w = P̄w = 0, sehingga V = W ⊕ U.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk aksi C₂ yang menukar koordinat pada k², W = span{(1,1)} dan P̄ = [[1,1],[1,1]]/2. Kernel P̄ = span{(1,−1)}, sehingga k² = span{(1,1)} ⊕ span{(1,−1)} apabila karakteristik k bukan 2. Latihan: Uraikan (3,1) sebagai jumlah vektor dari kedua garis tersebut. (Kunci: (3,1) = (2,2) + (1,−1).)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku ketika P̄ adalah retraksi ekuivarian ke W; konstruksi perataan menjaminnya jika G terhingga dan |G| dapat dibalik di k. Jika syarat karakteristik gagal, teorema Maschke tidak dapat disimpulkan dari argumen ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menyediakan ekuivariansi yang diperlukan untuk invariansi kernel. Subbab E menunjukkan secara konkret mengapa pembagian dengan orde grup penting.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3–§1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>
<details>
<summary><h3>E. Kegagalan Pembagian Modular</h3></summary>
<p><strong>Catatan:</strong> Jika karakteristik medan membagi orde grup, rata-rata mungkin tidak terdefinisi dan subrepresentasi dapat tidak memiliki komplemen invarian. Contoh berikut menunjukkan kegagalan itu untuk C₂ di atas F₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa representasi konkret yang tidak semisederhana ketika karakteristik membagi orde grup. Contoh ini membatasi kesimpulan teorema Maschke, bukan menyangkalnya dalam syarat yang berlaku.</p>
<h4>Poin bahasan</h4>
<p>Ambil G = C₂, k = F₂, dan J = [[1,1],[0,1]]. Garis span{e₁} invarian, tetapi tidak memiliki komplemen invarian; di F₂, satu-satunya nilai eigen J adalah 1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi ditentukan oleh J, dengan J² = I sehingga J merepresentasikan unsur berorde dua. Untuk v = (x,y), diperoleh (J − I)v = (y,0), maka ruang vektor tetapnya tepat span{e₁}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung J² = I dan (J − I)(x,y) = (y,0); jadi vektor tetap hanya kelipatan e₁. Langkah 2: Komplemen invarian bagi span{e₁} harus berupa garis invarian yang berbeda, tetapi setiap garis invarian harus memiliki vektor tetap karena J bertindak sebagai identitas pada garis satu dimensi di F₂. Langkah 3: Tidak ada garis tetap lain, sehingga komplemen invarian tidak ada; selain itu, |C₂| = 0 di F₂ dan 1/|C₂| tidak terdefinisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Garis di F₂² dibangkitkan oleh (1,0), (0,1), atau (1,1). Matriks J mempertahankan span{(1,0)} saja: J(0,1) = (1,1) dan J(1,1) = (0,1), sehingga tidak ada komplemen invarian bagi span{e₁}. Latihan: Tentukan bayangan J dari ketiga vektor pembangkit itu dan simpulkan garis mana yang invarian. (Kunci: J(1,0) = (1,0), J(0,1) = (1,1), J(1,1) = (0,1); hanya garis span{(1,0)} invarian.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini khusus untuk C₂ di atas F₂, dengan karakteristik 2 membagi orde grup. Perataan tidak dapat dilakukan karena pembagian dengan 2 tidak tersedia di medan tersebut.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–D membangun komplemen invarian dengan asumsi orde grup dapat dibalik; contoh ini memperlihatkan perlunya asumsi itu. Subbab berikutnya dapat beralih ke pemilihan subruang invarian minimal tanpa menganggap contoh ini sebagai teorema umum.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.3–§1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Teorema Maschke dan keteruraian lengkap</h2></summary>
<p><strong>Catatan:</strong> Induksi terhadap dimensi menghasilkan jumlah langsung terhingga dari representasi tak tereduksi. Definisi Bab: G grup terhingga, karakteristik k tidak membagi |G|; tak tereduksi berarti tak nol tanpa subruang invarian sejati tak nol. Batas Bab: Keteruraian penuh tidak berlaku untuk setiap aljabar Lie.</p>

<details>
<summary><h3>A. Memilih submodul minimal</h3></summary>
<p><strong>Catatan:</strong> Dimensi hingga menjamin adanya subruang invarian taknol yang berdimensi sekecil mungkin; minimalitasnya langsung memberi ketaktereduksian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih subruang invarian taknol berdimensi minimum dan membuktikan bahwa subruang tersebut tak tereduksi.</p>
<h4>Poin bahasan</h4>
<p>• Memilih subruang invarian taknol. • Memakai dimensi positif minimum. • Menyimpulkan ketaktereduksian tanpa menganggap pilihan subruang itu unik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan G grup terhingga, k medan dengan karakteristik tidak membagi |G|, dan V representasi berdimensi hingga. Subruang S invarian jika gS ⊆ S untuk setiap g dalam G; representasi tak tereduksi adalah representasi taknol tanpa subruang invarian sejati taknol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Dari semua subruang invarian taknol di V, pilih S yang dimensinya minimum; pilihan ini ada karena V berdimensi hingga. Langkah 2: Andaikan terdapat U invarian dengan 0 ⊊ U ⊊ S; maka dimensi U positif dan lebih kecil daripada dimensi S. Langkah 3: Pertentangan dengan minimalitas menunjukkan bahwa S tak tereduksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk representasi trivial pada ℂ², setiap garis invarian; pilih S = ℂ(1,0), berdimensi 1, sehingga tak memiliki subruang sejati taknol. Representasi nol adalah jumlah langsung kosong, bukan representasi tak tereduksi. Latihan: Tentukan subruang tak tereduksi minimum pada ℂ³ dengan aksi trivial. (Kunci: setiap garis, misalnya ℂ(1,0,0), berdimensi 1 dan tak tereduksi.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen memilih S berlaku bagi representasi berdimensi hingga, tetapi belum membuktikan bahwa S memiliki komplemen invarian. Keberadaan komplemen dalam bab ini memerlukan teorema Maschke dan asumsi karakteristik yang dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Bekal untuk subbab B: subrepresentasi tak tereduksi S yang dipilih dapat dipisahkan dari V dengan komplemen invarian. Jangan menyimpulkan bahwa pilihan S atau komplemennya kanonik; yang dibuktikan ialah keberadaan.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>

<details>
<summary><h3>B. Induksi dekomposisi</h3></summary>
<p><strong>Catatan:</strong> Teorema Maschke menyediakan komplemen invarian bagi subrepresentasi, lalu induksi pada dimensi menghasilkan dekomposisi hingga menjadi representasi tak tereduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan komplemen Maschke dan induksi dimensi untuk menguraikan setiap representasi berdimensi hingga sebagai jumlah langsung representasi tak tereduksi.</p>
<h4>Poin bahasan</h4>
<p>• Mengambil komplemen invarian. • Mengurangi dimensi pada setiap tahap. • Mengakhiri proses pada representasi nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Maschke menyatakan bahwa, jika G terhingga dan karakteristik k tidak membagi |G|, setiap subrepresentasi W dari V mempunyai komplemen invarian U, sehingga V = W ⊕ U. Semua pemetaan dan dekomposisi yang digunakan menghormati aksi G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Jika V taknol, gunakan subbab A untuk memilih subrepresentasi tak tereduksi S. Langkah 2: Terapkan teorema Maschke untuk memperoleh V = S ⊕ U dengan U invarian. Langkah 3: Karena dimensi U lebih kecil daripada dimensi V, induksi menguraikan U menjadi jumlah langsung hingga representasi tak tereduksi; kasus dasar V = 0 adalah jumlah langsung kosong.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk aksi permutasi S₃ pada ℂ³, garis diagonal D = ℂ(1,1,1) invarian dan bidang W = {(x,y,z): x+y+z=0} invarian. Karena 3 taknol di ℂ, proyeksi ke D ialah (x,y,z) ↦ ((x+y+z)/3)(1,1,1), sehingga ℂ³ = D ⊕ W dengan dimensi 1+2=3. Latihan: Berapa dimensi komplemen W terhadap garis D di atas? (Kunci: 2, sebab dimensi ℂ³ adalah 3 dan dimensi D adalah 1.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan memerlukan representasi berdimensi hingga serta karakteristik medan yang tidak membagi |G|. Dekomposisi menjadi jumlah langsung tidak berarti setiap pilihan suku langsung tertanam secara kanonik di dalam V.</p>
<h4>Keterkaitan</h4>
<p>Hasil subbab ini dipakai pada subbab C untuk mengenali kuosien V/W dengan komplemen invarian. Pada subbab D, keberadaan dekomposisi memungkinkan semua suku langsung bertipe sama dikelompokkan bersama.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>

<details>
<summary><h3>C. Kuosien semisederhana</h3></summary>
<p><strong>Catatan:</strong> Komplemen invarian mengidentifikasi kuosien dengan subrepresentasi, sehingga sifat keteruraian lengkap turun ke kuosien pada kondisi Maschke.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa kuosien V/W ekuivalen dengan komplemen invarian U ketika V = W ⊕ U, lalu menerapkan hasil dekomposisi.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan dekomposisi invarian. • Membangun pemetaan dari U ke V/W. • Menurunkan keteruraian kuosien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subrepresentasi W ⊆ V, kuosien V/W mempunyai aksi g(v+W) = gv+W. Jika V = W ⊕ U sebagai representasi, pemetaan ekuivarian berarti pemetaan yang menghormati aksi G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Definisikan f: U → V/W dengan f(u) = u+W; pemetaan ini menghormati aksi G. Langkah 2: Jika f(u)=0, maka u berada di U ∩ W = 0, sehingga f injektif. Langkah 3: Setiap v dapat ditulis w+u, maka v+W=u+W; f surjektif dan merupakan ekuivalensi, sehingga kuosien terurai seperti U.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aksi permutasi S₃ di ℂ³, ambil W = ℂ(1,1,1) dan U = {(x,y,z): x+y+z=0}. Maka dimensi ℂ³/W = 2 dan pemetaan u ↦ u+W mengidentifikasi kuosien itu dengan U. Latihan: Jika dimensi V = 5 dan dimensi W = 2, berapa dimensi V/W? (Kunci: 3.)</p>
<h4>Batas Cakupan</h4>
<p>Identifikasi ini memerlukan komplemen invarian, bukan sekadar komplemen sebagai ruang vektor. Teorema Maschke menjaminnya di bawah asumsi karakteristik yang sesuai, tetapi tidak otomatis berlaku dalam karakteristik modular.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menyediakan dekomposisi yang diperlukan untuk mengenali kuosien sebagai komplemen. Subbab D melanjutkan pengelompokan suku langsung tak tereduksi berdasarkan kelas ekuivalensinya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>

<details>
<summary><h3>D. Komponen isotipik</h3></summary>
<p><strong>Catatan:</strong> Dekomposisi menjadi representasi tak tereduksi memungkinkan suku langsung yang saling ekuivalen dikelompokkan menjadi komponen isotipik, walaupun pilihan setiap salinan tidak harus kanonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelompokkan semua salinan dari satu jenis representasi tak tereduksi dan membedakan komponen isotipik dari pilihan suku langsung individual.</p>
<h4>Poin bahasan</h4>
<p>• Mengelompokkan suku langsung yang ekuivalen. • Membentuk jumlah subrepresentasi invarian. • Membedakan komponen yang ditentukan oleh jenis dari basis salinan yang dipilih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pilih wakil V₁,…,Vₜ dari kelas ekuivalensi representasi tak tereduksi yang muncul dalam V. Komponen isotipik terkait Vᵢ ialah jumlah semua suku langsung yang ekuivalen dengan Vᵢ; multiplisitasnya adalah banyaknya salinan Vᵢ dalam dekomposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uraikan V sebagai jumlah langsung hingga representasi tak tereduksi. Langkah 2: Kelompokkan suku langsung berdasarkan kelas ekuivalensinya, bukan berdasarkan bentuk basis yang dipilih. Langkah 3: Jumlahkan suku langsung sejenis untuk memperoleh komponen isotipik; pilihan salinan dapat berubah, sedangkan pengelompokan menurut jenis tetap bermakna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk aksi trivial pada ℂ², kedua garis ℂ(1,0) dan ℂ(0,1) membawa representasi trivial; seluruh ℂ² adalah satu komponen isotipik dengan multiplisitas 2, meskipun garis-garis itu bukan pemisahan kanonik. Latihan: Berapa komponen isotipik pada jumlah langsung dua salinan representasi trivial yang sama? (Kunci: satu komponen isotipik, dengan multiplisitas 2.)</p>
<h4>Batas Cakupan</h4>
<p>Jumlah langsung ke representasi tak tereduksi memerlukan hipotesis Maschke. Pernyataan bahwa setiap pemetaan ekuivarian menghormati jenis suku langsung perlu dibaca dengan teorema Schur dan asumsi medan yang relevan; pilihan salinan individual tidak otomatis unik.</p>
<h4>Keterkaitan</h4>
<p>Komponen isotipik menjadi sasaran proyeksi idempoten pusat dalam pembahasan lanjutan, dan multiplisitasnya dapat dihitung dengan karakter. Jangan menyamakan proyeksi ke komponen isotipik dengan proyeksi ke satu salinan tak tereduksi yang dipilih.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>

<details>
<summary><h3>E. Perbandingan dengan contoh tandingan</h3></summary>
<p><strong>Catatan:</strong> Kegagalan dekomposisi dalam karakteristik modular dan pada representasi aljabar Lie memperjelas bahwa teorema Maschke bergantung pada hipotesis khusus, bukan berlaku untuk semua tindakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan contoh representasi yang tidak terurai dengan teorema Maschke dan menjelaskan mengapa kegagalan tersebut tidak membantah hasil dalam hipotesisnya.</p>
<h4>Poin bahasan</h4>
<p>• Mengenali gagalnya pemisahan dalam karakteristik modular. • Membedakan representasi grup dari representasi aljabar Lie. • Memeriksa hipotesis sebelum menerapkan teorema.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi tak terurai bukan representasi tak tereduksi: representasi tak terurai tidak dapat ditulis sebagai jumlah langsung dua subrepresentasi taknol, tetapi mungkin memiliki subrepresentasi sejati. Blok Jordan taktrivial memberi contoh tindakan dengan garis invarian tanpa komplemen invarian yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pertimbangkan representasi berdimensi 3 dari C₃ = ⟨s⟩ atas 𝔽₃ melalui blok Jordan J = [[1,1,0],[0,1,1],[0,0,1]] (sehingga J³ = I mod 3). Langkah 2: Tunjukkan bahwa subruang invarian sejati hanya 𝔽₃e₁ (berdimensi 1) dan 𝔽₃e₁ ⊕ 𝔽₃e₂ (berdimensi 2), sehingga tidak ada pasangan komplemen invarian yang berjumlah langsung menjadi 𝔽₃³. Langkah 3: Periksa bahwa karakteristik 3 membagi |C₃| = 3; hipotesis Maschke gagal, jadi contoh tak terurai ini tidak bertentangan dengan teorema.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk J pada 𝔽₃³, berlaku (J − I)e₁ = 0, (J − I)e₂ = e₁, dan (J − I)e₃ = e₂, sehingga satu-satunya ruang eigennya ialah 𝔽₃e₁ berdimensi 1 dan komplemen berdimensi 2 yang invarian tidak pernah ada. Bandingkan pula dengan aljabar Lie matriks segitiga atas 2×2 atas ℂ yang dapat memiliki subruang invarian tanpa komplemen karena tidak ada teorema Maschke untuk aljabar Lie tak semisederhana. Latihan: Apakah teorema Maschke menjamin keteruraian representasi C₃ atas 𝔽₃? (Kunci: tidak, sebab karakteristik medan 3 membagi orde C₃ = 3.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh C₃ atas 𝔽₃ berdimensi 3 adalah kasus grup terhingga dalam karakteristik yang membagi orde grup. Representasi aljabar Lie memiliki hipotesis dan teori tersendiri; kegagalannya tidak dapat disimpulkan hanya dari contoh grup modular atau dari ketiadaan perataan atas grup terhingga.</p>
<h4>Keterkaitan</h4>
<p>Bandingkan kegagalan contoh ini dengan subbab B: di sana komplemen invarian dijamin karena syarat Maschke dipenuhi. Untuk contoh aljabar Lie, gunakan teorema yang memang membahas aljabar Lie dan periksa hipotesisnya secara terpisah.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.4; James &amp; Liebeck (2001) Bab 8.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Lemma Schur</h2></summary>
<p><strong>Catatan:</strong> Ketaktereduksian menghasilkan gelanggang endomorfisme pembagian, sedangkan medan tertutup secara aljabar menyimpulkan skalar. Definisi Bab: V, W representasi kompleks berdimensi hingga tak tereduksi; T∈Hom<sub>G</sub>(V, W). Batas Bab: Kesimpulan skalar memerlukan medan ℂ atau medan tertutup secara aljabar.</p>

<details>
<summary><h3>A. Pemetaan tak nol antara representasi tak tereduksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa pemetaan ekuivarian tak nol antara dua representasi tak tereduksi berdimensi hingga harus bijektif.</p>
<h4>Poin bahasan</h4>
<p>Inti bukti ialah kernel dan citra yang invarian; akibatnya, representasi tak terisomorfik tidak memiliki pemetaan ekuivarian tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan V dan W representasi kompleks tak tereduksi berdimensi hingga dari grup G, dan T:V→W memenuhi T(gv)=gT(v). Kernel T dan citra T merupakan subruang invarian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena T tak nol, kernel T bukan V. Langkah 2: Ketakteruraian V memberi kernel T=0, sedangkan citra T tak nol dan ketakteruraian W memberi citra T=W. Langkah 3: Maka T bijektif, sehingga V dan W ekuivalen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk grup C₂, representasi trivial dan representasi tanda pada C masing-masing mengalikan v dengan 1 dan −1; pemetaan T yang ekuivarian harus memenuhi T(v)=−T(v), jadi T=0. Latihan: Tentukan dimensi Hom_G(V,W) untuk dua representasi tak tereduksi tak ekuivalen. (Kunci: 0.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku bagi representasi tak tereduksi berdimensi hingga; belum menyatakan bahwa setiap endomorfisme tak nol adalah skalar.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menjadi dasar bukti bahwa endomorfisme representasi tak tereduksi kompleks adalah skalar, lalu digunakan untuk menghitung ruang pemetaan ekuivarian pada jumlah langsung.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2; James &amp; Liebeck (2001) Bab 9.</p>
</details>

<details>
<summary><h3>B. Endomorfisme skalar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa setiap endomorfisme ekuivarian suatu representasi kompleks tak tereduksi merupakan kelipatan skalar identitas.</p>
<h4>Poin bahasan</h4>
<p>Gunakan keberadaan nilai eigen di ℂ dan hasil bahwa pemetaan ekuivarian tak nol antara representasi tak tereduksi bersifat bijektif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi tak tereduksi V, tulis End_G(V) sebagai ruang endomorfisme T yang memenuhi T(gv)=gT(v). Notasi I menyatakan endomorfisme identitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih nilai eigen λ dari T; nilai itu ada karena V berdimensi hingga atas ℂ. Langkah 2: Pemetaan T−λI ekuivarian dan singular, sebab memiliki vektor eigen tak nol dalam kernelnya. Langkah 3: Jika T−λI tak nol, hasil subbab A membuatnya bijektif; kontradiksi, jadi T=λI dan End_G(V)=CI.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk representasi trivial satu dimensi, setiap endomorfisme adalah perkalian dengan suatu λ∈C, sehingga End_G(V)=CI. Latihan: Jika T ekuivarian dan memiliki nilai eigen 2, tentukan T pada V tak tereduksi kompleks. (Kunci: T=2I.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan skalar memakai bahwa C tertutup secara aljabar; pada medan lain, nilai eigen yang diperlukan mungkin tidak ada.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini memberi dimensi ruang pemetaan antara representasi ekuivalen dan menjadi bahan untuk menghitung aljabar komutan representasi yang terurai.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2; James &amp; Liebeck (2001) Bab 9.</p>
</details>

<details>
<summary><h3>C. Pemetaan antara representasi ekuivalen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan semua pemetaan ekuivarian antara dua representasi tak tereduksi yang ekuivalen.</p>
<h4>Poin bahasan</h4>
<p>Setelah satu isomorfisme dipilih, setiap pemetaan ekuivarian lain diperoleh dengan mengalikannya oleh skalar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan S:V→W adalah isomorfisme ekuivarian antara representasi tak tereduksi V dan W. Ruang Hom_G(V,W) berisi semua pemetaan ekuivarian dari V ke W.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil T∈Hom_G(V,W). Langkah 2: Komposisi S⁻¹T berada di End_G(V), sehingga menurut subbab B berlaku S⁻¹T=cI untuk suatu c∈C. Langkah 3: Maka T=cS dan dim Hom_G(V,W)=1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika V=W=C dengan aksi trivial dan S(z)=z, setiap pemetaan ekuivarian berbentuk T(z)=cz; ruang tersebut berdimensi 1. Latihan: Tentukan dimensi Hom_G(V,W) jika V dan W ekuivalen tak tereduksi. (Kunci: 1.)</p>
<h4>Batas Cakupan</h4>
<p>Isomorfisme S harus dipilih dan tidak harus memiliki pilihan kanonis; hasil hanya membahas representasi tak tereduksi yang ekuivalen.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi kasus tak ekuivalen pada subbab A dan mendasari perhitungan blok-blok aljabar komutan pada subbab E.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2; James &amp; Liebeck (2001) Bab 9.</p>
</details>

<details>
<summary><h3>D. Batas pada medan real</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa kesimpulan endomorfisme skalar tidak berlaku begitu saja untuk representasi tak tereduksi atas ℝ.</p>
<h4>Poin bahasan</h4>
<p>Contoh rotasi sepertiga putaran pada bidang real tidak memiliki garis invarian, tetapi memiliki endomorfisme komutan yang bukan skalar real.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil aksi C₃ pada R² yang dibangkitkan rotasi R sebesar 120°. Matriks J menyatakan rotasi 90°, sehingga J²=−I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Polinom minimal R adalah X²+X+1, yang tidak memiliki akar real. Langkah 2: Karena R tidak memiliki garis eigen real, representasi R² tak tereduksi atas ℝ. Langkah 3: R dan J adalah rotasi bidang, maka JR=RJ; J bukan kelipatan real dari I, sehingga kesimpulan skalar gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bidang real tersebut, J berkomutasi dengan aksi C₃ tetapi bukan matriks skalar real. Latihan: Apakah J merupakan endomorfisme ekuivarian? (Kunci: Ya, sebab JR=RJ.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini khusus untuk medan ℝ dan grup C₃; ia menunjukkan perlunya asumsi medan tertutup secara aljabar dalam pembuktian subbab B.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan ini membatasi penggunaan lemma skalar sebelum hasil tersebut diterapkan pada penguraian representasi kompleks.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2; James &amp; Liebeck (2001) Bab 9.</p>
</details>

<details>
<summary><h3>E. Aljabar komutan representasi tereduksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung endomorfisme ekuivarian pada representasi kompleks tereduksi dari multiplisitas setiap tipe tak tereduksi.</p>
<h4>Poin bahasan</h4>
<p>Pemetaan antara tipe tak ekuivalen bernilai nol, sedangkan pada salinan bertipe sama pemetaannya berupa matriks skalar pada indeks salinan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis V≅⊕ᵢ Vᵢ<sup>⊕mᵢ</sup>, dengan Vᵢ tak tereduksi dan saling tak ekuivalen, serta mᵢ sebagai multiplisitasnya. End_G(V) adalah aljabar semua endomorfisme yang komutatif dengan aksi G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Susun endomorfisme sebagai blok pemetaan antar salinan Vᵢ. Langkah 2: Lemma Schur membuat blok antar tipe berbeda nol dan setiap blok antar salinan tipe sama berupa skalar. Langkah 3: Skalar itu membentuk matriks berukuran mᵢ, sehingga End_G(V)≅∏ᵢ M_mᵢ(C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk tiga salinan representasi trivial C₂, setiap matriks 3×3 berkomutasi dengan aksi, jadi dimensi End_G(V)=9. Latihan: Hitung dimensi aljabar komutan bagi satu salinan trivial dan dua salinan tanda C₂. (Kunci: 1²+2²=5.)</p>
<h4>Batas Cakupan</h4>
<p>Penguraian dan rumus berlaku bagi representasi berdimensi hingga atas ℂ; bentuk blok memakai daftar tipe tak tereduksi yang saling tak ekuivalen.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menggabungkan kasus Hom tak ekuivalen dan ekuivalen, serta menghubungkan lemma Schur dengan penguraian representasi menjadi komponen tak tereduksi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2; James &amp; Liebeck (2001) Bab 9.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Karakter sebagai fungsi kelas</h2></summary>
<p><strong>Catatan:</strong> Jejak menghilangkan ketergantungan basis, tetapi urutan dan ukuran kelas konjugasi tetap menjadi data wajib. Definisi Bab: χ<sub>V</sub>(g) = tr ρ(g); kelas S₃ ialah (e), (12), (123) dengan ukuran berturut-turut 1, 3, 2. Batas Bab: Pembahasan terbatas pada karakter kompleks biasa, bukan karakter Brauer.</p>
<p>Bab ini memperkenalkan karakter representasi sebagai jejak yang tidak bergantung pada basis dan konstan pada kelas konjugasi. Contoh utama memakai grup S₃ dengan kelas (e), (12), dan (123), yang masing-masing berukuran 1, 3, dan 2.</p>

<details>
<summary><h3>A. Jejak bebas basis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa perubahan basis tidak mengubah jejak matriks, lalu menerapkan fakta tersebut pada karakter. Fokusnya ialah sifat jejak, bukan pemilihan basis tertentu.</p>
<h4>Poin bahasan</h4>
<p>Perubahan basis mengubah matriks melalui keserupaan. Sifat siklik jejak, tr(AB) = tr(BA), menunjukkan bahwa matriks-matriks yang serupa memiliki jejak sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi V dengan aksi ρ, karakter didefinisikan sebagai χ<sub>V</sub>(g) = tr ρ(g). Jika P adalah matriks perubahan basis yang dapat dibalik, matriks aksi dalam basis baru ialah P⁻¹AP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus utama: tr(P⁻¹AP) = tr(APP⁻¹) = tr(A). Langkah 1: tulis matriks aksi A pada basis awal. Langkah 2: ubah basis dengan P dan hitung jejak P⁻¹AP. Langkah 3: gunakan tr(XY) = tr(YX) untuk memperoleh tr(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil A = diag(2, 1) dan P = [[1, 1], [0, 1]]. Matriks P⁻¹AP ialah [[2, 1], [0, 1]], sehingga jejaknya 3, sama dengan jejak A. Latihan: Jika A = diag(4, −2), berapa jejaknya setelah perubahan basis? (Kunci: tetap 2.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berlaku bagi matriks persegi berdimensi hingga dan perubahan basis yang dapat dibalik. Karakter kompleks untuk grup terhingga dibahas di sini, bukan karakter Brauer.</p>
<h4>Keterkaitan</h4>
<p>Sifat ini menjadi alat untuk membuktikan bahwa karakter konstan pada kelas konjugasi. Untuk S₃, nilai karakter dicatat menurut kelas (e), (12), dan (123), bukan menurut pilihan unsur di dalam kelas.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.1; James &amp; Liebeck (2001) Bab 13.</p>
</details>

<details>
<summary><h3>B. Invariansi konjugasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan bahwa karakter bernilai sama pada unsur-unsur yang saling berkonjugasi. Hasilnya memungkinkan karakter dipandang sebagai fungsi kelas.</p>
<h4>Poin bahasan</h4>
<p>Homomorfisme representasi mengubah konjugasi dalam grup menjadi konjugasi matriks. Invariansi jejak terhadap keserupaan kemudian memberi kesamaan nilai karakter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur hgh⁻¹ konjugat dengan g. Karena ρ adalah homomorfisme, ρ(hgh⁻¹) = ρ(h)ρ(g)ρ(h)⁻¹; karakter χ(g) = tr ρ(g) disebut fungsi kelas jika konstan pada setiap kelas konjugasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus utama: χ(hgh⁻¹) = tr(ρ(h)ρ(g)ρ(h)⁻¹) = tr ρ(g). Langkah 1: terapkan sifat homomorfisme pada hgh⁻¹. Langkah 2: kenali matriks yang dihasilkan sebagai konjugasi ρ(g). Langkah 3: gunakan invariansi jejak terhadap perubahan basis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam S₃, (13) = (12)(23)(12), sehingga (13) dan (23) berada dalam kelas transposisi yang sama. Maka untuk setiap karakter χ, χ((13)) = χ((23)). Latihan: Jika χ((12)) = 1, tentukan χ((13)). (Kunci: 1.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan menggunakan representasi sebagai homomorfisme dan jejak matriks berdimensi hingga. Kesamaan nilai pada konjugat tidak menyatakan bahwa semua unsur grup memiliki nilai karakter yang sama.</p>
<h4>Keterkaitan</h4>
<p>Invariansi konjugasi mengikuti dari sifat jejak pada subbab A. Sifat fungsi kelas ini mendasari pencatatan karakter berdasarkan kelas dan perhitungan hasil kali dalam karakter pada pembahasan selanjutnya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.1; James &amp; Liebeck (2001) Bab 13.</p>
</details>

<details>
<summary><h3>C. Karakter jumlah langsung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung karakter jumlah langsung dari karakter kedua komponennya. Pembaca juga dapat memeriksa dimensi representasi melalui nilai karakter pada identitas.</p>
<h4>Poin bahasan</h4>
<p>Aksi pada jumlah langsung berbentuk matriks blok diagonal. Jejaknya adalah jumlah jejak blok, dan nilai karakter pada identitas sama dengan dimensi ruang representasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi V dan W, aksi pada V ⊕ W ialah ρ<sub>V⊕W</sub>(g) = ρ<sub>V</sub>(g) ⊕ ρ<sub>W</sub>(g). Karakternya memenuhi χ<sub>V⊕W</sub>(g) = χ<sub>V</sub>(g) + χ<sub>W</sub>(g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus utama: tr(A ⊕ B) = tr(A) + tr(B), sehingga χ<sub>V⊕W</sub> = χ<sub>V</sub> + χ<sub>W</sub> dan χ<sub>V</sub>(e) = dim V. Langkah 1: tulis matriks aksi sebagai blok diagonal. Langkah 2: jumlahkan jejak setiap blok. Langkah 3: pada identitas, cocokkan nilai karakter dengan jumlah dimensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S₃, representasi trivial memiliki nilai karakter (1, 1, 1), sedangkan representasi standar memiliki (2, 0, −1) pada kelas berukuran 1, 3, 2. Jumlah langsungnya memiliki karakter (3, 1, 0), dengan dimensi 3. Latihan: Berapa nilai karakter identitas untuk jumlah langsung dua representasi berdimensi 2 dan 3? (Kunci: 5.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk jumlah langsung berhingga dari representasi pada ruang berdimensi hingga. Pengurangan karakter bukan operasi jumlah langsung, meskipun selisih fungsi karakter dapat digunakan dalam perhitungan formal.</p>
<h4>Keterkaitan</h4>
<p>Rumus ini memakai jejak bebas basis dan dapat diperiksa pada setiap kelas konjugasi. Rumus jumlah langsung juga menjadi dasar penguraian representasi menjadi komponen-komponen tak tereduksi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.1; James &amp; Liebeck (2001) Bab 13.</p>
</details>

<details>
<summary><h3>D. Karakter hasil kali tensor dan dual</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung karakter hasil kali tensor serta karakter representasi dual. Perhitungan ini menghubungkan operasi pada ruang representasi dengan operasi pada nilai karakter.</p>
<h4>Poin bahasan</h4>
<p>Jejak hasil kali tensor adalah hasil kali jejak. Untuk representasi kompleks grup terhingga, karakter dual diperoleh dengan mengonjugatkan nilai karakter karena matriks aksi memiliki nilai eigen berupa akar satuan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi pada V ⊗ W diberikan oleh ρ<sub>V</sub>(g) ⊗ ρ<sub>W</sub>(g), sehingga χ<sub>V⊗W</sub>(g) = χ<sub>V</sub>(g)χ<sub>W</sub>(g). Representasi dual V* bertindak melalui aksi dual, dan χ<sub>V*</sub>(g) = χ<sub>V</sub>(g⁻¹) = χ̄<sub>V</sub>(g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus utama: tr(A ⊗ B) = tr(A)tr(B). Langkah 1: tentukan matriks aksi masing-masing representasi pada g. Langkah 2: kalikan nilai jejak untuk memperoleh karakter tensor. Langkah 3: untuk karakter dual, gunakan g⁻¹ lalu konjugat kompleks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Karakter standar S₃ bernilai (2, 0, −1); karakter tanda bernilai (1, −1, 1). Karakter hasil kali tensor keduanya ialah (2, 0, −1), sedangkan karakter dual standar tetap (2, 0, −1). Latihan: Jika χ<sub>V</sub>(g) = 2 dan χ<sub>W</sub>(g) = −3, berapa χ<sub>V⊗W</sub>(g)? (Kunci: −6.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus tensor berlaku bagi representasi berdimensi hingga. Kesamaan karakter dual dengan konjugat karakter menggunakan representasi kompleks grup terhingga, sehingga unsur grup bertindak dengan matriks berorde hingga yang dapat dibuat uniter.</p>
<h4>Keterkaitan</h4>
<p>Rumus hasil kali tensor melengkapi rumus jumlah langsung pada subbab C. Nilai karakter yang dihasilkan tetap merupakan fungsi kelas, sehingga tetap dapat dicatat menurut kelas konjugasi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.1; James &amp; Liebeck (2001) Bab 13.</p>
</details>

<details>
<summary><h3>E. Karakter bukan basis vektor eigen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan informasi yang diberikan karakter dari informasi tentang vektor eigen dan koordinatnya. Kesamaan karakter tidak berarti matriks aksi memiliki bentuk tertulis sama pada sembarang basis.</p>
<h4>Poin bahasan</h4>
<p>Karakter menyimpan jejak setiap unsur, bukan matriks aksi lengkap atau vektor eigen. Representasi yang ekuivalen memiliki matriks aksi yang saling berkaitan melalui satu perubahan basis yang konsisten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua matriks A dan P⁻¹AP memiliki jejak serta nilai eigen yang sama, tetapi koordinat vektor eigennya dapat berbeda. Ekuivalensi representasi berarti terdapat pemetaan linear dapat dibalik yang menghubungkan seluruh aksi grup, bukan hanya satu matriks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus utama: tr(P⁻¹AP) = tr(A), sementara vektor eigen v berubah koordinat menjadi P⁻¹v. Langkah 1: pilih A dan perubahan basis tak trivial P. Langkah 2: hitung P⁻¹AP dan pastikan jejaknya tetap. Langkah 3: bandingkan koordinat vektor eigen dan simpulkan bahwa jejak tidak menentukan basis eigen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil A = diag(1, 2) dan P = [[1, 1], [0, 1]]. Diperoleh P⁻¹AP = [[1, −1], [0, 2]], dengan jejak 3 seperti A, tetapi bentuk matriksnya berbeda. Latihan: Apakah jejak 3 saja menentukan vektor eigen A? (Kunci: Tidak; jejak tidak menentukan vektor eigen atau basisnya.)</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi makna data karakter dan tidak membuktikan teorema bahwa karakter sama menentukan ekuivalensi representasi kompleks grup terhingga. Teorema tersebut memerlukan hasil tentang keortogonalan dan multiplisitas yang dibahas kemudian.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum makna jejak, konjugasi, jumlah langsung, dan tensor tanpa menyamakan karakter dengan matriks aksi. Berikutnya, pengelompokan jumlah menurut kelas konjugasi akan mendukung perhitungan karakter yang lebih lanjut.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.1; James &amp; Liebeck (2001) Bab 13.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Hasil Kali Dalam dan Perataan Hom</h2></summary>
<p><strong>Catatan:</strong> Hasil kali dalam karakter muncul sebagai jejak proyektor perataan pada ruang pemetaan Hom. Definisi Bab: ⟨χ, ψ⟩ = |G|⁻¹Σ<sub>g∈G</sub> χ(g)ψ̄(g) = |G|⁻¹Σ<sub>C</sub>|C|χ(c)ψ̄(c). Batas Bab: Berlaku atas ℂ dan berdimensi hingga; bobot ukuran kelas tidak boleh dihilangkan.</p>
<p>Bab ini menjelaskan hasil kali dalam karakter melalui penjumlahan berbobot kelas konjugasi dan jejak proyektor pada ruang pemetaan ekuivarian. Semua ruang representasi berdimensi hingga atas ℂ, dan grup G berhingga.</p>

<details>
<summary><h3>A. Jumlah Berbobot</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung hasil kali dalam dua karakter dengan bobot ukuran kelas yang benar. Pembaca juga mampu memeriksa bahwa susunan nilai karakter sesuai dengan susunan kelas konjugasi.</p>
<h4>Poin bahasan</h4>
<p>Bahasan mencakup pengelompokan jumlah atas kelas konjugasi, penggunaan sifat fungsi kelas, dan pemakaian ukuran kelas sebagai bobot. Faktor pembagi tetap merupakan orde grup, bukan banyaknya kelas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk karakter χ dan ψ, hasil kali dalamnya ialah ⟨χ, ψ⟩ = |G|⁻¹Σ<sub>g∈G</sub> χ(g)ψ̄(g). Karena karakter merupakan fungsi kelas, rumus itu sama dengan |G|⁻¹Σ<sub>C</sub>|C|χ(c)ψ̄(c), dengan c wakil kelas C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Daftarkan kelas konjugasi, wakil, dan ukuran masing-masing, dengan jumlah ukuran sama dengan |G|. Langkah 2: Kalikan nilai karakter pada setiap kelas dan bobotkan dengan ukuran kelas. Langkah 3: Jumlahkan kontribusi lalu bagi dengan |G|, sambil mempertahankan urutan kelas yang sama untuk kedua karakter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S₃, ukuran kelas identitas, transposisi, dan siklus tiga ialah 1, 3, dan 2. Hasil kali dalam karakter trivial (1, 1, 1) dengan karakter standar (2, 0, −1) ialah (1·2 + 3·0 + 2·(−1))/6 = 0.</p>
<p>Latihan: Hitung hasil kali dalam karakter tanda (1, −1, 1) dengan karakter standar S₃. (Kunci: (2 + 0 − 2)/6 = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh S₃ hanya mengilustrasikan penggunaan bobot kelas dan bukan pengganti pembuktian rumus umum. Urutan kelas identitas, transposisi, dan siklus tiga harus dipasangkan dengan ukuran 1, 3, dan 2.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini dipakai untuk menghitung dimensi ruang pemetaan ekuivarian dan untuk menguji karakter pada subbab berikutnya. Pertahankan ukuran kelas saat menyusun hasil kali dalam; jumlah tanpa bobot bukan rumus yang sama.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2–§2.3; James &amp; Liebeck (2001) Bab 14.</p>
</details>

<details>
<summary><h3>B. Karakter Ruang Hom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperoleh karakter ruang Hom(V, W) dari karakter V dan W. Pembaca juga mampu menghubungkan rumus itu dengan perhitungan hasil kali dalam karakter.</p>
<h4>Poin bahasan</h4>
<p>Bahasan mencakup identifikasi Hom(V, W) dengan V* ⊗ W, aksi grup pada pemetaan, dan rumus karakter ruang Hom. Pemetaan ekuivarian ialah pemetaan yang komutatif terhadap aksi G.</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup bertindak pada Hom(V, W) melalui g·T = ρ<sub>W</sub>(g)Tρ<sub>V</sub>(g⁻¹). Identifikasi Hom(V, W) ≅ V* ⊗ W memberi χ<sub>Hom</sub>(g) = χ<sub>V</sub>(g⁻¹)χ<sub>W</sub>(g) = χ̄<sub>V</sub>(g)χ<sub>W</sub>(g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan karakter aksi g pada V dan W untuk setiap kelas yang diperlukan. Langkah 2: Bentuk karakter Hom dengan mengalikan χ<sub>V</sub>(g⁻¹) dan χ<sub>W</sub>(g). Langkah 3: Ambil rata-rata karakter Hom untuk memperoleh dimensi subruang pemetaan ekuivarian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil V trivial dan W representasi standar S₃. Karena χ<sub>V</sub>(g⁻¹) = 1, karakter Hom(V, W) pada kelas identitas, transposisi, dan siklus tiga ialah (2, 0, −1).</p>
<p>Latihan: Untuk V = W sebagai representasi standar S₃, hitung karakter Hom pada transposisi dan siklus tiga. (Kunci: 0·0 = 0 pada transposisi dan (−1)·(−1) = 1 pada siklus tiga.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk representasi kompleks berdimensi hingga dari grup berhingga. Kesamaan χ<sub>V</sub>(g⁻¹) = χ̄<sub>V</sub>(g) menggunakan fakta bahwa representasi grup berhingga dapat dibuat uniter.</p>
<h4>Keterkaitan</h4>
<p>Rumus karakter Hom mengubah masalah dimensi pemetaan ekuivarian menjadi hasil kali dalam karakter. Subbab C membuktikan hubungan ini menggunakan proyektor perataan dan jejaknya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2–§2.3; James &amp; Liebeck (2001) Bab 14.</p>
</details>

<details>
<summary><h3>C. Jejak Proyektor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa hasil kali dalam karakter sama dengan dimensi ruang pemetaan ekuivarian. Pembuktian memakai jejak proyektor, tanpa memerlukan daftar lengkap representasi tak tereduksi.</p>
<h4>Poin bahasan</h4>
<p>Bahasan mencakup perataan aksi pada Hom(V, W), sifat idempoten proyektor, dan kesamaan jejak dengan peringkat. Citra proyektor tepat merupakan ruang pemetaan ekuivarian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Definisikan E(T) = |G|⁻¹Σ<sub>g∈G</sub>ρ<sub>W</sub>(g)Tρ<sub>V</sub>(g⁻¹) pada Hom(V, W). Operator E memproyeksikan ke Hom<sub>G</sub>(V, W), yaitu pemetaan yang memenuhi Tρ<sub>V</sub>(g) = ρ<sub>W</sub>(g)T untuk setiap g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tunjukkan bahwa E(T) tetap setelah dikenai aksi setiap unsur G, sehingga citra E = Hom<sub>G</sub>(V, W). Langkah 2: Gunakan E² = E; nilai eigen E hanya 0 atau 1, maka tr(E) = rank(E). Langkah 3: Hitung jejak melalui aksi pada Hom dan rumus karakter, sehingga tr(E) = ⟨χ<sub>V</sub>, χ<sub>W</sub>⟩ = dim Hom<sub>G</sub>(V, W).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G = C₂ yang bertindak pada V = W = 1 ⊕ ε, dengan ε unsur taktrivial, operator perataan pada matriks T mempertahankan entri diagonal dan menghapus entri luar diagonal. Citra berdimensi 2, sehingga jejak proyektor juga 2.</p>
<p>Latihan: Pada basis E₁₁, E₁₂, E₂₁, E₂₂, tulis aksi perataan tersebut dan tentukan jejak serta peringkatnya. (Kunci: matriks operator diagonal (1, 0, 0, 1); jejak dan peringkat sama-sama 2.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen ini menggunakan medan ℂ dan grup berhingga agar rata-rata atas G terdefinisi. E adalah operator pada ruang Hom, bukan operator yang sama dengan pemetaan T yang sedang dirata-ratakan.</p>
<h4>Keterkaitan</h4>
<p>Kesamaan jejak dan dimensi Hom memberi cara langsung menghitung banyaknya pemetaan ekuivarian. Dengan mengambil V = W, diperoleh hubungan antara norma karakter dan dimensi aljabar endomorfisme pada subbab D.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2–§2.3; James &amp; Liebeck (2001) Bab 14.</p>
</details>

<details>
<summary><h3>D. Norma Karakter</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan norma karakter sebagai dimensi aljabar endomorfisme yang komutatif dengan aksi G. Pembaca dapat memakai nilai norma untuk menguji ketakteruraian dalam kondisi yang sesuai.</p>
<h4>Poin bahasan</h4>
<p>Bahasan mencakup pengkhususan rumus Hom pada V = W, hubungan dengan End<sub>G</sub>(V), dan akibat lema Schur. Norma satu merupakan uji ketakteruraian untuk representasi kompleks taknol dari grup berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Norma kuadrat karakter didefinisikan oleh ⟨χ<sub>V</sub>, χ<sub>V</sub>⟩. Dari rumus jejak proyektor, ⟨χ<sub>V</sub>, χ<sub>V</sub>⟩ = dim End<sub>G</sub>(V), dengan End<sub>G</sub>(V) ruang endomorfisme yang komutatif dengan aksi grup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung norma kuadrat karakter dengan bobot ukuran kelas dan pembagi |G|. Langkah 2: Tafsirkan hasilnya sebagai dimensi End<sub>G</sub>(V). Langkah 3: Jika representasi taknol dan semisederhana, norma satu setara dengan ketakteruraian; nilai lebih dari satu menunjukkan adanya lebih dari satu endomorfisme ekuivarian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk C₂, karakter V = 1 ⊕ ε bernilai (2, 0) pada identitas dan unsur taktrivial. Normanya ialah (1·4 + 1·0)/2 = 2, sesuai dengan dua endomorfisme diagonal yang bebas pada kedua komponen.</p>
<p>Latihan: Hitung norma karakter dua salinan representasi trivial C₂ dan tentukan dimensi End<sub>G</sub>(V). (Kunci: karakter (2, 2), norma kuadrat (4 + 4)/2 = 4, sama dengan dimensi matriks 2 × 2.)</p>
<h4>Batas Cakupan</h4>
<p>Kriteria norma satu berlaku bagi representasi taknol atas ℂ dan grup berhingga. Penafsiran melalui multiplisitas memerlukan semisederhanaan, yang tersedia untuk representasi kompleks grup berhingga.</p>
<h4>Keterkaitan</h4>
<p>Norma karakter menghubungkan perhitungan tabel karakter dengan struktur komutannya. Dalam dekomposisi menjadi representasi tak tereduksi, norma kuadrat menjadi jumlah kuadrat multiplisitas.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2–§2.3; James &amp; Liebeck (2001) Bab 14.</p>
</details>

<details>
<summary><h3>E. Kesalahan Bobot Kelas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menemukan kesalahan yang muncul ketika ukuran kelas atau faktor normalisasi dihilangkan. Pembaca dapat membedakan jumlah mentah atas kelas dari hasil kali dalam karakter yang benar.</p>
<h4>Poin bahasan</h4>
<p>Bahasan mencakup pemeriksaan bobot kelas, penggunaan orde grup sebagai penyebut, dan uji konsistensi melalui keortogonan karakter. Jumlah kelas tidak menggantikan orde grup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk S₃, ukuran kelas identitas, transposisi, dan siklus tiga adalah 1, 3, dan 2, sedangkan |S₃| = 6. Karena itu, hasil kali dalam karakter kelas memakai bobot 1, 3, 2 dan dibagi 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan nilai kedua karakter pada urutan kelas yang sama. Langkah 2: Kalikan kontribusi setiap kelas dengan ukurannya, bukan hanya menjumlahkan nilai pada wakil kelas. Langkah 3: Bagi dengan orde grup dan periksa apakah hasilnya sesuai dengan sifat keortogonan yang diharapkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada S₃, hasil kali tanpa bobot antara karakter trivial (1, 1, 1) dan standar (2, 0, −1) ialah 2 + 0 − 1 = 1. Hasil yang benar ialah (1·2 + 3·0 + 2·(−1))/6 = 0, sehingga kedua karakter itu ortogonal.</p>
<p>Latihan: Hitung norma kuadrat karakter standar S₃ dengan bobot yang benar, lalu bandingkan dengan jumlah tanpa bobot. (Kunci: (1·4 + 3·0 + 2·1)/6 = 1; tanpa bobot diperoleh 5, bukan norma karakter.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini menggunakan karakter kompleks biasa S₃, bukan karakter dalam karakteristik positif. Susunan karakter dan bobot harus tetap konsisten sepanjang perhitungan.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan bobot menjadi bekal untuk menyusun dan memeriksa baris tabel karakter. Kesalahan bobot dapat merusak norma, keortogonan, dan kesimpulan tentang multiplisitas sekaligus.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.2–§2.3; James &amp; Liebeck (2001) Bab 14.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Keortogonalan dan multiplisitas</h2></summary>
<p><strong>Catatan:</strong> Lemma Schur bersama rumus ruang pemetaan Hom membuktikan keortogonalan karakter, bukan sekadar memeriksa tabel. Definisi Bab: χᵢ karakter kompleks tak tereduksi; V ≅ ⊕ mᵢVᵢ. Batas Bab: Multiplisitas berupa bilangan bulat tak negatif untuk karakter sejati, bukan semua fungsi kelas.</p>
<p>Bab ini menghubungkan lemma Schur, hasil kali dalam karakter, dan dekomposisi representasi. Semua hasil berlaku bagi representasi berdimensi hingga atas bilangan kompleks dari grup berhingga; multiplisitas taknegatif diperoleh untuk karakter representasi aktual.</p>
<details>
<summary><h3>A. Keortogonalan baris karakter</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan keortogonalan karakter tak tereduksi dari lemma Schur dan rumus dimensi ruang pemetaan ekuivarian. Hasil ini menjadi dasar untuk menghitung multiplisitas.</p>
<h4>Poin bahasan</h4>
<p>Karakter tak tereduksi yang tidak ekuivalen saling ortogonal; karakter tak tereduksi memiliki norma satu. Hipotesis representasi kompleks berdimensi hingga dan grup berhingga harus tetap dinyatakan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk karakter fungsi kelas χ dan ψ, tetapkan ⟨χ,ψ⟩ = |G|⁻¹ Σ₍g∈G₎ χ(g) ψ̄(g). Tuliskan Vᵢ untuk representasi tak tereduksi dan χᵢ untuk karakternya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Keortogonalan berbunyi ⟨χᵢ,χⱼ⟩ = δᵢⱼ. Langkah 1: Terapkan lemma Schur pada Hom_G(Vⱼ,Vᵢ), yang dimensinya nol untuk tipe berbeda dan satu untuk tipe sama. Langkah 2: Gunakan rumus jejak untuk menyatakan dimensi itu sebagai hasil kali dalam karakter. Langkah 3: Simpulkan nilai δᵢⱼ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S₃, χtriv = (1,1,1) dan χsign = (1,−1,1), dengan kelas berukuran 1, 3, 2. Hasil kalinya (1 + 3(−1) + 2(1))/6 = 0. Latihan: Hitung ⟨χtriv,χtriv⟩. (Kunci: (1+3+2)/6 = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Keortogonalan ini merujuk pada karakter tak tereduksi kompleks dan hasil kali dalam dengan pembobotan ukuran grup. Contoh dua karakter hanya mengilustrasikan rumus, bukan menggantikan pembuktiannya.</p>
<h4>Keterkaitan</h4>
<p>Keortogonalan dipakai pada subbab B untuk mengekstrak multiplisitas dari karakter terurai dan pada subbab C untuk membuktikan keunikan dekomposisi. Pemetaan ekuivarian menjadi penghubung antara lemma Schur dan perhitungan karakter.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>
<details>
<summary><h3>B. Mengekstrak multiplisitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh multiplisitas setiap representasi tak tereduksi dengan mengambil hasil kali dalam karakter representasi. Hasil tersebut berlaku bagi representasi aktual yang terurai sebagai jumlah langsung.</p>
<h4>Poin bahasan</h4>
<p>Karakter jumlah langsung adalah jumlah karakter; keortogonalan mengisolasi satu suku. Pemeriksaan dimensi memberi uji tambahan, tetapi bukan pengganti perhitungan multiplisitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menurut keteruraian lengkap, V ≅ ⊕ᵢ mᵢVᵢ dan χV = Σᵢ mᵢχᵢ, dengan mᵢ bilangan bulat taknegatif. Untuk setiap j, mⱼ menyatakan jumlah salinan Vⱼ dalam dekomposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumusnya mⱼ = ⟨χV,χⱼ⟩. Langkah 1: Tulis χV sebagai jumlah karakter tak tereduksi dengan koefisien mᵢ. Langkah 2: Ambil hasil kali dalam dengan χⱼ dan gunakan linearitas. Langkah 3: Terapkan keortogonalan; semua suku selain j bernilai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Representasi permutasi S₃ pada tiga titik memiliki karakter (3,1,0), sedangkan karakter tak tereduksinya ialah (1,1,1), (1,−1,1), dan (2,0,−1). Hasil kali dalamnya berturut-turut 1, 0, 1, sehingga V ≅ Vtriv ⊕ Vstandar dan dimensinya 1+2=3. Latihan: Hitung multiplisitas karakter tanda. (Kunci: (3−3+0)/6 = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Koefisien yang diperoleh adalah multiplisitas taknegatif karena χV berasal dari representasi aktual. Fungsi kelas sembarang tidak otomatis memiliki koefisien demikian.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan keortogonalan yang mengisolasi koefisien; subbab C menggunakan koefisien tersebut untuk membandingkan representasi. Jumlah dimensi komponen harus sama dengan dimensi V.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>
<details>
<summary><h3>C. Keunikan dekomposisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa karakter menentukan multiplisitas setiap representasi tak tereduksi, sehingga menentukan kelas ekuivalensi representasi. Keunikan ini tidak menetapkan pilihan salinan sebagai subruang kanonis.</p>
<h4>Poin bahasan</h4>
<p>Kesamaan karakter menghasilkan kesamaan semua hasil kali dalam dengan karakter tak tereduksi. Kesamaan multiplisitas lalu memberi ekuivalensi representasi melalui pemadanan salinan bertipe sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan V dan W representasi kompleks berdimensi hingga grup berhingga G, masing-masing terurai lengkap. Ekuivalensi berarti terdapat isomorfisme yang menghormati aksi G; karakter keduanya ditulis χV dan χW.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika χV = χW, maka ⟨χV,χᵢ⟩ = ⟨χW,χᵢ⟩ untuk setiap i. Langkah 1: Gunakan rumus multiplisitas pada kedua karakter. Langkah 2: Simpulkan bahwa setiap Vᵢ muncul dengan jumlah sama. Langkah 3: Pilih isomorfisme pada salinan sejenis dan jumlahkan untuk memperoleh V ≅ W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil V = Vtriv ⊕ Vstandar dan W = Vtriv ⊕ Vstandar untuk S₃. Keduanya berkarakter (3,1,0), berdimensi 3, dan ekuivalen; pemilihan salinan standar di dalam ruang yang lebih besar tidak harus kanonis. Latihan: Apakah karakter sama menjamin ekuivalensi bagi dua representasi kompleks grup berhingga? (Kunci: Ya, karena semua multiplisitasnya sama.)</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan memakai keteruraian lengkap untuk representasi kompleks grup berhingga. Kesamaan karakter tidak dengan sendirinya memilih isomorfisme tertentu atau pemisahan salinan yang kanonis.</p>
<h4>Keterkaitan</h4>
<p>Hasil subbab B mengubah kesamaan karakter menjadi kesamaan multiplisitas. Subbab D memakai multiplisitas yang sama untuk menghitung norma karakter dan menguji ketakteruraian.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>
<details>
<summary><h3>D. Kriteria norma untuk ketakteruraian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji ketakteruraian representasi aktual dengan norma karakter. Syarat bahwa objek merupakan karakter representasi yang tidak nol penting agar kriteria tersebut sah.</p>
<h4>Poin bahasan</h4>
<p>Kuadrat norma karakter adalah jumlah kuadrat multiplisitas. Norma satu memaksa tepat satu salinan dari satu representasi tak tereduksi; norma fungsi kelas saja tidak memberi kesimpulan itu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk karakter χ, tuliskan ‖χ‖² = ⟨χ,χ⟩. Jika V ≠ 0 terurai sebagai ⊕ᵢmᵢVᵢ, setiap mᵢ adalah bilangan bulat taknegatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumusnya ‖χV‖² = Σᵢmᵢ². Langkah 1: Uraikan V dan tulis karakter sebagai Σᵢmᵢχᵢ. Langkah 2: Kembangkan hasil kali dalam dan gunakan keortogonalan. Langkah 3: Jika norma kuadrat satu, simpulkan satu mᵢ = 1 dan sisanya nol, sehingga V tak tereduksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Karakter standar S₃ ialah (2,0,−1), sehingga ‖χ‖² = (4 + 3(0) + 2(1))/6 = 1; representasi standarnya tak tereduksi. Latihan: Jika karakter aktual tak nol memiliki norma kuadrat 2, mungkinkah representasinya tak tereduksi? (Kunci: Tidak; representasi tak tereduksi memiliki norma kuadrat 1.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan norma satu berlaku untuk karakter representasi aktual yang tidak nol, dengan nilai norma dihitung menggunakan ukuran grup. Fungsi kelas bernorma satu belum tentu karakter representasi.</p>
<h4>Keterkaitan</h4>
<p>Kriteria ini mengikuti rumus multiplisitas dan keortogonalan pada subbab A–C. Dalam tabel karakter, norma satu membantu mengesahkan baris sebagai karakter tak tereduksi setelah statusnya sebagai karakter aktual diketahui.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>
<details>
<summary><h3>E. Dekomposisi hasil kali tensor melalui karakter</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguraikan hasil kali tensor representasi dengan mengalikan nilai karakter pada setiap kelas, lalu menghitung hasil kali dalam terhadap karakter tak tereduksi.</p>
<h4>Poin bahasan</h4>
<p>Karakter hasil kali tensor merupakan hasil kali nilai karakter. Multiplisitas komponennya diperoleh melalui hasil kali dalam berbobot ukuran kelas, lalu diperiksa dengan jumlah dimensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi V dan W, χV⊗W(g) = χV(g)χW(g). Jika kelas konjugasi C memiliki wakil gC, hasil kali dalam dapat dihitung sebagai |G|⁻¹ΣC |C|χV(gC)χ̄ᵢ(gC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kalikan nilai χV dan χW pada setiap kelas. Langkah 2: Ambil hasil kali dalam karakter hasil kali tensor dengan setiap χᵢ untuk memperoleh multiplisitas. Langkah 3: Pastikan jumlah mᵢ dim(Vᵢ) sama dengan dim(V)dim(W).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk representasi standar S₃, kuadrat karakternya adalah (4,0,1). Hasil kali dalam dengan karakter trivial (1,1,1), tanda (1,−1,1), dan standar (2,0,−1) masing-masing bernilai 1, jadi Vstandar⊗Vstandar ≅ Vtriv ⊕ Vsign ⊕ Vstandar; dimensi 1+1+2=4. Latihan: Berapa multiplisitas representasi tanda pada kuadrat tensor itu? (Kunci: 1.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai karakter kompleks biasa S₃ dan ukuran kelas 1, 3, 2. Perhitungan tidak berlaku tanpa perubahan untuk karakter dalam karakteristik positif yang membagi orde grup.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–B menyediakan keortogonalan dan rumus pengambilan multiplisitas; subbab D memberi pemeriksaan norma bila diperlukan. Dimensi hasil kali tensor menjadi pemeriksaan akhir atas dekomposisi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Representasi reguler</h2></summary>
<p><strong>Catatan:</strong> Setiap representasi tak tereduksi muncul dalam representasi reguler dengan multiplisitas sama dengan dimensinya. Definisi Bab: A = ℂ[G] dengan basis e<sub>g</sub>; aksi reguler kiri L<sub>h</sub>e<sub>g</sub> = e<sub>hg</sub>. Batas Bab: Konvensi aksi kiri dan aksi kanan dibedakan secara tegas.</p>
<p>Bab ini menguraikan karakter dan dekomposisi representasi reguler aljabar grup kompleks C[G] untuk grup berhingga G. Konvensi yang dipakai adalah aksi kiri L<sub>h</sub>(e<sub>g</sub>) = e<sub>hg</sub>; aksi kanan dibedakan secara cermat pada subbab terakhir.</p>
<details>
<summary><h3>A. Karakter representasi reguler</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan vektor basis yang tetap oleh translasi kiri dan menghitung karakter representasi reguler. Hasilnya, hanya unsur identitas yang mempunyai jejak tak nol.</p>
<h4>Poin bahasan</h4>
<p>Untuk setiap h, aksi L<sub>h</sub> mempermutasikan basis {e<sub>g</sub> : g ∈ G}; vektor basis tetap memenuhi hg = g. Karakter representasi reguler bernilai |G| pada identitas dan 0 pada unsur lain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar grup A = C[G] mempunyai basis e<sub>g</sub>, dengan perkalian e<sub>h</sub>e<sub>g</sub> = e<sub>hg</sub>. Karakter χ<sub>reg</sub>(h) adalah jejak operator L<sub>h</sub> pada A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan persamaan e<sub>hg</sub> = e<sub>g</sub>, yang setara dengan h = 1. Langkah 2: Jika h = 1, semua |G| vektor basis tetap; jika h ≠ 1, tidak ada yang tetap. Langkah 3: Ambil jejak matriks permutasi, sehingga χ<sub>reg</sub>(1) = |G| dan χ<sub>reg</sub>(h) = 0 untuk h ≠ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk S<sub>3</sub>, yang berorde 6, karakter pada kelas identitas, transposisi, dan siklus tiga adalah (6, 0, 0); setiap unsur selain identitas menggeser seluruh basis. Latihan: Hitung nilai χ<sub>reg</sub> pada identitas dan unsur bukan identitas C<sub>4</sub>. (Kunci: 4 dan 0.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen ini mengasumsikan G berhingga dan bekerja atas ℂ; matriks aksi merupakan matriks permutasi pada basis grup. Contoh S<sub>3</sub> hanya mengilustrasikan perhitungan umum, bukan menggantikannya.</p>
<h4>Keterkaitan</h4>
<p>Karakter ini menjadi dasar untuk menunjukkan bahwa setiap representasi tak tereduksi muncul dalam representasi reguler dan untuk menghitung multiplisitasnya. Bedakan aksi kiri yang digunakan di sini dari perkalian kanan yang dibahas pada subbab E.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.4; James &amp; Liebeck (2001) Bab 15.</p>
</details>
<details>
<summary><h3>B. Setiap representasi tak tereduksi merupakan kuosien representasi reguler</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membangun pemetaan surjektif dari C[G] ke representasi tak tereduksi V. Dengan teorema Maschke, kesimpulan ini menunjukkan bahwa V muncul sebagai suku langsung representasi reguler.</p>
<h4>Poin bahasan</h4>
<p>Pilih vektor v ≠ 0 dalam V dan gunakan pemetaan yang mengirim a ke av. Citra pemetaan merupakan subruang invarian tak nol, sehingga sama dengan V apabila V tak tereduksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi V, aksi aljabar grup ditulis av, dengan a ∈ A = C[G]. Pemetaan F<sub>v</sub>: A → V didefinisikan oleh F<sub>v</sub>(a) = av dan menghormati aksi A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih v ≠ 0 dan bentuk F<sub>v</sub>(a) = av. Langkah 2: Citra F<sub>v</sub> memuat v = F<sub>v</sub>(1), sehingga tak nol, serta invarian terhadap G. Langkah 3: Ketaktereduksian V memberi citra F<sub>v</sub> = V; teorema Maschke memisahkan inti, sehingga V isomorfik dengan suatu suku langsung A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk representasi trivial V = C dari S<sub>3</sub>, pilih v = 1; F(a) menjumlahkan koefisien a, maka F(e<sub>g</sub>) = 1 dan F surjektif. Latihan: Untuk grup berhingga G dan V trivial satu dimensi, tentukan F(e<sub>g</sub>). (Kunci: F(e<sub>g</sub>) = 1 untuk setiap g.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan menggunakan ketaktereduksian V dan teorema Maschke, yang berlaku karena C memiliki karakteristik nol dan G berhingga. Surjektivitas pemetaan saja belum menyatakan bahwa seluruh daftar representasi tak tereduksi telah diperoleh.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan karakter representasi reguler; subbab ini menyediakan kemunculan setiap representasi tak tereduksi di dalamnya. Subbab C menghitung berapa kali setiap representasi tersebut muncul.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.4; James &amp; Liebeck (2001) Bab 15.</p>
</details>
<details>
<summary><h3>C. Multiplisitas dalam representasi reguler</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memakai hasil kali dalam karakter untuk menentukan multiplisitas suatu representasi tak tereduksi V<sub>i</sub> dalam representasi reguler. Multiplisitas tersebut sama dengan dimensi V<sub>i</sub>.</p>
<h4>Poin bahasan</h4>
<p>Keortogonalan karakter tak tereduksi membuat multiplisitas sama dengan hasil kali dalam karakter representasi reguler dan karakter V<sub>i</sub>. Karena karakter reguler hanya bernilai tak nol di identitas, perhitungan menyisakan satu suku.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis d<sub>i</sub> = dim V<sub>i</sub> dan χ<sub>i</sub> untuk karakternya. Dengan hasil kali dalam ⟨χ, ψ⟩ = (1/|G|)Σ<sub>g∈G</sub>χ(g)ψ̄(g), multiplisitas m<sub>i</sub> adalah ⟨χ<sub>reg</sub>, χ<sub>i</sub>⟩.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Masukkan χ<sub>reg</sub>(1) = |G| dan χ<sub>reg</sub>(g) = 0 untuk g ≠ 1 ke hasil kali dalam. Langkah 2: Suku identitas memberi m<sub>i</sub> = (1/|G|)|G|overline{χ<sub>i</sub>(1)}. Langkah 3: Karena χ<sub>i</sub>(1) = d<sub>i</sub> merupakan bilangan bulat positif, diperoleh m<sub>i</sub> = d<sub>i</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: S<sub>3</sub> mempunyai dimensi representasi tak tereduksi 1, 1, dan 2; dekomposisi regulernya memuat masing-masing dengan multiplisitas yang sama, yaitu 1, 1, dan 2. Latihan: Jika dimensi suatu representasi tak tereduksi adalah 3, berapa multiplisitasnya dalam representasi reguler? (Kunci: 3.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus menggunakan keortogonalan karakter untuk representasi kompleks grup berhingga. Konvensi hasil kali dalam yang dipakai linear pada argumen pertama; hasil akhirnya tidak bergantung pada pilihan konvensi.</p>
<h4>Keterkaitan</h4>
<p>Hasil subbab B menjamin bahwa setiap representasi tak tereduksi muncul, sedangkan perhitungan ini menentukan multiplisitasnya. Subbab D menjumlahkan dimensi semua suku untuk memperoleh identitas jumlah kuadrat.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.4; James &amp; Liebeck (2001) Bab 15.</p>
</details>
<details>
<summary><h3>D. Jumlah kuadrat dimensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan identitas jumlah kuadrat dimensi representasi tak tereduksi dari dekomposisi lengkap representasi reguler. Identitas ini juga menjadi pemeriksaan konsistensi daftar representasi tak tereduksi.</p>
<h4>Poin bahasan</h4>
<p>Setiap representasi tak tereduksi V<sub>i</sub> berdimensi d<sub>i</sub> muncul dengan multiplisitas d<sub>i</sub>. Karena dimensi C[G] adalah |G|, penjumlahan dimensi semua suku menghasilkan Σ<sub>i</sub>d<sub>i</sub><sup>2</sup> = |G|.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil satu wakil dari setiap jenis ekuivalensi representasi tak tereduksi kompleks V<sub>i</sub>, dan tulis d<sub>i</sub> = dim V<sub>i</sub>. Dekomposisi sebagai representasi G adalah C[G] ≅ ⊕<sub>i</sub> V<sub>i</sub><sup>⊕d<sub>i</sub></sup>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan dekomposisi reguler dengan multiplisitas d<sub>i</sub>. Langkah 2: Hitung dimensi ruas kanan sebagai Σ<sub>i</sub>d<sub>i</sub>d<sub>i</sub>. Langkah 3: Samakan dengan dimensi C[G] = |G| untuk memperoleh Σ<sub>i</sub>d<sub>i</sub><sup>2</sup> = |G|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk S<sub>3</sub>, dimensi 1, 1, dan 2 menghasilkan 1<sup>2</sup> + 1<sup>2</sup> + 2<sup>2</sup> = 6 = |S<sub>3</sub>|. Latihan: C<sub>4</sub> mempunyai empat representasi tak tereduksi satu dimensi; periksa identitas tersebut. (Kunci: 1 + 1 + 1 + 1 = 4.)</p>
<h4>Batas Cakupan</h4>
<p>Penjumlahan mencakup tepat satu wakil setiap jenis ekuivalensi representasi tak tereduksi kompleks. Identitas ini merupakan pemeriksaan perlu bagi daftar lengkap, tetapi tidak dengan sendirinya membuktikan bahwa daftar yang diberikan lengkap.</p>
<h4>Keterkaitan</h4>
<p>Identitas ini mengikuti hasil multiplisitas pada subbab C dan berguna untuk memeriksa perhitungan daftar representasi. Subbab E beralih dari dekomposisi ke endomorfisme modul reguler kiri.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.4; James &amp; Liebeck (2001) Bab 15.</p>
</details>
<details>
<summary><h3>E. Endomorfisme representasi reguler</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi endomorfisme A-linear modul reguler kiri A dengan perkalian kanan. Pembuktian juga menunjukkan mengapa urutan perkalian berbalik dalam aljabar lawan.</p>
<h4>Poin bahasan</h4>
<p>Setiap endomorfisme T ditentukan oleh b = T(1), sebab kelinearan terhadap A memberi T(a) = aT(1). Dengan demikian T adalah perkalian kanan oleh b, dan komposisi dua pemetaan tersebut membalik urutan faktor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan A = C[G] dan End<sub>A</sub>(A) adalah aljabar endomorfisme modul reguler kiri. Untuk b ∈ A, definisikan R<sub>b</sub>(a) = ab; aljabar lawan A<sup>op</sup> memiliki perkalian dengan urutan faktor terbalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil T ∈ End<sub>A</sub>(A) dan tetapkan b = T(1). Langkah 2: Dari kelinearan terhadap A, T(a) = T(a·1) = aT(1) = ab, sehingga T = R<sub>b</sub>. Langkah 3: Hitung (R<sub>b</sub> ∘ R<sub>c</sub>)(a) = (ac)b = a(cb), jadi R<sub>b</sub> ∘ R<sub>c</sub> = R<sub>cb</sub> dan End<sub>A</sub>(A) ≅ A<sup>op</sup>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk A = C[C<sub>2</sub>] dengan s<sup>2</sup> = 1 dan b = α + βs, perkalian kanan mengirim 1 ke α + βs dan s ke β + αs. Latihan: Hitung R<sub>b</sub> ∘ R<sub>c</sub> pada a dalam aljabar tak harus komutatif. (Kunci: a ↦ a(cb), sehingga komposisinya R<sub>cb</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>A harus merupakan aljabar asosiatif dengan unsur satu, dan modul yang dipakai adalah A sebagai modul kiri atas dirinya sendiri. Contoh C[C<sub>2</sub>] komutatif, tetapi bukti umum tetap harus mempertahankan urutan cb.</p>
<h4>Keterkaitan</h4>
<p>Subbab A sampai D mengkaji karakter dan dekomposisi representasi reguler; subbab ini mengkaji endomorfismenya sebagai modul. Untuk aljabar grup, identifikasi tersebut menghubungkan operasi perkalian kanan dengan aljabar lawan.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.4; James &amp; Liebeck (2001) Bab 15.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Banyaknya Representasi Tak Tereduksi dan Kelengkapan Tabel</h2></summary>
<p><strong>Catatan:</strong> Pusat aljabar grup menghitung kelas konjugasi dan banyak blok sederhana melalui dua cara yang berbeda. Sepanjang bab, G berhingga, medan dasarnya ℂ, Z(ℂ[G]) menyatakan pusat aljabar grup, dan V₁,…,Vᵣ menyatakan wakil representasi tak tereduksi.</p>
<details>
<summary><h3>A. Basis Jumlah Kelas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa jumlah kelas konjugasi membentuk basis pusat aljabar grup. Pembuktian bertumpu pada koefisien unsur aljabar, bukan pada dugaan tentang banyaknya representasi tak tereduksi.</p>
<h4>Poin bahasan</h4>
<p>Bandingkan syarat ke sentralan dengan koefisien yang konstan pada setiap kelas konjugasi. Tunjukkan bahwa jumlah kelas memiliki penyangga saling lepas sehingga bebas linear dan merentang pusat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis a = Σg∈G a_g g dalam ℂ[G]; a berada di pusat jika hah⁻¹ = a untuk setiap h∈G. Untuk kelas konjugasi C, jumlah kelasnya ialah z_C = Σg∈C g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bandingkan koefisien pada kedua sisi hah⁻¹ = a; diperoleh a_g = a_hgh⁻¹. Langkah 2: Karena konjugasi menghubungkan tepat unsur-unsur dalam kelas yang sama, koefisien a konstan pada setiap kelas. Langkah 3: Nyatakan a sebagai kombinasi z_C; penyangga kelas-kelas yang berbeda saling lepas, maka jumlah kelas bebas linear dan membentuk basis Z(ℂ[G]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di S₃ terdapat kelas {e}, {(12),(13),(23)}, dan {(123),(132)}; jumlah kelasnya ada tiga dan menjadi basis pusat ℂ[S₃]. Latihan: Berapa dimensi pusat ℂ[S₃]? (Kunci: 3, sama dengan banyak kelas konjugasinya.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen ini membuktikan dimensi pusat sama dengan banyak kelas untuk setiap grup berhingga. Contoh S₃ hanya menggambarkan argumen, bukan menggantikan pembuktiannya.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menjadi perhitungan pertama dimensi pusat; subbab B menghitung dimensi yang sama melalui komutannya. Jangan menganggap banyak representasi tak tereduksi sudah sama dengan banyak kelas sebelum pembuktian pada subbab C.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.5; James &amp; Liebeck (2001) Bab 15–16.</p>
</details>
<details>
<summary><h3>B. Pusat dan Komutan Representasi Reguler</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung dimensi pusat dari dekomposisi representasi reguler dan melihat mengapa setiap blok matriks menyumbang satu dimensi pada pusat. Perhitungan ini menyediakan cara kedua untuk menentukan dimensi Z(ℂ[G]).</p>
<h4>Poin bahasan</h4>
<p>Gunakan struktur semisederhana ℂ[G] dan dekomposisi menjadi blok matriks. Hubungkan komutan aksi kiri dengan aljabar berlawanan, lalu hitung pusatnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema struktur aljabar semisederhana kompleks memberi ℂ[G] ≅ ∏ᵢ₌₁ʳ M_{dᵢ}(ℂ), dengan dᵢ = dim Vᵢ. Aljabar berlawanan Aᵒᵖ memiliki perkalian dengan urutan faktor dibalik; untuk aksi kiri reguler, komutan endomorfisme yang bersifat A-linear diidentifikasi dengan Aᵒᵖ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uraikan aljabar grup sebagai hasil kali blok matriks M_{dᵢ}(ℂ). Langkah 2: Setiap blok matriks memiliki pusat berupa matriks skalar, yaitu ℂI, sehingga dimensinya satu. Langkah 3: Pusat hasil kali blok adalah hasil kali pusat setiap blok; akibatnya dimensi pusat sama dengan banyak blok, yaitu r.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk S₃, dimensi representasi tak tereduksi adalah 1, 1, dan 2, sehingga aljabar grup terurai menjadi M₁(ℂ) × M₁(ℂ) × M₂(ℂ); pusatnya berdimensi 3. Latihan: Berapa dimensi pusat dari ℂ ⊕ M₂(ℂ)? (Kunci: 2, satu dimensi dari setiap blok.)</p>
<h4>Batas Cakupan</h4>
<p>Penguraian blok dan kesimpulan ini menggunakan semisederhana aljabar grup di atas ℂ untuk grup berhingga. Kesimpulan tidak otomatis berlaku atas medan dengan karakteristik yang membagi orde grup.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menghitung dimensi pusat dari kelas konjugasi, sedangkan subbab ini menghitungnya dari blok sederhana. Menyamakan kedua hasil pada subbab C membuktikan jumlah representasi tak tereduksi sama dengan jumlah kelas.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.5; James &amp; Liebeck (2001) Bab 15–16.</p>
</details>
<details>
<summary><h3>C. Jumlah Representasi Tak Tereduksi Sama dengan Jumlah Kelas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyimpulkan bahwa banyak representasi tak tereduksi kompleks yang tak ekuivalen sama dengan banyak kelas konjugasi. Argumen ini sekaligus memastikan kelengkapan daftar representasi apabila jumlah kelas sudah diketahui.</p>
<h4>Poin bahasan</h4>
<p>Gabungkan basis pusat dari jumlah kelas dengan perhitungan pusat melalui blok matriks. Bedakan pembuktian jumlah tersebut dari pemeriksaan tabel karakter yang hanya mencantumkan beberapa baris.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan k adalah banyak kelas konjugasi G dan r banyak representasi tak tereduksi kompleks yang tak ekuivalen. Setiap representasi memberikan satu blok sederhana dalam dekomposisi ℂ[G].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Dari subbab A, jumlah kelas konjugasi membentuk basis Z(ℂ[G]), maka dim Z(ℂ[G]) = k. Langkah 2: Dari subbab B, setiap blok matriks menyumbang satu dimensi pusat, maka dim Z(ℂ[G]) = r. Langkah 3: Samakan kedua perhitungan untuk memperoleh r = k; tidak diperlukan asumsi awal bahwa daftar karakter yang tersedia sudah lengkap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: S₃ memiliki tiga kelas konjugasi, sehingga r = 3; tiga representasi tak tereduksinya berdimensi 1, 1, dan 2, sesuai 1² + 1² + 2² = 6 = |S₃|. Latihan: Jika sebuah grup berhingga memiliki lima kelas konjugasi, berapa banyak representasi tak tereduksi kompleks tak ekuivalen? (Kunci: 5.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan menghitung representasi tak tereduksi kompleks hingga ekuivalensi, bukan dimensinya. Pembuktian memakai hasil struktur aljabar grup dan tidak langsung berlaku untuk representasi atas medan sembarang.</p>
<h4>Keterkaitan</h4>
<p>Kesetaraan r = k menjadi dasar kelengkapan tabel karakter dan penggunaan ortogonalitas baris pada subbab D. Hasil ini tidak menyatakan bahwa setiap fungsi kelas merupakan karakter suatu representasi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.5; James &amp; Liebeck (2001) Bab 15–16.</p>
</details>
<details>
<summary><h3>D. Karakter sebagai Basis Fungsi Kelas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa karakter representasi tak tereduksi membentuk basis ruang fungsi kelas kompleks. Peran ortogonalitas baris adalah membuktikan kebebasan linear, sedangkan banyaknya karakter memberi spanning.</p>
<h4>Poin bahasan</h4>
<p>Fungsi kelas bernilai konstan pada kelas konjugasi sehingga ruangnya berdimensi k. Ortogonalitas karakter memberi r vektor bebas linear; dari r = k, vektor-vektor itu menjadi basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi kelas ialah fungsi f:G→ℂ yang memenuhi f(hgh⁻¹) = f(g). Hasil kali dalam karakter dapat ditulis ⟨χ,ψ⟩ = (1/|G|)Σg∈G χ(g) ψ̄(g); karakter tak tereduksi saling ortonormal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena fungsi kelas ditentukan oleh satu nilai pada tiap kelas konjugasi, dimensi ruangnya adalah k. Langkah 2: Ortogonalitas karakter tak tereduksi menyatakan ⟨χᵢ,χⱼ⟩ = 1 jika i = j dan 0 jika i ≠ j, sehingga karakter-karakter itu bebas linear. Langkah 3: Karena jumlahnya r = k, karakter-karakter tersebut membentuk basis ruang fungsi kelas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk S₃, dimensi ruang fungsi kelas adalah 3; karakter tak tereduksi dengan nilai baris (1,1,1), (1,−1,1), dan (2,0,−1) saling ortogonal dengan bobot kelas 1, 3, 2. Latihan: Apakah fungsi kelas berdimensi 3 dapat direntang oleh tiga karakter ortonormal? (Kunci: Ya, karena tiga vektor ortonormal bebas linear dan jumlahnya sama dengan dimensi ruang.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan menyatakan setiap fungsi kelas adalah kombinasi linear kompleks karakter tak tereduksi. Kombinasi tersebut tidak harus menjadi karakter suatu representasi.</p>
<h4>Keterkaitan</h4>
<p>Hasil kali dalam membuktikan ortogonalitas baris, dan kesamaan jumlah baris dengan jumlah kelas memberi kelengkapan basis. Subbab E menggunakan ukuran matriks karakter yang persegi untuk memperoleh ortogonalitas kolom.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.5; James &amp; Liebeck (2001) Bab 15–16.</p>
</details>
<details>
<summary><h3>E. Ortogonalitas Kolom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan ortogonalitas kolom karakter dari ortogonalitas baris setelah membuktikan bahwa matriks karakter berbobot berbentuk persegi. Rumus kolom menghasilkan ukuran pemusat unsur dan berguna untuk memeriksa tabel karakter.</p>
<h4>Poin bahasan</h4>
<p>Bobot kelas menormalkan baris karakter menjadi baris ortonormal. Matriks persegi dengan baris ortonormal juga memiliki kolom ortonormal; penjabaran entri menghasilkan rumus ortogonalitas kolom.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk wakil kelas C dan χᵢ, tetapkan UᵢC = √(|C|/|G|)χᵢ(c). Ukuran pemusat C_G(c) memenuhi |C|·|C_G(c)| = |G|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ada k kelas dan, menurut subbab C, k karakter tak tereduksi, maka U persegi. Langkah 2: Ortogonalitas baris memberi UU* = I; karena U persegi, U*U = I juga. Langkah 3: Kesamaan entri kolom memberi Σᵢ χ̄ᵢ(c)χᵢ(d) = 0 untuk kelas berbeda, dan |C_G(c)| untuk c dan d dalam kelas yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada S₃, kolom identitas dan transposisi memiliki hasil kali 1·1 + 1·(−1) + 2·0 = 0; norma kuadrat kolom transposisi ialah 1² + (−1)² + 0² = 2 = |C_G((12))|. Latihan: Untuk kelas siklus tiga di S₃, hitung norma kuadrat kolom dari nilai karakter 1, 1, −1. (Kunci: 1² + 1² + (−1)² = 3, sama dengan ukuran pemusat siklus tiga.)</p>
<h4>Batas Cakupan</h4>
<p>Penurunan ini menggunakan ortogonalitas baris serta kesamaan jumlah karakter dan kelas yang telah dibuktikan sebelumnya. Ortogonalitas kolom tidak digunakan untuk membuktikan premisnya sendiri.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi pemeriksaan tabel karakter melalui hubungan antara baris dan kolom. Rumus dapat dipakai untuk memeriksa nilai karakter serta ukuran pemusat, tetapi tidak menggantikan pembuktian bahwa daftar karakter lengkap.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.5; James &amp; Liebeck (2001) Bab 15–16.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Tabel dan Matriks S₃</h2></summary>
<p><strong>Catatan:</strong> Matriks konkret dan dekomposisi karakter pada S₃ saling memverifikasi satu sama lain. Definisi Bab: r = (123), s = (12) dengan r³ = s² = 1 dan srs = r⁻¹; basis bidang standar u = e₁ − e₂, v = e₂ − e₃. Batas Bab: Gunakan konvensi aksi permutasi e<sub>x</sub> ↦ e<sub>gx</sub>.</p>

<details>
<summary><h3>A. Bidang Jumlah Nol</h3></summary>
<p><strong>Catatan:</strong> Pisahkan representasi permutasi C³ menjadi bagian diagonal dan bidang jumlah nol, lalu periksa karakter bagian bidang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menunjukkan C³=D⊕W, dengan D diagonal dan W={(x₁,x₂,x₃): x₁+x₂+x₃=0}, serta menghitung karakter W.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan ruang, invariansi W, proyeksi ke D, dan pengurangan karakter representasi permutasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup memenuhi r³=s²=1 dan srs=r⁻¹. D dibentang oleh (1,1,1), sedangkan W adalah kernel jumlah koordinat dan dibentang oleh u,v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Proyeksikan x ke D dengan p(x)=((x₁+x₂+x₃)/3)(1,1,1). Langkah 2: Karena jumlah koordinat dipertahankan oleh permutasi, W invarian dan C³=D⊕W. Langkah 3: Kurangi karakter D dari karakter permutasi, yaitu (3,1,0)−(1,1,1)=(2,0,−1), untuk kelas identitas, transposisi, dan 3-siklus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dim W=3−1=2 dan χW=(2,0,−1); akibatnya jejak pada transposisi 0 dan pada 3-siklus −1. Latihan: hitung dimensi W dari pemisahan tersebut. (Kunci: 2.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan memakai representasi permutasi S₃ atas ℂ dan proyeksi dengan pembagi 3. Contoh karakter ini menjelaskan pemisahan tersebut, bukan klaim bagi semua representasi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyiapkan basis u,v untuk matriks pembangkit pada B dan menjadi dasar pembacaan tabel karakter pada D. Gunakan aksi yang telah ditetapkan agar tidak tertukar konvensi permutasi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3–§2.5; James &amp; Liebeck (2001) Bab 16–17.</p>
</details>

<details>
<summary><h3>B. Matriks Pembangkit Standar</h3></summary>
<p><strong>Catatan:</strong> Hitung aksi r dan s pada basis bidang jumlah nol, lalu susun matriks dengan koordinat citra sebagai kolom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh matriks representasi standar S₃ pada basis u,v dari aksi permutasi.</p>
<h4>Poin bahasan</h4>
<p>Aksi r dan s pada vektor basis, penyusunan kolom matriks, dan konsistensi konvensi aksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil u=e₁−e₂ dan v=e₂−e₃. Vektor koordinat ditulis sebagai kolom, sehingga kolom matriks adalah koordinat citra vektor basis terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Dari aksi r=(123), diperoleh r(u)=v dan r(v)=−u−v. Langkah 2: Dari s=(12), diperoleh s(u)=−u dan s(v)=u+v. Langkah 3: Susun koordinat citra sebagai kolom, sehingga R=[[0,−1],[1,−1]] dan S=[[-1,1],[0,1]].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kolom pertama R adalah koordinat r(u)=v, yaitu (0,1), sedangkan kolom keduanya koordinat r(v)=−u−v, yaitu (−1,−1). Latihan: tulis kolom kedua S. (Kunci: (1,1), sebab s(v)=u+v.)</p>
<h4>Batas Cakupan</h4>
<p>Matriks ini memakai basis dan konvensi aksi yang ditetapkan dalam bab. Jika konvensi aksi atau urutan basis diubah, matriks harus dihitung kembali.</p>
<h4>Keterkaitan</h4>
<p>Hasil B menjadi masukan bagi pemeriksaan relasi di ℂ. Pemisahan C³=D⊕W pada A menjelaskan ruang tempat matriks ini bekerja.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3–§2.5; James &amp; Liebeck (2001) Bab 16–17.</p>
</details>

<details>
<summary><h3>C. Pemeriksaan Relasi S₃</h3></summary>
<p><strong>Catatan:</strong> Verifikasi bahwa matriks pada B memenuhi relasi pembangkit S₃, sehingga benar-benar mendefinisikan representasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa R³=I, S²=I, dan SRS=R⁻¹ melalui perkalian matriks.</p>
<h4>Poin bahasan</h4>
<p>Relasi pembangkit, invers R, jejak matriks, dan validasi representasi standar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan R=[[0,−1],[1,−1]] dan S=[[-1,1],[0,1]] dari B. Relasi srs=r⁻¹ berarti SRS=R⁻¹, dengan perkalian matriks dibaca dari kanan ke kiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kalikan R untuk memperoleh R²=[[-1,1],[−1,0]] dan R³=I. Langkah 2: Kalikan S dengan dirinya untuk memperoleh S²=I. Langkah 3: Periksa SRS=R²=R⁻¹; semua relasi terpenuhi dan matriks mendefinisikan representasi S₃.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: R²=[[-1,1],[−1,0]], sehingga R⁻¹=R² dan R³=I. Latihan: tentukan jejak S. (Kunci: 0, dari jumlah unsur diagonal −1+1.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini membuktikan relasi untuk matriks yang diberikan, bukan untuk setiap pilihan matriks. Perubahan konvensi permutasi harus disertai penyesuaian matriks.</p>
<h4>Keterkaitan</h4>
<p>Matriks yang tervalidasi memberi contoh konkret representasi berdimensi dua. Karakternya dipakai bersama karakter trivial dan tanda untuk membangun tabel pada D.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3–§2.5; James &amp; Liebeck (2001) Bab 16–17.</p>
</details>

<details>
<summary><h3>D. Tiga Baris Karakter dan Gram</h3></summary>
<p><strong>Catatan:</strong> Susun tiga karakter tak tereduksi S₃ dan periksa keortogonalannya dengan ukuran kelas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung hasil kali dalam karakter dan mengenali kelengkapan tabel karakter S₃.</p>
<h4>Poin bahasan</h4>
<p>Karakter trivial, karakter tanda, karakter standar, ukuran kelas, keortogonalan, dan jumlah kuadrat dimensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Urutan kelas adalah identitas, transposisi, dan 3-siklus, dengan ukuran 1, 3, dan 2. Ketiga barisnya ialah 1=(1,1,1), ε=(1,−1,1), dan W=(2,0,−1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk karakter α dan β, hitung hasil kali dalam dengan jumlah berbobot ukuran kelas, dibagi 6. Langkah 2: Normanya masing-masing (1+3+2)/6=1, (1+3+2)/6=1, dan (4+0+2)/6=1. Langkah 3: Hasil kali silang bernilai nol; tiga baris saling ortogonal dan jumlah kuadrat dimensi 1²+1²+2²=6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hasil kali dalam 1 dan ε adalah (1−3+2)/6=0. Latihan: hitung hasil kali dalam 1 dan W. (Kunci: (2+0−2)/6=0.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan berlaku untuk karakter kompleks S₃ dengan ukuran kelas tersebut. Kelengkapan mengikuti teorema umum ketika jumlah karakter tak tereduksi sama dengan jumlah kelas konjugasi.</p>
<h4>Keterkaitan</h4>
<p>Tabel ini dipakai untuk menguraikan hasil kali tensor pada E. Matriks pada B dan relasi pada C memberi realisasi konkret bagi baris W.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3–§2.5; James &amp; Liebeck (2001) Bab 16–17.</p>
</details>

<details>
<summary><h3>E. Dekomposisi Hasil Kali Tensor Standar</h3></summary>
<p><strong>Catatan:</strong> Gunakan hasil kali titik demi titik karakter untuk menguraikan W⊗W menjadi representasi tak tereduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung multiplisitas karakter trivial, tanda, dan standar dalam W⊗W.</p>
<h4>Poin bahasan</h4>
<p>Karakter hasil kali tensor, hasil kali dalam berbobot, multiplisitas, dan pemeriksaan dimensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Karakter hasil kali tensor adalah hasil kali titik demi titik karakter faktornya. Karena χW=(2,0,−1), karakter W⊗W ialah χW²=(4,0,1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil hasil kali titik demi titik untuk memperoleh (4,0,1). Langkah 2: Hasil kali dalam dengan 1, ε, dan W berturut-turut ialah (4+2)/6=1, (4+2)/6=1, dan (8−2)/6=1. Langkah 3: Maka W⊗W≅1⊕ε⊕W; dimensinya 1+1+2=4, sama dengan dimensi W⊗W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kelas transposisi, nilai χW² adalah 0²=0, sedangkan pada 3-siklus nilainya (−1)²=1. Latihan: hitung dimensi jumlah 1⊕ε⊕W. (Kunci: 4.)</p>
<h4>Batas Cakupan</h4>
<p>Dekomposisi menggunakan representasi kompleks S₃ dan tabel pada D. Pemeriksaan dimensi mendukung hasil, sedangkan multiplisitas diperoleh dari hasil kali dalam karakter.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan ini menerapkan tabel karakter D pada operasi tensor. Subbab F membatasi kesimpulan karakter kompleks ini saat karakteristik medan berubah.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3–§2.5; James &amp; Liebeck (2001) Bab 16–17.</p>
</details>

<details>
<summary><h3>F. Kontras Modular untuk S₃</h3></summary>
<p><strong>Catatan:</strong> Bedakan teori representasi kompleks dari teori atas medan karakteristik 2 atau 3, tempat teorema Maschke tidak berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa tabel karakter biasa tidak langsung memberi dekomposisi representasi modular.</p>
<h4>Poin bahasan</h4>
<p>Hipotesis teorema Maschke, keterbalikan orde grup, reduksi nilai karakter, dan batas cakupan pembahasan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Maschke menjamin keteruraian apabila karakteristik medan tidak membagi orde grup. Untuk S₃, orde grup adalah 6; kasus karakteristik 2 atau 3 memerlukan teori representasi modular.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa orde S₃, yaitu 6. Langkah 2: Di karakteristik 2 atau 3, unsur 6 bernilai nol sehingga tidak memiliki invers di medan; hipotesis Maschke gagal. Langkah 3: Karena itu jangan menyimpulkan dekomposisi modular hanya dengan mereduksi entri tabel karakter kompleks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di karakteristik 2, 6=0, sehingga pembagian dengan 6 dalam rumus hasil kali dalam tidak sah. Latihan: apakah Maschke berlaku untuk S₃ atas medan berkarakteristik 5? (Kunci: Ya, sebab 5 tidak membagi 6.)</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menunjukkan batas penggunaan hasil kompleks, bukan mengembangkan teori representasi modular atau menghitung modul tak terurai.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi penutup tabel kompleks S₃ dan mengingatkan pembaca untuk memeriksa karakteristik medan sebelum memakai keteruraian. Bahasan lanjutan memerlukan perangkat teori modular tersendiri.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3–§2.5; James &amp; Liebeck (2001) Bab 16–17.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Grup abelian dan siklik</h2></summary>
<p><strong>Catatan:</strong> Schur memaksa image commute sebagai scalars pada irrep. Definisi Bab: G finite abelian, complex representations; Cn=〈g〉, ζ primitive nth root. Batas Bab: Tidak memindahkan hasil ke irreducibles real tanpa adjustment.</p>

<details>
<summary><h3>A. Representasi tak tereduksi grup abelian berdimensi satu</h3></summary>
<p><strong>Catatan:</strong> Komutasi aksi grup abelian dan lemma Schur menunjukkan bahwa setiap representasi kompleks tak tereduksi grup abelian berhingga berdimensi satu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan teorema dimensi satu dengan memeriksa pemetaan ekuivarian dan menggunakan lemma Schur.</p>
<h4>Poin bahasan</h4>
<p>Setiap operator aksi saling komutatif; lemma Schur menjadikannya skalar; setiap garis menjadi subruang invarian, sehingga ketaktereduksian memaksa dimensi satu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan G grup abelian berhingga dan V ruang kompleks tak nol dengan representasi ρ tak tereduksi. Untuk setiap g dalam G, ρ(g) adalah operator pada V, sedangkan End<sub>G</sub>(V) menyatakan operator yang ekuivarian terhadap aksi G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk setiap g dan h dalam G, abelianitas memberi ρ(g)ρ(h)=ρ(h)ρ(g), sehingga ρ(g) merupakan pemetaan ekuivarian dari V ke V. Langkah 2: Lemma Schur memberi End<sub>G</sub>(V)=C·I, maka setiap ρ(g) adalah skalar. Langkah 3: Setiap garis dalam V invarian terhadap semua skalar; karena V tak nol dan tak tereduksi, V harus berdimensi satu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C<sub>2</sub>=⟨s⟩, relasi s²=1 mengharuskan representasi satu dimensi memenuhi ρ(s)=1 atau ρ(s)=−1. Latihan: Jelaskan mengapa representasi trivial ⊕ tanda pada C<sub>2</sub> bukan tak tereduksi. (Kunci: Kedua garis komponen invarian, jadi representasi terurai.)</p>
<h4>Batas Cakupan</h4>
<p>Bukti memakai medan kompleks dan ruang tak nol; kesimpulan ini tidak langsung berlaku bagi representasi tak tereduksi real tanpa penyesuaian. Sebagai contoh, dua karakter nonreal C<sub>3</sub> tidak boleh disamakan dengan satu representasi kompleks dua dimensi tak tereduksi.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menjadi dasar untuk mengklasifikasikan karakter grup siklik dan memahami representasi grup abelian melalui garis-garis invarian.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.1; James &amp; Liebeck (2001) Bab 9, Bab 16.</p>
</details>

<details>
<summary><h3>B. Karakter grup siklik secara eksplisit</h3></summary>
<p><strong>Catatan:</strong> Karakter C<sub>n</sub> ditentukan oleh nilai karakter pada generator, yang harus berupa akar satuan berorde yang membagi n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan semua karakter kompleks grup siklik berhingga dan menentukan kernel representasi satu dimensinya.</p>
<h4>Poin bahasan</h4>
<p>Pilih akar primitif ζ berorde n; kirim generator g ke ζ<sup>j</sup>; gunakan relasi g<sup>n</sup>=1 untuk memperoleh seluruh nilai karakter dan n pilihan indeks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis C<sub>n</sub>=⟨g⟩ dan ζ=e<sup>2πi/n</sup>. Untuk j=0,…,n−1, karakter χ<sub>j</sub> mengambil nilai kompleks pada unsur grup; indeks j dipahami modulo n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan ρ<sub>j</sub>(g)=ζ<sup>j</sup>; relasi g<sup>n</sup>=1 terpenuhi karena ζ<sup>jn</sup>=1. Langkah 2: Untuk setiap pangkat g<sup>a</sup>, definisikan χ<sub>j</sub>(g<sup>a</sup>)=ζ<sup>ja</sup>. Langkah 3: Ambil j=0,…,n−1; nilai pada g membedakan semua karakter, sehingga diperoleh n karakter berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk C<sub>4</sub>, ζ=i dan χ<sub>1</sub> bernilai 1, i, −1, −i pada 1, g, g², g³; kernel χ<sub>1</sub> hanya memuat 1. Latihan: Tuliskan nilai χ<sub>2</sub> pada unsur yang sama dan tentukan kernelnya. (Kunci: Nilainya 1, −1, 1, −1; kernel adalah {1,g²}.)</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi ini berlaku untuk karakter kompleks C<sub>n</sub>, dengan n≥1. Pangkat g<sup>a</sup> ditafsirkan modulo n, sehingga nilai karakter tidak bergantung pada wakil eksponen yang dipilih.</p>
<h4>Keterkaitan</h4>
<p>Karakter eksplisit menyediakan baris-baris yang diuji keortogonalannya pada subbab berikutnya dan menjadi contoh dasar untuk operasi dual serta tensor.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.1; James &amp; Liebeck (2001) Bab 9, Bab 16.</p>
</details>

<details>
<summary><h3>C. Keortogonalan melalui jumlah geometri</h3></summary>
<p><strong>Catatan:</strong> Jumlah geometri akar satuan membuktikan bahwa karakter berbeda C<sub>n</sub> saling ortogonal untuk hasil kali dalam fungsi kelas yang dinormalisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan keortogonalan karakter siklik dengan membedakan rasio geometri yang sama dengan satu dan yang bukan satu.</p>
<h4>Poin bahasan</h4>
<p>Jumlah nilai χ<sub>i</sub>χ̄<sub>j</sub> adalah jumlah pangkat ζ<sup>i−j</sup>; hasilnya nol untuk i≠j dan n untuk i=j; pembagian dengan n menghasilkan δ<sub>ij</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi f dan h pada C<sub>n</sub>, gunakan ⟨f,h⟩=(1/n)Σ<sub>a=0</sub><sup>n−1</sup>f(g<sup>a</sup>)h̄(g<sup>a</sup>). Tulis q=ζ<sup>i−j</sup>; garis atas menyatakan konjugat kompleks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Substitusikan χ<sub>i</sub>(g<sup>a</sup>)χ̄<sub>j</sub>(g<sup>a</sup>)=q<sup>a</sup> ke dalam jumlah. Langkah 2: Jika i≠j modulo n, maka q≠1 dan (1−q)Σ<sub>a=0</sub><sup>n−1</sup>q<sup>a</sup>=1−q<sup>n</sup>=0, sehingga jumlahnya nol. Langkah 3: Jika i=j, setiap suku satu dan jumlahnya n; setelah normalisasi, ⟨χ<sub>i</sub>,χ<sub>j</sub>⟩=δ<sub>ij</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C<sub>4</sub>, jumlah 1+i−1−i=0, sehingga χ<sub>0</sub> dan χ<sub>1</sub> ortogonal setelah dibagi 4. Latihan: Hitung ⟨χ<sub>1</sub>,χ<sub>3</sub>⟩ pada C<sub>4</sub>. (Kunci: Dengan χ̄<sub>3</sub>(g<sup>a</sup>)=i<sup>a</sup>, jumlah sukunya 1·1 + i·i + (−1)(−1) + (−i)(−i) = 1 − 1 + 1 − 1 = 0, maka hasil kali dalamnya nol.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen menggunakan q<sup>n</sup>=1 dan pembagian oleh 1−q hanya ketika q≠1. Normalisasi 1/n penting untuk memperoleh norma satu bagi setiap karakter.</p>
<h4>Keterkaitan</h4>
<p>Keortogonalan memperlihatkan bahwa karakter-karakter yang telah dihitung berbeda dan menjadi alat untuk mengenali komponen dalam representasi yang terurai.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.1; James &amp; Liebeck (2001) Bab 9, Bab 16.</p>
</details>

<details>
<summary><h3>D. Diagonalisasi serentak representasi abelian</h3></summary>
<p><strong>Catatan:</strong> Teorema Maschke dan hasil dimensi satu memberi basis yang mendiagonalkan semua operator aksi secara serentak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa representasi kompleks grup abelian berhingga berdimensi hingga memiliki basis yang terdiri atas vektor-vektor eigen bersama.</p>
<h4>Poin bahasan</h4>
<p>Representasi terurai sebagai jumlah langsung representasi tak tereduksi; setiap komponen berdimensi satu; basis yang dipilih dari komponen tersebut mendiagonalkan setiap ρ(g).</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan G abelian berhingga dan V ruang kompleks berdimensi hingga dengan aksi ρ. Basis eigen bersama berarti setiap vektor basis merupakan vektor eigen bagi ρ(g) untuk setiap g dalam G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan teorema Maschke untuk menguraikan V sebagai jumlah langsung representasi tak tereduksi. Langkah 2: Gunakan hasil subbab A untuk menyimpulkan bahwa setiap komponen adalah garis invarian. Langkah 3: Pilih satu vektor basis tak nol dari setiap garis; relatif terhadap basis gabungan ini, semua ρ(g) berbentuk matriks diagonal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C<sub>3</sub>, aksi generator dengan matriks diag(1,ζ,ζ²), ζ=e<sup>2πi/3</sup>, sudah diagonal; setiap pangkatnya juga diagonal pada basis yang sama. Latihan: Jika matriks aksi dalam basis baru ialah P<sup>−1</sup>diag(1,ζ,ζ²)P, sebutkan basis yang mendiagonalkannya. (Kunci: Kolom-kolom P, karena perubahan kembali ke basis awal menghilangkan P dan P<sup>−1</sup>.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan memerlukan grup berhingga, medan kompleks, dan ruang berdimensi hingga. Diagonalisasi serentak berarti satu basis berlaku bagi semua unsur grup, bukan basis berbeda untuk setiap operator.</p>
<h4>Keterkaitan</h4>
<p>Penguraian menjadi garis invarian menjelaskan bentuk representasi abelian; operasi pada karakter garis-garis tersebut dibahas melalui dual dan tensor.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.1; James &amp; Liebeck (2001) Bab 9, Bab 16.</p>
</details>

<details>
<summary><h3>E. Dual dan tensor pada grup siklik</h3></summary>
<p><strong>Catatan:</strong> Perkalian karakter pada hasil tensor menjumlahkan indeks modulo n, sedangkan dual mengganti tanda indeks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan karakter hasil tensor dan representasi dual dari karakter satu dimensi C<sub>n</sub>.</p>
<h4>Poin bahasan</h4>
<p>Nilai tensor adalah hasil kali nilai karakter; karakter dual adalah invers perkalian karakter; indeks dijumlahkan atau dinegasikan modulo n.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk karakter satu dimensi χ<sub>i</sub> dan χ<sub>j</sub>, tulis χ<sub>i</sub>⊗χ<sub>j</sub> bagi karakter representasi tensor dan χ<sub>i</sub><sup>*</sup> bagi karakter representasi dual. Pada C<sub>n</sub>, χ<sub>i</sub>(g<sup>a</sup>)=ζ<sup>ia</sup>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kalikan nilai pada g<sup>a</sup>, sehingga ζ<sup>ia</sup>ζ<sup>ja</sup>=ζ<sup>(i+j)a</sup>. Langkah 2: Kenali hasilnya sebagai χ<sub>i+j</sub>, dengan indeks dibaca modulo n. Langkah 3: Ambil nilai invers atau konjugat kompleks untuk dual, sehingga χ<sub>i</sub><sup>*</sup>=χ<sub>−i</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C<sub>5</sub>, χ<sub>2</sub>⊗χ<sub>4</sub>=χ<sub>1</sub> karena 2+4≡1 modulo 5, dan χ<sub>2</sub><sup>*</sup>=χ<sub>3</sub>. Latihan: Tentukan χ<sub>3</sub>⊗χ<sub>3</sub> dan χ<sub>4</sub><sup>*</sup> pada C<sub>5</sub>. (Kunci: χ<sub>3</sub>⊗χ<sub>3</sub>=χ<sub>1</sub> dan χ<sub>4</sub><sup>*</sup>=χ<sub>1</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini membahas karakter satu dimensi grup siklik dengan nilai kompleks. Penjumlahan indeks dilakukan modulo n dan tidak menyatakan penjumlahan dimensi representasi.</p>
<h4>Keterkaitan</h4>
<p>Aturan indeks memberikan perhitungan langsung bagi tensor dan dual; untuk grup yang lebih umum, operasi serupa perlu dianalisis melalui karakter dan penguraian representasi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.1; James &amp; Liebeck (2001) Bab 9, Bab 16.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Induksi melalui koset</h2></summary>
<p><strong>Catatan:</strong> Induced representation dibangun sebagai balanced tensor, bukan formula karakter tanpa ruang. Definisi Bab: H≤G, W H-module; Ind_H^G W=C[G]⊗_(C[H])W; gh⊗w=g⊗hw. Batas Bab: H finite index otomatis; balanced module tensor dirujuk Buku26 dengan konstruksi lokal.</p>
<details>
<summary><h3>A. Hasil bagi seimbang untuk induksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membangun Ind<sub>H</sub><sup>G</sup> W dari simbol g⊗w dan memastikan aksi G terdefinisi dengan baik.</p>
<h4>Poin bahasan</h4>
<p>Simbol bebas dibuat linear terhadap w; relasi seimbang mengidentifikasi gh⊗w dengan g⊗hw; perkalian kiri oleh G mempertahankan relasi tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk H≤G dan modul W atas H, definisikan Ind<sub>H</sub><sup>G</sup> W=C[G]⊗<sub>C[H]</sub>W. Hasil kali tensor ini adalah hasil bagi ruang yang dibangun oleh simbol g⊗w terhadap relasi gh⊗w=g⊗hw.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk ruang simbol yang linear terhadap w. Langkah 2: Ambil hasil bagi oleh relasi gh⊗w=g⊗hw. Langkah 3: Definisikan a·(g⊗w)=ag⊗w; relasi tetap berlaku setelah dikalikan a, sehingga aksi G terdefinisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk H=〈(12)〉≤S₃ dan W trivial berdimensi satu, terdapat tiga koset kiri, sehingga dimensi induksi adalah 3; aksi S₃ pada basis koset memiliki karakter bernilai 3 pada identitas, 1 pada transposisi, dan 0 pada siklus panjang tiga. Latihan: Mengapa aksi kiri mempertahankan relasi? (Kunci: Relasi dipetakan ke agh⊗w=ag⊗hw.)</p>
<h4>Batas Cakupan</h4>
<p>Di bab ini G berhingga dan modul berdimensi hingga atas ℂ; konstruksi hasil kali tensor seimbang digunakan dalam pengertian modul biasa.</p>
<h4>Keterkaitan</h4>
<p>Konstruksi ini menjadi dasar pemilihan wakil koset dan perhitungan aksi pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.1; James &amp; Liebeck (2001) Bab 21.</p>
</details>
<details>
<summary><h3>B. Basis koset untuk induksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memilih wakil koset kiri dan memperoleh deskripsi basis serta dimensi representasi terinduksi.</p>
<h4>Poin bahasan</h4>
<p>Wakil koset menguraikan C[G] sebagai jumlah langsung modul atas ℂ[H]; setelah dikalikan tensor dengan W, setiap wakil menyumbang satu salinan W.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pilih T yang memuat tepat satu wakil untuk setiap koset kiri tH di G. Dengan demikian setiap g∈G ditulis secara tunggal sebagai th, dengan t∈T dan h∈H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uraikan C[G]=⊕<sub>t∈T</sub>tC[H] sebagai modul kanan C[H]. Langkah 2: Ambil hasil kali tensor dengan W atas ℂ[H]. Langkah 3: Dapatkan Ind<sub>H</sub><sup>G</sup>W≅⊕<sub>t∈T</sub>(t⊗W), sehingga dimensinya [G:H]dim W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk H=〈(12)〉≤S₃, indeksnya 3; jika W berdimensi 2, basis koset memberikan enam dimensi pada induksi. Latihan: Hitung dimensi induksi untuk indeks 4 dan dim W=3. (Kunci: 4×3=12.)</p>
<h4>Batas Cakupan</h4>
<p>Uraian ini menggunakan G berhingga dan wakil koset kiri; pemilihan wakil mengubah penulisan basis, tetapi tidak mengubah dimensi atau kelas ekuivalensi modul.</p>
<h4>Keterkaitan</h4>
<p>Basis koset menjadi perangkat untuk menuliskan matriks aksi: setiap hasil kali gt diuraikan kembali sebagai t′h.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.1; James &amp; Liebeck (2001) Bab 21.</p>
</details>
<details>
<summary><h3>C. Aksi matriks pada koset</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung aksi G pada basis koset dan memahami bagaimana aksi H pada W muncul dalam matriks induksi.</p>
<h4>Poin bahasan</h4>
<p>Untuk setiap g∈G dan t∈T, tulis gt=t′h; citra t⊗w menjadi t′⊗hw. Pilihan wakil menentukan bentuk matriks, sedangkan relasi seimbang memastikan aksi grup konsisten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan wakil T dari koset kiri dan representasi ρ:H→GL(W). Untuk setiap pasangan g,t, terdapat tepat satu t′∈T dan h∈H dengan gt=t′h.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung gt dan uraikan sebagai t′h. Langkah 2: Terapkan g pada t⊗w dengan rumus g·(t⊗w)=t′⊗ρ(h)w. Langkah 3: Isikan blok ρ(h) pada posisi yang membawa komponen t ke t′; komposisi aksi mengikuti perkalian di G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S₃ dengan H=〈(12)〉 dan W trivial, ambil T={1,(13),(23)}; setiap g hanya memindahkan tiga vektor basis, sehingga matriksnya adalah matriks permutasi. Latihan: Berapa jejak matriks aksi transposisi (12) pada basis koset tersebut? (Kunci: 1, sebab tepat satu koset tetap.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh matriks permutasi berlaku untuk W trivial; jika W tidak trivial, blok matriks dapat memuat aksi ρ(h), bukan sekadar angka 0 dan 1.</p>
<h4>Keterkaitan</h4>
<p>Rumus aksi ini mencakup kasus H={1}, yang menghasilkan representasi reguler, dan membantu membedakan peran koset dari aksi pada W.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.1; James &amp; Liebeck (2001) Bab 21.</p>
</details>
<details>
<summary><h3>D. Induksi dari subgrup identitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali induksi dari subgrup identitas sebagai representasi reguler dan menuliskan aksi pada basisnya.</p>
<h4>Poin bahasan</h4>
<p>Untuk H={1} dan W=C, relasi seimbang tidak menambahkan identifikasi selain linearitas; vektor g⊗1 membentuk basis yang diindeks oleh G.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi reguler kiri C[G] memiliki basis unsur g∈G dan aksi a·g=ag. Pada induksi dari subgrup identitas, pemetaan g⊗1↦g mengidentifikasi Ind<sub>{1}</sub><sup>G</sup>C dengan C[G].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan H={1} dan W=C. Langkah 2: Petakan g⊗1 ke unsur basis g di ℂ[G]. Langkah 3: Periksa bahwa aksi kiri mengirim g⊗1 ke ag⊗1, tepat sesuai aksi reguler kiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G=C₃=〈r〉, basisnya 1⊗1, r⊗1, r²⊗1; aksi r memutar ketiga basis, sedangkan jejaknya berturut-turut 3, 0, dan 0 pada 1, r, dan r². Latihan: Tuliskan matriks aksi r pada urutan basis tersebut. (Kunci: Matriks siklik yang mengirim basis pertama ke kedua, kedua ke ketiga, dan ketiga ke pertama.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini berlaku untuk induksi dari subgrup identitas ke G berhingga atas ℂ; dimensinya sama dengan |G|.</p>
<h4>Keterkaitan</h4>
<p>Kasus khusus ini menghubungkan induksi dengan representasi reguler; subbab berikutnya membahas komposisi induksi melalui subgrup antara.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.1; James &amp; Liebeck (2001) Bab 21.</p>
</details>
<details>
<summary><h3>E. Transitivitas induksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa menginduksi berturut-turut dari H ke K lalu ke G setara dengan menginduksi langsung dari H ke G.</p>
<h4>Poin bahasan</h4>
<p>Untuk H≤K≤G, pemetaan pada tensor menggabungkan dua tahap induksi; pemeriksaan relasi seimbang dan pemetaan balik membuktikan ekuivalensi modul.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan W modul atas H. Pernyataan transitivitas adalah Ind<sub>K</sub><sup>G</sup>(Ind<sub>H</sub><sup>K</sup>W)≅Ind<sub>H</sub><sup>G</sup>W sebagai modul G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Definisikan pemetaan g⊗(k⊗w)↦gk⊗w. Langkah 2: Periksa bahwa relasi dari K dan H dihormati, sehingga pemetaan terdefinisi pada hasil bagi. Langkah 3: Gunakan pemetaan balik g⊗w↦g⊗(1⊗w); kedua komposisi menjadi identitas pada tensor sederhana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil H={1}, K=C₂, dan G=C₄, dengan W=C; indeksnya [G:K]=2 dan [K:H]=2, sehingga dimensi induksi bertahap 2×2=4, sama dengan [G:H]. Latihan: Jika [G:K]=3 dan [K:H]=2 serta dim W=2, berapa dimensi induksi bertahap? (Kunci: 3×2×2=12.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian menggunakan inklusi subgrup H≤K≤G dan modul yang sesuai; kesamaan indeks saja tidak membuktikan ekuivalensi tanpa pemetaan yang menghormati relasi.</p>
<h4>Keterkaitan</h4>
<p>Transitivitas merangkum komposisi konstruksi induksi dan menjadi penghubung menuju pembatasan representasi serta rumus karakter induksi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.1; James &amp; Liebeck (2001) Bab 21.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Timbal balik Frobenius elementer</h2></summary>
<p><strong>Catatan:</strong> Bijection Hom dibuktikan lewat restriction pada 1⊗W. Definisi Bab: HomG(Ind_H^G W, V)≅HomH(W, Res_H V); F↦(w↦F(1⊗w)). Batas Bab: Arah maps dan H-action harus cocok.</p>
<details>
<summary><h3>A. Pembatasan pemetaan ke koset satuan</h3></summary>
<p><strong>Catatan:</strong> Pembatasan ke unsur 1 ⊗ w menghasilkan pemetaan yang ekuivarian terhadap H.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami mengapa pemetaan G-ekuivarian F: Indᴳₕ W → V membatasi diri menjadi pemetaan H-ekuivarian dari W ke V.</p>
<h4>Poin bahasan</h4>
<p>Gunakan relasi h ⊗ w = 1 ⊗ hw dalam ruang terinduksi; periksa bahwa hasil pembatasan menghormati aksi H.</p>
<h4>Definisi &amp; notasi</h4>
<p>Indᴳₕ W = ℂ[G] ⊗ℂ[H] W, sedangkan Resᴳₕ V menyatakan V dengan aksi yang dibatasi ke H. Klaim timbal balik Frobenius ialah Homᴳ(Indᴳₕ W,V) ≅ Homᴴ(W,Resᴳₕ V).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan f(w) = F(1 ⊗ w). Langkah 2: Untuk h ∈ H, hitung f(hw) = F(1 ⊗ hw) = F(h ⊗ w) = hF(1 ⊗ w). Langkah 3: Simpulkan f(hw) = hf(w), sehingga f H-ekuivarian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika F(1 ⊗ w) = v, maka F(1 ⊗ hw) = hv; nilai pada hw ditentukan oleh nilai pada w dan bukan pilihan bebas. Latihan: Buktikan f H-ekuivarian dari relasi tensor (Kunci: f(hw) = F(h ⊗ w) = hf(w)).</p>
<h4>Batas Cakupan</h4>
<p>Asumsikan G terhingga dan W,V representasi berdimensi hingga atas ℂ. Argumen hanya membuktikan bahwa pembatasan F terdefinisi dan H-ekuivarian; konstruksi arah sebaliknya dibahas pada subbab B.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menjadi bekal bagi konstruksi pemetaan balik, pemeriksaan bahwa kedua pemetaan saling invers, dan penerapan pada karakter.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §7.2; James &amp; Liebeck (2001) Bab 21.</p>
</details>
<details>
<summary><h3>B. Membangun invers timbal balik</h3></summary>
<p><strong>Catatan:</strong> Pemetaan H-ekuivarian f menentukan pemetaan G-ekuivarian pada representasi terinduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun pemetaan F: Indᴳₕ W → V dari pemetaan H-ekuivarian f: W → Resᴳₕ V dan memastikan rumusnya menghormati relasi tensor.</p>
<h4>Poin bahasan</h4>
<p>Rumus ditentukan oleh aksi G pada nilai f(w); ekuivarian terhadap H menjamin rumus tidak bergantung pada wakil tensor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap unsur ruang terinduksi dibangun dari tensor g ⊗ w dengan g ∈ G dan w ∈ W. Relasi pentingnya ialah gh ⊗ w = g ⊗ hw untuk h ∈ H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan F(g ⊗ w) = g f(w). Langkah 2: Periksa F(gh ⊗ w) = ghf(w) = gf(hw) = F(g ⊗ hw), menggunakan H-ekuivarian f. Langkah 3: Untuk a ∈ G, F(ag ⊗ w) = aF(g ⊗ w), jadi F G-ekuivarian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk G = S₃, H = ⟨(12)⟩, dan W representasi tanda, f(w) = v dengan (12)v = −v memberi F(g ⊗ w) = gv; relasi tensor tetap terpenuhi karena f((12)w) = (12)f(w). Latihan: Tunjukkan syarat yang diperlukan agar F(gh ⊗ w) = F(g ⊗ hw) (Kunci: f(hw) = hf(w)).</p>
<h4>Batas Cakupan</h4>
<p>Konstruksi ini berlaku bagi f yang H-ekuivarian. Tanpa syarat tersebut, rumus F(g ⊗ w) dapat memberikan nilai berbeda pada tensor yang sama.</p>
<h4>Keterkaitan</h4>
<p>Konstruksi ini melengkapi pembatasan pada subbab A; subbab C membuktikan kedua cara tersebut saling invers pada seluruh ruang.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §7.2; James &amp; Liebeck (2001) Bab 21.</p>
</details>
<details>
<summary><h3>C. Kedua pemetaan saling invers</h3></summary>
<p><strong>Catatan:</strong> Pemetaan pembatasan dan konstruksi balik merupakan invers, sehingga diperoleh kesetaraan ruang pemetaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kesetaraan Hom dengan memeriksa komposisi pada unsur yang membangun representasi terinduksi, bukan hanya membandingkan dimensi.</p>
<h4>Poin bahasan</h4>
<p>Komposisi pertama diperiksa pada w ∈ W; komposisi kedua diperiksa pada g ⊗ w. Tensor-tensor tersebut merentang ruang terinduksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan pertama mengirim F ke f(w) = F(1 ⊗ w), sedangkan pemetaan kedua mengirim f ke F(g ⊗ w) = gf(w). Kedua pemetaan harus menjadi invers sebagai pemetaan ruang Hom.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Mulai dari f dan bentuk F; lalu F(1 ⊗ w) = f(w), sehingga pembatasan mengembalikan f. Langkah 2: Mulai dari F; konstruksi balik memberi F′(g ⊗ w) = gF(1 ⊗ w) = F(g ⊗ w), karena F G-ekuivarian. Langkah 3: Karena g ⊗ w merentang Indᴳₕ W, F′ = F dan kedua pemetaan saling invers.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika F(1 ⊗ w) = v, maka pemetaan balik menetapkan F′(g ⊗ w) = gv, tepat sama dengan nilai F pada g ⊗ w. Latihan: Mengapa kesamaan pada tensor g ⊗ w cukup? (Kunci: Tensor-tensor itu merentang seluruh ruang terinduksi.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan memakai relasi tensor dan G-ekuivarian, bukan kesamaan dimensi semata. Kesetaraan yang diperoleh ialah Homᴳ(Indᴳₕ W,V) ≅ Homᴴ(W,Resᴳₕ V).</p>
<h4>Keterkaitan</h4>
<p>Kesetaraan ruang Hom ini menjadi dasar rumus karakter pada subbab D dan perhitungan multiplisitas pada induksi S₃ di subbab E.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §7.2; James &amp; Liebeck (2001) Bab 21.</p>
</details>
<details>
<summary><h3>D. Timbal balik karakter</h3></summary>
<p><strong>Catatan:</strong> Kesetaraan ruang Hom mengubah timbal balik Frobenius menjadi persamaan hasil kali dalam karakter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan hubungan antara hasil kali dalam karakter dan dimensi ruang Hom untuk memperoleh rumus timbal balik karakter.</p>
<h4>Poin bahasan</h4>
<p>Hubungkan hasil kali dalam pada G dengan Homᴳ; gunakan kesetaraan Hom untuk menggantinya dengan Homᴴ dan hasil kali dalam pada H.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk karakter χ dan ψ pada grup K, ⟨χ,ψ⟩ₖ menyatakan hasil kali dalam karakter. Untuk representasi kompleks berdimensi hingga, hasil kali ini sama dengan dimensi Hom di antara representasi yang bersangkutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis ⟨χInd W, χV⟩G = dim Homᴳ(Indᴳₕ W,V). Langkah 2: Terapkan kesetaraan Hom untuk memperoleh dim Homᴴ(W,Resᴳₕ V). Langkah 3: Ubah kembali ke hasil kali dalam: ⟨χW, χRes V⟩H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk W dan V trivial, kedua hasil kali dalam bernilai 1 karena pemetaan antarrepresentasi trivial berdimensi satu memiliki ruang Hom berdimensi satu. Latihan: Tuliskan kesamaan umum timbal balik karakter (Kunci: ⟨χInd W,χV⟩G = ⟨χW,χRes V⟩H).</p>
<h4>Batas Cakupan</h4>
<p>Gunakan representasi kompleks berdimensi hingga dari grup terhingga, agar rumus hasil kali dalam karakter dan identifikasinya dengan dimensi Hom berlaku.</p>
<h4>Keterkaitan</h4>
<p>Rumus ini memungkinkan multiplisitas suatu representasi tak tereduksi dihitung lewat pembatasannya; subbab E menerapkannya untuk subgrup berorde dua dalam S₃.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §7.2; James &amp; Liebeck (2001) Bab 21.</p>
</details>
<details>
<summary><h3>E. Contoh induksi dari C₂ ke S₃</h3></summary>
<p><strong>Catatan:</strong> Pembatasan representasi standar S₃ ke subgrup transposisi memberi dekomposisi induksi karakter trivial dan tanda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung representasi terinduksi dari H = ⟨(12)⟩ ke S₃ dengan timbal balik Frobenius dan memeriksa dimensinya.</p>
<h4>Poin bahasan</h4>
<p>Pada representasi standar dua dimensi, transposisi (12) memiliki nilai eigen 1 dan −1. Karena itu pembatasannya ke H memuat representasi trivial dan representasi tanda, masing-masing sekali.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis 1 untuk representasi trivial, ε untuk representasi tanda, dan W untuk representasi standar S₃. Induksi dari H ke S₃ menaikkan dimensi dengan faktor indeks [S₃:H] = 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Resᴳₕ W = 1 ⊕ ε, sebab nilai eigen (12) pada W ialah 1 dan −1. Langkah 2: Timbal balik memberi multiplisitas 1 dan W dalam Indᴳₕ 1 masing-masing satu, sehingga Indᴳₕ 1 = 1 ⊕ W. Langkah 3: Dengan cara sama, Indᴳₕ ε = ε ⊕ W; kedua induksi berdimensi 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Indᴳₕ ε = ε ⊕ W, sehingga dimensinya 1 + 2 = 3, sama dengan [S₃:H] dim ε. Latihan: Tentukan multiplisitas representasi trivial S₃ dalam Indᴳₕ ε (Kunci: ⟨ε,Resᴳₕ 1⟩H = ⟨ε,1⟩H = 0).</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini memakai H berorde dua yang dibangkitkan transposisi dan representasi kompleks biasa S₃. Dekomposisi tersebut tidak boleh langsung diterapkan pada subgrup atau representasi lain tanpa pemeriksaan baru.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini merangkum penerapan kesetaraan Hom dan timbal balik karakter; pembatasan W ke H juga memperlihatkan bagaimana nilai eigen menentukan komponen representasinya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §7.2; James &amp; Liebeck (2001) Bab 21.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Restriksi dan percabangan S₃</h2></summary>
<p><strong>Catatan:</strong> Pembatasan ke subgrup dapat memecah representasi tak tereduksi meskipun ruang vektornya tidak berubah. Definisi Bab: H = C₂ atau C₃ di S₃; restriksi mempertahankan matriks aksi pada unsur H saja. Batas Bab: Aturan percabangan dibahas pada contoh elementer, bukan teori umum grup simetris.</p>
<details>
<summary><h3>A. Restriksi representasi standar ke C₂</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan garis eigen untuk pertukaran S dan menguraikan restriksi representasi standar S₃ ke C₂ sebagai jumlah dua representasi satu dimensi.</p>
<h4>Poin bahasan</h4>
<p>Matriks S memiliki nilai eigen 1 dan −1; kedua garis eigennya menghasilkan representasi trivial dan tanda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subgrup H dalam S₃, restriksi membatasi representasi pada unsur H tanpa mengubah ruang vektor. Pada contoh ini, S bertindak dengan matriks [[−1, 1], [0, 1]] terhadap basis u,v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Selesaikan (S−I)(a,b)=0, yang memberi b=2a dan garis eigen 1, yaitu rentang u+2v. Langkah 2: Selesaikan (S+I)(a,b)=0, yang memberi b=0 dan garis eigen −1, yaitu rentang u. Langkah 3: Simpulkan bahwa restriksi ke ⟨S⟩≅C₂ terurai menjadi 1⊕tanda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: vektor u+2v merupakan vektor eigen 1, sedangkan u merupakan vektor eigen −1; dimensinya 1+1=2. Latihan: tentukan nilai S pada masing-masing garis eigen. (Kunci: 1 pada rentang u+2v dan −1 pada rentang u.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini berlaku untuk representasi standar dua dimensi yang diberikan, bukan sebagai bukti bagi semua restriksi. Kerja dilakukan atas bilangan kompleks, meskipun matriks contoh memiliki entri real.</p>
<h4>Keterkaitan</h4>
<p>Garis eigen pada subbab ini menjadi bekal untuk membandingkan restriksi ke C₃ dan memeriksa dimensi hasil penguraian. Restriksi mempertahankan dimensi ruang, tetapi dapat memecah representasi menjadi beberapa bagian tak tereduksi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.2; James &amp; Liebeck (2001) Bab 20–21.</p>
</details>
<details>
<summary><h3>B. Restriksi representasi standar ke C₃</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan restriksi representasi standar S₃ ke C₃ dengan memakai polinom minimal dan nilai eigen kompleks.</p>
<h4>Poin bahasan</h4>
<p>Polinom X²+X+1 memiliki dua akar berbeda, ζ dan ζ²; keduanya memberikan dua representasi satu dimensi C₃.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil R sebagai matriks unsur pembangkit C₃ pada representasi standar. Relasi R³=I dan jejak R=−1 memberi R²+R+I=0, sehingga setiap nilai eigen R merupakan akar X²+X+1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Faktorkan X²+X+1=(X−ζ)(X−ζ²), dengan ζ³=1 dan ζ≠1. Langkah 2: Karena kedua akar berbeda, R dapat didiagonalkan atas bilangan kompleks dan ruangnya terurai menjadi garis-garis eigen. Langkah 3: Identifikasi garis-garis itu sebagai karakter χ₁ dan χ₂, sehingga Res<sub>C₃</sub>W≅χ₁⊕χ₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ζ+ζ²=−1 dan ζζ²=1, sesuai jumlah serta hasil kali akar polinom X²+X+1; dimensi penguraian ialah 1+1=2. Latihan: sebutkan nilai eigen R pada kedua garis. (Kunci: ζ dan ζ².)</p>
<h4>Batas Cakupan</h4>
<p>Penguraian menjadi dua garis eigen ini menggunakan bilangan kompleks. Atas bilangan real, akar tersebut bukan real, sehingga kedua garis eigen kompleks itu tidak tersedia sebagai garis eigen real.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menunjukkan bahwa restriksi representasi standar dapat terurai berbeda menurut subgrup yang dipilih. Dimensi tetap dua, sebagaimana pada restriksi ke C₂, tetapi jenis karakter satu dimensinya berbeda.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.2; James &amp; Liebeck (2001) Bab 20–21.</p>
</details>
<details>
<summary><h3>C. Restriksi tidak otomatis mempertahankan kesetiaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa restriksi representasi setia pada suatu grup belum tentu setia pada setiap subgrup.</p>
<h4>Poin bahasan</h4>
<p>Inti persoalannya ialah irisan kernel representasi dengan subgrup; representasi tanda S₃ menjadi trivial setelah direstriksi ke A₃.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ dari G dan subgrup H, kernel restriksinya adalah ker(Res<sub>H</sub>ρ)=H∩kerρ. Representasi tanda S₃ memetakan permutasi genap ke 1 dan permutasi ganjil ke −1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan kernel ρ sebagai himpunan unsur yang dipetakan ke identitas. Langkah 2: Iris kernel tersebut dengan H untuk memperoleh kernel restriksi. Langkah 3: Untuk representasi tanda, gunakan kerρ=A₃; ketika H=A₃, kernel restriksi adalah seluruh A₃, maka restriksi trivial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: S₃ memiliki enam unsur, tiga di antaranya genap; representasi tanda bernilai 1 pada ketiga unsur A₃, sehingga restriksinya trivial satu dimensi. Latihan: tentukan ker(Res<sub>A₃</sub>ρ) untuk representasi tanda. (Kunci: A₃.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini hanya menunjukkan kegagalan kesetiaan pada subgrup tertentu. Kernel restriksi harus dihitung melalui irisan, bukan disimpulkan hanya dari kesetiaan representasi asal.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan kernel melengkapi penguraian representasi pada subbab sebelumnya: restriksi mengubah aksi yang diamati, bukan ruang vektornya. Pemeriksaan kernel juga membantu membedakan representasi trivial dari representasi setia.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.2; James &amp; Liebeck (2001) Bab 20–21.</p>
</details>
<details>
<summary><h3>D. Perbandingan induksi permutasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan representasi yang diinduksi dari penstabil titik C₂ dengan aksi permutasi S₃ pada tiga titik.</p>
<h4>Poin bahasan</h4>
<p>Koset S₃/C₂ dapat dikenali sebagai titik-titik yang dipermutasi; modul permutasi berdimensi tiga memuat garis trivial dan bidang standar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil H=C₂ sebagai penstabil satu titik dalam aksi alami S₃. Karena indeks [S₃:H]=6/2=3, terdapat tiga koset kiri, yang dapat dipasangkan secara ekuivarian dengan tiga titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Petakan gH ke g(x₀), dengan x₀ titik yang distabilkan H. Langkah 2: Pemetaan itu terdefinisi baik dan bijektif karena H tepat penstabil x₀. Langkah 3: Perluas pemetaan secara linear untuk mengenali Ind<sub>H</sub><sup>S₃</sup>1 sebagai modul permutasi ℂ³.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: dimensi representasi terinduksi ialah [S₃:C₂]·1=3; dalam ℂ³, vektor (1,1,1) membentuk garis trivial dan bidang koordinat dengan jumlah komponen nol berdimensi dua. Latihan: hitung dimensi induksi representasi trivial dari C₂ ke S₃. (Kunci: 3.)</p>
<h4>Batas Cakupan</h4>
<p>Identifikasi ini memakai aksi alami S₃ pada tiga titik dan subgrup penstabil titik. Rumus dimensi induksi tidak dengan sendirinya menentukan penguraian menjadi representasi tak tereduksi.</p>
<h4>Keterkaitan</h4>
<p>Modul permutasi memberi contoh konkret bagaimana satu aksi dapat memuat bagian trivial dan bagian standar. Dimensi bagian-bagian tersebut dapat diperiksa dengan prinsip percabangan pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.2; James &amp; Liebeck (2001) Bab 20–21.</p>
</details>
<details>
<summary><h3>E. Memeriksa dimensi percabangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa apakah calon penguraian restriksi konsisten melalui dimensi dan multiplisitas karakter.</p>
<h4>Poin bahasan</h4>
<p>Jumlah dimensi komponen harus sama dengan dimensi asal; multiplisitas dihitung memakai hasil kali dalam fungsi karakter pada subgrup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Res<sub>H</sub>V≅⊕<sub>j</sub>m<sub>j</sub>W<sub>j</sub>, maka m<sub>j</sub> ialah multiplisitas representasi tak tereduksi W<sub>j</sub>. Untuk representasi kompleks grup terhingga, m<sub>j</sub>=⟨χ<sub>V</sub>|<sub>H</sub>,χ<sub>Wⱼ</sub>⟩<sub>H</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung hasil kali dalam fungsi karakter restriksi dengan setiap karakter tak tereduksi H. Langkah 2: Pastikan semua multiplisitas bilangan bulat tak negatif. Langkah 3: Periksa identitas dim V=Σ<sub>j</sub>m<sub>j</sub>dim W<sub>j</sub>; kegagalan identitas menolak calon penguraian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: representasi standar S₃ berdimensi dua, dan restriksinya ke C₂ adalah 1⊕tanda; jumlah dimensinya 1·1+1·1=2. Latihan: apakah calon penguraian dengan dua komponen satu dimensi bermultiplisitas 1 dan 2 mungkin? (Kunci: tidak, karena jumlah dimensi 3, bukan 2.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan dimensi merupakan syarat perlu, tetapi tidak menggantikan perhitungan karakter atau pembuktian ekuivalensi. Rumus hasil kali dalam berlaku dalam konteks representasi kompleks grup terhingga.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum restriksi ke C₂ dan C₃ serta contoh modul permutasi: dimensi ruang dipertahankan sementara komponen tak tereduksi dapat berubah. Gunakan hasil kali dalam untuk menentukan multiplisitas dan pemeriksaan dimensi untuk menguji konsistensi.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.2; James &amp; Liebeck (2001) Bab 20–21.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Proyektor isotipik dan idempoten pusat</h2></summary>
<p><strong>Catatan:</strong> Untuk grup berhingga G, representasi berdimensi hingga atas ℂ, dan karakter tak tereduksi χᵢ berdimensi dᵢ, definisikan eᵢ = (dᵢ/|G|)Σ₍g∈G₎χᵢ(g⁻¹)g serta Pᵢ = ρ(eᵢ). Unsur eᵢ adalah idempoten pusat, sedangkan Pᵢ memproyeksikan ke seluruh komponen isotipik bertipe i, bukan ke satu salinan tertentu.</p>

<details>
<summary><h3>A. Koefisien karakter dan kepusatan</h3></summary>
<p><strong>Catatan:</strong> Bagian ini menunjukkan bahwa fungsi kelas pada koefisien eᵢ menjadikan eᵢ tetap oleh konjugasi, sehingga eᵢ berada di pusat aljabar grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa konjugasi tidak mengubah eᵢ dan menyimpulkan bahwa eᵢ komutatif dengan setiap unsur aljabar grup.</p>
<h4>Poin bahasan</h4>
<p>Koefisien karakter sebagai fungsi kelas; pengindeksan ulang jumlah setelah konjugasi; hubungan kepusatan dan aksi skalar pada representasi tak tereduksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar grup ℂ[G] terdiri atas kombinasi linear unsur G. Karakter χᵢ memenuhi χᵢ(hgh⁻¹) = χᵢ(g), sehingga koefisien χᵢ(g⁻¹) pada eᵢ hanya bergantung pada kelas konjugasi g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil h ∈ G dan tulis heᵢh⁻¹ = (dᵢ/|G|)Σ₍g∈G₎χᵢ(g⁻¹)hgh⁻¹. Langkah 2: Ganti indeks dengan x = hgh⁻¹; karena karakter konstan pada kelas konjugasi, χᵢ(g⁻¹) = χᵢ(x⁻¹). Langkah 3: Jumlah hasilnya sama dengan eᵢ, maka heᵢ = eᵢh dan eᵢ berada di pusat ℂ[G].</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk G = S₃ dan karakter trivial χ(g) = 1 berdimensi satu, e = (1/6)Σ₍g∈S₃₎g; konjugasi apa pun hanya mengurutkan ulang enam suku, jadi e tetap. Latihan: Jelaskan mengapa hasil yang sama berlaku bagi eᵢ untuk setiap karakter tak tereduksi. (Kunci: Koefisien χᵢ(g⁻¹) tidak berubah ketika g diganti hgh⁻¹, sehingga penjumlahan terindeks ulang tanpa perubahan.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen ini memakai grup berhingga dan karakter kompleks. Kepusatan tidak dengan sendirinya membuktikan bahwa eᵢ idempoten; sifat itu memerlukan keortogonan karakter atau argumen tambahan.</p>
<h4>Keterkaitan</h4>
<p>Kepusatan memungkinkan lemma Schur diterapkan pada aksi eᵢ di setiap representasi tak tereduksi, yang menjadi langkah awal untuk menentukan skalarnya pada bagian berikutnya.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.6; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>

<details>
<summary><h3>B. Skalar idempoten pusat</h3></summary>
<p><strong>Catatan:</strong> Keortogonan karakter menentukan jejak aksi eᵢ pada representasi tak tereduksi Vⱼ; lemma Schur kemudian mengubah jejak tersebut menjadi skalar aksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa eᵢ bertindak sebagai identitas pada Vᵢ dan sebagai nol pada Vⱼ untuk j berbeda dari i.</p>
<h4>Poin bahasan</h4>
<p>Jejak aksi dihitung melalui hasil kali dalam karakter; lemma Schur menyatakan aksi pusat berupa skalar; pembagian jejak dengan dimensi menentukan skalar tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis χⱼ untuk karakter Vⱼ dan dⱼ = dim Vⱼ. Hasil kali dalam karakter adalah ⟨χᵢ, χⱼ⟩ = (1/|G|)Σ₍g∈G₎ χᵢ(g)χ̄ⱼ(g), bernilai δᵢⱼ bagi karakter tak tereduksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung tr(eᵢ|Vⱼ) = (dᵢ/|G|)Σ₍g∈G₎ χᵢ(g)χ̄ⱼ(g) = dᵢδᵢⱼ. Langkah 2: Karena eᵢ pusat, lemma Schur menyatakan aksinya pada Vⱼ adalah skalar λ kali identitas, sehingga jejaknya λdⱼ. Langkah 3: Samakan kedua jejak; diperoleh λ = 1 jika i = j dan λ = 0 jika i ≠ j.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada S₃, representasi trivial berdimensi satu dan representasi standar berdimensi dua memiliki karakter ortogonal; idempoten trivial e₀ = (1/6)Σg g memiliki jejak 1 pada trivial dan 0 pada standar, jadi aksinya masing-masing 1 dan 0. Latihan: Jika dᵢ = 2 dan ⟨χᵢ, χⱼ⟩ = 0, tentukan jejak serta skalar aksi eᵢ pada Vⱼ. (Kunci: Jejaknya 2 × 0 = 0 dan skalarnya 0.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan skalar memakai representasi tak tereduksi kompleks serta keortogonan karakter. Jejak saja tidak menentukan operator umum tanpa sifat skalar dari lemma Schur.</p>
<h4>Keterkaitan</h4>
<p>Nilai skalar ini menunjukkan bahwa idempoten berbeda saling meniadakan dan jumlahnya bertindak sebagai identitas pada setiap representasi tak tereduksi; bagian C mengangkat kesimpulan itu ke aljabar grup.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.6; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>

<details>
<summary><h3>C. Resolusi identitas oleh proyektor</h3></summary>
<p><strong>Catatan:</strong> Dengan memakai aksi skalar pada semua representasi tak tereduksi, diperoleh relasi perkalian idempoten dan jumlahnya sebagai identitas aljabar grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan eᵢeⱼ = δᵢⱼeᵢ dan Σᵢeᵢ = 1, lalu memperoleh relasi sepadan bagi proyektor Pᵢ pada representasi apa pun.</p>
<h4>Poin bahasan</h4>
<p>Idempoten saling ortogonal; jumlah idempoten pusat adalah identitas; aksi pada modul reguler yang setia membuktikan kesamaan unsur aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Indeks i mencakup seluruh kelas ekuivalensi representasi tak tereduksi kompleks. Representasi reguler kiri ℂ[G] setia: jika unsur aljabar bertindak sebagai operator nol pada seluruh ℂ[G], unsur tersebut sendiri nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pada setiap Vₖ, eᵢeⱼ bertindak sebagai hasil kali skalar δᵢₖδⱼₖ, yang sama dengan aksi δᵢⱼeᵢ. Langkah 2: Pada setiap Vₖ, Σᵢeᵢ bertindak sebagai identitas karena tepat satu suku, yaitu eₖ, bertindak sebagai identitas. Langkah 3: Karena modul reguler memuat semua jenis tak tereduksi dan setia, kesamaan aksi tersebut memberi eᵢeⱼ = δᵢⱼeᵢ dan Σᵢeᵢ = 1 dalam ℂ[G].</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada aksi permutasi S₃ di ℂ³, e₀ = (1/6)Σg g menjadi matriks yang semua entrinya 1/3, berperingkat satu; proyektor sisanya I − e₀ berperingkat dua, dan jumlah keduanya I. Latihan: Hitung e₀² dari fakta bahwa e₀ memproyeksikan ke vektor tetap. (Kunci: e₀² = e₀, sebab proyeksi yang diterapkan dua kali sama dengan sekali.)</p>
<h4>Batas Cakupan</h4>
<p>Pengangkatan kesamaan aksi menjadi kesamaan aljabar menggunakan kesetiaan modul reguler. Pada satu representasi yang tidak setia, kesamaan operator belum tentu membuktikan kesamaan unsur aljabar.</p>
<h4>Keterkaitan</h4>
<p>Resolusi identitas membagi setiap representasi menjadi komponen isotipik. Kasus e₀ adalah proyektor ke vektor tetap, sedangkan ukuran citra proyektor umum dibahas pada bagian E.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.6; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>

<details>
<summary><h3>D. Proyeksi vektor tetap sebagai kasus khusus</h3></summary>
<p><strong>Catatan:</strong> Karakter trivial menghasilkan perataan atas seluruh grup, yaitu proyektor ortogonal ke subruang vektor yang tetap di bawah aksi G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali idempoten pusat trivial dan menerapkannya untuk menghitung komponen tetap suatu vektor.</p>
<h4>Poin bahasan</h4>
<p>Representasi trivial berdimensi satu; perataan grup menghasilkan operator idempoten; citranya tepat subruang Vᴳ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang tetap adalah Vᴳ = {v ∈ V : ρ(g)v = v untuk semua g ∈ G}. Untuk karakter trivial, e₀ = (1/|G|)Σ₍g∈G₎g dan P₀ = ρ(e₀) = (1/|G|)Σ₍g∈G₎ρ(g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Substitusikan data representasi trivial (d₀ = 1 dan χ₀(g) = 1 untuk setiap g ∈ G) ke rumus idempoten pusat eᵢ dari B31-19B–19C untuk memperoleh e₀ = (1/|G|)Σ₍g∈G₎ g. Langkah 2: Gunakan sifat bahwa e₀ bertindak sebagai identitas pada komponen isotipik trivial Vᴳ dan sebagai nol pada seluruh komponen tak tereduksi lain Vⱼ (j ≠ 0), sehingga P₀ = ρ(e₀) menjadi proyektor ke Vᴳ. Langkah 3: Untuk bukti langsung melalui pergeseran indeks g ↦ hg, rujuk B31-05E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk aksi permutasi S₃ pada ℂ³, P₀ = (1/3)J, dengan J matriks 3 × 3 yang seluruh entrinya satu; pada v = (1, 2, 0), diperoleh P₀v = (1, 1, 1), sebab jumlah koordinatnya 3. Latihan: Hitung P₀(2, 2, 2). (Kunci: (2, 2, 2), karena vektor itu tetap oleh setiap permutasi.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus rata-rata berlaku untuk grup berhingga dan representasi kompleks. Rumus matriks J/3 secara khusus memakai aksi permutasi alami S₃ pada tiga koordinat.</p>
<h4>Keterkaitan</h4>
<p>Karena representasi trivial berdimensi satu, peringkat P₀ sama dengan multiplisitas representasi trivial. Untuk jenis tak tereduksi berdimensi lebih besar, peringkat harus dibagi dengan dimensinya guna memperoleh multiplisitas.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.6; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>

<details>
<summary><h3>E. Multiplisitas dan peringkat proyektor</h3></summary>
<p><strong>Catatan:</strong> Peringkat Pᵢ mengukur dimensi seluruh komponen isotipik, bukan banyaknya salinan Vᵢ; hubungan keduanya ditentukan oleh dᵢ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan dekomposisi isotipik untuk memperoleh rumus rank Pᵢ = mᵢdᵢ dan menghitung multiplisitas mᵢ.</p>
<h4>Poin bahasan</h4>
<p>Komponen bertipe i berbentuk Vᵢ dengan multiplisitas mᵢ; proyektor identik pada komponen itu dan nol pada komponen lain; jejak proyektor sama dengan peringkatnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis V ≅ ⊕ᵢ Vᵢ<sup>⊕mᵢ</sup>, dengan dᵢ = dim Vᵢ. Pᵢ = ρ(eᵢ) memiliki citra V[i] ≅ Vᵢ<sup>⊕mᵢ</sup>; multiplisitas adalah bilangan mᵢ, sedangkan peringkat menghitung dimensi citra.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan aksi eᵢ yang identik pada setiap salinan Vᵢ dan nol pada jenis lain. Langkah 2: Hitung dim im Pᵢ = dim V[i] = mᵢ dim Vᵢ = mᵢdᵢ; karena Pᵢ idempoten, tr Pᵢ = rank Pᵢ. Langkah 3: Tentukan multiplisitas dengan mᵢ = rank Pᵢ/dᵢ, bukan dengan menyamakan multiplisitas dan peringkat kecuali dᵢ = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada representasi reguler S₃, representasi standar berdimensi dua muncul dengan multiplisitas dua; proyektor isotipiknya berperingkat 2 × 2 = 4, bukan dua. Latihan: Proyektor isotipik berperingkat enam untuk jenis berdimensi tiga; tentukan multiplisitasnya. (Kunci: mᵢ = 6/3 = 2.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus mengandaikan representasi berdimensi hingga yang terurai menjadi jumlah langsung tak tereduksi, seperti yang berlaku bagi representasi kompleks grup berhingga. Peringkat menghitung seluruh ruang isotipik, bukan satu salinan yang dipilih.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menutup bab dengan membedakan dimensi komponen dari multiplisitasnya. Dalam contoh S₃, proyektor trivial berperingkat satu, sedangkan proyektor standar berperingkat empat; keduanya bersama proyektor jenis tanda membentuk resolusi identitas.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.6; James &amp; Liebeck (2001) Bab 14–15.</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Berkas ringkasan teori representasi grup terhingga</h2></summary>
<p><strong>Catatan:</strong> Ringkasan matriks, tabel karakter, dan teorema inti disusun dalam format analitis bebas perangkat lunak. Definisi Bab: Seluruh berkas ringkasan memakai karakter kompleks biasa dengan kelas dan ukurannya tertulis eksplisit; pengecualian modular menyertakan medannya. Batas Bab: Tidak membahas karakter Lie, teori karakter modular umum, maupun algoritme komputasi.</p>
<details>
<summary><h3>A. Berkas ringkasan presentasi dan karakter</h3></summary>
<p><strong>Catatan:</strong> Bangun representasi dua dimensi standar grup S₃, periksa relasi presentasi, lalu hitung karakter dan hasil kali dalam berbobot sebagai pemeriksaan contoh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun representasi standar R dan S untuk S₃, memeriksa relasinya, serta menghitung nilai karakter pada kelas-kelas konjugasi.</p>
<h4>Poin bahasan</h4>
<p>Bangun R dan S; periksa tiga relasi presentasi; hitung jejak pada wakil kelas dan gunakan hasil kali dalam karakter untuk menguji perhitungan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan representasi kompleks berdimensi hingga dan presentasi r³ = 1, s² = 1, srs = r⁻¹. Wakil kelas S₃ ialah 1, s, r, dengan ukuran kelas berturut-turut 1, 3, 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan basis bidang jumlah koordinat nol dari B31-14B untuk menuliskan matriks aksi standar R = [[0, −1], [1, −1]] dan S = [[−1, 1], [0, 1]]. Langkah 2: Verifikasi langsung R³ = I, S² = I, dan SRS = [[0, 1], [−1, −1]] = R⁻¹. Langkah 3: Hitung jejak pada wakil kelas (I, S, R) serta hasil kali dalam berbobotnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk representasi standar, karakter pada 1, s, r adalah (2, 0, −1); hasil kali dalamnya dengan dirinya sendiri ialah (2² + 3·0² + 2·(−1)²)/6 = 1. Latihan: hitung hasil kali dalam karakter tersebut dengan karakter trivial (1, 1, 1). (Kunci: (2 + 0 − 2)/6 = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil kali dalam dan karakter di sini berlaku untuk representasi kompleks grup terhingga. Perhitungan ini merupakan ilustrasi, bukan bukti umum teorema keortogonalan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan model eksplisit bagi pemisahan garis tetap dan bidang jumlah nol pada subbab B.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.1–§1.2, §2.1; James &amp; Liebeck (2001) Bab 13, Bab 16 (karakter dan tabel S₃).</p>
</details>
<details>
<summary><h3>B. Berkas ringkasan dekomposisi permutasi</h3></summary>
<p><strong>Catatan:</strong> Uraikan representasi permutasi S₃ sebagai jumlah langsung garis tetap dan bidang jumlah koordinat nol, menggunakan proyeksi yang komutatif dengan aksi grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa bahwa proyeksi diagonal idempoten dan komutatif dengan matriks permutasi, lalu mengenali kedua bagian representasi permutasi.</p>
<h4>Poin bahasan</h4>
<p>Pisahkan garis tetap dari bidang jumlah nol; tulis inklusi dan proyeksi sebagai pemetaan ekuivarian; tentukan karakter representasi permutasi melalui penjumlahan karakter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada ℂ³, definisikan P(v) = ((v₁ + v₂ + v₃)/3)(1, 1, 1). Citra P adalah garis tetap, sedangkan inti P adalah bidang W = {v: v₁ + v₂ + v₃ = 0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung P² dan peroleh P² = P. Langkah 2: Tunjukkan setiap permutasi mempertahankan jumlah koordinat sehingga P komutatif dengan semua matriks permutasi. Langkah 3: Gunakan citra dan inti untuk memperoleh ℂ³ ≅ 1 ⊕ W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk v = (1, −1, 0), P(v) = 0, sehingga v berada di W; untuk (1, 1, 1), P(v) = v. Karakter representasi permutasi S₃ pada kelas 1, s, r adalah (3, 1, 0), sama dengan (1, 1, 1) + (2, 0, −1). Latihan: tentukan jejak transposisi pada ℂ³. (Kunci: 1, karena satu koordinat tetap.)</p>
<h4>Batas Cakupan</h4>
<p>Dekomposisi eksplisit ini menyangkut representasi permutasi S₃ atas ℂ. Penerapannya pada grup atau medan lain memerlukan pemeriksaan asumsi tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Hasil subbab A membangun representasi standar yang muncul sebagai bidang W; subbab ini menyiapkan penggunaan karakter pada subbab C.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §2.3–§2.5; James &amp; Liebeck (2001) Bab 14–16 (keortogonalan, representasi reguler, dan jumlah kuadrat dimensi).</p>
</details>
<details>
<summary><h3>C. Berkas ringkasan representasi reguler dan kelengkapan</h3></summary>
<p><strong>Catatan:</strong> Gunakan karakter representasi reguler S₃ untuk menemukan multiplisitas representasi tak tereduksi dan memeriksa kelengkapan daftar melalui jumlah kuadrat dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung multiplisitas dalam representasi reguler dan memeriksa bahwa tiga representasi tak tereduksi S₃ melengkapi daftar yang diperoleh.</p>
<h4>Poin bahasan</h4>
<p>Susun dimensi 1, 1, 2; hitung multiplisitas dari hasil kali dalam karakter; gunakan jumlah kuadrat dimensi dan banyaknya kelas konjugasi sebagai pemeriksaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Karakter representasi reguler S₃ bernilai (6, 0, 0) pada kelas berukuran 1, 3, 2. Karakter tak tereduksi yang digunakan ialah (1, 1, 1), (1, −1, 1), dan (2, 0, −1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung hasil kali dalam setiap karakter tak tereduksi dengan karakter reguler. Langkah 2: Peroleh multiplisitas masing-masing dari nilai hasil kali tersebut. Langkah 3: Verifikasi jumlah dimensi dan jumlah kuadrat dimensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk karakter standar, hasil kali dalam dengan (6, 0, 0) adalah (2·6)/6 = 2; kedua karakter berdimensi satu masing-masing bermultiplisitas satu. Maka representasi reguler memuat dimensi 1, 1, 2 dengan multiplisitas 1, 1, 2, dan jumlah kuadrat dimensinya 1 + 1 + 4 = 6. Latihan: hitung multiplisitas karakter (1, −1, 1). (Kunci: (6·1)/6 = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini berlaku bagi representasi kompleks grup S₃, bukan teori representasi modular. Urutan baris dalam tabel atau keluaran perangkat lunak tidak menentukan label tanpa pemeriksaan karakter.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menghasilkan representasi standar dari aksi permutasi; hasil di sini mendukung peta hubungan dengan konjugasi grup dan hasil kali tensor.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.5, §2.2, §2.6; James &amp; Liebeck (2001) Bab 9, Bab 19 (tensor, Lemma Schur, dan proyektor isotipik).</p>
</details>
<details>
<summary><h3>D. Berkas ringkasan hipotesis teorema Maschke</h3></summary>
<p><strong>Catatan:</strong> Pengujian syarat keterbalikan |G| pada berbagai karakteristik medan menentukan kapan dekomposisi jumlah langsung berlaku bagi S₃.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji keberlakuan hipotesis Teorema Maschke pada S₃ atas 𝔽₂, 𝔽₃, 𝔽₅, dan ℂ serta mengenali kegagalan komplemen invarian pada representasi permutasi 𝔽₃³.</p>
<h4>Poin bahasan</h4>
<p>Periksa keterbagian |S₃| = 6 oleh karakteristik medan; analisis subruang tetap L = span{(1,1,1)} pada 𝔽₃³; tentukan kapan rata-rata grup terdefinisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G = S₃ (|G| = 6 = 2 × 3), syarat Teorema Maschke menuntut char(k) ∤ 6. Pada representasi permutasi V = k³, L = span{(1,1,1)} dan H = {(x₁,x₂,x₃) : x₁+x₂+x₃ = 0} keduanya invarian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung |S₃| = 6 dan uji apakah 6 ≡ 0 (mod p). Langkah 2: Jika p ∈ {2, 3}, |S₃| tidak dapat dibalik sehingga proyektor perataan (1/6)Σρ(g) gagal terdefinisi. Langkah 3: Pada V = 𝔽₃³, periksa bahwa (1,1,1) ∈ H (karena 1+1+1 = 0 mod 3), sehingga L ⊆ H dan L tidak memiliki komplemen invarian di V.</p>
<h4>Contoh &amp; latihan</h4>
<p>Atas 𝔽₃, V = 𝔽₃³ memiliki dua subrepresentasi sejati L = span{(1,1,1)} berdimensi 1 dan H berdimensi 2 dengan L ⊆ H; komplemen invarian bagi H tidak ada karena satu-satunya garis invarian berdimensi 1 di V hanyalah L itu sendiri. Sebaliknya, atas 𝔽₅ berlaku 6 ≡ 1 (mod 5) dan 𝔽₅³ = L ⊕ H. Latihan: Apakah representasi permutasi S₃ pada 𝔽₅³ terurai penuh? (Kunci: Ya, sebab char(𝔽₅) = 5 tidak membagi |S₃| = 6 dan 6⁻¹ = 1 di 𝔽₅.)</p>
<h4>Batas Cakupan</h4>
<p>Ringkasan ini membandingkan syarat Maschke pada S₃ atas medan hingga prima dan ℂ tanpa membangun tabel karakter Brauer modular.</p>
<h4>Keterkaitan</h4>
<p>Menutup perbandingan hipotesis Maschke dengan merujuk contoh dasar C₂ pada B31-06E dan memperluasnya ke S₃ sebelum analisis induksi pada B31-20E.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §1.4; James &amp; Liebeck (2001) Bab 8 (batas Teorema Maschke pada karakteristik modular).</p>
</details>
<details>
<summary><h3>E. Peta hubungan representasi</h3></summary>
<p><strong>Catatan:</strong> Bedakan representasi grup dari representasi aljabar Lie dan petakan hubungan bab ini dengan materi konjugasi grup, modul, dan hasil kali tensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan persamaan aksi grup dan aljabar Lie, serta menjelaskan peran fungsi kelas dan perataan pada grup terhingga.</p>
<h4>Poin bahasan</h4>
<p>Hubungkan karakter dengan kelas konjugasi; bedakan representasi grup dari modul dan aljabar Lie; batasi induksi pada pengenalan yang diperlukan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi grup memenuhi ρ(gh) = ρ(g)ρ(h), sedangkan representasi aljabar Lie memenuhi ρ([x, y]) = [ρ(x), ρ(y)]. Fungsi kelas bernilai sama pada unsur-unsur yang saling berkonjugasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan apakah objek yang dikaji adalah grup atau aljabar Lie. Langkah 2: Gunakan fungsi kelas dan perataan atas grup terhingga untuk mengkaji karakter serta pemisahan representasi. Langkah 3: Rujuk materi aljabar Lie hanya bila diperlukan, tanpa menyamakan kedua hukum representasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S₃, karakter standar (2, 0, −1) konstan pada setiap kelas konjugasi, sehingga merupakan fungsi kelas; rumus ρ(gh) = ρ(g)ρ(h) tetap merupakan hukum aksi grup. Latihan: berapa nilai karakter standar pada kedua transposisi yang saling konjugasi? (Kunci: 0 pada masing-masing.)</p>
<h4>Batas Cakupan</h4>
<p>Bab ini membahas representasi kompleks grup terhingga, bukan teori karakter aljabar Lie atau teori representasi modular. Konstruksi grup kuosien, rincian modul, dan hasil kali tensor dibahas pada materi terkait.</p>
<h4>Keterkaitan</h4>
<p>Gunakan bab ini bersama materi konjugasi grup Buku 13–15 serta modul, aljabar Lie, dan hasil kali tensor Buku 23, 29, dan 30; tidak ada prasyarat baru yang ditetapkan sesudah bab ini.</p>
<p><strong>Sumber:</strong> Jean-Pierre Serre (1977) §3.3, §7.2; James &amp; Liebeck (2001) Bab 20–21 (restriksi, induksi, dan timbal balik Frobenius).</p>
</details>
</details>
