<h1>Aljabar Multilinear dan Tensor: Ruang Dual, Produk Luar, dan Ruang Tensor</h1>
<h2>Daftar Bab Buku 29</h2>

<details>
<summary><h2>Bab 1: Multilinear bukan linear bersama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk multilinear, ruang dual, produk luar, dan ruang tensor. Aljabar linear dasar dibahas di Buku 09–11; kalkulus tensor atas ruang dan koordinat termasuk cabang Kalkulus, sedangkan penerapan pada medan fisika termasuk bidang Fisika. Periksa setiap slot sebelum membangun ruang universal. Misalkan k medan dan V, W, U ruang berdimensi hingga atas k. Peta b:V×W→U disebut bilinear jika linear pada setiap slot secara terpisah. Bab ini tidak membangun ulang aljabar linear dasar.</p>

<details>
<summary><h3>A. Dua slot terpisah</h3></summary>
<p><strong>Catatan:</strong> B29-01A membahas uji bilinearitas pada ruang berdimensi hingga atas medan k. Contoh penyangkal menggunakan fungsi bernilai skalar yang dinyatakan secara eksplisit.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menguji bilinearitas melalui residual pada setiap slot dan membedakannya dari uji linearitas gabungan.</p>

<h4>Poin bahasan</h4>
<p>• Memeriksa linearitas b(v, −) dan b(−, w). • Mengeluarkan skalar dari satu slot. • Memastikan b(0, w)=0.</p>

<h4>Definisi &amp; notasi</h4>
<p>Peta bilinear b:V×W→U adalah fungsi yang linear terhadap setiap masukan ketika masukan lainnya ditahan tetap. Tuliskan bᵥ(w)=b(v,w) dan bʷ(v)=b(v,w).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan v dan hitung residual b(v,αw+βw′)−αb(v,w)−βb(v,w′). Langkah 2: Tetapkan w dan hitung residual b(αv+βv′,w)−αb(v,w)−βb(v′,w). Langkah 3: Pastikan kedua residual nol untuk semua masukan dan skalar. Untuk b(x,y)=x₁y₂+2x₂y₁, diperoleh b((2,4),(3,4))=2·4+2·4·3=32.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℚ², tetapkan b(x,y)=x₁y₂+2x₂y₁. Maka b((1,2),(3,4))=4+12=16 dan b((2,4),(3,4))=8+24=32. Latihan: Hitung b((1,2),(0,1)), lalu periksa aditivitas slot kedua untuk (3,4)+(0,1). (Kunci: b((1,2),(0,1))=1; b((1,2),(3,5))=17=16+1.)</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan memakai V=W=ℚ². Linearitas tiap slot menggunakan skalar dari medan yang sama.</p>

<h4>Keterkaitan</h4>
<p>Alat: Tidak ada; Pemakai: B29-01B, B29-01C, B29-01D, B29-01E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Bilinear Maps dan Multilinear Maps).</p>
</details>

<details>
<summary><h3>B. Peta universal bukan linear gabungan</h3></summary>
<p><strong>Catatan:</strong> B29-01B membedakan linearitas pada setiap slot dari linearitas pada ruang hasil kali. Contoh memakai peta bilinear bernilai rasional.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan linearitas gabungan dari linearitas terpisah dan mengenali peran suku silang.</p>

<h4>Poin bahasan</h4>
<p>• Mengembangkan b(v+v′,w+w′). • Menghitung empat suku hasil ekspansi. • Memeriksa suku silang sebelum menyimpulkan linearitas gabungan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Linearitas gabungan pada V×W memakai penjumlahan komponen: f((v,w)+(v′,w′))=f(v,w)+f(v′,w′). Bilinearitas hanya menuntut linearitas pada setiap slot secara terpisah. Notasi v,v′∈V dan w,w′∈W.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan bilinearitas untuk memperoleh b(v+v′,w+w′)=b(v,w)+b(v,w′)+b(v′,w)+b(v′,w′). Langkah 2: Bandingkan hasil itu dengan b(v,w)+b(v′,w′); selisihnya adalah b(v,w′)+b(v′,w). Langkah 3: Untuk b(x,y)=xy pada ℚ×ℚ, ambil (x,y)=(1,0) dan (x′,y′)=(0,1). Nilai pada jumlahnya 1, sedangkan jumlah nilai masing-masing 0, sehingga linearitas gabungan gagal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Peta b:ℚ×ℚ→ℚ dengan b(x,y)=xy bilinear, tetapi tidak linear gabungan: b((1,0)+(0,1))=b(1,1)=1, sedangkan b(1,0)+b(0,1)=0. Latihan: Ulangi uji untuk (2,0) dan (0,3), lalu hitung selisihnya. (Kunci: b(2,3)=6, sedangkan b(2,0)+b(0,3)=0; selisihnya 6.)</p>

<h4>Batas Cakupan</h4>
<p>Ruang hasil kali memakai operasi komponen. Peta b(x,y)=xy dihitung atas ℚ dan bukan sebagai fungsi satu variabel.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-01A; Pemakai: B29-01E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Bilinear Maps dan Multilinear Maps).</p>
</details>

<details>
<summary><h3>C. Tiga slot</h3></summary>
<p><strong>Catatan:</strong> B29-01C membahas peta trilinear pada ruang berdimensi hingga atas medan k. Nilai peta ditentukan oleh nilai pada setiap rangkap tiga vektor basis.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan nilai peta trilinear dari nilai basis dan memeriksa linearitas pada ketiga slot secara terpisah.</p>

<h4>Poin bahasan</h4>
<p>• Mengembangkan t(v₁+v₂,w,u). • Menahan dua slot lain tetap. • Mengulangi ekspansi pada semua slot.</p>

<h4>Definisi &amp; notasi</h4>
<p>Peta trilinear adalah fungsi tiga masukan yang linear pada setiap slot ketika dua slot lainnya ditahan tetap. Jika eᵢ, fⱼ, gₗ adalah basis, nilai t(eᵢ,fⱼ,gₗ) menentukan seluruh nilai peta melalui ekspansi basis. Notasi t:V×W×U→k.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis v=∑ᵢaᵢeᵢ, w=∑ⱼbⱼfⱼ, dan u=∑ₗcₗgₗ. Langkah 2: Kembangkan satu slot pada satu waktu, misalnya t(v,w,u)=∑ᵢaᵢt(eᵢ,w,u). Langkah 3: Ulangi pada dua slot lain untuk memperoleh t(v,w,u)=∑ᵢⱼₗaᵢbⱼcₗt(eᵢ,fⱼ,gₗ); koefisien setiap slot berpangkat satu, sehingga peta linear pada tiap slot.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℚ²×ℚ²×ℚ², tetapkan t(x,y,z)=x₁y₂z₁. Maka t((2,1),(0,3),(5,4))=2·3·5=30. Latihan: Ganti z dengan (1,0)+(4,4) dan hitung kedua suku hasil pengembangan. (Kunci: t((2,1),(0,3),(1,0))=6 dan t((2,1),(0,3),(4,4))=24; jumlahnya 30.)</p>

<h4>Batas Cakupan</h4>
<p>Ketiga ruang pada contoh adalah ℚ². Trilinearitas tidak berarti linearitas sebagai fungsi pada ℚ⁶.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-01A; Pemakai: B29-12A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Bilinear Maps dan Multilinear Maps).</p>
</details>

<details>
<summary><h3>D. Nilai pada basis</h3></summary>
<p><strong>Catatan:</strong> B29-01D membahas rekonstruksi bentuk bilinear pada ruang berdimensi hingga dari nilai-nilainya pada pasangan basis.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu merekonstruksi bentuk bilinear secara unik dari tabel nilainya pada pasangan basis.</p>

<h4>Poin bahasan</h4>
<p>• Menulis argumen dalam basis. • Mengalikan koefisien dari kedua argumen. • Menggunakan nilai basis untuk menentukan peta.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk basis eᵢ dan fⱼ, tetapkan Bᵢⱼ=b(eᵢ,fⱼ). Jika x=∑ᵢxᵢeᵢ dan y=∑ⱼyⱼfⱼ, maka b(x,y)=∑ᵢⱼxᵢBᵢⱼyⱼ. Matriks B memuat nilai b pada pasangan basis.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan Bᵢⱼ=b(eᵢ,fⱼ) menurut basis yang dipilih. Langkah 2: Kembangkan kedua argumen untuk memperoleh b(x,y)=∑ᵢⱼxᵢBᵢⱼyⱼ=xᵀBy. Langkah 3: Periksa rumus pada x=eᵢ dan y=fⱼ; hasilnya Bᵢⱼ, sehingga tabel menentukan peta secara unik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada basis standar ℚ², ambil B=[[1,2],[0,3]], x=(2,1), dan y=(1,4). Maka By=(9,12) dan xᵀBy=2·9+12=30. Latihan: Hitung b((0,1),(5,2)); lalu ubah B₂₂ menjadi 0 dan tentukan perubahan nilainya. (Kunci: Nilai awal 6; nilai setelah perubahan 0; perubahan −6.)</p>

<h4>Batas Cakupan</h4>
<p>Basis untuk domain kiri dan kanan harus disebutkan sebelum matriks B ditafsirkan. Vektor x dan y ditulis sebagai vektor kolom.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-01A; Pemakai: B29-01E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Bilinear Maps dan Multilinear Maps).</p>
</details>

<details>
<summary><h3>E. Sertifikat kegagalan multilinear</h3></summary>
<p><strong>Catatan:</strong> B29-01E menggunakan satu residual tak nol sebagai sertifikat kegagalan linearitas pada suatu slot. Contoh dihitung di atas medan ℚ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyajikan sertifikat numerik yang sah untuk membantah klaim multilinearitas.</p>

<h4>Poin bahasan</h4>
<p>• Mencari slot yang tidak linear. • Memilih masukan yang melanggar aditivitas atau kehomogenan. • Menyatakan medan yang digunakan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sertifikat kegagalan bilinearitas adalah pilihan masukan dan skalar yang menghasilkan residual tak nol pada salah satu slot. Untuk slot pertama, residual aditivitasnya r(x,x′;y)=b(x+x′,y)−b(x,y)−b(x′,y).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pada ℚ, tetapkan b(x,y)=x²y dan y=1. Langkah 2: Uji aditivitas dengan x=x′=1; diperoleh b(2,1)=4, sedangkan b(1,1)+b(1,1)=2. Langkah 3: Hitung residual 4−2=2≠0; karena slot pertama tidak aditif, b bukan peta bilinear.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk c(x,y)=x²y di ℚ, residual aditivitas pada (1,2;3) adalah c(3,3)−c(1,3)−c(2,3)=27−3−12=12, sehingga c tidak bilinear. Latihan: Hitung residual kehomogenan c(2x,y)−2c(x,y) pada x=y=1. (Kunci: 4−2=2; residual tak nol membuktikan kegagalan linearitas.)</p>

<h4>Batas Cakupan</h4>
<p>Contoh memakai medan ℚ. Di medan berkarakteristik 2, saksi berdasarkan x² dapat berperilaku berbeda dan harus diperiksa ulang.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-01A, B29-01B, B29-01D; Pemakai: B29-02A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Bilinear Maps dan Multilinear Maps).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Dual untuk evaluasi</h2></summary>
<p><strong>Catatan:</strong> Dual digunakan sebagai alat koefisien tensor, bukan sebagai pengulangan pembahasan dual. Definisi bab: V* = Homₖ(V, k); untuk basis e₁, …, eₙ, basis dual ε₁, …, εₙ memenuhi εᵢ(eⱼ) = δᵢⱼ. Identifikasi V dengan V** berlaku jika V berdimensi hingga.</p>

<details>
<summary><h3>A. Mengekstrak koordinat</h3></summary>
<p><strong>Catatan:</strong> B29-02A tidak boleh digeneralisasi tanpa bukti tambahan: basis dual dan kesimpulan berdimensi dibahas untuk V berdimensi hingga atas medan k. Contoh koordinat menggunakan ℚ dan basis standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengekstrak dan merekonstruksi koordinat vektor melalui basis dual serta membuktikan keunikan koefisiennya.</p>
<h4>Poin bahasan</h4>
<p>• Menerapkan εᵢ pada jumlah berbasis; • memakai delta Kronecker; • memperoleh koefisien tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fungsional koordinat terhadap suatu basis adalah peta linear yang mengembalikan koefisien satu anggota basis dalam ekspansi unik setiap vektor. Notasi: εᵢ(eⱼ) = δᵢⱼ dan εᵢ(∑ⱼ aⱼeⱼ) = aᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan v = ∑ⱼ aⱼeⱼ. Langkah 2: Dengan linearitas, εᵢ(v) = ∑ⱼ aⱼεᵢ(eⱼ) = ∑ⱼ aⱼδᵢⱼ = aᵢ. Langkah 3: Rekonstruksi v sebagai ∑ᵢ εᵢ(v)eᵢ; jika semua evaluasi nol, semua koefisien nol dan v = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℚ³ dengan basis standar, v = 5e₁ − 7e₂ + 2e₃. Maka ε₂(v) = −7 dan 2ε₁(v) + ε₃(v) = 2·5 + 2 = 12. Latihan: Jika ε₁(w) = −2, ε₂(w) = 4, dan ε₃(w) = 1, tentukan koordinat w serta hitung (ε₁ − 3ε₃)(w). (Kunci: w = −2e₁ + 4e₂ + e₃; nilainya −5.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai V = ℚ³. Secara umum, tetapkan basis e₁, …, eₙ pada ruang berdimensi hingga atas medan k sebelum mendefinisikan εᵢ.</p>
<h4>Keterkaitan</h4>
<p>Alat: Tidak ada; Pemakai: B29-02B, B29-02C, B29-02D, B29-03E, B29-05A, B29-05B, B29-05E, B29-08A, B29-09A, B29-16A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3 Dual Vector Spaces); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Linear Functionals, Dual Bases, Reflexivity, Annihilators, Operator Adjoints).</p>
</details>

<details>
<summary><h3>B. Evaluasi dua arah</h3></summary>
<p><strong>Catatan:</strong> B29-02B membahas evaluasi untuk ruang vektor V atas medan k. Contoh koordinat menggunakan ℚ dan basis standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan linearitas pasangan evaluasi pada kedua slot serta membedakan tipe vektor, kovektor, dan nilai skalar.</p>
<h4>Poin bahasan</h4>
<p>• Membentuk ev: V* × V → k; • memeriksa linearitas pada kedua slot; • membedakan domain dan kodomain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan evaluasi adalah peta bilinear yang menerapkan fungsional linear kepada vektor. Notasi: ev(φ, v) = φ(v), dengan φ ∈ V* dan v ∈ V.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk φ, ψ ∈ V* dan a, b ∈ k, hitung ev(aφ + bψ, v) = aφ(v) + bψ(v). Langkah 2: Untuk v, w ∈ V, hitung ev(φ, av + bw) = aφ(v) + bφ(w). Langkah 3: Kedua kesamaan menunjukkan bahwa evaluasi linear pada masing-masing slot, sehingga ev bilinear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℚ², φ = 2ε₁ − ε₂ dan v = 3e₁ + 5e₂. Maka ev(φ, v) = 2·3 − 5 = 1 dan ev(3φ, v) = 3. Latihan: Ambil ψ = ε₁ + ε₂ dan w = e₁ − e₂. Hitung ev(φ + ψ, v + w) serta ev(φ, v) + ev(φ, w) + ev(ψ, v) + ev(ψ, w). (Kunci: Kedua nilai 12.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai V = ℚ². Secara umum, V adalah ruang vektor atas medan k dan V* = Homₖ(V, k); tidak diperlukan hasil kali dalam.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-02A; Pemakai: B29-02C, B29-02D, B29-02E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3 Dual Vector Spaces); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Linear Functionals, Dual Bases, Reflexivity, Annihilators, Operator Adjoints).</p>
</details>

<details>
<summary><h3>C. Dual ganda kanonik</h3></summary>
<p><strong>Catatan:</strong> B29-02C membahas injektivitas peta evaluasi tanpa syarat dimensi. Kesimpulan bijektif memerlukan V berdimensi hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa peta evaluasi menuju dual ganda injektif dan menjelaskan peran dimensi hingga dalam kesimpulan bijektif.</p>
<h4>Poin bahasan</h4>
<p>• Mengirim vektor ke evaluasi pada vektor itu; • membuktikan injektivitas dengan basis dual; • menggunakan dimensi untuk membuktikan surjektivitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta kanonik menuju dual ganda mengirim vektor menjadi fungsional pada ruang dual. Notasi: J: V → V**, dengan J(v)(φ) = φ(v).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk a, b ∈ k, periksa J(av + bw)(φ) = aφ(v) + bφ(w); jadi J linear. Langkah 2: Jika J(v) = 0, evaluasi pada setiap εᵢ memberi εᵢ(v) = 0; seluruh koordinat v nol, sehingga J injektif. Langkah 3: Jika dim V = n &lt; ∞, maka dim V** = n; dari teorema peringkat-nullitas, peringkat J = n dan J surjektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk V = ℚ² dan v = 2e₁ − e₂, J(v)(3ε₁ + 4ε₂) = 3·2 + 4·(−1) = 2. Latihan: Hitung J(e₁ + 3e₂)(ε₁ − ε₂), lalu tentukan ker J untuk V = ℚ². (Kunci: −2; ker J = {0}.)</p>
<h4>Batas Cakupan</h4>
<p>Injektivitas berlaku untuk ruang vektor berdimensi sembarang. Kesimpulan J bijektif di bab ini hanya untuk V berdimensi hingga atas medan k; contoh memakai ℚ².</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-02A, B29-02B; Pemakai: Tidak ada; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3 Dual Vector Spaces); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Linear Functionals, Dual Bases, Reflexivity, Annihilators, Operator Adjoints).</p>
</details>

<details>
<summary><h3>D. Transposisi sebagai prapenyusunan</h3></summary>
<p><strong>Catatan:</strong> B29-02D membahas dualisasi peta linear dan pembalikan urutan komposisi. Penyajian matriks menggunakan ruang berdimensi hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung peta dual dari matriks dan membuktikan bahwa dualisasi membalik urutan komposisi.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan f*(ψ) = ψ ∘ f; • membalik urutan komposisi; • menggunakan basis dual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta dual suatu transformasi linear diperoleh dengan menyusun kovektor kodomain dengan transformasi itu. Jika f: V → W, maka f*: W* → V* dan f*(ψ) = ψ ∘ f.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung f*(ψ)(v) = ψ(f(v)). Langkah 2: Jika matriks f terhadap basis yang dipilih adalah A, maka matriks f* terhadap basis dual adalah Aᵀ. Langkah 3: Untuk g: W → U, periksa (g ∘ f)*(χ)(v) = χ(g(f(v))) = f*(g*(χ))(v); jadi (g ∘ f)* = f* ∘ g*.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika f: ℚ² → ℚ² bermatriks A = [[1, 2], [0, 3]], maka f*(ε₁) = ε₁ + 2ε₂ dan f*(ε₂) = 3ε₂. Latihan: Hitung f*(2ε₁ − ε₂) dan nilainya pada v = e₁ + e₂; verifikasi dengan evaluasi sesudah f. (Kunci: 2ε₁ + ε₂; nilainya 3, sama dengan (2ε₁ − ε₂)(f(v)) = 3.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai ruang ℚ² dan koordinat kolom. Rumus matriks disajikan untuk ruang berdimensi hingga dengan basis dan basis dual terkait.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-02A, B29-02B; Pemakai: B29-16E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3 Dual Vector Spaces); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Linear Functionals, Dual Bases, Reflexivity, Annihilators, Operator Adjoints).</p>
</details>

<details>
<summary><h3>E. Pasangan evaluasi dan hasil kali dalam</h3></summary>
<p><strong>Catatan:</strong> B29-02E membedakan dual linear dari identifikasi melalui bentuk Hermitian. Identifikasi melalui bentuk Hermitian memerlukan pilihan bentuk tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan dual linear kompleks dari identifikasi melalui bentuk Hermitian serta menjelaskan ketergantungan identifikasi itu pada data tambahan.</p>
<h4>Poin bahasan</h4>
<p>• Membedakan V* dari V; • memahami bahwa tanpa bentuk tambahan tidak ada identifikasi pilihan bebas; • membedakan dual linear kompleks dari aturan konjugat-linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk Hermitian kompleks h bersifat konjugat-linear pada slot pertama, linear pada slot kedua, dan memenuhi h(w, v) = konj(h(v, w)). Fungsional φ ∈ V* memenuhi φ(av) = aφ(v), sedangkan h(av, w) = konj(a)h(v, w).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pada V = ℂ dengan h(v, w) = konj(v)w, hitung h(iv, w) = −i h(v, w). Langkah 2: Untuk φ(z) = z, hitung φ(iv) = iφ(v); kedua aturan linearitas berbeda. Langkah 3: Tetapkan R(v)(w) = h(v, w); maka R(av) = konj(a)R(v), sehingga R konjugat-linear dan bergantung pada pilihan h, tidak seperti peta linear kanonik J: V → V**.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk h(v, w) = konj(v)w pada ℂ, h(i, 1) = −i, sedangkan φ(i) = i untuk φ(z) = z. Latihan: Jika h₂(v, w) = 2konj(v)w, tentukan R(1)(w). (Kunci: R(1)(w) = 2w.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan memakai V = ℂ dan bentuk Hermitian positif definit dengan konvensi konjugat-linear pada slot pertama. Identifikasi R memerlukan bentuk h yang dipilih.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-02B; Pemakai: Tidak ada; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3 Dual Vector Spaces); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Linear Functionals, Dual Bases, Reflexivity, Annihilators, Operator Adjoints).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Konstruksi tensor melalui hasil bagi</h2></summary>
  <p><strong>Catatan:</strong> Relasi bilinear diberlakukan melalui hasil bagi. Untuk ruang vektor V dan W atas medan k, misalkan F ruang vektor bebas dengan basis formal [v, w] untuk setiap (v, w) ∈ V × W. Misalkan N subruang yang dibangkitkan oleh relasi aditivitas dan penyeimbangan skalar, lalu definisikan V ⊗ W = F/N. Ruang bebas F dapat berdimensi tak hingga meskipun V ⊗ W berdimensi hingga. Bab ini berfokus pada k sebagai medan dan koordinat berdimensi hingga. Konstruksi umum untuk modul dibahas di B26-04B/C; basis tensor dibahas di B29-05A–C.</p>

  <details>
  <summary><h3>A. Generator formal</h3></summary>
  <p><strong>Catatan:</strong> B29-03A membahas ruang vektor bebas atas pasangan V × W. Setiap pasangan menentukan satu vektor basis formal, dan belum ada relasi bilinear, relasi modul, atau topologi yang diberlakukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kombinasi simbol bebas dari relasi bilinear yang baru diberlakukan setelah mengambil hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• Menetapkan simbol [v, w] sebagai vektor basis formal; • Membedakan simbol formal dari pasangan (v, w); • Menentukan dukungan hingga suatu vektor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang vektor bebas F atas pasangan V × W memiliki satu vektor basis formal [v, w] untuk setiap pasangan. Setiap unsur F merupakan kombinasi linear berhingga dari vektor basis tersebut. Dukungan suatu unsur adalah himpunan pasangan yang koefisiennya tidak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Tulis unsur F sebagai jumlah berhingga ∑ᵢ cᵢ[vᵢ, wᵢ]. Langkah 2: Gabungkan koefisien hanya untuk simbol basis yang sama. Langkah 3: Catat pasangan dengan koefisien tidak nol sebagai dukungan; relasi tensor belum berlaku di F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pasangan basis yang berbeda, x = 2[e₁, f₁] − [e₂, f₂] memiliki dukungan {(e₁, f₁), (e₂, f₂)}. Koefisiennya masing-masing 2 dan −1; jumlah koefisiennya 1, tetapi jumlah ini tidak menyatakan relasi di F. Latihan: Tentukan dukungan dan koefisien y = 3[e₁, f₂] + [e₂, f₁]. (Kunci: {(e₁, f₂), (e₂, f₁)}; koefisiennya 3 dan 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan k = ℚ dan vektor basis yang disebutkan. Ruang masukan berdimensi hingga, tetapi F dapat berdimensi tak hingga. Pembahasan tidak mencakup modul atau ruang dengan topologi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Ruang vektor bebas atas V × W; Pemakai: B29-03B, B29-03C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); The Stacks Project, Algebra, §10.12, Lemma 10.12.2 (tag 00CX).</p>

</details>
  <details>
  <summary><h3>B. Relasi penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> B29-03B memberlakukan relasi aditivitas pada masing-masing slot dengan memasukkannya ke dalam subruang N. Semua kesimpulan berlaku pada ruang vektor atas medan k dan hasil bagi yang dibangun oleh relasi dalam bab ini.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan aditivitas kedua slot dari relasi yang dibuat nol oleh peta hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• Memasukkan [v + v′, w] − [v, w] − [v′, w] ke N; • Melakukan hal yang sama pada slot kedua; • Menyimpulkan aditivitas peta kanonik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk v, v′ ∈ V dan w ∈ W, relasi aditivitas slot pertama ialah [v + v′, w] − [v, w] − [v′, w]. Untuk v ∈ V dan w, w′ ∈ W, relasi slot kedua ialah [v, w + w′] − [v, w] − [v, w′]. Keduanya termasuk N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Misalkan q: F → F/N peta hasil bagi; untuk setiap r ∈ N berlaku q(r) = 0. Langkah 2: Terapkan q pada relasi slot pertama untuk memperoleh q([v + v′, w]) = q([v, w]) + q([v′, w]). Langkah 3: Terapkan q pada relasi slot kedua untuk memperoleh q([v, w + w′]) = q([v, w]) + q([v, w′]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: q([e₁ + e₂, f₁]) = e₁ ⊗ f₁ + e₂ ⊗ f₁. Koefisien e₂ ⊗ f₁ adalah 1. Latihan: Nyatakan q([e₁ − e₂, f₁]) dalam basis tensor. (Kunci: e₁ ⊗ f₁ − e₂ ⊗ f₁; koefisiennya 1 dan −1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menetapkan relasi aditivitas pada kedua slot. Penyeimbangan skalar dibahas di B29-03C; generalisasi ke struktur lain memerlukan bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-03A; Pemakai: B29-03D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); The Stacks Project, Algebra, §10.12, Lemma 10.12.2 (tag 00CX).</p>

</details>
  <details>
  <summary><h3>C. Penyeimbangan skalar</h3></summary>
  <p><strong>Catatan:</strong> B29-03C memberlakukan relasi skalar pada kedua slot. Relasi ini diperlukan agar perkalian skalar pada satu slot dapat dipindahkan ke slot lainnya dalam hasil bagi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pemindahan skalar antarslot tanpa menganggap bahwa simbol bebas telah memenuhi relasi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>• Memasukkan [av, w] − a[v, w] dan [v, aw] − a[v, w] ke N; • Menurunkan av ⊗ w = v ⊗ aw; • Membedakan skalar dari tensor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ∈ k, v ∈ V, dan w ∈ W, relasi penyeimbangan skalar menyatakan bahwa [av, w] − a[v, w] dan [v, aw] − a[v, w] termasuk N. Karena itu, kelas kedua simbol tersebut sama dengan a kali kelas [v, w].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Terapkan q pada [av, w] − a[v, w] untuk memperoleh q([av, w]) = a q([v, w]). Langkah 2: Terapkan q pada [v, aw] − a[v, w] untuk memperoleh q([v, aw]) = a q([v, w]). Langkah 3: Samakan kedua hasil itu sehingga av ⊗ w = v ⊗ aw.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: q([2e₁, 3f₁]) = 6(e₁ ⊗ f₁), sebab skalar 2 pada slot pertama dan skalar 3 pada slot kedua menghasilkan faktor 2 · 3 = 6. Latihan: Hitung q([−2e₂, 4f₁]) dengan memindahkan skalar antarslot. (Kunci: −8(e₂ ⊗ f₁).)</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyeimbangan skalar untuk ruang vektor atas medan yang sama. Pembahasan tidak menyatakan hasil bagi modul atas gelanggang umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-03A; Pemakai: B29-03D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); The Stacks Project, Algebra, §10.12, Lemma 10.12.2 (tag 00CX).</p>

</details>
  <details>
  <summary><h3>D. Peta hasil bagi bilinear</h3></summary>
  <p><strong>Catatan:</strong> B29-03D memakai hasil bagi F/N, dengan N dibangkitkan oleh relasi aditivitas dan penyeimbangan skalar dari B29-03B dan B29-03C. Peta kanonik mengirim pasangan vektor ke kelas simbol formalnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sifat bilinear peta kanonik dan membuktikan bahwa tensor murni merentang ruang hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• Mendefinisikan τ(v, w) = [v, w] + N; • Memeriksa relasi pembangun N; • Menunjukkan bahwa citra τ merentang F/N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kanonik τ: V × W → F/N didefinisikan oleh τ(v, w) = q([v, w]). Karena relasi aditivitas dan penyeimbangan skalar menjadi nol di F/N, τ bilinear. Notasi v ⊗ w menyatakan τ(v, w), dan F/N ditulis V ⊗ W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Terapkan q pada relasi aditivitas dan penyeimbangan skalar; setiap hasilnya nol karena relasi tersebut berada di N. Langkah 2: Gunakan hasil itu untuk memeriksa aditivitas dan kesesuaian skalar pada kedua slot τ. Langkah 3: Karena q surjektif dan kelas simbol [v, w] merentang F/N, simpulkan bahwa tensor murni v ⊗ w merentang V ⊗ W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r = [e₁ + e₂, f₁] − [e₁, f₁] − [e₂, f₁], berlaku q(r) = (e₁ ⊗ f₁ + e₂ ⊗ f₁) − e₁ ⊗ f₁ − e₂ ⊗ f₁ = 0. Latihan: Hitung q(s) untuk s = [2e₁, f₂] − 2[e₁, f₂]. (Kunci: 2(e₁ ⊗ f₂) − 2(e₁ ⊗ f₂) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan sifat bilinear peta kanonik dan perentangan oleh tensor murni. Sifat universal dan generalisasi ke modul dibahas di bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B26-04B, B26-04C, B29-03B, B29-03C; Pemakai: B29-03E, B29-04A, B29-04B, B29-05A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); The Stacks Project, Algebra, §10.12, Lemma 10.12.2 (tag 00CX).</p>

</details>
  <details>
  <summary><h3>E. Kelas nol dan simbol nol</h3></summary>
  <p><strong>Catatan:</strong> B29-03E membedakan vektor nol dalam F dari kelas nol dalam F/N. Kelas q(x) bernilai nol tepat ketika x ∈ N; hal itu tidak berarti x merupakan vektor nol di F.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nol di ruang bebas dan nol di hasil bagi, serta memakai fungsional bilinear untuk membuktikan bahwa suatu kelas tidak nol.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengenali bahwa kelas nol berasal dari unsur N; • Tidak membatalkan tensor tanpa alasan; • Menggunakan fungsional bilinear sebagai saksi ketidaknol-an.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas q(x) nol jika dan hanya jika x ∈ N. Jika β: V × W → k bilinear, terdapat fungsional linear pada V ⊗ W yang mengirim v ⊗ w ke β(v, w). Fungsional ini membantu mendeteksi kelas tensor yang tidak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pilih fungsional linear ε pada V dan η pada W, lalu bentuk peta bilinear β(v, w) = ε(v)η(w). Langkah 2: Gunakan sifat bilinear β untuk memperoleh fungsional pada V ⊗ W dengan nilai ε(v)η(w) pada v ⊗ w. Langkah 3: Jika nilai fungsional pada suatu tensor tidak nol, simpulkan bahwa tensor tersebut tidak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsional dual ε₁(e₁) = 1 dan η₁(f₁) = 1, fungsional hasilnya memberi nilai 1 pada e₁ ⊗ f₁. Maka e₁ ⊗ f₁ tidak nol. Latihan: Apakah fungsional ε₁ ⊗ η₁ mendeteksi e₁ ⊗ f₂ jika η₁(f₂) = 0? (Kunci: Tidak; nilainya 1 · 0 = 0. Fungsional ε₁ ⊗ η₂ dengan η₂(f₂) = 1 memberi nilai 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian dengan fungsional memberikan syarat cukup untuk menunjukkan tensor tidak nol. Pembahasan tidak menggolongkan semua unsur N atau semua fungsional yang mungkin.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-03D; Pemakai: B29-04A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); The Stacks Project, Algebra, §10.12, Lemma 10.12.2 (tag 00CX).</p>

</details>
</details>

<details>
<summary><h2>Bab 4: Sifat universal dan keunikan</h2></summary>
  <p><strong>Catatan:</strong> Isomorfisme yang menghormati peta universal bersifat tunggal. Dalam bab ini, b: V × W → U bilinear, T = V ⊗ W, dan τ: V × W → T adalah peta kanonik. Sifat universal menyatakan bahwa terdapat tepat satu peta linear b̃: T → U dengan b̃ ∘ τ = b. Batas bab: tidak menyatakan bahwa setiap isomorfisme antara dua ruang bersifat tunggal.</p>

  <details>
  <summary><h3>A. Menurunkan peta dari ruang bebas</h3></summary>
  <p><strong>Catatan:</strong> B29-04A (Menurunkan peta dari ruang bebas) berlaku dalam kategori ruang vektor atas medan k. Keberadaan faktor memerlukan bilinearitas, sedangkan keunikannya memerlukan bahwa tensor murni merentang T.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi faktor linear dan membuktikan bahwa nilainya tidak bergantung pada wakil kelas hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• Memperluas b dari generator; • membuktikan bahwa N berada dalam kernel; • memperoleh b̃ pada hasil bagi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor linear dari peta bilinear b adalah peta pada hasil bagi tensor yang komposisinya dengan τ sama dengan b pada setiap pasangan masukan. Jika q: F → T adalah peta hasil bagi dan B: F → U mematikan N = ker q, maka B menghasilkan peta b̃: T → U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pada ruang bebas F yang dibangkitkan pasangan (v, w), tetapkan B([v, w]) = b(v, w) dan perluas secara linear. Langkah 2: Periksa setiap relasi pembangkit N; bilinearitas b membuat B bernilai nol pada relasi tersebut, sehingga N ⊆ ker B. Langkah 3: Tetapkan b̃(qx) = B(x); jika qx = qx′, maka x − x′ ∈ N dan B(x) = B(x′), sehingga definisi ini sah. Untuk b((2, 1), (3, 4)) = 2·3 + 1·4 = 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk b: ℚ² × ℚ² → ℚ, b(x, y) = x₁y₁ + x₂y₂, diperoleh b((2, 1), (3, 4)) = 2·3 + 1·4 = 10. Latihan: Hitung b((1, 2), (3, 4)) untuk b yang sama. (Kunci: 11)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh memakai k = ℚ dan ruang berdimensi hingga. Hasil umum berlaku untuk ruang vektor atas medan k; konstruksi ruang bebas boleh berdimensi tak hingga. Semua peta yang disebut linear terhadap k, dan argumen keberadaan faktor bergantung pada bilinearitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B26-04B, B26-04C, B29-03D; Pemakai: B29-04B, B29-04C, B29-04D, B29-18A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Universality dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Keunikan faktor</h3></summary>
  <p><strong>Catatan:</strong> B29-04B (Keunikan faktor) menggunakan fakta bahwa tensor murni merentang T. Dalam kategori ruang vektor atas medan k, dua peta linear yang sama setelah dikomposisikan dengan τ harus sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa kesamaan komposisi dua faktor dengan peta tensor kanonik mengakibatkan kedua faktor itu sama.</p>

  <h4>Poin bahasan</h4>
  <p>• Tensor murni sebagai himpunan perentang; • kesamaan dua faktor pada generator; • kesimpulan kesamaan pada seluruh T.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan faktor tensor berarti bahwa dua peta linear yang sepakat pada semua tensor murni sepakat pada seluruh ruang tensor, karena tensor murni merentang ruang tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Ambil t ∈ T dan tulis t = ∑ᵢ cᵢ(vᵢ ⊗ wᵢ). Langkah 2: Untuk peta linear f, g: T → U dengan f ∘ τ = g ∘ τ, hitung (f − g)(t) = ∑ᵢ cᵢ(f(vᵢ ⊗ wᵢ) − g(vᵢ ⊗ wᵢ)) = 0. Langkah 3: Karena berlaku untuk setiap t, simpulkan f = g. Jika b(e₁, f₁) = 1 dan b(e₂, f₂) = 2, maka b̃(e₁ ⊗ f₁ + e₂ ⊗ f₂) = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk b(x, y) = x₁y₁ + 2x₂y₂, faktor b̃ memenuhi b̃(e₁ ⊗ f₁ + e₂ ⊗ f₂) = 1 + 2 = 3. Latihan: Jika f dan g sepakat pada setiap tensor murni dan tensor murni merentang T, tentukan hubungan f dan g. (Kunci: f = g)</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan berlaku untuk peta linear pada ruang yang direntang tensor murni. Syarat umum mengikuti subbab A; perluasan ke struktur yang lebih umum memerlukan bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-03D, B29-04A; Pemakai: B29-04C, B29-04E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Universality dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Keunikan pasangan universal</h3></summary>
  <p><strong>Catatan:</strong> B29-04C (Keunikan pasangan universal) membandingkan dua pasangan yang memenuhi sifat universal untuk V dan W yang sama. Isomorfisme yang diperoleh menghormati peta bilinear; keunikannya mengikuti subbab B.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua pasangan universal saling berisomorfisme melalui keunikan faktor, bukan hanya melalui kesamaan dimensi.</p>

  <h4>Poin bahasan</h4>
  <p>• Membangun j: T → T′ dan j′: T′ → T; • membuktikan j′ ∘ j ∘ τ = τ dan j ∘ j′ ∘ τ′ = τ′; • menggunakan keunikan faktor untuk memperoleh kedua identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan universal terdiri atas ruang tensor dan peta bilinear kanonik. Dua pasangan universal untuk V dan W yang sama memiliki isomorfisme tunggal yang menghormati peta bilinear masing-masing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Gunakan sifat universal pasangan kedua untuk membangun j: T → T′ dengan j ∘ τ = τ′. Langkah 2: Gunakan sifat universal pasangan pertama untuk membangun j′: T′ → T dengan j′ ∘ τ′ = τ. Langkah 3: Periksa bahwa j′ ∘ j dan identitas T memiliki komposisi yang sama dengan τ; keunikan memberi j′ ∘ j = id_T. Dengan cara yang sama, j ∘ j′ = id_T′. Untuk setiap e₁ dan f₁, berlaku j′(j(2(e₁ ⊗ f₁))) = 2(e₁ ⊗ f₁).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tensor 2(e₁ ⊗ f₁), komposisi j′ ∘ j mengembalikan 2(e₁ ⊗ f₁), sesuai identitas pada T. Latihan: Jika j′ ∘ j = id_T dan j ∘ j′ = id_T′, tentukan hubungan antara j dan j′. (Kunci: j dan j′ saling invers, sehingga T ≅ T′)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku bagi dua pasangan yang memenuhi sifat universal untuk ruang masukan yang sama. Isomorfisme harus menghormati peta bilinear; kesamaan dimensi saja tidak cukup untuk membuktikan sifat tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04A, B29-04B; Pemakai: B29-04D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Universality dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Memakai sifat universal untuk mendefinisikan peta</h3></summary>
  <p><strong>Catatan:</strong> B29-04D (Memakai sifat universal untuk mendefinisikan peta) mengubah aturan bilinear menjadi peta linear pada hasil kali tensor. Bilinearitas harus dibuktikan sebelum sifat universal digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan peta pada tensor melalui sifat universal dan membuktikan bahwa definisinya tidak bergantung pada penyajian tensor.</p>

  <h4>Poin bahasan</h4>
  <p>• Memulai dengan rumus bilinear; • menyatakan kodomain; • menggunakan sifat universal untuk memperoleh perluasan linear tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat universal mengubah peta bilinear F: V × W → U menjadi peta linear tunggal L: V ⊗ W → U dengan L(v ⊗ w) = F(v, w). Sebagai contoh, untuk peta linear f dan g, aturan F(v, w) = f(v) ⊗ g(w) bilinear jika hasil kali tensor sasaran terdefinisi atas medan yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Tetapkan kodomain U dan buktikan bahwa aturan F: V × W → U bilinear pada setiap masukan. Langkah 2: Gunakan sifat universal untuk memperoleh peta linear tunggal L: V ⊗ W → U dengan L(v ⊗ w) = F(v, w). Langkah 3: Hitung citra tensor murni dengan rumus tersebut, lalu perluas secara linear; jangan menganggap suatu penyajian tensor sebagai penyajian tunggal. Jika f(x) = 2x dan g(y) = 3y pada ℚ, maka L(1 ⊗ 1) = 6(1 ⊗ 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 2x dan g(y) = 3y pada ℚ, diperoleh L(4 ⊗ 5) = f(4) ⊗ g(5) = 8 ⊗ 15 = 120(1 ⊗ 1). Latihan: Dengan f dan g yang sama, hitung L(2 ⊗ 3). (Kunci: 36(1 ⊗ 1))</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh memakai peta linear atas ℚ dan kodomain ℚ ⊗ ℚ. Untuk penggunaan umum, pastikan terlebih dahulu bahwa rumus yang diberikan bilinear dan bahwa kodomain memenuhi syarat yang diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04A, B29-04C; Pemakai: B29-06A, B29-07A, B29-07B, B29-07C, B29-07D, B29-10A, B29-10C, B29-12E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Universality dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Membedakan keberadaan dan keunikan</h3></summary>
  <p><strong>Catatan:</strong> B29-04E (Membedakan keberadaan dan keunikan) menegaskan bahwa keberadaan faktor dan keunikan faktor merupakan dua syarat berbeda. Contoh penyangkal di bawah menunjukkan kegagalan keberadaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat keberadaan dan keunikan pada objek universal melalui contoh penyangkal yang bertipe tepat.</p>

  <h4>Poin bahasan</h4>
  <p>• Memisahkan pembentukan hasil bagi dan penentuan peta; • menguji pasangan yang tidak universal; • menjelaskan kegagalan objek nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan universal terdiri atas ruang T dan peta bilinear τ yang membuat setiap peta bilinear b memiliki tepat satu faktor linear T → U. Frasa “tepat satu” mencakup keberadaan dan keunikan. Untuk objek nol, tulis τ₀: ℚ × ℚ → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Andaikan τ₀ universal dan pertimbangkan b: ℚ × ℚ → ℚ dengan b(x, y) = xy. Langkah 2: Setiap peta linear 0 → ℚ bernilai nol, sehingga setiap komposisi melalui τ₀ bernilai nol. Langkah 3: Karena b(1, 1) = 1, tidak ada faktor yang menghasilkan b; jadi τ₀ tidak memenuhi syarat keberadaan. Pada saat yang sama, faktor melalui 0, jika ada, pasti tunggal karena hanya ada satu peta linear 0 → ℚ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk b(x, y) = xy, objek nol gagal menjadi ruang tensor universal karena b(1, 1) = 1, sedangkan setiap peta yang melalui 0 bernilai nol. Latihan: Berapa banyak peta linear dari 0 ke ℚ, dan apakah peta itu dapat memfaktorkan b tersebut? (Kunci: tepat satu peta linear, yaitu peta nol; tidak dapat memfaktorkan b)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh penyangkal memakai V = W = U = ℚ. Sifat universal harus berlaku bagi semua peta bilinear dan semua kodomain U; keunikan saja tidak menggantikan syarat keberadaan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04A, B29-04B; Pemakai: B29-05A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4 Tensor Products of Modules); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Universality dan Tensor Products).</p>

</details>
</details>

<details>
<summary><h2>Bab 5: Basis tensor dan dimensi</h2></summary>
<p><strong>Catatan:</strong> Fungsional koordinat membuktikan kebebasan linear pasangan basis, bukan hanya bahwa pasangan itu merentang. Sepanjang bab ini, dim V = m dan dim W = n atas medan k, dengan m dan n berhingga. Jika salah satu dimensi nol, basis pasangan kosong dan hasil kali tensor merupakan ruang nol.</p>

<details>
<summary><h3>A. Ekspansi semua tensor</h3></summary>
<p><strong>Catatan:</strong> Hasil pada bagian ini berlaku untuk ruang berdimensi hingga atas medan yang sama. Penulisan jumlah pasangan basis mencakup kasus ruang nol sebagai jumlah kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengembangkan tensor murni dan jumlah tensor murni menggunakan pasangan anggota dua basis, lalu menyimpulkan bahwa pasangan basis merentang hasil kali tensor.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan kedua faktor menurut basisnya. • Menggunakan bilinearitas untuk memperoleh ekspansi tensor murni. • Menjumlahkan ekspansi untuk tensor umum dan memperoleh keluarga yang merentang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil basis e₁, …, eₘ untuk V dan f₁, …, fₙ untuk W. Jika v = ∑ᵢ aᵢeᵢ dan w = ∑ⱼ bⱼfⱼ, ekspansi koordinat tensor adalah penulisan v ⊗ w sebagai jumlah pasangan basis dengan koefisien aᵢbⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan v = ∑ᵢ aᵢeᵢ dan w = ∑ⱼ bⱼfⱼ. Langkah 2: Gunakan bilinearitas untuk memperoleh v ⊗ w = ∑ᵢⱼ aᵢbⱼ(eᵢ ⊗ fⱼ). Langkah 3: Tulis tensor umum sebagai jumlah hingga tensor murni, lalu kembangkan setiap suku; hasilnya menunjukkan bahwa semua tensor direntang oleh eᵢ ⊗ fⱼ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: (e₁ + 2e₂) ⊗ (3f₁ − f₂) = 3e₁ ⊗ f₁ − e₁ ⊗ f₂ + 6e₂ ⊗ f₁ − 2e₂ ⊗ f₂. Koefisien e₂ ⊗ f₁ adalah 6. Latihan: Tuliskan koefisien e₁ ⊗ f₁, e₁ ⊗ f₂, dan e₂ ⊗ f₂. (Kunci: 3, −1, dan −2.)</p>
<h4>Batas Cakupan</h4>
<p>Ruang V dan W berdimensi hingga atas medan k yang sama. Hasil ini membuktikan bahwa pasangan basis merentang, tetapi belum membuktikan kebebasan linearnya.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-02A, B29-03D; Pemakai: B29-05B; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Characterizing Vectors in a Tensor Product).</p>
</details>

<details>
<summary><h3>B. Fungsional koefisien</h3></summary>
<p><strong>Catatan:</strong> Fungsional koefisien dibangun dari fungsional koordinat pada V dan W. Pembahasan ini berlaku untuk ruang berdimensi hingga atas medan k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membentuk fungsional pengambil koefisien melalui sifat universal hasil kali tensor dan menggunakannya untuk membaca koefisien tertentu.</p>
<h4>Poin bahasan</h4>
<p>• Membentuk pemetaan bilinear dari dua fungsional koordinat. • Memfaktorkannya melalui hasil kali tensor. • Mengambil satu koefisien dari suatu ekspansi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan εᵢ dan ηⱼ adalah fungsional koordinat dual terhadap basis e₁, …, eₘ dan f₁, …, fₙ. Fungsional εᵢ ⊗ ηⱼ pada V ⊗ W mengambil koefisien pasangan basis eᵢ ⊗ fⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk pemetaan bilinear (v, w) ↦ εᵢ(v)ηⱼ(w). Langkah 2: Gunakan sifat universal untuk memperoleh fungsional εᵢ ⊗ ηⱼ pada V ⊗ W. Langkah 3: Terapkan fungsional itu pada ∑ₐᵦ cₐᵦ(eₐ ⊗ fᵦ); hasilnya adalah cᵢⱼ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk v = e₁ + 2e₂ dan w = 3f₁ − f₂, nilai (ε₂ ⊗ η₁)(v ⊗ w) = ε₂(v)η₁(w) = 2 · 3 = 6. Latihan: Hitung (ε₁ ⊗ η₂)(v ⊗ w) untuk v dan w yang sama. (Kunci: −1.)</p>
<h4>Batas Cakupan</h4>
<p>Fungsional koordinat dan hasil kali tensor menggunakan medan k yang sama. Kesimpulan tentang koefisien merujuk pada ekspansi menurut basis yang telah ditetapkan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-02A, B29-05A; Pemakai: B29-05C, B29-05E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Characterizing Vectors in a Tensor Product).</p>
</details>

<details>
<summary><h3>C. Kebebasan linear pasangan basis</h3></summary>
<p><strong>Catatan:</strong> Fungsional koefisien membuktikan kebebasan linear pasangan basis untuk V dan W berdimensi hingga atas medan k yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan kebebasan linear pasangan basis dengan menerapkan fungsional pengambil koefisien pada suatu relasi nol.</p>
<h4>Poin bahasan</h4>
<p>• Mengandaikan suatu kombinasi linear pasangan basis sama dengan nol. • Menerapkan setiap fungsional koefisien. • Menyimpulkan bahwa semua koefisien relasi tersebut nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan basis eᵢ ⊗ fⱼ bebas linear jika setiap relasi ∑ᵢⱼ cᵢⱼ(eᵢ ⊗ fⱼ) = 0 mengakibatkan cᵢⱼ = 0 untuk semua i dan j.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Andaikan ∑ᵢⱼ cᵢⱼ(eᵢ ⊗ fⱼ) = 0. Langkah 2: Untuk setiap pasangan indeks a, b, terapkan fungsional εₐ ⊗ ηᵦ pada kedua sisi. Langkah 3: Peroleh cₐᵦ = 0 untuk setiap a dan b; dengan demikian pasangan basis bebas linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika t = 3e₁ ⊗ f₁ − e₁ ⊗ f₂ + 6e₂ ⊗ f₁ − 2e₂ ⊗ f₂, maka (ε₂ ⊗ η₁)(t) = 6. Latihan: Tentukan nilai (ε₁ ⊗ η₁)(t), (ε₁ ⊗ η₂)(t), dan (ε₂ ⊗ η₂)(t). (Kunci: 3, −1, dan −2.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian menggunakan fungsional koordinat yang tersedia untuk basis ruang berdimensi hingga. Hasilnya menunjukkan kebebasan linear pasangan basis, bukan sekadar sifat merentang.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-05B; Pemakai: B29-05D, B29-06C, B29-08A, B29-18A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Characterizing Vectors in a Tensor Product).</p>
</details>

<details>
<summary><h3>D. Dimensi dan ruang nol</h3></summary>
<p><strong>Catatan:</strong> Dimensi hasil kali tensor dihitung untuk dua ruang berdimensi hingga di atas medan yang sama. Kasus ruang nol termasuk dalam rumus dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan dimensi hasil kali tensor dari dimensi kedua ruang, termasuk ketika salah satu ruang merupakan ruang nol.</p>
<h4>Poin bahasan</h4>
<p>• Menggabungkan sifat merentang dan kebebasan linear pasangan basis. • Menghitung banyak anggota basis hasil kali tensor. • Menangani kasus ruang nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika dim V = m dan dim W = n, basis hasil kali tensor adalah keluarga eᵢ ⊗ fⱼ untuk seluruh pasangan indeks. Jumlah anggotanya mn, sehingga dim(V ⊗ W) = mn. Jika m = 0 atau n = 0, keluarga basis itu kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih basis untuk V dan W, dengan masing-masing m dan n anggota. Langkah 2: Bentuk semua pasangan eᵢ ⊗ fⱼ; menurut bagian A dan C, keluarga ini merentang dan bebas linear. Langkah 3: Hitung banyak pasangannya, yaitu mn; jika salah satu dimensi nol, hasil kali tensor berdimensi nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dim(ℚ² ⊗ ℚ³) = 2 · 3 = 6. Latihan: Tentukan dim(ℚ⁰ ⊗ ℚ³). (Kunci: 0.)</p>
<h4>Batas Cakupan</h4>
<p>Ruang yang dibahas berdimensi hingga atas medan yang sama. Rumus menggunakan hasil kali m dan n, bukan jumlah m + n.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-05C; Pemakai: B29-05E, B29-06C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Characterizing Vectors in a Tensor Product).</p>
</details>

<details>
<summary><h3>E. Tensor murni tak nol</h3></summary>
<p><strong>Catatan:</strong> Pernyataan bahwa hasil kali tensor dua vektor tak nol juga tak nol menggunakan asumsi bahwa ruang merupakan ruang vektor atas medan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa tensor murni dari dua vektor tak nol bukan nol dengan menggunakan fungsional pada masing-masing ruang.</p>
<h4>Poin bahasan</h4>
<p>• Memilih fungsional yang bernilai 1 pada masing-masing vektor tak nol. • Membentuk hasil kali fungsional pada hasil kali tensor. • Menyimpulkan bahwa tensor murni tersebut tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tensor murni adalah tensor yang dapat ditulis v ⊗ w untuk suatu v ∈ V dan w ∈ W. Jika v dan w tak nol, fungsional yang sesuai dapat mendeteksi v ⊗ w, sehingga v ⊗ w tak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk v ≠ 0, pilih fungsional φ dengan φ(v) = 1; untuk w ≠ 0, pilih fungsional ψ dengan ψ(w) = 1. Langkah 2: Bentuk fungsional φ ⊗ ψ pada V ⊗ W. Langkah 3: Hitung (φ ⊗ ψ)(v ⊗ w) = φ(v)ψ(w) = 1; karena nilainya tak nol, v ⊗ w tak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika v = e₁ + 2e₂ dan w = 3f₁ + 4f₂, maka (ε₁ ⊗ η₂)(v ⊗ w) = 1 · 4 = 4, sehingga v ⊗ w tak nol. Latihan: Hitung (ε₂ ⊗ η₁)(v ⊗ w) untuk v dan w yang sama. (Kunci: 6.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk v dan w yang masing-masing tak nol. Jika salah satu faktor nol, tensor murni yang dihasilkan juga nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-02A, B29-05B; Pemakai: B29-05F; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Characterizing Vectors in a Tensor Product).</p>
</details>

<details>
<summary><h3>F. Tensor murni berskala</h3></summary>
<p><strong>Catatan:</strong> Keunikan pasangan faktor berlaku hingga penskalaan hanya untuk tensor murni tak nol. Tensor nol dapat memiliki representasi yang tidak memenuhi hubungan penskalaan tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan hubungan antara dua representasi faktor suatu tensor murni tak nol melalui skalar yang saling berbalikan.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan dua representasi tensor murni tak nol. • Menggunakan fungsional pada salah satu faktor untuk membandingkan faktor lainnya. • Menyimpulkan hubungan penskalaan yang saling berbalikan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika v ⊗ w = v′ ⊗ w′ ≠ 0, maka terdapat skalar a ≠ 0 sehingga v′ = av dan w′ = a⁻¹w. Karena itu, faktor tensor murni tak nol tidak ditentukan secara tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena w ≠ 0, pilih fungsional ψ dengan ψ(w) = 1. Terapkan kontraksi id<sub>V</sub> ⊗ ψ pada persamaan v ⊗ w = v′ ⊗ w′ untuk memperoleh v = ψ(w′)v′. Langkah 2: Tetapkan a = ψ(w′); karena v ≠ 0, a ≠ 0 dan v′ = a⁻¹v. Langkah 3: Pilih fungsional φ dengan φ(v) = 1, lalu terapkan φ ⊗ id<sub>W</sub>; diperoleh w = φ(v′)w′ = a⁻¹w′ setelah menggunakan v′ = a⁻¹v, sehingga w′ = aw. Dengan menamai skalar kebalikannya, hubungan ini setara dengan v′ = av dan w′ = a⁻¹w.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℚ² ⊗ ℚ², (3e₁) ⊗ (2f₁) = 6(e₁ ⊗ f₁) = e₁ ⊗ (6f₁). Kedua representasi memiliki faktor pertama yang berbeda dengan faktor 3, dan faktor kedua yang berbeda dengan faktor 3⁻¹. Latihan: Tulis (2e₁) ⊗ (3f₁) sebagai e₁ ⊗ w untuk suatu w. (Kunci: w = 6f₁.)</p>
<h4>Batas Cakupan</h4>
<p>Semua faktor pada representasi tensor murni tak nol harus tak nol. Untuk tensor nol, kesimpulan tentang penskalaan tidak berlaku.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-05E; Pemakai: B29-17A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Characterizing Vectors in a Tensor Product).</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Fungtorialitas tensor</h2></summary>
  <p><strong>Catatan:</strong> Hasil kali tensor dua peta memiliki matriks Kronecker setelah basis ditetapkan. Untuk peta linear f: V → V′ dan g: W → W′, definisikan (f ⊗ g)(v ⊗ w) = f(v) ⊗ g(w). Basis pasangan diurutkan secara leksikografis sebelum matriks ditulis.</p>

  <details>
  <summary><h3>A. Keberadaan peta tensor</h3></summary>
  <p><strong>Catatan:</strong> B29-06A membahas keberadaan peta tensor untuk peta linear antarruang berdimensi hingga atas satu medan. Rumus kernel yang digunakan hanya berlaku untuk tensor satu peta dengan faktor identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi peta tensor dengan domain dan kodomain yang tepat serta memeriksa bahwa definisinya tidak bergantung pada penyajian tensor.</p>

  <h4>Poin bahasan</h4>
  <p>• Memeriksa bahwa rumus yang dituju bersifat bilinear; • menggunakan sifat universal hasil kali tensor; • membuktikan ketunggalan peta yang diperoleh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta tensor dua transformasi linear adalah peta linear yang diperoleh dari peta bilinear yang menerapkan masing-masing transformasi pada slot yang bersesuaian. Jika τ: V × W → V ⊗ W adalah peta kanonis, maka (f ⊗ g) ∘ τ memetakan (v, w) ke f(v) ⊗ g(w).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Periksa bahwa F(v, w) = f(v) ⊗ g(w) bersifat bilinear pada V × W. Langkah 2: Gunakan sifat universal untuk memperoleh peta linear unik f ⊗ g: V ⊗ W → V′ ⊗ W′ yang memenuhi (f ⊗ g)(v ⊗ w) = F(v, w). Langkah 3: Verifikasi rumus pada tensor murni; karena tensor murni merentang V ⊗ W, rumus tersebut menentukan peta secara tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan f(e₁) = 2e₁′ dan g(f₁) = 3f₁′. Maka (f ⊗ g)(e₁ ⊗ f₁) = 6(e₁′ ⊗ f₁′). Latihan: Jika f(v₁) = 2u₁, f(v₂) = u₂, g(w₁) = 3z₁, dan g(w₂) = z₂, tentukan (f ⊗ g)(v₁ ⊗ w₂). (Kunci: 2u₁ ⊗ z₂)</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsikan semua ruang berdimensi hingga atas satu medan k dan semua peta linear atas k. Konstruksi melalui sifat universal tetap berlaku tanpa memilih basis; klaim tentang kernel dalam bab ini dibatasi pada tensor satu peta dengan faktor identitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: B29-06B, B29-06C, B29-06D, B29-13D, B31-05A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Defining Linear Transformations on a Tensor Product dan The Tensor Product of Linear Transformations).</p>

</details>
  <details>
  <summary><h3>B. Identitas dan komposisi</h3></summary>
  <p><strong>Catatan:</strong> Aturan identitas dan komposisi dibuktikan untuk peta linear antarruang berdimensi hingga atas satu medan. Rumus kernel yang digunakan dalam bab ini hanya berlaku untuk tensor satu peta dengan faktor identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan aturan komposisi dan identitas peta tensor dengan mengevaluasi kedua sisi pada tensor murni.</p>

  <h4>Poin bahasan</h4>
  <p>• Menghitung kedua sisi pada tensor murni; • memperoleh (f′ ∘ f) ⊗ (g′ ∘ g) = (f′ ⊗ g′) ∘ (f ⊗ g); • memperluas kesamaan secara linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungtorialitas tensor berarti bahwa operasi tensor pada peta mempertahankan peta identitas dan komposisi, dengan setiap peta bekerja pada slot yang bersesuaian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Evaluasi kedua sisi pada v ⊗ w; keduanya menghasilkan f′(f(v)) ⊗ g′(g(w)). Langkah 2: Gunakan fakta bahwa tensor murni merentang hasil kali tensor untuk menyimpulkan kesamaan peta. Langkah 3: Dengan cara yang sama, periksa bahwa idV ⊗ idW = idV⊗W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f′ ∘ f mengalikan e₁ dengan 2 · 3 dan g′ ∘ g mengalikan w₁ dengan 4 · 5, maka (f′ ∘ f) ⊗ (g′ ∘ g) mengalikan e₁ ⊗ w₁ dengan 120. Latihan: Tentukan (idV ⊗ idW)(v ⊗ w). (Kunci: v ⊗ w)</p>

  <h4>Batas Cakupan</h4>
  <p>Semua ruang dan peta linear berada atas medan yang sama. Kesamaan peta diperiksa melalui tensor murni yang merentang domain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06A; Pemakai: B29-15C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Defining Linear Transformations on a Tensor Product dan The Tensor Product of Linear Transformations).</p>

</details>
  <details>
  <summary><h3>C. Matriks Kronecker</h3></summary>
  <p><strong>Catatan:</strong> Matriks peta tensor bergantung pada urutan basis pasangan yang dipilih. Dalam bab ini, urutan pasangan indeks pada domain dan kodomain ditetapkan secara leksikografis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks peta tensor dan menjelaskan pengaruh urutan basis pasangan terhadap letak entri.</p>

  <h4>Poin bahasan</h4>
  <p>• Menghitung citra eᵢ ⊗ fⱼ; • membaca koefisien AₖᵢBₗⱼ; • menyusun matriks blok.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Kronecker A ⊗ B merepresentasikan peta tensor yang bersesuaian dengan matriks A dan B. Entrinya merupakan hasil kali entri kedua matriks asal, ditempatkan menurut urutan pasangan indeks yang ditetapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Tuliskan f(eᵢ) = ∑ₖ Aₖᵢe′ₖ dan g(fⱼ) = ∑ₗ Bₗⱼf′ₗ. Langkah 2: Kembangkan f(eᵢ) ⊗ g(fⱼ) = ∑ₖₗ AₖᵢBₗⱼ(e′ₖ ⊗ f′ₗ). Langkah 3: Tempatkan koefisien AₖᵢBₗⱼ pada baris (k, l) dan kolom (i, j), mengikuti urutan basis pasangan yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A = diag(2, 3) dan C = [[1, 1], [0, 1]], entri pada baris (2, 2) dan kolom (2, 2) adalah 3 · 1 = 3. Latihan: Susun A ⊗ C dengan urutan basis (1, 1), (1, 2), (2, 1), (2, 2). (Kunci: [[2, 2, 0, 0], [0, 2, 0, 0], [0, 0, 3, 3], [0, 0, 0, 3]])</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi matriks Kronecker berlaku jika urutan basis pasangan pada domain dan kodomain telah ditentukan secara konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-05C, B29-06A; Pemakai: B29-06D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Defining Linear Transformations on a Tensor Product dan The Tensor Product of Linear Transformations).</p>

</details>
  <details>
  <summary><h3>D. Tensor injeksi atas medan</h3></summary>
  <p><strong>Catatan:</strong> Hasil bahwa tensor peta injektif tetap injektif berlaku di sini untuk peta linear antarruang berdimensi hingga atas satu medan. Argumen menggunakan invers kiri yang dibangun dengan memperluas basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa tensor dua peta injektif adalah injektif dengan membangun invers kiri yang bertipe tepat.</p>

  <h4>Poin bahasan</h4>
  <p>• Memperluas basis citra; • memilih invers kiri; • menensor invers kiri untuk memperoleh invers kiri bagi peta tensor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap peta linear injektif f: V → V′ antarruang berdimensi hingga memiliki invers kiri s: V′ → V, sehingga s ∘ f = idV. Hal yang sama berlaku untuk g: W → W′. Karena itu, s ⊗ t merupakan invers kiri bagi f ⊗ g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Perluas basis f(V) dan g(W) menjadi basis V′ dan W′, lalu definisikan s dan t sebagai invers pada citra serta secara linear pada unsur basis tambahan. Langkah 2: Gunakan aturan komposisi untuk memperoleh (s ⊗ t) ∘ (f ⊗ g) = (s ∘ f) ⊗ (t ∘ g) = idV ⊗ idW. Langkah 3: Simpulkan bahwa f ⊗ g injektif karena memiliki invers kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika s ∘ f = idV dan t ∘ g = idW, maka (s ⊗ t)(f ⊗ g)(v ⊗ w) = v ⊗ w. Latihan: Jika f: ℚ → ℚ² memetakan x ke (x, 0) dan g: ℚ → ℚ³ memetakan y ke (y, 0, 0), tentukan dimensi citra f ⊗ g. (Kunci: 1)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku untuk peta linear injektif antarruang berdimensi hingga atas medan. Untuk modul atas gelanggang umum, tensor tidak selalu mempertahankan injektivitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06A; Pemakai: B29-06E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Defining Linear Transformations on a Tensor Product dan The Tensor Product of Linear Transformations).</p>

</details>
  <details>
  <summary><h3>E. Kernel tensor satu peta</h3></summary>
  <p><strong>Catatan:</strong> Rumus kernel dalam bagian ini berlaku untuk satu peta linear f dan faktor identitas, dengan ruang berdimensi hingga atas satu medan. Rumus tersebut tidak menyatakan bahwa tensor mempertahankan kernel untuk dua peta umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kernel peta tensor dengan memisahkan domain menjadi kernel dan komplemen linear.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih basis kernel dan komplemennya; • menggunakan basis tensor; • membuktikan ker(f ⊗ idW) = ker f ⊗ W.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta linear f: V → V′ dan ruang W atas medan yang sama, kernel f ⊗ idW adalah hasil kali tensor ker f dengan W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pilih komplemen C sehingga V = ker f ⊕ C. Langkah 2: Batasi f pada C; pembatasan itu injektif, sehingga (f|C) ⊗ idW juga injektif berdasarkan keberadaan invers kiri. Langkah 3: Gunakan V ⊗ W = (ker f ⊗ W) ⊕ (C ⊗ W) untuk menyimpulkan ker(f ⊗ idW) = ker f ⊗ W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f: ℚ² → ℚ yang didefinisikan oleh f(x, y) = x, berlaku dim ker f = 1. Jika W = ℚ², maka dim ker(f ⊗ idW) = 1 · 2 = 2. Latihan: Jika ker f direntang oleh e₂ dan W memiliki basis w₁, w₂, tuliskan basis ker(f ⊗ idW). (Kunci: e₂ ⊗ w₁, e₂ ⊗ w₂)</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsikan V, V′, dan W berdimensi hingga atas medan yang sama. Kesimpulan kernel tidak bergantung pada urutan leksikografis basis pasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06D; Pemakai: B29-07D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Defining Linear Transformations on a Tensor Product dan The Tensor Product of Linear Transformations).</p>

</details>
</details>

<details>
<summary><h2>Bab 7: Asosiasi, pertukaran, dan jumlah langsung</h2></summary>
  <p><strong>Catatan:</strong> Isomorfisme kanonik ditentukan oleh rumus, bukan oleh kesamaan literal ruang. Definisi bab: α:(V⊗W)⊗U→V⊗(W⊗U), dan s(v⊗w)=w⊗v. Batas bab: semua peta dibuktikan linear menggunakan sifat universal.</p>

  <details>
  <summary><h3>A. Asosiasi</h3></summary>
  <p><strong>Catatan:</strong> B29-07A (Asosiasi) tidak boleh digeneralisasi di luar syarat ini tanpa bukti tambahan: peta yang dibandingkan harus bertipe sama dan mempertahankan urutan faktor. Isomorfisme bersifat kanonik, bukan kesamaan pembawa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi asosiasi beserta inversnya dan membuktikan bahwa kedua komposisi merupakan identitas pada seluruh ruang.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengirim (v⊗w)⊗u ke v⊗(w⊗u); • membangun peta balik; • memeriksa generator berupa tensor murni tiga faktor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Asosiasi tensor adalah isomorfisme kanonik antara dua penempatan tanda kurung yang mempertahankan urutan ketiga faktor dan mengirim setiap tensor murni sesuai aturan tersebut. Notasi: α((v⊗w)⊗u)=v⊗(w⊗u).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Definisikan α((v⊗w)⊗u)=v⊗(w⊗u); sifat universal hasil kali tensor menjamin peta ini terdefinisi dan linear. Langkah 2: Definisikan β(v⊗(w⊗u))=(v⊗w)⊗u dengan cara yang sama. Langkah 3: Periksa bahwa βα dan αβ mempertahankan setiap tensor murni; karena tensor murni merentang ruang, kedua komposisi adalah peta identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk skalar 2, 3, dan 5, kedua asosiasi menghasilkan koefisien 2·3·5=30 pada tensor murni yang sama, dengan tanda kurung berbeda. Latihan: Tuliskan citra (v⊗w)⊗u melalui α lalu β. (Kunci: (v⊗w)⊗u.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan ruang vektor atas ℚ. Peta yang dibandingkan harus memiliki tipe yang cocok dan mempertahankan urutan faktor; isomorfisme kanonik ini tidak menyatakan kesamaan literal ruang. Ruang yang digunakan berdimensi hingga, kecuali ruang bebas dalam konstruksi. Skalar dan peta bersifat linear pada setiap slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: B29-07E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Multilinear Maps and Iterated Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Involusi flip</h3></summary>
  <p><strong>Catatan:</strong> B29-07B (Involusi flip) tidak boleh digeneralisasi di luar syarat ini tanpa bukti tambahan: peta yang dibandingkan harus bertipe sama. Flip menukar urutan faktor; isomorfisme ini bukan pernyataan bahwa tensor dalam dua ruang berbeda sama secara literal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan isomorfisme pertukaran faktor dari kesamaan literal dua tensor dalam satu ruang.</p>

  <h4>Poin bahasan</h4>
  <p>• Membangun peta pertukaran melalui aturan bilinear; • membuktikan s²=id; • membedakan flip tensor dari tanda pada hasil kali baji.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor V dan W, peta flip s:V⊗W→W⊗V mengirim v⊗w ke w⊗v. Flip balik s′:W⊗V→V⊗W memenuhi s′s=id dan ss′=id.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Gunakan peta bilinear (v,w)↦w⊗v untuk mendefinisikan s. Langkah 2: Definisikan s′(w⊗v)=v⊗w. Langkah 3: Periksa s′s(v⊗w)=v⊗w dan ss′(w⊗v)=w⊗v; karena tensor murni merentang ruang, kedua komposisi adalah identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: s((2e₁)⊗(6f₁))=12(f₁⊗e₁), sebab koefisiennya 2·6=12. Latihan: Terapkan flip lalu flip balik pada 2e₁⊗6f₁. (Kunci: 12e₁⊗f₁.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku untuk ruang vektor atas medan yang sama. Flip merupakan peta antara V⊗W dan W⊗V; hasil ini tidak menyatakan bahwa v⊗w=w⊗v sebagai kesamaan dalam satu ruang tensor.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: B29-07C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Multilinear Maps and Iterated Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Satuan medan</h3></summary>
  <p><strong>Catatan:</strong> B29-07C (Satuan medan) berlaku untuk ruang vektor V atas medan k. Isomorfisme yang dibahas menggunakan perkalian skalar dan relasi penyeimbangan tensor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa perkalian skalar dan penyisipan satu saling invers melalui relasi penyeimbangan tensor.</p>

  <h4>Poin bahasan</h4>
  <p>• Memetakan a⊗v ke av; • mendefinisikan invers v↦1⊗v; • menggunakan relasi penyeimbangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan k dan ruang vektor V atas k, peta μ:k⊗V→V didefinisikan oleh μ(a⊗v)=av. Peta ν:V→k⊗V didefinisikan oleh ν(v)=1⊗v. Kedua peta saling invers.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Gunakan peta bilinear (a,v)↦av untuk mendefinisikan μ. Langkah 2: Definisikan ν(v)=1⊗v. Langkah 3: Periksa μν(v)=v dan νμ(a⊗v)=1⊗av=a⊗v; persamaan terakhir berlaku karena relasi penyeimbangan 1⊗av = a(1⊗v) = a⊗v.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ(3⊗7e₁)=21e₁. Latihan: Hitung μ(5⊗e₁), lalu terapkan ν pada hasilnya. (Kunci: μ(5⊗e₁)=5e₁ dan ν(5e₁)=1⊗5e₁=5⊗e₁.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil ini berlaku untuk ruang vektor V atas medan k dan hasil kali tensor atas k. Peta yang didefinisikan adalah isomorfisme antara k⊗V dan V, bukan kesamaan literal kedua ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: B29-07D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Multilinear Maps and Iterated Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Distributivitas terhadap jumlah langsung</h3></summary>
  <p><strong>Catatan:</strong> B29-07D (Distributivitas terhadap jumlah langsung) memberikan isomorfisme kanonik antara hasil kali tensor dan jumlah langsung. Kedua sisi memiliki pembawa berbeda, sehingga isomorfisme tidak berarti kesamaan literal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi isomorfisme tensor dengan jumlah langsung serta invers eksplisitnya.</p>

  <h4>Poin bahasan</h4>
  <p>• Memetakan (v,w)⊗u ke (v⊗u,w⊗u); • menyusun invers dari penyisipan; • memeriksa kedua komposisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor V, W, dan U atas medan yang sama, peta D:(V⊕W)⊗U→(V⊗U)⊕(W⊗U) didefinisikan oleh D((v,w)⊗u)=(v⊗u,w⊗u). Inversnya mengirim (v⊗u,0) ke (v,0)⊗u dan (0,w⊗u) ke (0,w)⊗u, lalu memperluas secara linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Definisikan D((v,w)⊗u)=(v⊗u,w⊗u) menggunakan sifat universal. Langkah 2: Definisikan E((v⊗u,0))=(v,0)⊗u dan E((0,w⊗u))=(0,w)⊗u, lalu perluas secara linear. Langkah 3: Periksa ED dan DE pada tensor murni serta pasangan pembangkit; keduanya adalah identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D((2,3)⊗4)=(8,12), sebab 2·4=8 dan 3·4=12. Latihan: Hitung D((−1,2)⊗3). (Kunci: (−3,6).)</p>

  <h4>Batas Cakupan</h4>
  <p>V, W, dan U adalah ruang vektor atas medan yang sama. Isomorfisme ini tidak menyamakan pembawa kedua ruang secara literal; konstruksinya mempertahankan urutan faktor dan menggunakan jumlah langsung yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: B29-07E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Multilinear Maps and Iterated Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Koherensi asosiasi</h3></summary>
  <p><strong>Catatan:</strong> B29-07E (Koherensi asosiasi) menyatakan kesamaan dua komposisi peta linear yang memiliki domain dan kodomain sama. Pemeriksaan pada tensor murni cukup karena tensor murni merentang domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi koherensi asosiasi empat faktor dengan membandingkan dua peta linear yang bertipe sama.</p>

  <h4>Poin bahasan</h4>
  <p>• Membandingkan dua jalur asosiasi empat faktor; • memeriksa bahwa keduanya sama pada tensor murni; • menggunakan sifat merentang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Koherensi menyatakan bahwa dua komposisi peta asosiasi dengan domain dan kodomain sama menghasilkan peta linear yang sama. Pemeriksaan dilakukan pada tensor murni yang merentang domain. Misalkan A dan B adalah dua komposisi tersebut, dari (((V⊗W)⊗U)⊗Z) ke V⊗(W⊗(U⊗Z)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Ambil tensor murni (((v⊗w)⊗u)⊗z) sebagai pembangkit. Langkah 2: Telusuri kedua jalur asosiasi; keduanya menghasilkan v⊗(w⊗(u⊗z)). Langkah 3: Karena kedua peta linear dan tensor murni merentang domain, simpulkan A=B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk v=2e, w=3f, u=5g, dan z=7h, kedua jalur menghasilkan 210e⊗(f⊗(g⊗h)), sebab 2·3·5·7=210. Latihan: Hitung koefisien citra tensor dengan koefisien 1, 2, 3, dan 4 melalui kedua jalur asosiasi. (Kunci: Kedua jalur menghasilkan koefisien 24.)</p>

  <h4>Batas Cakupan</h4>
  <p>Empat ruang dan penempatan tanda kurung dinyatakan secara eksplisit. Hanya komposisi yang domain dan kodomainnya cocok yang dibandingkan. Kesamaan peta dibuktikan pada tensor murni, lalu diperluas dengan linearitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-07A; Pemakai: B29-08A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Multilinear Maps and Iterated Tensor Products).</p>

</details>
</details>

<details>
<summary><h2>Bab 8: Tensor sebagai ruang peta</h2></summary>
  <p><strong>Catatan:</strong> Dual pada faktor pertama diperlukan untuk identifikasi dengan ruang peta linear. Untuk ruang vektor V dan W, Φ: V*⊗W → Hom(V,W) ditentukan oleh Φ(φ⊗w)(v)=φ(v)w. Identifikasi ini berlaku jika V berdimensi hingga. Jika V berdimensi tak hingga, citra Φ hanya memuat peta berpangkat hingga.</p>

  <details>
  <summary><h3>A. Definisi kontraksi ke ruang peta</h3></summary>
  <p><strong>Catatan:</strong> B29-08A. Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga. Untuk V berdimensi tak hingga, tensor aljabar hanya menghasilkan peta berpangkat hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk transformasi linear dari tensor dual dan menghitung matriksnya dengan mengevaluasi peta pada basis domain.</p>

  <h4>Poin bahasan</h4>
  <p>• Memeriksa kebilinearan pasangan (φ,w). • Memperoleh Φ linear. • Menentukan kolom matriks melalui evaluasi pada vektor basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kontraksi menerapkan kovektor pada masukan, lalu mengalikan hasilnya dengan vektor keluaran. Aturan pada tensor murni diperluas secara linear ke seluruh V*⊗W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Tetapkan Φ(φ⊗w)(v)=φ(v)w; aturan ini bilinear terhadap φ dan w, sehingga menentukan peta linear pada V*⊗W. Langkah 2: Untuk T=∑ᵢφᵢ⊗wᵢ, hitung Φ(T)(v)=∑ᵢφᵢ(v)wᵢ. Langkah 3: Untuk memperoleh kolom matriks Φ(T), evaluasi Φ(T)(eⱼ) pada setiap vektor basis eⱼ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil T=ε₁⊗(e₁+2e₂)+ε₂⊗(3e₁+4e₂), dengan εᵢ(eⱼ)=δᵢⱼ. Maka Φ(T)(e₁)=e₁+2e₂ dan Φ(T)(e₂)=3e₁+4e₂. Matriksnya adalah [[1,3],[2,4]]. Latihan: Hitung Φ(T)(e₁+e₂). (Kunci: 4e₁+6e₂.)</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan k=ℚ dan ruang berdimensi hingga pada identifikasi dengan seluruh Hom(V,W). Jika V berdimensi tak hingga, peta yang diperoleh dari tensor aljabar berpangkat hingga. Semua peta dan ruang pada subbab ini linear atas medan k.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-05C; Pemakai: B29-08B, B29-08C, B29-08E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products dan Tensor Spaces).</p>

</details>
  <details>
  <summary><h3>B. Invers melalui basis dual</h3></summary>
  <p><strong>Catatan:</strong> B29-08B. Invers berikut berlaku jika V berdimensi hingga. Identifikasi V*⊗W dengan Hom(V,W) tidak dapat diperluas ke ruang berdimensi tak hingga tanpa syarat tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kedua komposisi peta antara tensor dan ruang peta serta menjelaskan bahwa hasilnya tidak bergantung pada pilihan basis.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengirim A ke ∑ᵢεᵢ⊗A(eᵢ). • Menghitung komposisi dengan Φ. • Membuktikan bahwa kedua peta saling invers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis e₁,…,eₙ dan basis dual ε₁,…,εₙ, invers Φ mengirim peta A ke Ψ(A)=∑ᵢεᵢ⊗A(eᵢ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Tetapkan Ψ(A)=∑ᵢεᵢ⊗A(eᵢ). Langkah 2: Hitung ΦΨ(A)(v)=∑ᵢεᵢ(v)A(eᵢ)=A(v), karena v=∑ᵢεᵢ(v)eᵢ. Langkah 3: Untuk tensor murni φ⊗w, hitung ΨΦ(φ⊗w)=∑ᵢφ(eᵢ)εᵢ⊗w=φ⊗w; dengan linearitas, kedua peta saling invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika A(e₁)=(1,2) dan A(e₂)=(2,5), maka ΦΨ(A)(e₂)=(2,5). Latihan: Hitung A(3e₁−e₂). (Kunci: (1,1).)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku untuk V berdimensi hingga dan basis beserta basis dualnya. Bentuk Ψ dapat ditulis menggunakan basis apa pun; hasil akhirnya tetap peta A yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08A; Pemakai: B29-08C, B29-08D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products dan Tensor Spaces).</p>

</details>
  <details>
  <summary><h3>C. Peringkat satu dan tensor murni</h3></summary>
  <p><strong>Catatan:</strong> B29-08C. Pembahasan memakai identifikasi kontraksi untuk V berdimensi hingga. Tensor nol ditangani terpisah dari tensor murni tak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji tensor murni melalui peringkat peta kontraksinya dan memperlakukan tensor nol secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>• Menentukan citra peta dari satu kovektor. • Menunjukkan peringkat paling besar satu. • Menentukan peringkat tepat satu jika kedua faktor tak nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tensor murni φ⊗w menghasilkan peta v↦φ(v)w. Citra peta tersebut termuat dalam garis kw; jika φ dan w tak nol, citranya sama dengan kw.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Untuk R(v)=φ(v)w, perhatikan bahwa setiap nilai R(v) berada dalam kw, sehingga peringkat R≤1. Langkah 2: Jika φ≠0 dan w≠0, pilih v dengan φ(v)=1; maka R(v)=w dan peringkat R=1. Langkah 3: Bandingkan dengan peta berpangkat lebih dari satu, misalnya identitas pada ℚ², yang tidak berasal dari tensor murni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil v=(2,3) dan φ(x₁,x₂)=4x₁+6x₂. Peta x↦φ(x)v bermatriks [[8,12],[12,18]]. Determinannya 8·18−12·12=0; peringkatnya satu dan citranya dibangkitkan oleh (2,3). Latihan: Tentukan citra dan peringkat peta tersebut. (Kunci: Citra = rentangan{(2,3)} dan peringkat = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan peringkat satu berlaku untuk tensor murni tak nol. Tensor nol menghasilkan peta nol, yang berperingkat nol.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08A; Pemakai: B29-08D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products dan Tensor Spaces).</p>

</details>
  <details>
  <summary><h3>D. Jejak sebagai kontraksi</h3></summary>
  <p><strong>Catatan:</strong> B29-08D. Kontraksi yang dibahas menggunakan tensor pada V*⊗V dan jejak peta endomorfisme pada ruang berdimensi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus jejak sebagai kontraksi dan membuktikan bahwa nilainya tidak berubah saat basis diganti.</p>

  <h4>Poin bahasan</h4>
  <p>• Mendefinisikan evaluasi φ⊗v↦φ(v). • Menyamakan hasilnya dengan jejak peta. • Menunjukkan kebebasan hasil dari pilihan basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontraksi C:V*⊗V→k ditentukan oleh C(φ⊗v)=φ(v). Untuk tensor yang mewakili endomorfisme A, kontraksi ini sama dengan jejak A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pilih basis e₁,…,eₙ dan basis dual ε₁,…,εₙ; tulis Ψ(A)=∑ᵢεᵢ⊗A(eᵢ). Langkah 2: Terapkan C untuk memperoleh CΨ(A)=∑ᵢεᵢ(A(eᵢ)). Langkah 3: Jumlah tersebut adalah jumlah entri diagonal matriks A, yaitu tr(A); karena jejak tidak berubah oleh pergantian basis, kontraksi juga tidak bergantung pada basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A=diag(2,3), CΨ(A)=2+3=5. Latihan: Hitung jejak matriks [[1,2],[3,4]]; nilainya tetap sama setelah pergantian basis. (Kunci: tr(A)=1+4=5.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus ini berlaku untuk endomorfisme pada ruang berdimensi hingga. Jejak didefinisikan sebagai jumlah entri diagonal matriks peta pada suatu basis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08B; Pemakai: B31-09D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products dan Tensor Spaces).</p>

</details>
  <details>
  <summary><h3>E. Batas pada dimensi tak hingga</h3></summary>
  <p><strong>Catatan:</strong> B29-08E. Untuk V berdimensi tak hingga, kontraksi dari V*⊗V tidak mencapai semua endomorfisme V. Pernyataan ini menyangkut tensor aljabar, yakni jumlah berhingga tensor murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa kontraksi tidak mencapai semua endomorfisme pada ruang berdimensi tak hingga dengan menggunakan identitas sebagai contoh penyangkal.</p>

  <h4>Poin bahasan</h4>
  <p>• Setiap tensor aljabar adalah jumlah berhingga tensor murni. • Citra kontraksinya berpangkat hingga. • Identitas pada ruang berdimensi tak hingga berpangkat tak hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T=∑ᵢ₌₁ʳφᵢ⊗wᵢ, citra peta Φ(T) termuat dalam rentangan{w₁,…,wᵣ}. Karena itu, Φ(T) berpangkat hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Tulis tensor sembarang sebagai T=∑ᵢ₌₁ʳφᵢ⊗wᵢ. Langkah 2: Dari Φ(T)(v)=∑ᵢ₌₁ʳφᵢ(v)wᵢ, simpulkan bahwa citranya termuat dalam rentangan{w₁,…,wᵣ}, yang berdimensi hingga. Langkah 3: Identitas pada V berdimensi tak hingga memiliki citra V, sehingga tidak termasuk citra Φ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang dengan basis e₁,e₂,…, pembatasan identitas ke rentangan{e₁,e₂,e₃} berperingkat tiga, sedangkan identitas pada seluruh ruang berperingkat tak hingga. Latihan: Tentukan peringkat pembatasan identitas pada rentangan{e₁,…,eₙ}. (Kunci: n.)</p>

  <h4>Batas Cakupan</h4>
  <p>V berdimensi tak hingga dan tensor yang digunakan berada dalam hasil kali tensor aljabar. Kesimpulan: citra kontraksi hanya terdiri dari peta berpangkat hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08A; Pemakai: B29-09A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products dan Tensor Spaces).</p>

</details>
</details>

<details>
<summary><h2>Bab 9: Bentuk bilinear dan perubahan basis</h2></summary>
<p><strong>Catatan:</strong> Bentuk bilinear b: V × V → k adalah tensor kovarian, bukan operator linear pada V tanpa identifikasi tambahan. Bab ini memakai medan k, ruang V berdimensi hingga, dan koordinat vektor kolom. Matriks bentuk berubah melalui kongruensi, bukan keserupaan operator.</p>

<details>
<summary><h3>A. Bentuk bilinear sebagai tensor dual</h3></summary>
<p><strong>Catatan:</strong> Identifikasi V* ⊗ V* ≅ Bil(V × V, k) berlaku melalui evaluasi kedua faktor dual pada kedua masukan. Koefisien tensor terhadap basis dual adalah nilai bentuk pada pasangan vektor basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merekonstruksi bentuk bilinear dari tensor dualnya dan menghitung nilai bentuk pada vektor umum.</p>
<h4>Poin bahasan</h4>
<p>• Menulis tensor β = ∑ᵢⱼ Bᵢⱼ εᵢ ⊗ εⱼ; • Mengevaluasi β pada dua vektor; • Membedakan tensor dual dari tensor pada V ⊗ V.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan (e₁, …, eₙ) basis V dan (ε₁, …, εₙ) basis dualnya, dengan εᵢ(eⱼ) = δᵢⱼ. Untuk bentuk b, tetapkan Bᵢⱼ = b(eᵢ, eⱼ). Tensor yang mewakili b ialah β = ∑ᵢⱼ Bᵢⱼ εᵢ ⊗ εⱼ. Jika x = ∑ᵢ xᵢeᵢ dan y = ∑ⱼ yⱼeⱼ, maka β(x, y) = ∑ᵢⱼ Bᵢⱼxᵢyⱼ = xᵀBy.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan basis, basis dual, dan matriks B dengan Bᵢⱼ = b(eᵢ, eⱼ). Langkah 2: Bentuk β = ∑ᵢⱼ Bᵢⱼ εᵢ ⊗ εⱼ. Langkah 3: Untuk koordinat x dan y, hitung β(x, y) = ∑ᵢⱼ Bᵢⱼxᵢyⱼ = xᵀBy.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B = [[1, 2], [0, 3]], β = ε₁ ⊗ ε₁ + 2ε₁ ⊗ ε₂ + 3ε₂ ⊗ ε₂. Jika x = (1, 2)ᵀ dan y = (3, 4)ᵀ, maka By = (11, 12)ᵀ dan xᵀBy = 11 + 24 = 35. Latihan: Hitung β(e₁, e₂), β(e₂, e₁), β(e₁, e₁), dan β(e₂, e₂). (Kunci: 2, 0, 1, 3.)</p>
<h4>Batas Cakupan</h4>
<p>Ruang berdimensi hingga dan koordinat terhadap basis yang dinyatakan digunakan sepanjang subbab ini. Identifikasi bentuk dengan tensor dual tidak mengidentifikasikannya dengan operator V → V tanpa pilihan identifikasi V ≅ V*.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-02A; Pemakai: B29-09B, B29-09C, B29-09D, B29-09E; Sumber: Kenneth M. Hoffman &amp; Ray Kunze, Linear Algebra, Ed. 2 (1971), Bab 10 (Bilinear Forms); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.2–§11.3).</p>
</details>

<details>
<summary><h3>B. Transformasi dua slot</h3></summary>
<p><strong>Catatan:</strong> Jika kolom koordinat lama memenuhi xlama = Pxbaru, pergantian basis yang sama pada kedua masukan mengubah matriks bentuk menjadi Bbaru = PᵀBP. Rumus ini berbeda dari perubahan matriks operator linear satu slot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan aturan kongruensi dengan menyubstitusikan koordinat kedua masukan bentuk secara langsung.</p>
<h4>Poin bahasan</h4>
<p>• Menyatakan koordinat lama melalui matriks perubahan basis P; • Menyubstitusikan kedua masukan; • Membedakan kongruensi dari keserupaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan kolom basis baru ditulis dalam basis lama sebagai kolom-kolom P. Untuk koordinat baru xbaru dan ybaru, koordinat lama ialah xlama = Pxbaru dan ylama = Pybaru. Karena b(x, y) = xᵀBy, matriks bentuk pada basis baru ialah PᵀBP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan hubungan koordinat xlama = Pxbaru dan ylama = Pybaru. Langkah 2: Substitusikan ke bentuk: xlamaᵀBylama = xbaruᵀPᵀBPybaru. Langkah 3: Baca matriks bentuk baru sebagai Bbaru = PᵀBP dan periksa entri-entri hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B = I₂ dan P = [[1, 1], [0, 1]], diperoleh PᵀBP = [[1, 1], [1, 2]]. Entri kanan bawah bernilai 2 karena kolom kedua P ialah (1, 1)ᵀ dan hasil kali terhadap I₂ ialah 1² + 1². Latihan: Hitung PᵀBP untuk B = [[1, 2], [0, 3]] dan P = [[1, 1], [0, 1]]. (Kunci: [[1, 3], [1, 6]].)</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk perubahan basis pada ruang yang sama dan koordinat kolom. Perubahan basis bentuk bilinear bukan aturan perubahan matriks operator linear.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-09A; Pemakai: B29-09C; Sumber: Kenneth M. Hoffman &amp; Ray Kunze, Linear Algebra, Ed. 2 (1971), Bab 10 (Bilinear Forms); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.2–§11.3).</p>
</details>

<details>
<summary><h3>C. Radikal kiri dan kanan</h3></summary>
<p><strong>Catatan:</strong> Dengan konvensi b(x, y) = xᵀBy, radikal kiri adalah {x ∈ V : Bᵀx = 0}, sedangkan radikal kanan adalah {y ∈ V : By = 0}. Keduanya dapat berbeda jika B tidak simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung radikal kiri dan kanan melalui kernel matriks yang sesuai serta menentukan apakah keduanya sama.</p>
<h4>Poin bahasan</h4>
<p>• Menafsirkan radikal sebagai kernel pemetaan ke ruang dual; • Menyelesaikan sistem Bᵀx = 0 dan By = 0; • Mengaitkan ketakdegeneratan dengan keterbalikan matriks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Radikal kiri terdiri atas x yang memenuhi b(x, y) = 0 untuk setiap y. Radikal kanan terdiri atas y yang memenuhi b(x, y) = 0 untuk setiap x. Bentuk takdegenerat jika kedua radikal hanya memuat vektor nol. Dalam dimensi hingga, hal ini setara dengan B dapat dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan konvensi b(x, y) = xᵀBy. Langkah 2: Selesaikan Bᵀx = 0 untuk radikal kiri dan By = 0 untuk radikal kanan. Langkah 3: Nyatakan setiap himpunan solusi sebagai subruang dan bandingkan keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B = [[0, 1], [0, 0]], persamaan Bᵀx = 0 memberi x₁ = 0, sehingga radikal kiri = span{e₂}. Persamaan By = 0 memberi y₂ = 0, sehingga radikal kanan = span{e₁}. Latihan: Tentukan kedua radikal untuk B = [[1, 0], [0, 0]]. (Kunci: radikal kiri = radikal kanan = span{e₂}.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan menggunakan koordinat kolom dan matriks B dari b(x, y) = xᵀBy. Kesetaraan ketakdegeneratan dengan keterbalikan memakai dimensi hingga.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-09A, B29-09B; Pemakai: B29-09D; Sumber: Kenneth M. Hoffman &amp; Ray Kunze, Linear Algebra, Ed. 2 (1971), Bab 10 (Bilinear Forms); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.2–§11.3).</p>
</details>

<details>
<summary><h3>D. Simetris dan bergantian</h3></summary>
<p><strong>Catatan:</strong> Bentuk simetris memenuhi b(x, y) = b(y, x), setara dengan Bᵀ = B. Bentuk bergantian memenuhi b(x, x) = 0 untuk setiap x. Bentuk bergantian selalu memenuhi Bᵀ = −B, tetapi kebalikannya memerlukan perhatian khusus pada karakteristik dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan bentuk simetris dari bentuk bergantian melalui identitas bentuk, matriks, dan nilai diagonal.</p>
<h4>Poin bahasan</h4>
<p>• Menguji Bᵀ = B untuk kesimetrian; • Menguji b(x, x) = 0 untuk sifat bergantian; • Memeriksa perbedaan kedua syarat pada karakteristik dua.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk simetris tidak berubah ketika kedua masukan ditukar. Bentuk bergantian bernilai nol saat kedua masukannya sama; akibatnya, b(x, y) = −b(y, x) dan Bᵀ = −B. Dalam basis, sifat bergantian juga mengharuskan Bᵢᵢ = 0. Pada karakteristik dua, Bᵀ = −B sama dengan Bᵀ = B, sehingga syarat diagonal tetap harus diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uji kesimetrian dengan memeriksa Bᵀ = B. Langkah 2: Uji sifat bergantian dengan memeriksa b(x, x) = 0 untuk semua x; dalam koordinat, pastikan Bᵢᵢ = 0 dan Bᵢⱼ + Bⱼᵢ = 0. Langkah 3: Pada karakteristik dua, jangan menyimpulkan sifat bergantian dari Bᵀ = −B saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di 𝔽₂, matriks I₂ simetris, tetapi b(e₁, e₁) = 1, sehingga bentuknya tidak bergantian. Latihan: Di ℚ, tentukan apakah B = [[0, 1], [−1, 0]] simetris atau bergantian. (Kunci: Tidak simetris; bergantian.)</p>
<h4>Batas Cakupan</h4>
<p>Uji sifat bergantian mencakup semua vektor, bukan hanya pertukaran dua masukan. Pada karakteristik dua, syarat diagonal nol tidak boleh dihilangkan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-09A; Pemakai: B29-09E; Sumber: Kenneth M. Hoffman &amp; Ray Kunze, Linear Algebra, Ed. 2 (1971), Bab 10 (Bilinear Forms); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.2–§11.3).</p>
</details>

<details>
<summary><h3>E. Transposisi bentuk</h3></summary>
<p><strong>Catatan:</strong> Transposisi bentuk menukar kedua masukannya. Jika 2 dapat dibalik di k, setiap bentuk terurai secara tunggal menjadi jumlah bagian simetris dan bagian simetrik miring. Rumus pembagian dua tidak berlaku ketika 2 tidak dapat dibalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membentuk transposisi, menghitung bagian simetris dan simetrik miring, serta mengenali syarat pembagian dua.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan bᵀ(x, y) = b(y, x); • Menukar kedua faktor dual; • Memeriksa penguraian saat 2 dapat dibalik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks bᵀ adalah Bᵀ. Jika 2 dapat dibalik di k, definisikan b₊ = (b + bᵀ)/2 dan b₋ = (b − bᵀ)/2. Maka b₊ simetris, b₋ simetrik miring, dan b = b₊ + b₋. Penguraian ini tidak menggunakan asumsi bahwa b₋ bergantian pada karakteristik dua.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk matriks transposisi Bᵀ. Langkah 2: Jika 2 dapat dibalik di k, hitung B₊ = (B + Bᵀ)/2 dan B₋ = (B − Bᵀ)/2. Langkah 3: Periksa B₊ᵀ = B₊, B₋ᵀ = −B₋, dan B = B₊ + B₋.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B = [[0, 1], [0, 0]] di ℚ, B₊ = [[0, 1/2], [1/2, 0]] dan B₋ = [[0, 1/2], [−1/2, 0]]. Jumlah keduanya adalah B. Latihan: Untuk B = [[2, 4], [0, 6]] di ℚ, hitung B₊ dan B₋. (Kunci: B₊ = [[2, 2], [2, 6]]; B₋ = [[0, 2], [−2, 0]].)</p>
<h4>Batas Cakupan</h4>
<p>Penguraian dengan pembagian dua berlaku hanya jika 2 dapat dibalik di k. Jangan gunakan rumus tersebut di karakteristik dua.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-09A, B29-09D; Pemakai: B29-10A; Sumber: Kenneth M. Hoffman &amp; Ray Kunze, Linear Algebra, Ed. 2 (1971), Bab 10 (Bilinear Forms); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.2–§11.3).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Aljabar tensor bergradasi</h2></summary>
<p><strong>Catatan:</strong> Aljabar tensor T(V)=⊕ᵣ≥₀ V⊗ʳ, dengan V⊗⁰=k dan perkalian berupa penggabungan. Jumlah langsung hanya memuat unsur dengan dukungan berhingga; bukan penyelesaian tensor.</p>

<details>
<summary><h3>A. Derajat nol dan satu</h3></summary>
<p><strong>Catatan:</strong> B29-10A berlaku untuk aljabar tensor yang menggunakan jumlah langsung pangkat tensor dan unsur dengan dukungan berhingga. Perkaliannya berupa penggabungan dan umumnya tidak komutatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan satuan dan vektor pembangkit serta menentukan derajat hasil kali tanpa menyamakannya dengan ruang asal.</p>

<h4>Poin bahasan</h4>
<p>• Mengenali 1∈k dan V⊂T(V); • membedakan derajat dari skalar; • menentukan derajat hasil kali.</p>

<h4>Definisi &amp; notasi</h4>
<p>Aljabar tensor T(V) adalah jumlah langsung semua pangkat tensor V. Medan k menjadi komponen derajat nol, V menjadi komponen derajat satu, dan penggabungan menjadi perkalian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tempatkan satuan 1 pada derajat nol dan vektor v pada derajat satu. Langkah 2: Untuk v,w∈V, tempatkan hasil kali v·w pada V⊗². Langkah 3: Jangan samakan v·w dengan vektor di V kecuali tersedia peta yang membenarkan identifikasi tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dua unsur berderajat satu, v dan w, menghasilkan v·w yang berderajat 1+1=2 dan berada di V⊗². Latihan: Tentukan derajat hasil kali tiga vektor dan ruang tempatnya berada. (Kunci: derajat 3; hasilnya berada di V⊗³.)</p>

<h4>Batas Cakupan</h4>
<p>Contoh memakai k=ℚ dan ruang berdimensi hingga. Aljabar tensor menggunakan jumlah langsung pangkat tensor, sehingga setiap unsurnya memiliki dukungan derajat berhingga. Perkalian berupa penggabungan dan tidak komutatif secara umum. Satuan berada di derajat nol.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-04D; Pemakai: B29-10B; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Spaces dan Graded Algebras).</p>
</details>

<details>
<summary><h3>B. Asosiativitas penggabungan</h3></summary>
<p><strong>Catatan:</strong> B29-10B berlaku untuk aljabar tensor dengan unsur yang memiliki dukungan derajat berhingga. Penggabungan mempertahankan urutan faktor.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan asosiativitas perkalian aljabar tensor untuk kata murni, lalu memperluasnya ke jumlah hingga kata.</p>

<h4>Poin bahasan</h4>
<p>• Memeriksa urutan faktor pada kata murni; • memperluas dengan bilinearitas; • menggunakan pengelompokan ulang tanpa mengubah urutan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Penggabungan menyusun faktor tensor secara berurutan. Dua pengelompokan dari tiga kata menghasilkan urutan faktor yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil kata u=v₁⊗…⊗vᵣ, v=w₁⊗…⊗wₛ, dan w=z₁⊗…⊗zₜ. Langkah 2: Bentuk (u·v)·w dan u·(v·w); keduanya menyusun daftar faktor v₁,…,vᵣ,w₁,…,wₛ,z₁,…,zₜ yang sama. Langkah 3: Perluas ke a=∑ᵢaᵢuᵢ, b=∑ⱼbⱼvⱼ, dan c=∑ₗcₗwₗ. Bilinearitas membuat kedua pengelompokan memiliki suku aᵢbⱼcₗuᵢvⱼwₗ yang sama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam T(ℚ²), (e₁e₂)e₁=e₁(e₂e₁)=e₁e₂e₁; koefisien kata tersebut pada kedua sisi adalah 1. Latihan: Untuk a=e₁+e₂, hitung (a·e₁)·e₂ dan a·(e₁·e₂). (Kunci: keduanya e₁e₁e₂+e₂e₁e₂.)</p>

<h4>Batas Cakupan</h4>
<p>Asosiativitas dibuktikan untuk penggabungan kata murni dan perluasan bilinear ke jumlah hingga. Hasil ini tidak otomatis berlaku pada struktur lain tanpa bukti tambahan.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-10A; Pemakai: B29-10C, B29-10D, B29-11A, B29-13A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Spaces dan Graded Algebras).</p>
</details>

<details>
<summary><h3>C. Peta aljabar universal</h3></summary>
<p><strong>Catatan:</strong> B29-10C menyatakan sifat universal aljabar tensor untuk aljabar bersatuan di atas medan yang sama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membangun homomorfisme aljabar bersatuan dari peta linear pada ruang pembangkit serta membuktikan keunikannya.</p>

<h4>Poin bahasan</h4>
<p>• Memperluas f:V→A ke hasil kali citra faktor; • memeriksa kesesuaian dengan perkalian; • membuktikan keunikan dari sifat pembangkit V.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk peta linear f:V→A, dengan A aljabar bersatuan, sifat universal T(V) memberikan homomorfisme aljabar bersatuan tunggal yang membatasi diri menjadi f pada V. Pada tensor murni, peta itu mengirim v₁⊗…⊗vᵣ ke f(v₁)·…·f(vᵣ).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pada derajat nol, kirim skalar λ ke λ1<sub>A</sub>; pada derajat r, kirim v₁⊗…⊗vᵣ ke f(v₁)·…·f(vᵣ). Langkah 2: Perluas secara linear pada tiap derajat dan jumlahkan untuk setiap unsur berdukungan berhingga. Langkah 3: Gunakan penggabungan untuk memeriksa bahwa peta mempertahankan perkalian; keunikannya mengikuti karena T(V) dibangkitkan oleh V dan satuan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika f(e₁)=2X, citra e₁e₁ adalah (2X)(2X)=4X², sedangkan citra satuan adalah 1<sub>A</sub>. Latihan: Jika f(e₁)=X dan f(e₂)=Y, tentukan citra e₁e₂. (Kunci: XY.)</p>

<h4>Batas Cakupan</h4>
<p>A adalah aljabar bersatuan di atas medan k dan f adalah peta k-linear. Perluasan didefinisikan pada jumlah langsung, bukan pada penyelesaian tensor.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-04D, B29-10B; Pemakai: B29-10E, B29-11B; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Spaces dan Graded Algebras).</p>
</details>

<details>
<summary><h3>D. Ketakkomutatifan umum</h3></summary>
<p><strong>Catatan:</strong> B29-10D menunjukkan bahwa urutan faktor dalam aljabar tensor umumnya tidak dapat ditukar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi komutator tak nol menggunakan fungsional koefisien dan vektor bebas linear.</p>

<h4>Poin bahasan</h4>
<p>• Menggunakan basis tensor derajat dua; • membedakan e₁e₂ dan e₂e₁; • menunjukkan komutator tak nol.</p>

<h4>Definisi &amp; notasi</h4>
<p>Aljabar tensor mempertahankan urutan faktor. Jika e₁ dan e₂ bebas linear, kata e₁e₂ dan e₂e₁ merupakan unsur berbeda pada V⊗².</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil vektor bebas linear e₁,e₂ dan fungsional dual ε₁,ε₂ dengan εᵢ(eⱼ)=δᵢⱼ. Langkah 2: Terapkan ε₁⊗ε₂ pada e₁⊗e₂−e₂⊗e₁. Langkah 3: Nilainya 1−0=1, sehingga komutator tersebut tidak nol.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Fungsional ε₁⊗ε₂ memberi nilai 1 pada e₁e₂ dan 0 pada e₂e₁; karena itu ε₁⊗ε₂(e₁e₂−e₂e₁)=1. Latihan: Hitung nilai ε₂⊗ε₁ pada e₁e₂−e₂e₁. (Kunci: −1.)</p>

<h4>Batas Cakupan</h4>
<p>Kesimpulan ketakkomutatifan ini mensyaratkan adanya dua vektor bebas linear. Untuk ruang berdimensi satu, contoh tersebut tidak berlaku.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-10B; Pemakai: B29-10E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Spaces dan Graded Algebras).</p>
</details>

<details>
<summary><h3>E. Peta bergradasi</h3></summary>
<p><strong>Catatan:</strong> Peta linear f:V→W menginduksi homomorfisme aljabar bergradasi T(f):T(V)→T(W), dengan mempertahankan setiap derajat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa peta terinduksi mempertahankan derajat, perkalian, dan satuan.</p>

<h4>Poin bahasan</h4>
<p>• Memperluas f ke T(f); • memeriksa tiap derajat; • membedakan ideal homogen dari ideal sembarang.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pada derajat r, peta terinduksi bekerja dengan menerapkan f pada setiap faktor tensor. Pada derajat nol, peta tersebut merupakan identitas medan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan Fᵣ(v₁⊗…⊗vᵣ)=f(v₁)⊗…⊗f(vᵣ) dan F₀=id<sub>k</sub>. Langkah 2: Jumlahkan Fᵣ pada unsur dengan dukungan derajat berhingga untuk memperoleh T(f). Langkah 3: Pada tensor murni, periksa Fᵣ₊ₛ(u·v)=Fᵣ(u)·Fₛ(v); perluasan linear memberi T(f)(ab)=T(f)(a)·T(f)(b) dan T(f)(1)=1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika f(e₁)=2w₁+3w₂, maka T(f)(e₁e₁) memuat suku 4w₁w₁, sebab koefisiennya 2·2=4. Latihan: Jika f(e₁)=w₁ dan f(e₂)=2w₂, tentukan T(f)(e₁e₂). (Kunci: 2w₁w₂, berderajat 2.)</p>

<h4>Batas Cakupan</h4>
<p>Peta f adalah linear atas medan yang sama. Sifat mempertahankan derajat berlaku karena setiap faktor pada tensor derajat r dipetakan ke W, sehingga hasilnya tetap berderajat r.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-10C; Pemakai: B29-11A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Spaces dan Graded Algebras).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Aljabar simetrik sebagai pembanding</h2></summary>
  <p><strong>Catatan:</strong> Komutativitas dipaksakan melalui ideal, bukan melalui pembagian dengan faktorial. Definisi bab: S(V) = T(V)/J, dengan J ideal yang dibangkitkan oleh vw − wv; Sʳ(V) adalah komponen berderajat r. Medan dasar dapat berupa medan apa pun. Simetrisasi ternormalisasi hanya berlaku jika r! dapat dibalik di k.</p>

  <details>
  <summary><h3>A. Relasi simetris</h3></summary>
  <p><strong>Catatan:</strong> B29-11A membahas hasil bagi komutatif S(V). Simetrisasi ternormalisasi hanya berlaku jika faktorial derajatnya dapat dibalik di k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk monomial terurut dari relasi pertukaran tanpa menyamakan hasil bagi dengan ruang tensor semula.</p>

  <h4>Poin bahasan</h4>
  <p>• Menurunkan relasi uv = vu pada hasil bagi; • Mengurutkan kata; • Menunjukkan bahwa monomial terurut merentang Sʳ(V).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar simetrik adalah hasil bagi aljabar tensor T(V) oleh ideal J yang dibangkitkan oleh semua vw − wv. Karena itu, kata yang berbeda hanya dalam urutan faktor memiliki citra yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Dalam hasil bagi, tukar dua faktor bersebelahan dengan memakai uv = vu. Langkah 2: Ulangi pertukaran hingga faktor tersusun menurut urutan basis; banyaknya inversi berkurang pada setiap pertukaran yang diperlukan. Langkah 3: Simpulkan bahwa monomial basis yang terurut merentang Sʳ(V).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam S(V), kelas e₂e₁ − e₁e₂ sama dengan nol karena e₂e₁ = e₁e₂. Latihan: Urutkan e₃e₁e₂ dan tentukan banyak pertukaran bersebelahan minimum. (Kunci: e₁e₂e₃; 2 pertukaran.)</p>

  <h4>Batas Cakupan</h4>
  <p>Medan dasar k; ruang V berdimensi hingga untuk pembahasan basis. Aljabar simetrik tetap terdefinisi pada setiap karakteristik. Simetrisasi ternormalisasi hanya digunakan jika faktorial derajat dapat dibalik di k.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10B; Pemakai: B29-11B, B29-11D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>B. Model polinomial</h3></summary>
  <p><strong>Catatan:</strong> B29-11B mengidentifikasi aljabar simetrik dengan aljabar polinomial setelah basis ruang pembangkit dipilih. Simetrisasi ternormalisasi tetap memerlukan faktorial derajat yang dapat dibalik di k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan isomorfisme antara aljabar simetrik dan aljabar polinomial melalui dua homomorfisme yang saling invers.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengirim eᵢ ke Xᵢ; • Menentukan peta balik; • Membuktikan bahwa monomial polinomial bebas linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika e₁, …, eₙ adalah basis V, maka model polinomial mengirim setiap eᵢ ke variabel komutatif Xᵢ. Monomial dalam variabel tersebut berkorespondensi dengan kelas kata tensor terurut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Definisikan homomorfisme T(V) → k[X₁, …, Xₙ] dengan mengirim eᵢ ke Xᵢ. Langkah 2: Karena citra vw − wv nol, peta ini turun menjadi homomorfisme S(V) → k[X₁, …, Xₙ]. Langkah 3: Definisikan peta balik dengan Xᵢ ↦ [eᵢ]; kedua komposisi adalah identitas pada pembangkit, sehingga kedua aljabar isomorfik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Polinomial X² + 2XY pada titik X = 2, Y = 3 bernilai 2² + 2·2·3 = 16. Latihan: Hitung nilai X² + 2XY pada titik (−1, 4). (Kunci: −7.)</p>

  <h4>Batas Cakupan</h4>
  <p>Model ini menggunakan basis berhingga e₁, …, eₙ dan variabel komutatif yang bersesuaian. Kesimpulan berlaku untuk aljabar simetrik atas medan k, tanpa mengandaikan bahwa faktorial dapat dibalik.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10C, B29-11A; Pemakai: B29-11C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>C. Dimensi komponen simetris</h3></summary>
  <p><strong>Catatan:</strong> B29-11C menghitung dimensi komponen homogen aljabar simetrik dengan menghitung monomial yang derajat totalnya r.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi komponen simetris dan menangani secara terpisah kasus ruang pembangkit berdimensi nol.</p>

  <h4>Poin bahasan</h4>
  <p>• Menghitung eksponen tak negatif yang jumlahnya r; • Menggunakan rumus dim Sʳ(kⁿ) = binomial(n + r − 1, r) untuk n ≥ 1; • Menentukan kasus n = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen homogen Sʳ(kⁿ) memiliki basis monomial X₁ᵃ¹…Xₙᵃⁿ dengan aᵢ tak negatif dan jumlah eksponen r. Banyaknya monomial sama dengan banyaknya komposisi lemah r ke n bagian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pasangkan setiap monomial X₁ᵃ¹…Xₙᵃⁿ dengan n eksponen tak negatif yang jumlahnya r. Langkah 2: Untuk n ≥ 1, hitung banyaknya pasangan tersebut dengan binomial(n + r − 1, r). Langkah 3: Jika n = 0, dimensi S⁰(k⁰) adalah 1 dan dimensi Sʳ(k⁰) adalah 0 untuk r &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dim V = 2 dan r = 3, terdapat binomial(4, 3) = 4 monomial: X₁³, X₁²X₂, X₁X₂², X₂³. Latihan: Daftarkan komposisi lemah 3 ke dua bagian dan monomial yang bersesuaian. (Kunci: (3, 0), (2, 1), (1, 2), (0, 3); X₁³, X₁²X₂, X₁X₂², X₂³.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk ruang berdimensi hingga n dan derajat r tak negatif. Kasus n = 0 ditangani terpisah agar rumus kombinatorial tidak diterapkan di luar syaratnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-11B; Pemakai: B29-11D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>D. Simetrisasi dengan syarat terbatas</h3></summary>
  <p><strong>Catatan:</strong> Operator simetrisasi ternormalisasi hanya terdefinisi jika r! dapat dibalik di k. Hasil bagi aljabar simetrik sendiri tetap terdefinisi pada setiap karakteristik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa idempotensi operator simetrisasi dan menjelaskan kapan normalisasi dengan faktorial tidak tersedia.</p>

  <h4>Poin bahasan</h4>
  <p>• Merata-ratakan permutasi faktor jika r! dapat dibalik; • Memeriksa sifat proyeksi; • Mengenali karakteristik yang membagi r! sebagai penghalang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika r! dapat dibalik di k, operator Eᵣ pada V⊗ʳ didefinisikan dengan merata-ratakan semua permutasi faktor: Eᵣ(t) = (1/r!)∑σ∈Sᵣ σ(t). Citra operator ini terdiri atas tensor yang tetap terhadap setiap permutasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Definisikan Eᵣ dengan rumus rata-rata hanya jika r! dapat dibalik di k. Langkah 2: Kelompokkan kembali suku-suku penjumlahan menurut permutasi untuk memperoleh Eᵣ² = Eᵣ dan Eᵣσ = Eᵣ. Langkah 3: Simpulkan bahwa Eᵣ mematikan perbedaan tensor yang dihasilkan oleh pertukaran faktor dan memberi wakil simetris bagi kelas hasil bagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di atas ℚ, E₂(e₁⊗e₂) = ½(e₁⊗e₂ + e₂⊗e₁), dan E₂²(e₁⊗e₂) = E₂(e₁⊗e₂). Latihan: Hitung E₂(e₂⊗e₁) di atas ℚ. (Kunci: ½(e₂⊗e₁ + e₁⊗e₂).)</p>

  <h4>Batas Cakupan</h4>
  <p>Operator Eᵣ memerlukan r! yang dapat dibalik di k. Jika karakteristik k membagi r!, rumus rata-rata tersebut tidak berlaku; aljabar simetrik sebagai hasil bagi tetap terdefinisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-11A; Pemakai: B29-11E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>E. Aljabar simetrik bukan aljabar eksterior</h3></summary>
  <p><strong>Catatan:</strong> Aljabar simetrik memaksakan komutativitas, sedangkan aljabar eksterior memaksakan kuadrat setiap vektor bernilai nol. Kedua relasi tersebut umumnya menghasilkan komponen homogen yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan relasi simetris dan eksterior melalui kuadrat vektor serta dimensi komponen homogen.</p>

  <h4>Poin bahasan</h4>
  <p>• Membandingkan relasi kuadrat vektor pada kedua hasil bagi; • Menghitung dimensi komponen berderajat dua; • Menjelaskan perbedaan kedua konstruksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar simetrik memaksakan uv = vu. Aljabar eksterior memaksakan v² = 0 untuk setiap v; akibatnya uv + vu = 0. Notasi komponen berderajat dua: S²(V) dan Λ²V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Untuk V = ℚ² dengan basis e₁, e₂, gunakan relasi simetris untuk memperoleh basis S²(V), yaitu e₁², e₁e₂, e₂². Langkah 2: Dalam aljabar eksterior, e₁² = e₂² = 0 dan e₂e₁ = −e₁e₂, sehingga basis Λ²V hanya e₁∧e₂. Langkah 3: Bandingkan dimensi kedua komponen untuk memperoleh selisihnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk V = ℚ², dim S²(V) = 3 dan dim Λ²V = 1; selisih dimensinya 3 − 1 = 2. Latihan: Hitung citra (e₁ + e₂)² di S²(V) dan Λ²V. (Kunci: Di S²(V), e₁² + 2e₁e₂ + e₂²; di Λ²V, 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan dimensi dan contoh menggunakan V = ℚ². Kedua aljabar dapat didefinisikan pada karakteristik dua, tetapi hubungan uv + vu = 0 tidak mengharuskan uv = −vu berbeda dari uv = vu dalam karakteristik tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-11A; Pemakai: B29-12A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>

</details>
</details>

<details>
<summary><h2>Bab 12: Bentuk Multilinear Bergantian</h2></summary>
  <p><strong>Catatan:</strong> Relasi v ∧ v = 0 mengikuti definisi bentuk bergantian, termasuk pada karakteristik dua. Bentuk a: Vʳ → U disebut bergantian jika nilainya nol setiap kali dua argumennya sama; aturan tanda permutasi diturunkan dari syarat ini. Bab ini tidak menyamakan sifat bergantian dengan sifat simetrik miring pada karakteristik dua.</p>

  <details>
  <summary><h3>A. Dua argumen sama</h3></summary>
  <p><strong>Catatan:</strong> B29-12A (Dua argumen sama) dibatasi pada syarat diagonal nol. Sifat bergantian didefinisikan melalui syarat tersebut; identitas tanda dapat diturunkan tanpa membagi dengan 2, termasuk pada karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan syarat diagonal nol untuk menghapus suku dengan indeks berulang tanpa membagi dengan 2.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan definisi bentuk bergantian; • menguji masukan dengan dua slot sama; • mengembangkan nilai bentuk pada vektor basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk multilinear a: Vʳ → U disebut bergantian jika a(v₁, …, vᵣ) = 0 setiap kali vᵢ = vⱼ untuk suatu i ≠ j. Jika semua slot selain dua slot tersebut ditetapkan, syarat diagonal nol tetap berlaku pada kedua slot itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Ambil bentuk bergantian a: Vʳ → U dan masukan (v₁, …, vᵣ) dengan vᵢ = vⱼ untuk i ≠ j. Menurut definisi, a(v₁, …, vᵣ) = 0; tidak diperlukan pembagian dengan skalar 2. Langkah 2: Untuk setiap vₖ, tulis vₖ = ∑ⱼ cₖⱼeⱼ, lalu kembangkan a(v₁, …, vᵣ) menggunakan multilinearitas. Langkah 3: Hapus setiap suku yang memuat dua indeks basis sama, sebab dua argumennya sama dan nilainya nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Determinan dengan dua kolom sama, masing-masing (1, 2)ᵀ, bernilai 1 · 2 − 2 · 1 = 0. Ini sesuai dengan syarat bahwa bentuk bergantian bernilai nol ketika dua argumennya sama. Latihan: Dalam pengembangan bentuk bergantian tiga argumen pada basis, berapa nilai suku yang indeks basisnya (1, 2, 1)? (Kunci: 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh numerik menggunakan medan ℚ dan ruang berdimensi hingga. Definisi bentuk bergantian berlaku pada medan dengan karakteristik apa pun; syarat diagonal nol menjadi dasar penghapusan suku berindeks berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-01C; Pemakai: B29-12B dan B29-12D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Special Multilinear Maps dan Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>B. Aturan pertukaran dari polarisasi</h3></summary>
  <p><strong>Catatan:</strong> B29-12B (Aturan pertukaran dari polarisasi) menurunkan perubahan tanda dari syarat diagonal nol. Pembuktian berlaku pada semua karakteristik dan tidak membagi dengan 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan aturan perubahan tanda ketika dua argumen bentuk bergantian dipertukarkan.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengevaluasi dua slot yang berisi u + v; • mengembangkan empat suku; • memperoleh aturan pertukaran tanda tanpa pembagian dengan 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan semua slot selain slot ke-i dan ke-j ditetapkan, masukkan u + v pada kedua slot tersebut. Nilai bentuk bergantian adalah nol karena kedua argumen itu sama. Pengembangan menggunakan multilinearitas menghasilkan dua suku diagonal dan dua suku silang; kedua suku diagonal bernilai nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Gunakan sifat bergantian untuk menyatakan a(…, u + v, …, u + v, …) = 0. Langkah 2: Kembangkan dengan multilinearitas; dua suku diagonal, yang memuat a(…, u, …, u, …) dan a(…, v, …, v, …), bernilai nol. Langkah 3: Dua suku silang yang tersisa berjumlah nol, sehingga a(…, u, …, v, …) = −a(…, v, …, u, …). Kesimpulan ini tidak memerlukan pembagian dengan 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk bentuk determinan dua argumen dengan a(e₁, e₂) = 1, aturan pertukaran memberi a(e₂, e₁) = −1; maka a(e₁, e₂) + a(e₂, e₁) = 1 − 1 = 0. Latihan: Jika a(u, v) = 5 dan a bergantian, tentukan a(v, u). (Kunci: −5.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan pertukaran diturunkan untuk bentuk multilinear bergantian. Pembuktian menggunakan syarat diagonal nol dan multilinearitas, bukan asumsi bahwa sifat simetrik miring saja mengakibatkan sifat bergantian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12A; Pemakai: B29-12C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Special Multilinear Maps dan Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>C. Indeks basis berulang</h3></summary>
  <p><strong>Catatan:</strong> B29-12C (Indeks basis berulang) menggunakan aturan pertukaran dari B29-12B untuk mendekatkan dua argumen basis yang sama. Syarat diagonal nol, bukan aturan tanda saja, yang memastikan nilainya nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suku berindeks basis berulang bernilai nol dengan menggabungkan aturan pertukaran dan syarat diagonal.</p>

  <h4>Poin bahasan</h4>
  <p>• Memindahkan argumen melalui pertukaran bersebelahan; • mendekatkan dua indeks yang sama; • menerapkan syarat diagonal nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam a(eᵢ₁, …, eᵢᵣ), andaikan iₚ = i_q untuk p &lt; q. Pertukaran bersebelahan membawa kedua argumen yang sama hingga berdekatan. Setiap pertukaran mengubah tanda menurut B29-12B; setelah kedua argumen sama bersebelahan, sifat bergantian memberi nilai nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Temukan pasangan iₚ = i_q dengan p &lt; q pada a(eᵢ₁, …, eᵢᵣ). Langkah 2: Tukarkan argumen bersebelahan untuk memindahkan eᵢq ke posisi tepat setelah eᵢp. Jumlah pertukarannya q − p − 1, sehingga faktor tandanya (−1)^(q − p − 1). Langkah 3: Setelah kedua argumen sama bersebelahan, nilai bentuk adalah nol; karena itu nilai semula juga nol, termasuk pada karakteristik dua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a(e₂, e₁, e₂), pertukaran argumen pertama dan kedua menghasilkan −a(e₁, e₂, e₂). Dua argumen terakhir sama, sehingga a(e₁, e₂, e₂) = 0 dan a(e₂, e₁, e₂) = 0. Latihan: Untuk a(e₁, e₃, e₂, e₃), berapa nilai bentuk jika a bergantian? (Kunci: 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku untuk evaluasi bentuk bergantian pada vektor basis. Faktor tanda menjelaskan perubahan nilai selama pertukaran, sedangkan nilai nol berasal dari dua argumen sama.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12B; Pemakai: B29-12E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Special Multilinear Maps dan Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>D. Contoh penyangkal pada karakteristik dua</h3></summary>
  <p><strong>Catatan:</strong> B29-12D (Contoh penyangkal pada karakteristik dua) membedakan sifat simetrik miring dari sifat bergantian. Pada karakteristik dua, persamaan perubahan tanda saja tidak menjamin nilai diagonal nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membantah penyamaan sifat simetrik miring dengan sifat bergantian pada karakteristik dua.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan medan 𝔽₂; • memeriksa persamaan b(x, y) = −b(y, x); • membandingkannya dengan syarat diagonal nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan b: 𝔽₂ × 𝔽₂ → 𝔽₂ dengan b(x, y) = xy. Pada 𝔽₂ berlaku −1 = 1, sehingga −b(y, x) = b(y, x) = xy = b(x, y). Namun, sifat bergantian mensyaratkan b(x, x) = 0 untuk setiap x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Periksa bilinearitas b(x, y) = xy terhadap setiap argumen. Langkah 2: Karena −1 = 1 pada 𝔽₂ dan xy = yx, simpulkan bahwa b(x, y) = −b(y, x). Langkah 3: Evaluasi b(1, 1) = 1 · 1 = 1. Nilai diagonal ini tidak nol, sehingga b tidak bergantian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk b(x, y) = xy pada 𝔽₂, tabel nilainya adalah b(0, 0) = 0, b(0, 1) = 0, b(1, 0) = 0, dan b(1, 1) = 1. Bentuk ini bilinear dan memenuhi b(x, y) = −b(y, x), tetapi tidak bergantian. Latihan: Berapa banyak pasangan (x, y) ∈ 𝔽₂ × 𝔽₂ yang memenuhi b(x, y) = 1? (Kunci: 1 pasangan, yaitu (1, 1).)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh penyangkal ini hanya memerlukan medan 𝔽₂. Contoh tersebut menunjukkan bahwa persamaan simetrik miring tidak dapat menggantikan definisi bergantian ketika karakteristik medan adalah dua.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12A; Pemakai: B29-18C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Special Multilinear Maps dan Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>E. Pemfaktoran bentuk bergantian</h3></summary>
  <p><strong>Catatan:</strong> B29-12E (Pemfaktoran bentuk bergantian) menghubungkan bentuk multilinear bergantian dengan aljabar eksterior. Nilai pada vektor basis dengan indeks meningkat menentukan bentuk secara tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi bentuk bergantian dari nilai pada vektor basis berindeks meningkat dan memfaktorkannya melalui hasil kali baji.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengembangkan nilai dengan multilinearitas; • menghapus indeks berulang; • mengurutkan indeks dengan aturan tanda; • membangun peta linear pada aljabar eksterior.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis (e₁, …, eₙ), tetapkan aᵢ₁,…,ᵢᵣ = a(eᵢ₁, …, eᵢᵣ) ketika i₁ &lt; … &lt; iᵣ. Nilai dengan indeks berulang adalah nol; nilai dengan indeks berbeda ditentukan oleh koefisien tanda permutasi dari nilai yang indeksnya meningkat. Karena itu, nilai pada indeks meningkat menentukan peta linear A: ΛʳV → k melalui A(eᵢ₁ ∧ … ∧ eᵢᵣ) = a(eᵢ₁, …, eᵢᵣ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Tulis vₖ = ∑ⱼ cₖⱼeⱼ untuk setiap argumen, lalu kembangkan a(v₁, …, vᵣ) = ∑ⱼ₁,…,ⱼᵣ c₁ⱼ₁…cᵣⱼᵣa(eⱼ₁, …, eⱼᵣ). Langkah 2: Hapus suku berindeks berulang; urutkan indeks yang tersisa dengan pertukaran bersebelahan dan sertakan faktor tanda untuk setiap pertukaran. Langkah 3: Tetapkan A(eᵢ₁ ∧ … ∧ eᵢᵣ) = a(eᵢ₁, …, eᵢᵣ) untuk i₁ &lt; … &lt; iᵣ dan perluas secara linear. Dengan demikian, a(v₁, …, vᵣ) = A(v₁ ∧ … ∧ vᵣ); nilai basis yang ditetapkan menentukan A secara tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan a bergantian dan a(e₁, e₂) = 2, a(e₁, e₃) = −1, serta a(e₂, e₃) = 4. Dengan multilinearitas, a(e₁ + e₂, e₃) = a(e₁, e₃) + a(e₂, e₃) = −1 + 4 = 3. Latihan: Dengan nilai yang sama, hitung a(e₂ + e₃, e₁ − e₂). (Kunci: 3.)</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi dijelaskan untuk ruang berdimensi hingga dengan basis tetap. Nilai pada indeks meningkat menentukan peta secara tunggal; identitas diagonal nol dan aturan tanda tetap berlaku pada karakteristik apa pun.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D dan B29-12C; Pemakai: B29-13C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Special Multilinear Maps dan Symmetric and Antisymmetric Tensors).</p>

</details>
</details>

<details>
<summary><h2>Bab 13: Aljabar eksterior dari ideal kuadrat</h2></summary>
  <p><strong>Catatan:</strong> Hasil bagi ini memaksakan kuadrat setiap vektor bernilai nol, bukan hanya kuadrat vektor basis. Definisi: Λ(V) = T(V)/I, dengan I dibangkitkan oleh semua v² dan hasil kali baji ditulis ∧; ΛʳV menyatakan komponen berderajat r. Relasi kuadrat tetap diperlukan dalam karakteristik dua.</p>

  <details>
  <summary><h3>A. Ideal diagonal</h3></summary>
  <p><strong>Catatan:</strong> B29-13A menetapkan Λ(V) = T(V)/I, dengan I dibangkitkan oleh semua v² untuk v ∈ V. Relasi diagonal ini juga diperlukan dalam karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa relasi kuadrat menghasilkan ideal homogen dan bahwa perkalian bergradasi terdefinisi pada hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• Membentuk ideal dua sisi yang dibangkitkan oleh semua v². • Memeriksa kehomogenan relasi. • Mendefinisikan aljabar hasil bagi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal diagonal I dalam aljabar tensor T(V) dibangkitkan oleh kuadrat semua vektor. Setiap pembangkit berada pada derajat dua, sehingga I homogen dan Λ(V) = T(V)/I bergradasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Untuk setiap v ∈ V, v² berada pada derajat dua di T(V). Langkah 2: Ideal dua sisi I yang dibangkitkan oleh unsur-unsur homogen ini juga homogen. Langkah 3: Bentuk Λ(V) = T(V)/I; perkalian asosiatif T(V) turun ke hasil bagi, dan setiap kelas v memenuhi v² = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk vektor basis e₁, kelas e₁² = 0 di Λ(V), sebab e₁² ∈ I. Latihan: Tentukan kelas e₂² di Λ(V). (Kunci: 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Medan skalar k dan ruang V berdimensi hingga, kecuali pada konstruksi ruang bebas. Definisi Λ(V) = T(V)/I berlaku dengan I dibangkitkan oleh semua v²; relasi diagonal tetap diperlukan dalam karakteristik dua. Semua peta yang digunakan linear atas k.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10B; Pemakai: B29-13B, B29-13C, B29-13E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Graded Algebras dan Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>B. Relasi silang aljabar eksterior</h3></summary>
  <p><strong>Catatan:</strong> B29-13B menurunkan relasi silang dari relasi kuadrat dalam Λ(V) = T(V)/I, dengan I dibangkitkan oleh semua v². Penurunan ini tidak memerlukan pembagian dengan 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan antikomutativitas hasil kali baji dari relasi kuadrat, termasuk dalam karakteristik dua.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengembangkan (u + v)² − u² − v². • Menurunkan u∧v + v∧u = 0. • Tidak membagi dengan 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk u, v ∈ V, relasi silang diperoleh dengan mengembangkan kuadrat jumlahnya dan menggunakan relasi u² = v² = (u + v)² = 0 di Λ(V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Kembangkan (u + v)² = u² + uv + vu + v² di T(V). Langkah 2: Karena u², v², dan (u + v)² berada dalam I, citra uv + vu di Λ(V) bernilai nol. Langkah 3: Dengan demikian, u∧v = −v∧u; kesimpulan ini berlaku juga dalam karakteristik dua tanpa membagi dengan 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk vektor basis e₁ dan e₂, (e₁ + e₂)² = 0 serta e₁² = e₂² = 0 menghasilkan e₁∧e₂ + e₂∧e₁ = 0. Latihan: Nyatakan e₂∧e₁ dalam fungsi e₁∧e₂. (Kunci: e₂∧e₁ = −e₁∧e₂; dalam karakteristik dua, −e₁∧e₂ = e₁∧e₂.)</p>

  <h4>Batas Cakupan</h4>
  <p>Relasi silang diturunkan hanya dari relasi kuadrat di Λ(V). Kesimpulan berlaku dalam semua karakteristik dan tidak menyatakan bahwa hasil kali baji selalu simetris sebagai struktur aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-13A; Pemakai: B29-13C, B29-14A, B29-18C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Graded Algebras dan Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>C. Aljabar universal untuk pemetaan bergantian</h3></summary>
  <p><strong>Catatan:</strong> B29-13C menggunakan sifat universal Λ(V) = T(V)/I, dengan I dibangkitkan oleh semua v². Peta linear f: V → A turun ke homomorfisme aljabar jika f(v)² = 0 untuk setiap v ∈ V.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat kuadrat pada citra sebelum membentuk homomorfisme dari aljabar eksterior.</p>

  <h4>Poin bahasan</h4>
  <p>• Memperluas peta linear f: V → A ke T(V). • Memastikan ideal I masuk ke dalam kernel. • Membentuk faktorisasi yang tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat universal Λ(V) menyatakan bahwa peta linear f: V → A yang memenuhi f(v)² = 0 untuk semua v ∈ V meluas secara tunggal menjadi homomorfisme aljabar Λ(V) → A, dengan A aljabar bersatuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Perluas f menjadi homomorfisme T(f): T(V) → A. Langkah 2: Untuk setiap v ∈ V, T(f)(v²) = f(v)² = 0, sehingga I ⊆ ker T(f). Langkah 3: Bentuk homomorfisme Λ(V) → A yang diinduksi oleh T(f); keunikannya mengikuti fakta bahwa Λ(V) dibangkitkan oleh kelas-kelas v ∈ V dan unsur satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil A = M₂(ℚ) dan peta linear f: ℚ² → M₂(ℚ) dengan f(x, y) = [[0, x + 2y], [0, 0]]. Karena f(x, y)² = 0 untuk semua (x, y) ∈ ℚ², sifat universal memberi homomorfisme aljabar F: Λ(ℚ²) → M₂(ℚ) dengan F(1) = I₂, F(e₁) = [[0, 1], [0, 0]], F(e₂) = [[0, 2], [0, 0]], dan F(e₁ ∧ e₂) = F(e₁)F(e₂) = 0. Latihan: Untuk g: ℚ → ℚ[X]/(X²) dengan g(c) = cX̄, periksa g(c)² = 0 lalu tentukan citra G(2 + 3e₁) di Λ(ℚ) → ℚ[X]/(X²). (Kunci: g(c)² = c²X̄² = 0, dan G(2 + 3e₁) = 2 + 3X̄.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pemetaan linear ke aljabar bersatuan A yang memenuhi f(v)² = 0 untuk setiap v ∈ V. Syarat tersebut menjamin ideal I masuk ke dalam kernel; tidak digunakan generalisasi ke syarat lain tanpa bukti.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12E, B29-13A; Pemakai: B29-13D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Graded Algebras dan Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>D. Fungtorialitas aljabar eksterior</h3></summary>
  <p><strong>Catatan:</strong> B29-13D menginduksi peta pada aljabar eksterior dari setiap transformasi linear f: V → W. Peta ini terdefinisi karena f mengirim kuadrat v² ke kuadrat f(v).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa peta aljabar eksterior terdefinisi pada kelas hasil bagi serta mempertahankan komposisi dan derajat.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengirim v₁∧⋯∧vᵣ ke f(v₁)∧⋯∧f(vᵣ). • Memeriksa citra ideal kuadrat. • Mempertahankan komposisi peta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta linear f: V → W, peta aljabar tensor T(f) mengirim v² ke f(v)². Karena itu, T(f) mengirim ideal kuadrat domain ke ideal kuadrat kodomain dan menginduksi peta Λ(f): Λ(V) → Λ(W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Bentuk T(f): T(V) → T(W) dengan mengirim setiap v ∈ V ke f(v). Langkah 2: Periksa bahwa T(f)(v²) = f(v)², sehingga T(f) mengirim ideal kuadrat ke ideal kuadrat. Langkah 3: Turunkan peta Λ(f): Λ(V) → Λ(W); peta ini mempertahankan derajat dan memenuhi Λ(g ∘ f) = Λ(g) ∘ Λ(f).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan f: ℚ³ → ℚ² adalah proyeksi dengan f(e₁) = e₁, f(e₂) = e₂, dan f(e₃) = 0. Maka Λ²f(e₁∧e₃) = e₁∧0 = 0, sedangkan Λ²f(e₁∧e₂) = e₁∧e₂. Latihan: Hitung Λ²f(e₂∧e₃). (Kunci: 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Peta yang dibahas berasal dari transformasi linear antara ruang atas medan yang sama. Peta terinduksi mempertahankan derajat dan komposisi; pembahasan tidak mencakup generalisasi ke struktur lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06A, B29-13C; Pemakai: B29-15B, B30-16D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Graded Algebras dan Symmetric and Antisymmetric Tensors).</p>

</details>
  <details>
  <summary><h3>E. Komponen berderajat tinggi</h3></summary>
  <p><strong>Catatan:</strong> B29-13E menunjukkan bahwa ΛʳV = 0 untuk r &gt; n jika dim V = n. Argumen menggunakan perentangan oleh hasil kali baji vektor basis dan relasi kuadrat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan lenyapnya komponen berderajat lebih tinggi daripada dimensi ruang dengan menggunakan pengulangan indeks.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengembangkan hasil kali baji berdasarkan basis beranggota n. • Menemukan indeks berulang ketika r &gt; n. • Menyimpulkan ΛʳV = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dim V = n, setiap unsur ΛʳV direntang oleh hasil kali baji r vektor basis. Untuk r &gt; n, setiap pilihan r indeks dari n indeks memuat indeks berulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pilih basis e₁, …, eₙ bagi V dan kembangkan unsur ΛʳV menjadi kombinasi hasil kali baji vektor basis. Langkah 2: Jika r &gt; n, prinsip rumah merpati menjamin setiap hasil kali baji memuat indeks berulang. Langkah 3: Gunakan eᵢ∧eᵢ = 0 dan relasi silang untuk mengurutkan faktor; setiap suku bernilai nol, sehingga ΛʳV = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dim V = 3, setiap hasil kali baji empat vektor basis mengulang indeks. Maka Λ⁴V = 0. Latihan: Tunjukkan bahwa empat indeks yang dipilih dari {1, 2, 3} selalu memiliki indeks berulang dan simpulkan dim Λ⁴V. (Kunci: Selalu ada indeks berulang; Λ⁴V = 0 dan dim Λ⁴V = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku untuk ruang berdimensi hingga n dan derajat r &gt; n. Tidak digunakan rumus dimensi untuk derajat r ≤ n.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-13A, B29-13B; Pemakai: B29-14A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Graded Algebras dan Symmetric and Antisymmetric Tensors).</p>

</details>
</details>

<details>
<summary><h2>Bab 14: Basis baji dan model tanda</h2></summary>
<p><strong>Catatan:</strong> Model himpunan membuktikan kebebasan linear basis baji. Untuk basis hingga terurut, hasil kali baji terurut merentang aljabar eksterior; tanda ditentukan oleh jumlah inversi, sedangkan indeks berulang menghasilkan nol. Dalam karakteristik 2, −1 = 1, tetapi hasil kali dengan indeks berulang tetap nol.</p>

<details>
<summary><h3>A. Perentangan baji terurut</h3></summary>
<p><strong>Catatan:</strong> B29-14A dibahas untuk ruang berdimensi hingga dengan basis terurut. Aturan tanda berasal dari pertukaran dua faktor, dan pengulangan indeks menghasilkan nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengurutkan hasil kali baji, menentukan tandanya, dan membedakan argumen perentangan dari kebebasan linear.</p>
<h4>Poin bahasan</h4>
<p>• Mengurutkan indeks; • meniadakan indeks berulang; • menuliskan hasil sebagai kombinasi baji basis terurut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis terurut e₁, …, eₙ, tulis eᵢ₁∧…∧eᵢᵣ sebagai baji basis terurut jika i₁ &lt; … &lt; iᵣ. Pertukaran dua faktor mengubah tanda, sedangkan baji dengan faktor berulang bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Urutkan indeks dengan pertukaran faktor bersebelahan dan catat satu faktor −1 untuk setiap pertukaran. Langkah 2: Jika ada indeks berulang, gunakan eᵢ∧eᵢ = 0 sehingga seluruh suku bernilai nol. Langkah 3: Jika tidak ada indeks berulang, tulis hasil sebagai ±eⱼ₁∧…∧eⱼᵣ dengan j₁ &lt; … &lt; jᵣ; karena setiap baji dapat diubah ke bentuk ini, baji basis terurut merentang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: e₃∧e₁ memiliki satu inversi, sehingga e₃∧e₁ = −e₁∧e₃. Latihan: Urutkan e₃∧e₁∧e₂ dan tentukan tandanya. (Kunci: e₃∧e₁∧e₂ = e₁∧e₂∧e₃; jumlah inversi 2, jadi tandanya +1.)</p>
<h4>Batas Cakupan</h4>
<p>Basis ruang berdimensi hingga terurut. Argumen ini membuktikan perentangan, bukan dengan sendirinya kebebasan linear. Skalar berada dalam medan k.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-13B; Pemakai: B29-14B, B29-14C, B29-14E, B29-15E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>
</details>

<details>
<summary><h3>B. Model himpunan asosiatif</h3></summary>
<p><strong>Catatan:</strong> B29-14B menggunakan himpunan indeks dari basis terurut. Perkalian dua himpunan bernilai nol jika keduanya beririsan; jika tidak, tandanya ditentukan oleh inversi yang melintasi kedua himpunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa asosiativitas perkalian model himpunan dengan menghitung inversi dan menangani kasus irisan.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung inversi antarkelompok indeks; • membandingkan dua pengelompokan; • memeriksa kasus himpunan beririsan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan indeks terurut I dan J yang saling lepas, definisikan uᵢ⋆uⱼ = (−1)ᵐuᵢ∪ⱼ, dengan m banyaknya pasangan (i, j) ∈ I×J yang memenuhi i &gt; j. Jika I∩J tidak kosong, definisikan uᵢ⋆uⱼ = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk I, J, K yang saling lepas, hitung m(I,J), yaitu banyaknya pasangan i &gt; j dengan i ∈ I dan j ∈ J. Langkah 2: Gunakan m(I∪J,K) = m(I,K) + m(J,K) dan m(I,J∪K) = m(I,J) + m(I,K). Langkah 3: Kedua pengelompokan memiliki jumlah inversi m(I,J) + m(I,K) + m(J,K), sehingga tanda sama; jika ada irisan, kedua sisi hasil perkalian bernilai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk I = {2} dan J = {1}, terdapat satu inversi, sehingga u₂⋆u₁ = −u₁₂. Latihan: Tentukan hasil u₁₃⋆u₂. (Kunci: Terdapat satu inversi, yaitu 3 &gt; 2; hasilnya −u₁₂₃.)</p>
<h4>Batas Cakupan</h4>
<p>Asosiativitas dibuktikan untuk perkalian model pada himpunan indeks hingga. Hasil ini tidak langsung berlaku bagi perkalian lain tanpa bukti tambahan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-14A; Pemakai: B29-14C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>
</details>

<details>
<summary><h3>C. Kebebasan linear melalui model</h3></summary>
<p><strong>Catatan:</strong> B29-14C memperoleh kebebasan linear dengan memetakan baji basis terurut ke vektor basis yang berbeda dalam model himpunan. Kesimpulan ini melengkapi perentangan pada B29-14A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bagaimana model himpunan membuktikan kebebasan linear baji basis terurut.</p>
<h4>Poin bahasan</h4>
<p>• Membentuk ruang model dengan basis formal; • menetapkan perkalian yang memenuhi relasi baji; • menggunakan citra basis berbeda untuk menguji relasi linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan A memiliki basis formal uᵢ untuk semua himpunan bagian I dari {1, …, n}, dengan perkalian seperti pada B29-14B. Pemetaan dari aljabar eksterior ke A mengirim eᵢ₁∧…∧eᵢᵣ, dengan i₁ &lt; … &lt; iᵣ, ke uᵢ₁,…,ᵢᵣ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan citra vektor basis eᵢ ke uᵢ; perkalian model memenuhi uᵢ⋆uᵢ = 0 serta uᵢ⋆uⱼ = −uⱼ⋆uᵢ untuk i ≠ j. Langkah 2: Relasi tersebut memungkinkan pemetaan diperluas secara konsisten dari hasil kali baji ke model. Langkah 3: Jika kombinasi baji basis terurut dipetakan ke nol, koefisien setiap uᵢ₁,…,ᵢᵣ harus nol karena vektor-vektor itu merupakan basis berbeda; maka baji basis terurut bebas linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam Λ²(ℚ³), citra e₁∧e₂, e₁∧e₃, dan e₂∧e₃ adalah tiga vektor basis model yang berbeda. Jadi ketiganya bebas linear dan dimensi Λ²(ℚ³) adalah 3. Latihan: Jika a(e₁∧e₂) + b(e₁∧e₃) + c(e₂∧e₃) = 0, tentukan a, b, c. (Kunci: a = b = c = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk basis hingga dan model yang didefinisikan dengan perkalian B29-14B. Perentangan dan kebebasan linear bersama-sama memberikan basis.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-14A, B29-14B; Pemakai: B29-14D, B29-14E, B29-15E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>
</details>

<details>
<summary><h3>D. Dimensi derajat dan total</h3></summary>
<p><strong>Catatan:</strong> B29-14D menghitung banyaknya himpunan bagian berukuran r dari basis berukuran n. Perhitungan ini berlaku untuk ruang berdimensi hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dimensi setiap derajat aljabar eksterior dan dimensi totalnya.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung himpunan bagian berukuran r; • menggunakan koefisien binomial; • menjumlahkan dimensi semua derajat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika dim V = n, maka ΛʳV memiliki basis baji yang diindeks oleh himpunan bagian berukuran r. Karena itu, dim ΛʳV = C(n,r). Aljabar eksterior total adalah jumlah langsung ΛV = ⊕ᵣ₌₀ⁿΛʳV, sehingga dim ΛV = ∑ᵣ₌₀ⁿC(n,r) = 2ⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan n, banyaknya vektor dalam basis V. Langkah 2: Untuk 0 ≤ r ≤ n, hitung dim ΛʳV = C(n,r), banyaknya pilihan r indeks. Langkah 3: Jumlahkan semua derajat menggunakan ∑ᵣ₌₀ⁿC(n,r) = 2ⁿ; untuk r &gt; n, ΛʳV = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk V = ℚ⁴, dimensi derajat 0 sampai 4 berturut-turut adalah 1, 4, 6, 4, 1. Maka dim ΛV = 1 + 4 + 6 + 4 + 1 = 16. Latihan: Tentukan dimensi Λ²(ℚ⁵) dan Λ⁶(ℚ⁵). (Kunci: dim Λ²(ℚ⁵) = C(5,2) = 10; dim Λ⁶(ℚ⁵) = 0.)</p>
<h4>Batas Cakupan</h4>
<p>n berhingga dan 0 ≤ r ≤ n untuk derajat yang mungkin tidak nol. Derajat nol berdimensi satu dengan basis 1.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-14C; Pemakai: B29-15A, B29-15D, B29-16A, B29-18D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>
</details>

<details>
<summary><h3>E. Ekspansi baji eksplisit</h3></summary>
<p><strong>Catatan:</strong> B29-14E menerapkan bilinearitas, relasi pengulangan nol, dan aturan pertukaran bertanda untuk menghitung koefisien pada basis baji terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengembangkan baji kombinasi linear dan menuliskan hasilnya dalam basis terurut dengan tanda yang benar.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan dengan bilinearitas; • meniadakan suku dengan indeks berulang; • mengurutkan indeks dan mengumpulkan koefisien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis e₁, e₂, e₃, tulis e₁₂ = e₁∧e₂, e₁₃ = e₁∧e₃, dan e₂₃ = e₂∧e₃. Basis derajat dua ditulis dengan indeks meningkat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kembangkan setiap faktor menggunakan bilinearitas. Langkah 2: Hapus setiap suku yang memiliki indeks berulang karena eᵢ∧eᵢ = 0. Langkah 3: Urutkan indeks yang tersisa dengan eⱼ∧eᵢ = −eᵢ∧eⱼ untuk j &gt; i, lalu gabungkan koefisien pada basis terurut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: (2e₁ + e₂)∧(e₁ + 3e₃) = 2e₁∧e₁ + 6e₁∧e₃ + e₂∧e₁ + 3e₂∧e₃ = −e₁₂ + 6e₁₃ + 3e₂₃. Latihan: Hitung (e₁ − e₃)∧(e₂ + e₃) dalam basis e₁₂, e₁₃, e₂₃. (Kunci: e₁₂ + e₁₃ + e₂₃.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan V = ℚ³ dan derajat dua. Tanda minus adalah skalar dalam medan, bukan perubahan urutan basis.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-14A, B29-14C; Pemakai: B29-16B; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.5 Tensor Algebras, Symmetric and Exterior Algebras); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Symmetric and Antisymmetric Tensors).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Pangkat eksterior tertinggi dan determinan</h2></summary>
<p><strong>Catatan:</strong> Determinan memperoleh makna intrinsik sebagai skalar pada garis tertinggi. Untuk V berdimensi n, tetapkan ω = e₁∧…∧eₙ; berlaku Λⁿf(ω) = det(f)ω. Batas bab: definisi dasar determinan dari Buku 10 digunakan, bukan dibangun ulang sepenuhnya.</p>

<details>
<summary><h3>A. Pangkat tertinggi berdimensi satu</h3></summary>
<p><strong>Catatan:</strong> B29-15A berfokus pada dimensi satu garis eksterior tertinggi ΛⁿV untuk ruang V berdimensi n berhingga atas medan, tanpa memakai gagasan orientasi geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengidentifikasi komponen berpangkat tertinggi sebagai ruang berdimensi satu dan menjelaskan pergantian pembangkitnya.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan basis baji; • menunjukkan ΛⁿV = kω; • memilih basis tanpa memakai gagasan orientasi geometris.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pangkat eksterior tertinggi ruang berdimensi hingga adalah garis yang dibangkitkan oleh baji semua anggota suatu basis. Setiap unsurnya memiliki koefisien unik terhadap pembangkit tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil basis terurut e₁,…,eₙ dan tetapkan ω = e₁∧…∧eₙ. Langkah 2: Dengan aturan basis pangkat eksterior, ΛⁿV = kω, sehingga setiap unsur ditulis secara unik sebagai aω, dengan a ∈ k. Langkah 3: Jika basis diganti, pembangkit garis berubah dengan faktor skalar tak nol, tetapi garis ΛⁿV tetap sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk V = ℚ³ dengan basis e₁,e₂,e₃, Λ³V = ℚ(e₁∧e₂∧e₃), sehingga dim Λ³V = 1. Latihan: Nyatakan unsur 5e₁∧e₂∧e₃ sebagai kelipatan generator ω = e₁∧e₂∧e₃. (Kunci: 5ω.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan k = ℚ dan ruang berdimensi berhingga. Determinan ditafsirkan sebagai tindakan pada ΛⁿV. Klaim tentang pangkat berlaku untuk peta linear atas medan. Semua pemetaan yang digunakan linear atas medan yang dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-14D; Pemakai: B29-15B; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4 Determinants dan §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (The Determinant).</p>
</details>

<details>
<summary><h3>B. Determinan sebagai koefisien</h3></summary>
<p><strong>Catatan:</strong> B29-15B menafsirkan determinan endomorfisme sebagai skalar tindakan pada ΛⁿV melalui pengembangan baji citra vektor basis berindeks terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperoleh rumus determinan bertanda melalui pengembangan baji dan memeriksa konvensi kolom matriks.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan f(e₁)∧…∧f(eₙ); • menunjukkan suku berindeks berulang bernilai nol; • mendapatkan jumlah bertanda atas permutasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Determinan endomorfisme adalah skalar tindakan endomorfisme itu pada garis eksterior tertinggi. Terhadap basis, skalar tersebut diperoleh dari suku-suku permutasi dalam pengembangan baji citra anggota basis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis f(eⱼ) = ∑ᵢ Aᵢⱼeᵢ untuk matriks A terhadap basis yang dipilih. Langkah 2: Kembangkan f(e₁)∧…∧f(eₙ); semua suku dengan indeks berulang bernilai nol. Langkah 3: Suku yang tersisa memberi koefisien det A = ∑π sgn(π)∏ⱼ Aπ(j),j pada ω = e₁∧…∧eₙ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = [[1,2],[3,4]], koefisien e₁∧e₂ dalam (e₁+3e₂)∧(2e₁+4e₂) adalah 4−6 = −2. Latihan: Hitung koefisien e₁∧e₂ untuk A = [[2,1],[5,3]]. (Kunci: 2·3−1·5 = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan dibatasi pada pengembangan baji citra anggota basis. Syarat umum mengikuti Subbab A; hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-13D, B29-15A; Pemakai: B29-15C, B29-15D, B29-16E, B29-18D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4 Determinants dan §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (The Determinant).</p>
</details>

<details>
<summary><h3>C. Kemultiplikatifan tindakan pada pangkat tertinggi</h3></summary>
<p><strong>Catatan:</strong> B29-15C menurunkan kemultiplikatifan determinan dari sifat fungtorialitas Λⁿ(f∘g) = Λⁿf∘Λⁿg untuk sebarang endomorfisme tanpa syarat keterbalikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan determinan komposisi dari sifat fungtorialitas pangkat eksterior tanpa mengasumsikan matriks kedua peta dapat dibalik.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan Λⁿ pada komposisi; • mengalikan skalar tindakan; • memperoleh det(f∘g) = det(f)det(g).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kemultiplikatifan determinan berasal dari komposisi dua tindakan pada garis eksterior tertinggi. Setiap tindakan merupakan perkalian dengan satu skalar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan Λⁿg(ω) = det(g)ω dan Λⁿf(ω) = det(f)ω. Langkah 2: Gunakan Λⁿ(f∘g) = Λⁿf∘Λⁿg untuk memperoleh Λⁿ(f∘g)(ω) = det(g)det(f)ω. Langkah 3: Karena ω ≠ 0, bandingkan koefisiennya dan simpulkan det(f∘g) = det(f)det(g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika A = diag(2,3) dan B = diag(1,4), maka det(A)det(B) = 6·4 = 24; hasil kali AB = diag(2,12) juga berdeterminan 24. Latihan: Untuk A = diag(2,3) dan B = diag(4,5), hitung det(AB) serta det(A)det(B). (Kunci: 120 untuk keduanya.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk endomorfisme ruang berdimensi hingga atas medan. Bukti menggunakan sifat komposisi pangkat eksterior dan tidak memerlukan kebalikan peta.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-06B, B29-15B; Pemakai: B29-15D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4 Determinants dan §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (The Determinant).</p>
</details>

<details>
<summary><h3>D. Peringkat melalui pangkat eksterior</h3></summary>
<p><strong>Catatan:</strong> B29-15D mengaitkan peringkat peta linear antara ruang berdimensi hingga dengan batas derajat r saat Λʳf masih tak nol atau mulai lenyap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan peringkat transformasi dengan pangkat eksterior citranya dan membuktikan kriteria lenyap untuk derajat yang melebihi peringkat.</p>
<h4>Poin bahasan</h4>
<p>• Memilih basis domain yang citranya memuat basis citra; • membuktikan Λʳf ≠ 0 tepat ketika 1 ≤ r ≤ peringkat f; • menghubungkan kriteria ini dengan minor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peringkat f adalah dimensi citra f. Jika peringkat f = s, maka Λʳf tidak nol untuk 1 ≤ r ≤ s dan bernilai nol untuk r &gt; s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Misalkan peringkat f = s; pilih basis domain sehingga citra s vektor pertama membentuk basis citra dan citra vektor sisanya nol. Langkah 2: Untuk 1 ≤ r ≤ s, baji citra r vektor pertama tidak nol, sehingga Λʳf tidak nol. Langkah 3: Untuk r &gt; s, setiap baji r citra bergantung linear dan bernilai nol, sehingga Λʳf = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk f = diag(1,1,0) pada ℚ³, peringkat f = 2. Peta Λ²f tidak nol karena e₁∧e₂ tetap, sedangkan Λ³f = 0. Latihan: Tentukan peringkat f dan apakah Λʳf nol untuk r = 1, 2, 3, jika f = diag(1,0,0) pada ℚ³. (Kunci: Peringkat f = 1; Λ¹f tidak nol, Λ²f = 0, dan Λ³f = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Kriteria berlaku untuk peta linear antara ruang berdimensi hingga atas medan. Pemilihan basis digunakan untuk membuktikan pernyataan tentang semua pangkat eksterior, bukan hanya pangkat tertinggi.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-14D, B29-15B; Pemakai: B29-15E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4 Determinants dan §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (The Determinant).</p>
</details>

<details>
<summary><h3>E. Kriteria kebebasan linear</h3></summary>
<p><strong>Catatan:</strong> B29-15E tidak boleh digeneralisasi tanpa bukti tambahan: vektor berada di ruang berdimensi hingga atas medan, dan kriteria berlaku bagi keluarga yang panjangnya tidak melebihi dimensi ruang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan kedua arah kriteria kebebasan melalui relasi linear dan perluasan keluarga bebas menjadi basis.</p>
<h4>Poin bahasan</h4>
<p>• Memperluas keluarga bebas menjadi basis; • menghubungkan baji tak nol dengan kebebasan; • menggunakan sifat multilinear dan pergantian tanda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk v₁,…,vᵣ ∈ V, berlaku v₁∧…∧vᵣ ≠ 0 tepat ketika v₁,…,vᵣ bebas linear atas medan yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Jika v₁,…,vᵣ bergantung linear, salah satu vektor dapat ditulis sebagai kombinasi linear vektor lainnya. Langkah 2: Substitusi ke dalam baji dan gunakan sifat multilinear serta v∧v = 0; hasilnya v₁∧…∧vᵣ = 0. Langkah 3: Jika keluarga itu bebas, perluas menjadi basis V. Baji v₁∧…∧vᵣ merupakan anggota basis ΛʳV, sehingga tidak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk u = (1,2) dan w = (2,4) di ℚ², koefisien u∧w adalah 1·4−2·2 = 0; kedua vektor bergantung linear. Latihan: Hitung koefisien e₁∧e₂ untuk u = (1,0) dan w = (0,1). (Kunci: 1; karena itu u∧w ≠ 0 dan u,w bebas linear.)</p>
<h4>Batas Cakupan</h4>
<p>Asumsi medan dan dimensi berhingga memastikan keluarga bebas dapat diperluas menjadi basis. Kriteria diterapkan hanya pada keluarga yang panjangnya tidak melebihi dimensi V.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-14A, B29-14C; Pemakai: B29-16A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.4 Determinants dan §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (The Determinant).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Perkalian baji dual dan kontraksi</h2></summary>
  <p><strong>Catatan:</strong> Perkalian pasangan melalui determinan dan hasil kali interior merupakan operasi aljabar, tanpa bentuk diferensial. Untuk φ ∈ V*, kontraksi didefinisikan oleh iφ(v₁ ∧ … ∧ vᵣ) = ∑ⱼ (−1)ʲ⁻¹ φ(vⱼ)v₁ ∧ … ∧ v̂ⱼ ∧ … ∧ vᵣ, dengan v̂ⱼ berarti faktor vⱼ dihilangkan. Bab ini tidak membahas turunan eksterior atau manifold.</p>

  <details>
  <summary><h3>A. Pasangan eksterior dual</h3></summary>
  <p><strong>Catatan:</strong> B29-16A mendefinisikan pasangan eksterior dual ⟨Λʳ(V*), ΛʳV⟩ melalui determinan matriks evaluasi dengan urutan faktor tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pasangan eksterior dual melalui determinan evaluasi serta menjelaskan perubahan tanda akibat pertukaran faktor.</p>

  <h4>Poin bahasan</h4>
  <p>• Mendefinisikan pasangan melalui determinan evaluasi kovektor; • Menjelaskan bahwa sifat bergantian memastikan definisi pada aljabar eksterior; • Menggunakan basis dual untuk membuktikan ketakdegeneratan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan eksterior dual memperluas evaluasi V* × V secara bergantian ke Λʳ(V*) × Λʳ(V). Pada masukan sederhana, nilainya adalah det(φᵢ(vⱼ)), dengan urutan faktor tetap. Notasi: ⟨φ₁ ∧ … ∧ φᵣ, v₁ ∧ … ∧ vᵣ⟩ = det(φᵢ(vⱼ)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Bentuk matriks M dengan entri Mᵢⱼ = φᵢ(vⱼ), lalu hitung det M sebagai nilai pasangan. Langkah 2: Gunakan sifat bergantian determinan: pertukaran dua vektor atau dua kovektor mengubah tanda, sedangkan pengulangan dua faktor membuat nilai nol; karena itu pasangan terdefinisi pada aljabar eksterior. Langkah 3: Untuk basis terurut eᵢ dan basis dual εᵢ, hitung ⟨εᵢ₁ ∧ … ∧ εᵢᵣ, eⱼ₁ ∧ … ∧ eⱼᵣ⟩ = δᵢ₁ⱼ₁ ⋯ δᵢᵣⱼᵣ jika kedua indeks meningkat; pasangan basis yang bersesuaian bernilai 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada V = ℚ³, ⟨ε₁ ∧ ε₃, e₁ ∧ e₃⟩ = det[[1,0],[0,1]] = 1. Jika urutan vektor ditukar, ⟨ε₁ ∧ ε₃, e₃ ∧ e₁⟩ = det[[0,1],[1,0]] = −1. Latihan: Hitung ⟨(ε₁ + ε₂) ∧ ε₃, e₂ ∧ (e₁ + e₃)⟩. (Kunci: 1, dari determinan matriks [[1, 1], [0, 1]].)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh memakai V = ℚ³ dan r = 2. Pasangan ditentukan oleh evaluasi dual, bukan oleh pilihan hasil kali dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-14D; Pemakai: B29-16B, B29-16E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Dual Bases, Operator Adjoints) dan Bab 14 (Tensor Spaces).</p>
  </details>

  <details>
  <summary><h3>B. Kontraksi terdefinisi dengan baik</h3></summary>
  <p><strong>Catatan:</strong> B29-16B memverifikasi bahwa rumus kontraksi iφ pada unsur sederhana kompatibel dengan relasi bergantian sehingga terdefinisi baik pada ΛʳV.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kontraksi pada aljabar eksterior dan menghitung tanda setiap suku yang dihapus.</p>

  <h4>Poin bahasan</h4>
  <p>• Memeriksa pembatalan ketika slot berulang; • Menunjukkan rumus terdefinisi pada hasil bagi; • Menurunkan rumus kontraksi pada unsur sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontraksi oleh φ ∈ V* adalah peta iφ: ΛʳV → Λʳ⁻¹V yang mengevaluasi satu faktor, lalu menghapusnya dengan tanda (−1)ʲ⁻¹. Rumus ini harus menghormati relasi bergantian. Untuk derajat nol, kontraksi didefinisikan sebagai nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pada unsur sederhana v₁ ∧ … ∧ vᵣ, jumlahkan suku penghapusan slot j dengan koefisien (−1)ʲ⁻¹φ(vⱼ). Langkah 2: Periksa bahwa jika dua faktor berulang, suku-suku yang tersisa saling meniadakan menurut sifat bergantian. Langkah 3: Karena rumus menghormati relasi tersebut, rumus mendefinisikan peta pada aljabar eksterior dan menurunkan derajat sebanyak satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: iε₂(e₁ ∧ e₂ ∧ e₃) = −e₁ ∧ e₃, sebab hanya evaluasi pada faktor kedua yang tidak nol dan tandanya (−1)²⁻¹ = −1. Latihan: Hitung i_(ε₁ + ε₃)(e₁ ∧ e₂ ∧ e₃). (Kunci: e₂ ∧ e₃ + e₁ ∧ e₂, berderajat 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus kontraksi berlaku untuk r ≥ 1; pada derajat nol hasilnya didefinisikan nol, bukan unsur berderajat negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14E, B29-16A; Pemakai: B29-16C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Dual Bases, Operator Adjoints) dan Bab 14 (Tensor Spaces).</p>
  </details>

  <details>
  <summary><h3>C. Aturan Leibniz berderajat untuk kontraksi</h3></summary>
  <p><strong>Catatan:</strong> B29-16C menurunkan aturan Leibniz berderajat untuk kontraksi iφ(a ∧ b) dengan tanda (−1)ᵖ bergantung pada derajat faktor homogen a.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan aturan Leibniz untuk kontraksi dengan tanda yang ditentukan oleh derajat faktor kiri.</p>

  <h4>Poin bahasan</h4>
  <p>• Memisahkan jumlah penghapusan menurut faktor; • Menghitung tanda saat penghapusan terjadi pada faktor kanan; • Menyimpulkan aturan Leibniz berderajat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a homogen berderajat p dan b ∈ ΛV, aturan Leibniz kontraksi adalah iφ(a ∧ b) = iφ(a) ∧ b + (−1)ᵖa ∧ iφ(b). Unsur homogen berarti semua sukunya memiliki derajat eksterior yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pisahkan rumus kontraksi pada a ∧ b menjadi penghapusan faktor dalam a dan penghapusan faktor dalam b. Langkah 2: Penghapusan pada a menghasilkan iφ(a) ∧ b; untuk penghapusan pada b, faktor yang dihapus melewati p faktor dari a sehingga muncul tanda (−1)ᵖ. Langkah 3: Gabungkan kedua bagian untuk memperoleh iφ(a ∧ b) = iφ(a) ∧ b + (−1)ᵖa ∧ iφ(b).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil a = e₁ ∧ e₂, b = e₃, dan φ = ε₂. Kontraksi pada a memberi −e₁, sehingga iε₂(a ∧ b) = −e₁ ∧ e₃; kontraksi pada b bernilai nol. Latihan: Periksa aturan Leibniz untuk a = e₁, b = e₂ ∧ e₃, dan φ = ε₃. (Kunci: iε₃(e₁ ∧ e₂ ∧ e₃) = e₁ ∧ e₂; suku pertama nol dan suku kedua bernilai e₁ ∧ e₂.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tanda (−1)ᵖ memerlukan a homogen berderajat p. Untuk jumlah dengan derajat berbeda, terapkan rumus secara linear pada tiap komponen homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-16B; Pemakai: B29-16D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Dual Bases, Operator Adjoints) dan Bab 14 (Tensor Spaces).</p>
  </details>

  <details>
  <summary><h3>D. Dua kontraksi</h3></summary>
  <p><strong>Catatan:</strong> B29-16D membuktikan antikomutasi dua kontraksi dan identitas kuadrat nol iφ² = 0 secara langsung tanpa membagi dengan 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan antikomutasi dua kontraksi dan menangani kuadrat kontraksi tanpa asumsi keliru tentang karakteristik.</p>

  <h4>Poin bahasan</h4>
  <p>• Membandingkan dua urutan penghapusan indeks; • Menunjukkan pembatalan pasangan suku; • Menyimpulkan iφiψ + iψiφ = 0 dan iφ² = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi dua kontraksi menurunkan derajat sebanyak dua. Identitas iφiψ + iψiφ = 0 berasal dari pembatalan dua urutan penghapusan indeks berbeda. Identitas iφ² = 0 juga mengikuti dari antikomutasi dengan ψ = φ, atau dapat dibuktikan langsung tanpa membagi dengan 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Untuk dua slot berbeda i &lt; j, hitung kedua urutan penghapusan pada unsur sederhana. Langkah 2: Bandingkan tanda kedua urutan; keduanya berlawanan, sehingga suku-sukunya saling meniadakan. Langkah 3: Jumlahkan seluruh pasangan slot untuk memperoleh iφiψ + iψiφ = 0; untuk φ = ψ, buktikan iφ² = 0 langsung, tanpa membagi dengan 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ω = e₁ ∧ e₂ ∧ e₃, iε₁iε₂(ω) = −e₃, sedangkan iε₂iε₁(ω) = e₃. Jumlah kedua hasil adalah nol. Latihan: Hitung iε₁²(ω) dengan menerapkan kontraksi dua kali. (Kunci: 0; iε₁(ω) = e₂ ∧ e₃ dan iε₁(e₂ ∧ e₃) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh dihitung atas ℚ. Pembuktian iφ² = 0 tidak boleh bergantung pada pembagian dengan 2, sehingga tetap berlaku dalam karakteristik 2.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-16C; Pemakai: B29-16E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Dual Bases, Operator Adjoints) dan Bab 14 (Tensor Spaces).</p>
  </details>

  <details>
  <summary><h3>E. Minor matriks dual</h3></summary>
  <p><strong>Catatan:</strong> B29-16E menghubungkan matriks peta eksterior ΛʳA dan peta dualnya dengan minor berukuran r×r pada urutan indeks meningkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung matriks peta eksterior dan peta dualnya dari minor dengan urutan indeks yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>• Menghitung citra basis baji; • Menggunakan determinan submatriks; • Memeriksa konvensi transpose pada peta dual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks A, entri matriks peta ΛʳA pada basis baji terurut adalah (ΛʳA)ᴵ,ᴶ = det(Aᴵ,ᴶ), dengan I dan J himpunan indeks meningkat. Peta dual menarik kovektor melalui komposisi; dalam basis dual, matriksnya adalah transpose matriks peta semula.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pilih indeks kolom J dan kembangkan citra basis baji yang bersesuaian. Langkah 2: Ambil koefisien basis baji berindeks I; koefisien itu sama dengan determinan submatriks Aᴵ,ᴶ. Langkah 3: Susun semua minor tersebut sebagai matriks peta eksterior; untuk peta dual, transpose matriks menurut basis dual yang bersesuaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A = diag(2, 3, 5), minor baris dan kolom {2, 3} bernilai det[[3,0],[0,5]] = 15, sehingga koefisien e₂ ∧ e₃ pada Λ²A(e₂ ∧ e₃) adalah 15. Latihan: Ubah A menjadi matriks dengan A₁₂ = 1 dan entri lainnya tetap seperti semula. Hitung koefisien e₁ ∧ e₃ pada Λ²A(e₁ ∧ e₃). (Kunci: det[[2,0],[0,5]] = 10.)</p>

  <h4>Batas Cakupan</h4>
  <p>Basis baji domain dan kodomain menggunakan urutan indeks yang sama. Contoh memakai ℚ dan r = 2.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02D, B29-15B, B29-16A; Pemakai: B29-17A; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 11 (§11.3, §11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 3 (Dual Bases, Operator Adjoints) dan Bab 14 (Tensor Spaces).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Peringkat tensor dua faktor</h2></summary>
<p><strong>Catatan:</strong> Peringkat tensor dua faktor atas medan berdimensi hingga sama dengan peringkat matriks koefisiennya. Hasil ini tidak menyatakan bahwa peringkat pelurusan sama dengan peringkat tensor untuk semua tensor tiga faktor; pelurusan hanya memberikan batas bawah.</p>

<details>
<summary><h3>A. Koefisien hasil kali luar</h3></summary>
<p><strong>Catatan:</strong> B29-17A membahas koefisien tensor murni dua faktor atas medan. Peringkat pelurusan tensor tiga faktor hanya memberikan batas bawah bagi peringkat tensor tersebut.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membentuk matriks koefisien tensor murni dan menentukan kapan peringkatnya nol atau satu.</p>

<h4>Poin bahasan</h4>
<p>• Koefisien tensor murni membentuk hasil kali luar; • setiap kolom merupakan kelipatan vektor faktor kiri; • peringkat matriks paling tinggi satu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan V dan W berdimensi hingga atas medan k, dengan basis e₁, …, eₘ dan f₁, …, fₙ. Jika v = ∑ᵢ aᵢeᵢ dan w = ∑ⱼ bⱼfⱼ, matriks koefisien v ⊗ w adalah abᵀ, dengan a = (aᵢ) dan b = (bⱼ). Setiap kolomnya merupakan kelipatan a.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan koordinat v dan w sebagai vektor kolom a dan b. Langkah 2: Bentuk matriks koefisien C = abᵀ, sehingga Cᵢⱼ = aᵢbⱼ. Langkah 3: Jika a atau b nol, peringkat C adalah nol; jika keduanya tak nol, pilih bⱼ ≠ 0 untuk melihat bahwa kolom ke-j tidak nol dan semua kolom merupakan kelipatan a, sehingga peringkat C adalah satu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = (1, 2)ᵀ dan b = (3, 4)ᵀ, diperoleh abᵀ = [[3, 4], [6, 8]]. Entri baris kedua kolom kedua adalah 2 · 4 = 8 dan peringkat matriksnya satu. Latihan: Bentuk matriks koefisien untuk a = (2, 1)ᵀ dan b = (1, 3)ᵀ, lalu tentukan peringkatnya. (Kunci: [[2, 6], [1, 3]]; peringkat 1.)</p>

<h4>Batas Cakupan</h4>
<p>Hasil berlaku untuk tensor murni dua faktor pada ruang berdimensi hingga atas medan. Peringkat tensor dua faktor didefinisikan sebagai jumlah minimum tensor murni dalam suatu dekomposisi; kesamaannya dengan peringkat matriks tidak digeneralisasi ke semua orde tensor.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-05F, B29-08B; Pemakai: B29-17B, B29-17C, B29-17D, B29-17E, B29-18B; Sumber: Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Coordinate Matrices and Rank); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.2).</p>
</details>

<details>
<summary><h3>B. Batas bawah jumlah suku murni</h3></summary>
<p><strong>Catatan:</strong> B29-17B menunjukkan bahwa peringkat matriks koefisien merupakan batas bawah jumlah suku murni dalam setiap dekomposisi tensor dua faktor. Kesimpulan ini berlaku atas medan dan untuk ruang berdimensi hingga.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa peringkat matriks koefisien tidak melebihi jumlah suku murni dalam dekomposisi tensor.</p>

<h4>Poin bahasan</h4>
<p>• Kontraksi mengubah tensor menjadi pemetaan linear; • citra kontraksi berada dalam bentangan vektor faktor keluaran; • peringkat matriks tidak melebihi banyaknya suku.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk t ∈ V ⊗ W, kontraksi menentukan pemetaan Tₜ: V* → W dengan Tₜ(φ) = (φ ⊗ id)(t). Jika t = ∑ₖ₌₁ʳ vₖ ⊗ wₖ, maka Tₜ(φ) = ∑ₖ₌₁ʳ φ(vₖ)wₖ. Citra Tₜ berada dalam bentangan w₁, …, wᵣ, sehingga dimensinya paling tinggi r.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis dekomposisi t = ∑ₖ₌₁ʳ vₖ ⊗ wₖ. Langkah 2: Gunakan kontraksi Tₜ(φ) = ∑ₖ₌₁ʳ φ(vₖ)wₖ untuk setiap φ ∈ V*. Langkah 3: Karena citra Tₜ berada dalam bentangan r vektor, peringkat matriks koefisien t sama dengan peringkat Tₜ dan tidak melebihi r.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk tensor dengan matriks koefisien I₂, kontraksi terhadap fungsional dual basis mengirim dua vektor basis ke dua vektor basis W. Citra berdimensi dua, sehingga setiap dekomposisi tensor murni memerlukan sekurang-kurangnya dua suku. Latihan: Tentukan peringkat matriks koefisien diag(1, 0, 1) dan batas bawah jumlah suku murni. (Kunci: Peringkat 2; diperlukan sekurang-kurangnya 2 suku.)</p>

<h4>Batas Cakupan</h4>
<p>Batas bawah berasal dari dimensi citra kontraksi untuk tensor dua faktor pada ruang berdimensi hingga. Hasil ini tidak dengan sendirinya menyatakan kesamaan antara peringkat pelurusan dan peringkat tensor untuk tensor tiga faktor.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-17A; Pemakai: B29-17C, B29-17E; Sumber: Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Coordinate Matrices and Rank); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.2).</p>
</details>

<details>
<summary><h3>C. Batas atas dari faktorisasi peringkat</h3></summary>
<p><strong>Catatan:</strong> B29-17C membangun dekomposisi tensor murni dari faktorisasi matriks. Digabungkan dengan batas bawah kontraksi, konstruksi ini membuktikan kesamaan peringkat tensor dua faktor dan peringkat matriks.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengonstruksi dekomposisi tensor murni dari faktorisasi peringkat matriks dan membuktikan bahwa jumlah suku minimum sama dengan peringkat matriks.</p>

<h4>Poin bahasan</h4>
<p>• Memilih basis ruang kolom; • menyatakan kolom matriks dalam basis tersebut; • menguraikan matriks menjadi jumlah hasil kali luar; • menyamakan batas atas dan batas bawah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika C adalah matriks berperingkat s, pilih s kolom bebas linear sebagai kolom matriks A. Setiap kolom C mempunyai koordinat terhadap kolom-kolom A; kumpulan koordinat itu membentuk matriks B sehingga C = AB. Perkalian ini menyatakan C sebagai jumlah s hasil kali luar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih s kolom bebas linear dari C dan susun sebagai kolom A. Langkah 2: Nyatakan setiap kolom C sebagai kombinasi linear kolom A dan susun koefisiennya sebagai B, sehingga C = AB. Langkah 3: Tuliskan C = ∑ᵢ₌₁ˢ AᵢBᵢᵀ; ini memberi dekomposisi dengan s hasil kali luar, sedangkan batas bawah kontraksi menunjukkan bahwa tidak diperlukan lebih sedikit suku.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk C = [[1, 2], [2, 4]], ambil A = [[1], [2]] dan B = [[1, 2]]. Maka C = AB = [[1], [2]][1, 2] dan peringkat C adalah satu. Latihan: Faktorkan [[2, 4], [3, 6]] menjadi hasil kali kolom dan baris, lalu tentukan jumlah suku murni minimumnya. (Kunci: [[2], [3]][1, 2]; jumlah minimum 1.)</p>

<h4>Batas Cakupan</h4>
<p>Faktorisasi dan kesimpulan berlaku untuk matriks koefisien tensor dua faktor atas medan. Konstruksi ini tidak menyatakan bahwa peringkat matriks suatu pelurusan selalu sama dengan peringkat tensor tiga faktor.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-17B; Pemakai: B29-17D, B29-18B; Sumber: Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Coordinate Matrices and Rank); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.2).</p>
</details>

<details>
<summary><h3>D. Perubahan basis dan peringkat</h3></summary>
<p><strong>Catatan:</strong> B29-17D membahas perubahan koordinat pada kedua faktor tensor. Perubahan basis tidak mengubah peringkat matriks koefisien maupun jumlah minimum tensor murni.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan perubahan matriks koefisien akibat pergantian basis dan menjelaskan invariansi peringkat tanpa mencampuradukkannya dengan transformasi bentuk bilinear.</p>

<h4>Poin bahasan</h4>
<p>• Perubahan koordinat pada kedua faktor; • perkalian dengan matriks dapat dibalik; • invariansi peringkat; • perbedaan antara tensor dan bentuk bilinear.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika koordinat baru memenuhi x = Px′ dan y = Qy′, dengan P dan Q dapat dibalik, matriks koefisien berubah menjadi C′ = PᵀCQ. Karena perkalian dari kiri dan kanan oleh matriks dapat dibalik mempertahankan peringkat, C′ dan C mempunyai peringkat sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan perubahan koordinat pada kedua faktor sebagai x = Px′ dan y = Qy′. Langkah 2: Substitusikan ke bentuk koefisien xᵀCy untuk memperoleh C′ = PᵀCQ. Langkah 3: Karena Pᵀ dan Q dapat dibalik, peringkat C′ sama dengan peringkat C; akibatnya jumlah minimum suku murni juga tidak berubah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk C = I₂ dan P = [[1, 1], [0, 1]], Q = I₂, diperoleh C′ = PᵀC = [[1, 0], [1, 1]]. Kedua matriks berperingkat dua. Latihan: Hitung determinan matriks [[2, 1], [1, 1]] dan simpulkan peringkatnya. (Kunci: Determinan 1; peringkat 2.)</p>

<h4>Batas Cakupan</h4>
<p>Invariansi berlaku untuk perubahan basis pada dua faktor berdimensi hingga. Transformasi koordinat ini bukan pernyataan mengenai kesetaraan tensor dengan bentuk bilinear melalui kongruensi.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-17A; Pemakai: B29-17E; Sumber: Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Coordinate Matrices and Rank); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.2).</p>
</details>

<details>
<summary><h3>E. Orde tiga sebagai batas</h3></summary>
<p><strong>Catatan:</strong> B29-17E menggunakan pelurusan tensor tiga faktor hanya untuk memperoleh batas bawah peringkat tensor. Tidak ada klaim bahwa peringkat pelurusan selalu sama dengan peringkat tensor tiga faktor.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan peringkat pelurusan sebagai batas bawah tanpa menyamakannya dengan peringkat tensor tiga faktor.</p>

<h4>Poin bahasan</h4>
<p>• Mengelompokkan faktor untuk membentuk pelurusan; • membandingkan peringkat pelurusan dengan jumlah suku murni; • membatasi kesimpulan pada batas bawah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pelurusan tensor tiga faktor mengelompokkan dua faktor menjadi satu. Setiap tensor murni tiga faktor menjadi matriks peringkat paling tinggi satu setelah pelurusan. Karena itu, peringkat matriks pelurusan tidak melebihi jumlah suku murni dalam dekomposisi tensor.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih dua faktor untuk dikelompokkan dan bentuk matriks pelurusan tensor. Langkah 2: Periksa bahwa setiap suku murni tiga faktor menghasilkan matriks berperingkat paling tinggi satu. Langkah 3: Jika pelurusan mempunyai peringkat matriks s, setiap dekomposisi tensor murni memerlukan sekurang-kurangnya s suku; jangan simpulkan kesamaan umum dengan peringkat tensor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk t = e₁ ⊗ f₁ ⊗ g₁ + e₂ ⊗ f₂ ⊗ g₂, pelurusan pada faktor pertama terhadap gabungan dua faktor lain menghasilkan matriks [[1, 0, 0, 0], [0, 0, 0, 1]], yang berperingkat dua. Tensor tersebut memiliki dekomposisi eksplisit dengan dua suku, sehingga peringkatnya tepat dua. Latihan: Untuk t = e₁ ⊗ f₁ ⊗ g₁ + e₂ ⊗ f₂ ⊗ g₂, sebutkan batas bawah dari pelurusan dan dekomposisi dengan jumlah suku yang sama. (Kunci: Batas bawah 2; dekomposisi dua suku yang diberikan menunjukkan peringkat 2.)</p>

<h4>Batas Cakupan</h4>
<p>Pelurusan hanya memberikan batas bawah bagi peringkat tensor tiga faktor. Kesamaan pada contoh mengikuti dekomposisi eksplisit dua suku dan tidak membuktikan kesamaan umum antara peringkat pelurusan dan peringkat tensor.</p>

<h4>Keterkaitan</h4>
<p>Alat: B29-17A, B29-17B; Pemakai: B29-18A; Sumber: Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Coordinate Matrices and Rank); David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.2).</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Tensor, hasil bagi, dan batas pemakaian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum peta universal, peringkat tensor, aljabar eksterior, tindakan tertinggi, dan batas pemakaian hasil. Kecuali jika dinyatakan lain, semua ruang berdimensi hingga atas medan k. Tensor modul, geometri, topologi, dan aplikasi fisika berada di luar cakupan.</p>

<details>
<summary><h3>A. Peta universal</h3></summary>
<p><strong>Catatan:</strong> Hasil pada subbab ini berlaku untuk ruang vektor berdimensi hingga atas medan k. Penerapannya pada tensor modul atau struktur lain memerlukan bukti tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun peta linear pada hasil kali tensor dari peta bilinear dan memeriksa keberadaan serta keunikan faktornya.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan nilai peta bilinear pada pasangan basis; • membangun faktor linear pada basis tensor; • membuktikan keunikan faktor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ruang V dan W atas k, peta bilinear b: V × W → U menentukan secara tunggal peta linear b̃: V ⊗ W → U dengan b̃(v ⊗ w) = b(v,w). Peta ini memenuhi sifat universal hasil kali tensor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih basis e₁, e₂ untuk V dan f₁, f₂ untuk W, lalu hitung b(eᵢ,fⱼ) untuk setiap pasangan basis. Langkah 2: Tetapkan b̃(eᵢ ⊗ fⱼ) = b(eᵢ,fⱼ) dan perluas secara linear ke seluruh V ⊗ W. Langkah 3: Periksa b̃(v ⊗ w) = b(v,w); keunikan mengikuti karena tensor basis eᵢ ⊗ fⱼ merentang V ⊗ W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk b: ℚ² × ℚ² → ℚ² dengan b(x,y) = (x₁y₁,x₂y₂), diperoleh b(e₁,f₁) = (1,0), b(e₂,f₂) = (0,1), dan b(e₁,f₂) = b(e₂,f₁) = (0,0). Maka b((2,3),(4,5)) = (8,15). Latihan: Hitung b((1,2),(3,4)) dengan nilai pada pasangan basis tersebut. (Kunci: (3,8))</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan k = ℚ dan kedua ruang berdimensi dua. Keberadaan dan keunikan yang dibahas berlaku untuk ruang vektor; kasus modul atas gelanggang memerlukan pemeriksaan syarat tambahan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-04A, B29-05C; Pemakai: B29-18B; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products).</p>
</details>

<details>
<summary><h3>B. Tensor yang bukan tensor murni</h3></summary>
<p><strong>Catatan:</strong> Argumen menggunakan ruang berdimensi hingga dan kontraksi dengan ruang dual. Kesimpulan tidak otomatis berlaku untuk tensor modul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menolak representasi satu tensor murni dengan menggunakan peringkat kontraksi dan memberikan representasi yang sesuai.</p>
<h4>Poin bahasan</h4>
<p>• Mengontraksi t = e₁⊗f₁ + 2e₁⊗f₂ + 3e₂⊗f₁ + 4e₂⊗f₂; • menghitung peringkat matriks koefisien [[1,2],[3,4]]; • membedakan tensor murni dari jumlah tensor murni.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk t ∈ V ⊗ W, kontraksi menghasilkan peta V* → W. Jika t = v ⊗ w, peta tersebut mengirim φ ke φ(v)w dan peringkatnya paling tinggi satu. Karena itu, kontraksi berpangkat lebih dari satu membuktikan bahwa t bukan tensor murni.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis t = e₁⊗(f₁ + 2f₂) + e₂⊗(3f₁ + 4f₂) dengan matriks koefisien M = [[1,2],[3,4]]. Langkah 2: Kontraksi terhadap basis dual memberikan peta V* → W yang matriksnya M. Langkah 3: Karena det(M) = 1·4 − 2·3 = −2 ≠ 0 dan peringkatnya 2, t bukan tensor murni melainkan jumlah minimal dua tensor murni.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℚ² ⊗ ℚ², matriks koefisien t adalah M = [[1,2],[3,4]] dengan det(M) = −2 ≠ 0, sehingga peringkatnya 2 dan t bukan tensor murni. Latihan: Tentukan peringkat tensor dengan matriks koefisien [[2,6],[1,3]]. (Kunci: 1, sebab baris pertama adalah 2 kali baris kedua.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan basis e₁, e₂ dan f₁, f₂. Kriteria ini diterapkan pada tensor ruang vektor berdimensi hingga; generalisasi ke gelanggang tidak diasumsikan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-17A, B29-17C, B29-18A; Pemakai: B29-18C; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products).</p>
</details>

<details>
<summary><h3>C. Aljabar eksterior pada karakteristik dua</h3></summary>
<p><strong>Catatan:</strong> Perbandingan pada subbab ini menggunakan medan ℤ₂. Relasi diagonal dalam aljabar eksterior tetap diperlukan, termasuk pada karakteristik dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan aljabar tensor, aljabar simetrik, dan aljabar eksterior dengan memeriksa relasi pada diagonal dan pertukaran faktor.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan relasi simetri dan relasi bergantian; • menghitung kuadrat e₁ dalam beberapa aljabar; • menjelaskan perlunya relasi diagonal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar simetrik diperoleh dari aljabar tensor dengan mengidentifikasi hasil kali yang berbeda hanya karena pertukaran faktor. Aljabar eksterior juga menetapkan v ∧ v = 0 untuk setiap v. Dalam karakteristik dua, pertukaran faktor saja tidak memaksa v ∧ v = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Di T(V), evaluasi fungsional ε₁ ⊗ ε₁ pada e₁ ⊗ e₁; hasilnya 1, sehingga e₁ ⊗ e₁ ≠ 0. Langkah 2: Di aljabar simetrik S(V), kelas e₁² tetap tidak nol; misalnya, fungsional yang mengirim e₁² ke 1 konsisten dengan relasi simetri. Langkah 3: Di aljabar eksterior ΛV, terapkan relasi diagonal e₁ ∧ e₁ = 0; relasi ini tidak boleh dihilangkan pada karakteristik dua.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk V = ℤ₂e₁, kelas e₁² di S(V) tidak nol, sedangkan e₁ ∧ e₁ = 0 di ΛV. Latihan: Pada V = ℤ₂e₁, tentukan nilai kelas e₁² di S(V) dan e₁ ∧ e₁ di ΛV. (Kunci: e₁² ≠ 0 di S(V); e₁ ∧ e₁ = 0 di ΛV)</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada aljabar yang dibangun dari ruang vektor atas ℤ₂. Tidak dibahas generalisasi aljabar tersebut atas gelanggang.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-12D, B29-13B, B29-18B; Pemakai: B29-18D; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products).</p>
</details>

<details>
<summary><h3>D. Tindakan pada pangkat tertinggi</h3></summary>
<p><strong>Catatan:</strong> Perhitungan berikut berlaku untuk peta linear pada ruang berdimensi dua. Koefisien hasil kali baji diperiksa langsung, bukan diasumsikan dari rumus determinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung tindakan peta linear pada Λ²V dan memeriksa koefisiennya secara langsung.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung hasil kali baji citra dua vektor basis; • membandingkan koefisien dengan determinan; • menafsirkan tindakan pada ruang satu dimensi Λ²V.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika V berdimensi dua dengan basis e₁, e₂ dan A: V → V linear, peta induksi Λ²A mengirim v ∧ w ke A(v) ∧ A(w). Karena Λ²V dibentang oleh e₁ ∧ e₂, tindakan tersebut dikalikan satu skalar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk pembalikan basis S(e₁) = e₂ dan S(e₂) = e₁, hitung Λ²S(e₁ ∧ e₂) = e₂ ∧ e₁ = −(e₁ ∧ e₂). Langkah 2: Bandingkan dengan peta non-linear Q(x₁, x₂) = (x₁², x₂²) yang gagal menginduksi Λ²Q karena tidak menjaga relasi bilinearitas. Langkah 3: Simpulkan bahwa hanya peta linear yang menginduksi tindakan skalar Λ²A pada garis satu dimensi Λ²V, sekaligus peka terhadap pembalikan urutan basis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pembalikan basis S([[0,1],[1,0]]) membalik orientasi dengan faktor −1 pada Λ²V, sedangkan P(x, y) = (2x, 3y) menskalakan e₁ ∧ e₂ menjadi 6(e₁ ∧ e₂). Latihan: Jika T memetakan e₁ ↦ e₁ + e₂ dan e₂ ↦ 2e₁ + 2e₂, berapakah Λ²T(e₁ ∧ e₂) dan mengapa? (Kunci: 0, sebab citra kedua vektor basis bergantung linear.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan dibatasi pada ruang berdimensi dua. Kesamaan umum antara tindakan pada Λ²V dan determinan mengikuti perhitungan yang sama untuk entri matriks umum, tetapi pembuktian umum tidak diperluas di sini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-14D, B29-15B; Pemakai: B29-18E; Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products).</p>
</details>

<details>
<summary><h3>E. Batas pemakaian tensor</h3></summary>
<p><strong>Catatan:</strong> Identifikasi tensor dan rumus yang dibahas di sini berlaku pada ruang vektor atas medan dengan hipotesis yang dinyatakan. Pemakaian pada modul atau struktur lain perlu diperiksa tersendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan domain dan hipotesis sebelum menggunakan hasil tentang tensor, kontraksi, atau dimensi.</p>
<h4>Poin bahasan</h4>
<p>• Membedakan tensor ruang vektor dari tensor modul; • menjelaskan kontraksi dan ruang peta linear; • mencatat batas penerapan hasil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ruang berdimensi hingga V dan W atas k, kontraksi memberi isomorfisme V* ⊗ W → Hom(V,W), dengan φ ⊗ w ↦ (v ↦ φ(v)w). Tensor modul atas gelanggang menggunakan relasi penyeimbangan yang sesuai dan tidak otomatis memiliki semua sifat ruang vektor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis domain yang dipakai, misalnya V ⊗ₖ W, serta medan k dan dimensi ruangnya. Langkah 2: Jika memakai kontraksi, nyatakan peta V* ⊗ W → Hom(V,W) dan periksa bahwa V berdimensi hingga. Langkah 3: Jika skalar berasal dari gelanggang atau objek memiliki struktur tambahan, periksa relasi dan hipotesis sebelum menerapkan hasil ruang vektor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Perkalian ℚ ⊗ℚ ℚ → ℚ mengirim 2 ⊗ 3 ke 6; peta ini merupakan isomorfisme ruang vektor atas ℚ. Latihan: Untuk V = ℚ² dan W = ℚ³, tentukan dimensi V ⊗ℚ W. (Kunci: 6)</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas Tor, geometri, topologi, atau struktur tambahan pada ruang. Hasil tentang ruang vektor tidak boleh dipindahkan ke modul atas gelanggang tanpa pembuktian dan hipotesis yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-18A, B29-18B, B29-18C, B29-18D; Pemakai: Tidak ada (subbab penutup buku); Sumber: David S. Dummit &amp; Richard M. Foote, Abstract Algebra, Ed. 3 (2004), Bab 10 (§10.4) dan Bab 11 (§11.3–§11.5); Steven Roman, Advanced Linear Algebra, Ed. 3 (2008), Bab 14 (Tensor Products).</p>
</details>
</details>
