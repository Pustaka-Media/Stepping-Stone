# Nilai Eigen dan Diagonalisasi: Spektrum Matriks dan Bentuk Kanonik

## Daftar Bab Buku 11

<details>
<summary><strong>Bab 1: Nilai eigen sebagai arah yang dipertahankan</strong></summary>

**Catatan:** Memakai kernel dan peta Buku 09 untuk merumuskan pertanyaan spektral baru, bukan membangun ulang ruang vektor.

<details>
<summary><strong>A. Definisi nilai dan vektor eigen</strong></summary>

**Catatan:** Larangan v=0 diperlukan karena nol memenuhi persamaan untuk setiap λ.

**Brief:**
- **Tujuan:** Pembaca mampu menguji pasangan eigen dengan vektor nonnol.
- **Poin bahasan:** operator; skalar; persamaan.
- **Definisi & notasi:** Av=λv dengan v≠0.
- **Rumus & prosedur:** hitung Av → bandingkan λv → cek nonnol.
- **Contoh & latihan:** A=[2,1;0,3],v=(1,0),λ=2 memenuhi persamaan.
- **Batas & asumsi:** A persegi atau operator V→V; medan dinyatakan.
- **Keterkaitan:** Kernel peta Buku 09 memberi kriteria Bab 1B.

</details>

<details>
<summary><strong>B. Kernel bergeser sebagai ruang eigen</strong></summary>

**Catatan:** Himpunan vektor eigen saja tanpa nol bukan ruang eigen.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan E_λ termasuk nol meski vektor eigen tidak.
- **Poin bahasan:** ker(A−λI); subspace; basis.
- **Definisi & notasi:** E_λ=ker(A−λI).
- **Rumus & prosedur:** geser operator → selesaikan sistem homogen → pisahkan nol dari vektor eigen.
- **Contoh & latihan:** A=[2,1;0,3] memberi E₂=span(1,0).
- **Batas & asumsi:** E_λ didefinisikan untuk setiap λ; eigen iff E_λ≠{0}.
- **Keterkaitan:** Perhitungan basis rinci diterapkan pada Bab 3A.

</details>

<details>
<summary><strong>C. Nol sebagai nilai eigen</strong></summary>

**Catatan:** Nilai eigen nol sah dan dapat muncul dalam basis eigen lengkap.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan singularitas setara nilai eigen nol.
- **Poin bahasan:** kernel; invertibilitas; persegi.
- **Definisi & notasi:** 0 eigen iff ker A≠{0} iff det A=0.
- **Rumus & prosedur:** gunakan kriteria Buku 08–09 → buktikan dua arah.
- **Contoh & latihan:** diag(0,2) singular dan mempunyai vektor eigen (1,0).
- **Batas & asumsi:** Ukuran hingga persegi; bukan klaim matriks singular tak dapat didiagonalkan.
- **Keterkaitan:** Contoh pembanding invertibilitas ada pada Bab 6E.

</details>

<details>
<summary><strong>D. Operator dan matriks representasi</strong></summary>

**Catatan:** Eigen adalah sifat operator, bukan kebetulan angka pada satu representasi.

**Brief:**
- **Tujuan:** Pembaca mampu memindahkan persamaan eigen melalui peta koordinat.
- **Poin bahasan:** T; basis B; [v]B.
- **Definisi & notasi:** T(v)=λv iff [T]B[v]B=λ[v]B.
- **Rumus & prosedur:** terapkan peta koordinat pada kedua sisi → gunakan bijeksi.
- **Contoh & latihan:** T(a+bt)=2a+3bt pada P₁ memiliki basis eigen (1,t).
- **Batas & asumsi:** Domain dan kodomain sama, basis yang sama pada kedua sisi.
- **Keterkaitan:** Kesamaan spektrum di bawah keserupaan dibuktikan Bab 5B.

</details>

<details>
<summary><strong>E. Skala vektor eigen dan makna arah</strong></summary>

**Catatan:** Banyak vektor eigen tidak sama dengan banyak arah independen.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan nonkeunikan vektor eigen tanpa mengubah nilai.
- **Poin bahasan:** kelipatan nonnol; ray; ruang eigen.
- **Definisi & notasi:** A(cv)=λ(cv) bila c≠0.
- **Rumus & prosedur:** gunakan linearitas → cek nonnol → bandingkan contoh.
- **Contoh & latihan:** (1,1) dan (−2,−2) eigen A=[2,1;0,3] untuk λ=3.
- **Batas & asumsi:** Menjumlah vektor eigen dengan nilai berbeda umumnya bukan vektor eigen.
- **Keterkaitan:** Independensi lintas nilai dibuktikan Bab 4B.

</details>

</details>

<details>
<summary><strong>Bab 2: Polinomial karakteristik dan pencarian spektrum</strong></summary>

**Catatan:** Mengikat prosedur determinan pada medan skalar, konvensi tanda dan hitungan multiplisitas.

<details>
<summary><strong>A. Konvensi monik det(tI−A)</strong></summary>

**Catatan:** Konvensi monik dipertahankan sampai polinomial minimal.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan polinomial karakteristik tanpa mencampur tanda.
- **Poin bahasan:** χ_A; derajat n; coefficient.
- **Definisi & notasi:** χ_A(t)=det(tI−A).
- **Rumus & prosedur:** susun tI−A → ekspansi determinan → cek monik.
- **Contoh & latihan:** A=[2,1;0,3] memberi t²−5t+6.
- **Batas & asumsi:** det(A−tI) berbeda faktor (−1)^n; akar sama tetapi koefisien jangan dicampur.
- **Keterkaitan:** Memakai determinan Buku 08 dan kriteria Bab 2B.

</details>

<details>
<summary><strong>B. Akar karakteristik tepat nilai eigen</strong></summary>

**Catatan:** Determinan mencari kandidat nilai, bukan langsung memberikan basis vektor.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan χ_A(λ)=0 iff kernel bergeser nontrivial.
- **Poin bahasan:** singular; shifted matrix; field.
- **Definisi & notasi:** det(λI−A)=0 iff E_λ≠{0}.
- **Rumus & prosedur:** pakai teorema invertibilitas → ubah tanda matriks → simpulkan.
- **Contoh & latihan:** χ_A(2)=0 dan (A−2I)(1,0)=0.
- **Batas & asumsi:** λ berada dalam medan yang dipakai; akar di ekstensi tidak otomatis eigen real.
- **Keterkaitan:** Basis kandidat dihitung Bab 3A–B.

</details>

<details>
<summary><strong>C. Koefisien trace dan determinan</strong></summary>

**Catatan:** Dua invariant saja tidak cukup menentukan keserupaan pada ukuran besar.

**Brief:**
- **Tujuan:** Pembaca mampu membaca jumlah serta produk nilai eigen dengan multiplisitas.
- **Poin bahasan:** coefficient; trace; constant term.
- **Definisi & notasi:** Σλ_j=tr A, Πλ_j=det A ketika χ split.
- **Rumus & prosedur:** bandingkan koefisien faktorisasi monik → uji pada matriks kecil.
- **Contoh & latihan:** λ=2,3 memberi jumlah 5 dan produk 6.
- **Batas & asumsi:** Rumus hitungan di ℂ selalu mencakup multiplisitas; bukan metode mencari semua vektor eigen.
- **Keterkaitan:** Keterbatasan invariant muncul pada Bab 5D dan Bab 15.

</details>

<details>
<summary><strong>D. Matriks segitiga dan diagonal</strong></summary>

**Catatan:** Struktur segitiga memudahkan nilai, tetapi entri luar diagonal tetap dapat menggagalkan eigenbasis.

**Brief:**
- **Tujuan:** Pembaca mampu membaca spektrum dari diagonal untuk struktur yang sesuai.
- **Poin bahasan:** segitiga; determinant product; multiplisitas.
- **Definisi & notasi:** χ_A(t)=Π(t−a_jj) untuk A segitiga.
- **Rumus & prosedur:** gunakan determinan segitiga → identifikasi akar beserta pengulangan.
- **Contoh & latihan:** [2,7,1;0,2,4;0,0,5] mempunyai nilai 2,2,5.
- **Batas & asumsi:** Entri diagonal matriks umum tidak otomatis nilai eigen.
- **Keterkaitan:** Contoh berulang diperiksa Bab 4C.

</details>

<details>
<summary><strong>E. Medan split dan teorema dasar aljabar</strong></summary>

**Catatan:** Ada akar kompleks lengkap masih dapat menyisakan kekurangan vektor eigen.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan kapan semua akar tersedia sebagai skalar.
- **Poin bahasan:** ℝ; ℂ; characteristic split.
- **Definisi & notasi:** setiap χ derajat n memiliki n akar di ℂ dengan multiplisitas.
- **Rumus & prosedur:** gunakan hasil Buku 10 → pisahkan real/nonreal → tetapkan medan sebelum klaim.
- **Contoh & latihan:** [0,−1;1,0] mempunyai χ=t²+1 yang tidak split di ℝ.
- **Batas & asumsi:** Tidak membuktikan teorema dasar aljabar ulang atau menganggap split berarti dapat didiagonalkan.
- **Keterkaitan:** Dijelaskan pada Bab 7C dan teori Jordan Bab 14.

</details>

</details>

<details>
<summary><strong>Bab 3: Menghitung basis ruang eigen</strong></summary>

**Catatan:** Menerapkan sistem homogen pada matriks bergeser dengan pemeriksaan pasangan secara langsung.

<details>
<summary><strong>A. Eliminasi pada A−λI</strong></summary>

**Catatan:** Langkah akhir substitusi Av=λv menguji kesalahan geser tanda.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung seluruh ruang eigen dari parameter.
- **Poin bahasan:** row reduction; free variables; basis.
- **Definisi & notasi:** E_λ=solution(A−λI)v=0.
- **Rumus & prosedur:** susun matriks → eliminasi → parameterkan → pilih basis.
- **Contoh & latihan:** A=[2,1;0,3], λ=3 memberi x=y sehingga basis (1,1).
- **Batas & asumsi:** λ harus sudah kandidat; basis diambil sebagai vektor domain, bukan baris RREF.
- **Keterkaitan:** Menggunakan Buku 07 dan definisi Bab 1B.

</details>

<details>
<summary><strong>B. Mendeteksi kandidat nilai yang salah</strong></summary>

**Catatan:** Metode verifikasi dapat menolak kesalahan akar sebelum membangun matriks P.

**Brief:**
- **Tujuan:** Pembaca mampu menolak λ bila sistem hanya punya solusi nol.
- **Poin bahasan:** rank penuh; kernel trivial; rejection.
- **Definisi & notasi:** rank(A−λI)=n ⇒ E_λ={0}.
- **Rumus & prosedur:** eliminasi → lihat tiada free variable → tolak kandidat.
- **Contoh & latihan:** A=diag(2,3), λ=4 memberi hanya v=0.
- **Batas & asumsi:** Vektor nol tidak digunakan untuk menyelamatkan kandidat nilai.
- **Keterkaitan:** Menyambung kriteria karakteristik Bab 2B.

</details>

<details>
<summary><strong>C. Ruang eigen untuk nilai berulang</strong></summary>

**Catatan:** Pengulangan akar tidak memberi pengulangan vektor independen secara otomatis.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dimensi bukan menghitung salinan nilai.
- **Poin bahasan:** scalar matrix; defective; free variable.
- **Definisi & notasi:** E₂(2I₂)=ℝ², E₂([2,1;0,2])=span(e₁).
- **Rumus & prosedur:** kurangkan 2I → bandingkan rank → tulis basis.
- **Contoh & latihan:** dua matriks sama-sama χ=(t−2)² tetapi dim ruang eigen 2 dan 1.
- **Batas & asumsi:** Medan ℝ atau ℂ sama untuk contoh ini.
- **Keterkaitan:** Menjadi perbedaan multiplisitas Bab 4A.

</details>

<details>
<summary><strong>D. Gabungan basis ruang eigen</strong></summary>

**Catatan:** Penempatan label sejak awal mencegah D tertukar dari urutan P.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun daftar calon basis eigen dengan label nilai.
- **Poin bahasan:** bases per λ; jumlah langsung; ordering.
- **Definisi & notasi:** gabungkan basis E_λ untuk λ berbeda.
- **Rumus & prosedur:** hitung tiap basis → beri label λ pada tiap kolom → cek total panjang.
- **Contoh & latihan:** untuk A=[2,1;0,3], kolom (1,0),(1,1) berlabel 2,3.
- **Batas & asumsi:** Alasan bebas lintas nilai dibuktikan Bab 4B; jumlah bisa kurang dari n.
- **Keterkaitan:** Prosedur diagonalisasi Bab 6B memakai daftar ini.

</details>

<details>
<summary><strong>E. Eigen pada ruang polinomial kecil</strong></summary>

**Catatan:** Contoh abstrak menunjukkan hitungan spektrum tidak terbatas pada tuple yang diberikan sejak awal.

**Brief:**
- **Tujuan:** Pembaca mampu mencari basis eigen operator nonkoordinat.
- **Poin bahasan:** P₂; coefficient scaling; standard monomial.
- **Definisi & notasi:** T(a+bt+ct²)=a+2bt+3ct².
- **Rumus & prosedur:** terapkan pada 1,t,t² → baca nilai → buktikan basis.
- **Contoh & latihan:** nilai eigen 1,2,3 dengan vektor eigen 1,t,t².
- **Batas & asumsi:** Tidak memakai diferensiasi/integrasi polinomial sebagai operasi peta.
- **Keterkaitan:** Hubungkan representasi Buku 09 dan Bab 1D.

</details>

</details>

<details>
<summary><strong>Bab 4: Multiplisitas dan independensi spektral</strong></summary>

**Catatan:** Memisahkan hitungan akar dari dimensi arah dan membuktikan alasan penggabungan ruang eigen sah.

<details>
<summary><strong>A. Multiplisitas aljabar dan geometrik</strong></summary>

**Catatan:** Istilah multiplisitas tanpa penjelasan jenisnya mudah menyembunyikan kesimpulan salah.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan dua ukuran yang tidak saling menggantikan.
- **Poin bahasan:** m_alg; m_geo; characteristic root.
- **Definisi & notasi:** m_alg(λ)=orde akar χ, m_geo(λ)=dim E_λ.
- **Rumus & prosedur:** faktorkan χ → eliminasi A−λI → bandingkan.
- **Contoh & latihan:** [2,1;0,2] mempunyai m_alg=2,m_geo=1.
- **Batas & asumsi:** λ benar-benar eigen; m_geo minimal 1.
- **Keterkaitan:** Dipakai dalam kriteria Bab 6C.

</details>

<details>
<summary><strong>B. Independensi vektor eigen untuk nilai berbeda</strong></summary>

**Catatan:** Faktor λ_j−λ_k yang tidak nol adalah alasan relasi dapat diperkecil.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan daftar eigen lintas nilai bebas.
- **Poin bahasan:** minimal relation; shifted operator; induction.
- **Definisi & notasi:** v_j dengan λ_j berbeda semuanya bebas.
- **Rumus & prosedur:** ambil relasi terpendek → terapkan A−λ_kI → relasi lebih pendek dengan koefisien nonnol → kontradiksi.
- **Contoh & latihan:** nilai eigen 2,3 pada contoh A memberi dua vektor bebas.
- **Batas & asumsi:** Satu vektor nonnol dipilih per nilai; tidak mengatakan semua vektor di satu ruang eigen bebas.
- **Keterkaitan:** Membenarkan daftar gabungan Bab 3D.

</details>

<details>
<summary><strong>C. Batas geometrik oleh aljabar</strong></summary>

**Catatan:** Pertidaksamaan harus dibuktikan dari struktur, bukan banyak contoh.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dim E_λ≤m_alg(λ).
- **Poin bahasan:** extend basis; invariant ruang eigen; block segitiga.
- **Definisi & notasi:** basis E_λ panjang r memberi faktor (t−λ)^r pada χ_A.
- **Rumus & prosedur:** perluas basis E_λ → matriks [λI,B;0,C] → faktorkan determinan blok segitiga.
- **Contoh & latihan:** dim E₂=1≤2 untuk shear bergeser.
- **Batas & asumsi:** Turunan bukti lokal memakai hasil basis Buku 09 dan determinan Buku 08.
- **Keterkaitan:** Dasar jumlah dimensi Bab 6C dan tergeneralisasi space Bab 12.

</details>

<details>
<summary><strong>D. Nilai berbeda cukup tetapi bukan perlu</strong></summary>

**Catatan:** Keberhasilan eigenbasis ditentukan jumlah arah, bukan banyak nilai berbeda saja.

**Brief:**
- **Tujuan:** Pembaca mampu memberi dua jenis matriks dapat didiagonalkan.
- **Poin bahasan:** n distinct; repeated eigenbasis; examples.
- **Definisi & notasi:** I_n dapat didiagonalkan meski hanya satu nilai eigen.
- **Rumus & prosedur:** gunakan teorema independensi → bandingkan scalar matrix → simpulkan satu arah.
- **Contoh & latihan:** diag(2,2,3) mempunyai eigenbasis standar.
- **Batas & asumsi:** Jangan mengubah kondisi cukup menjadi iff.
- **Keterkaitan:** Kriteria iff yang benar pada Bab 6A.

</details>

<details>
<summary><strong>E. Defective dan kekurangan arah</strong></summary>

**Catatan:** Kekurangan arah menjadi motivasi tergeneralisasi vektor eigen, bukan bukti bentuk kanonik sudah ditemukan.

**Brief:**
- **Tujuan:** Pembaca mampu memutuskan kegagalan diagonalisasi melalui total dimensi.
- **Poin bahasan:** defect; split; sum ruang-ruang eigen.
- **Definisi & notasi:** χ split tetapi Σdim E_λ&lt;n ⇒ defective.
- **Rumus & prosedur:** hitung semua ruang-ruang eigen → jumlahkan dimensinya → jelaskan vektor yang kurang.
- **Contoh & latihan:** J₂(2) mempunyai hanya satu arah eigen untuk ruang dimensi dua.
- **Batas & asumsi:** Istilah defective di sini untuk kekurangan basis eigen pada medan split.
- **Keterkaitan:** Diperbaiki dengan rantai Jordan Bab 13.

</details>

<details>
<summary><strong>F. Jumlah dua vektor eigen dan kapan tetap eigen</strong></summary>

**Catatan:** Ketertutupan berlaku pada ruang eigen termasuk nol, bukan pada semua vektor eigen berbagai nilai.

**Brief:**
- **Tujuan:** Pembaca mampu menguji penjumlahan dengan membedakan nilai sama dan berbeda.
- **Poin bahasan:** same ruang eigen; independent values; sum.
- **Definisi & notasi:** Av=λv,Aw=μw.
- **Rumus & prosedur:** bila λ=μ gunakan linearitas; bila λ≠μ dan v,w nonnol gunakan independensi untuk menolak eigen pada v+w.
- **Contoh & latihan:** untuk diag(2,3), e₁+e₂ bukan vektor eigen.
- **Batas & asumsi:** Jumlah bisa nol jika nilai sama; nol bukan vektor eigen.
- **Keterkaitan:** Memakai Bab 1E dan independensi Bab 4B.

</details>

</details>

<details>
<summary><strong>Bab 5: Keserupaan dan invariant representasi</strong></summary>

**Catatan:** Membedakan pergantian basis dari eliminasi serta memilih invariant yang cukup dan yang tidak.

<details>
<summary><strong>A. Keserupaan (similarity) berasal dari satu operator</strong></summary>

**Catatan:** Rumus Buku 09 digunakan sebagai prasyarat, bukan dibangun ulang sepanjang bab.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan B=P⁻¹AP dengan arah basis jelas.
- **Poin bahasan:** P old←new; operator; basis.
- **Definisi & notasi:** [v]lama=P[v]baru ⇒ B=P⁻¹AP.
- **Rumus & prosedur:** tulis diagram → substitusi → simpulkan AP=PB.
- **Contoh & latihan:** A=[2,1;0,3], P=[1,1;0,1] memberi B=diag(2,3).
- **Batas & asumsi:** P invertibel; domain dan kodomain operator sama.
- **Keterkaitan:** Memakai pergantian basis Buku 09 Bab 14C–D untuk endomorfisme (R=S=P), lalu memilih eigenbasis pada Bab 6.

</details>

<details>
<summary><strong>B. Karakteristik dan ruang eigen di bawah keserupaan</strong></summary>

**Catatan:** Vektor eigen koordinat berubah, tetapi jumlah arah untuk λ tidak berubah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan nilai eigen dan dim ruang eigen invariant.
- **Poin bahasan:** conjugation; determinant; map P.
- **Definisi & notasi:** ker(B−λI)=P⁻¹ker(A−λI).
- **Rumus & prosedur:** faktorkan B−λI → tarik kernel → ambil dimensi; determinan memberi χ sama.
- **Contoh & latihan:** E₃(B)=span(e₂) dipetakan P ke span(1,1).
- **Batas & asumsi:** B=P⁻¹AP dengan P invertibel.
- **Keterkaitan:** Dipakai membedakan kandidat similar pada Bab 5D.

</details>

<details>
<summary><strong>C. Row equivalence bukan keserupaan</strong></summary>

**Catatan:** Tujuan operasi harus dibedakan agar metode benar tidak dipakai pada objek salah.

**Brief:**
- **Tujuan:** Pembaca mampu menolak pemakaian RREF untuk menentukan spektrum.
- **Poin bahasan:** left multiplication; conjugation; invariant lost.
- **Definisi & notasi:** EA dan P⁻¹AP adalah operasi berbeda.
- **Rumus & prosedur:** beri contoh → hitung nilai eigen sebelum/sesudah → simpulkan.
- **Contoh & latihan:** diag(2,3) ber-RREF I₂ tetapi nilai eigen berubah dari 2,3 ke 1,1.
- **Batas & asumsi:** RREF tetap alat menghitung kernel A−λI, bukan pengganti A dalam pertanyaan eigen.
- **Keterkaitan:** Menghubungkan Buku 07 dan Bab 3A.

</details>

<details>
<summary><strong>D. Invariant sama belum berarti similar</strong></summary>

**Catatan:** Memilih invariant lebih halus diperlukan untuk bentuk kanonik.

**Brief:**
- **Tujuan:** Pembaca mampu menolak klasifikasi hanya dari trace,det atau χ.
- **Poin bahasan:** repeated root; kernel dimensions; counterexample.
- **Definisi & notasi:** χ(2I₂)=χ(J₂(2))=(t−2)².
- **Rumus & prosedur:** bandingkan m_geo → gunakan invariansi Bab 5B → tolak keserupaan.
- **Contoh & latihan:** trace 4 dan det 4 sama, tetapi dua matriks tersebut tidak similar.
- **Batas & asumsi:** Kesamaan invariant perlu tetapi bisa tidak cukup.
- **Keterkaitan:** Urutan nullitas Bab 15 memberi informasi tambahan.

</details>

<details>
<summary><strong>E. Nonkeunikan basis versus keunikan struktur</strong></summary>

**Catatan:** Bentuk kanonik unik sampai urutan blok tidak berarti matriks pengubah basis unik.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan banyak P dari invariant blok.
- **Poin bahasan:** vektor eigen scaling; permutation; canonical data.
- **Definisi & notasi:** mengganti skala kolom eigen tak nol tidak mengubah bentuk D bila urutan sama.
- **Rumus & prosedur:** pilih dua P → cek AP=PD keduanya → bedakan data spektral.
- **Contoh & latihan:** P dan P diag(2,3) dapat diagonalize A yang sama.
- **Batas & asumsi:** Permutasi kolom P harus diikuti permutasi D.
- **Keterkaitan:** Prinsip ini dibawa ke Jordan Bab 14E.

</details>

</details>

<details>
<summary><strong>Bab 6: Diagonalisasi dan sertifikat AP=PD</strong></summary>

**Catatan:** Membuat keputusan dapat didiagonalkan disertai bukti kolom dan pemeriksaan dua arah yang cukup.

<details>
<summary><strong>A. Teorema eigenbasis iff dapat didiagonalkan</strong></summary>

**Catatan:** Pemeriksaan kolom memberi bukti lebih transparan daripada hanya mencetak hasil inverse.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan A=PDP⁻¹ setara basis eigen.
- **Poin bahasan:** invertible columns; matching labels; two directions.
- **Definisi & notasi:** AP=PD iff Av_j=λ_jv_j pada tiap kolom.
- **Rumus & prosedur:** buktikan dari basis eigen → P invertibel; sebaliknya baca kolom P dari AP=PD.
- **Contoh & latihan:** A=[2,1;0,3] dengan P=[1,1;0,1],D=diag(2,3).
- **Batas & asumsi:** Semua matriks n×n di medan sama.
- **Keterkaitan:** Menyatukan Bab 3D dan keserupaan Bab 5A.

</details>

<details>
<summary><strong>B. Prosedur diagonalisasi lengkap</strong></summary>

**Catatan:** Output gagal adalah kesimpulan sah bila disertai dimensi yang kurang.

**Brief:**
- **Tujuan:** Pembaca mampu menghasilkan P,D atau alasan gagal.
- **Poin bahasan:** roots; bases; count; verification.
- **Definisi & notasi:** χ → E_λ → jumlah basis → P,D → AP=PD.
- **Rumus & prosedur:** lakukan urutan tersebut → cek det P atau rank P → cocokkan urutan diagonal.
- **Contoh & latihan:** untuk A=[2,1;0,3], AP=PD=[2,3;0,3].
- **Batas & asumsi:** Jika total basis kurang n, jangan menambah vektor bukan eigen demi melengkapi P.
- **Keterkaitan:** Menggunakan Bab 2–4 tanpa mengulang teori eliminasi.

</details>

<details>
<summary><strong>C. Kriteria multiplisitas pada polinomial split</strong></summary>

**Catatan:** Kriteria ini menutup celah antara hitungan akar dan hitungan arah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan iff m_geo=m_alg untuk setiap nilai.
- **Poin bahasan:** direct ruang eigen sum; total n; inequalities.
- **Definisi & notasi:** χ split ⇒ dapat didiagonalkan iff Σdim E_λ=n iff tiap m_geo=m_alg.
- **Rumus & prosedur:** gunakan independensi lintas ruang-ruang eigen → jumlah dimensi → gunakan Σm_alg=n.
- **Contoh & latihan:** diag(2,2,3) lolos; diag(J₂(2),3) gagal.
- **Batas & asumsi:** Split wajib; tanpa itu eigen real dapat hilang.
- **Keterkaitan:** Tergeneralisasi space Bab 12 mengisi dimensi yang hilang.

</details>

<details>
<summary><strong>D. Permutasi dan normalisasi kolom</strong></summary>

**Catatan:** Unit vektor eigen tidak otomatis saling ortogonal pada matriks nonsimetris.

**Brief:**
- **Tujuan:** Pembaca mampu memodifikasi sertifikat tanpa merusak pasangan.
- **Poin bahasan:** scale; order; vektor eigen freedom.
- **Definisi & notasi:** P′=PC dengan C diagonal invertibel memberi D sama.
- **Rumus & prosedur:** periksa kolom berskala → permutasikan bersama D bila urutan berubah.
- **Contoh & latihan:** menukar kolom contoh A memberi D′=diag(3,2).
- **Batas & asumsi:** Normalisasi unit tidak wajib untuk diagonalisasi umum.
- **Keterkaitan:** Perbedaan diagonalisasi ortogonal dibahas Bab 20.

</details>

<details>
<summary><strong>E. Invertibel dan dapat didiagonalkan adalah dua pertanyaan</strong></summary>

**Catatan:** Sifat invers tidak mengukur kelengkapan arah eigen.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi empat kombinasi sifat.
- **Poin bahasan:** zero nilai eigen; defective; diagonal matrix.
- **Definisi & notasi:** invertibel iff 0 bukan nilai eigen, dapat didiagonalkan iff eigenbasis.
- **Rumus & prosedur:** pilih empat contoh → cek kernel dan arah → pisahkan kriteria.
- **Contoh & latihan:** I₂: keduanya; diag(0,1): hanya dapat didiagonalkan; J₂(1): hanya invertibel; J₂(0): keduanya gagal.
- **Batas & asumsi:** Contoh dalam ℝ atau ℂ.
- **Keterkaitan:** Memakai Bab 1C dan menyiapkan uji integratif Bab 23A.

</details>

</details>

<details>
<summary><strong>Bab 7: Spektrum real dan kompleks</strong></summary>

**Catatan:** Menjelaskan pengaruh medan serta pasangan konjugat tanpa mengambil teori fungsi kompleks Buku 10.

<details>
<summary><strong>A. Eigen kompleks dari sistem homogen</strong></summary>

**Catatan:** Medan perlu ditulis pada basis agar hasil tidak disalahartikan sebagai basis real.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung vektor dengan aritmetika kompleks.
- **Poin bahasan:** λ=i; kernel; nonzero.
- **Definisi & notasi:** R=[0,−1;1,0] dan E_i=span(1,−i) di ℂ².
- **Rumus & prosedur:** susun R−iI → selesaikan → substitusi.
- **Contoh & latihan:** R(1,−i)=(i,1)=i(1,−i).
- **Batas & asumsi:** Perhitungan kompleks menggunakan aljabar Buku 10, tidak holomorfi.
- **Keterkaitan:** Menjadi contoh perubahan medan Bab 7C.

</details>

<details>
<summary><strong>B. Pasangan konjugat untuk matriks real</strong></summary>

**Catatan:** Tanda garis konjugasi yang hilang saat ekstraksi harus ditulis kembali.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan conjugate eigenpair.
- **Poin bahasan:** A real; conj; conjugate root.
- **Definisi & notasi:** Av=λv ⇒ A conj(v)=conj(λ)conj(v).
- **Rumus & prosedur:** konjugasi persamaan → gunakan A real → simpulkan.
- **Contoh & latihan:** λ=i,v=(1,−i) menghasilkan λ=−i,v=(1,i) untuk R.
- **Batas & asumsi:** Jika A kompleks umum, A tidak sama dengan conj(A); implikasi ini tidak otomatis.
- **Keterkaitan:** Menghubungkan pasangan akar Buku 10 dengan representasi Bab 7D.

</details>

<details>
<summary><strong>C. Dapat didiagonalkan di ℂ tetapi tidak di ℝ</strong></summary>

**Catatan:** Perluasan medan menyelesaikan kekurangan nilai, bukan semua kekurangan arah.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan dua klaim pada operator real yang sama.
- **Poin bahasan:** scalar extension; complex basis; real obstruction.
- **Definisi & notasi:** R memiliki χ=t²+1, tidak eigenbasis real tetapi dua vektor eigen kompleks bebas.
- **Rumus & prosedur:** buktikan tiada akar real → bangun dua kolom kompleks → cek invertibel.
- **Contoh & latihan:** P=[1,1;−i,i], D=diag(i,−i) memberi RP=PD.
- **Batas & asumsi:** Tidak mengatakan setiap matriks real dapat didiagonalkan setelah ke ℂ; Jordan tetap mungkin.
- **Keterkaitan:** Dibandingkan defective split Bab 4E.

</details>

<details>
<summary><strong>D. Blok real dari sepasang eigen kompleks</strong></summary>

**Catatan:** Tanda blok bergantung urutan dan pilihan w, sehingga harus dicek lewat kolom.

**Brief:**
- **Tujuan:** Pembaca mampu membangun bentuk 2×2 real melalui bagian real/imajiner.
- **Poin bahasan:** v=u+iw; λ=a+ib; real basis.
- **Definisi & notasi:** Au=au−bw, Aw=bu+aw.
- **Rumus & prosedur:** cocokkan komponen Av=λv → buktikan u,w bebas untuk b≠0 → susun basis.
- **Contoh & latihan:** A=[2,−3;3,2] dengan λ=2+3i dan v=(1,−i): Av=(2+3i, 3−2i)=λv; di sini u=(1,0), w=(0,−1), sehingga basis (u,−w) adalah basis standar dan blok realnya [2,−3;3,2]. Latihan: verifikasi pasangan konjugat λ=2−3i dengan v=(1,i).
- **Batas & asumsi:** A real,b≠0; rumus diturunkan lokal, bukan klaim bagian sumber yang belum dibaca.
- **Keterkaitan:** Bukan diagonalisasi real; mengantar bentuk blok Bab 14D.

</details>

<details>
<summary><strong>E. Matriks kompleks belum tentu Hermitian</strong></summary>

**Catatan:** Teorema Hermitian nanti menambahkan struktur yang benar-benar kuat.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan semua eigen ada dari kelas spektral khusus.
- **Poin bahasan:** split; defective; adjoint.
- **Definisi & notasi:** J₂(i) memiliki dua akar i menurut multiplisitas tetapi satu arah eigen.
- **Rumus & prosedur:** hitung kernel J−iI → bandingkan dengan dimensi → cek A*≠A.
- **Contoh & latihan:** [i,1;0,i] tidak dapat didiagonalkan di ℂ.
- **Batas & asumsi:** Kehadiran skalar kompleks tidak menjamin basis eigen ataupun nilai eigen real.
- **Keterkaitan:** Menyiapkan batas Bab 21A.

</details>

</details>

<details>
<summary><strong>Bab 8: Pangkat matriks dan rekursi diskret</strong></summary>

**Catatan:** Memakai eigenbasis untuk rumus pangkat eksak, bukan mengembangkan algoritme numerik produksi.

<details>
<summary><strong>A. Pangkat nonnegatif dari diagonalisasi</strong></summary>

**Catatan:** Pembatalan P⁻¹P adalah alasan rumus bekerja, bukan sifat distributif pangkat umum.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung A^k melalui D^k.
- **Poin bahasan:** cancellation; k integer; nilai eigen powers.
- **Definisi & notasi:** A^k=PD^kP⁻¹ untuk k≥0.
- **Rumus & prosedur:** kalikan dua faktor → buktikan induksi → baca diagonal.
- **Contoh & latihan:** A=[2,1;0,3] memberi A²=[4,5;0,9].
- **Batas & asumsi:** k=0 memberi I; tidak memangkatkan tiap entri A.
- **Keterkaitan:** Polinomial A menggunakan ide serupa pada Bab 18.

</details>

<details>
<summary><strong>B. Rumus umum untuk matriks segitiga yang dapat didiagonalkan</strong></summary>

**Catatan:** Kasus k=0 menguji konstanta dan posisi entri sebelum rumus dipakai jauh.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan seluruh deret pangkat dari satu eigenbasis.
- **Poin bahasan:** offdiagonal; 2^k; 3^k.
- **Definisi & notasi:** [2,1;0,3]^k=[2^k,3^k−2^k;0,3^k].
- **Rumus & prosedur:** pakai P,D Bab 6 → kalikan simbolik → cek k=0,1.
- **Contoh & latihan:** k=3 memberi [8,19;0,27].
- **Batas & asumsi:** k bulat nonnegatif; bentuk ini khusus contoh, bukan setiap segitiga.
- **Keterkaitan:** Memakai sertifikat Bab 6B.

</details>

<details>
<summary><strong>C. Pangkat negatif ketika invertibel</strong></summary>

**Catatan:** Keberhasilan diagonalisasi tidak menghapus syarat inverse.

**Brief:**
- **Tujuan:** Pembaca mampu memakai nilai eigen reciprocal dengan domain yang tepat.
- **Poin bahasan:** no zero λ; negative k; inverse.
- **Definisi & notasi:** A⁻k=PD⁻kP⁻¹ jika semua λ≠0.
- **Rumus & prosedur:** periksa nol eigen → invert D → gunakan pangkat positif inverse.
- **Contoh & latihan:** diag(2,3)⁻¹=diag(1/2,1/3).
- **Batas & asumsi:** Tidak mendefinisikan pangkat negatif pada matriks singular meski dapat didiagonalkan.
- **Keterkaitan:** Menghubungkan dua pertanyaan Bab 6E.

</details>

<details>
<summary><strong>D. Rekursi diskret dua komponen</strong></summary>

**Catatan:** Menentukan kondisi awal penting karena spektrum saja tidak menentukan orbit tertentu.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan x_(k+1)=Ax_k melalui koefisien eigen.
- **Poin bahasan:** initial state; coordinate; powers.
- **Definisi & notasi:** x_k=PD^kP⁻¹x₀.
- **Rumus & prosedur:** ubah x₀ ke basis eigen → kalikan tiap mode → rekonstruksi.
- **Contoh & latihan:** A=[2,1;0,3],x₀=(0,1) memberi x_k=(3^k−2^k,3^k).
- **Batas & asumsi:** k≥0; bukan sistem diferensial kontinu atau teori Markov lengkap.
- **Keterkaitan:** Penerapan langsung rumus Bab 8B.

</details>

<details>
<summary><strong>E. Batas dinamika dan nilai eigen satu</strong></summary>

**Catatan:** Arah tergeneralisasi dapat tumbuh walaupun diagonal tidak membesar.

**Brief:**
- **Tujuan:** Pembaca mampu menolak kesimpulan stabil hanya dari |λ|≤1.
- **Poin bahasan:** Jordan growth; initial direction; spectral radius.
- **Definisi & notasi:** J₂(1)^k=[1,k;0,1].
- **Rumus & prosedur:** hitung pangkat dari nilpoten → uji x₀=e₂ → lihat pertumbuhan.
- **Contoh & latihan:** x_k=(k,1) tidak terbatas meski semua nilai eigen 1.
- **Batas & asumsi:** Pada tahap ini rumus dapat dibuktikan induksi; Jordan formal disusun Bab 13–14.
- **Keterkaitan:** Mengantar kebutuhan nilpoten Bab 10 dan pangkat Jordan Bab 18D.

</details>

</details>

<details>
<summary><strong>Bab 9: Subruang invariant dan representasi blok</strong></summary>

**Catatan:** Menambah syarat invariant pada pelengkap aljabar agar pembagian ruang sesuai aksi operator.

<details>
<summary><strong>A. Definisi invariant dan restriksi operator</strong></summary>

**Catatan:** Cukup menguji basis setelah alasan linearitas disebut, bukan mencoba beberapa titik acak.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan apakah A(U)⊆U.
- **Poin bahasan:** subspace; image basis; restriction.
- **Definisi & notasi:** U invariant iff citra tiap vektor basis U berada di U.
- **Rumus & prosedur:** uji basis → gunakan linearitas untuk semua U → bentuk restriksi.
- **Contoh & latihan:** J₂(2) menjaga span(e₁).
- **Batas & asumsi:** U≤V dan A:V→V; tidak setiap subruang invariant.
- **Keterkaitan:** Menggunakan restriksi Buku 09 dan menuju blok Bab 9B.

</details>

<details>
<summary><strong>B. Basis diawali subruang invariant</strong></summary>

**Catatan:** Nol di satu blok tidak otomatis berarti dekomposisi jumlah langsung invariant.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan blok segitiga dari urutan basis.
- **Poin bahasan:** extend basis; lower-left zero; restriction matrix.
- **Definisi & notasi:** A_B=[B,C;0,D] bila basis U di awal.
- **Rumus & prosedur:** tulis citra basis U → lihat koordinat komponen luar nol → baca blok.
- **Contoh & latihan:** J₂(2) dengan U=span(e₁) berbentuk [2,1;0,2].
- **Batas & asumsi:** Blok C boleh nonnol meski U invariant.
- **Keterkaitan:** Pelengkap invariant diuji Bab 9C.

</details>

<details>
<summary><strong>C. Pelengkap aljabar tidak otomatis invariant</strong></summary>

**Catatan:** Titik gagal ada pada citra komponen, bukan pada keunikan dekomposisi vektornya.

**Brief:**
- **Tujuan:** Pembaca mampu memberi penyangkal pada pemilihan sembarang pelengkap.
- **Poin bahasan:** jumlah langsung; offdiagonal; eigenline.
- **Definisi & notasi:** ℝ²=span(e₁)⊕span(e₂) tetapi J₂(2)e₂=e₁+2e₂.
- **Rumus & prosedur:** cek jumlah langsung → cek image e₂ → tolak invariansi.
- **Contoh & latihan:** W=span(e₂) bukan invariant untuk J₂(2).
- **Batas & asumsi:** Syarat pelengkap dari Buku 09 berbeda dari pelengkap invariant.
- **Keterkaitan:** Membedakan blok segitiga Bab 9B dari blok diagonal Bab 9D.

</details>

<details>
<summary><strong>D. Jumlah langsung invariant dan blok diagonal</strong></summary>

**Catatan:** Dua blok nol mencerminkan dua klaim pelestarian yang berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua restriksi terpisah memberi blok diagonal.
- **Poin bahasan:** U⊕W; both invariant; basis concatenation.
- **Definisi & notasi:** V=U⊕W dan dua invariant ⇒ [A]=diag(A|U,A|W).
- **Rumus & prosedur:** gabungkan basis → periksa citra dua sisi → hilangkan dua blok silang.
- **Contoh & latihan:** diag(2,3) menjaga kedua sumbu sehingga bloknya terpisah.
- **Batas & asumsi:** Kedua subruang wajib invariant, bukan hanya salah satunya.
- **Keterkaitan:** Dipakai untuk tergeneralisasi ruang eigen decomposition Bab 12.

</details>

<details>
<summary><strong>E. Kernel dan image polinomial A invariant</strong></summary>

**Catatan:** Komutasi menyediakan alasan invariansi tanpa harus mencari basis eksplisit lebih dulu.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan sumber subruang invariant yang sistematis.
- **Poin bahasan:** commuting; p(A); kernel/image.
- **Definisi & notasi:** A p(A)=p(A)A.
- **Rumus & prosedur:** buktikan komutasi setiap pangkat → jika p(A)v=0 maka p(A)Av=0; jika w=p(A)v maka Aw=p(A)Av.
- **Contoh & latihan:** ker(A−λI)^k dan image(A−λI)^k invariant.
- **Batas & asumsi:** Polinomial dalam operator yang sama; matriks sembarang tidak selalu commute.
- **Keterkaitan:** Menjadi dasar stabilisasi Bab 11 dan dekomposisi Bab 12.

</details>

<details>
<summary><strong>F. Subruang siklik dari orbit satu vektor</strong></summary>

**Catatan:** Pilihan v menentukan seberapa banyak ruang dapat dijangkau oleh satu chain.

**Brief:**
- **Tujuan:** Pembaca mampu membangun ruang invariant yang dibangkitkan satu orbit.
- **Poin bahasan:** Krylov span aljabar; powers; termination.
- **Definisi & notasi:** U=span(v,Av,A²v,…).
- **Rumus & prosedur:** gunakan ketergantungan hingga untuk menutup daftar → cek AU⊆U.
- **Contoh & latihan:** J₃(0) dengan v=e₃ memberi U=ℝ³, tetapi v=e₁ hanya span(e₁).
- **Batas & asumsi:** Istilah orbit di sini aljabar eksak; tidak membangun metode Krylov numerik.
- **Keterkaitan:** Menghubungkan Bab 9E dengan top vector Bab 13A.

</details>

</details>

<details>
<summary><strong>Bab 10: Operator nilpoten dan ukuran kehilangan arah</strong></summary>

**Catatan:** Memahami blok nol sebagai struktur dasar sebelum menambah nilai eigen pada diagonal Jordan.

<details>
<summary><strong>A. Definisi dan indeks nilpotensi</strong></summary>

**Catatan:** Menemukan satu pangkat nol memberi batas atas indeks, belum tentu indeks minimal.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan pangkat pertama yang menjadi nol.
- **Poin bahasan:** N^r=0; minimal r; zero operator.
- **Definisi & notasi:** indeks r berarti N^r=0 dan N^(r−1)≠0.
- **Rumus & prosedur:** hitung pangkat → temukan nol pertama → beri saksi pangkat sebelumnya nonnol.
- **Contoh & latihan:** N=[0,1;0,0] memiliki indeks 2.
- **Batas & asumsi:** Ruang nonnol; operator nol berindeks 1.
- **Keterkaitan:** Dipakai membatasi panjang rantai Bab 13.

</details>

<details>
<summary><strong>B. Kernel pangkat yang naik</strong></summary>

**Catatan:** Urutan kernel menyimpan lebih banyak informasi daripada kernel pertama saja.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ker N^k⊆ker N^(k+1).
- **Poin bahasan:** inclusion; applying N; stabilization.
- **Definisi & notasi:** N^kv=0 ⇒ N^(k+1)v=0.
- **Rumus & prosedur:** terapkan N → buktikan inklusi → hitung dimensi contoh.
- **Contoh & latihan:** J₃(0) memberi nullitas 1,2,3.
- **Batas & asumsi:** Semua kernel dalam domain yang sama.
- **Keterkaitan:** Tergeneralisasi space Bab 11A memperluas ide dengan shift λ.

</details>

<details>
<summary><strong>C. Image pangkat yang turun</strong></summary>

**Catatan:** Ruang hasil yang menyusut memberi cara kedua membaca hilangnya informasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan im N^(k+1)⊆im N^k.
- **Poin bahasan:** nested image; rank; finite dimension.
- **Definisi & notasi:** N^(k+1)v=N^k(Nv).
- **Rumus & prosedur:** gunakan saksi preimage → simpulkan inklusi → cocokkan rank–nullity.
- **Contoh & latihan:** J₃(0) mempunyai rank N,N²,N³ sebesar 2,1,0.
- **Batas & asumsi:** Kenaikan nullitas berpasangan dengan penurunan rank pada ukuran tetap.
- **Keterkaitan:** Memakai rank–nullity Buku 09 dan data blok Bab 15.

</details>

<details>
<summary><strong>D. Nilpoten hanya memiliki nilai eigen nol</strong></summary>

**Catatan:** Nilpoten nonnol adalah contoh dasar spektrum yang tidak menentukan operator.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan λ^r=0 dari eigenpair.
- **Poin bahasan:** vektor eigen; powers; nonzero.
- **Definisi & notasi:** Nv=λv ⇒ N^rv=λ^rv.
- **Rumus & prosedur:** gunakan N^r=0 dan v≠0 → simpulkan λ=0.
- **Contoh & latihan:** J₂(0) hanya nilai eigen 0 tetapi tidak dapat didiagonalkan.
- **Batas & asumsi:** Hanya nilai eigen nol tidak berarti operator nol.
- **Keterkaitan:** Dapat didiagonalkan nilpoten diperiksa Bab 10E.

</details>

<details>
<summary><strong>E. Nilpoten dapat didiagonalkan tepat operator nol</strong></summary>

**Catatan:** Bukti ini memberi keputusan cepat tanpa mencari semua vektor eigen lagi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan hambatan diagonalisasi dari indeks.
- **Poin bahasan:** D nilai eigen all zero; keserupaan; zero.
- **Definisi & notasi:** N dapat didiagonalkan dan nilpoten ⇒ D=0 ⇒ N=0.
- **Rumus & prosedur:** gunakan teorema eigenbasis → semua diagonal nol → tarik keserupaan.
- **Contoh & latihan:** J₂(0) nonnol sehingga tidak dapat didiagonalkan.
- **Batas & asumsi:** Arah balik operator nol selalu dapat didiagonalkan.
- **Keterkaitan:** Memotivasi chains nontrivial Bab 13.

</details>

</details>

<details>
<summary><strong>Bab 11: Vektor eigen tergeneralisasi dan stabilisasi kernel</strong></summary>

**Catatan:** Mengisi arah yang hilang dengan kernel pangkat operator bergeser pada ruang hingga.

<details>
<summary><strong>A. Vektor eigen tergeneralisasi dan ruang eigen biasa</strong></summary>

**Catatan:** Satu vektor dapat memerlukan beberapa langkah sebelum dimatikan shift.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan relasi pangkat dari relasi pertama.
- **Poin bahasan:** K=A−λI; K^kv=0; v≠0.
- **Definisi & notasi:** tergeneralisasi vektor eigen nonnol jika K^kv=0 untuk suatu k≥1.
- **Rumus & prosedur:** uji pangkat terendah → lihat apakah k=1 → klasifikasi.
- **Contoh & latihan:** J₂(2)e₂ bukan 2e₂, tetapi (J₂(2)−2I)²e₂=0.
- **Batas & asumsi:** Ruang tergeneralisasi juga memuat nol, walau istilah vector eigen tergeneralisasi dipakai nonnol.
- **Keterkaitan:** Rantai vektor tersebut dibangun Bab 13A.

</details>

<details>
<summary><strong>B. Kesamaan dua kernel berurutan memaksa stabil</strong></summary>

**Catatan:** Tidak cukup menyebut dimensi berhenti naik tanpa menjelaskan mengapa tidak naik lagi belakangan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ker K^r=ker K^(r+1) memberi semua kernel selanjutnya sama.
- **Poin bahasan:** preimage; induction; rank.
- **Definisi & notasi:** jika K^(r+2)v=0 maka Kv∈ker K^(r+1)=ker K^r.
- **Rumus & prosedur:** tarik satu langkah → v∈ker K^(r+1) → induksi.
- **Contoh & latihan:** pada J₃(0), ker N³=ker N⁴=V.
- **Batas & asumsi:** Pernyataan juga untuk r=0 dengan ker I={0}.
- **Keterkaitan:** Menjadi dasar definisi stabil Bab 11C.

</details>

<details>
<summary><strong>C. Batas stabilisasi oleh dimensi</strong></summary>

**Catatan:** Batas n adalah jaminan, bukan selalu pangkat terkecil yang perlu dihitung.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan G_λ tanpa mencari semua pangkat tak hingga.
- **Poin bahasan:** n; dimension chain; union kernels.
- **Definisi & notasi:** G_λ=ker(A−λI)^n pada dim V=n.
- **Rumus & prosedur:** bila inklusi ketat dimensi naik → paling banyak n kenaikan → gunakan Bab 11B.
- **Contoh & latihan:** J₃(2) mempunyai G₂=ℝ³.
- **Batas & asumsi:** G_λ mungkin {0} jika λ bukan nilai eigen.
- **Keterkaitan:** Digunakan dalam dekomposisi primary Bab 12A.

</details>

<details>
<summary><strong>D. Tergeneralisasi space invariant dan restriksi nilpoten</strong></summary>

**Catatan:** Operator dapat memiliki beberapa λ yang memerlukan ruang restriksi berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan A|G_λ=λI+N dengan N nilpoten.
- **Poin bahasan:** commuting; stable kernel; restriction.
- **Definisi & notasi:** N=(A−λI)|G_λ dan N^n=0.
- **Rumus & prosedur:** pakai komutasi → buktikan invariant → batasi shift → periksa pangkat.
- **Contoh & latihan:** pada J₂(2), G₂=ℝ² dan N=[0,1;0,0].
- **Batas & asumsi:** Ini struktur pada tergeneralisasi space, bukan seluruh V untuk tiap λ.
- **Keterkaitan:** Memecah persoalan Jordan ke nilpoten Bab 12–14.

</details>

<details>
<summary><strong>E. Memastikan tergeneralisasi vectors bukan campuran nilai</strong></summary>

**Catatan:** Klaim basis terdiri dari jenis vektor tertentu tidak berarti semua vektor memiliki jenis itu.

**Brief:**
- **Tujuan:** Pembaca mampu menguji suatu vektor yang memuat komponen eigen berbeda.
- **Poin bahasan:** decomposition; shift; persistence.
- **Definisi & notasi:** v=e₁+e₂ untuk diag(2,3) bukan tergeneralisasi vektor eigen untuk λ=2 atau 3.
- **Rumus & prosedur:** terapkan shift berulang → komponen nilai lain tetap tidak nol → simpulkan.
- **Contoh & latihan:** (A−2I)^k(e₁+e₂)=e₂ untuk k≥1.
- **Batas & asumsi:** Tidak setiap vektor tunggal dalam V merupakan tergeneralisasi vektor eigen bagi satu λ, walau V dapat punya basis darinya.
- **Keterkaitan:** Dipahami melalui jumlah langsung Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 12: Dekomposisi ruang menurut nilai eigen</strong></summary>

**Catatan:** Menggabungkan ruang tergeneralisasi yang invariant tanpa menyamakan hasilnya dengan dekomposisi ruang eigen biasa.

<details>
<summary><strong>A. Teorema dekomposisi ruang eigen tergeneralisasi</strong></summary>

**Catatan:** Ruang tergeneralisasi mengisi bagian yang hilang pada ruang eigen biasa.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan V=⊕G_λ ketika polinomial split.
- **Poin bahasan:** field; finite dimension; primary pieces.
- **Definisi & notasi:** V=⊕ker(A−λ_jI)^n untuk nilai berbeda λ_j.
- **Rumus & prosedur:** tetapkan medan split → gunakan teorema dekomposisi → bedakan E dan G.
- **Contoh & latihan:** diag(J₂(2),3) mempunyai G₂=span(e₁,e₂),G₃=span(e₃).
- **Batas & asumsi:** Medan split (ℂ atau medan yang memuat semua nilai eigen); tidak mengasumsikan dapat didiagonalkan. Teorema dekomposisi dinyatakan mengikuti sumber bentuk Jordan pada Bab 17A (MIT OpenCourseWare 18.06); bukti umum tidak digandakan di sini.
- **Keterkaitan:** Menggunakan invariant Bab 11D dan menyiapkan Jordan Bab 14.

</details>

<details>
<summary><strong>B. Mengapa jumlah tergeneralisasi bersifat langsung</strong></summary>

**Catatan:** Irisan sepasang nol saja belum membuktikan jumlah langsung banyak bagian; gunakan faktor produk untuk setiap pemisahan.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan independensi bagian memakai polinomial relatif prima.
- **Poin bahasan:** relatif prima; Bézout; pemusnahan oleh polinomial.
- **Definisi & notasi:** G_j=ker(A−λ_jI)ⁿ untuk nilai eigen berbeda λ_j; polinomial (t−λ_j)ⁿ dan (t−λ_k)ⁿ (j≠k) relatif prima.
- **Rumus & prosedur:** tulis Σv_j=0 dengan v_j∈G_j → tetapkan q_j(t)=∏_{k≠j}(t−λ_k)ⁿ → terapkan q_j(A): semua v_k (k≠j) lenyap → karena q_j relatif prima terhadap (t−λ_j)ⁿ, Bézout membuat q_j(A) invertibel pada G_j → v_j=0 → ulangi untuk setiap j.
- **Contoh & latihan:** untuk A=diag(2,3,4): G₂,G₃,G₄ masing-masing sumbu koordinat; bila v₂+v₃+v₄=0, menerapkan q₂(A)=(A−3I)(A−4I) menyisakan v₂ dan memaksanya nol; begitu pula komponen lain. Latihan: jalankan argumen yang sama untuk A=diag(1,1,5) dengan dua nilai eigen berbeda.
- **Batas & asumsi:** Identitas Bezout polinomial dipakai elementer; tidak membangun teori ideal.
- **Keterkaitan:** Menghindari jebakan tiga subruang Buku 09.

</details>

<details>
<summary><strong>C. Dimensi G_λ sama dengan multiplisitas aljabar</strong></summary>

**Catatan:** Kesamaan dimensi ini berlaku pada tergeneralisasi space, bukan otomatis ruang eigen biasa.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung ukuran bagian tanpa menghitung chains dahulu.
- **Poin bahasan:** block characteristic; nilpotent shift; dimension.
- **Definisi & notasi:** dim G_λ=m_alg(λ) pada split decomposition.
- **Rumus & prosedur:** gunakan blok invariant → tiap restriksi λI+N memiliki hanya nilai eigen λ → bandingkan faktor χ.
- **Contoh & latihan:** untuk diag(J₂(2),3), dim G₂=2 meski dim E₂=1.
- **Batas & asumsi:** n hingga; komponen yang tidak nol sesuai nilai eigen.
- **Keterkaitan:** Menjadi jumlah ukuran blok pada Bab 15D.

</details>

<details>
<summary><strong>D. Contoh primary decomposition kecil</strong></summary>

**Catatan:** Pemeriksaan span dan irisan tidak digantikan sekadar jumlah angka dimensi.

**Brief:**
- **Tujuan:** Pembaca mampu menghasilkan basis tiap bagian dan memeriksa seluruh ruang.
- **Poin bahasan:** kernel powers; block; reconstruction.
- **Definisi & notasi:** A=[2,1,0;0,2,0;0,0,3].
- **Rumus & prosedur:** hitung ker(A−2I)³ dan ker(A−3I)³ → gabungkan basis.
- **Contoh & latihan:** G₂ basis e₁,e₂; G₃ basis e₃; setiap (x,y,z) terurai unik.
- **Batas & asumsi:** Pangkat tiga jaminan; dapat memakai pangkat lebih kecil yang sudah stabil.
- **Keterkaitan:** Persiapan sertifikat Jordan Bab 14C.

</details>

<details>
<summary><strong>E. Spektrum tidak split dan batas dekomposisi real</strong></summary>

**Catatan:** Hipotesis split bukan hiasan teknis, melainkan menentukan bagian apa yang tersedia.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan kapan ruang tergeneralisasi real tidak menghabiskan V.
- **Poin bahasan:** missing nonreal values; rotation; scalar extension.
- **Definisi & notasi:** R=[0,−1;1,0] tidak punya G_λ nonnol untuk λ real.
- **Rumus & prosedur:** tunjukkan tak ada akar real → tolak dekomposisi hanya nilai real → pindah ℂ atau gunakan blok real.
- **Contoh & latihan:** di ℂ, R terurai E_i⊕E_−i.
- **Batas & asumsi:** Tidak mengklaim teorema Jordan real dengan diagonal λ real untuk semua matriks real.
- **Keterkaitan:** Menghubungkan Bab 7 dengan bentuk kanonik Bab 14D.

</details>

</details>

<details>
<summary><strong>Bab 13: Rantai Jordan dan pemilihan basis</strong></summary>

**Catatan:** Menyusun relasi vektor yang memberi satu blok dengan konvensi superdiagonal konsisten.

<details>
<summary><strong>A. Definisi rantai dengan kepala eigen</strong></summary>

**Catatan:** Kepala rantai harus nonnol agar panjang rantai tidak semu.

**Brief:**
- **Tujuan:** Pembaca mampu membangun urutan v₁,…,v_s menurut K v_j=v_(j−1).
- **Poin bahasan:** K=A−λI; v₀=0; v₁≠0.
- **Definisi & notasi:** Kv₁=0, Kv_j=v_(j−1) untuk j≥2.
- **Rumus & prosedur:** pilih top vector v_s → turunkan dengan K → urutkan dari bawah ke atas.
- **Contoh & latihan:** J₃(2): v₁=e₁,v₂=e₂,v₃=e₃.
- **Batas & asumsi:** Urutan ini memberi satu pada superdiagonal; sumber juga mengizinkan konvensi balik.
- **Keterkaitan:** Kolom rantai diperiksa pada Bab 13C.

</details>

<details>
<summary><strong>B. Independensi dalam satu rantai</strong></summary>

**Catatan:** Bukti satu rantai tidak otomatis membuktikan seluruh daftar multi-chain basis.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan v₁,…,v_s bebas.
- **Poin bahasan:** highest coefficient; powers; nonzero v₁.
- **Definisi & notasi:** Σa_jv_j=0 → terapkan K^(s−1) untuk a_s=0.
- **Rumus & prosedur:** matikan koefisien terakhir → ulangi turun → semua nol.
- **Contoh & latihan:** e₁,e₂,e₃ pada J₃(2) bebas menurut relasi rantai.
- **Batas & asumsi:** Menggabungkan beberapa rantai tetap membutuhkan pemeriksaan independensi antar rantai.
- **Keterkaitan:** Pemilihan beberapa chain dibatasi Bab 13E.

</details>

<details>
<summary><strong>C. Matriks restriksi dalam basis rantai</strong></summary>

**Catatan:** Relasi kolom adalah sertifikat langsung bentuk blok yang dicetak.

**Brief:**
- **Tujuan:** Pembaca mampu membaca kolom menjadi blok J_s(λ).
- **Poin bahasan:** Av₁=λv₁; Av_j=v_(j−1)+λv_j.
- **Definisi & notasi:** J_s(λ) memiliki λ diagonal dan 1 tepat di atasnya.
- **Rumus & prosedur:** tulis tiap citra → baca koordinat → susun kolom.
- **Contoh & latihan:** J₃(2)=[2,1,0;0,2,1;0,0,2].
- **Batas & asumsi:** Konvensi ditetapkan sekali; jangan mengubah urutan diam-diam.
- **Keterkaitan:** Dipakai dalam AP=PJ Bab 14C.

</details>

<details>
<summary><strong>D. Mencari satu top vector melalui preimage</strong></summary>

**Catatan:** Menguji konsistensi preimage menentukan batas chain, bukan hanya angka multiplisitas.

**Brief:**
- **Tujuan:** Pembaca mampu membangun chain dengan persamaan linear yang konsisten.
- **Poin bahasan:** K v₂=v₁; v₁ in image; extension possible.
- **Definisi & notasi:** K=(A−λI)|G_λ; rantai Kv₁=0, Kvⱼ=vⱼ₋₁ dengan v₁≠0 dapat diperpanjang iff vₛ∈im K.
- **Rumus & prosedur:** selesaikan Kw=vₛ di G_λ → bila konsisten ambil vₛ₊₁=w → cek K^s w=v₁≠0; bila tidak konsisten rantai berhenti.
- **Contoh & latihan:** untuk J₂(2), K e₂=e₁ tetapi tidak ada v₃ dengan K v₃=e₂.
- **Batas & asumsi:** Keanggotaan ker K saja tidak menentukan berhenti; pada J₂(0), e₁∈ker K∩im K dapat diperpanjang menjadi e₂. Tidak semua vektor eigen pilihan memiliki panjang maksimum sama.
- **Keterkaitan:** Memakai sistem Buku 07 dan data nullitas Bab 15.

</details>

<details>
<summary><strong>E. Beberapa rantai yang bersama-sama membangun ruang</strong></summary>

**Catatan:** Dua chains yang berbagi e₁ tidak otomatis menambah dua arah eigen berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu memilih chains tanpa mengambil duplikat arah.
- **Poin bahasan:** top vectors; quotient levels; basis test.
- **Definisi & notasi:** kumpulan chain harus bebas dan panjang total dim G_λ.
- **Rumus & prosedur:** gunakan teorema basis nilpoten → pilih top vectors sesuai tingkat kernel → cek rank P.
- **Contoh & latihan:** diag(J₂(0),0) mempunyai chain (e₁,e₂) dan chain tunggal (e₃).
- **Batas & asumsi:** Keberadaan basis rantai dinyatakan sebagai teorema dari sumber bentuk kanonik Jordan pada Bab 17A (MIT OpenCourseWare 18.06); konstruksi lokal ukuran kecil disertai cek rank, bukan klaim bukti umum digandakan di sini.
- **Keterkaitan:** Menjadi basis kanonik Bab 14A.

</details>

</details>

<details>
<summary><strong>Bab 14: Bentuk kanonik Jordan dan sertifikat keserupaan</strong></summary>

**Catatan:** Menyatukan dekomposisi primary dan basis nilpoten menjadi bentuk kanonik dengan syarat medan yang benar.

<details>
<summary><strong>A. Teorema keberadaan Jordan pada polinomial split</strong></summary>

**Catatan:** Keberadaan kanonik tidak berarti algoritme numerik Jordan stabil atau dibahas.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan A similar ke jumlah langsung blok Jordan.
- **Poin bahasan:** finite; split; block diagonal.
- **Definisi & notasi:** χ split ⇒ ada P invertibel sehingga A=PJP⁻¹.
- **Rumus & prosedur:** dekomposisi ke G_λ → basis chain tiap bagian → gabungkan.
- **Contoh & latihan:** setiap matriks kompleks persegi mempunyai Jordan form.
- **Batas & asumsi:** Di medan tidak split, pernyataan ini tidak berlaku dalam bentuk blok λ skalar di medan itu.
- **Keterkaitan:** Menggabungkan Bab 12 dan Bab 13.

</details>

<details>
<summary><strong>B. Dari basis chain ke matriks gabungan</strong></summary>

**Catatan:** Daftar blok boleh diurutkan ulang asalkan P ikut diurutkan sama.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan urutan kolom dan blok dari semua rantai.
- **Poin bahasan:** chain grouping; λ labels; diagonal blocks.
- **Definisi & notasi:** P=[chains λ₁; chains λ₂;…] dengan J blok sesuai urutan.
- **Rumus & prosedur:** tulis chain satu per satu → tempatkan blok → cek tak ada silang antar bagian.
- **Contoh & latihan:** diag(J₂(2),3) memiliki blok ukuran 2 untuk λ=2 dan ukuran 1 untuk λ=3.
- **Batas & asumsi:** Notasi penggabungan kolom, bukan penjumlahan vektor.
- **Keterkaitan:** Mengantar pemeriksaan AP=PJ Bab 14C.

</details>

<details>
<summary><strong>C. Sertifikat AP=PJ dan rank penuh</strong></summary>

**Catatan:** Verifikasi rank adalah bagian bukti, bukan pelengkap kosmetik setelah bentuk ditemukan.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi hasil Jordan tanpa percaya pada tebakan bentuk.
- **Poin bahasan:** columns; chain relations; invertibility.
- **Definisi & notasi:** AP=PJ dan rank P=n ⇒ A=PJP⁻¹.
- **Rumus & prosedur:** cocokkan tiap kolom → uji rank P → hanya lalu simpulkan keserupaan.
- **Contoh & latihan:** A=J₃(2), P=I₃ memberi sertifikat langsung.
- **Batas & asumsi:** Persamaan AP=PJ dengan P singular tidak cukup membuktikan similar.
- **Keterkaitan:** Uji integratif dengan P bukan identitas pada Bab 23C.

</details>

<details>
<summary><strong>D. Bentuk real saat pasangan kompleks hadir</strong></summary>

**Catatan:** Bentuk kanonik yang dipilih harus menyebut medan, bukan hanya simbol matriksnya.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi pemakaian Jordan dan menyatakan opsi blok real.
- **Poin bahasan:** complexification; conjugate pairing; 2×2 blocks.
- **Definisi & notasi:** nilai eigen nonreal memerlukan ℂ untuk blok Jordan skalar standar.
- **Rumus & prosedur:** pilih tujuan medan → di ℝ pertahankan blok real yang sesuai → jangan cetak diagonal kompleks sebagai basis real.
- **Contoh & latihan:** R=[0,−1;1,0] sudah blok real; diagonalisasi diag(i,−i) hanya di ℂ.
- **Batas & asumsi:** Tidak membangun teori bentuk rasional penuh atau invariant factors.
- **Keterkaitan:** Memakai blok dari Bab 7D dan batas Buku 10.

</details>

<details>
<summary><strong>E. Keunikan blok bukan keunikan P</strong></summary>

**Catatan:** Mengubah urutan blok sah berbeda dari mengubah panjang blok.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan invariant Jordan sampai permutasi blok.
- **Poin bahasan:** block sizes; ordering; alternative bases.
- **Definisi & notasi:** ukuran blok tiap λ ditentukan oleh urutan nullitas.
- **Rumus & prosedur:** hitung data d_k → baca banyak blok → bandingkan dua klaim J.
- **Contoh & latihan:** J₂(2)⊕[3] dan [3]⊕J₂(2) mewakili tipe sama.
- **Batas & asumsi:** Bukti formula nullitas berikut Bab 15; P umumnya tidak tunggal.
- **Keterkaitan:** Menyiapkan klasifikasi Bab 15E.

</details>

<details>
<summary><strong>F. Kasus scalar matrix dan ukuran satu</strong></summary>

**Catatan:** Perbandingan dengan J₃(2) menegaskan bahwa entri superdiagonal membawa informasi nyata.

**Brief:**
- **Tujuan:** Pembaca mampu menangani Jordan yang sudah diagonal tanpa rantai tambahan.
- **Poin bahasan:** λI; n blocks; minimal length.
- **Definisi & notasi:** λI_n mempunyai n blok J₁(λ).
- **Rumus & prosedur:** hitung ker(A−λI)=V → pilih basis sembarang → baca semua blok ukuran satu.
- **Contoh & latihan:** 2I₃ mempunyai tiga blok ukuran 1, bukan satu blok ukuran 3.
- **Batas & asumsi:** Nilai eigen yang sama pada seluruh diagonal tidak menentukan blok panjang.
- **Keterkaitan:** Memakai Bab 3C dan menyiapkan d₁ Bab 15.

</details>

</details>

<details>
<summary><strong>Bab 15: Membaca ukuran blok dari kernel pangkat</strong></summary>

**Catatan:** Menurunkan invariant yang lebih halus dari spektrum dengan perhitungan nullitas eksak.

<details>
<summary><strong>A. Kontribusi satu blok pada nullitas</strong></summary>

**Catatan:** Rumus lokal sederhana ini menjadi dasar pembacaan banyak blok.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ker(J_s(λ)−λI)^k berdimensi min(k,s).
- **Poin bahasan:** shift; basis standard; chain.
- **Definisi & notasi:** d_k=min(k,s) untuk satu blok λ.
- **Rumus & prosedur:** terapkan shift ke e_j → tentukan yang mati → hitung.
- **Contoh & latihan:** s=4 memberi d₁,d₂,d₃,d₄ sebesar 1,2,3,4.
- **Batas & asumsi:** k≥0; blok dengan nilai lain memberi kernel nol untuk shift λ.
- **Keterkaitan:** Memakai aksi chain Bab 13A–C.

</details>

<details>
<summary><strong>B. Kenaikan nullitas menghitung blok panjang minimal</strong></summary>

**Catatan:** Formula disusun lokal dari Jordan, bukan diklaim kutipan eksplisit sumber.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan d_k−d_(k−1).
- **Poin bahasan:** additivity; min; block count.
- **Definisi & notasi:** b_≥k=d_k−d_(k−1).
- **Rumus & prosedur:** jumlahkan kontribusi tiap blok → selisih tiap min → hitung indikator panjang.
- **Contoh & latihan:** blok 4 dan 2 memberi kenaikan 2,2,1,1,0.
- **Batas & asumsi:** d_k untuk A−λI pada seluruh V; bagian nilai lain tidak menambah nullitas.
- **Keterkaitan:** Digunakan membalik data pada Bab 15C.

</details>

<details>
<summary><strong>C. Merekonstruksi multiset ukuran blok</strong></summary>

**Catatan:** Data nullitas yang melanggar bentuk ini bukan tipe Jordan sah.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan banyak blok tepat panjang k.
- **Poin bahasan:** second differences; nonnegative; partition.
- **Definisi & notasi:** b_=k=2d_k−d_(k−1)−d_(k+1).
- **Rumus & prosedur:** ambil kenaikan → selisihkan lagi → susun blok → cek jumlah ukuran.
- **Contoh & latihan:** d=(0,2,4,5,6,6) memberi satu blok 2 dan satu blok 4.
- **Batas & asumsi:** Semua hitungan bilangan bulat nonnegatif; kenaikan harus tak membesar.
- **Keterkaitan:** Memberi uji penolakan data pada Bab 23D.

</details>

<details>
<summary><strong>D. Dua multiplisitas dan blok terbesar</strong></summary>

**Catatan:** Tiga ukuran menjawab pertanyaan yang berbeda meski semuanya disebut multiplisitas atau orde.

**Brief:**
- **Tujuan:** Pembaca mampu membaca m_geo, m_alg serta eksponen polinomial minimal.
- **Poin bahasan:** d₁; stable d; largest block.
- **Definisi & notasi:** m_geo=banyak blok; m_alg=jumlah ukuran; blok terbesar=saat d_k stabil.
- **Rumus & prosedur:** identifikasi d₁ → batas stabil → hitung panjang maksimum.
- **Contoh & latihan:** blok 4 dan 2 pada λ memberi m_geo=2,m_alg=6,ukuran terbesar 4.
- **Batas & asumsi:** Hubungan ke polinomial minimal dibuktikan setelah definisinya pada Bab 17.
- **Keterkaitan:** Menghubungkan Bab 4, Bab 12C dan Bab 17D.

</details>

<details>
<summary><strong>E. Klasifikasi keserupaan menggunakan data semua nilai</strong></summary>

**Catatan:** Kesamaan karakteristik diperhalus sampai ukuran blok, bukan daftar satu angka tambahan sembarang.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan apakah dua Jordan forms merepresentasikan kelas sama.
- **Poin bahasan:** nilai eigen; nullity sequences; block multiset.
- **Definisi & notasi:** sama tipe Jordan iff multiset blok untuk setiap λ sama.
- **Rumus & prosedur:** bandingkan spektrum → bandingkan setiap d_k sampai stabil → simpulkan menurut teorema Jordan.
- **Contoh & latihan:** J₃(2)⊕[2] dan J₂(2)⊕J₂(2) berbeda karena d₂=3 versus 4.
- **Batas & asumsi:** χ harus split pada medan; ukuran total sama tidak cukup.
- **Keterkaitan:** Menutup invariant yang belum cukup pada Bab 5D.

</details>

</details>

<details>
<summary><strong>Bab 16: Cayley–Hamilton melalui struktur Jordan</strong></summary>

**Catatan:** Membuktikan identitas polinomial operator tanpa substitusi tidak sah ke dalam determinan.

<details>
<summary><strong>A. Evaluasi polinomial pada matriks</strong></summary>

**Catatan:** Konstanta polinomial tidak ditambahkan ke setiap entri matriks.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan p(A) dengan koefisien skalar dan identitas.
- **Poin bahasan:** powers; I; constant term.
- **Definisi & notasi:** p(A)=Σa_kA^k, konstanta a₀ berarti a₀I.
- **Rumus & prosedur:** hitung pangkat → bobot → jumlahkan matriks ukuran sama.
- **Contoh & latihan:** p(t)=t²−5t+6 memberi p(A)=A²−5A+6I.
- **Batas & asumsi:** A persegi; bukan menerapkan p pada tiap entri.
- **Keterkaitan:** Menyiapkan pernyataan χ_A(A)=0 Bab 16B.

</details>

<details>
<summary><strong>B. Bukti Cayley–Hamilton dari blok</strong></summary>

**Catatan:** Urutan teorema mencegah bukti yang diam-diam melingkar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan karakteristik memusnahkan operator.
- **Poin bahasan:** Jordan block; nilpotent; characteristic multiplisitas.
- **Definisi & notasi:** tiap J_s(λ) memenuhi (J_s−λI)^s=0, faktor ini membagi χ_A.
- **Rumus & prosedur:** pindah ke Jordan di ℂ → evaluasi pada tiap blok → kembali lewat keserupaan.
- **Contoh & latihan:** J₂(2) memenuhi (A−2I)²=0.
- **Batas & asumsi:** Untuk A real boleh membuktikan di ℂ lalu identitas real sama; tidak memakai CH dalam pembuktian Jordan sebelumnya.
- **Keterkaitan:** Menggunakan Bab 14 dan pangkat nilpoten Bab 10.

</details>

<details>
<summary><strong>C. Pemeriksaan CH pada matriks kecil</strong></summary>

**Catatan:** Penghitungan entri luar diagonal ikut penting meskipun akar diagonal benar.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung identitas lengkap bukan hanya nilai akar.
- **Poin bahasan:** characteristic; powers; zero matrix.
- **Definisi & notasi:** A=[2,1;0,3], χ=t²−5t+6.
- **Rumus & prosedur:** hitung A² → kurangkan 5A → tambah 6I → cek nol tiap entri.
- **Contoh & latihan:** A²=[4,5;0,9], hasil CH nol 2×2.
- **Batas & asumsi:** Contoh memeriksa teorema, bukan membuktikan untuk semua ukuran.
- **Keterkaitan:** Memakai contoh Bab 8A dan evaluasi Bab 16A.

</details>

<details>
<summary><strong>D. Mengurangi pangkat tinggi</strong></summary>

**Catatan:** Hasil reduksi dapat dihitung tanpa membangun eigenbasis ulang.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan sisa pembagian oleh χ untuk menyederhanakan A^k.
- **Poin bahasan:** remainder; recurrence; polynomial division.
- **Definisi & notasi:** χ(A)=0 ⇒ p(A)=r(A) jika p=qχ+r.
- **Rumus & prosedur:** bagi polinomial → evaluasi sisa → bandingkan pangkat langsung ukuran kecil.
- **Contoh & latihan:** A³=19A−30I untuk χ=t²−5t+6.
- **Batas & asumsi:** χ monik; sisa berderajat kurang n; bukan polinomial minimal selalu sama χ.
- **Keterkaitan:** Reduksi lebih tajam memakai m_A Bab 17E.

</details>

<details>
<summary><strong>E. Menolak bukti substitusi determinan yang keliru</strong></summary>

**Catatan:** Audit bukti harus memeriksa tipe hasil, bukan hanya akhir simbol nol.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan celah det(AI−A)=0 sebagai bukti CH.
- **Poin bahasan:** variable scalar; matrix coefficients; evaluation.
- **Definisi & notasi:** χ(t)=det(tI−A) adalah identitas skalar dalam t.
- **Rumus & prosedur:** bedakan substitusi polinomial sah dari mengganti t dengan matriks di setiap posisi determinan → berikan rute blok yang benar.
- **Contoh & latihan:** χ_A(A)=A²−5A+6I adalah matriks, sedangkan det 0 adalah skalar.
- **Batas & asumsi:** Tidak menganggap persamaan dua jenis objek membuktikan identitas.
- **Keterkaitan:** Merujuk bukti sah Bab 16B.

</details>

</details>

<details>
<summary><strong>Bab 17: Polinomial minimal dan kriteria diagonalisasi</strong></summary>

**Catatan:** Mengambil pemusnah monik terkecil serta membaca eksponennya melalui blok, tanpa membangun teori aljabar abstrak penuh.

<details>
<summary><strong>A. Keberadaan dan definisi polinomial minimal</strong></summary>

**Catatan:** Pilihan monik menghapus ketidakunikan faktor skalar.

**Brief:**
- **Tujuan:** Pembaca mampu memilih pemusnah monik berderajat minimum.
- **Poin bahasan:** nonzero polynomial; monic; minimality.
- **Definisi & notasi:** m_A(A)=0 dengan m_A monik degree minimum.
- **Rumus & prosedur:** gunakan CH untuk existence → pilih degree minimum → normalkan coefficient leading.
- **Contoh & latihan:** A=2I₃ mempunyai m_A=t−2.
- **Batas & asumsi:** Pemusnah nonnol tidak berarti hasil evaluasinya nonnol; justru nol.
- **Keterkaitan:** Menghubungkan pemusnah operator dan teorema Cayley–Hamilton Bab 16. Sumber: MIT OpenCourseWare 18.06 Linear Algebra (Gilbert Strang), materi polinomial minimal dan Cayley–Hamilton, https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010 — penanda lama "S35" tidak dipakai lagi.

</details>

<details>
<summary><strong>B. Divisibilitas dan keunikan polinomial minimal</strong></summary>

**Catatan:** Klaim minimal berarti derajat, bukan nilai koefisien paling kecil.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan m_A membagi setiap p dengan p(A)=0.
- **Poin bahasan:** division algorithm; remainder; contradiction.
- **Definisi & notasi:** p=qm_A+r dengan deg r&lt;deg m_A.
- **Rumus & prosedur:** evaluasi → r(A)=0 → minimalitas memaksa r=0; dua polinomial minimal saling membagi.
- **Contoh & latihan:** m_(2I)=t−2 membagi χ=(t−2)³.
- **Batas & asumsi:** Pembagian polinomial atas medan; argumen lokal disusun dari definisi.
- **Keterkaitan:** Dipakai untuk batas degree Bab 17C.

</details>

<details>
<summary><strong>C. Polinomial minimal versus karakteristik</strong></summary>

**Catatan:** Polinomial minimal membedakan scalar matrix dari satu blok panjang yang karakteristiknya sama.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan dua invariant yang berbeda.
- **Poin bahasan:** divisor; roots; degree ≤n.
- **Definisi & notasi:** m_A|χ_A, dan akar m_A sama dengan nilai eigen pada medan split.
- **Rumus & prosedur:** arah pertama: untuk pasangan eigen p(A)v=p(λ)v memberi setiap nilai eigen adalah akar m_A → arah sebaliknya: m_A membagi χ_A, jadi bila m_A(μ)=0 maka χ_A(μ)=0, sehingga det(μI−A)=0 dan μ adalah nilai eigen → tegaskan akar dibicarakan pada medan yang memuatnya.
- **Contoh & latihan:** 2I₂ mempunyai χ=(t−2)²,m=t−2; J₂(2) mempunyai keduanya (t−2)².
- **Batas & asumsi:** Kesamaan akar tidak menyamakan eksponen.
- **Keterkaitan:** Menguatkan contoh invariant Bab 5D.

</details>

<details>
<summary><strong>D. Eksponen minimal dari blok terbesar</strong></summary>

**Catatan:** Menjumlah ukuran blok memberi χ, mengambil maksimum memberi m; kedua operasi tidak tertukar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan m_A=Π(t−λ)^(s_max(λ)).
- **Poin bahasan:** least common multiple; nilpotent order; blocks.
- **Definisi & notasi:** satu blok J_s(λ) memerlukan faktor (t−λ)^s.
- **Rumus & prosedur:** faktorkan p di λ → faktor sisanya invertibel pada blok → pangkat nilpoten memaksa orde≥s → ambil maksimum.
- **Contoh & latihan:** blok 4 dan 2 untuk λ=2 memberi m=(t−2)^4.
- **Batas & asumsi:** χ split; faktor sisanya invertibel karena konstanta pada shift nonnol.
- **Keterkaitan:** Memakai data Bab 15D.

</details>

<details>
<summary><strong>E. Dapat didiagonalkan iff minimal split tanpa pengulangan</strong></summary>

**Catatan:** Dua kata split dan tanpa pengulangan sama-sama menentukan kriteria.

**Brief:**
- **Tujuan:** Pembaca mampu menguji eigenbasis dari faktor minimal.
- **Poin bahasan:** squarefree; split; block size one.
- **Definisi & notasi:** m_A=Π(t−λ_j) dengan λ_j berbeda iff semua blok berukuran 1.
- **Rumus & prosedur:** gunakan rumus blok → buktikan dua arah → bandingkan real/complex example.
- **Contoh & latihan:** R=[0,−1;1,0] punya m=t²+1 squarefree tetapi tidak split di ℝ.
- **Batas & asumsi:** Squarefree saja tidak cukup di medan yang tidak memuat akar.
- **Keterkaitan:** Menutup syarat medan Bab 7 dan kriteria Bab 6C.

</details>

</details>

<details>
<summary><strong>Bab 18: Fungsi polinomial dan pangkat pada blok</strong></summary>

**Catatan:** Menggunakan bentuk kanonik untuk hitungan eksak tanpa masuk kalkulus matriks atau produksi numerik.

<details>
<summary><strong>A. Evaluasi polinomial memelihara keserupaan</strong></summary>

**Catatan:** Rumus ini memindahkan perhitungan tanpa mengubah p menjadi operasi per entri.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan p(PJP⁻¹)=Pp(J)P⁻¹.
- **Poin bahasan:** powers; scalar coefficients; constant I.
- **Definisi & notasi:** A=PJP⁻¹ ⇒ p(A)=Pp(J)P⁻¹.
- **Rumus & prosedur:** buktikan tiap pangkat → jumlahkan → cocokkan constant term.
- **Contoh & latihan:** p(t)=t² memberi p(A)=PJ²P⁻¹.
- **Batas & asumsi:** Hanya polinomial; seri tak hingga memerlukan konvergensi tambahan di luar inti.
- **Keterkaitan:** Memakai Bab 16A dan bukti pangkat Bab 8A.

</details>

<details>
<summary><strong>B. Pemetaan spektral untuk polinomial</strong></summary>

**Catatan:** Pemetaan nilai tidak menjamin multiplisitas atau ukuran blok tetap pada nilai yang bertabrakan.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan spektrum p(A) dengan multiplisitas.
- **Poin bahasan:** segitiga atas; diagonal; akar-akar terpetakan.
- **Definisi & notasi:** himpunan nilai eigen p(A) adalah {p(λ): λ nilai eigen A} di ℂ (ditulis spec p(A)).
- **Rumus & prosedur:** pindah Jordan → p(J) segitiga dengan diagonal p(λ) → baca χ.
- **Contoh & latihan:** A eigen 2,3; p=t²−5t memberi p(2)=p(3)=−6.
- **Batas & asumsi:** Nilai berbeda dapat bergabung; vektor eigen lama tetap tetapi bentuk blok baru bisa berubah.
- **Keterkaitan:** Menggunakan dasar karakteristik Bab 2D dan argumen lokal melalui Jordan di atas. Sumber teorema pemetaan spektral: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), pembahasan fungsi polinomial dari matriks.

</details>

<details>
<summary><strong>C. Interpolasi polinomial pada matriks dapat didiagonalkan</strong></summary>

**Catatan:** Pada Jordan nontrivial, informasi koefisien dekat λ juga berpengaruh.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung p(A) dari nilai p di titik eigen berbeda.
- **Poin bahasan:** projectors; Lagrange; remainder.
- **Definisi & notasi:** p(A)=Σp(λ_j)Π(k≠j)(A−λ_kI)/(λ_j−λ_k).
- **Rumus & prosedur:** cocokkan nilai pada tiap vektor eigen → gunakan basis → simpulkan identitas.
- **Contoh & latihan:** A eigen 2,3 memberi P₂=3I−A, P₃=A−2I.
- **Batas & asumsi:** A dapat didiagonalkan; nilai eigen distinct sebagai daftar nilai; bukan klaim interpolasi nilai cukup untuk blok panjang.
- **Keterkaitan:** Dibandingkan formula blok Bab 18D.

</details>

<details>
<summary><strong>D. Pangkat blok Jordan dengan binomial hingga</strong></summary>

**Catatan:** Faktor polinomial k menjelaskan pertumbuhan yang luput dari nilai eigen saja.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung (λI+N)^k dengan N nilpoten.
- **Poin bahasan:** commuting; binomial coefficients; truncation.
- **Definisi & notasi:** J_s(λ)^k=Σ(j=0..min(k,s−1)) C(k,j)λ^(k−j)N^j untuk k≥0.
- **Rumus & prosedur:** gunakan komutasi λI,N → buang N^j=0 → cek pangkat rendah.
- **Contoh & latihan:** J₂(1)^k=[1,k;0,1].
- **Batas & asumsi:** λ=0 ditangani sebagai N^k secara langsung untuk menghindari notasi 0^0.
- **Keterkaitan:** Menutup contoh dinamika Bab 8E.

</details>

<details>
<summary><strong>E. Reduksi polinomial melalui minimal dan saksi kegagalan</strong></summary>

**Catatan:** Menyamakan semua nilai eigen nol dengan matriks nol mengabaikan nilpoten.

**Brief:**
- **Tujuan:** Pembaca mampu memilih data yang cukup pada blok nontrivial.
- **Poin bahasan:** p(λ); repeated root; nilpotent term.
- **Definisi & notasi:** p(t)=t−2 bernilai nol pada nilai eigen J₂(2) tetapi p(A)=N≠0.
- **Rumus & prosedur:** hitung p(A) → bandingkan nilai scalar → gunakan m_A untuk tes pemusnah.
- **Contoh & latihan:** (t−2)² baru memusnahkan J₂(2).
- **Batas & asumsi:** Spektrum p(A)={0} tidak berarti p(A)=0.
- **Keterkaitan:** Menghubungkan Bab 10D, Bab 17D dan spectral mapping Bab 18B.

</details>

</details>

<details>
<summary><strong>Bab 19: Hasil kali dalam kompleks dan adjoint</strong></summary>

**Catatan:** Menambahkan konjugasi yang diperlukan spektral Hermitian dengan merujuk bekal real Buku 09.

<details>
<summary><strong>A. Konvensi inner product kompleks</strong></summary>

**Catatan:** Memasukkan konjugasi adalah perubahan struktural, bukan hanya mengganti R dengan C pada rumus real.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan linearitas satu sisi dari dua sisi.
- **Poin bahasan:** conjugate symmetry; positivity; first-slot linear.
- **Definisi & notasi:** ⟨u,v⟩=Σu_j conj(v_j), linear pada u dan konjugat-linear pada v.
- **Rumus & prosedur:** periksa aksi i pada tiap slot → cek norm kuadrat.
- **Contoh & latihan:** ⟨(1,i),(1,i)⟩=2.
- **Batas & asumsi:** Bukan bentuk bilinear kompleks; konvensi slot harus konsisten sepanjang buku.
- **Keterkaitan:** Bekal real Buku 09 dan konjugasi Buku 10.

</details>

<details>
<summary><strong>B. Norma dan ortonormalitas kompleks</strong></summary>

**Catatan:** Dot tanpa konjugasi akan salah memberi panjang nol pada vektor nonnol (1,i).

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi panjang serta sudut melalui conjugate inner product.
- **Poin bahasan:** norm; ortogonal; unit.
- **Definisi & notasi:** ‖v‖²=Σ|v_j|², orthonormal iff ⟨q_i,q_j⟩=δ_ij.
- **Rumus & prosedur:** hitung hasil kali dalam → normalisasi nonnol → cek pasangan.
- **Contoh & latihan:** (1,i)/√2 dan (1,−i)/√2 ortonormal.
- **Batas & asumsi:** √2 boleh disimpan simbolik; tidak membagi norma nol.
- **Keterkaitan:** Menjadi kolom matriks uniter Bab 19D.

</details>

<details>
<summary><strong>C. Adjoint dan conjugate transpose</strong></summary>

**Catatan:** Transpose aljabar dual Buku 09 berbeda dari adjoint Hermitian ini.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan A* agar perpindahan operator antar slot sah.
- **Poin bahasan:** ⟨Au,v⟩=⟨u,A*v⟩; matrix entries.
- **Definisi & notasi:** A*=conj(A)ᵀ untuk inner product standar.
- **Rumus & prosedur:** cocokkan jumlah per entri → buktikan identitas → cek ukuran.
- **Contoh & latihan:** A=[1,i;0,2] memberi A*=[1,0;−i,2].
- **Batas & asumsi:** Inner product berbobot memerlukan rumus lain; yang dibahas standar koordinat ortonormal.
- **Keterkaitan:** Dipakai mendefinisikan Hermitian Bab 21A.

</details>

<details>
<summary><strong>D. Matriks uniter dan inverse</strong></summary>

**Catatan:** Syarat persegi perlu sebelum menyebut inverse dua sisi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan U*U=I memberi inverse U* untuk matriks persegi.
- **Poin bahasan:** orthonormal columns; square; two sides.
- **Definisi & notasi:** U*U=I iff kolom U ortonormal, maka U⁻¹=U*.
- **Rumus & prosedur:** baca entri Gram → gunakan invertibilitas persegi → simpulkan.
- **Contoh & latihan:** diag(i,1) uniter dengan inverse diag(−i,1).
- **Batas & asumsi:** Untuk matriks persegi panjang, U*U=I tidak menjamin UU*=I.
- **Keterkaitan:** Diagonalisasi Hermitian memakai U pada Bab 21C.

</details>

<details>
<summary><strong>E. Real ortogonal sebagai kasus khusus</strong></summary>

**Catatan:** Basis ortogonal belum tentu ortonormal sebelum skala kolom diperbaiki.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan QᵀQ=I dan preservasi inner product.
- **Poin bahasan:** real entries; transpose; norm.
- **Definisi & notasi:** Q real uniter iff Q ortogonal.
- **Rumus & prosedur:** hilangkan konjugasi untuk entri real → buktikan preservasi ⟨Qu,Qv⟩.
- **Contoh & latihan:** Q=(1/√2)[1,1;1,−1] mempunyai QᵀQ=I.
- **Batas & asumsi:** Bukan setiap inverse matriks sama dengan transpose; perlu ortonormal.
- **Keterkaitan:** Menjadi alat diagonalisasi simetris Bab 20C.

</details>

<details>
<summary><strong>F. Gram–Schmidt kompleks dengan konvensi slot</strong></summary>

**Catatan:** Rumus real dari Buku 09 membutuhkan perhatian tambahan pada urutan dua masukan.

**Brief:**
- **Tujuan:** Pembaca mampu mengoreksi koefisien proyeksi saat normalisasi basis kompleks.
- **Poin bahasan:** first-slot linear; ortogonal residual; nonzero.
- **Definisi & notasi:** u₂=v₂−(⟨v₂,u₁⟩/⟨u₁,u₁⟩)u₁.
- **Rumus & prosedur:** hitung koefisien dengan urutan slot benar → kurangi → cek ortogonal → normalisasi.
- **Contoh & latihan:** v₁=(1,i),v₂=(1,0) memberi u₂=(1/2,−i/2), ⟨u₂,u₁⟩=0.
- **Batas & asumsi:** Input bebas menjamin residu nonnol; memakai ⟨u₁,v₂⟩ dapat salah tanda untuk kasus kompleks umum.
- **Keterkaitan:** Bekal konstruksi eigenbasis Hermitian Bab 21C.

</details>

</details>

<details>
<summary><strong>Bab 20: Teorema spektral matriks simetris real</strong></summary>

**Catatan:** Memberi kelas operator yang pasti memiliki eigenbasis ortonormal dengan bukti syarat-syarat utamanya.

<details>
<summary><strong>A. Simetri dan realitas nilai eigen</strong></summary>

**Catatan:** Tidak membuktikan nilai eigen real hanya karena entri A real; rotasi menjadi penyangkal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Aᵀ=A real memberi nilai eigen real.
- **Poin bahasan:** conjugate inner product; Rayleigh scalar; nonzero v.
- **Definisi & notasi:** λ=⟨Av,v⟩/⟨v,v⟩ real karena A*=A.
- **Rumus & prosedur:** boleh ambil vektor eigen kompleks → gunakan adjoint → scalar sama conjugate → simpulkan real.
- **Contoh & latihan:** [2,1;1,2] nilai eigen 3,1.
- **Batas & asumsi:** Keberadaan nilai kompleks diperoleh dari split di ℂ; realitas membawa kembali ke ℝ.
- **Keterkaitan:** Diperkaya Hermitian Bab 21B.

</details>

<details>
<summary><strong>B. Ortogonalitas vektor eigen dengan nilai berbeda</strong></summary>

**Catatan:** Nilai sama tidak otomatis membuat dua vektor eigen ortogonal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan faktor (λ−μ) memaksa inner product nol.
- **Poin bahasan:** symmetry; eigen equations; real λ,μ.
- **Definisi & notasi:** λ⟨v,w⟩=⟨Av,w⟩=⟨v,Aw⟩=μ⟨v,w⟩.
- **Rumus & prosedur:** samakan → kurangkan → bagi faktor nonnol.
- **Contoh & latihan:** (1,1) dan (1,−1) pada A=[2,1;1,2] saling ortogonal.
- **Batas & asumsi:** Dalam satu ruang eigen pilih basis orthonormal melalui Gram–Schmidt.
- **Keterkaitan:** Prosedur lengkap Bab 20D memakai kedua jenis hubungan ini.

</details>

<details>
<summary><strong>C. Pernyataan teorema dan arah QDQᵀ</strong></summary>

**Catatan:** Kesetaraan ini lebih kuat dari diagonalisasi biasa yang tidak menjamin simetri.

**Brief:**
- **Tujuan:** Pembaca mampu merumuskan diagonalisasi ortogonal tanpa membalik definisi kolom.
- **Poin bahasan:** Q vektor eigen unit; D real; transpose inverse.
- **Definisi & notasi:** A simetris real iff ada Q ortogonal,D real diagonal dengan A=QDQᵀ.
- **Rumus & prosedur:** arah maju dari teorema spektral; arah balik transpose produk → Aᵀ=A.
- **Contoh & latihan:** A=[2,1;1,2],Q=(1/√2)[1,1;1,−1],D=diag(3,1).
- **Batas & asumsi:** Teorema dinyatakan dengan hipotesis A persegi real dan Aᵀ=A; kolom Q adalah vektor eigen ortonormal. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), bab matriks simetris dan teorema spektral — bukti lengkap mengikuti sumber ini, bukan potongan catatan.
- **Keterkaitan:** Memakai ortogonal Bab 19E dan eigenbasis Bab 6.

</details>

<details>
<summary><strong>D. Membangun Q pada nilai eigen berulang</strong></summary>

**Catatan:** Mengubah basis di satu ruang eigen tetap mempertahankan sifat eigen dengan nilai sama.

**Brief:**
- **Tujuan:** Pembaca mampu mengorthonormalkan di tiap ruang eigen tanpa mencampur nilai.
- **Poin bahasan:** separate spaces; Gram–Schmidt; union.
- **Definisi & notasi:** gabung basis orthonormal masing-masing E_λ.
- **Rumus & prosedur:** hitung basis per λ → Gram–Schmidt di dalamnya → gabungkan → cocokkan D.
- **Contoh & latihan:** diag(2,2,3) dapat memakai e₁,e₂ untuk nilai 2 dan e₃ untuk nilai 3.
- **Batas & asumsi:** Gram–Schmidt sembarang gabungan nilai berbeda tidak diperlukan; pertahankan label λ.
- **Keterkaitan:** Menggunakan Gram–Schmidt Buku 09.

</details>

<details>
<summary><strong>E. Dekomposisi spektral sebagai jumlah proyektor</strong></summary>

**Catatan:** Proyeksi Buku 09 dipakai untuk aksi spektral, bukan mengulang teori proyeksi umum.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan A=Σλ_jP_j secara struktural.
- **Poin bahasan:** ortogonal projector; ruang eigen; sum I.
- **Definisi & notasi:** P_j=Q_jQ_jᵀ, ΣP_j=I, P_jP_k=0 untuk j≠k.
- **Rumus & prosedur:** kelompokkan kolom Q per nilai → bentuk P_j → verifikasi identitas → jumlahkan.
- **Contoh & latihan:** A=[2,1;1,2]=3(1/2)[1,1;1,1]+(1/2)[1,−1;−1,1].
- **Batas & asumsi:** j mengindeks nilai berbeda; Q_j dapat punya beberapa kolom.
- **Keterkaitan:** Menyiapkan fungsi polinomial dan bentuk kuadrat Bab 22.

</details>

</details>

<details>
<summary><strong>Bab 21: Hermitian dan batas teorema normal</strong></summary>

**Catatan:** Memperluas simetri dengan conjugate transpose sambil menandai syarat medan pada pengayaan normal.

<details>
<summary><strong>A. Definisi Hermitian dan contoh nonreal</strong></summary>

**Catatan:** Perbedaan transpose dan adjoint mengubah kelas yang mendapat teorema spektral.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali A*=A tanpa mensyaratkan semua entri real.
- **Poin bahasan:** conjugate symmetry entries; real diagonal.
- **Definisi & notasi:** a_ji=conj(a_ij).
- **Rumus & prosedur:** hitung A* → cocokkan setiap entri → cek diagonal real.
- **Contoh & latihan:** H=[2,i;−i,2] Hermitian tetapi tidak real.
- **Batas & asumsi:** Simetris kompleks Aᵀ=A belum tentu Hermitian.
- **Keterkaitan:** Memakai Bab 19C dan menuju Bab 21B.

</details>

<details>
<summary><strong>B. Realitas dan ortogonalitas untuk Hermitian</strong></summary>

**Catatan:** Bukti serupa simetris tetap perlu konjugasi pada slot kedua.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan nilai eigen real dan vektor eigen lintas nilai ortogonal.
- **Poin bahasan:** adjoint identity; positive norm; conjugation.
- **Definisi & notasi:** ⟨Hv,v⟩ real sehingga λ real; beda λ memberi ⟨v,w⟩=0.
- **Rumus & prosedur:** buktikan scalar real → gunakan eigenpair → ulangi dua nilai.
- **Contoh & latihan:** H=[2,i;−i,2] memiliki nilai 3 dan 1.
- **Batas & asumsi:** Inner product kompleks standar dengan konvensi Bab 19A; v≠0.
- **Keterkaitan:** Menjadi jaminan D real pada Bab 21C.

</details>

<details>
<summary><strong>C. Diagonalisasi uniter matriks Hermitian</strong></summary>

**Catatan:** Dua sertifikat terpisah memeriksa aksi spektral dan ortonormalitas.

**Brief:**
- **Tujuan:** Pembaca mampu membangun H=UDU* dari vektor eigen orthonormal.
- **Poin bahasan:** orthonormal basis; real diagonal; inverse.
- **Definisi & notasi:** H=UDU*, U*U=I.
- **Rumus & prosedur:** cari nilai eigen → vektor eigen → normalisasi → cek HU=UD dan U*U=I.
- **Contoh & latihan:** U=(1/√2)[i,−i;1,1],D=diag(3,1) merekonstruksi [2,i;−i,2].
- **Batas & asumsi:** Semua matriks persegi; bukan Uᵀ sebagai inverse bila ada entri imajiner.
- **Keterkaitan:** Menggunakan Bab 19D dan argumen Hermitian Bab 21D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), pembahasan matriks Hermitian dan diagonalisasi uniter dengan hipotesis H*=H — penanda lama "S36" tidak dipakai lagi.

</details>

<details>
<summary><strong>D. Mengapa Hermitian tidak memiliki rantai panjang</strong></summary>

**Catatan:** Bukti menghubungkan spektral dengan Jordan tanpa mengasumsikan semua matriks dapat didiagonalkan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan tergeneralisasi ruang eigen sama ruang eigen.
- **Poin bahasan:** K=H−λI Hermitian; norm; nilpotent relation.
- **Definisi & notasi:** K²w=0 ⇒ ⟨Kw,Kw⟩=⟨K²w,w⟩=0 ⇒ Kw=0.
- **Rumus & prosedur:** buktikan kasus dua → induksi untuk semua pangkat → simpulkan semua blok ukuran satu.
- **Contoh & latihan:** J₂(2) tidak mungkin Hermitian dalam basis ortonormal standar.
- **Batas & asumsi:** λ real sehingga K Hermitian; positif definit wajib.
- **Keterkaitan:** Menutup jalur tergeneralisasi Bab 11–14.

</details>

<details>
<summary><strong>E. Normal kompleks dan penyangkal normal real</strong></summary>

**Catatan:** Teorema normal bukan perluasan bebas-medan dari teorema simetris.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi pernyataan pengayaan pada medan yang tepat.
- **Poin bahasan:** AA*=A*A; uniter eigenbasis; rotation.
- **Definisi & notasi:** di ℂ, normal iff unitarily dapat didiagonalkan; di ℝ normal belum tentu diagonal real.
- **Rumus & prosedur:** nyatakan teorema pengayaan tanpa bukti penuh → uji rotasi real sebagai batas → bandingkan Hermitian.
- **Contoh & latihan:** R=[0,−1;1,0] real normal tetapi tiada eigen real; diag(i,1) uniter diagonal tetapi bukan Hermitian.
- **Batas & asumsi:** Pengayaan singkat; tidak membangun Schur, SVD atau algoritme QR.
- **Keterkaitan:** Merujuk medan Bab 7 dan konvensi adjoint Bab 19.

</details>

</details>

<details>
<summary><strong>Bab 22: Bentuk kuadrat dan aplikasi spektral kecil</strong></summary>

**Catatan:** Membaca tanda bentuk kuadrat dari nilai eigen pada kelas simetris, tanpa mengambil optimisasi atau statistika penuh.

<details>
<summary><strong>A. Perubahan koordinat bentuk kuadrat</strong></summary>

**Catatan:** Transformasi bentuk kuadrat adalah congruence; keserupaan cocok di sini karena ortogonal.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan xᵀAx=yᵀDy dari x=Qy.
- **Poin bahasan:** quadratic form; ortogonal; diagonal.
- **Definisi & notasi:** x=Qy dan A=QDQᵀ memberi xᵀAx=Σλ_j y_j².
- **Rumus & prosedur:** substitusikan → batalkan QᵀQ → baca koefisien.
- **Contoh & latihan:** untuk [2,1;1,2], bentuk menjadi 3y₁²+y₂².
- **Batas & asumsi:** A simetris real,Q ortogonal; bukan sembarang keserupaan P yang menjaga bentuk ini.
- **Keterkaitan:** Memakai Bab 20C dan batas Bab 22D.

</details>

<details>
<summary><strong>B. Positif definit dan semidefinit</strong></summary>

**Catatan:** Vektor nonnol dalam ruang eigen nol menggagalkan positif definit meski nilai lain positif.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan tanda semua vektor dari tanda nilai eigen.
- **Poin bahasan:** &gt;0; ≥0; nonzero x; zero modes.
- **Definisi & notasi:** A simetris positif definit iff semua λ&gt;0; semidefinit iff semua λ≥0.
- **Rumus & prosedur:** buktikan cukup dari jumlah kuadrat → perlu dengan x vektor eigen.
- **Contoh & latihan:** diag(0,2) semidefinit tetapi tidak definit.
- **Batas & asumsi:** Hanya kelas simetris real yang dipakai; bukan hasil untuk matriks umum.
- **Keterkaitan:** Menggunakan Bab 22A dan kernel Bab 1C.

</details>

<details>
<summary><strong>C. Indefinit dan arah saksi</strong></summary>

**Catatan:** Dua arah saksi cukup menolak semua-nonnegatif sekaligus semua-nonpositif.

**Brief:**
- **Tujuan:** Pembaca mampu membangun dua vektor yang memberi tanda berbeda.
- **Poin bahasan:** positive/negative nilai eigen; witnesses.
- **Definisi & notasi:** λ_pos&gt;0 dan λ_neg&lt;0 ⇒ bentuk indefinit.
- **Rumus & prosedur:** pilih vektor eigen masing-masing → evaluasi bentuk → simpulkan.
- **Contoh & latihan:** diag(2,−1) memberi nilai 2 pada e₁ dan −1 pada e₂.
- **Batas & asumsi:** A simetris real; jika hanya nilai nonpositif klasifikasinya berbeda.
- **Keterkaitan:** Menjadi latihan klasifikasi Bab 23E.

</details>

<details>
<summary><strong>D. Mengapa eigen positif matriks umum belum cukup</strong></summary>

**Catatan:** Hipotesis simetri mencegah transfer kesimpulan yang salah.

**Brief:**
- **Tujuan:** Pembaca mampu memberi penyangkal pemakaian spektral di luar simetri.
- **Poin bahasan:** nonsymmetric; symmetric part; quadratic form.
- **Definisi & notasi:** xᵀAx=xᵀ((A+Aᵀ)/2)x.
- **Rumus & prosedur:** pilih matriks segitiga eigen positif → cari arah bentuk negatif → tolak klaim.
- **Contoh & latihan:** A=[1,10;0,1], x=(1,−1) memberi xᵀAx=−8 meski kedua nilai eigen 1.
- **Batas & asumsi:** Istilah positif definit diterapkan pada bentuk melalui bagian simetris; jangan mengklaim teorema eigen simetris untuk A ini.
- **Keterkaitan:** Memakai dekomposisi simetris Buku 09 dan Bab 22B.

</details>

<details>
<summary><strong>E. Penerapan polinomial melalui proyektor spektral</strong></summary>

**Catatan:** Proyektor menyederhanakan operasi dengan tetap memperlihatkan syarat yang gagal pada nol.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung p(A) dan inverse pada kelas simetris.
- **Poin bahasan:** P_j; scalar evaluation; no zero λ.
- **Definisi & notasi:** p(A)=Σp(λ_j)P_j; A⁻¹=Σλ_j⁻¹P_j bila invertibel.
- **Rumus & prosedur:** gunakan P_jP_k=0 → substitusi → cek inverse dua sisi.
- **Contoh & latihan:** A=[2,1;1,2] memberi inverse (1/3)[2,−1;−1,2].
- **Batas & asumsi:** Tidak membangun pseudoinverse ketika λ=0; bukan SVD atau metode numerik.
- **Keterkaitan:** Memakai Bab 20E dan spectral mapping Bab 18B.

</details>

</details>

<details>
<summary><strong>Bab 23: Tugas integratif dan audit klaim spektral</strong></summary>

**Catatan:** Menguji kebenaran sertifikat, medan, struktur blok dan batas aplikasi melalui kasus lengkap yang saling membedakan.

<details>
<summary><strong>A. Empat kombinasi sifat dan sertifikat</strong></summary>

**Catatan:** Kasus dibandingkan dengan metode yang sama agar perbedaan sifat terlihat, bukan daftar contoh acak.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi contoh tanpa menyamakan invertibel dan dapat didiagonalkan.
- **Poin bahasan:** I; singular diagonal; Jordan; nilpotent.
- **Definisi & notasi:** invertibel iff 0 bukan eigen; dapat didiagonalkan iff basis eigen.
- **Rumus & prosedur:** gunakan kernel,χ,E_λ lalu sertifikat eigenbasis bila ada.
- **Contoh & latihan:** diag(2,3): invertibel dan dapat didiagonalkan; diag(0,4): hanya dapat didiagonalkan; J₂(3): hanya invertibel; J₂(0): keduanya gagal. Latihan: untuk tiap matriks tulis sertifikat kernel dan banyaknya vektor eigen bebas linear, serta rujuk klasifikasi Bab 6E tanpa mengulang definisinya.
- **Batas & asumsi:** Jelaskan alasan tiap sifat, bukan sekadar tabel ya/tidak.
- **Keterkaitan:** Mengintegrasikan Bab 1C, Bab 4E dan Bab 6E.

</details>

<details>
<summary><strong>B. Peta polinomial dengan nilai eigen berbeda</strong></summary>

**Catatan:** Hasil harus dinyatakan sebagai objek polinomial sesudah koordinat dihitung.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan spektrum operator dari citra basis.
- **Poin bahasan:** P₂; operator; characteristic; diagonalisasi.
- **Definisi & notasi:** Gunakan operator T pada P₂ yang didefinisikan Bab 3E; k∈ℤ≥0.
- **Rumus & prosedur:** bentuk representasi → χ=(t−1)(t−2)(t−3) → basis eigen → hitung T^k.
- **Contoh & latihan:** T^k(1+t+t²)=1+2^k t+3^k t².
- **Batas & asumsi:** Tidak memakai turunan atau integral polinomial.
- **Keterkaitan:** Menggabungkan representasi Buku 09 dan Bab 3E/Bab 8.

</details>

<details>
<summary><strong>C. Jordan dengan pengubah basis bukan identitas</strong></summary>

**Catatan:** Menguji chain pada koordinat berbeda lebih kuat daripada memeriksa J yang sudah diberikan.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan serta memeriksa chain pada matriks yang menyamarkan blok.
- **Poin bahasan:** A=[3,1;−1,1]; λ=2; rank P.
- **Definisi & notasi:** v₁=(1,−1),v₂=(1,0),P=[1,1;−1,0],J=J₂(2).
- **Rumus & prosedur:** cek Kv₁=0,Kv₂=v₁ → hitung AP=PJ → det P=1.
- **Contoh & latihan:** A tidak dapat didiagonalkan, m_A=(t−2)² dan χ_A sama.
- **Batas & asumsi:** Sertifikat memerlukan P invertibel; tidak puas hanya menebak J dari χ.
- **Keterkaitan:** Mengintegrasikan Bab 13, Bab 14C dan Bab 17D.

</details>

<details>
<summary><strong>D. Audit data nullitas yang mungkin dan mustahil</strong></summary>

**Catatan:** Memeriksa hanya d_k meningkat belum cukup untuk mengesahkan data.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan apakah usulan tipe blok konsisten.
- **Poin bahasan:** d₀=0; nondecreasing d; decreasing increments.
- **Definisi & notasi:** kenaikan d_k tidak boleh meningkat untuk kernel shift pada suatu Jordan decomposition.
- **Rumus & prosedur:** bandingkan kenaikan → jika sah rekonstruksi ukuran → jika gagal beri alasan.
- **Contoh & latihan:** (0,2,4,5,6,6) sah blok 4,2; (0,1,3,3) mustahil karena kenaikan 1 lalu 2.
- **Batas & asumsi:** Nilai akhir≤n; semua λ yang relevan diperiksa untuk klasifikasi penuh.
- **Keterkaitan:** Menggunakan rumus turunan Bab 15B–C.

</details>

<details>
<summary><strong>E. Audit spektral dan bentuk kuadrat</strong></summary>

**Catatan:** Satu keluarga contoh memisahkan kegagalan medan, regularitas basis dan tanda bentuk.

**Brief:**
- **Tujuan:** Pembaca mampu memilih teorema sesuai simetri atau Hermitian serta medan.
- **Poin bahasan:** transpose/adjoint; positivity; witnesses.
- **Definisi & notasi:** periksa A*=A sebelum memakai basis ortonormal real-spectrum.
- **Rumus & prosedur:** audit [2,1;1,2], [2,i;−i,2], [1,10;0,1] → nyatakan teorema yang sah.
- **Contoh & latihan:** matriks terakhir eigen positif tetapi bentuk negatif pada (1,−1).
- **Batas & asumsi:** Jangan mengganti adjoint dengan transpose di ℂ atau menghapus hipotesis simetri.
- **Keterkaitan:** Menggabungkan Bab 19–22.

</details>

<details>
<summary><strong>F. Batas pemakaian dan rujukan lintas rumpun</strong></summary>

**Catatan:** Kelengkapan bentuk kanonik tidak diukur dari banyaknya aplikasi luar batas yang ditambahkan.

**Brief:**
- **Tujuan:** Pembaca mampu menempatkan hasil spektral sebagai bekal tanpa menduplikasi aplikasi cabang lain.
- **Poin bahasan:** exact algebra; recursion; no numerical production.
- **Definisi & notasi:** eigen/Jordan/spectral merupakan isi Buku 11, peta umum milik Buku 09.
- **Rumus & prosedur:** tandai hasil yang dipakai → rujuk prasyarat → batasi contoh eksak kecil.
- **Contoh & latihan:** x_(k+1)=Ax_k dibahas sebagai aplikasi pangkat; x′=Ax memerlukan cabang Persamaan Diferensial.
- **Batas & asumsi:** Tidak membangun SVD,PCA,least squares,conditioning atau implementasi produksi.
- **Keterkaitan:** Menutup Rumpun 02 dengan kembali ke peta cakupan Buku 07–11.

</details>

</details>
