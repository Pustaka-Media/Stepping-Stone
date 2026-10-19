# Catatan riset terarah Buku 11

**Snapshot putaran riset: dicatat lalu berhenti menunggu persetujuan.** Pembangunan selanjutnya kini telah diotorisasi dan memakai bekal ini; status aktif pada `peta_pembangunan_r02.json`. Tidak ada Bab/Sub Bab final, Brief, spec produksi, atau target Blueprint yang dibangun pada putaran ini.

Setiap ID di bawah dapat dicari pada `bekal_riset_buku_11.json`. URL/bagian pembacaan/koreksi sumber ada pada `sumber_riset.json`. Contoh merupakan bekal lokal, belum fixture produksi.

## B11-T01 — Eigen sebagai kernel yang tidak trivial
- **Layak:** Menghubungkan buku terdahulu tanpa mengulang teori peta linear umum.
- **Inti/metode:** Av=λv, v≠0; E_λ=ker(A−λI); χ_A(t)=det(tI−A).
- **Syarat/batas:** A persegi; medan selalu disebut. χ memiliki n akar di C dihitung multiplisitas.
- **Contoh:** A=[2,1;0,3]: E₂=span(1,0),E₃=span(1,1).
- **Jebakan:** Nol boleh nilai eigen, tidak boleh vektor eigen.
- **Jejak:** R02-S33, R02-S34.

## B11-T02 — Multiplisitas dan syarat eigenbasis
- **Layak:** Contoh berulang menjelaskan mengapa akar persamaan belum cukup.
- **Inti/metode:** Diagonalizable iff basis eigen; 1≤dim E_λ≤m_alj(λ); jika χ split, diagonalizable iff jumlah dim eigenspaces=n.
- **Syarat/batas:** Kriteria dimensi umum diturunkan dari basis dan dekomposisi; S33 bagian terbaca memberi teorema eigenbasis, bukan klaim semua pembahasan multiplisitas terbaca.
- **Contoh:** diag(2,2) diagonalizable; [2,1;0,2] tidak karena dim E₂=1.
- **Jebakan:** Eigen berbeda cukup, bukan perlu; eigen berulang tidak otomatis gagal.
- **Jejak:** R02-S33, R02-S35.

## B11-T03 — Audit AP=PD sebelum invers
- **Layak:** Prosedur yang menampilkan pasangan eigenvector/eigenvalue secara transparan.
- **Inti/metode:** P kolom eigen, D diagonal urutan sama; AP=PD dan det P≠0 ⇒ A=PDP^-1.
- **Syarat/batas:** Basis lengkap diperlukan; periksa urutan dan field.
- **Contoh:** A=[2,1;0,3],P=[1,1;0,1],D=diag(2,3); cocokkan AP=PD.
- **Jebakan:** Invertibel dan diagonalizable tidak setara; [1,1;0,1] invertibel tetapi defective.
- **Jejak:** R02-S33.

## B11-T04 — Medan real versus kompleks
- **Layak:** Rotasi mengungkap bahwa status diagonalizable berubah bersama medan.
- **Inti/metode:** Untuk A real: Av=λv ⇒ A conj(v)=conj(λ)conj(v).
- **Syarat/batas:** Basis kompleks memakai skalar C; blok rotasi real bisa diturunkan lokal dari bagian real/imajiner eigenvector.
- **Contoh:** R=[0,−1;1,0] tanpa eigen real, memiliki λ=±i di C; v_i=(1,−i).
- **Jebakan:** Semua akar berada di C tidak otomatis diagonalizable; jangan hilangkan tanda konjugasi saat ekstraksi.
- **Jejak:** R02-S34.

## B11-T05 — Pangkat dan polinomial matriks
- **Layak:** Penerapan struktural nyata tanpa numerik produksi.
- **Inti/metode:** A=PDP^-1 ⇒ A^k=PD^kP^-1; q(A)v=q(λ)v; spec q(A)=q(spec A) di C.
- **Syarat/batas:** k≥0; untuk k negatif A harus invertibel. Spectral mapping penuh memakai Jordan/triangularisasi.
- **Contoh:** A=[2,1;0,3] memberi A^k=[2^k,3^k−2^k;0,3^k].
- **Jebakan:** Jangan pangkatkan tiap entri matriks umum. Aplikasi rekursi diskret cukup; bukan kursus Markov/ODE.
- **Jejak:** R02-S33, R02-S36.

## B11-T06 — Cayley–Hamilton dan polinomial minimal
- **Layak:** Memadatkan ekspresi pangkat dan mendeteksi hambatan Jordan.
- **Inti/metode:** χ_A(A)=0; m_A monik berderajat minimum memusnahkan A; m_A membagi setiap pemusnah.
- **Syarat/batas:** Existence annihilator dari dimensi hingga S35; divisibilitas via pembagian polinomial diturunkan lokal.
- **Contoh:** A=[2,1;0,3]: A²−5A+6I=0 dan m_A=(t−2)(t−3).
- **Jebakan:** Tidak boleh membuktikan CH hanya dengan mengganti t→A dalam det(tI−A) tanpa argumen sah.
- **Jejak:** R02-S35, R02-S36.

## B11-T07 — Subruang invariant dan blok segitiga
- **Layak:** Menghubungkan restriksi Buku 09 dengan penyederhanaan operator.
- **Inti/metode:** U invariant iff A(U)⊆U; basis diawali basis U memberi matriks [B,C;0,D].
- **Syarat/batas:** Block-diagonal membutuhkan komplemen invariant, bukan sekadar pelengkap aljabar.
- **Contoh:** [2,1;0,2] menjaga span(e₁), tetapi span(e₂) bukan invariant.
- **Jebakan:** Tidak setiap pelengkap dari Buku 09 otomatis invariant. Penurunan lokal dari aksi kolom.
- **Jejak:** R02-S35.

## B11-T08 — Generalized eigenspace dan kernel berjenjang
- **Layak:** Cara melihat informasi yang luput dari eigenvector biasa.
- **Inti/metode:** G_λ=ker(A−λI)^r untuk r cukup besar; ruang hingga membuat rantai kernel stabil.
- **Syarat/batas:** χ split untuk dekomposisi semua G_λ; di C selalu split.
- **Contoh:** J₃(2): nullitas J−2I,(J−2I)²,(J−2I)³ adalah 1,2,3.
- **Jebakan:** Vektor tergeneralisasi bukan selalu eigenvector biasa; pangkat diterapkan ke operator, bukan nilai masuk.
- **Jejak:** R02-S35.

## B11-T09 — Rantai Jordan yang dapat diperiksa
- **Layak:** Mengganti pencarian bentuk kanonik dengan relasi vektor yang eksplisit.
- **Inti/metode:** (A−λI)v₁=0,(A−λI)v_j=v_(j−1); kolom v₁,…,v_s memberi satu superdiagonal.
- **Syarat/batas:** Nyatakan konvensi; pilih semua chains yang bersama-sama membentuk basis.
- **Contoh:** J₃(2) dengan v₁=e₁,v₂=e₂,v₃=e₃ mempunyai relasi rantai.
- **Jebakan:** Menyelesaikan satu rantai belum menjamin seluruh ruang terwakili.
- **Jejak:** R02-S35.

## B11-T10 — Ukuran blok dari kenaikan nullitas
- **Layak:** Keunikan yang menarik: ukuran blok terbaca tanpa menebak basis.
- **Inti/metode:** d_k=dim ker(A−λI)^k, d₀=0; d_k−d_(k−1) menghitung blok ukuran≥k.
- **Syarat/batas:** Turunan lokal dari kontribusi min(k,s) tiap blok ukuran s sesudah teorema Jordan S35; bukan kutipan formula eksplisit sumber.
- **Contoh:** d=(0,2,4,5,6,6) memberi blok λ ukuran 4 dan 2. Jumlah blok 2, ukuran total 6.
- **Jebakan:** m_alj saja tidak menentukan ukuran blok; pangkat terbesar di m_A adalah ukuran blok terbesar untuk λ.
- **Jejak:** R02-S35.

## B11-T11 — Spektral simetris real dan Hermitian
- **Layak:** Kelas yang memperoleh basis eigen ortonormal, bukan hanya basis sembarang.
- **Inti/metode:** Aᵀ=A real ⇒ A=QDQᵀ; A*=A kompleks ⇒ A=UDU*, D real; A*=conj(A)ᵀ.
- **Syarat/batas:** Ruang inner product hingga; QᵀQ=I, U*U=I. Bekal real Buku 09 ditambah konjugasi Buku 10.
- **Contoh:** A=[2,1;1,2], eigen 3,1 dengan eigenvectors (1,1)/√2,(1,−1)/√2.
- **Jebakan:** Transpose biasa tidak cukup di C. Normal kompleks unitarily diagonalizable; normal real belum tentu diagonal real.
- **Jejak:** R02-S36.

## B11-T12 — Dekomposisi spektral dan bentuk kuadrat kecil
- **Layak:** Penerapan singkat yang menunjukkan fungsi basis ortonormal.
- **Inti/metode:** A simetris=Σλ_j q_jq_jᵀ; xᵀAx=Σλ_j y_j² dengan y=Qᵀx.
- **Syarat/batas:** Hanya matriks simetris real; positif definit iff semua eigen positif. Penurunan lokal dari teorema spektral.
- **Contoh:** Untuk [2,1;1,2], eigen 3,1 memberi bentuk 3y₁²+y₂²>0 untuk x≠0.
- **Jebakan:** Tidak menilai positif definit matriks sembarang dari eigen saja; optimisasi, statistik/PCA dan SVD bukan perluasan inti.
- **Jejak:** R02-S36.
