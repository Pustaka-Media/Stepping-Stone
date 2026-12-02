<h1>Nilai Eigen dan Diagonalisasi: Spektrum Matriks dan Bentuk Kanonik</h1>

<h2>Daftar Bab Buku 11</h2>

<details>
<summary><h2>Bab 1: Nilai eigen sebagai arah yang dipertahankan</h2></summary>

<p><strong>Catatan:</strong> Memakai kernel dan peta Buku 09 untuk merumuskan pertanyaan spektral baru, bukan membangun ulang ruang vektor.</p>

  <details>
  <summary><h3>A. Definisi nilai dan vektor eigen</h3></summary>

  <p><strong>Catatan:</strong> Larangan v=0 diperlukan karena nol memenuhi persamaan untuk setiap λ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji pasangan eigen dengan vektor nonnol.</p>

  <h4>Poin bahasan</h4>
  <p>operator; skalar; persamaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Av=λv dengan v≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung Av → bandingkan λv → cek nonnol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;0,3],v=(1,0),λ=2 memenuhi persamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>A persegi atau operator V→V; medan dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel peta Buku 09 memberi kriteria Bab 1B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Kernel bergeser sebagai ruang eigen</h3></summary>

  <p><strong>Catatan:</strong> Himpunan vektor eigen saja tanpa nol bukan ruang eigen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan E_λ termasuk nol meski vektor eigen tidak.</p>

  <h4>Poin bahasan</h4>
  <p>ker(A−λI); subspace; basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E_λ=ker(A−λI).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>geser operator → selesaikan sistem homogen → pisahkan nol dari vektor eigen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;0,3] memberi E₂=span(1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>E_λ didefinisikan untuk setiap λ; eigen iff E_λ≠{0}.</p>

  <h4>Keterkaitan</h4>
  <p>Perhitungan basis rinci diterapkan pada Bab 3A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Nol sebagai nilai eigen</h3></summary>

  <p><strong>Catatan:</strong> Nilai eigen nol sah dan dapat muncul dalam basis eigen lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan singularitas setara nilai eigen nol.</p>

  <h4>Poin bahasan</h4>
  <p>kernel; invertibilitas; persegi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>0 eigen iff ker A≠{0} iff det A=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan kriteria Buku 08–09 → buktikan dua arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(0,2) singular dan mempunyai vektor eigen (1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran hingga persegi; bukan klaim matriks singular tak dapat didiagonalkan.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh pembanding invertibilitas ada pada Bab 6E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Operator dan matriks representasi</h3></summary>

  <p><strong>Catatan:</strong> Eigen adalah sifat operator, bukan kebetulan angka pada satu representasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan persamaan eigen melalui peta koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>T; basis B; [v]B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T(v)=λv iff [T]B[v]B=λ[v]B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>terapkan peta koordinat pada kedua sisi → gunakan bijeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T(a+bt)=2a+3bt pada P₁ memiliki basis eigen (1,t).</p>

  <h4>Batas Cakupan</h4>
  <p>Domain dan kodomain sama, basis yang sama pada kedua sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan spektrum di bawah keserupaan dibuktikan Bab 5B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Skala vektor eigen dan makna arah</h3></summary>

  <p><strong>Catatan:</strong> Banyak vektor eigen tidak sama dengan banyak arah independen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan nonkeunikan vektor eigen tanpa mengubah nilai.</p>

  <h4>Poin bahasan</h4>
  <p>kelipatan nonnol; ray; ruang eigen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A(cv)=λ(cv) bila c≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan linearitas → cek nonnol → bandingkan contoh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,1) dan (−2,−2) eigen A=[2,1;0,3] untuk λ=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjumlah vektor eigen dengan nilai berbeda umumnya bukan vektor eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Independensi lintas nilai dibuktikan Bab 4B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Polinomial karakteristik dan pencarian spektrum</h2></summary>

<p><strong>Catatan:</strong> Mengikat prosedur determinan pada medan skalar, konvensi tanda dan hitungan multiplisitas.</p>

  <details>
  <summary><h3>A. Konvensi monik det(tI−A)</h3></summary>

  <p><strong>Catatan:</strong> Konvensi monik dipertahankan sampai polinomial minimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan polinomial karakteristik tanpa mencampur tanda.</p>

  <h4>Poin bahasan</h4>
  <p>χ_A; derajat n; coefficient.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_A(t)=det(tI−A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>susun tI−A → ekspansi determinan → cek monik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;0,3] memberi t²−5t+6.</p>

  <h4>Batas Cakupan</h4>
  <p>det(A−tI) berbeda faktor (−1)^n; akar sama tetapi koefisien jangan dicampur.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai determinan Buku 08 dan kriteria Bab 2B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Akar karakteristik tepat nilai eigen</h3></summary>

  <p><strong>Catatan:</strong> Determinan mencari kandidat nilai, bukan langsung memberikan basis vektor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan χ_A(λ)=0 iff kernel bergeser nontrivial.</p>

  <h4>Poin bahasan</h4>
  <p>singular; shifted matrix; field.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(λI−A)=0 iff E_λ≠{0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pakai teorema invertibilitas → ubah tanda matriks → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>χ_A(2)=0 dan (A−2I)(1,0)=0.</p>

  <h4>Batas Cakupan</h4>
  <p>λ berada dalam medan yang dipakai; akar di ekstensi tidak otomatis eigen real.</p>

  <h4>Keterkaitan</h4>
  <p>Basis kandidat dihitung Bab 3A–B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Koefisien trace dan determinan</h3></summary>

  <p><strong>Catatan:</strong> Dua invariant saja tidak cukup menentukan keserupaan pada ukuran besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca jumlah serta produk nilai eigen dengan multiplisitas.</p>

  <h4>Poin bahasan</h4>
  <p>coefficient; trace; constant term.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σλ_j=tr A, Πλ_j=det A ketika χ split.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan koefisien faktorisasi monik → uji pada matriks kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>λ=2,3 memberi jumlah 5 dan produk 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus hitungan di ℂ selalu mencakup multiplisitas; bukan metode mencari semua vektor eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Keterbatasan invariant muncul pada Bab 5D dan Bab 15. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Matriks segitiga dan diagonal</h3></summary>

  <p><strong>Catatan:</strong> Struktur segitiga memudahkan nilai, tetapi entri luar diagonal tetap dapat menggagalkan eigenbasis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca spektrum dari diagonal untuk struktur yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>segitiga; determinant product; multiplisitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_A(t)=Π(t−a_jj) untuk A segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan determinan segitiga → identifikasi akar beserta pengulangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,7,1;0,2,4;0,0,5] mempunyai nilai 2,2,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Entri diagonal matriks umum tidak otomatis nilai eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh berulang diperiksa Bab 4C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Medan split dan teorema dasar aljabar</h3></summary>

  <p><strong>Catatan:</strong> Ada akar kompleks lengkap masih dapat menyisakan kekurangan vektor eigen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan kapan semua akar tersedia sebagai skalar.</p>

  <h4>Poin bahasan</h4>
  <p>ℝ; ℂ; characteristic split.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>setiap χ derajat n memiliki n akar di ℂ dengan multiplisitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan hasil Buku 10 → pisahkan real/nonreal → tetapkan medan sebelum klaim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[0,−1;1,0] mempunyai χ=t²+1 yang tidak split di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema dasar aljabar ulang atau menganggap split berarti dapat didiagonalkan.</p>

  <h4>Keterkaitan</h4>
  <p>Dijelaskan pada Bab 7C dan teori Jordan Bab 14. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Menghitung basis ruang eigen</h2></summary>

<p><strong>Catatan:</strong> Menerapkan sistem homogen pada matriks bergeser dengan pemeriksaan pasangan secara langsung.</p>

  <details>
  <summary><h3>A. Eliminasi pada A−λI</h3></summary>

  <p><strong>Catatan:</strong> Langkah akhir substitusi Av=λv menguji kesalahan geser tanda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh ruang eigen dari parameter.</p>

  <h4>Poin bahasan</h4>
  <p>row reduction; free variables; basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E_λ=solution(A−λI)v=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>susun matriks → eliminasi → parameterkan → pilih basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;0,3], λ=3 memberi x=y sehingga basis (1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>λ harus sudah kandidat; basis diambil sebagai vektor domain, bukan baris RREF.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Buku 07 dan definisi Bab 1B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Mendeteksi kandidat nilai yang salah</h3></summary>

  <p><strong>Catatan:</strong> Metode verifikasi dapat menolak kesalahan akar sebelum membangun matriks P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak λ bila sistem hanya punya solusi nol.</p>

  <h4>Poin bahasan</h4>
  <p>rank penuh; kernel trivial; rejection.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>rank(A−λI)=n ⇒ E_λ={0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eliminasi → lihat tiada free variable → tolak kandidat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=diag(2,3), λ=4 memberi hanya v=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Vektor nol tidak digunakan untuk menyelamatkan kandidat nilai.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung kriteria karakteristik Bab 2B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Ruang eigen untuk nilai berulang</h3></summary>

  <p><strong>Catatan:</strong> Pengulangan akar tidak memberi pengulangan vektor independen secara otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi bukan menghitung salinan nilai.</p>

  <h4>Poin bahasan</h4>
  <p>scalar matrix; defective; free variable.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E₂(2I₂)=ℝ², E₂([2,1;0,2])=span(e₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kurangkan 2I → bandingkan rank → tulis basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>dua matriks sama-sama χ=(t−2)² tetapi dim ruang eigen 2 dan 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Medan ℝ atau ℂ sama untuk contoh ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perbedaan multiplisitas Bab 4A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan basis ruang eigen</h3></summary>

  <p><strong>Catatan:</strong> Penempatan label sejak awal mencegah D tertukar dari urutan P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar calon basis eigen dengan label nilai.</p>

  <h4>Poin bahasan</h4>
  <p>bases per λ; jumlah langsung; ordering.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>gabungkan basis E_λ untuk λ berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung tiap basis → beri label λ pada tiap kolom → cek total panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=[2,1;0,3], kolom (1,0),(1,1) berlabel 2,3.</p>

  <h4>Batas Cakupan</h4>
  <p>Alasan bebas lintas nilai dibuktikan Bab 4B; jumlah bisa kurang dari n.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur diagonalisasi Bab 6B memakai daftar ini. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Eigen pada ruang polinomial kecil</h3></summary>

  <p><strong>Catatan:</strong> Contoh abstrak menunjukkan hitungan spektrum tidak terbatas pada tuple yang diberikan sejak awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari basis eigen operator nonkoordinat.</p>

  <h4>Poin bahasan</h4>
  <p>P₂; coefficient scaling; standard monomial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T(a+bt+ct²)=a+2bt+3ct².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>terapkan pada 1,t,t² → baca nilai → buktikan basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>nilai eigen 1,2,3 dengan vektor eigen 1,t,t².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai diferensiasi/integrasi polinomial sebagai operasi peta.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungkan representasi Buku 09 dan Bab 1D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Multiplisitas dan independensi spektral</h2></summary>

<p><strong>Catatan:</strong> Memisahkan hitungan akar dari dimensi arah dan membuktikan alasan penggabungan ruang eigen sah.</p>

  <details>
  <summary><h3>A. Multiplisitas aljabar dan geometrik</h3></summary>

  <p><strong>Catatan:</strong> Istilah multiplisitas tanpa penjelasan jenisnya mudah menyembunyikan kesimpulan salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan dua ukuran yang tidak saling menggantikan.</p>

  <h4>Poin bahasan</h4>
  <p>m_alg; m_geo; characteristic root.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>m_alg(λ)=orde akar χ, m_geo(λ)=dim E_λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>faktorkan χ → eliminasi A−λI → bandingkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;0,2] mempunyai m_alg=2,m_geo=1.</p>

  <h4>Batas Cakupan</h4>
  <p>λ benar-benar eigen; m_geo minimal 1.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam kriteria Bab 6C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Independensi vektor eigen untuk nilai berbeda</h3></summary>

  <p><strong>Catatan:</strong> Faktor λ_j−λ_k yang tidak nol adalah alasan relasi dapat diperkecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan daftar eigen lintas nilai bebas.</p>

  <h4>Poin bahasan</h4>
  <p>minimal relation; shifted operator; induction.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v_j dengan λ_j berbeda semuanya bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil relasi terpendek → terapkan A−λ_kI → relasi lebih pendek dengan koefisien nonnol → kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>nilai eigen 2,3 pada contoh A memberi dua vektor bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Satu vektor nonnol dipilih per nilai; tidak mengatakan semua vektor di satu ruang eigen bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Membenarkan daftar gabungan Bab 3D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Batas geometrik oleh aljabar</h3></summary>

  <p><strong>Catatan:</strong> Pertidaksamaan harus dibuktikan dari struktur, bukan banyak contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dim E_λ≤m_alg(λ).</p>

  <h4>Poin bahasan</h4>
  <p>extend basis; invariant ruang eigen; block segitiga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>basis E_λ panjang r memberi faktor (t−λ)^r pada χ_A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>perluas basis E_λ → matriks [λI,B;0,C] → faktorkan determinan blok segitiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>dim E₂=1≤2 untuk shear bergeser.</p>

  <h4>Batas Cakupan</h4>
  <p>Turunan bukti lokal memakai hasil basis Buku 09 dan determinan Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar jumlah dimensi Bab 6C dan tergeneralisasi space Bab 12. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Nilai berbeda cukup tetapi bukan perlu</h3></summary>

  <p><strong>Catatan:</strong> Keberhasilan eigenbasis ditentukan jumlah arah, bukan banyak nilai berbeda saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi dua jenis matriks dapat didiagonalkan.</p>

  <h4>Poin bahasan</h4>
  <p>n distinct; repeated eigenbasis; examples.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I_n dapat didiagonalkan meski hanya satu nilai eigen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan teorema independensi → bandingkan scalar matrix → simpulkan satu arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(2,2,3) mempunyai eigenbasis standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengubah kondisi cukup menjadi iff.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria iff yang benar pada Bab 6A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Defective dan kekurangan arah</h3></summary>

  <p><strong>Catatan:</strong> Kekurangan arah menjadi motivasi tergeneralisasi vektor eigen, bukan bukti bentuk kanonik sudah ditemukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kegagalan diagonalisasi melalui total dimensi.</p>

  <h4>Poin bahasan</h4>
  <p>defect; split; sum ruang-ruang eigen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ split tetapi Σdim E_λ lebih kecil dari n ⇒ defective.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung semua ruang-ruang eigen → jumlahkan dimensinya → jelaskan vektor yang kurang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(2) mempunyai hanya satu arah eigen untuk ruang dimensi dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah defective di sini untuk kekurangan basis eigen pada medan split.</p>

  <h4>Keterkaitan</h4>
  <p>Diperbaiki dengan rantai Jordan Bab 13. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>F. Jumlah dua vektor eigen dan kapan tetap eigen</h3></summary>

  <p><strong>Catatan:</strong> Ketertutupan berlaku pada ruang eigen termasuk nol, bukan pada semua vektor eigen berbagai nilai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji penjumlahan dengan membedakan nilai sama dan berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>same ruang eigen; independent values; sum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Av=λv,Aw=μw.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bila λ=μ gunakan linearitas; bila λ≠μ dan v,w nonnol gunakan independensi untuk menolak eigen pada v+w.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk diag(2,3), e₁+e₂ bukan vektor eigen.</p>

  <h4>Batas Cakupan</h4>
  <p>Jumlah bisa nol jika nilai sama; nol bukan vektor eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 1E dan independensi Bab 4B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keserupaan dan invariant representasi</h2></summary>

<p><strong>Catatan:</strong> Membedakan pergantian basis dari eliminasi serta memilih invariant yang cukup dan yang tidak.</p>

  <details>
  <summary><h3>A. Keserupaan (similarity) berasal dari satu operator</h3></summary>

  <p><strong>Catatan:</strong> Rumus Buku 09 digunakan sebagai prasyarat, bukan dibangun ulang sepanjang bab.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan B=P⁻¹AP dengan arah basis jelas.</p>

  <h4>Poin bahasan</h4>
  <p>P old←new; operator; basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[v]lama=P[v]baru ⇒ B=P⁻¹AP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis diagram → substitusi → simpulkan AP=PB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;0,3], P=[1,1;0,1] memberi B=diag(2,3).</p>

  <h4>Batas Cakupan</h4>
  <p>P invertibel; domain dan kodomain operator sama.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai pergantian basis Buku 09 Bab 14C–D untuk endomorfisme (R=S=P), lalu memilih eigenbasis pada Bab 6. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Karakteristik dan ruang eigen di bawah keserupaan</h3></summary>

  <p><strong>Catatan:</strong> Vektor eigen koordinat berubah, tetapi jumlah arah untuk λ tidak berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan nilai eigen dan dim ruang eigen invariant.</p>

  <h4>Poin bahasan</h4>
  <p>conjugation; determinant; map P.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ker(B−λI)=P⁻¹ker(A−λI).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>faktorkan B−λI → tarik kernel → ambil dimensi; determinan memberi χ sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E₃(B)=span(e₂) dipetakan P ke span(1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>B=P⁻¹AP dengan P invertibel.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai membedakan kandidat similar pada Bab 5D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Row equivalence bukan keserupaan</h3></summary>

  <p><strong>Catatan:</strong> Tujuan operasi harus dibedakan agar metode benar tidak dipakai pada objek salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak pemakaian RREF untuk menentukan spektrum.</p>

  <h4>Poin bahasan</h4>
  <p>left multiplication; conjugation; invariant lost.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>EA dan P⁻¹AP adalah operasi berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>beri contoh → hitung nilai eigen sebelum/sesudah → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(2,3) ber-RREF I₂ tetapi nilai eigen berubah dari 2,3 ke 1,1.</p>

  <h4>Batas Cakupan</h4>
  <p>RREF tetap alat menghitung kernel A−λI, bukan pengganti A dalam pertanyaan eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07 dan Bab 3A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Invariant sama belum berarti similar</h3></summary>

  <p><strong>Catatan:</strong> Memilih invariant lebih halus diperlukan untuk bentuk kanonik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klasifikasi hanya dari trace,det atau χ.</p>

  <h4>Poin bahasan</h4>
  <p>repeated root; kernel dimensions; counterexample.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ(2I₂)=χ(J₂(2))=(t−2)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan m_geo → gunakan invariansi Bab 5B → tolak keserupaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>trace 4 dan det 4 sama, tetapi dua matriks tersebut tidak similar.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan invariant perlu tetapi bisa tidak cukup.</p>

  <h4>Keterkaitan</h4>
  <p>Urutan nullitas Bab 15 memberi informasi tambahan. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Nonkeunikan basis versus keunikan struktur</h3></summary>

  <p><strong>Catatan:</strong> Bentuk kanonik unik sampai urutan blok tidak berarti matriks pengubah basis unik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan banyak P dari invariant blok.</p>

  <h4>Poin bahasan</h4>
  <p>vektor eigen scaling; permutation; canonical data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>mengganti skala kolom eigen tak nol tidak mengubah bentuk D bila urutan sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih dua P → cek AP=PD keduanya → bedakan data spektral.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P dan P diag(2,3) dapat diagonalize A yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Permutasi kolom P harus diikuti permutasi D.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip ini dibawa ke Jordan Bab 14E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Diagonalisasi dan sertifikat AP=PD</h2></summary>

<p><strong>Catatan:</strong> Membuat keputusan dapat didiagonalkan disertai bukti kolom dan pemeriksaan dua arah yang cukup.</p>

  <details>
  <summary><h3>A. Teorema eigenbasis iff dapat didiagonalkan</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan kolom memberi bukti lebih transparan daripada hanya mencetak hasil inverse.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan A=PDP⁻¹ setara basis eigen.</p>

  <h4>Poin bahasan</h4>
  <p>invertible columns; matching labels; two directions.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AP=PD iff Av_j=λ_jv_j pada tiap kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan dari basis eigen → P invertibel; sebaliknya baca kolom P dari AP=PD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;0,3] dengan P=[1,1;0,1],D=diag(2,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Semua matriks n×n di medan sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3D dan keserupaan Bab 5A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur diagonalisasi lengkap</h3></summary>

  <p><strong>Catatan:</strong> Output gagal adalah kesimpulan sah bila disertai dimensi yang kurang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan P,D atau alasan gagal.</p>

  <h4>Poin bahasan</h4>
  <p>roots; bases; count; verification.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ → E_λ → jumlah basis → P,D → AP=PD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>lakukan urutan tersebut → cek det P atau rank P → cocokkan urutan diagonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=[2,1;0,3], AP=PD=[2,3;0,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Jika total basis kurang n, jangan menambah vektor bukan eigen demi melengkapi P.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 2–4 tanpa mengulang teori eliminasi. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria multiplisitas pada polinomial split</h3></summary>

  <p><strong>Catatan:</strong> Kriteria ini menutup celah antara hitungan akar dan hitungan arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan iff m_geo=m_alg untuk setiap nilai.</p>

  <h4>Poin bahasan</h4>
  <p>direct ruang eigen sum; total n; inequalities.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ split ⇒ dapat didiagonalkan iff Σdim E_λ=n iff tiap m_geo=m_alg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan independensi lintas ruang-ruang eigen → jumlah dimensi → gunakan Σm_alg=n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(2,2,3) lolos; diag(J₂(2),3) gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Split wajib; tanpa itu eigen real dapat hilang.</p>

  <h4>Keterkaitan</h4>
  <p>Tergeneralisasi space Bab 12 mengisi dimensi yang hilang. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Permutasi dan normalisasi kolom</h3></summary>

  <p><strong>Catatan:</strong> Unit vektor eigen tidak otomatis saling ortogonal pada matriks nonsimetris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi sertifikat tanpa merusak pasangan.</p>

  <h4>Poin bahasan</h4>
  <p>scale; order; vektor eigen freedom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P′=PC dengan C diagonal invertibel memberi D sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa kolom berskala → permutasikan bersama D bila urutan berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>menukar kolom contoh A memberi D′=diag(3,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Normalisasi unit tidak wajib untuk diagonalisasi umum.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan diagonalisasi ortogonal dibahas Bab 20. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Invertibel dan dapat didiagonalkan adalah dua pertanyaan</h3></summary>

  <p><strong>Catatan:</strong> Sifat invers tidak mengukur kelengkapan arah eigen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasi empat kombinasi sifat.</p>

  <h4>Poin bahasan</h4>
  <p>zero nilai eigen; defective; diagonal matrix.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>invertibel iff 0 bukan nilai eigen, dapat didiagonalkan iff eigenbasis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih empat contoh → cek kernel dan arah → pisahkan kriteria.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>I₂: keduanya; diag(0,1): hanya dapat didiagonalkan; J₂(1): hanya invertibel; J₂(0): keduanya gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh dalam ℝ atau ℂ.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 1C dan menyiapkan uji integratif Bab 23A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Spektrum real dan kompleks</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan pengaruh medan serta pasangan konjugat tanpa mengambil teori fungsi kompleks Buku 10.</p>

  <details>
  <summary><h3>A. Eigen kompleks dari sistem homogen</h3></summary>

  <p><strong>Catatan:</strong> Medan perlu ditulis pada basis agar hasil tidak disalahartikan sebagai basis real.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung vektor dengan aritmetika kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>λ=i; kernel; nonzero.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R=[0,−1;1,0] dan E_i=span(1,−i) di ℂ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>susun R−iI → selesaikan → substitusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R(1,−i)=(i,1)=i(1,−i).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kompleks menggunakan aljabar Buku 10, tidak holomorfi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh perubahan medan Bab 7C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Pasangan konjugat untuk matriks real</h3></summary>

  <p><strong>Catatan:</strong> Tanda garis konjugasi yang hilang saat ekstraksi harus ditulis kembali.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan conjugate eigenpair.</p>

  <h4>Poin bahasan</h4>
  <p>A real; conj; conjugate root.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Av=λv ⇒ A conj(v)=conj(λ)conj(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>konjugasi persamaan → gunakan A real → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>λ=i,v=(1,−i) menghasilkan λ=−i,v=(1,i) untuk R.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika A kompleks umum, A tidak sama dengan conj(A); implikasi ini tidak otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pasangan akar Buku 10 dengan representasi Bab 7D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Dapat didiagonalkan di ℂ tetapi tidak di ℝ</h3></summary>

  <p><strong>Catatan:</strong> Perluasan medan menyelesaikan kekurangan nilai, bukan semua kekurangan arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua klaim pada operator real yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>scalar extension; complex basis; real obstruction.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R memiliki χ=t²+1, tidak eigenbasis real tetapi dua vektor eigen kompleks bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan tiada akar real → bangun dua kolom kompleks → cek invertibel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P=[1,1;−i,i], D=diag(i,−i) memberi RP=PD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengatakan setiap matriks real dapat didiagonalkan setelah ke ℂ; Jordan tetap mungkin.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan defective split Bab 4E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Blok real dari sepasang eigen kompleks</h3></summary>

  <p><strong>Catatan:</strong> Tanda blok bergantung urutan dan pilihan w, sehingga harus dicek lewat kolom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun bentuk 2×2 real melalui bagian real/imajiner.</p>

  <h4>Poin bahasan</h4>
  <p>v=u+iw; λ=a+ib; real basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Au=au−bw, Aw=bu+aw.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cocokkan komponen Av=λv → buktikan u,w bebas untuk b≠0 → susun basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,−3;3,2] dengan λ=2+3i dan v=(1,−i): Av=(2+3i, 3−2i)=λv; di sini u=(1,0), w=(0,−1), sehingga basis (u,−w) adalah basis standar dan blok realnya [2,−3;3,2]. Latihan: verifikasi pasangan konjugat λ=2−3i dengan v=(1,i).</p>

  <h4>Batas Cakupan</h4>
  <p>A real,b≠0; rumus diturunkan lokal, bukan klaim bagian sumber yang belum dibaca.</p>

  <h4>Keterkaitan</h4>
  <p>Bukan diagonalisasi real; mengantar bentuk blok Bab 14D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Matriks kompleks belum tentu Hermitian</h3></summary>

  <p><strong>Catatan:</strong> Teorema Hermitian nanti menambahkan struktur yang benar-benar kuat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan semua eigen ada dari kelas spektral khusus.</p>

  <h4>Poin bahasan</h4>
  <p>split; defective; adjoint.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>J₂(i) memiliki dua akar i menurut multiplisitas tetapi satu arah eigen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung kernel J−iI → bandingkan dengan dimensi → cek A*≠A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[i,1;0,i] tidak dapat didiagonalkan di ℂ.</p>

  <h4>Batas Cakupan</h4>
  <p>Kehadiran skalar kompleks tidak menjamin basis eigen ataupun nilai eigen real.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan batas Bab 21A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pangkat matriks dan rekursi diskret</h2></summary>

<p><strong>Catatan:</strong> Memakai eigenbasis untuk rumus pangkat eksak, bukan mengembangkan algoritme numerik produksi.</p>

  <details>
  <summary><h3>A. Pangkat nonnegatif dari diagonalisasi</h3></summary>

  <p><strong>Catatan:</strong> Pembatalan P⁻¹P adalah alasan rumus bekerja, bukan sifat distributif pangkat umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung A^k melalui D^k.</p>

  <h4>Poin bahasan</h4>
  <p>cancellation; k integer; nilai eigen powers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A^k=PD^kP⁻¹ untuk k≥0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan dua faktor → buktikan induksi → baca diagonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;0,3] memberi A²=[4,5;0,9].</p>

  <h4>Batas Cakupan</h4>
  <p>k=0 memberi I; tidak memangkatkan tiap entri A.</p>

  <h4>Keterkaitan</h4>
  <p>Polinomial A menggunakan ide serupa pada Bab 18. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>B. Rumus umum untuk matriks segitiga yang dapat didiagonalkan</h3></summary>

  <p><strong>Catatan:</strong> Kasus k=0 menguji konstanta dan posisi entri sebelum rumus dipakai jauh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan seluruh deret pangkat dari satu eigenbasis.</p>

  <h4>Poin bahasan</h4>
  <p>offdiagonal; 2^k; 3^k.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[2,1;0,3]^k=[2^k,3^k−2^k;0,3^k].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pakai P,D Bab 6 → kalikan simbolik → cek k=0,1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>k=3 memberi [8,19;0,27].</p>

  <h4>Batas Cakupan</h4>
  <p>k bulat nonnegatif; bentuk ini khusus contoh, bukan setiap segitiga.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai sertifikat Bab 6B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Pangkat negatif ketika invertibel</h3></summary>

  <p><strong>Catatan:</strong> Keberhasilan diagonalisasi tidak menghapus syarat inverse.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai nilai eigen reciprocal dengan domain yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>no zero λ; negative k; inverse.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A⁻k=PD⁻kP⁻¹ jika semua λ≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa nol eigen → invert D → gunakan pangkat positif inverse.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(2,3)⁻¹=diag(1/2,1/3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mendefinisikan pangkat negatif pada matriks singular meski dapat didiagonalkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan dua pertanyaan Bab 6E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Rekursi diskret dua komponen</h3></summary>

  <p><strong>Catatan:</strong> Menentukan kondisi awal penting karena spektrum saja tidak menentukan orbit tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan x_(k+1)=Ax_k melalui koefisien eigen.</p>

  <h4>Poin bahasan</h4>
  <p>initial state; coordinate; powers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_k=PD^kP⁻¹x₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ubah x₀ ke basis eigen → kalikan tiap mode → rekonstruksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;0,3],x₀=(0,1) memberi x_k=(3^k−2^k,3^k).</p>

  <h4>Batas Cakupan</h4>
  <p>k≥0; bukan sistem diferensial kontinu atau teori Markov lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung rumus Bab 8B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

  <details>
  <summary><h3>E. Batas dinamika dan nilai eigen satu</h3></summary>

  <p><strong>Catatan:</strong> Arah tergeneralisasi dapat tumbuh walaupun diagonal tidak membesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak kesimpulan stabil hanya dari |λ|≤1.</p>

  <h4>Poin bahasan</h4>
  <p>Jordan growth; initial direction; spectral radius.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>J₂(1)^k=[1,k;0,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung pangkat dari nilpoten → uji x₀=e₂ → lihat pertumbuhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x_k=(k,1) tidak terbatas meski semua nilai eigen 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada tahap ini rumus dapat dibuktikan induksi; Jordan formal disusun Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar kebutuhan nilpoten Bab 10 dan pangkat Jordan Bab 18D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Subruang invariant dan representasi blok</h2></summary>

<p><strong>Catatan:</strong> Menambah syarat invariant pada pelengkap aljabar agar pembagian ruang sesuai aksi operator.</p>

  <details>
  <summary><h3>A. Definisi invariant dan restriksi operator</h3></summary>

  <p><strong>Catatan:</strong> Cukup menguji basis setelah alasan linearitas disebut, bukan mencoba beberapa titik acak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah A(U)⊆U.</p>

  <h4>Poin bahasan</h4>
  <p>subspace; image basis; restriction.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U invariant iff citra tiap vektor basis U berada di U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>uji basis → gunakan linearitas untuk semua U → bentuk restriksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(2) menjaga span(e₁).</p>

  <h4>Batas Cakupan</h4>
  <p>U≤V dan A:V→V; tidak setiap subruang invariant.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan restriksi Buku 09 dan menuju blok Bab 9B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Basis diawali subruang invariant</h3></summary>

  <p><strong>Catatan:</strong> Nol di satu blok tidak otomatis berarti dekomposisi jumlah langsung invariant.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan blok segitiga dari urutan basis.</p>

  <h4>Poin bahasan</h4>
  <p>extend basis; lower-left zero; restriction matrix.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A_B=[B,C;0,D] bila basis U di awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis citra basis U → lihat koordinat komponen luar nol → baca blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(2) dengan U=span(e₁) berbentuk [2,1;0,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Blok C boleh nonnol meski U invariant.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap invariant diuji Bab 9C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Pelengkap aljabar tidak otomatis invariant</h3></summary>

  <p><strong>Catatan:</strong> Titik gagal ada pada citra komponen, bukan pada keunikan dekomposisi vektornya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi penyangkal pada pemilihan sembarang pelengkap.</p>

  <h4>Poin bahasan</h4>
  <p>jumlah langsung; offdiagonal; eigenline.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ℝ²=span(e₁)⊕span(e₂) tetapi J₂(2)e₂=e₁+2e₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek jumlah langsung → cek image e₂ → tolak invariansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>W=span(e₂) bukan invariant untuk J₂(2).</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat pelengkap dari Buku 09 berbeda dari pelengkap invariant.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan blok segitiga Bab 9B dari blok diagonal Bab 9D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Jumlah langsung invariant dan blok diagonal</h3></summary>

  <p><strong>Catatan:</strong> Dua blok nol mencerminkan dua klaim pelestarian yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua restriksi terpisah memberi blok diagonal.</p>

  <h4>Poin bahasan</h4>
  <p>U⊕W; both invariant; basis concatenation.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V=U⊕W dan dua invariant ⇒ [A]=diag(A|U,A|W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gabungkan basis → periksa citra dua sisi → hilangkan dua blok silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(2,3) menjaga kedua sumbu sehingga bloknya terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua subruang wajib invariant, bukan hanya salah satunya.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk tergeneralisasi ruang eigen decomposition Bab 12. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Kernel dan image polinomial A invariant</h3></summary>

  <p><strong>Catatan:</strong> Komutasi menyediakan alasan invariansi tanpa harus mencari basis eksplisit lebih dulu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sumber subruang invariant yang sistematis.</p>

  <h4>Poin bahasan</h4>
  <p>commuting; p(A); kernel/image.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A p(A)=p(A)A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan komutasi setiap pangkat → jika p(A)v=0 maka p(A)Av=0; jika w=p(A)v maka Aw=p(A)Av.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ker(A−λI)^k dan image(A−λI)^k invariant.</p>

  <h4>Batas Cakupan</h4>
  <p>Polinomial dalam operator yang sama; matriks sembarang tidak selalu commute.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar stabilisasi Bab 11 dan dekomposisi Bab 12. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>F. Subruang siklik dari orbit satu vektor</h3></summary>

  <p><strong>Catatan:</strong> Pilihan v menentukan seberapa banyak ruang dapat dijangkau oleh satu chain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun ruang invariant yang dibangkitkan satu orbit.</p>

  <h4>Poin bahasan</h4>
  <p>Krylov span aljabar; powers; termination.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U=span(v,Av,A²v,…).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan ketergantungan hingga untuk menutup daftar → cek AU⊆U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₃(0) dengan v=e₃ memberi U=ℝ³, tetapi v=e₁ hanya span(e₁).</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah orbit di sini aljabar eksak; tidak membangun metode Krylov numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9E dengan top vector Bab 13A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Operator nilpoten dan ukuran kehilangan arah</h2></summary>

<p><strong>Catatan:</strong> Memahami blok nol sebagai struktur dasar sebelum menambah nilai eigen pada diagonal Jordan.</p>

  <details>
  <summary><h3>A. Definisi dan indeks nilpotensi</h3></summary>

  <p><strong>Catatan:</strong> Menemukan satu pangkat nol memberi batas atas indeks, belum tentu indeks minimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pangkat pertama yang menjadi nol.</p>

  <h4>Poin bahasan</h4>
  <p>N^r=0; minimal r; zero operator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>indeks r berarti N^r=0 dan N^(r−1)≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung pangkat → temukan nol pertama → beri saksi pangkat sebelumnya nonnol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>N=[0,1;0,0] memiliki indeks 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang nonnol; operator nol berindeks 1.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai membatasi panjang rantai Bab 13. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Kernel pangkat yang naik</h3></summary>

  <p><strong>Catatan:</strong> Urutan kernel menyimpan lebih banyak informasi daripada kernel pertama saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ker N^k⊆ker N^(k+1).</p>

  <h4>Poin bahasan</h4>
  <p>inclusion; applying N; stabilization.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N^kv=0 ⇒ N^(k+1)v=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>terapkan N → buktikan inklusi → hitung dimensi contoh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₃(0) memberi nullitas 1,2,3.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua kernel dalam domain yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Tergeneralisasi space Bab 11A memperluas ide dengan shift λ. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Image pangkat yang turun</h3></summary>

  <p><strong>Catatan:</strong> Ruang hasil yang menyusut memberi cara kedua membaca hilangnya informasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan im N^(k+1)⊆im N^k.</p>

  <h4>Poin bahasan</h4>
  <p>nested image; rank; finite dimension.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N^(k+1)v=N^k(Nv).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan saksi preimage → simpulkan inklusi → cocokkan rank–nullity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₃(0) mempunyai rank N,N²,N³ sebesar 2,1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Kenaikan nullitas berpasangan dengan penurunan rank pada ukuran tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai rank–nullity Buku 09 dan data blok Bab 15. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Nilpoten hanya memiliki nilai eigen nol</h3></summary>

  <p><strong>Catatan:</strong> Nilpoten nonnol adalah contoh dasar spektrum yang tidak menentukan operator.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan λ^r=0 dari eigenpair.</p>

  <h4>Poin bahasan</h4>
  <p>vektor eigen; powers; nonzero.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nv=λv ⇒ N^rv=λ^rv.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan N^r=0 dan v≠0 → simpulkan λ=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(0) hanya nilai eigen 0 tetapi tidak dapat didiagonalkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya nilai eigen nol tidak berarti operator nol.</p>

  <h4>Keterkaitan</h4>
  <p>Dapat didiagonalkan nilpoten diperiksa Bab 10E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Nilpoten dapat didiagonalkan tepat operator nol</h3></summary>

  <p><strong>Catatan:</strong> Bukti ini memberi keputusan cepat tanpa mencari semua vektor eigen lagi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hambatan diagonalisasi dari indeks.</p>

  <h4>Poin bahasan</h4>
  <p>D nilai eigen all zero; keserupaan; zero.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N dapat didiagonalkan dan nilpoten ⇒ D=0 ⇒ N=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan teorema eigenbasis → semua diagonal nol → tarik keserupaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(0) nonnol sehingga tidak dapat didiagonalkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Arah balik operator nol selalu dapat didiagonalkan.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi chains nontrivial Bab 13. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Vektor eigen tergeneralisasi dan stabilisasi kernel</h2></summary>

<p><strong>Catatan:</strong> Mengisi arah yang hilang dengan kernel pangkat operator bergeser pada ruang hingga.</p>

  <details>
  <summary><h3>A. Vektor eigen tergeneralisasi dan ruang eigen biasa</h3></summary>

  <p><strong>Catatan:</strong> Satu vektor dapat memerlukan beberapa langkah sebelum dimatikan shift.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan relasi pangkat dari relasi pertama.</p>

  <h4>Poin bahasan</h4>
  <p>K=A−λI; K^kv=0; v≠0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tergeneralisasi vektor eigen nonnol jika K^kv=0 untuk suatu k≥1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>uji pangkat terendah → lihat apakah k=1 → klasifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(2)e₂ bukan 2e₂, tetapi (J₂(2)−2I)²e₂=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang tergeneralisasi juga memuat nol, walau istilah vector eigen tergeneralisasi dipakai nonnol.</p>

  <h4>Keterkaitan</h4>
  <p>Rantai vektor tersebut dibangun Bab 13A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Kesamaan dua kernel berurutan memaksa stabil</h3></summary>

  <p><strong>Catatan:</strong> Tidak cukup menyebut dimensi berhenti naik tanpa menjelaskan mengapa tidak naik lagi belakangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ker K^r=ker K^(r+1) memberi semua kernel selanjutnya sama.</p>

  <h4>Poin bahasan</h4>
  <p>preimage; induction; rank.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jika K^(r+2)v=0 maka Kv∈ker K^(r+1)=ker K^r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tarik satu langkah → v∈ker K^(r+1) → induksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada J₃(0), ker N³=ker N⁴=V.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan juga untuk r=0 dengan ker I={0}.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar definisi stabil Bab 11C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Batas stabilisasi oleh dimensi</h3></summary>

  <p><strong>Catatan:</strong> Batas n adalah jaminan, bukan selalu pangkat terkecil yang perlu dihitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan G_λ tanpa mencari semua pangkat tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>n; dimension chain; union kernels.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G_λ=ker(A−λI)^n pada dim V=n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bila inklusi ketat dimensi naik → paling banyak n kenaikan → gunakan Bab 11B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₃(2) mempunyai G₂=ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>G_λ mungkin {0} jika λ bukan nilai eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam dekomposisi primary Bab 12A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Tergeneralisasi space invariant dan restriksi nilpoten</h3></summary>

  <p><strong>Catatan:</strong> Operator dapat memiliki beberapa λ yang memerlukan ruang restriksi berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan A|G_λ=λI+N dengan N nilpoten.</p>

  <h4>Poin bahasan</h4>
  <p>commuting; stable kernel; restriction.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N=(A−λI)|G_λ dan N^n=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pakai komutasi → buktikan invariant → batasi shift → periksa pangkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada J₂(2), G₂=ℝ² dan N=[0,1;0,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Ini struktur pada tergeneralisasi space, bukan seluruh V untuk tiap λ.</p>

  <h4>Keterkaitan</h4>
  <p>Memecah persoalan Jordan ke nilpoten Bab 12–14. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Memastikan tergeneralisasi vectors bukan campuran nilai</h3></summary>

  <p><strong>Catatan:</strong> Klaim basis terdiri dari jenis vektor tertentu tidak berarti semua vektor memiliki jenis itu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji suatu vektor yang memuat komponen eigen berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>decomposition; shift; persistence.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v=e₁+e₂ untuk diag(2,3) bukan tergeneralisasi vektor eigen untuk λ=2 atau 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>terapkan shift berulang → komponen nilai lain tetap tidak nol → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(A−2I)^k(e₁+e₂)=e₂ untuk k≥1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak setiap vektor tunggal dalam V merupakan tergeneralisasi vektor eigen bagi satu λ, walau V dapat punya basis darinya.</p>

  <h4>Keterkaitan</h4>
  <p>Dipahami melalui jumlah langsung Bab 12. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Dekomposisi ruang menurut nilai eigen</h2></summary>

<p><strong>Catatan:</strong> Menggabungkan ruang tergeneralisasi yang invariant tanpa menyamakan hasilnya dengan dekomposisi ruang eigen biasa.</p>

  <details>
  <summary><h3>A. Teorema dekomposisi ruang eigen tergeneralisasi</h3></summary>

  <p><strong>Catatan:</strong> Ruang tergeneralisasi mengisi bagian yang hilang pada ruang eigen biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan V=⊕G_λ ketika polinomial split.</p>

  <h4>Poin bahasan</h4>
  <p>field; finite dimension; primary pieces.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V=⊕ker(A−λ_jI)^n untuk nilai berbeda λ_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tetapkan medan split → gunakan teorema dekomposisi → bedakan E dan G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(J₂(2),3) mempunyai G₂=span(e₁,e₂),G₃=span(e₃).</p>

  <h4>Batas Cakupan</h4>
  <p>Medan split (ℂ atau medan yang memuat semua nilai eigen); tidak mengasumsikan dapat didiagonalkan. Teorema dekomposisi dinyatakan mengikuti sumber bentuk Jordan pada Bab 17A (MIT OpenCourseWare 18.06); bukti umum tidak digandakan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan invariant Bab 11D dan menyiapkan Jordan Bab 14. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa jumlah tergeneralisasi bersifat langsung</h3></summary>

  <p><strong>Catatan:</strong> Irisan sepasang nol saja belum membuktikan jumlah langsung banyak bagian; gunakan faktor produk untuk setiap pemisahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan independensi bagian memakai polinomial relatif prima.</p>

  <h4>Poin bahasan</h4>
  <p>relatif prima; Bézout; pemusnahan oleh polinomial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G_j=ker(A−λ_jI)ⁿ untuk nilai eigen berbeda λ_j; polinomial (t−λ_j)ⁿ dan (t−λ_k)ⁿ (j≠k) relatif prima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis Σv_j=0 dengan v_j∈G_j → tetapkan q_j(t)=∏_{k≠j}(t−λ_k)ⁿ → terapkan q_j(A): semua v_k (k≠j) lenyap → karena q_j relatif prima terhadap (t−λ_j)ⁿ, Bézout membuat q_j(A) invertibel pada G_j → v_j=0 → ulangi untuk setiap j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=diag(2,3,4): G₂,G₃,G₄ masing-masing sumbu koordinat; bila v₂+v₃+v₄=0, terapkan operator khusus kasus diagonal p₂(A)=(A−3I)(A−4I)=diag(2,0,0) (bukan q₂ umum berpangkat n pada label Rumus &amp; prosedur): p₂(A)(v₂+v₃+v₄)=2v₂=0; faktor 2 tak nol menunjukkan p₂(A) invertibel pada G₂ dan komponen lain terbunuh, jadi v₂=0; begitu pula komponen lain. Latihan: jalankan argumen yang sama untuk A=diag(1,1,5) dengan dua nilai eigen berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas Bezout polinomial dipakai elementer; tidak membangun teori ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari jebakan tiga subruang Buku 09. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Dimensi G_λ sama dengan multiplisitas aljabar</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan dimensi ini berlaku pada tergeneralisasi space, bukan otomatis ruang eigen biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran bagian tanpa menghitung chains dahulu.</p>

  <h4>Poin bahasan</h4>
  <p>block characteristic; nilpotent shift; dimension.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dim G_λ=m_alg(λ) pada split decomposition.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan blok invariant → tiap restriksi λI+N memiliki hanya nilai eigen λ → bandingkan faktor χ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk diag(J₂(2),3), dim G₂=2 meski dim E₂=1.</p>

  <h4>Batas Cakupan</h4>
  <p>n hingga; komponen yang tidak nol sesuai nilai eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jumlah ukuran blok pada Bab 15D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Contoh primary decomposition kecil</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan span dan irisan tidak digantikan sekadar jumlah angka dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan basis tiap bagian dan memeriksa seluruh ruang.</p>

  <h4>Poin bahasan</h4>
  <p>kernel powers; block; reconstruction.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=[2,1,0;0,2,0;0,0,3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung ker(A−2I)³ dan ker(A−3I)³ → gabungkan basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>G₂ basis e₁,e₂; G₃ basis e₃; setiap (x,y,z) terurai unik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pangkat tiga jaminan; dapat memakai pangkat lebih kecil yang sudah stabil.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan sertifikat Jordan Bab 14C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Spektrum tidak split dan batas dekomposisi real</h3></summary>

  <p><strong>Catatan:</strong> Hipotesis split bukan hiasan teknis, melainkan menentukan bagian apa yang tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan ruang tergeneralisasi real tidak menghabiskan V.</p>

  <h4>Poin bahasan</h4>
  <p>missing nonreal values; rotation; scalar extension.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R=[0,−1;1,0] tidak punya G_λ nonnol untuk λ real.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tunjukkan tak ada akar real → tolak dekomposisi hanya nilai real → pindah ℂ atau gunakan blok real.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>di ℂ, R terurai E_i⊕E_−i.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim teorema Jordan real dengan diagonal λ real untuk semua matriks real.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dengan bentuk kanonik Bab 14D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Rantai Jordan dan pemilihan basis</h2></summary>

<p><strong>Catatan:</strong> Menyusun relasi vektor yang memberi satu blok dengan konvensi superdiagonal konsisten.</p>

  <details>
  <summary><h3>A. Definisi rantai dengan kepala eigen</h3></summary>

  <p><strong>Catatan:</strong> Kepala rantai harus nonnol agar panjang rantai tidak semu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun urutan v₁,…,v_s menurut K v_j=v_(j−1).</p>

  <h4>Poin bahasan</h4>
  <p>K=A−λI; v₀=0; v₁≠0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kv₁=0, Kv_j=v_(j−1) untuk j≥2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih top vector v_s → turunkan dengan K → urutkan dari bawah ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₃(2): v₁=e₁,v₂=e₂,v₃=e₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan ini memberi satu pada superdiagonal; sumber juga mengizinkan konvensi balik.</p>

  <h4>Keterkaitan</h4>
  <p>Kolom rantai diperiksa pada Bab 13C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Independensi dalam satu rantai</h3></summary>

  <p><strong>Catatan:</strong> Bukti satu rantai tidak otomatis membuktikan seluruh daftar multi-chain basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan v₁,…,v_s bebas.</p>

  <h4>Poin bahasan</h4>
  <p>highest coefficient; powers; nonzero v₁.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σa_jv_j=0 → terapkan K^(s−1) untuk a_s=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>matikan koefisien terakhir → ulangi turun → semua nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>e₁,e₂,e₃ pada J₃(2) bebas menurut relasi rantai.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggabungkan beberapa rantai tetap membutuhkan pemeriksaan independensi antar rantai.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan beberapa chain dibatasi Bab 13E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Matriks restriksi dalam basis rantai</h3></summary>

  <p><strong>Catatan:</strong> Relasi kolom adalah sertifikat langsung bentuk blok yang dicetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kolom menjadi blok J_s(λ).</p>

  <h4>Poin bahasan</h4>
  <p>Av₁=λv₁; Av_j=v_(j−1)+λv_j.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>J_s(λ) memiliki λ diagonal dan 1 tepat di atasnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis tiap citra → baca koordinat → susun kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₃(2)=[2,1,0;0,2,1;0,0,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi ditetapkan sekali; jangan mengubah urutan diam-diam.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam AP=PJ Bab 14C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Mencari satu top vector melalui preimage</h3></summary>

  <p><strong>Catatan:</strong> Menguji konsistensi preimage menentukan batas chain, bukan hanya angka multiplisitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun chain dengan persamaan linear yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>K v₂=v₁; v₁ in image; extension possible.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K=(A−λI)|G_λ; rantai Kv₁=0, Kvⱼ=vⱼ₋₁ dengan v₁≠0 dapat diperpanjang iff vₛ∈im K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>selesaikan Kw=vₛ di G_λ → bila konsisten ambil vₛ₊₁=w → cek K^s w=v₁≠0; bila tidak konsisten rantai berhenti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk J₂(2), K e₂=e₁ tetapi tidak ada v₃ dengan K v₃=e₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Keanggotaan ker K saja tidak menentukan berhenti; pada J₂(0), e₁∈ker K∩im K dapat diperpanjang menjadi e₂. Tidak semua vektor eigen pilihan memiliki panjang maksimum sama.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai sistem Buku 07 dan data nullitas Bab 15. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Beberapa rantai yang bersama-sama membangun ruang</h3></summary>

  <p><strong>Catatan:</strong> Dua chains yang berbagi e₁ tidak otomatis menambah dua arah eigen berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih chains tanpa mengambil duplikat arah.</p>

  <h4>Poin bahasan</h4>
  <p>top vectors; quotient levels; basis test.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>kumpulan chain harus bebas dan panjang total dim G_λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan teorema basis nilpoten → pilih top vectors sesuai tingkat kernel → cek rank P.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(J₂(0),0) mempunyai chain (e₁,e₂) dan chain tunggal (e₃).</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan basis rantai dinyatakan sebagai teorema bentuk kanonik Jordan dari Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8C (Jordan Form); konstruksi lokal ukuran kecil disertai cek rank, bukan klaim bukti umum digandakan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi basis kanonik Bab 14A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8, khususnya 8C (Jordan Form).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Bentuk kanonik Jordan dan sertifikat keserupaan</h2></summary>

<p><strong>Catatan:</strong> Menyatukan dekomposisi primary dan basis nilpoten menjadi bentuk kanonik dengan syarat medan yang benar.</p>

  <details>
  <summary><h3>A. Teorema keberadaan Jordan pada polinomial split</h3></summary>

  <p><strong>Catatan:</strong> Keberadaan kanonik tidak berarti algoritme numerik Jordan stabil atau dibahas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan A similar ke jumlah langsung blok Jordan.</p>

  <h4>Poin bahasan</h4>
  <p>finite; split; block diagonal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ split ⇒ ada P invertibel sehingga A=PJP⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dekomposisi ke G_λ → basis chain tiap bagian → gabungkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>setiap matriks kompleks persegi mempunyai Jordan form.</p>

  <h4>Batas Cakupan</h4>
  <p>Di medan tidak split, pernyataan ini tidak berlaku dalam bentuk blok λ skalar di medan itu.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 12 dan Bab 13. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Dari basis chain ke matriks gabungan</h3></summary>

  <p><strong>Catatan:</strong> Daftar blok boleh diurutkan ulang asalkan P ikut diurutkan sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan urutan kolom dan blok dari semua rantai.</p>

  <h4>Poin bahasan</h4>
  <p>chain grouping; λ labels; diagonal blocks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P=[chains λ₁; chains λ₂;…] dengan J blok sesuai urutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis chain satu per satu → tempatkan blok → cek tak ada silang antar bagian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(J₂(2),3) memiliki blok ukuran 2 untuk λ=2 dan ukuran 1 untuk λ=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi penggabungan kolom, bukan penjumlahan vektor.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar pemeriksaan AP=PJ Bab 14C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Sertifikat AP=PJ dan rank penuh</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi rank adalah bagian bukti, bukan pelengkap kosmetik setelah bentuk ditemukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil Jordan tanpa percaya pada tebakan bentuk.</p>

  <h4>Poin bahasan</h4>
  <p>columns; chain relations; invertibility.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AP=PJ dan rank P=n ⇒ A=PJP⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cocokkan tiap kolom → uji rank P → hanya lalu simpulkan keserupaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=J₃(2), P=I₃ memberi sertifikat langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan AP=PJ dengan P singular tidak cukup membuktikan similar.</p>

  <h4>Keterkaitan</h4>
  <p>Uji integratif dengan P bukan identitas pada Bab 23C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk real saat pasangan kompleks hadir</h3></summary>

  <p><strong>Catatan:</strong> Bentuk kanonik yang dipilih harus menyebut medan, bukan hanya simbol matriksnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi pemakaian Jordan dan menyatakan opsi blok real.</p>

  <h4>Poin bahasan</h4>
  <p>complexification; conjugate pairing; 2×2 blocks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>nilai eigen nonreal memerlukan ℂ untuk blok Jordan skalar standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih tujuan medan → di ℝ pertahankan blok real yang sesuai → jangan cetak diagonal kompleks sebagai basis real.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R=[0,−1;1,0] sudah blok real; diagonalisasi diag(i,−i) hanya di ℂ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membangun teori bentuk rasional penuh atau invariant factors.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai blok dari Bab 7D dan batas Buku 10. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Keunikan blok bukan keunikan P</h3></summary>

  <p><strong>Catatan:</strong> Mengubah urutan blok sah berbeda dari mengubah panjang blok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan invariant Jordan sampai permutasi blok.</p>

  <h4>Poin bahasan</h4>
  <p>block sizes; ordering; alternative bases.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ukuran blok tiap λ ditentukan oleh urutan nullitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung data d_k → baca banyak blok → bandingkan dua klaim J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(2)⊕[3] dan [3]⊕J₂(2) mewakili tipe sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti formula nullitas berikut Bab 15; P umumnya tidak tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan klasifikasi Bab 15E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>F. Kasus scalar matrix dan ukuran satu</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan dengan J₃(2) menegaskan bahwa entri superdiagonal membawa informasi nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani Jordan yang sudah diagonal tanpa rantai tambahan.</p>

  <h4>Poin bahasan</h4>
  <p>λI; n blocks; minimal length.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>λI_n mempunyai n blok J₁(λ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung ker(A−λI)=V → pilih basis sembarang → baca semua blok ukuran satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2I₃ mempunyai tiga blok ukuran 1, bukan satu blok ukuran 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai eigen yang sama pada seluruh diagonal tidak menentukan blok panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 3C dan menyiapkan d₁ Bab 15. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Membaca ukuran blok dari kernel pangkat</h2></summary>

<p><strong>Catatan:</strong> Menurunkan invariant yang lebih halus dari spektrum dengan perhitungan nullitas eksak.</p>

  <details>
  <summary><h3>A. Kontribusi satu blok pada nullitas</h3></summary>

  <p><strong>Catatan:</strong> Rumus lokal sederhana ini menjadi dasar pembacaan banyak blok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ker(J_s(λ)−λI)^k berdimensi min(k,s).</p>

  <h4>Poin bahasan</h4>
  <p>shift; basis standard; chain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_k=min(k,s) untuk satu blok λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>terapkan shift ke e_j → tentukan yang mati → hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>s=4 memberi d₁,d₂,d₃,d₄ sebesar 1,2,3,4.</p>

  <h4>Batas Cakupan</h4>
  <p>k≥0; blok dengan nilai lain memberi kernel nol untuk shift λ.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai aksi chain Bab 13A–C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Kenaikan nullitas menghitung blok panjang minimal</h3></summary>

  <p><strong>Catatan:</strong> Formula disusun lokal dari Jordan, bukan diklaim kutipan eksplisit sumber.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan d_k−d_(k−1).</p>

  <h4>Poin bahasan</h4>
  <p>additivity; min; block count.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b_≥k=d_k−d_(k−1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>jumlahkan kontribusi tiap blok → selisih tiap min → hitung indikator panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>blok 4 dan 2 memberi kenaikan 2,2,1,1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>d_k untuk A−λI pada seluruh V; bagian nilai lain tidak menambah nullitas.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan membalik data pada Bab 15C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Merekonstruksi multiset ukuran blok</h3></summary>

  <p><strong>Catatan:</strong> Data nullitas yang melanggar bentuk ini bukan tipe Jordan sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan banyak blok tepat panjang k.</p>

  <h4>Poin bahasan</h4>
  <p>second differences; nonnegative; partition.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b_=k=2d_k−d_(k−1)−d_(k+1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil kenaikan → selisihkan lagi → susun blok → cek jumlah ukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>d=(0,2,4,5,6,6) memberi satu blok 2 dan satu blok 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua hitungan bilangan bulat nonnegatif; kenaikan harus tak membesar.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi uji penolakan data pada Bab 23D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Dua multiplisitas dan blok terbesar</h3></summary>

  <p><strong>Catatan:</strong> Tiga ukuran menjawab pertanyaan yang berbeda meski semuanya disebut multiplisitas atau orde.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca m_geo, m_alg serta eksponen polinomial minimal.</p>

  <h4>Poin bahasan</h4>
  <p>d₁; stable d; largest block.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>m_geo=banyak blok; m_alg=jumlah ukuran; blok terbesar=saat d_k stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>identifikasi d₁ → batas stabil → hitung panjang maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>blok 4 dan 2 pada λ memberi m_geo=2,m_alg=6,ukuran terbesar 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan ke polinomial minimal dibuktikan setelah definisinya pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4, Bab 12C dan Bab 17D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Klasifikasi keserupaan menggunakan data semua nilai</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan karakteristik diperhalus sampai ukuran blok, bukan daftar satu angka tambahan sembarang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah dua Jordan forms merepresentasikan kelas sama.</p>

  <h4>Poin bahasan</h4>
  <p>nilai eigen; nullity sequences; block multiset.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sama tipe Jordan iff multiset blok untuk setiap λ sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan spektrum → bandingkan setiap d_k sampai stabil → simpulkan menurut teorema Jordan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₃(2)⊕[2] dan J₂(2)⊕J₂(2) berbeda karena d₂=3 versus 4.</p>

  <h4>Batas Cakupan</h4>
  <p>χ harus split pada medan; ukuran total sama tidak cukup.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup invariant yang belum cukup pada Bab 5D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Cayley–Hamilton melalui struktur Jordan</h2></summary>

<p><strong>Catatan:</strong> Membuktikan identitas polinomial operator tanpa substitusi tidak sah ke dalam determinan.</p>

  <details>
  <summary><h3>A. Evaluasi polinomial pada matriks</h3></summary>

  <p><strong>Catatan:</strong> Konstanta polinomial tidak ditambahkan ke setiap entri matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan p(A) dengan koefisien skalar dan identitas.</p>

  <h4>Poin bahasan</h4>
  <p>powers; I; constant term.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(A)=Σa_kA^k, konstanta a₀ berarti a₀I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung pangkat → bobot → jumlahkan matriks ukuran sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p(t)=t²−5t+6 memberi p(A)=A²−5A+6I.</p>

  <h4>Batas Cakupan</h4>
  <p>A persegi; bukan menerapkan p pada tiap entri.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pernyataan χ_A(A)=0 Bab 16B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Bukti Cayley–Hamilton dari blok</h3></summary>

  <p><strong>Catatan:</strong> Urutan teorema mencegah bukti yang diam-diam melingkar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan karakteristik memusnahkan operator.</p>

  <h4>Poin bahasan</h4>
  <p>Jordan block; nilpotent; characteristic multiplisitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tiap J_s(λ) memenuhi (J_s−λI)^s=0, faktor ini membagi χ_A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pindah ke Jordan di ℂ → evaluasi pada tiap blok → kembali lewat keserupaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(2) memenuhi (A−2I)²=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk A real boleh membuktikan di ℂ lalu identitas real sama; tidak memakai CH dalam pembuktian Jordan sebelumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 14 dan pangkat nilpoten Bab 10. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan CH pada matriks kecil</h3></summary>

  <p><strong>Catatan:</strong> Penghitungan entri luar diagonal ikut penting meskipun akar diagonal benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung identitas lengkap bukan hanya nilai akar.</p>

  <h4>Poin bahasan</h4>
  <p>characteristic; powers; zero matrix.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=[2,1;0,3], χ=t²−5t+6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung A² → kurangkan 5A → tambah 6I → cek nol tiap entri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A²=[4,5;0,9], hasil CH nol 2×2.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh memeriksa teorema, bukan membuktikan untuk semua ukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai contoh Bab 8A dan evaluasi Bab 16A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Mengurangi pangkat tinggi</h3></summary>

  <p><strong>Catatan:</strong> Hasil reduksi dapat dihitung tanpa membangun eigenbasis ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan sisa pembagian oleh χ untuk menyederhanakan A^k.</p>

  <h4>Poin bahasan</h4>
  <p>remainder; recurrence; polynomial division.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ(A)=0 ⇒ p(A)=r(A) jika p=qχ+r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bagi polinomial → evaluasi sisa → bandingkan pangkat langsung ukuran kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A³=19A−30I untuk χ=t²−5t+6.</p>

  <h4>Batas Cakupan</h4>
  <p>χ monik; sisa berderajat kurang n; bukan polinomial minimal selalu sama χ.</p>

  <h4>Keterkaitan</h4>
  <p>Reduksi lebih tajam memakai m_A Bab 17E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Menolak bukti substitusi determinan yang keliru</h3></summary>

  <p><strong>Catatan:</strong> Audit bukti harus memeriksa tipe hasil, bukan hanya akhir simbol nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan celah det(AI−A)=0 sebagai bukti CH.</p>

  <h4>Poin bahasan</h4>
  <p>variable scalar; matrix coefficients; evaluation.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ(t)=det(tI−A) adalah identitas skalar dalam t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bedakan substitusi polinomial sah dari mengganti t dengan matriks di setiap posisi determinan → berikan rute blok yang benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>χ_A(A)=A²−5A+6I adalah matriks, sedangkan det 0 adalah skalar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menganggap persamaan dua jenis objek membuktikan identitas.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk bukti sah Bab 16B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Polinomial minimal dan kriteria diagonalisasi</h2></summary>

<p><strong>Catatan:</strong> Mengambil pemusnah monik terkecil serta membaca eksponennya melalui blok, tanpa membangun teori aljabar abstrak penuh.</p>

  <details>
  <summary><h3>A. Keberadaan dan definisi polinomial minimal</h3></summary>

  <p><strong>Catatan:</strong> Pilihan monik menghapus ketidakunikan faktor skalar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pemusnah monik berderajat minimum.</p>

  <h4>Poin bahasan</h4>
  <p>nonzero polynomial; monic; minimality.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>m_A(A)=0 dengan m_A monik degree minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan CH untuk existence → pilih degree minimum → normalkan coefficient leading.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=2I₃ mempunyai m_A=t−2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemusnah nonnol tidak berarti hasil evaluasinya nonnol; justru nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemusnah operator dan teorema Cayley–Hamilton Bab 16. Sumber: MIT OpenCourseWare 18.06 Linear Algebra (Gilbert Strang), materi polinomial minimal dan Cayley–Hamilton, https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010 — penanda lama "S35" tidak dipakai lagi.</p>

  </details>

  <details>
  <summary><h3>B. Divisibilitas dan keunikan polinomial minimal</h3></summary>

  <p><strong>Catatan:</strong> Klaim minimal berarti derajat, bukan nilai koefisien paling kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan m_A membagi setiap p dengan p(A)=0.</p>

  <h4>Poin bahasan</h4>
  <p>division algorithm; remainder; contradiction.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p=qm_A+r dengan deg r lebih kecil dari deg m_A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>evaluasi → r(A)=0 → minimalitas memaksa r=0; dua polinomial minimal saling membagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>m_(2I)=t−2 membagi χ=(t−2)³.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian polinomial atas medan; argumen lokal disusun dari definisi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk batas degree Bab 17C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Polinomial minimal versus karakteristik</h3></summary>

  <p><strong>Catatan:</strong> Polinomial minimal membedakan scalar matrix dari satu blok panjang yang karakteristiknya sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua invariant yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>divisor; roots; degree ≤n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>m_A|χ_A, dan akar m_A sama dengan nilai eigen pada medan split.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>arah pertama: untuk pasangan eigen p(A)v=p(λ)v memberi setiap nilai eigen adalah akar m_A → arah sebaliknya: m_A membagi χ_A, jadi bila m_A(μ)=0 maka χ_A(μ)=0, sehingga det(μI−A)=0 dan μ adalah nilai eigen → tegaskan akar dibicarakan pada medan yang memuatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2I₂ mempunyai χ=(t−2)²,m=t−2; J₂(2) mempunyai keduanya (t−2)².</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan akar tidak menyamakan eksponen.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan contoh invariant Bab 5D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Eksponen minimal dari blok terbesar</h3></summary>

  <p><strong>Catatan:</strong> Menjumlah ukuran blok memberi χ, mengambil maksimum memberi m; kedua operasi tidak tertukar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan m_A=Π(t−λ)^(s_max(λ)).</p>

  <h4>Poin bahasan</h4>
  <p>least common multiple; nilpotent order; blocks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>satu blok J_s(λ) memerlukan faktor (t−λ)^s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>faktorkan p di λ → faktor sisanya invertibel pada blok → pangkat nilpoten memaksa orde≥s → ambil maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>blok 4 dan 2 untuk λ=2 memberi m=(t−2)^4.</p>

  <h4>Batas Cakupan</h4>
  <p>χ split; faktor sisanya invertibel karena konstanta pada shift nonnol.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai data Bab 15D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Dapat didiagonalkan iff minimal split tanpa pengulangan</h3></summary>

  <p><strong>Catatan:</strong> Dua kata split dan tanpa pengulangan sama-sama menentukan kriteria.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji eigenbasis dari faktor minimal.</p>

  <h4>Poin bahasan</h4>
  <p>squarefree; split; block size one.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>m_A=Π(t−λ_j) dengan λ_j berbeda iff semua blok berukuran 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan rumus blok → buktikan dua arah → bandingkan real/complex example.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R=[0,−1;1,0] punya m=t²+1 squarefree tetapi tidak split di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Squarefree saja tidak cukup di medan yang tidak memuat akar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup syarat medan Bab 7 dan kriteria Bab 6C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Fungsi polinomial dan pangkat pada blok</h2></summary>

<p><strong>Catatan:</strong> Menggunakan bentuk kanonik untuk hitungan eksak tanpa masuk kalkulus matriks atau produksi numerik.</p>

  <details>
  <summary><h3>A. Evaluasi polinomial memelihara keserupaan</h3></summary>

  <p><strong>Catatan:</strong> Rumus ini memindahkan perhitungan tanpa mengubah p menjadi operasi per entri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan p(PJP⁻¹)=Pp(J)P⁻¹.</p>

  <h4>Poin bahasan</h4>
  <p>powers; scalar coefficients; constant I.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=PJP⁻¹ ⇒ p(A)=Pp(J)P⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan tiap pangkat → jumlahkan → cocokkan constant term.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p(t)=t² memberi p(A)=PJ²P⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya polinomial; seri tak hingga memerlukan konvergensi tambahan di luar inti.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 16A dan bukti pangkat Bab 8A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Pemetaan spektral untuk polinomial</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan nilai tidak menjamin multiplisitas atau ukuran blok tetap pada nilai yang bertabrakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan spektrum p(A) dengan multiplisitas.</p>

  <h4>Poin bahasan</h4>
  <p>segitiga atas; diagonal; akar-akar terpetakan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>himpunan nilai eigen p(A) adalah {p(λ): λ nilai eigen A} di ℂ (ditulis spec p(A)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pindah Jordan → p(J) segitiga dengan diagonal p(λ) → baca χ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A eigen 2,3; p=t²−5t memberi p(2)=p(3)=−6.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai berbeda dapat bergabung; vektor eigen lama tetap tetapi bentuk blok baru bisa berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan dasar karakteristik Bab 2D dan argumen lokal melalui Jordan di atas. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Interpolasi polinomial pada matriks dapat didiagonalkan</h3></summary>

  <p><strong>Catatan:</strong> Pada Jordan nontrivial, informasi koefisien dekat λ juga berpengaruh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung p(A) dari nilai p di titik eigen berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>projectors; Lagrange; remainder.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(A)=Σp(λ_j)Π(k≠j)(A−λ_kI)/(λ_j−λ_k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cocokkan nilai pada tiap vektor eigen → gunakan basis → simpulkan identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A eigen 2,3 memberi P₂=3I−A, P₃=A−2I.</p>

  <h4>Batas Cakupan</h4>
  <p>A dapat didiagonalkan; nilai eigen distinct sebagai daftar nilai; bukan klaim interpolasi nilai cukup untuk blok panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan formula blok Bab 18D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Pangkat blok Jordan dengan binomial hingga</h3></summary>

  <p><strong>Catatan:</strong> Faktor polinomial k menjelaskan pertumbuhan yang luput dari nilai eigen saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung (λI+N)^k dengan N nilpoten.</p>

  <h4>Poin bahasan</h4>
  <p>commuting; binomial coefficients; truncation.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>J_s(λ)^k=Σ(j=0..min(k,s−1)) C(k,j)λ^(k−j)N^j untuk k≥0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan komutasi λI,N → buang N^j=0 → cek pangkat rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(1)^k=[1,k;0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>λ=0 ditangani sebagai N^k secara langsung untuk menghindari notasi 0^0.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup contoh dinamika Bab 8E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Reduksi polinomial melalui minimal dan saksi kegagalan</h3></summary>

  <p><strong>Catatan:</strong> Menyamakan semua nilai eigen nol dengan matriks nol mengabaikan nilpoten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih data yang cukup pada blok nontrivial.</p>

  <h4>Poin bahasan</h4>
  <p>p(λ); repeated root; nilpotent term.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(t)=t−2 bernilai nol pada nilai eigen J₂(2) tetapi p(A)=N≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung p(A) → bandingkan nilai scalar → gunakan m_A untuk tes pemusnah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(t−2)² baru memusnahkan J₂(2).</p>

  <h4>Batas Cakupan</h4>
  <p>Spektrum p(A)={0} tidak berarti p(A)=0.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10D, Bab 17D dan spectral mapping Bab 18B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Hasil kali dalam kompleks dan adjoint</h2></summary>

<p><strong>Catatan:</strong> Menambahkan konjugasi yang diperlukan spektral Hermitian dengan merujuk bekal real Buku 09.</p>

  <details>
  <summary><h3>A. Konvensi inner product kompleks</h3></summary>

  <p><strong>Catatan:</strong> Memasukkan konjugasi adalah perubahan struktural, bukan hanya mengganti R dengan C pada rumus real.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan linearitas satu sisi dari dua sisi.</p>

  <h4>Poin bahasan</h4>
  <p>conjugate symmetry; positivity; first-slot linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨u,v⟩=Σu_j conj(v_j), linear pada u dan konjugat-linear pada v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa aksi i pada tiap slot → cek norm kuadrat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>⟨(1,i),(1,i)⟩=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan bentuk bilinear kompleks; konvensi slot harus konsisten sepanjang buku.</p>

  <h4>Keterkaitan</h4>
  <p>Bekal real Buku 09 dan konjugasi Buku 10. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 6A (Inner Products and Norms).</p>

  </details>

  <details>
  <summary><h3>B. Norma dan ortonormalitas kompleks</h3></summary>

  <p><strong>Catatan:</strong> Dot tanpa konjugasi akan salah memberi panjang nol pada vektor nonnol (1,i).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi panjang serta sudut melalui conjugate inner product.</p>

  <h4>Poin bahasan</h4>
  <p>norm; ortogonal; unit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>‖v‖²=Σ|v_j|², orthonormal iff ⟨q_i,q_j⟩=δ_ij.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung hasil kali dalam → normalisasi nonnol → cek pasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,i)/√2 dan (1,−i)/√2 ortonormal.</p>

  <h4>Batas Cakupan</h4>
  <p>√2 boleh disimpan simbolik; tidak membagi norma nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kolom matriks uniter Bab 19D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 6B (Orthonormal Bases).</p>

  </details>

  <details>
  <summary><h3>C. Adjoint dan conjugate transpose</h3></summary>

  <p><strong>Catatan:</strong> Transpose aljabar dual Buku 09 berbeda dari adjoint Hermitian ini.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan A* agar perpindahan operator antar slot sah.</p>

  <h4>Poin bahasan</h4>
  <p>⟨Au,v⟩=⟨u,A*v⟩; matrix entries.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A*=conj(A)ᵀ untuk inner product standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cocokkan jumlah per entri → buktikan identitas → cek ukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,i;0,2] memberi A*=[1,0;−i,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Inner product berbobot memerlukan rumus lain; yang dibahas standar koordinat ortonormal.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai mendefinisikan Hermitian Bab 21A. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 7A (Adjoints).</p>

  </details>

  <details>
  <summary><h3>D. Matriks uniter dan inverse</h3></summary>

  <p><strong>Catatan:</strong> Syarat persegi perlu sebelum menyebut inverse dua sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan U*U=I memberi inverse U* untuk matriks persegi.</p>

  <h4>Poin bahasan</h4>
  <p>orthonormal columns; square; two sides.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U*U=I iff kolom U ortonormal, maka U⁻¹=U*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>baca entri Gram → gunakan invertibilitas persegi → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(i,1) uniter dengan inverse diag(−i,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk matriks persegi panjang, U*U=I tidak menjamin UU*=I.</p>

  <h4>Keterkaitan</h4>
  <p>Diagonalisasi Hermitian memakai U pada Bab 21C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 7D (Unitary Operators).</p>

  </details>

  <details>
  <summary><h3>E. Real ortogonal sebagai kasus khusus</h3></summary>

  <p><strong>Catatan:</strong> Basis ortogonal belum tentu ortonormal sebelum skala kolom diperbaiki.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan QᵀQ=I dan preservasi inner product.</p>

  <h4>Poin bahasan</h4>
  <p>real entries; transpose; norm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Q real uniter iff Q ortogonal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hilangkan konjugasi untuk entri real → buktikan preservasi ⟨Qu,Qv⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Q=(1/√2)[1,1;1,−1] mempunyai QᵀQ=I.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan setiap inverse matriks sama dengan transpose; perlu ortonormal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagonalisasi simetris Bab 20C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 7D (Unitary Operators), dibaca pada kasus real: matriks ortogonal adalah operator uniter atas ℝ.</p>

  </details>

  <details>
  <summary><h3>F. Gram–Schmidt kompleks dengan konvensi slot</h3></summary>

  <p><strong>Catatan:</strong> Rumus real dari Buku 09 membutuhkan perhatian tambahan pada urutan dua masukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi koefisien proyeksi saat normalisasi basis kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>first-slot linear; ortogonal residual; nonzero.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u₂=v₂−(⟨v₂,u₁⟩/⟨u₁,u₁⟩)u₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung koefisien dengan urutan slot benar → kurangi → cek ortogonal → normalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>v₁=(1,i),v₂=(1,0) memberi u₂=(1/2,−i/2), ⟨u₂,u₁⟩=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Input bebas menjamin residu nonnol; memakai ⟨u₁,v₂⟩ dapat salah tanda untuk kasus kompleks umum.</p>

  <h4>Keterkaitan</h4>
  <p>Bekal konstruksi eigenbasis Hermitian Bab 21C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 6B (Orthonormal Bases, termasuk Gram–Schmidt).</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Teorema spektral matriks simetris real</h2></summary>

<p><strong>Catatan:</strong> Memberi kelas operator yang pasti memiliki eigenbasis ortonormal dengan bukti syarat-syarat utamanya.</p>

  <details>
  <summary><h3>A. Simetri dan realitas nilai eigen</h3></summary>

  <p><strong>Catatan:</strong> Tidak membuktikan nilai eigen real hanya karena entri A real; rotasi menjadi penyangkal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan Aᵀ=A real memberi nilai eigen real.</p>

  <h4>Poin bahasan</h4>
  <p>conjugate inner product; Rayleigh scalar; nonzero v.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>λ=⟨Av,v⟩/⟨v,v⟩ real karena A*=A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>boleh ambil vektor eigen kompleks → gunakan adjoint → scalar sama conjugate → simpulkan real.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;1,2] nilai eigen 3,1.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan nilai kompleks diperoleh dari split di ℂ; realitas membawa kembali ke ℝ.</p>

  <h4>Keterkaitan</h4>
  <p>Diperkaya Hermitian Bab 21B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>B. Ortogonalitas vektor eigen dengan nilai berbeda</h3></summary>

  <p><strong>Catatan:</strong> Nilai sama tidak otomatis membuat dua vektor eigen ortogonal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan faktor (λ−μ) memaksa inner product nol.</p>

  <h4>Poin bahasan</h4>
  <p>symmetry; eigen equations; real λ,μ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>λ⟨v,w⟩=⟨Av,w⟩=⟨v,Aw⟩=μ⟨v,w⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>samakan → kurangkan → bagi faktor nonnol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,1) dan (1,−1) pada A=[2,1;1,2] saling ortogonal.</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam satu ruang eigen pilih basis orthonormal melalui Gram–Schmidt.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur lengkap Bab 20D memakai kedua jenis hubungan ini. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>C. Pernyataan teorema dan arah QDQᵀ</h3></summary>

  <p><strong>Catatan:</strong> Kesetaraan ini lebih kuat dari diagonalisasi biasa yang tidak menjamin simetri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan diagonalisasi ortogonal tanpa membalik definisi kolom.</p>

  <h4>Poin bahasan</h4>
  <p>Q vektor eigen unit; D real; transpose inverse.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A simetris real iff ada Q ortogonal,D real diagonal dengan A=QDQᵀ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>arah maju dari teorema spektral; arah balik transpose produk → Aᵀ=A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,2],Q=(1/√2)[1,1;1,−1],D=diag(3,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema dinyatakan dengan hipotesis A persegi real dan Aᵀ=A; kolom Q adalah vektor eigen ortonormal. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), bab matriks simetris dan teorema spektral — bukti lengkap mengikuti sumber ini, bukan potongan catatan.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai ortogonal Bab 19E dan eigenbasis Bab 6. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Membangun Q pada nilai eigen berulang</h3></summary>

  <p><strong>Catatan:</strong> Mengubah basis di satu ruang eigen tetap mempertahankan sifat eigen dengan nilai sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengorthonormalkan di tiap ruang eigen tanpa mencampur nilai.</p>

  <h4>Poin bahasan</h4>
  <p>separate spaces; Gram–Schmidt; union.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>gabung basis orthonormal masing-masing E_λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung basis per λ → Gram–Schmidt di dalamnya → gabungkan → cocokkan D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(2,2,3) dapat memakai e₁,e₂ untuk nilai 2 dan e₃ untuk nilai 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Gram–Schmidt sembarang gabungan nilai berbeda tidak diperlukan; pertahankan label λ.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Gram–Schmidt Buku 09. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Dekomposisi spektral sebagai jumlah proyektor</h3></summary>

  <p><strong>Catatan:</strong> Proyeksi Buku 09 dipakai untuk aksi spektral, bukan mengulang teori proyeksi umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan A=Σλ_jP_j secara struktural.</p>

  <h4>Poin bahasan</h4>
  <p>ortogonal projector; ruang eigen; sum I.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P_j=Q_jQ_jᵀ, ΣP_j=I, P_jP_k=0 untuk j≠k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kelompokkan kolom Q per nilai → bentuk P_j → verifikasi identitas → jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,2]=3(1/2)[1,1;1,1]+(1/2)[1,−1;−1,1].</p>

  <h4>Batas Cakupan</h4>
  <p>j mengindeks nilai berbeda; Q_j dapat punya beberapa kolom.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan fungsi polinomial dan bentuk kuadrat Bab 22. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Hermitian dan batas teorema normal</h2></summary>

<p><strong>Catatan:</strong> Memperluas simetri dengan conjugate transpose sambil menandai syarat medan pada pengayaan normal.</p>

  <details>
  <summary><h3>A. Definisi Hermitian dan contoh nonreal</h3></summary>

  <p><strong>Catatan:</strong> Perbedaan transpose dan adjoint mengubah kelas yang mendapat teorema spektral.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali A*=A tanpa mensyaratkan semua entri real.</p>

  <h4>Poin bahasan</h4>
  <p>conjugate symmetry entries; real diagonal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a_ji=conj(a_ij).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung A* → cocokkan setiap entri → cek diagonal real.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>H=[2,i;−i,2] Hermitian tetapi tidak real.</p>

  <h4>Batas Cakupan</h4>
  <p>Simetris kompleks Aᵀ=A belum tentu Hermitian.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 19C dan menuju Bab 21B. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Realitas dan ortogonalitas untuk Hermitian</h3></summary>

  <p><strong>Catatan:</strong> Bukti serupa simetris tetap perlu konjugasi pada slot kedua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan nilai eigen real dan vektor eigen lintas nilai ortogonal.</p>

  <h4>Poin bahasan</h4>
  <p>adjoint identity; positive norm; conjugation.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨Hv,v⟩ real sehingga λ real; beda λ memberi ⟨v,w⟩=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan scalar real → gunakan eigenpair → ulangi dua nilai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>H=[2,i;−i,2] memiliki nilai 3 dan 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Inner product kompleks standar dengan konvensi Bab 19A; v≠0.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jaminan D real pada Bab 21C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Diagonalisasi uniter matriks Hermitian</h3></summary>

  <p><strong>Catatan:</strong> Dua sertifikat terpisah memeriksa aksi spektral dan ortonormalitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun H=UDU* dari vektor eigen orthonormal.</p>

  <h4>Poin bahasan</h4>
  <p>orthonormal basis; real diagonal; inverse.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>H Hermitian (H*=H): H=UDU*, U*U=I, D diagonal real.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari nilai eigen → vektor eigen → normalisasi → cek HU=UD dan U*U=I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>U=(1/√2)[i,−i;1,1],D=diag(3,1) merekonstruksi [2,i;−i,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk semua matriks Hermitian persegi atas ℂ (hipotesis H*=H); bukan Uᵀ sebagai inverse bila ada entri imajiner — invers uniter adalah U*.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 19D dan argumen Hermitian Bab 21D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), pembahasan matriks Hermitian dan diagonalisasi uniter dengan hipotesis H*=H — penanda lama "S36" tidak dipakai lagi.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa Hermitian tidak memiliki rantai panjang</h3></summary>

  <p><strong>Catatan:</strong> Bukti menghubungkan spektral dengan Jordan tanpa mengasumsikan semua matriks dapat didiagonalkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tergeneralisasi ruang eigen sama ruang eigen.</p>

  <h4>Poin bahasan</h4>
  <p>K=H−λI Hermitian; norm; nilpotent relation.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K²w=0 ⇒ ⟨Kw,Kw⟩=⟨K²w,w⟩=0 ⇒ Kw=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan kasus dua → induksi untuk semua pangkat → simpulkan semua blok ukuran satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J₂(2) tidak mungkin Hermitian dalam basis ortonormal standar.</p>

  <h4>Batas Cakupan</h4>
  <p>λ real sehingga K Hermitian; positif definit wajib.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup jalur tergeneralisasi Bab 11–14. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Normal kompleks dan penyangkal normal real</h3></summary>

  <p><strong>Catatan:</strong> Teorema normal bukan perluasan bebas-medan dari teorema simetris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi pernyataan pengayaan pada medan yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>AA*=A*A; uniter eigenbasis; rotation.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>di ℂ, normal iff unitarily dapat didiagonalkan; di ℝ normal belum tentu diagonal real.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan teorema pengayaan tanpa bukti penuh → uji rotasi real sebagai batas → bandingkan Hermitian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R=[0,−1;1,0] real normal tetapi tiada eigen real; diag(i,1) uniter diagonal tetapi bukan Hermitian.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengayaan singkat; tidak membangun Schur, SVD atau algoritme QR.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk medan Bab 7 dan konvensi adjoint Bab 19. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Bentuk kuadrat dan aplikasi spektral kecil</h2></summary>

<p><strong>Catatan:</strong> Membaca tanda bentuk kuadrat dari nilai eigen pada kelas simetris, tanpa mengambil optimisasi atau statistika penuh.</p>

  <details>
  <summary><h3>A. Perubahan koordinat bentuk kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Transformasi bentuk kuadrat adalah congruence; keserupaan cocok di sini karena ortogonal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan xᵀAx=yᵀDy dari x=Qy.</p>

  <h4>Poin bahasan</h4>
  <p>quadratic form; ortogonal; diagonal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x=Qy dan A=QDQᵀ memberi xᵀAx=Σλ_j y_j².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusikan → batalkan QᵀQ → baca koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk [2,1;1,2], bentuk menjadi 3y₁²+y₂².</p>

  <h4>Batas Cakupan</h4>
  <p>A simetris real,Q ortogonal; bukan sembarang keserupaan P yang menjaga bentuk ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 20C dan batas Bab 22D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>B. Positif definit dan semidefinit</h3></summary>

  <p><strong>Catatan:</strong> Vektor nonnol dalam ruang eigen nol menggagalkan positif definit meski nilai lain positif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tanda semua vektor dari tanda nilai eigen.</p>

  <h4>Poin bahasan</h4>
  <p> lebih besar dari 0; ≥0; nonzero x; zero modes.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A simetris positif definit iff semua λ lebih besar dari 0; semidefinit iff semua λ≥0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan cukup dari jumlah kuadrat → perlu dengan x vektor eigen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(0,2) semidefinit tetapi tidak definit.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya kelas simetris real yang dipakai; bukan hasil untuk matriks umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 22A dan kernel Bab 1C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>C. Indefinit dan arah saksi</h3></summary>

  <p><strong>Catatan:</strong> Dua arah saksi cukup menolak semua-nonnegatif sekaligus semua-nonpositif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun dua vektor yang memberi tanda berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>positive/negative nilai eigen; witnesses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_pos lebih besar dari 0 dan λ_neg lebih kecil dari 0 ⇒ bentuk indefinit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih vektor eigen masing-masing → evaluasi bentuk → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(2,−1) memberi nilai 2 pada e₁ dan −1 pada e₂.</p>

  <h4>Batas Cakupan</h4>
  <p>A simetris real; jika hanya nilai nonpositif klasifikasinya berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan klasifikasi Bab 23E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa eigen positif matriks umum belum cukup</h3></summary>

  <p><strong>Catatan:</strong> Hipotesis simetri mencegah transfer kesimpulan yang salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi penyangkal pemakaian spektral di luar simetri.</p>

  <h4>Poin bahasan</h4>
  <p>nonsymmetric; symmetric part; quadratic form.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>xᵀAx=xᵀ((A+Aᵀ)/2)x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih matriks segitiga eigen positif → cari arah bentuk negatif → tolak klaim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,10;0,1], x=(1,−1) memberi xᵀAx=−8 meski kedua nilai eigen 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah positif definit diterapkan pada bentuk melalui bagian simetris; jangan mengklaim teorema eigen simetris untuk A ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai dekomposisi simetris Buku 09 dan Bab 22B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan polinomial melalui proyektor spektral</h3></summary>

  <p><strong>Catatan:</strong> Proyektor menyederhanakan operasi dengan tetap memperlihatkan syarat yang gagal pada nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung p(A) dan inverse pada kelas simetris.</p>

  <h4>Poin bahasan</h4>
  <p>P_j; scalar evaluation; no zero λ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(A)=Σp(λ_j)P_j; A⁻¹=Σλ_j⁻¹P_j bila invertibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan P_jP_k=0 → substitusi → cek inverse dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,2] memberi inverse (1/3)[2,−1;−1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membangun pseudoinverse ketika λ=0; bukan SVD atau metode numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 20E dan spectral mapping Bab 18B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Tugas integratif dan audit klaim spektral</h2></summary>

<p><strong>Catatan:</strong> Menguji kebenaran sertifikat, medan, struktur blok dan batas aplikasi melalui kasus lengkap yang saling membedakan.</p>

  <details>
  <summary><h3>A. Empat kombinasi sifat dan sertifikat</h3></summary>

  <p><strong>Catatan:</strong> Kasus dibandingkan dengan metode yang sama agar perbedaan sifat terlihat, bukan daftar contoh acak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasi contoh tanpa menyamakan invertibel dan dapat didiagonalkan.</p>

  <h4>Poin bahasan</h4>
  <p>I; singular diagonal; Jordan; nilpotent.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>invertibel iff 0 bukan eigen; dapat didiagonalkan iff basis eigen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan kernel,χ,E_λ lalu sertifikat eigenbasis bila ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag(2,3): invertibel dan dapat didiagonalkan; diag(0,4): hanya dapat didiagonalkan; J₂(3): hanya invertibel; J₂(0): keduanya gagal. Latihan: untuk tiap matriks tulis sertifikat kernel dan banyaknya vektor eigen bebas linear, serta rujuk klasifikasi Bab 6E tanpa mengulang definisinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Jelaskan alasan tiap sifat, bukan sekadar tabel ya/tidak.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1C, Bab 4E dan Bab 6E. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5 dan 8.</p>

  </details>

  <details>
  <summary><h3>B. Peta polinomial dengan nilai eigen berbeda</h3></summary>

  <p><strong>Catatan:</strong> Hasil harus dinyatakan sebagai objek polinomial sesudah koordinat dihitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan spektrum operator dari citra basis.</p>

  <h4>Poin bahasan</h4>
  <p>P₂; operator; characteristic; diagonalisasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan operator T pada P₂ yang didefinisikan Bab 3E; k∈ℤ≥0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bentuk representasi → χ=(t−1)(t−2)(t−3) → basis eigen → hitung T^k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T^k(1+t+t²)=1+2^k t+3^k t².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai turunan atau integral polinomial.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan representasi Buku 09 dan Bab 3E/Bab 8. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5 dan 8.</p>

  </details>

  <details>
  <summary><h3>C. Jordan dengan pengubah basis bukan identitas</h3></summary>

  <p><strong>Catatan:</strong> Menguji chain pada koordinat berbeda lebih kuat daripada memeriksa J yang sudah diberikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan serta memeriksa chain pada matriks yang menyamarkan blok.</p>

  <h4>Poin bahasan</h4>
  <p>A=[3,1;−1,1]; λ=2; rank P.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v₁=(1,−1),v₂=(1,0),P=[1,1;−1,0],J=J₂(2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek Kv₁=0,Kv₂=v₁ → hitung AP=PJ → det P=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A tidak dapat didiagonalkan, m_A=(t−2)² dan χ_A sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikat memerlukan P invertibel; tidak puas hanya menebak J dari χ.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 13, Bab 14C dan Bab 17D. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5 dan 8.</p>

  </details>

  <details>
  <summary><h3>D. Audit data nullitas yang mungkin dan mustahil</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa hanya d_k meningkat belum cukup untuk mengesahkan data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah usulan tipe blok konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>d₀=0; nondecreasing d; decreasing increments.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>kenaikan d_k tidak boleh meningkat untuk kernel shift pada suatu Jordan decomposition.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan kenaikan → jika sah rekonstruksi ukuran → jika gagal beri alasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(0,2,4,5,6,6) sah blok 4,2; (0,1,3,3) mustahil karena kenaikan 1 lalu 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai akhir≤n; semua λ yang relevan diperiksa untuk klasifikasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus turunan Bab 15B–C. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5 dan 8.</p>

  </details>

  <details>
  <summary><h3>E. Audit spektral dan bentuk kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Satu keluarga contoh memisahkan kegagalan medan, regularitas basis dan tanda bentuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih teorema sesuai simetri atau Hermitian serta medan.</p>

  <h4>Poin bahasan</h4>
  <p>transpose/adjoint; positivity; witnesses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>periksa A*=A sebelum memakai basis ortonormal real-spectrum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>audit [2,1;1,2], [2,i;−i,2], [1,10;0,1] → nyatakan teorema yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>matriks terakhir eigen positif tetapi bentuk negatif pada (1,−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengganti adjoint dengan transpose di ℂ atau menghapus hipotesis simetri.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 19–22. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5 dan 8.</p>

  </details>

  <details>
  <summary><h3>F. Batas pemakaian dan rujukan lintas rumpun</h3></summary>

  <p><strong>Catatan:</strong> Kelengkapan bentuk kanonik tidak diukur dari banyaknya aplikasi luar batas yang ditambahkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan hasil spektral sebagai bekal tanpa menduplikasi aplikasi cabang lain.</p>

  <h4>Poin bahasan</h4>
  <p>exact algebra; recursion; no numerical production.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>eigen/Jordan/spectral merupakan isi Buku 11, peta umum milik Buku 09.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tandai hasil yang dipakai → rujuk prasyarat → batasi contoh eksak kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x_(k+1)=Ax_k dibahas sebagai aplikasi pangkat; x′=Ax memerlukan cabang Persamaan Diferensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membangun SVD,PCA,least squares,conditioning atau implementasi produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Rumpun 02 dengan kembali ke peta cakupan Buku 07–11. Sumber: Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024), Bab 5 dan 8.</p>

  </details>

</details>
