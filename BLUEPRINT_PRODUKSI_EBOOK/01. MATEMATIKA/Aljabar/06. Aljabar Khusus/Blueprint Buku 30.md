# Aljabar Lie: Komutator, Homomorfisme, dan Representasi Dasar

## Daftar Bab Buku 30

<details>
<summary><strong>Bab 1: Aksioma bracket dan characteristic</strong></summary>

**Catatan:** Batas: aljabar Lie — komutator, turunan, homomorfisme, dan contoh klasik termasuk representasi dasar. Grup Lie beserta sisi manifoldnya menjadi milik cabang Geometri dan Topologi; teori grup abstrak di Buku 12–16. Alternating lebih aman daripada skew sebagai aksioma. Definisi Bab: k field, L vector space, [−, −] bilinear, [x,x]=0 dan Jacobi cyclic sum nol. Batas Bab: Contoh struktural inti atas Q atau C kecuali counterexample char2.

<details>
<summary><strong>A. Bilinear bracket</strong></summary>

**Catatan:** Alternating lebih aman daripada skew sebagai aksioma.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung bracket pada pasangan basis dan memeriksa alasannya pada “Bilinear bracket”.
- **Poin bahasan:** • memeriksa additivity dan scalar kedua slot; • membedakan bracket dan perkalian scalar; • mendefinisikan structure constants
- **Definisi & notasi:** Notasi lokal: [ei, ej]=Σr cijr er. Bracket alternating: [x,x]=0.
- **Rumus & prosedur:** 1) Hitung bracket pada pasangan basis. 2) Definisikan[x, y]=Σij xi yj[ei, ej]; ekspansi coefficients membuktikan bilinearitas.
- **Contoh & latihan:** [ei, ej]=Σk cijk ek. Pada basis a, b, c dengan[a, b]=a, [b, c]=b, [c, a]=c, Jacobi triple(a, b, c) memberi a+b+c≠0. Bandingkan bracket nol Q³, yang Jacobi0 pada setiap triple meski dimension3.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: —; Pemakai: B30-01B, B30-01C, B30-01D, B30-01E, B30-02A, B30-02B, B30-02C, B30-02D, B30-02E, B30-05A, B30-05B, B30-05C, B30-05D, B30-05E; Orientasi: Pemeriksaan Bab pada B30-01E; Catatan: Titik verifikasi Bab: Tiap nested bracket juga nol, sehingga Jacobi tanpa menuntut L=0.

</details>

<details>
<summary><strong>B. Alternating menghasilkan skew</strong></summary>

**Catatan:** Alternating lebih aman daripada skew sebagai aksioma.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan [x+y, x+y]=[x, y]+[y, x] dan memeriksa alasannya pada “Alternating menghasilkan skew”.
- **Poin bahasan:** • mengembangkan [x+y, x+y]=0; • menghapus diagonal; • memperoleh [x, y]=−[y, x]
- **Definisi & notasi:** Notasi lokal: x, y∈L, [x,x]=0.
- **Rumus & prosedur:** 1) Expand [x+y, x+y]=[x, y]+[y, x]. 2) Karena diagonal nol, sum ini nol, maka[x, y]=−[y, x].
- **Contoh & latihan:** Dalam char2 diagonal tetap aksioma terpisah. Pada basis a, b, c dengan[a, b]=a, [b, c]=b, [c, a]=c, Jacobi triple(a, b, c) memberi a+b+c≠0. Bandingkan bracket nol Q³, yang Jacobi0 pada setiap triple meski dimension3.
- **Batas & asumsi:** k field arbitrary; termasuk characteristic2, alternating tetap aksioma.
- **Keterkaitan:** Alat: B30-01A; Pemakai: B30-01C, B30-01D, B30-01E, B30-02A, B30-02B, B30-02C, B30-02D, B30-02E; Orientasi: Pemeriksaan Bab pada B30-01E; Catatan: Titik verifikasi Bab: Tiap nested bracket juga nol, sehingga Jacobi tanpa menuntut L=0.

</details>

<details>
<summary><strong>C. Jacobi dalam dua bentuk</strong></summary>

**Catatan:** Alternating lebih aman daripada skew sebagai aksioma.

**Brief:**
- **Tujuan:** Pembaca mampu mengganti [y, [z, x]] dengan −[y, [x, z]] dan[z, [x, y]] dengan −[[x, y], z] dan memeriksa alasannya pada “Jacobi dalam dua bentuk”.
- **Poin bahasan:** • mengganti [z, x] dengan −[x, z]; • menyusun cyclic sum; • memperoleh ad_x derivation identity
- **Definisi & notasi:** Notasi lokal: J(x, y, z) cyclic Jacobi.
- **Rumus & prosedur:** 1) Ganti [y, [z, x]] dengan −[y, [x, z]] dan[z, [x, y]] dengan −[[x, y], z]. 2) Pindah suku dalam J=0 untuk memperoleh bentuk derivation.
- **Contoh & latihan:** [x, [y, z]]=[[x, y], z]+[y, [x, z]].
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01A, B30-01B; Pemakai: B30-01D, B30-01E, B30-02A, B30-02B, B30-02C, B30-02D, B30-02E, B30-04A, B30-04B, B30-04C, B30-04D, B30-04E, B30-07A, B30-07B, B30-07C, B30-07D, B30-07E, B30-18A, B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: Pemeriksaan Bab pada B30-01E; Catatan: Titik verifikasi Bab: Tiap nested bracket juga nol, sehingga Jacobi tanpa menuntut L=0.

</details>

<details>
<summary><strong>D. Lie algebra abelian</strong></summary>

**Catatan:** Alternating lebih aman daripada skew sebagai aksioma.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Setiap bilinear bracket nol memenuhi[x,x]=0” pada “Lie algebra abelian”.
- **Poin bahasan:** • memberi bracket identik nol; • memeriksa Jacobi tanpa syarat dimensi; • membedakan abelian dan zero space
- **Definisi & notasi:** Notasi lokal: L=k², [x, y]=0.
- **Rumus & prosedur:** 1) Setiap bilinear bracket nol memenuhi[x,x]=0. 2) Tiap nested bracket juga nol, sehingga Jacobi tanpa menuntut L=0.
- **Contoh & latihan:** Q² dengan bracket0 tetap Lie algebra nonzero.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: B30-18C; Orientasi: Pemeriksaan Bab pada B30-01E; Catatan: Titik verifikasi Bab: Tiap nested bracket juga nol, sehingga Jacobi tanpa menuntut L=0.

</details>

<details>
<summary><strong>E. Sertifikat bracket gagal</strong></summary>

**Catatan:** Alternating lebih aman daripada skew sebagai aksioma.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi nested brackets pada triple(a, b, c):hasil a, b, c dan memeriksa alasannya pada “Sertifikat bracket gagal”.
- **Poin bahasan:** • memilih structure constants bilinear alternating; • mengevaluasi Jacobi pada triple basis; • memberi witness nonzero
- **Definisi & notasi:** Notasi lokal: a, b, c independent, [a, b]=a, [b, c]=b, [c, a]=c.
- **Rumus & prosedur:** 1) Evaluasi nested brackets pada triple(a, b, c):hasil a, b, c. 2) Jumlah a+b+c≠0 membantah Jacobi meskipun bracket alternating.
- **Contoh & latihan:** Di basis a, b, c, set[a, b]=a, [b, c]=b, [c, a]=c; cyclic Jacobi=a+b+c.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Aksioma bracket dan characteristic; Catatan: Titik verifikasi Bab: Tiap nested bracket juga nol, sehingga Jacobi tanpa menuntut L=0.

</details>

</details>

<details>
<summary><strong>Bab 2: Komutator dari algebra asosiatif</strong></summary>

**Catatan:** Pembatalan words membuktikan Jacobi umum, bukan sampling matrix. Definisi Bab: A associative k-algebra, [x, y]=xy−yx; gln(k)=Mn(k) dengan bracket ini. Batas Bab: A tidak harus commutative; Lie bracket tidak associative umumnya.

<details>
<summary><strong>A. Alternating komutator</strong></summary>

**Catatan:** Pembatalan words membuktikan Jacobi umum, bukan sampling matrix.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan distributivity multiplication untuk linearitas dua slot dan memeriksa alasannya pada “Alternating komutator”.
- **Poin bahasan:** • menghitung xx−xx; • memakai distributivity untuk bilinear; • menyatakan semua characteristic
- **Definisi & notasi:** Notasi lokal: A associative, [x, y]=xy−yx.
- **Rumus & prosedur:** 1) Gunakan distributivity multiplication untuk linearitas dua slot. 2) Substitusi y=x menghasilkan xx−xx=0.
- **Contoh & latihan:** [I, X]=0. E12E21=E11 dan E21E12=E22, sehingga[E12, E21]=diag(1, −1). Trace0. Hitung [h, E12]=2E12 untuk h diagonal tersebut, lalu bandingkan nested bracket associative yang gagal.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: B30-02B, B30-02C, B30-02D, B30-02E; Orientasi: Pemeriksaan Bab pada B30-02E; Catatan: Titik verifikasi Bab: Tukar dummy indices dan commutativity scalars untuk equality, kemudian tr[X, Y]=0.

</details>

<details>
<summary><strong>B. Pembatalan Jacobi</strong></summary>

**Catatan:** Jacobi komutator dibuktikan oleh pembatalan words formal; tes matrices hanya ilustrasi.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan [x, [y, z]]=xyz−xzy−yzx+zyx dan dua cyclic shifts dan memeriksa alasannya pada “Pembatalan Jacobi”.
- **Poin bahasan:** • mengembangkan [x, [y, z]] dan dua cyclic terms; • memasangkan dua belas suku; • memakai associativity A
- **Definisi & notasi:** Notasi lokal: words xyz di free associative algebra.
- **Rumus & prosedur:** 1) Expand [x, [y, z]]=xyz−xzy−yzx+zyx dan dua cyclic shifts. 2) Setiap word muncul dengan coefficients+1 dan −1, sehingga total identik nol.
- **Contoh & latihan:** xyz−xzy−yzx+zyx ditambah cyclic terms menjadi 0. E12E21=E11 dan E21E12=E22, sehingga[E12, E21]=diag(1, −1). Trace0. Hitung [h, E12]=2E12 untuk h diagonal tersebut, lalu bandingkan nested bracket associative yang gagal.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C, B30-02A; Pemakai: B30-02C; Orientasi: Pemeriksaan Bab pada B30-02E; Catatan: Titik verifikasi Bab: Tukar dummy indices dan commutativity scalars untuk equality, kemudian tr[X, Y]=0.

</details>

<details>
<summary><strong>C. Matrix units</strong></summary>

**Catatan:** Pembatalan words membuktikan Jacobi umum, bukan sampling matrix.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Dari multiplication matrix hitung EijEkl=δjkEil” pada “Matrix units”.
- **Poin bahasan:** • memakai Eij Ekl=δjk Eil; • menurunkan bracket formula; • memeriksa dua index
- **Definisi & notasi:** Notasi lokal: Eij matrix units.
- **Rumus & prosedur:** 1) Dari multiplication matrix hitung EijEkl=δjkEil. 2) Kurangi product reversed untuk bracket; khusus[E12, E21]=E11−E22.
- **Contoh & latihan:** [E12, E21]=E11−E22. E12E21=E11 dan E21E12=E22, sehingga[E12, E21]=diag(1, −1). Trace0. Hitung [h, E12]=2E12 untuk h diagonal tersebut, lalu bandingkan nested bracket associative yang gagal.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C, B30-02A, B30-02B; Pemakai: B30-02D, B30-02E, B30-03A, B30-03B, B30-03C, B30-03D, B30-03E, B30-11A, B30-11B, B30-11C, B30-11D, B30-11E, B30-13A, B30-13B, B30-13C, B30-13D, B30-13E, B30-13F; Orientasi: Pemeriksaan Bab pada B30-02E; Catatan: Titik verifikasi Bab: Tukar dummy indices dan commutativity scalars untuk equality, kemudian tr[X, Y]=0.

</details>

<details>
<summary><strong>D. Trace commutator</strong></summary>

**Catatan:** Pembatalan words membuktikan Jacobi umum, bukan sampling matrix.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung tr(XY)=Σij XijYji dan tr(YX)=Σij YijXji dan memeriksa alasannya pada “Trace commutator”.
- **Poin bahasan:** • menulis tr(XY)=Σij XijYji; • menukar indices; • memperoleh tr[X, Y]=0
- **Definisi & notasi:** Notasi lokal: tr X=Σi Xii.
- **Rumus & prosedur:** 1) Hitung tr(XY)=Σij XijYji dan tr(YX)=Σij YijXji. 2) Tukar dummy indices dan commutativity scalars untuk equality, kemudian tr[X, Y]=0.
- **Contoh & latihan:** sln tertutup bracket, tanpa tertutup ordinary product.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C, B30-02A, B30-02C; Pemakai: B30-13A; Orientasi: Pemeriksaan Bab pada B30-02E; Catatan: Titik verifikasi Bab: Tukar dummy indices dan commutativity scalars untuk equality, kemudian tr[X, Y]=0.

</details>

<details>
<summary><strong>E. Bracket bukan associative</strong></summary>

**Catatan:** Counterexample asosiativitas tidak membantah bahwa komutator memenuhi Jacobi.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan nonassociativity braket Lie dari kegagalan Jacobi melalui dua pengelompokan eksplisit.
- **Poin bahasan:** • menghitung dua nesting pada sl2; • membandingkan hasil; • menolak aksioma associative bracket
- **Definisi & notasi:** Braket Lie bukan perkalian asosiatif dan umumnya [[x, y], z] berbeda dari [x, [y, z]]. Jacobi memberi hubungan tiga suku bersarang, bukan equality dua pengelompokan. Notasi lokal: e, f, h basis sl2.
- **Rumus & prosedur:** 1) Hitung [[h, e], f]=[2e, f]=2h. 2) Hitung [h, [e, f]]=[h, h]=0; karena h≠0, bracket tidak associative.
- **Contoh & latihan:** Contoh: Pada sl2(Q), relasi [h, e]=2e, [e, f]=h memberi [[h, e], f]=2h tetapi [h, [e, f]]=[h, h]=0. Latihan: Hitung dua pengelompokan braket pada triple (h, f, e), lalu bandingkan dengan identitas Jacobi yang benar.
- **Batas & asumsi:** Contoh sl2 atas Q dengan h≠0 dan 2 invertibel; tidak menggunakan associative multiplication sebagai braket.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C, B30-02A, B30-02C; Pemakai: —; Orientasi: Penggunaan hasil: Membedakan nonassociativity braket Lie dari kegagalan Jacobi melalui dua pengelompokan eksplisit. Selanjutnya, hitung dua pengelompokan braket pada triple (h, f, e), lalu bandingkan dengan identitas Jacobi yang benar; Catatan: Counterexample asosiativitas tidak membantah bahwa komutator memenuhi Jacobi.

</details>

</details>

<details>
<summary><strong>Bab 3: Subalgebra dan generated subalgebra</strong></summary>

**Catatan:** Span saja belum tentu tertutup bracket. Definisi Bab: S subspace L subalgebra bila[S, S]⊆S; generated subalgebra intersection semua yang memuat set. Batas Bab: Subalgebra bukan otomatis ideal.

<details>
<summary><strong>A. Uji closure basis</strong></summary>

**Catatan:** Span saja belum tentu tertutup bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan coordinates[si, sj] dalam basis S untuk setiap pair dan memeriksa alasannya pada “Uji closure basis”.
- **Poin bahasan:** • memakai bilinear bracket; • cukup memeriksa pasangan basis S; • menguji hasil dalam span
- **Definisi & notasi:** Notasi lokal: S=span(s1, …, sr).
- **Rumus & prosedur:** 1) Tulis basis S sebagai s1, …, sm dan hitung semua [si, sj]; selesaikan persamaan [si, sj]=Σl cijl sl untuk setiap pasangan agar ketertutupan dapat diperiksa dengan koordinat. 2) Jika semua persamaan terselesaikan, bentangkan [Σi ai si, Σj bj sj]=Σi, j ai bj[si, sj]∈S; satu pasangan yang gagal memberi saksi bahwa S bukan subaljabar.
- **Contoh & latihan:** Upper triangular matrices subalgebra gl2. Di sl2(Q), ke dan kf masing-masing subalgebra satu dimension. Sum span(e, f) tidak closed karena[e, f]=h di luar. Generated subalgebra dari{e, f} harus menambah h, sehingga seluruh sl2.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-02C; Pemakai: B30-03B, B30-03C, B30-03D, B30-03E, B30-04A, B30-04B, B30-04C, B30-04D, B30-04E; Orientasi: Pemeriksaan Bab pada B30-03E; Catatan: Titik verifikasi Bab: [e, f]=h di luar span(e, f), maka S+T gagal closure.

</details>

<details>
<summary><strong>B. Intersection subalgebras</strong></summary>

**Catatan:** Span saja belum tentu tertutup bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk x, y∈∩Si, masing-masing Si memuat[x, y] dan semua linear combinations” pada “Intersection subalgebras”.
- **Poin bahasan:** • mengambil elemen di semua subalgebra; • menjaga sum dan bracket; • memperoleh subalgebra
- **Definisi & notasi:** Notasi lokal: Si subalgebras.
- **Rumus & prosedur:** 1) Untuk x, y∈∩Si, masing-masing Si memuat[x, y] dan semua linear combinations. 2) Maka intersection subalgebra; intersection seluruh candidates adalah generated subalgebra.
- **Contoh & latihan:** Generated subalgebra terdefinisi karena L kandidat. Di sl2(Q), ke dan kf masing-masing subalgebra satu dimension. Sum span(e, f) tidak closed karena[e, f]=h di luar. Generated subalgebra dari{e, f} harus menambah h, sehingga seluruh sl2.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-02C, B30-03A; Pemakai: B30-03C; Orientasi: Pemeriksaan Bab pada B30-03E; Catatan: Titik verifikasi Bab: [e, f]=h di luar span(e, f), maka S+T gagal closure.

</details>

<details>
<summary><strong>C. Generation dengan bracket words</strong></summary>

**Catatan:** Span saja belum tentu tertutup bracket.

**Brief:**
- **Tujuan:** Pembaca mampu mengiterasi penambahan brackets sampai rank span tidak bertambah dan memeriksa alasannya pada “Generation dengan bracket words”.
- **Poin bahasan:** • mulai span generator; • menambah brackets iteratif; • union tahap stabil di finite dimension
- **Definisi & notasi:** Notasi lokal: S0=span A, S_(n+1)=Sn+[Sn, Sn].
- **Rumus & prosedur:** 1) Mulai S0=span(A) dan bentuk S_(n+1)=S_n+span{[x, y]:x, y∈S_n}; hitung braket pada basis S_n lalu tambahkan hanya kolom yang menaikkan peringkat. 2) Ketika S_(n+1)=S_n pada L berdimensi hingga, ruang itu tertutup braket; induksi S_n⊆H untuk setiap subaljabar H yang memuat A membuktikan minimalitas hasil.
- **Contoh & latihan:** Dalam sl2, e dan f menghasilkan h lalu seluruh sl2.
- **Batas & asumsi:** L finite-dimensional agar iterasi subspace stabil; k=Q atau C untuk contoh.
- **Keterkaitan:** Alat: B30-02C, B30-03A, B30-03B; Pemakai: B30-03D; Orientasi: Pemeriksaan Bab pada B30-03E; Catatan: Titik verifikasi Bab: [e, f]=h di luar span(e, f), maka S+T gagal closure.

</details>

<details>
<summary><strong>D. Sum subalgebra dapat gagal</strong></summary>

**Catatan:** Span saja belum tentu tertutup bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “S, T tertutup bracket karena[e, e]=[f, f]=0” pada “Sum subalgebra dapat gagal”.
- **Poin bahasan:** • menghitung cross brackets dua subalgebras; • menunjukkan hasil di luar sum; • memberi witness
- **Definisi & notasi:** Notasi lokal: S=ke, T=kf di sl2.
- **Rumus & prosedur:** 1) S, T tertutup bracket karena[e, e]=[f, f]=0. 2) [e, f]=h di luar span(e, f), maka S+T gagal closure.
- **Contoh & latihan:** Qe dan Qf subalgebra sl2 tetapi span(e, f) bukan subalgebra.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-02C, B30-03A, B30-03C; Pemakai: —; Orientasi: Pemeriksaan Bab pada B30-03E; Catatan: Titik verifikasi Bab: [e, f]=h di luar span(e, f), maka S+T gagal closure.

</details>

<details>
<summary><strong>E. Subalgebra bukan ideal</strong></summary>

**Catatan:** Span saja belum tentu tertutup bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Internal bracket S nol sehingga S subalgebra” pada “Subalgebra bukan ideal”.
- **Poin bahasan:** • memeriksa bracket dengan elemen L di luar S; • membedakan closure internal; • memakai contoh
- **Definisi & notasi:** Notasi lokal: S=kh di sl2.
- **Rumus & prosedur:** 1) Internal bracket S nol sehingga S subalgebra. 2) [e, h]=−2e di luar kh, maka S bukan ideal.
- **Contoh & latihan:** Qh subalgebra sl2 tetapi[e, h]=−2e tidak di Qh.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-02C, B30-03A; Pemakai: B30-06E; Orientasi: Integrasi hasil dan batas Bab: Subalgebra dan generated subalgebra; Catatan: Titik verifikasi Bab: [e, f]=h di luar span(e, f), maka S+T gagal closure.

</details>

</details>

<details>
<summary><strong>Bab 4: Ideal dan operasi ideal</strong></summary>

**Catatan:** Ideal mensyaratkan bracket dengan seluruh algebra. Definisi Bab: I ideal bila[L, I]⊆I; center Z(L)={z:[z, L]=0}. Batas Bab: Semua linear spans dan sums di atas k yang tetap.

<details>
<summary><strong>A. Kernel sebagai ideal pendahuluan</strong></summary>

**Catatan:** Ideal mensyaratkan bracket dengan seluruh algebra.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk i∈I, x∈L, hitungφ[x, i]=[φx, 0]=0” pada “Kernel sebagai ideal pendahuluan”.
- **Poin bahasan:** • memeriksa φ([x, i])=[φx, 0]=0; • menutup kernel; • menyebut φ bracket-preserving
- **Definisi & notasi:** Notasi lokal: φ:L→M Lie hom, I=kerφ.
- **Rumus & prosedur:** 1) Untuk i∈I, x∈L, hitungφ[x, i]=[φx, 0]=0. 2) Jadi[x, i]∈I; linear kernel memberi closure addition/scalar.
- **Contoh & latihan:** Zero map memiliki kernel L. Pada Borel2 dengan[h, e]=e, derived ideal ke closed bracket dengan h dan e. Center solve[ah+be, h]=−be, [ah+be, e]=ae memberi a=b=0. Centralizer h=kh bukan ideal.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-03A; Pemakai: B30-04B, B30-04C, B30-04D, B30-04E, B30-06A, B30-06B, B30-06C, B30-06D, B30-06E; Orientasi: Pemeriksaan Bab pada B30-04E; Catatan: Titik verifikasi Bab: Jadi Z subspace dan[L, Z]=0⊆Z.

</details>

<details>
<summary><strong>B. Sum dan intersection ideal</strong></summary>

**Catatan:** Ideal mensyaratkan bracket dengan seluruh algebra.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan [x, i+j]=[x, i]+[x, j]∈I+J dan memeriksa alasannya pada “Sum dan intersection ideal”.
- **Poin bahasan:** • mengembangkan[x, i+j]; • memakai closure masing-masing; • membuktikan intersection ideal
- **Definisi & notasi:** Notasi lokal: I, J ideals.
- **Rumus & prosedur:** 1) Expand [x, i+j]=[x, i]+[x, j]∈I+J. 2) Untuk intersection, setiap[x, u] berada kedua ideals; ini membuktikan dua closures.
- **Contoh & latihan:** Sum dua ideals berbeda dari sum subalgebras umum.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-03A, B30-04A; Pemakai: —; Orientasi: Pemeriksaan Bab pada B30-04E; Catatan: Titik verifikasi Bab: Jadi Z subspace dan[L, Z]=0⊆Z.

</details>

<details>
<summary><strong>C. Derived algebra sebagai ideal</strong></summary>

**Catatan:** Ideal mensyaratkan bracket dengan seluruh algebra.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jacobi memberi [z, [x, y]]=[[z, x], y]+[x, [z, y]], keduanya dalam D” pada “Derived algebra sebagai ideal”.
- **Poin bahasan:** • mendefinisikan [L, L] sebagai span brackets; • memakai Jacobi untuk invariance; • membuktikan ideal
- **Definisi & notasi:** Notasi lokal: D=[L, L]=span{[x, y]}.
- **Rumus & prosedur:** 1) Jacobi memberi [z, [x, y]]=[[z, x], y]+[x, [z, y]], keduanya dalam D. 2) Extend linear ke generator span, sehingga[L, D]⊆D.
- **Contoh & latihan:** Untuk upper triangular2×2, [L, L]=Q E12. Pada Borel2 dengan[h, e]=e, derived ideal ke closed bracket dengan h dan e. Center solve[ah+be, h]=−be, [ah+be, e]=ae memberi a=b=0. Centralizer h=kh bukan ideal.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-03A, B30-04A; Pemakai: B30-09A, B30-09B, B30-09C, B30-09D, B30-09E; Orientasi: Pemeriksaan Bab pada B30-04E; Catatan: Titik verifikasi Bab: Jadi Z subspace dan[L, Z]=0⊆Z.

</details>

<details>
<summary><strong>D. Center ideal</strong></summary>

**Catatan:** Ideal mensyaratkan bracket dengan seluruh algebra.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk az+bw, bracket[x, az+bw]=a[x, z]+b[x, w]=0” pada “Center ideal”.
- **Poin bahasan:** • menghitung [x, z]=0; • menutup linear combination; • membedakan center dan centralizer
- **Definisi & notasi:** Notasi lokal: Z(L)={z:[x, z]=0 semua x}.
- **Rumus & prosedur:** 1) Untuk az+bw, bracket[x, az+bw]=a[x, z]+b[x, w]=0. 2) Jadi Z subspace dan[L, Z]=0⊆Z.
- **Contoh & latihan:** Z(gl2)=Q I melalui matrix units. Pada Borel2 dengan[h, e]=e, derived ideal ke closed bracket dengan h dan e. Center solve[ah+be, h]=−be, [ah+be, e]=ae memberi a=b=0. Centralizer h=kh bukan ideal.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-03A, B30-04A; Pemakai: B30-07C; Orientasi: Pemeriksaan Bab pada B30-04E; Catatan: Titik verifikasi Bab: Jadi Z subspace dan[L, Z]=0⊆Z.

</details>

<details>
<summary><strong>E. Centralizer subalgebra</strong></summary>

**Catatan:** Ideal mensyaratkan bracket dengan seluruh algebra.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jika x, y commute dengan s, Jacobi memberi [[x, y], s]=[x, [y, s]]−[y, [x, s]]=0” pada “Centralizer subalgebra”.
- **Poin bahasan:** • mendefinisikan C_L(S) yang commute dengan S; • Jacobi membuktikan closure; • tidak menyebutnya selalu ideal
- **Definisi & notasi:** Notasi lokal: C_L(S)={x:[x, s]=0 semua s∈S}.
- **Rumus & prosedur:** 1) Jika x, y commute dengan s, Jacobi memberi [[x, y], s]=[x, [y, s]]−[y, [x, s]]=0. 2) Jadi centralizer subalgebra; contoh C(h)=kh menunjukkan tidak selalu ideal.
- **Contoh & latihan:** Centralizer h di sl2 ialah Qh, bukan ideal.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-03A, B30-04A; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Ideal dan operasi ideal; Catatan: Titik verifikasi Bab: Jadi Z subspace dan[L, Z]=0⊆Z.

</details>

</details>

<details>
<summary><strong>Bab 5: Homomorfisme dan isomorfisme</strong></summary>

**Catatan:** Linear map harus menjaga bracket, tidak sekadar dimensi. Definisi Bab: φ:L→M linear, φ[x, y]=[φx, φy]; kernel, image dalam arti linear. Batas Bab: Identitas dan composition mengikuti map yang ditulis.

<details>
<summary><strong>A. Uji hom pada basis</strong></summary>

**Catatan:** Menjaga braket pada satu pasangan cukup di contoh basis dua elemen hanya setelah pasangan diagonal dan pembalikan ditangani.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan apakah suatu peta linear menjaga braket dengan pemeriksaan pada pasangan basis.
- **Poin bahasan:** • membandingkan φ[ei, ej] dan[φei, φej]; • memakai bilinearity untuk semua x, y; • mencari mismatch
- **Definisi & notasi:** Homomorfisme Lie ialah peta linear φ:L→M yang memenuhi φ([x, y])=[φ(x), φ(y)] untuk semua x, y. Bilinearitas kedua ruas memungkinkan pemeriksaan cukup pada basis. Notasi lokal: φ linear, L dan M Lie.
- **Rumus & prosedur:** 1) Uji φ[ei, ej]=[φei, φej] semua basis pairs. 2) Expand [x, y] bilinear untuk memperluas equality ke seluruh L.
- **Contoh & latihan:** Contoh: Dari algebra dua dimensi [h, e]=e, peta φ(h)=1, φ(e)=0 ke Q berbraket nol memenuhi φ[h, e]=0=[1, 0]. Latihan: Uji peta ψ(h)=0, ψ(e)=1 pada pasangan h, e dan tentukan apakah ia homomorfisme Lie.
- **Batas & asumsi:** Domain [h, e]=e atas Q dan kodomain abelian; linearitas φ diasumsikan atau diperiksa tersendiri.
- **Keterkaitan:** Alat: B30-01A; Pemakai: B30-05B, B30-05C, B30-05D, B30-05E, B30-06A, B30-06B, B30-06C, B30-06D, B30-06E, B30-07A, B30-07B, B30-07C, B30-07D, B30-07E, B30-12A, B30-12B, B30-12C, B30-12D, B30-12E, B30-14A, B30-14B, B30-14C, B30-14D, B30-14E; Orientasi: Penggunaan hasil: Menentukan apakah suatu peta linear menjaga braket dengan pemeriksaan pada pasangan basis. Selanjutnya, uji peta ψ(h)=0, ψ(e)=1 pada pasangan h, e dan tentukan apakah ia homomorfisme Lie; Catatan: Menjaga braket pada satu pasangan cukup di contoh basis dua elemen hanya setelah pasangan diagonal dan pembalikan ditangani.

</details>

<details>
<summary><strong>B. Image subalgebra</strong></summary>

**Catatan:** Citra tidak harus sama dengan kodomain walaupun setiap nilai basisnya telah ditentukan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan citra homomorfisme Lie merupakan subalgebra dan menghitungnya dari citra basis.
- **Poin bahasan:** • mengambil dua images; • bracket ialah image bracket; • menutup span
- **Definisi & notasi:** Citra φ adalah subruang {φ(x):x∈L} dalam kodomain. Karena [φ(x), φ(y)]=φ([x, y]), subruang ini tertutup terhadap braket kodomain. Notasi lokal: Imφ={φx:x∈L}.
- **Rumus & prosedur:** 1) Ambil u=φx, v=φy lalu[u, v]=φ[x, y]. 2) Hasil kembali di image; linearity juga menjaga subspace.
- **Contoh & latihan:** Contoh: Homomorfisme dari H ke Q² abelian yang mengirim x↦(1, 0), y↦(0, 1), z↦0 mempunyai citra seluruh Q² dan kernel Qz. Latihan: Ganti kodomain dengan Q³ melalui penyisipan dua koordinat pertama, lalu tentukan dimensi citra yang baru.
- **Batas & asumsi:** H berdimensi tiga dengan [x, y]=z; kodomain pada contoh mempunyai braket nol.
- **Keterkaitan:** Alat: B30-01A, B30-05A; Pemakai: B30-05C; Orientasi: Penggunaan hasil: Membuktikan citra homomorfisme Lie merupakan subalgebra dan menghitungnya dari citra basis. Selanjutnya, ganti kodomain dengan Q³ melalui penyisipan dua koordinat pertama, lalu tentukan dimensi citra yang baru; Catatan: Citra tidak harus sama dengan kodomain walaupun setiap nilai basisnya telah ditentukan.

</details>

<details>
<summary><strong>C. Injektif dan surjektif</strong></summary>

**Catatan:** Surjeksi tidak mengikuti dari kernel nol ketika dimensi domain lebih kecil daripada kodomain.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan kriteria injeksi dan surjeksi homomorfisme Lie melalui kernel serta citra linear.
- **Poin bahasan:** • memakai kernel nol untuk injeksi linear; • image=M untuk onto; • membedakan isomorphism dan nonzero map
- **Definisi & notasi:** Kernel homomorfisme ialah himpunan vektor yang dipetakan ke nol, sedangkan citra ialah subruang semua nilai peta. Injektif setara kernel nol dan surjektif setara citra memenuhi kodomain. Notasi lokal: kerφ dan Imφ.
- **Rumus & prosedur:** 1) Selesaikanφx=0 untuk menentukan kernel. 2) Kernel0 memberi injective dan rankφ=dim M memberi onto; kedua conditions bersama memberi isomorphism.
- **Contoh & latihan:** Contoh: Pada φ:Q²→Q abelian, φ(a, b)=a+b, kernel Q(1, −1) berdimensi satu dan citra Q sehingga φ surjektif tetapi tidak injektif. Latihan: Hitung kernel dan citra ψ:Q→Q², ψ(t)=(t, 2t), lalu klasifikasikan sifat injektif dan surjektifnya.
- **Batas & asumsi:** Semua algebra pada contoh abelian atas Q; dimensi hingga hanya diperlukan untuk penggunaan perhitungan rank-nullity.
- **Keterkaitan:** Alat: B30-01A, B30-05A, B30-05B; Pemakai: B30-05D; Orientasi: Penggunaan hasil: Memisahkan kriteria injeksi dan surjeksi homomorfisme Lie melalui kernel serta citra linear. Selanjutnya, hitung kernel dan citra ψ:Q→Q², ψ(t)=(t, 2t), lalu klasifikasikan sifat injektif dan surjektifnya; Catatan: Surjeksi tidak mengikuti dari kernel nol ketika dimensi domain lebih kecil daripada kodomain.

</details>

<details>
<summary><strong>D. Invers menjaga bracket</strong></summary>

**Catatan:** Bijeksi sebagai fungsi saja tidak cukup bila peta mula-mula belum terbukti menjaga braket.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan invers suatu homomorfisme Lie bijektif kembali menjaga braket.
- **Poin bahasan:** • menerapkan φ bijective pada desired identity; • memakai injectivity; • memperoleh inverse hom
- **Definisi & notasi:** Isomorfisme Lie adalah homomorfisme bijektif yang inversnya juga homomorfisme. Untuk peta bijektif φ, setiap pasangan u, v di kodomain mempunyai prapeta tunggal sehingga sifat braket dapat ditarik kembali. Notasi lokal: φ bijective Lie hom.
- **Rumus & prosedur:** 1) Untuk u=φx, v=φy, hitungφ⁻¹[u, v]=φ⁻¹φ[x, y]. 2) Hasil[x, y]=[φ⁻¹u, φ⁻¹v], jadi inverse menjaga bracket.
- **Contoh & latihan:** Contoh: Peta φ(h)=h, φ(e)=2e pada algebra [h, e]=e bijektif dan menjaga [h, 2e]=2e; inversnya mengirim e↦e/2. Latihan: Ganti faktor 2 dengan λ∈Q dan tentukan tepat nilai λ yang membuat peta itu isomorfisme Lie.
- **Batas & asumsi:** Field Q pada penskalaan e/2; λ harus tidak nol untuk invers linear pada keluarga latihan.
- **Keterkaitan:** Alat: B30-01A, B30-05A, B30-05C; Pemakai: B30-05E; Orientasi: Penggunaan hasil: Membuktikan invers suatu homomorfisme Lie bijektif kembali menjaga braket. Selanjutnya, ganti faktor 2 dengan λ∈Q dan tentukan tepat nilai λ yang membuat peta itu isomorfisme Lie; Catatan: Bijeksi sebagai fungsi saja tidak cukup bila peta mula-mula belum terbukti menjaga braket.

</details>

<details>
<summary><strong>E. Mengubah basis structure constants</strong></summary>

**Catatan:** Mengalikan kedua masukan tanpa mengubah koordinat keluaran menghasilkan konstanta struktur yang keliru.

**Brief:**
- **Tujuan:** Pembaca mampu mengubah konstanta struktur braket menggunakan transformasi yang konsisten pada dua masukan dan satu keluaran.
- **Poin bahasan:** • mengangkut bracket lewat P invertible; • menghitung constants baru; • menjaga Jacobi
- **Definisi & notasi:** Konstanta struktur cijr adalah koefisien [ei, ej]=Σr cijr er dalam basis tetap. Perubahan basis mengubah dua indeks masukan dan indeks keluaran secara berlawanan melalui peta invers. Notasi lokal: P basis-change invertible.
- **Rumus & prosedur:** 1) Tetapkan bracket baru[x, y]new=P⁻¹[Px, Py]old. 2) Nested Jacobi baru sama P⁻¹ kali Jacobi lama, sehingga nol; constants ditransformasikan dua input, satu output.
- **Contoh & latihan:** Contoh: Pada basis baru h′=h, e′=3e untuk [h, e]=e, diperoleh [h′, e′]=3e=e′ sehingga konstanta struktur tetap 1. Latihan: Gunakan h″=2h, e″=e dan hitung konstanta c dalam [h″, e″]=ce″, lalu cocokkan dengan transformasi basis.
- **Batas & asumsi:** Matriks perubahan basis harus invertibel; contoh di Q dengan basis h, e dan h′, e′ yang dibedakan.
- **Keterkaitan:** Alat: B30-01A, B30-05A, B30-05D; Pemakai: B30-13F; Orientasi: Penggunaan hasil: Mengubah konstanta struktur braket menggunakan transformasi yang konsisten pada dua masukan dan satu keluaran. Selanjutnya, gunakan h″=2h, e″=e dan hitung konstanta c dalam [h″, e″]=ce″, lalu cocokkan dengan transformasi basis; Catatan: Mengalikan kedua masukan tanpa mengubah koordinat keluaran menghasilkan konstanta struktur yang keliru.

</details>

</details>

<details>
<summary><strong>Bab 6: Quotient dan teorema isomorfisme</strong></summary>

**Catatan:** Ideal tepat syarat independensi wakil bracket quotient. Definisi Bab: I ideal, L/I vector quotient, [x+I, y+I]=[x, y]+I. Batas Bab: Subalgebra tanpa ideal tidak memberi quotient Lie umum.

<details>
<summary><strong>A. Bebas wakil quotient</strong></summary>

**Catatan:** Ideal tepat syarat independensi wakil bracket quotient.

**Brief:**
- **Tujuan:** Pembaca mampu mengganti wakil x+i, y+j; residual[i, y]+[x, j]+[i, j]∈I dan memeriksa alasannya pada “Bebas wakil quotient”.
- **Poin bahasan:** • mengganti x dengan x+i, y dengan y+j; • residual brackets berada I; • operasi well-defined
- **Definisi & notasi:** Notasi lokal: I ideal, [x+I, y+I].
- **Rumus & prosedur:** 1) Ganti wakil x+i, y+j; residual[i, y]+[x, j]+[i, j]∈I. 2) Maka kelas bracket bebas wakil dan projection menjaga bracket.
- **Contoh & latihan:** [x+i, y+j]−[x, y]=[i, y]+[x, j]+[i, j]. Quotient Borel2/ke mempunyai basis h+ke dan bracket nol. Map h+ke↦1 isomorphism dengan abelian Q. Sebaliknya quotient vector space oleh kh tidak memberi bracket bebas wakil karena[e, h]=−e di luar kh.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-04A, B30-05A; Pemakai: B30-06B, B30-06C, B30-06D, B30-06E, B30-18A, B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: Pemeriksaan Bab pada B30-06E; Catatan: Titik verifikasi Bab: Preimage ideal quotient mengandung I / q⁻¹(qJ)=J dan q(q⁻¹K)=K memberi inverse correspondence.

</details>

<details>
<summary><strong>B. Aksioma turun</strong></summary>

**Catatan:** Ideal tepat syarat independensi wakil bracket quotient.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Alternating turun karena[qx, qx]=q[x,x]=0” pada “Aksioma turun”.
- **Poin bahasan:** • menggunakan projection linear; • menurunkan alternating dan Jacobi; • menghindari pemilihan wakil khusus
- **Definisi & notasi:** Notasi lokal: q:L→L/I.
- **Rumus & prosedur:** 1) Alternating turun karena[qx, qx]=q[x,x]=0. 2) Jacobi quotient sama q dari Jacobi L, jadi nol oleh surjectivity q.
- **Contoh & latihan:** Quotient Heisenberg oleh center menjadi abelian2 dimensi.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-04A, B30-05A, B30-06A; Pemakai: B30-06C, B30-06D; Orientasi: Pemeriksaan Bab pada B30-06E; Catatan: Titik verifikasi Bab: Preimage ideal quotient mengandung I / q⁻¹(qJ)=J dan q(q⁻¹K)=K memberi inverse correspondence.

</details>

<details>
<summary><strong>C. First isomorphism Lie</strong></summary>

**Catatan:** Ideal tepat syarat independensi wakil bracket quotient.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan φ̄(x+kerφ)=φx; equality images tepat equality classes dan memeriksa alasannya pada “First isomorphism Lie”.
- **Poin bahasan:** • membentuk x+kerφ↦φx; • membuktikan bijeksi linear; • menjaga bracket
- **Definisi & notasi:** Notasi lokal: φ̄:L/kerφ→Imφ.
- **Rumus & prosedur:** 1) Tetapkan φ̄(x+kerφ)=φx; equality images tepat equality classes. 2) Map onto image dan injective, sertaφ̄[qx, qy]=[φx, φy].
- **Contoh & latihan:** gl2/sl2≅k abelian via trace pada char0. Quotient Borel2/ke mempunyai basis h+ke dan bracket nol. Map h+ke↦1 isomorphism dengan abelian Q. Sebaliknya quotient vector space oleh kh tidak memberi bracket bebas wakil karena[e, h]=−e di luar kh.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-04A, B30-05A, B30-06A, B30-06B; Pemakai: B30-06D, B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Pemeriksaan Bab pada B30-06E; Catatan: Titik verifikasi Bab: Preimage ideal quotient mengandung I / q⁻¹(qJ)=J dan q(q⁻¹K)=K memberi inverse correspondence.

</details>

<details>
<summary><strong>D. Correspondence ideal</strong></summary>

**Catatan:** Ideal tepat syarat independensi wakil bracket quotient.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “qJ ideal quotient karena[qx, qj]=q[x, j]∈qJ” pada “Correspondence ideal”.
- **Poin bahasan:** • memakai preimage ideal quotient; • memeriksa image ideal yang memuat I; • membuktikan inverse maps
- **Definisi & notasi:** Notasi lokal: J ideal L containing I.
- **Rumus & prosedur:** 1) qJ ideal quotient karena[qx, qj]=q[x, j]∈qJ. 2) Preimage ideal quotient mengandung I; q⁻¹(qJ)=J dan q(q⁻¹K)=K memberi inverse correspondence.
- **Contoh & latihan:** Ideals di L/I bersesuaian ideals L di atas I.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-04A, B30-05A, B30-06A, B30-06B, B30-06C; Pemakai: —; Orientasi: Pemeriksaan Bab pada B30-06E; Catatan: Titik verifikasi Bab: Preimage ideal quotient mengandung I / q⁻¹(qJ)=J dan q(q⁻¹K)=K memberi inverse correspondence.

</details>

<details>
<summary><strong>E. Mengapa Qh gagal quotient</strong></summary>

**Catatan:** Ideal tepat syarat independensi wakil bracket quotient.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Dalam vector quotient, S membuat h+S=0” pada “Mengapa Qh gagal quotient”.
- **Poin bahasan:** • menghitung perbedaan[e, h] saat h jadi wakil0; • hasil nonzero mod Qh; • menyimpulkan tidak well-defined
- **Definisi & notasi:** Notasi lokal: S=kh⊂sl2.
- **Rumus & prosedur:** 1) Dalam vector quotient, S membuat h+S=0. 2) Bracket memakai wakil h memberi [e, h]+S=−2e+S≠0, sedangkan wakil0 memberi 0; formula gagal.
- **Contoh & latihan:** sl2/Qh bukan quotient Lie dengan rumus biasa.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-03E, B30-04A, B30-05A, B30-06A; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Quotient dan teorema isomorfisme; Catatan: Titik verifikasi Bab: Preimage ideal quotient mengandung I / q⁻¹(qJ)=J dan q(q⁻¹K)=K memberi inverse correspondence.

</details>

</details>

<details>
<summary><strong>Bab 7: Adjoint dan pusat</strong></summary>

**Catatan:** Jacobi menjadi representasi internal pertama. Definisi Bab: ad_x:L→L, y↦[x, y]; End(L) memakai commutator. Batas Bab: Faithful iff Z(L)=0, bukan otomatis.

<details>
<summary><strong>A. Linearity adjoint</strong></summary>

**Catatan:** Jacobi menjadi representasi internal pertama.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi ad_(ax+by)(z)=a[x, z]+b[y, z] dan memeriksa alasannya pada “Linearity adjoint”.
- **Poin bahasan:** • memeriksa ad_(ax+by)=a ad_x+b ad_y; • menuliskan matrix dari bracket; • menentukan domain
- **Definisi & notasi:** Notasi lokal: ad_x(y)=[x, y].
- **Rumus & prosedur:** 1) Evaluasi ad_(ax+by)(z)=a[x, z]+b[y, z]. 2) Equality semua z memberi linearitas x↦ad_x; columns ad_h dibaca dari[h, e], [h, f], [h, h].
- **Contoh & latihan:** ad_h pada(e, f, h) ialah diag(2, −2, 0).
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-05A; Pemakai: B30-07B, B30-07C, B30-07D, B30-07E, B30-13A, B30-13B, B30-13C, B30-13D, B30-13E, B30-13F; Orientasi: Pemeriksaan Bab pada B30-07E; Catatan: Titik verifikasi Bab: [diag(di), Eij]=(di−dj)Eij memaksa semua di sama, sehingga X scalar.

</details>

<details>
<summary><strong>B. Homomorfisme adjoint</strong></summary>

**Catatan:** Jacobi menjadi representasi internal pertama.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi [ad_x, ad_y]z=[x, [y, z]]−[y, [x, z]] dan memeriksa alasannya pada “Homomorfisme adjoint”.
- **Poin bahasan:** • memakai Jacobi dalam bentuk derivation; • memperoleh [ad_x, ad_y]=ad_[x, y]; • menguji basis
- **Definisi & notasi:** Notasi lokal: ad:L→End(L).
- **Rumus & prosedur:** 1) Evaluasi [ad_x, ad_y]z=[x, [y, z]]−[y, [x, z]]. 2) Jacobi mereduksi hasil ke[[x, y], z]=ad_[x, y]z, sehingga ad Lie hom.
- **Contoh & latihan:** ad:[L, L] tidak berarti iterasi scalar. Pada Heisenberg H, ad_x(y)=z, ad_y(x)=−z, ad_z=0. Kernel adjoint kz dimension1, sehingga image dimension2. Compute commutator[ad_x, ad_y]=0=ad_z, sejalan hom identity.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-05A, B30-07A; Pemakai: B30-07C, B30-08A, B30-08B, B30-08C, B30-08D, B30-08E; Orientasi: Pemeriksaan Bab pada B30-07E; Catatan: Titik verifikasi Bab: [diag(di), Eij]=(di−dj)Eij memaksa semua di sama, sehingga X scalar.

</details>

<details>
<summary><strong>C. Kernel adjoint</strong></summary>

**Catatan:** Jacobi menjadi representasi internal pertama.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “ad_x=0 tepat ketika[x, y]=0 setiap y” pada “Kernel adjoint”.
- **Poin bahasan:** • menulis ad_x=0 iff[x, L]=0; • memperoleh ker ad=Z(L); • memakai isomorphism theorem
- **Definisi & notasi:** Notasi lokal: ker ad dan Z(L).
- **Rumus & prosedur:** 1) ad_x=0 tepat ketika[x, y]=0 setiap y. 2) Ini definisi center; first iso memberi L/Z(L)≅ad(L).
- **Contoh & latihan:** L/Z(L)≅ad(L). Pada Heisenberg H, ad_x(y)=z, ad_y(x)=−z, ad_z=0. Kernel adjoint kz dimension1, sehingga image dimension2. Compute commutator[ad_x, ad_y]=0=ad_z, sejalan hom identity.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-04D, B30-05A, B30-07A, B30-07B; Pemakai: B30-07D, B30-07E; Orientasi: Pemeriksaan Bab pada B30-07E; Catatan: Titik verifikasi Bab: [diag(di), Eij]=(di−dj)Eij memaksa semua di sama, sehingga X scalar.

</details>

<details>
<summary><strong>D. Center gln</strong></summary>

**Catatan:** Jacobi menjadi representasi internal pertama.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “[X, Eii]=0 memaksa seluruh entries off-diagonal X nol” pada “Center gln”.
- **Poin bahasan:** • memakai commute dengan diagonal matrix units; • memaksa off-diagonal nol; • memakai Eij untuk diagonal sama
- **Definisi & notasi:** Notasi lokal: X=(xij) commute semua Eij.
- **Rumus & prosedur:** 1) [X, Eii]=0 memaksa seluruh entries off-diagonal X nol. 2) [diag(di), Eij]=(di−dj)Eij memaksa semua di sama, sehingga X scalar.
- **Contoh & latihan:** Atas Q, Z(gl2)=Q I. Pada Heisenberg H, ad_x(y)=z, ad_y(x)=−z, ad_z=0. Kernel adjoint kz dimension1, sehingga image dimension2. Compute commutator[ad_x, ad_y]=0=ad_z, sejalan hom identity.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-05A, B30-07A, B30-07C; Pemakai: —; Orientasi: Pemeriksaan Bab pada B30-07E; Catatan: Titik verifikasi Bab: [diag(di), Eij]=(di−dj)Eij memaksa semua di sama, sehingga X scalar.

</details>

<details>
<summary><strong>E. Kasus adjoint nol</strong></summary>

**Catatan:** Jacobi menjadi representasi internal pertama.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk setiap x, y, hitung ad_x(y)=0” pada “Kasus adjoint nol”.
- **Poin bahasan:** • mengambil algebra abelian nonzero; • ad setiap elemen nol; • menjelaskan tidak faithful
- **Definisi & notasi:** Notasi lokal: L abelian nonzero.
- **Rumus & prosedur:** 1) Untuk setiap x, y, hitung ad_x(y)=0. 2) Kernel ad seluruh L, sehingga adjoint tidak injective walau L mempunyai representasi faithful lain.
- **Contoh & latihan:** Abelian1 dimensi dapat punya representasi faithful berbeda dari ad.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-05A, B30-07A, B30-07C; Pemakai: B30-14B; Orientasi: Integrasi hasil dan batas Bab: Adjoint dan pusat; Catatan: Titik verifikasi Bab: [diag(di), Eij]=(di−dj)Eij memaksa semua di sama, sehingga X scalar.

</details>

</details>

<details>
<summary><strong>Bab 8: Derivasi Lie sebagai algebra</strong></summary>

**Catatan:** Leibniz bracket adalah identitas aljabar, tanpa limit kalkulus. Definisi Bab: D∈End(L), D[x, y]=[Dx, y]+[x, Dy]; Der(L) ruang derivasi, ad(L) inner derivations. Batas Bab: Tidak mengklaim setiap derivasi inner.

<details>
<summary><strong>A. Uji derivasi basis</strong></summary>

**Catatan:** Leibniz bracket adalah identitas aljabar, tanpa limit kalkulus.

**Brief:**
- **Tujuan:** Pembaca mampu mensubstitusikan entries D ke equality D[ei, ej]=[Dei, ej]+[ei, Dej] dan memeriksa alasannya pada “Uji derivasi basis”.
- **Poin bahasan:** • memasukkan bracket basis; • memperoleh equations linear entries D; • memakai bilinearity
- **Definisi & notasi:** Notasi lokal: D matrix unknown, D[ei, ej].
- **Rumus & prosedur:** 1) Substitusi entries D ke equality D[ei, ej]=[Dei, ej]+[ei, Dej]. 2) Selesaikan linear equations entries; bilinearity menjamin cukup basis pairs.
- **Contoh & latihan:** Pada algebra abelian semua End(L) derivations. Di H, diagonal D(x)=x, D(y)=2y, D(z)=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Karena image setiap inner derivation contained kz, D bukan inner. Uji pasangan lain yang bracket-nya0.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-07B; Pemakai: B30-08B, B30-08C, B30-08D, B30-08E; Orientasi: Pemeriksaan Bab pada B30-08E; Catatan: Titik verifikasi Bab: Leibniz mengubah hasil menjadi[Dx, y]=ad_Dx(y), maka inner derivations ideal.

</details>

<details>
<summary><strong>B. Komutator dua derivasi</strong></summary>

**Catatan:** Leibniz bracket adalah identitas aljabar, tanpa limit kalkulus.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan DE[x, y] dan ED[x, y] dua kali Leibniz dan memeriksa alasannya pada “Komutator dua derivasi”.
- **Poin bahasan:** • mengembangkan DE[x, y] dan ED[x, y]; • membatalkan mixed terms; • memperoleh [D, E] derivation
- **Definisi & notasi:** Notasi lokal: D, E∈Der(L).
- **Rumus & prosedur:** 1) Expand DE[x, y] dan ED[x, y] dua kali Leibniz. 2) Mixed terms cancel sehingga[D, E][x, y]=[[D, E]x, y]+[x, [D, E]y].
- **Contoh & latihan:** Der(L) Lie subalgebra End(L). Di H, diagonal D(x)=x, D(y)=2y, D(z)=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Karena image setiap inner derivation contained kz, D bukan inner. Uji pasangan lain yang bracket-nya0.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-07B, B30-08A; Pemakai: B30-08D; Orientasi: Pemeriksaan Bab pada B30-08E; Catatan: Titik verifikasi Bab: Leibniz mengubah hasil menjadi[Dx, y]=ad_Dx(y), maka inner derivations ideal.

</details>

<details>
<summary><strong>C. Inner sebagai derivasi</strong></summary>

**Catatan:** Leibniz bracket adalah identitas aljabar, tanpa limit kalkulus.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jacobi memberi [x, [y, z]]=[[x, y], z]+[y, [x, z]]” pada “Inner sebagai derivasi”.
- **Poin bahasan:** • menerapkan Jacobi untuk ad_x; • menunjukkan linear image; • membedakan x dan operator
- **Definisi & notasi:** Notasi lokal: ad_x bracket operator.
- **Rumus & prosedur:** 1) Jacobi memberi [x, [y, z]]=[[x, y], z]+[y, [x, z]]. 2) Ini persis Leibniz ad_x; substitusi y=f dalam sl2 memberi ad_e(f)=h.
- **Contoh & latihan:** ad_e(f)=h. Di H, diagonal D(x)=x, D(y)=2y, D(z)=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Karena image setiap inner derivation contained kz, D bukan inner. Uji pasangan lain yang bracket-nya0.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-07B, B30-08A; Pemakai: B30-08D, B30-08E; Orientasi: Pemeriksaan Bab pada B30-08E; Catatan: Titik verifikasi Bab: Leibniz mengubah hasil menjadi[Dx, y]=ad_Dx(y), maka inner derivations ideal.

</details>

<details>
<summary><strong>D. Inner ideal di Der</strong></summary>

**Catatan:** Mengetahui ad(L) subalgebra saja belum membuktikan ia ideal dalam Der(L).

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan inner derivations membentuk ideal dalam algebra semua derivations.
- **Poin bahasan:** • menghitung commutator[D, ad_x](y); • memakai Leibniz; • memperoleh ad_(Dx)(y)
- **Definisi & notasi:** Inner derivation ad_x mengirim y ke [x, y]. Untuk D derivation, aturan Leibniz memberi [D, ad_x]=ad_(Dx), sehingga komutator dua jenis operator tetap inner. Notasi lokal: D∈Der(L), [D, ad_x].
- **Rumus & prosedur:** 1) Evaluasi pada y:D[x, y]−[x, Dy]. 2) Leibniz mengubah hasil menjadi[Dx, y]=ad_Dx(y), maka inner derivations ideal.
- **Contoh & latihan:** Contoh: Pada H, derivasi diagonal D(x)=x, D(y)=y, D(z)=2z memenuhi [D, ad_x](y)=Dz−[x, Dy]=z=ad_Dx(y). Latihan: Verifikasi persamaan [D, ad_x]=ad_Dx pada basis x, y, z dan simpulkan ketertutupan ad(H) terhadap komutator dengan D.
- **Batas & asumsi:** Braket pada Der(L) adalah komutator operator; D harus derivation sebelum aturan Leibniz digunakan.
- **Keterkaitan:** Alat: B30-07B, B30-08A, B30-08B, B30-08C; Pemakai: B30-08E; Orientasi: Penggunaan hasil: Membuktikan inner derivations membentuk ideal dalam algebra semua derivations. Selanjutnya, verifikasi persamaan [D, ad_x]=ad_Dx pada basis x, y, z dan simpulkan ketertutupan ad(H) terhadap komutator dengan D; Catatan: Mengetahui ad(L) subalgebra saja belum membuktikan ia ideal dalam Der(L).

</details>

<details>
<summary><strong>E. Outer derivation konkret</strong></summary>

**Catatan:** Kegagalan suatu derivation menjadi inner tidak berarti ia gagal memenuhi Leibniz.

**Brief:**
- **Tujuan:** Pembaca mampu menghasilkan derivation bukan inner dengan menghitung kedua ruang operator pada algebra abelian.
- **Poin bahasan:** • memakai abelian line; • semua ad nol; • memilih identity derivation nonzero
- **Definisi & notasi:** Outer derivation adalah derivation yang tidak berada di ad(L). Jika L abelian, semua operator linear memenuhi aturan derivation karena kedua sisi identitasnya nol, sedangkan ad(L)=0. Notasi lokal: L=k abelian, D=id.
- **Rumus & prosedur:** 1) Kedua sisi Leibniz nol untuk semua input, so D derivation. 2) Semua ad_x=0 tetapi id≠0, sehingga D bukan inner.
- **Contoh & latihan:** Contoh: Pada Lie abelian Q satu dimensi, D=id memenuhi Leibniz karena semua braket nol tetapi setiap ad_x=0 sehingga D outer. Latihan: Klasifikasikan seluruh derivations pada Q² abelian dan tentukan subruang inner derivations-nya.
- **Batas & asumsi:** Contoh algebra abelian nonzero; nol operator sendiri bukan outer karena termasuk ad(L).
- **Keterkaitan:** Alat: B30-07B, B30-08A, B30-08C, B30-08D; Pemakai: B30-19D; Orientasi: Penggunaan hasil: Menghasilkan derivation bukan inner dengan menghitung kedua ruang operator pada algebra abelian. Selanjutnya, klasifikasikan seluruh derivations pada Q² abelian dan tentukan subruang inner derivations-nya; Catatan: Kegagalan suatu derivation menjadi inner tidak berarti ia gagal memenuhi Leibniz.

</details>

</details>

<details>
<summary><strong>Bab 9: Seri turunan</strong></summary>

**Catatan:** Solvable diukur derived series, bukan lower central series. Definisi Bab: L^(0)=L, L^(r+1)=[L^(r), L^(r)]; bracket subspaces berarti span. Batas Bab: Derived length dicatat dari index tahap nol pertama.

<details>
<summary><strong>A. Derived series menurun</strong></summary>

**Catatan:** Solvable diukur derived series, bukan lower central series.

**Brief:**
- **Tujuan:** Pembaca mampu memulai L^(0)=L dan gunakan derived ideal closure dan memeriksa alasannya pada “Derived series menurun”.
- **Poin bahasan:** • memakai ideal derived sebelumnya; • membuktikan nested sequence; • menghitung contoh abelian
- **Definisi & notasi:** Notasi lokal: L^(r+1)=[L^(r), L^(r)].
- **Rumus & prosedur:** 1) Mulai L^(0)=L dan gunakan derived ideal closure. 2) Karena tiap term subalgebra, bracket-nya term berikut berada di term sebelumnya, sehingga series menurun.
- **Contoh & latihan:** L abelian nonzero punya L^(1)=0, length1. Borel2 mempunyai L′=ke, L″=0, derived length2. Pada sl2(Q), e=[h, e]/2, f=−[h, f]/2, h=[e, f], jadi L′=L dan derived series tidak mencapai0. Dua computations memisahkan solvable dari perfect.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-04C; Pemakai: B30-09B, B30-09C, B30-09D, B30-09E, B30-10A, B30-10B, B30-10C, B30-10D, B30-10E; Orientasi: Pemeriksaan Bab pada B30-09E; Catatan: Titik verifikasi Bab: Turunkan a kali lagi:L^(a+b)⊆I^(a)=0.

</details>

<details>
<summary><strong>B. Borel dua dimensi</strong></summary>

**Catatan:** Solvable diukur derived series, bukan lower central series.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Semua brackets linear combination e dan[h, e]=e menjamin L′=ke” pada “Borel dua dimensi”.
- **Poin bahasan:** • memakai basis h, e dengan[h, e]=e; • menghitung derived=ke lalu0; • menyatakan length2
- **Definisi & notasi:** Notasi lokal: L=span(h, e), [h, e]=e.
- **Rumus & prosedur:** 1) Semua brackets linear combination e dan[h, e]=e menjamin L′=ke. 2) Karena [e, e]=0, L″=0 dan L tidak abelian, length2.
- **Contoh & latihan:** Representasi h=diag(1, 0), e=E12. Borel2 mempunyai L′=ke, L″=0, derived length2. Pada sl2(Q), e=[h, e]/2, f=−[h, f]/2, h=[e, f], jadi L′=L dan derived series tidak mencapai0. Dua computations memisahkan solvable dari perfect.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-04C, B30-09A; Pemakai: B30-09C; Orientasi: Pemeriksaan Bab pada B30-09E; Catatan: Titik verifikasi Bab: Turunkan a kali lagi:L^(a+b)⊆I^(a)=0.

</details>

<details>
<summary><strong>C. Subalgebra dan quotient solvable</strong></summary>

**Catatan:** Solvable diukur derived series, bukan lower central series.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Induksi brackets memberi S^(r)⊆L^(r) dan q(L^(r))=(L/I)^(r)” pada “Subalgebra dan quotient solvable”.
- **Poin bahasan:** • membandingkan derived terms inklusi dan projection; • memakai termination; • membuktikan inheritance
- **Definisi & notasi:** Notasi lokal: S≤L, q:L→L/I.
- **Rumus & prosedur:** 1) Induksi brackets memberi S^(r)⊆L^(r) dan q(L^(r))=(L/I)^(r). 2) Jika L^(m)=0, kedua projected/subseries juga nol pada m.
- **Contoh & latihan:** Tidak memerlukan classification Lie algebras. Borel2 mempunyai L′=ke, L″=0, derived length2. Pada sl2(Q), e=[h, e]/2, f=−[h, f]/2, h=[e, f], jadi L′=L dan derived series tidak mencapai0. Dua computations memisahkan solvable dari perfect.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-04C, B30-09A, B30-09B; Pemakai: B30-09D; Orientasi: Pemeriksaan Bab pada B30-09E; Catatan: Titik verifikasi Bab: Turunkan a kali lagi:L^(a+b)⊆I^(a)=0.

</details>

<details>
<summary><strong>D. Extension solvable</strong></summary>

**Catatan:** Solvable diukur derived series, bukan lower central series.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “q(L^(b))=0 memberi L^(b)⊆I” pada “Extension solvable”.
- **Poin bahasan:** • bila I dan L/I solvable, maka satu derived term L berada I; • iterasi derived I; • mendapat bound length sum
- **Definisi & notasi:** Notasi lokal: I solvable length a, L/I length b.
- **Rumus & prosedur:** 1) q(L^(b))=0 memberi L^(b)⊆I. 2) Turunkan a kali lagi:L^(a+b)⊆I^(a)=0.
- **Contoh & latihan:** Normality analog grup tidak dipakai sebagai pengganti proof.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-04C, B30-09A, B30-09C; Pemakai: —; Orientasi: Pemeriksaan Bab pada B30-09E; Catatan: Titik verifikasi Bab: Turunkan a kali lagi:L^(a+b)⊆I^(a)=0.

</details>

<details>
<summary><strong>E. Perfect bukan solvable</strong></summary>

**Catatan:** Kesamaan satu tahap turunan dengan L perlu dilanjutkan induksi, bukan dianggap termination.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan perfect Lie algebra nonzero tidak solvable dengan menghitung seri turunannya.
- **Poin bahasan:** • mengenali[L, L]=L nonzero; • series konstan; • memberi contoh sl2 char0
- **Definisi & notasi:** Algebra perfect berarti [L, L]=L, sedangkan solvable berarti iterasi L^(r+1)=[L^(r), L^(r)] akhirnya nol. Jika L perfect nonzero, induksi mempertahankan semua tahap sama L. Notasi lokal: L=sl2 pada characteristic0.
- **Rumus & prosedur:** 1) Relasi e=[h, e]/2, f=−[h, f]/2, h=[e, f] memberi [L, L]=L. 2) Derived terms tetap L≠0 sehingga tidak solvable.
- **Contoh & latihan:** Contoh: Pada sl2(Q), rumus e=[h, e]/2, f=−[h, f]/2, h=[e, f] menunjukkan seluruh basis berada di [L, L], sehingga seri turunan tetap L. Latihan: Gunakan tiga relasi itu untuk membuktikan tidak ada tahap derived series yang nol dan tentukan apakah L solvable.
- **Batas & asumsi:** sl2 atas Q pada contoh dan division 2 sah; algebra nol dikecualikan dari implikasi non-solvable.
- **Keterkaitan:** Alat: B30-04C, B30-09A; Pemakai: B30-14D; Orientasi: Penggunaan hasil: Menunjukkan perfect Lie algebra nonzero tidak solvable dengan menghitung seri turunannya. Selanjutnya, gunakan tiga relasi itu untuk membuktikan tidak ada tahap derived series yang nol dan tentukan apakah L solvable; Catatan: Kesamaan satu tahap turunan dengan L perlu dilanjutkan induksi, bukan dianggap termination.

</details>

</details>

<details>
<summary><strong>Bab 10: Lower central dan nilpotency</strong></summary>

**Catatan:** Bracket selalu dengan L, membedakan nilpotent dari solvable. Definisi Bab: γ1=L, γ_(r+1)=[L, γr]; class c bila γ_(c+1)=0, γc≠0. Batas Bab: Algebra nol diberi class0 secara konvensi.

<details>
<summary><strong>A. Ideal lower central</strong></summary>

**Catatan:** Bracket selalu dengan L, membedakan nilpotent dari solvable.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jacobi menjaga ideal property saat γr ideal” pada “Ideal lower central”.
- **Poin bahasan:** • memakai Jacobi untuk bracket subspaces; • membuktikan γr ideals; • menutup sequence
- **Definisi & notasi:** Notasi lokal: γ1=L, γ_(r+1)=[L, γr].
- **Rumus & prosedur:** 1) Jacobi menjaga ideal property saat γr ideal. 2) Induksi memberi γr ideals dan γ_(r+1)⊆γr.
- **Contoh & latihan:** Abelian nonzero class1. Pada strictly upper triangular3×3, bracket[E12, E23]=E13 dan E13 central. Lower central dimensions3, 1, 0 memberi class2. Pada Borel2, γ2=ke =γ3, sehingga solvable tetapi tidak nilpotent.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-09A; Pemakai: B30-10B, B30-10C, B30-10D, B30-10E, B30-11A, B30-11B, B30-11C, B30-11D, B30-11E; Orientasi: Pemeriksaan Bab pada B30-10E; Catatan: Titik verifikasi Bab: Karena [L, γc]=0, z commute dengan seluruh L, sehingga center nonzero.

</details>

<details>
<summary><strong>B. Nilpotent mengimplikasikan solvable</strong></summary>

**Catatan:** Bracket selalu dengan L, membedakan nilpotent dari solvable.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Base r=0 ialah L=γ1” pada “Nilpotent mengimplikasikan solvable”.
- **Poin bahasan:** • membuktikan L^(r)⊆γ_(r+1) via induction; • memakai termination lower central; • tidak perlu bound optimal
- **Definisi & notasi:** Notasi lokal: L^(r)⊆γ_(r+1).
- **Rumus & prosedur:** 1) Base r=0 ialah L=γ1. 2) Jika inclusion berlaku, bracket dua members L^(r) berada[L, γ_(r+1)]=γ_(r+2); termination γ memaksa derived termination.
- **Contoh & latihan:** Heisenberg class2 juga solvable. Pada strictly upper triangular3×3, bracket[E12, E23]=E13 dan E13 central. Lower central dimensions3, 1, 0 memberi class2. Pada Borel2, γ2=ke =γ3, sehingga solvable tetapi tidak nilpotent.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-09A, B30-10A; Pemakai: B30-10C, B30-10E; Orientasi: Pemeriksaan Bab pada B30-10E; Catatan: Titik verifikasi Bab: Karena [L, γc]=0, z commute dengan seluruh L, sehingga center nonzero.

</details>

<details>
<summary><strong>C. Solvable tidak nilpotent</strong></summary>

**Catatan:** Bracket selalu dengan L, membedakan nilpotent dari solvable.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung γ2=ke dan memeriksa alasannya pada “Solvable tidak nilpotent”.
- **Poin bahasan:** • memakai [h, e]=e; • lower central γ2=ke dan γr=ke selanjutnya; • derived tetap terminates
- **Definisi & notasi:** Notasi lokal: Borel2[h, e]=e.
- **Rumus & prosedur:** 1) Hitung γ2=ke. 2) Karena [L, ke]=ke, semua γr untuk r≥2 tetap ke≠0; ini tidak nilpotent meski derived length2.
- **Contoh & latihan:** Borel2 menjadi certificate pemisahan. Pada strictly upper triangular3×3, bracket[E12, E23]=E13 dan E13 central. Lower central dimensions3, 1, 0 memberi class2. Pada Borel2, γ2=ke =γ3, sehingga solvable tetapi tidak nilpotent.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-09A, B30-10A, B30-10B; Pemakai: B30-19B; Orientasi: Pemeriksaan Bab pada B30-10E; Catatan: Titik verifikasi Bab: Karena [L, γc]=0, z commute dengan seluruh L, sehingga center nonzero.

</details>

<details>
<summary><strong>D. Center algebra nilpotent</strong></summary>

**Catatan:** Bracket selalu dengan L, membedakan nilpotent dari solvable.

**Brief:**
- **Tujuan:** Pembaca mampu memilih 0≠z∈γc dan memeriksa alasannya pada “Center algebra nilpotent”.
- **Poin bahasan:** • mengambil γc terakhir nonzero; • [L, γc]=0; • menaruh γc di center
- **Definisi & notasi:** Notasi lokal: γc≠0, γ_(c+1)=0.
- **Rumus & prosedur:** 1) Ambil 0≠z∈γc. 2) Karena [L, γc]=0, z commute dengan seluruh L, sehingga center nonzero.
- **Contoh & latihan:** Nonzero nilpotent finite class pasti center nonzero.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-09A, B30-10A; Pemakai: —; Orientasi: Pemeriksaan Bab pada B30-10E; Catatan: Titik verifikasi Bab: Karena [L, γc]=0, z commute dengan seluruh L, sehingga center nonzero.

</details>

<details>
<summary><strong>E. Upper triangular ketat</strong></summary>

**Catatan:** Mengambil semua matriks segitiga atas termasuk diagonal tidak memberi contoh nilpotent yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kelas nilpotensi matriks segitiga atas ketat melalui jarak superdiagonal.
- **Poin bahasan:** • memakai superdiagonal distance products; • bracket menaikkan distance; • memperoleh nilpotency bound n−1
- **Definisi & notasi:** Algebra strictly upper triangular memuat matriks yang nol pada dan di bawah diagonal utama. Perkalian matriks menambah jarak minimum superdiagonal sehingga braket berulang akhirnya lenyap. Notasi lokal: Un strictly upper triangular n×n.
- **Rumus & prosedur:** 1) Product entries pada superdiagonal distance≥r dan≥s berada distance≥r+s. 2) Iterasi brackets memberi γr distance≥r; γn=0 dan chain matrix units memberi class n−1 untuk n≥2.
- **Contoh & latihan:** Contoh: Pada matriks strictly upper triangular tiga kali tiga, [E12, E23]=E13 dan E13 sentral sehingga γ2=QE13, γ3=0. Latihan: Untuk ukuran empat, cari braket bersarang nonzero yang menghasilkan E14 dan jelaskan mengapa γ4=0.
- **Batas & asumsi:** Ukuran n finite dan n≥2 untuk klaim kelas n−1; braket adalah komutator atas Q.
- **Keterkaitan:** Alat: B30-09A, B30-10A, B30-10B; Pemakai: —; Orientasi: Penggunaan hasil: Menentukan kelas nilpotensi matriks segitiga atas ketat melalui jarak superdiagonal. Selanjutnya, untuk ukuran empat, cari braket bersarang nonzero yang menghasilkan E14 dan jelaskan mengapa γ4=0; Catatan: Mengambil semua matriks segitiga atas termasuk diagonal tidak memberi contoh nilpotent yang sama.

</details>

</details>

<details>
<summary><strong>Bab 11: Heisenberg sebagai contoh lengkap</strong></summary>

**Catatan:** Satu central bracket memberi quotient, center dan derivasi yang terukur. Definisi Bab: H basis x, y, z, [x, y]=z, [x, z]=[y, z]=0 atas Q. Batas Bab: H berdimensi3, bukan grup Heisenberg atau manifold.

<details>
<summary><strong>A. Jacobi Heisenberg</strong></summary>

**Catatan:** Memeriksa satu triple saja tidak menggantikan alasan umum bahwa setiap braket dalam sentral.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan identitas Jacobi Heisenberg dari citra braket yang seluruhnya berada pada garis sentral.
- **Poin bahasan:** • inner bracket selalu kelipatan z; • outer bracket nol; • Jacobi terpenuhi
- **Definisi & notasi:** Algebra Heisenberg H mempunyai basis x, y, z dengan [x, y]=z dan braket yang melibatkan z nol. Semua braket pasangan vektor terletak pada Qz dan setiap braket bersarang lenyap. Notasi lokal: H span(x, y, z), [x, y]=z central.
- **Rumus & prosedur:** 1) Untuk u=ax+by+cz dan v=dx+ey+fz di H, hitung [u, v]=(ae−bd)z menggunakan [x, y]=z dan [x, z]=[y, z]=0 sehingga citra semua braket berada di Qz. 2) Untuk setiap w, gunakan [w, z]=0 agar [w, [u, v]]=0; ketiga suku [u, [v, w]]+[v, [w, u]]+[w, [u, v]] masing-masing nol sehingga Jacobi berlaku untuk seluruh masukan.
- **Contoh & latihan:** Contoh: Dalam H dengan [x, y]=z dan z sentral, suku Jacobi [x, [y, x]]=[x, −z]=0 dan dua suku siklik lainnya juga nol. Latihan: Hitung Jacobi pada triple (x+y, y+z, x+z) melalui sentralitas semua braket dalam.
- **Batas & asumsi:** H atas Q; braket didefinisikan bilinear dan alternating sebelum Jacobi diperiksa.
- **Keterkaitan:** Alat: B30-02C, B30-10A; Pemakai: B30-11B, B30-11C, B30-11D, B30-11E; Orientasi: Penggunaan hasil: Membuktikan identitas Jacobi Heisenberg dari citra braket yang seluruhnya berada pada garis sentral. Selanjutnya, hitung Jacobi pada triple (x+y, y+z, x+z) melalui sentralitas semua braket dalam; Catatan: Memeriksa satu triple saja tidak menggantikan alasan umum bahwa setiap braket dalam sentral.

</details>

<details>
<summary><strong>B. Center dan derived H</strong></summary>

**Catatan:** Pusat hasil bagi dapat lebih besar daripada citra pusat algebra asal.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung pusat dan algebra turunan Heisenberg serta membedakan keduanya dari pusat hasil bagi.
- **Poin bahasan:** • menghitung [ax+by+cz, x] dan[y]; • memaksa a=b=0; • memperoleh Z(H)=[H, H]=Qz
- **Definisi & notasi:** Pusat Z(H) memuat vektor yang berbraket nol dengan setiap anggota H. Algebra turunan [H, H] adalah rentang linear seluruh braket, yang pada H sama dengan garis Qz. Notasi lokal: v=ax+by+cz di H.
- **Rumus & prosedur:** 1) Hitung [v, x]=−bz dan[v, y]=az. 2) Center memaksa a=b=0; semua brackets span z, memberi Z(H)=H′=kz.
- **Contoh & latihan:** Contoh: Untuk v=ax+by+cz, persamaan [v, x]=−bz dan [v, y]=az memberi Z(H)=Qz sedangkan [H, H]=Qz. Latihan: Tentukan pusat H/Qz dan bandingkan dimensinya dengan dimensi citra pusat H pada hasil bagi itu.
- **Batas & asumsi:** Koefisien a, b, c di Q; equality pusat dan turunan merupakan sifat khusus H, bukan identitas umum Lie.
- **Keterkaitan:** Alat: B30-02C, B30-10A, B30-11A; Pemakai: B30-11C, B30-11D, B30-11E, B30-12A, B30-12B, B30-12C, B30-12D, B30-12E, B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Penggunaan hasil: Menghitung pusat dan algebra turunan Heisenberg serta membedakan keduanya dari pusat hasil bagi. Selanjutnya, tentukan pusat H/Qz dan bandingkan dimensinya dengan dimensi citra pusat H pada hasil bagi itu; Catatan: Pusat hasil bagi dapat lebih besar daripada citra pusat algebra asal.

</details>

<details>
<summary><strong>C. Nilpotency H</strong></summary>

**Catatan:** Menuliskan γ3=0 tanpa γ2≠0 hanya memberi batas atas kelas nilpotensi.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kelas nilpotensi Heisenberg melalui seri pusat bawah beserta saksi tahap terakhir yang tidak nol.
- **Poin bahasan:** • menghitung γ2=Qz, γ3=0; • memeriksa γ2 nonzero; • nilpotency class2
- **Definisi & notasi:** Seri pusat bawah didefinisikan γ1=L dan γ_(r+1)=[L, γr]. Kelas nilpotensi c berarti γc≠0 tetapi γ_(c+1)=0, bukan sekadar adanya satu suku nol. Notasi lokal: γ2(H)=kz.
- **Rumus & prosedur:** 1) [x, y]=z menunjukkan γ2 nonzero. 2) Karena [L, z]=0, γ3=0 sehingga nilpotency class2.
- **Contoh & latihan:** Contoh: Seri pusat bawah H memberikan γ1=H, γ2=Qz, γ3=0 sehingga kelas nilpotensi tepat 2 karena z≠0. Latihan: Bandingkan seri itu dengan algebra abelian tiga dimensi dan tentukan tahap nol pertamanya.
- **Batas & asumsi:** Algebra contoh H tidak nol dan z basis nonzero; konvensi kelas nol hanya untuk algebra nol.
- **Keterkaitan:** Alat: B30-02C, B30-10A, B30-11A, B30-11B; Pemakai: B30-19A; Orientasi: Penggunaan hasil: Menentukan kelas nilpotensi Heisenberg melalui seri pusat bawah beserta saksi tahap terakhir yang tidak nol. Selanjutnya, bandingkan seri itu dengan algebra abelian tiga dimensi dan tentukan tahap nol pertamanya; Catatan: Menuliskan γ3=0 tanpa γ2≠0 hanya memberi batas atas kelas nilpotensi.

</details>

<details>
<summary><strong>D. Ideal Heisenberg</strong></summary>

**Catatan:** Garis Qx tertutup terhadap braket internal tetapi gagal menjadi ideal karena [y, x]=−z.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa syarat ideal Heisenberg dengan braket terhadap seluruh basis algebra.
- **Poin bahasan:** • menguji span(x, z); • bracket L masuk Qz; • quotient satu dimensi abelian
- **Definisi & notasi:** Ideal Lie I adalah subruang yang memenuhi [H, I]⊆I. Syarat ini lebih kuat daripada ketertutupan [I, I]⊆I untuk subalgebra dan membuat operasi hasil bagi bebas wakil. Notasi lokal: I=span(x, z) di H.
- **Rumus & prosedur:** 1) [y, x]=−z, [x, x]=[z, x]=0 dan brackets dengan z nol. 2) Jadi[L, I]⊆I; quotient dimension1 mempunyai bracket nol.
- **Contoh & latihan:** Contoh: Subruang I=Qx+Qz di H memenuhi [y, x]=−z∈I dan [H, z]=0 sehingga ideal; hasil bagi H/I berdimensi satu. Latihan: Tentukan apakah garis Qx sendiri ideal, dengan menggunakan braketnya terhadap y sebagai saksi.
- **Batas & asumsi:** I pada contoh subruang atas Q; pemeriksaan meliputi x, y, z dari H, bukan hanya basis I.
- **Keterkaitan:** Alat: B30-02C, B30-10A, B30-11A, B30-11B; Pemakai: B30-18B; Orientasi: Penggunaan hasil: Memeriksa syarat ideal Heisenberg dengan braket terhadap seluruh basis algebra. Selanjutnya, tentukan apakah garis Qx sendiri ideal, dengan menggunakan braketnya terhadap y sebagai saksi; Catatan: Garis Qx tertutup terhadap braket internal tetapi gagal menjadi ideal karena [y, x]=−z.

</details>

<details>
<summary><strong>E. Derivasi diagonal H</strong></summary>

**Catatan:** Menguji hanya dimensi atau ketelitian matriks diagonal tidak membuktikan aturan Leibniz.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasikan derivasi diagonal Heisenberg melalui hubungan koefisien pada braket pembangkit.
- **Poin bahasan:** • menetapkan Dx=ax, Dy=by; • Leibniz memaksa Dz=(a+b)z; • memeriksa pasangan lain
- **Definisi & notasi:** Derivasi Lie ialah operator linear D yang memenuhi D[u, v]=[Du, v]+[u, Dv]. Pada H, operator diagonal Dx=ax, Dy=by, Dz=cz menjadi derivasi tepat ketika c=a+b. Notasi lokal: Dx=ax, Dy=by, Dz=cz.
- **Rumus & prosedur:** 1) Terapkan Leibniz pada[x, y]=z untuk memperoleh c=a+b. 2) Pairs yang memuat z tetap nol; karena itu condition tersebut cukup.
- **Contoh & latihan:** Contoh: Peta diagonal D dengan Dx=x, Dy=2y, Dz=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Latihan: Tentukan nilai c agar Dx=4x, Dy=−y, Dz=cz menjadi derivasi dan periksa pasangan yang melibatkan z.
- **Batas & asumsi:** D diagonal dalam basis x, y, z dan field Q; operator tak diagonal tidak diklasifikasikan oleh syarat tunggal ini.
- **Keterkaitan:** Alat: B30-02C, B30-10A, B30-11A, B30-11B; Pemakai: B30-19D; Orientasi: Penggunaan hasil: Mengklasifikasikan derivasi diagonal Heisenberg melalui hubungan koefisien pada braket pembangkit. Selanjutnya, tentukan nilai c agar Dx=4x, Dy=−y, Dz=cz menjadi derivasi dan periksa pasangan yang melibatkan z; Catatan: Menguji hanya dimensi atau ketelitian matriks diagonal tidak membuktikan aturan Leibniz.

</details>

</details>

<details>
<summary><strong>Bab 12: Automorfisme Heisenberg secara aljabar</strong></summary>

**Catatan:** Aksi pada quotient menentukan skala pusat tetapi masih menyisakan central shifts. Definisi Bab: H basis x, y, z, [x, y]=z; A=[[a, b], [c, d]], φx=ax+cy+pz, φy=bx+dy+qz. Batas Bab: Ini matrix algebraic description, bukan kajian Lie group/manifold.

<details>
<summary><strong>A. Citra pusat automorfisme</strong></summary>

**Catatan:** Endomorfisme tidak injektif dapat mematikan pusat dan tetap menjaga braket.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pusat Heisenberg dipertahankan oleh automorfisme dan menentukan syarat nonzero pada citra pusat.
- **Poin bahasan:** • memakai Z(H)=kz characteristic; • φz=λz dengan λ≠0; • memakai bracket generator
- **Definisi & notasi:** Automorfisme H ialah isomorfisme Lie H ke dirinya. Pusat merupakan subruang karakteristik karena citra vektor sentral tetap berbraket nol dengan semua vektor melalui surjektivitas automorfisme. Notasi lokal: φ automorphism H.
- **Rumus & prosedur:** 1) z central implies[φz, φv]=φ[z, v]=0 semua v. 2) Surjectivity φ memberi φz∈kz dan injectivity memaksa coefficient λ≠0.
- **Contoh & latihan:** Contoh: Automorfisme H dengan x↦2x, y↦y, z↦2z mengirim garis pusat Qz ke dirinya dan tidak mengirim z menjadi nol. Latihan: Jelaskan mengapa peta penjaga braket yang mengirim z↦0 tidak mungkin automorfisme H.
- **Batas & asumsi:** Peta harus bijektif; preservasi pusat sebagai himpunan memakai surjektivitas, bukan sekadar linearitas.
- **Keterkaitan:** Alat: B30-05A, B30-11B; Pemakai: B30-12B, B30-12C, B30-12D, B30-12E; Orientasi: Penggunaan hasil: Membuktikan pusat Heisenberg dipertahankan oleh automorfisme dan menentukan syarat nonzero pada citra pusat. Selanjutnya, jelaskan mengapa peta penjaga braket yang mengirim z↦0 tidak mungkin automorfisme H; Catatan: Endomorfisme tidak injektif dapat mematikan pusat dan tetap menjaga braket.

</details>

<details>
<summary><strong>B. Skala determinant pusat</strong></summary>

**Catatan:** Skala pusat bukan parameter bebas setelah dua kolom aksi pada hasil bagi dipilih.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan skala aksi automorfisme pada pusat Heisenberg sebagai determinan aksi pada hasil bagi.
- **Poin bahasan:** • menghitung [φx, φy]=(ad−bc)z; • membandingkan φ[x, y]; • memperoleh λ=det A
- **Definisi & notasi:** Peta terinduksi H/Qz→H/Qz ditulis matriks A dengan kolom koordinat φx, φy tanpa komponen z. Bilinearitas braket memberi [φx, φy]=det(A)z sehingga φz=det(A)z. Notasi lokal: φx=ax+cy+pz, φy=bx+dy+qz.
- **Rumus & prosedur:** 1) Bracket kedua images ialah (ad−bc)z karena central shifts lenyap. 2) Equality φz=φ[x, y] memaksa λ=det A.
- **Contoh & latihan:** Contoh: Untuk φx=x+y dan φy=2x+3y, braket [φx, φy]=(3−2)z=z sehingga φz harus z. Latihan: Hitung skala φz bila kolom pada H/Qz diganti (2, 1)ᵀ dan (1, 4)ᵀ, lalu tentukan invertibilitas.
- **Batas & asumsi:** Matriks A berukuran dua atas Q; penambahan komponen pusat tidak memengaruhi perhitungan braket.
- **Keterkaitan:** Alat: B30-05A, B30-11B, B30-12A; Pemakai: B30-12C, B30-12D, B30-12E; Orientasi: Penggunaan hasil: Menurunkan skala aksi automorfisme pada pusat Heisenberg sebagai determinan aksi pada hasil bagi. Selanjutnya, hitung skala φz bila kolom pada H/Qz diganti (2, 1)ᵀ dan (1, 4)ᵀ, lalu tentukan invertibilitas; Catatan: Skala pusat bukan parameter bebas setelah dua kolom aksi pada hasil bagi dipilih.

</details>

<details>
<summary><strong>C. Central shifts bebas</strong></summary>

**Catatan:** Rumus komposisi pergeseran murni berbeda dari komposisi dengan perubahan basis hasil bagi.

**Brief:**
- **Tujuan:** Pembaca mampu membangun automorfisme pergeseran pusat dan menghitung invers serta komposisinya.
- **Poin bahasan:** • menambahkan pz, qz pada images generator; • central brackets tidak berubah; • memperluas map linear
- **Definisi & notasi:** Pergeseran pusat Heisenberg menambahkan kelipatan z ke x dan y sambil menahan z. Karena z sentral, semua tambahan tersebut lenyap dari braket dan parameter pergeseran dijumlah pada komposisi. Notasi lokal: p, q central shifts.
- **Rumus & prosedur:** 1) Tetapkan φx=x+pz, φy=y+qz, φz=z. 2) Bracket preserved dan inverse mengganti p, q dengan −p, −q, sehingga automorphism.
- **Contoh & latihan:** Contoh: Geser x↦x+5z, y↦y−2z, z↦z; braket dua citra tetap z dan invers diperoleh dengan pergeseran −5z dan +2z. Latihan: Komposisikan pergeseran (5, −2) dengan (−1, 4) dan tulis citra x, y, z hasil komposisi.
- **Batas & asumsi:** Aksi pada H/Qz identitas pada keluarga ini; rumus penjumlahan parameter tidak dipakai untuk seluruh automorfisme dengan A umum.
- **Keterkaitan:** Alat: B30-05A, B30-11B, B30-12A, B30-12B; Pemakai: B30-12D, B30-12E; Orientasi: Penggunaan hasil: Membangun automorfisme pergeseran pusat dan menghitung invers serta komposisinya. Selanjutnya, komposisikan pergeseran (5, −2) dengan (−1, 4) dan tulis citra x, y, z hasil komposisi; Catatan: Rumus komposisi pergeseran murni berbeda dari komposisi dengan perubahan basis hasil bagi.

</details>

<details>
<summary><strong>D. Matrix automorfisme lengkap</strong></summary>

**Catatan:** Determinan peta penuh tidak sama dengan det A kecuali pada nilai khusus.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan matriks automorfisme Heisenberg lengkap dan menguji bijektivitasnya lewat determinan.
- **Poin bahasan:** • menulis matrix columns(a, c, p), (b, d, q), (0, 0, det A); • determinant total(det A)²; • membuktikan semua map formula bijective hom
- **Definisi & notasi:** Matriks automorfisme dalam basis x, y, z mempunyai dua kolom awal dari A disertai pergeseran p, q dan kolom akhir (0, 0, det A)ᵀ. Determinan peta penuh adalah (det A)². Notasi lokal: M columns(a, c, p), (b, d, q), (0, 0, det A).
- **Rumus & prosedur:** 1) Expand determinant lewat column ketiga:det M=(det A)². 2) Jika det A≠0, map bijective dan menjaga bracket generator, sehingga Lie automorphism.
- **Contoh & latihan:** Contoh: Jika A=diag(2, 3) dan pergeseran pusat nol, matriks penuh φ adalah diag(2, 3, 6) dengan determinan 36=(det A)². Latihan: Tambahkan komponen pusat p=1, q=4 pada dua kolom pertama dan hitung ulang determinan matriks penuh.
- **Batas & asumsi:** A invertibel atas Q untuk automorfisme; p, q sembarang skalar dan tidak mengubah syarat invertibilitas.
- **Keterkaitan:** Alat: B30-05A, B30-11B, B30-12A, B30-12B, B30-12C; Pemakai: B30-12E; Orientasi: Penggunaan hasil: Menentukan matriks automorfisme Heisenberg lengkap dan menguji bijektivitasnya lewat determinan. Selanjutnya, tambahkan komponen pusat p=1, q=4 pada dua kolom pertama dan hitung ulang determinan matriks penuh; Catatan: Determinan peta penuh tidak sama dengan det A kecuali pada nilai khusus.

</details>

<details>
<summary><strong>E. Aksi quotient bukan faithful</strong></summary>

**Catatan:** Identitas pada hasil bagi tidak memaksa identitas pada algebra semula.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan aksi automorfisme Heisenberg pada hasil bagi tidak faithful melalui pergeseran pusat nontrivial.
- **Poin bahasan:** • mengambil central shift nonzero; • induced map H/Z(H) identity; • φ sendiri bukan identity
- **Definisi & notasi:** Aksi pada hasil bagi H/Qz melupakan komponen pusat citra x dan y. Kernel aksi ini memuat semua pergeseran pusat sehingga peta dari automorfisme H ke GL(H/Qz) tidak injektif. Notasi lokal: φx=x+z, φy=y.
- **Rumus & prosedur:** 1) Pada quotient H/kz, kedua x dan y classes tetap. 2) Namunφx≠x di H, jadi action quotient tidak faithful.
- **Contoh & latihan:** Contoh: Pergeseran x↦x+z, y↦y, z↦z bukan identitas H, tetapi kedua kelas x+Qz, y+Qz tetap pada hasil bagi. Latihan: Temukan dua automorfisme berbeda lain yang memberi matriks identitas pada H/Qz dan bandingkan citra x.
- **Batas & asumsi:** Yang dibandingkan adalah automorfisme algebra H dan aksi terinduksinya pada hasil bagi; bukan representasi adjoint H.
- **Keterkaitan:** Alat: B30-05A, B30-11B, B30-12A, B30-12B, B30-12C, B30-12D; Pemakai: —; Orientasi: Penggunaan hasil: Menunjukkan aksi automorfisme Heisenberg pada hasil bagi tidak faithful melalui pergeseran pusat nontrivial. Selanjutnya, temukan dua automorfisme berbeda lain yang memberi matriks identitas pada H/Qz dan bandingkan citra x; Catatan: Identitas pada hasil bagi tidak memaksa identitas pada algebra semula.

</details>

</details>

<details>
<summary><strong>Bab 13: sl2 dan perubahan characteristic</strong></summary>

**Catatan:** Tiga relasi mengendalikan contoh, namun division2 wajib sah. Definisi Bab: k=Q atau C, e=E12, f=E21, h=diag(1, −1); sl2 span(e, f, h). Batas Bab: Characteristic0 untuk simplicity dan weight arguments di sini.

<details>
<summary><strong>A. Tabel sl2</strong></summary>

**Catatan:** Tiga relasi mengendalikan contoh, namun division2 wajib sah.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan EijEkl=δjkEil untuk tiga products reversed dan memeriksa alasannya pada “Tabel sl2”.
- **Poin bahasan:** • menghitung [h, e]=2e, [h, f]=−2f, [e, f]=h; • melengkapi diagonal nol dan skew; • memeriksa closure
- **Definisi & notasi:** Notasi lokal: e=E12, f=E21, h=E11−E22.
- **Rumus & prosedur:** 1) Gunakan EijEkl=δjkEil untuk tiga products reversed. 2) Diperoleh[h, e]=2e, [h, f]=−2f, [e, f]=h dan sisanya oleh alternating/skew.
- **Contoh & latihan:** Sembilan ordered pairs basis. Di sl2(Q), ad_h mempunyai eigenvalues2, −2, 0 pada e, f, h. Projection ke e-weight ialah t(t+2)/8 dievaluasi t=ad_h. Terapkan pada e+f+h untuk mendapat e sebelum ideal closure menjangkau basis lain.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-02C, B30-02D, B30-07A; Pemakai: B30-13B, B30-13C, B30-13D, B30-13E, B30-13F, B30-14A, B30-14B, B30-14C, B30-14D, B30-14E, B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: Pemeriksaan Bab pada B30-13F; Catatan: Titik verifikasi Bab: I commute semua matrices dan bukan nol / center nonzero membantah simplicity.

</details>

<details>
<summary><strong>B. Center sl2</strong></summary>

**Catatan:** Tiga relasi mengendalikan contoh, namun division2 wajib sah.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “[h, v]=2ae−2bf=0 memberi a=b=0” pada “Center sl2”.
- **Poin bahasan:** • mengkomutasi ae+bf+ch dengan h; • a=b=0; • bracket dengan e memaksa c=0
- **Definisi & notasi:** Notasi lokal: v=ae+bf+ch di sl2.
- **Rumus & prosedur:** 1) [h, v]=2ae−2bf=0 memberi a=b=0. 2) Lalu[e, ch]=−2ce=0 memberi c=0, jadi center nol.
- **Contoh & latihan:** Z(sl2)=0 sehingga ad faithful. Di sl2(Q), ad_h mempunyai eigenvalues2, −2, 0 pada e, f, h. Projection ke e-weight ialah t(t+2)/8 dievaluasi t=ad_h. Terapkan pada e+f+h untuk mendapat e sebelum ideal closure menjangkau basis lain.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A; Pemakai: B30-13C, B30-13E, B30-13F; Orientasi: Pemeriksaan Bab pada B30-13F; Catatan: Titik verifikasi Bab: I commute semua matrices dan bukan nol / center nonzero membantah simplicity.

</details>

<details>
<summary><strong>C. Ideal sl2</strong></summary>

**Catatan:** Tiga relasi mengendalikan contoh, namun division2 wajib sah.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Polynomial projections ad_h pada eigenvalues2, −2, 0 mengambil satu basis component nonzero dalam I” pada “Ideal sl2”.
- **Poin bahasan:** • memakai eigenspace projection polynomial ad_h; • nonzero ideal mengandung satu e, f atau h; • brackets menghasilkan semua basis
- **Definisi & notasi:** Notasi lokal: I nonzero ideal sl2, k char0.
- **Rumus & prosedur:** 1) Polynomial projections ad_h pada eigenvalues2, −2, 0 mengambil satu basis component nonzero dalam I. 2) Bracket e atau f atau h dengan seluruh L menghasilkan tiga basis, sehingga I=L.
- **Contoh & latihan:** Membuktikan simplicity sl2, tanpa classification semisimple. Di sl2(Q), ad_h mempunyai eigenvalues2, −2, 0 pada e, f, h. Projection ke e-weight ialah t(t+2)/8 dievaluasi t=ad_h. Terapkan pada e+f+h untuk mendapat e sebelum ideal closure menjangkau basis lain.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A, B30-13B; Pemakai: B30-13E, B30-13F; Orientasi: Pemeriksaan Bab pada B30-13F; Catatan: Titik verifikasi Bab: I commute semua matrices dan bukan nol / center nonzero membantah simplicity.

</details>

<details>
<summary><strong>D. Trace-zero bukan associative subalgebra</strong></summary>

**Catatan:** Tiga relasi mengendalikan contoh, namun division2 wajib sah.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “h∈sl2 tetapi h²=I” pada “Trace-zero bukan associative subalgebra”.
- **Poin bahasan:** • mengalikan h²=I; • trace I=2; • menyatakan closure hanya bracket
- **Definisi & notasi:** Notasi lokal: h=diag(1, −1).
- **Rumus & prosedur:** 1) h∈sl2 tetapi h²=I. 2) tr I=2≠0 pada char0, sehingga ordinary multiplication tidak closed.
- **Contoh & latihan:** Jangan menyamakan Lie subalgebra dan associative subalgebra.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A; Pemakai: B30-14C; Orientasi: Pemeriksaan Bab pada B30-13F; Catatan: Titik verifikasi Bab: I commute semua matrices dan bukan nol / center nonzero membantah simplicity.

</details>

<details>
<summary><strong>E. Char2 contrast</strong></summary>

**Catatan:** Simbol h=diag(1, −1) menjadi scalar identity di F2, sehingga tiga bobot berbeda tidak tersedia.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi bagian struktur sl2 yang berubah ketika karakteristik field menjadi dua.
- **Poin bahasan:** • mereduksi trace condition; • I menjadi tracezero dan central; • simplicity gagal; • relasi2e menjadi 0
- **Definisi & notasi:** sl2(k) adalah subruang matriks dua kali dua bertrace nol dengan braket komutator. Pada karakteristik dua, matriks scalar identity masuk subruang itu dan memberi ideal sentral nonzero. Notasi lokal: sl2(F2), I=diag(1, 1).
- **Rumus & prosedur:** 1) tr I=0 pada F2, sehingga I∈sl2. 2) I commute semua matrices dan bukan nol; center nonzero membantah simplicity.
- **Contoh & latihan:** Contoh: Dalam sl2(F2), I=diag(1, 1) mempunyai trace 0 dan berkomutasi dengan semua matriks, sehingga pusat nonzero dan simplicity gagal. Latihan: Bandingkan dengan I pada sl2(Q), lalu tunjukkan mengapa proyeksi bobot menggunakan division 2 tidak sah di F2.
- **Batas & asumsi:** Field F2 pada counterexample; theorem simplicity karakteristik nol tidak diterapkan di sini.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A, B30-13B, B30-13C; Pemakai: B30-17E; Orientasi: Penggunaan hasil: Mengidentifikasi bagian struktur sl2 yang berubah ketika karakteristik field menjadi dua. Selanjutnya, bandingkan dengan I pada sl2(Q), lalu tunjukkan mengapa proyeksi bobot menggunakan division 2 tidak sah di F2; Catatan: Simbol h=diag(1, −1) menjadi scalar identity di F2, sehingga tiga bobot berbeda tidak tersedia.

</details>

<details>
<summary><strong>F. Dossier koefisien struktur sl2</strong></summary>

**Catatan:** Memasukkan koordinat images sebagai baris alih-alih kolom menukar konvensi perkalian.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun matriks adjoint sl2 dari konstanta struktur dan memeriksa relasi representasinya.
- **Poin bahasan:** • menulis matrices ad_e, ad_f, ad_h; • memeriksa commutator operator; • mencocokkan bracket asal
- **Definisi & notasi:** Matriks ad_x mempunyai kolom koordinat [x, ei] terhadap basis yang tetap. Identitas [ad_x, ad_y]=ad_[x, y] adalah bentuk operator Jacobi dan menjadi pemeriksaan konstanta struktur. Notasi lokal: ad_e, ad_f, ad_h dalam basis(e, f, h).
- **Rumus & prosedur:** 1) Susun columns dari images brackets; khusus ad_h=diag(2, −2, 0). 2) Multiplikasikan operator matrices untuk memeriksa[ad_e, ad_f]=ad_h.
- **Contoh & latihan:** Contoh: Dalam basis (e, f, h), ad_h=diag(2, −2, 0) dan kolom ad_e berturut-turut 0, h, −2e, sehingga [ad_e, ad_f]=ad_h dapat dihitung matriks. Latihan: Susun ad_f lalu verifikasi komutator pada ketiga vektor basis untuk memberi sertifikat representasi adjoint.
- **Batas & asumsi:** Field Q serta basis berurutan e, f, h; perubahan urutan basis mengubah semua matriks secara serentak.
- **Keterkaitan:** Alat: B30-02C, B30-05E, B30-07A, B30-13A, B30-13B, B30-13C; Pemakai: —; Orientasi: Penggunaan hasil: Menyusun matriks adjoint sl2 dari konstanta struktur dan memeriksa relasi representasinya. Selanjutnya, susun ad_f lalu verifikasi komutator pada ketiga vektor basis untuk memberi sertifikat representasi adjoint; Catatan: Memasukkan koordinat images sebagai baris alih-alih kolom menukar konvensi perkalian.

</details>

</details>

<details>
<summary><strong>Bab 14: Representasi Lie dasar</strong></summary>

**Catatan:** Representasi Lie menjaga bracket, bukan multiplication associative generator. Definisi Bab: ρ:L→gl(V) linear denganρ[x, y]=ρxρy−ρyρx. Batas Bab: Ini berbeda dari group hom G→GL(V) Buku31.

<details>
<summary><strong>A. Aksi pada vector</strong></summary>

**Catatan:** Representasi Lie menjaga bracket, bukan multiplication associative generator.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung (ρxρy−ρyρx)v=x·(y·v)−y·(x·v) dan memeriksa alasannya pada “Aksi pada vector”.
- **Poin bahasan:** • menulis x·v=ρ(x)v; • menurunkan [x, y]·v=x·(y·v)−y·(x·v); • memakai Jacobi L
- **Definisi & notasi:** Notasi lokal: ρ:L→End(V), x·v=ρx(v).
- **Rumus & prosedur:** 1) Hitung (ρxρy−ρyρx)v=x·(y·v)−y·(x·v). 2) Equality denganρ[x, y] pada setiap v adalah criterion representation Lie.
- **Contoh & latihan:** Representation tidak harus mengirim setiap x ke invertible matrix.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-05A, B30-13A; Pemakai: B30-14B, B30-14C, B30-14D, B30-14E, B30-16A, B30-16B, B30-16C, B30-16D, B30-16E, B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: Pemeriksaan Bab pada B30-14E; Catatan: Titik verifikasi Bab: Karena linearity, ρ mematikan[L, L] dan factor melalui abelianization / untuk sl2 hasilnyaρ=0.

</details>

<details>
<summary><strong>B. Representasi trivial</strong></summary>

**Catatan:** Representasi Lie menjaga bracket, bukan multiplication associative generator.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Semua commutator operator nol, sama denganρ[x, y]” pada “Representasi trivial”.
- **Poin bahasan:** • mengirim semua x ke operator0; • memeriksa relasi; • mengenali setiap subspace invariant
- **Definisi & notasi:** Notasi lokal: ρx=0 pada V.
- **Rumus & prosedur:** 1) Semua commutator operator nol, sama denganρ[x, y]. 2) Setiap subspace V invariant karena semua images nol; irreducible hanya bila dim V=1.
- **Contoh & latihan:** Dimension V tidak perlu0. Natural sl2 action pada Q² memberi e(0, 1)=(1, 0), f(1, 0)=(0, 1). Tidak ada common invariant line karena e, f menghubungkan kedua basis. Trivial action Q² berbeda:semua lines invariant dan kernel seluruh L.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-05A, B30-07E, B30-13A, B30-14A; Pemakai: B30-14E; Orientasi: Pemeriksaan Bab pada B30-14E; Catatan: Titik verifikasi Bab: Karena linearity, ρ mematikan[L, L] dan factor melalui abelianization / untuk sl2 hasilnyaρ=0.

</details>

<details>
<summary><strong>C. Representasi natural sl2</strong></summary>

**Catatan:** Representasi Lie menjaga bracket, bukan multiplication associative generator.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Inclusion menjaga bracket karena bracket ambient komutator yang sama” pada “Representasi natural sl2”.
- **Poin bahasan:** • memakai inclusion matrices2×2; • menguji tiga relasi; • menghitung e, f pada standard basis
- **Definisi & notasi:** Notasi lokal: ρ:sl2↪M2(k).
- **Rumus & prosedur:** 1) Inclusion menjaga bracket karena bracket ambient komutator yang sama. 2) Matrix units e, f, h independent sehingga kernel0 dan natural representation faithful.
- **Contoh & latihan:** Natural2 dimensi faithful. Natural sl2 action pada Q² memberi e(0, 1)=(1, 0), f(1, 0)=(0, 1). Tidak ada common invariant line karena e, f menghubungkan kedua basis. Trivial action Q² berbeda:semua lines invariant dan kernel seluruh L.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-05A, B30-13A, B30-13D, B30-14A; Pemakai: B30-14E; Orientasi: Pemeriksaan Bab pada B30-14E; Catatan: Titik verifikasi Bab: Karena linearity, ρ mematikan[L, L] dan factor melalui abelianization / untuk sl2 hasilnyaρ=0.

</details>

<details>
<summary><strong>D. One-dimensional Lie action</strong></summary>

**Catatan:** Representasi Lie menjaga bracket, bukan multiplication associative generator.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Scalar operators commute, makaρ[x, y]=0” pada “One-dimensional Lie action”.
- **Poin bahasan:** • commutator scalars nol; • action harus vanish pada[L, L]; • faktor melalui abelianization
- **Definisi & notasi:** Notasi lokal: ρ:L→gl1(k)=k.
- **Rumus & prosedur:** 1) Scalar operators commute, makaρ[x, y]=0. 2) Karena linearity, ρ mematikan[L, L] dan factor melalui abelianization; untuk sl2 hasilnyaρ=0.
- **Contoh & latihan:** sl2 hanya punya one-dimensional trivial representation. Natural sl2 action pada Q² memberi e(0, 1)=(1, 0), f(1, 0)=(0, 1). Tidak ada common invariant line karena e, f menghubungkan kedua basis. Trivial action Q² berbeda:semua lines invariant dan kernel seluruh L.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-05A, B30-09E, B30-13A, B30-14A; Pemakai: B30-14E; Orientasi: Pemeriksaan Bab pada B30-14E; Catatan: Titik verifikasi Bab: Karena linearity, ρ mematikan[L, L] dan factor melalui abelianization / untuk sl2 hasilnyaρ=0.

</details>

<details>
<summary><strong>E. Intertwiner Lie</strong></summary>

**Catatan:** Representasi Lie menjaga bracket, bukan multiplication associative generator.

**Brief:**
- **Tujuan:** Pembaca mampu menguji Tρ(ei)=σ(ei)T pada basis L dan memeriksa alasannya pada “Intertwiner Lie”.
- **Poin bahasan:** • mensyaratkan Tρx=σxT; • kernel/image invariant; • menyusun linear equations
- **Definisi & notasi:** Notasi lokal: T:V→W intertwiner Lie.
- **Rumus & prosedur:** 1) Uji Tρ(ei)=σ(ei)T pada basis L. 2) Linearity memperluas ke semua x; jika v di kernel, maka Tρxv=0 sehingga kernel invariant.
- **Contoh & latihan:** Scalar identity intertwines setiap representation dengan dirinya.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-05A, B30-13A, B30-14A, B30-14B, B30-14C, B30-14D; Pemakai: B30-15A, B30-15B, B30-15C, B30-15D, B30-15E; Orientasi: Integrasi hasil dan batas Bab: Representasi Lie dasar; Catatan: Titik verifikasi Bab: Karena linearity, ρ mematikan[L, L] dan factor melalui abelianization / untuk sl2 hasilnyaρ=0.

</details>

</details>

<details>
<summary><strong>Bab 15: Subrepresentasi, quotient dan dual Lie</strong></summary>

**Catatan:** Invariance dan tanda minus memastikan dual menjaga bracket. Definisi Bab: W invariant bilaρ(L)W⊆W; ρ*(x)φ=−φ∘ρ(x). Batas Bab: Dual memakai minus, bukan group inverse per elemen x.

<details>
<summary><strong>A. Subrepresentation invariant</strong></summary>

**Catatan:** Invariance dan tanda minus memastikan dual menjaga bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung ρ(ei)wj untuk basis W dan L dan memeriksa alasannya pada “Subrepresentation invariant”.
- **Poin bahasan:** • menguji generator L pada basis W; • memakai linearity untuk semua L; • membatasi aksi
- **Definisi & notasi:** Notasi lokal: W invariant subspace V.
- **Rumus & prosedur:** 1) Hitung ρ(ei)wj untuk basis W dan L. 2) Jika seluruh images dalam W, linear combinations memberi ρ(L)W⊆W.
- **Contoh & latihan:** Qe di adjoint sl2 tidak invariant terhadap f.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-14E; Pemakai: B30-15B, B30-15C, B30-15D, B30-15E, B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: Pemeriksaan Bab pada B30-15E; Catatan: Titik verifikasi Bab: Hitung [−ρxᵀ, −ρyᵀ]=−[ρx, ρy]ᵀ=ρ*([x, y]).

</details>

<details>
<summary><strong>B. Quotient representation</strong></summary>

**Catatan:** Invariance dan tanda minus memastikan dual menjaga bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Wakil v+w memberi difference ρxw∈W sehingga quotient action bebas wakil” pada “Quotient representation”.
- **Poin bahasan:** • mendefinisikan x·(v+W)=xv+W; • memakai invariance W; • menurunkan identity commutator
- **Definisi & notasi:** Notasi lokal: q:V→V/W.
- **Rumus & prosedur:** 1) Wakil v+w memberi difference ρxw∈W sehingga quotient action bebas wakil. 2) Commutator identity quotient ialah q diterapkan identity di V.
- **Contoh & latihan:** Tanpa invariance formula quotient ambigu. Untuk Lie line Qx, ambilρx=[[0, 1], [0, 0]]. Span e1 invariant, namun invariant complement tidak ada karena eigenspace hanya ke1. Dual matrix−ρxᵀ=[[0, 0], [−1, 0]] memenuhi sign convention.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-14E, B30-15A; Pemakai: B30-15D, B30-15E; Orientasi: Pemeriksaan Bab pada B30-15E; Catatan: Titik verifikasi Bab: Hitung [−ρxᵀ, −ρyᵀ]=−[ρx, ρy]ᵀ=ρ*([x, y]).

</details>

<details>
<summary><strong>C. Direct sum Lie action</strong></summary>

**Catatan:** Invariance dan tanda minus memastikan dual menjaga bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan block diag(ρx, σx) dan memeriksa alasannya pada “Direct sum Lie action”.
- **Poin bahasan:** • membuat block diagonal matrices; • bracket bekerja per block; • memeriksa invariant summands
- **Definisi & notasi:** Notasi lokal: ρ⊕σ pada V⊕W.
- **Rumus & prosedur:** 1) Tetapkan block diag(ρx, σx). 2) Komutator block diagonal ialah diag(ρ[x, y], σ[x, y]), maka direct sum representation.
- **Contoh & latihan:** Trivial line⊕natural sl2 berdimensi3. Untuk Lie line Qx, ambilρx=[[0, 1], [0, 0]]. Span e1 invariant, namun invariant complement tidak ada karena eigenspace hanya ke1. Dual matrix−ρxᵀ=[[0, 0], [−1, 0]] memenuhi sign convention.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-14E, B30-15A; Pemakai: B30-15E; Orientasi: Pemeriksaan Bab pada B30-15E; Catatan: Titik verifikasi Bab: Hitung [−ρxᵀ, −ρyᵀ]=−[ρx, ρy]ᵀ=ρ*([x, y]).

</details>

<details>
<summary><strong>D. Tanda dual Lie</strong></summary>

**Catatan:** Invariance dan tanda minus memastikan dual menjaga bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Dual operator matrix−ρxᵀ” pada “Tanda dual Lie”.
- **Poin bahasan:** • menghitung commutator dua negative transposes; • memperoleh −ρ([x, y])ᵀ; • membuktikan hom
- **Definisi & notasi:** Notasi lokal: ρ*(x)φ=−φ∘ρ(x).
- **Rumus & prosedur:** 1) Dual operator matrix−ρxᵀ. 2) Hitung [−ρxᵀ, −ρyᵀ]=−[ρx, ρy]ᵀ=ρ*([x, y]).
- **Contoh & latihan:** Tanpa minus, transpose membalik commutator. Untuk Lie line Qx, ambilρx=[[0, 1], [0, 0]]. Span e1 invariant, namun invariant complement tidak ada karena eigenspace hanya ke1. Dual matrix−ρxᵀ=[[0, 0], [−1, 0]] memenuhi sign convention.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-14E, B30-15A, B30-15B; Pemakai: B30-16A, B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: Pemeriksaan Bab pada B30-15E; Catatan: Titik verifikasi Bab: Hitung [−ρxᵀ, −ρyᵀ]=−[ρx, ρy]ᵀ=ρ*([x, y]).

</details>

<details>
<summary><strong>E. Irreducible dan indecomposable</strong></summary>

**Catatan:** Invariance dan tanda minus memastikan dual menjaga bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Eigenspace J2 satu line invariant, sehingga reducible” pada “Irreducible dan indecomposable”.
- **Poin bahasan:** • mendefinisikan irreducible sebagai tiada proper nonzero invariant subspace; • mendefinisikan indecomposable sebagai tiada invariant direct-sum splitting; • memberi Jordan action satu-dimensional L yang indecomposable reducible
- **Definisi & notasi:** Notasi lokal: L=kx, ρx=J2 satu Jordan block.
- **Rumus & prosedur:** 1) Eigenspace J2 satu line invariant, sehingga reducible. 2) Complement invariant line harus eigenline berbeda, tetapi eigenspace hanya satu; module indecomposable.
- **Contoh & latihan:** Satu operator Jordan2 memberi indecomposable tetapi reducible.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-14E, B30-15A, B30-15B, B30-15C; Pemakai: B31-07E; Orientasi: Integrasi hasil dan batas Bab: Subrepresentasi, quotient dan dual Lie; Catatan: Titik verifikasi Bab: Hitung [−ρxᵀ, −ρyᵀ]=−[ρx, ρy]ᵀ=ρ*([x, y]).

</details>

</details>

<details>
<summary><strong>Bab 16: Tensor dan Hom representasi Lie</strong></summary>

**Catatan:** Aksi tensor adalah sum, berbeda dari product pada grup. Definisi Bab: ρ_(V⊗W)(x)=ρV(x)⊗I+I⊗ρW(x); Hom action x·T=σxT−Tρx. Batas Bab: Tensor algebra Buku29 sebagai bekal, tidak dibangun ulang.

<details>
<summary><strong>A. Diagonal tensor Lie</strong></summary>

**Catatan:** Aksi tensor adalah sum, berbeda dari product pada grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Aplikasikan pada v⊗w untuk memberi ρVx(v)⊗w+v⊗ρWx(w)” pada “Diagonal tensor Lie”.
- **Poin bahasan:** • menerapkan x pada v⊗w di dua slots; • memeriksa bilinear descent; • menulis operator sum
- **Definisi & notasi:** Notasi lokal: Tx=ρVx⊗I+I⊗ρWx.
- **Rumus & prosedur:** 1) Aplikasikan pada v⊗w untuk memberi ρVx(v)⊗w+v⊗ρWx(w). 2) Bilinear descent membuat well-defined dan linear dalam x.
- **Contoh & latihan:** Untuk h natural sl2, eigenvalues tensor adalah 2, 0, 0, −2.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D; Pemakai: B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: Pemeriksaan Bab pada B30-16E; Catatan: Titik verifikasi Bab: Aksi x pada v² ialah (xv)v+v(xv), relasi exterior / ideals invariant sehingga aksi turun.

</details>

<details>
<summary><strong>B. Bracket tensor action</strong></summary>

**Catatan:** Aksi tensor adalah sum, berbeda dari product pada grup.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan [Tx, Ty]; dua cross commutators nol karena operators bekerja pada factors berbeda dan memeriksa alasannya pada “Bracket tensor action”.
- **Poin bahasan:** • mengembangkan commutator sums; • cross terms commute; • mendapat aksi[x, y]
- **Definisi & notasi:** Notasi lokal: Tx pada tensor.
- **Rumus & prosedur:** 1) Expand [Tx, Ty]; dua cross commutators nol karena operators bekerja pada factors berbeda. 2) Dua terms tersisaρV[x, y]⊗I+I⊗ρW[x, y]=T_[x, y].
- **Contoh & latihan:** Bukan ρx⊗σx yang linear dalam x. Pada natural sl2, h=diag(1, −1). Aksi h di Q²⊗Q² mempunyai weights2, 0, 0, −2, sebagai sum weights faktor. Formula product h⊗h justru weights1, −1, −1, 1 dan tidak linear dalam h.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D, B30-16A; Pemakai: B30-16C, B30-16D, B30-16E; Orientasi: Pemeriksaan Bab pada B30-16E; Catatan: Titik verifikasi Bab: Aksi x pada v² ialah (xv)v+v(xv), relasi exterior / ideals invariant sehingga aksi turun.

</details>

<details>
<summary><strong>C. Hom sebagai dual tensor</strong></summary>

**Catatan:** Aksi tensor adalah sum, berbeda dari product pada grup.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan x·T=σxT−Tρx dari aksi dual-tensor Lie dan membuktikan identifikasinya equivariant.
- **Poin bahasan:** • memakai V*⊗W≅Hom; • menurunkan σxT−Tρx; • memeriksa invariant maps
- **Definisi & notasi:** Notasi lokal: x·A=σxA−Aρx pada Hom(V, W).
- **Rumus & prosedur:** 1) Evaluasi aksi diagonal pada φ⊗w:−(φ∘ρx)⊗w+φ⊗σxw. 2) Tensor-Hom map mengubahnya menjadi σxA−Aρx, sehingga identification Lie-equivariant.
- **Contoh & latihan:** Hom invariants tepat intertwiners Lie. Pada natural sl2, h=diag(1, −1). Aksi h di Q²⊗Q² mempunyai weights2, 0, 0, −2, sebagai sum weights faktor. Formula product h⊗h justru weights1, −1, −1, 1 dan tidak linear dalam h.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D, B30-16A, B30-16B; Pemakai: B30-16E; Orientasi: Pemeriksaan Bab pada B30-16E; Catatan: Titik verifikasi Bab: Aksi x pada v² ialah (xv)v+v(xv), relasi exterior / ideals invariant sehingga aksi turun.

</details>

<details>
<summary><strong>D. Symmetric dan exterior invariant</strong></summary>

**Catatan:** Aksi tensor adalah sum, berbeda dari product pada grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Aksi x pada uv−vu tetap sum commutator relations” pada “Symmetric dan exterior invariant”.
- **Poin bahasan:** • aksi tensor menjaga commutation dan square ideal; • turun ke S^rV danΛ^rV; • menghitung degree
- **Definisi & notasi:** Notasi lokal: Tr aksi induced pada quotient symmetric/exterior.
- **Rumus & prosedur:** 1) Aksi x pada uv−vu tetap sum commutator relations. 2) Aksi x pada v² ialah (xv)v+v(xv), relasi exterior; ideals invariant sehingga aksi turun.
- **Contoh & latihan:** Λ² natural sl2 trivial karena trace0. Pada natural sl2, h=diag(1, −1). Aksi h di Q²⊗Q² mempunyai weights2, 0, 0, −2, sebagai sum weights faktor. Formula product h⊗h justru weights1, −1, −1, 1 dan tidak linear dalam h.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D, B30-16A, B30-16B; Pemakai: B30-17A; Orientasi: Pemeriksaan Bab pada B30-16E; Catatan: Titik verifikasi Bab: Aksi x pada v² ialah (xv)v+v(xv), relasi exterior / ideals invariant sehingga aksi turun.

</details>

<details>
<summary><strong>E. Perbedaan tensor group</strong></summary>

**Catatan:** Aksi tensor adalah sum, berbeda dari product pada grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk grup, ρ(1)⊗σ(1)=I pada tensor” pada “Perbedaan tensor group”.
- **Poin bahasan:** • membandingkan ρ(g)⊗σ(g) dengan sum operator Lie; • menguji identity dan linearity; • menulis pemilik bab
- **Definisi & notasi:** Notasi lokal: Group tensor product vs Lie tensor sum.
- **Rumus & prosedur:** 1) Untuk grup, ρ(1)⊗σ(1)=I pada tensor. 2) Untuk Lie, Tx harus linear dalam x; formulaρx⊗σx quadratic, sedangkan operator sum linear.
- **Contoh & latihan:** Tidak menurunkan Lie group lewat differentiating di buku ini.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D, B30-16A, B30-16B, B30-16C; Pemakai: B31-05A; Orientasi: Integrasi hasil dan batas Bab: Tensor dan Hom representasi Lie; Catatan: Titik verifikasi Bab: Aksi x pada v² ialah (xv)v+v(xv), relasi exterior / ideals invariant sehingga aksi turun.

</details>

</details>

<details>
<summary><strong>Bab 17: Model polynomial sl2</strong></summary>

**Catatan:** Formal partial derivative menghasilkan keluarga representasi irreducible yang dibuktikan langsung. Definisi Bab: k=C, m≥0, Pm homogeneous degree m pada x, y; e=x∂y, f=y∂x, h=x∂x−y∂y. Batas Bab: Formal derivative aljabar; tanpa integrasi ke Lie group atau classification semua irreps.

<details>
<summary><strong>A. Formal derivations polynomial</strong></summary>

**Catatan:** Faktor pengali x atau y penting untuk memulihkan derajat yang turun karena turunan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan turunan formal yang digunakan pada model polynomial menjaga derajat homogen sesudah dikalikan variabel yang sesuai.
- **Poin bahasan:** • mendefinisikan ∂x(x^ay^b)=a x^(a−1)y^b; • membuktikan Leibniz pada monomials; • memperluas linear
- **Definisi & notasi:** Turunan formal ∂x ditentukan oleh ∂x(x^ay^b)=a x^(a−1)y^b dan diperluas linear. Operator e=x∂y dan f=y∂x mempertahankan ruang polinomial homogen tiap derajat. Notasi lokal: ∂x(x^ay^b)=a x^(a−1)y^b.
- **Rumus & prosedur:** 1) Untuk m=x^a y^b dan n=x^c y^d, hitung ∂x(mn)=(a+c)x^(a+c−1)y^(b+d); pisahkan koefisien menjadi a dan c untuk memperoleh (∂x m)n+m(∂x n). 2) Perluas persamaan secara linear pada jumlah monomial hingga; hitung e(x^a y^b)=b x^(a+1)y^(b−1) dan f(x^a y^b)=a x^(a−1)y^(b+1) yang tetap berderajat a+b.
- **Contoh & latihan:** Contoh: Pada monomial x²y, operator e=x∂y memberi x³ sedangkan f=y∂x memberi 2xy²; keduanya menjaga derajat total 3. Latihan: Hitung e dan f pada x³y² serta periksa bahwa aturan Leibniz berlaku pada hasil kali x³·y².
- **Batas & asumsi:** Koefisien kompleks dan eksponen bilangan bulat tidak negatif; tidak memakai limit analitik.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-16D; Pemakai: B30-17B, B30-17C, B30-17D; Orientasi: Penggunaan hasil: Membuktikan turunan formal yang digunakan pada model polynomial menjaga derajat homogen sesudah dikalikan variabel yang sesuai. Selanjutnya, hitung e dan f pada x³y² serta periksa bahwa aturan Leibniz berlaku pada hasil kali x³·y²; Catatan: Faktor pengali x atau y penting untuk memulihkan derajat yang turun karena turunan.

</details>

<details>
<summary><strong>B. Basis weights</strong></summary>

**Catatan:** Dua monomial berlainan tidak boleh diasumsikan berbobot berbeda tanpa memeriksa field.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan basis bobot model polynomial sl2 dan membuktikan bobotnya berbeda pada karakteristik nol.
- **Poin bahasan:** • memakai vi=x^(m−i)y^i; • menghitung hvi=(m−2i)vi; • membedakan m+1 eigenvalues
- **Definisi & notasi:** Vektor bobot h ialah v≠0 dengan hv=λv. Pada Pm, monomial vi=x^(m−i)y^i merupakan basis bobot dengan nilai λ=m−2i untuk 0≤i≤m. Notasi lokal: vi=x^(m−i)y^i.
- **Rumus & prosedur:** 1) Apply x∂x memberi (m−i)vi dan y∂y memberi i vi. 2) Selisihnya hvi=(m−2i)vi, dengan weights distinct di char0.
- **Contoh & latihan:** Contoh: Dalam P3 dengan vi=x^(3−i)y^i, hvi=(3−2i)vi sehingga bobot berturut-turut 3, 1, −1, −3. Latihan: Daftar bobot P4 dan tentukan vektor basis yang berbobot nol beserta alasan keunikannya.
- **Batas & asumsi:** Field C, m bilangan bulat tidak negatif; perbedaan bobot dapat gagal setelah reduksi karakteristik.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-17A; Pemakai: B30-17C, B30-17D, B30-17E; Orientasi: Penggunaan hasil: Menentukan basis bobot model polynomial sl2 dan membuktikan bobotnya berbeda pada karakteristik nol. Selanjutnya, daftar bobot P4 dan tentukan vektor basis yang berbobot nol beserta alasan keunikannya; Catatan: Dua monomial berlainan tidak boleh diasumsikan berbobot berbeda tanpa memeriksa field.

</details>

<details>
<summary><strong>C. Raising dan lowering</strong></summary>

**Catatan:** Rumus pada i=0 atau i=m harus dibaca dengan koefisien nol, bukan dengan menambahkan vektor basis baru.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung operator penaik dan penurun model polynomial serta menentukan tempat koefisiennya lenyap.
- **Poin bahasan:** • menghitung evi=i v_(i−1); • fvi=(m−i)v_(i+1); • memberi zero pada endpoints
- **Definisi & notasi:** Operator e dan f pada basis vi memenuhi evi=i v_(i−1) dan fvi=(m−i)v_(i+1). Indeks di luar 0 hingga m tidak muncul karena koefisien ujung bernilai nol. Notasi lokal: e=x∂y, f=y∂x.
- **Rumus & prosedur:** 1) Differentiate vi untuk evi=i v_(i−1), fvi=(m−i)v_(i+1). 2) Pada endpoints coefficients0 menjamin aksi tetap dalam Pm.
- **Contoh & latihan:** Contoh: Pada P3, e(v₂)=2v₁ dan f(v₁)=2v₂, sedangkan e(v₀)=0 serta f(v₃)=0 pada dua ujung rantai. Latihan: Mulai dari v₃ dan gunakan e berulang untuk memperoleh kelipatan v₀, lalu hitung skalar totalnya.
- **Batas & asumsi:** m≥0 dan koefisien di C; iterasi antar bobot interior memakai koefisien nonzero.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-17A, B30-17B; Pemakai: B30-17D, B30-17E; Orientasi: Penggunaan hasil: Menghitung operator penaik dan penurun model polynomial serta menentukan tempat koefisiennya lenyap. Selanjutnya, mulai dari v₃ dan gunakan e berulang untuk memperoleh kelipatan v₀, lalu hitung skalar totalnya; Catatan: Rumus pada i=0 atau i=m harus dibaca dengan koefisien nol, bukan dengan menambahkan vektor basis baru.

</details>

<details>
<summary><strong>D. Relasi operator polynomial</strong></summary>

**Catatan:** Kesamaan satu kolom matriks komutator tidak membuktikan seluruh relasi operator.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi relasi sl2 pada operator polynomial melalui aksi pada seluruh basis, bukan satu vektor saja.
- **Poin bahasan:** • memasukkan tiga formulas pada vi; • memperoleh [h, e]=2e, [h, f]=−2f, [e, f]=h; • menutup Pm
- **Definisi & notasi:** Representasi sl2 ditentukan operator E, F, H yang memenuhi [H, E]=2E, [H, F]=−2F, [E, F]=H. Braket operator adalah komutator dan identitas pada basis menjamin identitas operator linear. Notasi lokal: E, F, H matrices basis vi.
- **Rumus & prosedur:** 1) Pada vi, hitung(EF−FE)vi=((m−i)(i+1)−i(m−i+1))vi=(m−2i)vi. 2) Weight difference memberi [H, E]=2E, [H, F]=−2F pada seluruh basis.
- **Contoh & latihan:** Contoh: Pada P1, matriks E=[[0, 1], [0, 0]], F=[[0, 0], [1, 0]], H=diag(1, −1) memenuhi EF−FE=H. Latihan: Susun matriks E, F, H pada P2 dan verifikasi [H, E]=2E dengan perkalian matriks.
- **Batas & asumsi:** Ruang Pm kompleks berdimensi m+1; urutan basis vi tetap saat matriks dikalikan.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-17A, B30-17B, B30-17C; Pemakai: B30-17E; Orientasi: Penggunaan hasil: Memverifikasi relasi sl2 pada operator polynomial melalui aksi pada seluruh basis, bukan satu vektor saja. Selanjutnya, susun matriks E, F, H pada P2 dan verifikasi [H, E]=2E dengan perkalian matriks; Catatan: Kesamaan satu kolom matriks komutator tidak membuktikan seluruh relasi operator.

</details>

<details>
<summary><strong>E. Irreducibility Pm</strong></summary>

**Catatan:** Mengambil vektor tak nol dalam subrepresentasi belum menjamin bahwa vektor itu sendiri vektor bobot.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan irreducibility model polynomial dengan isolasi komponen bobot dan jangkauan operator penaik-penurun.
- **Poin bahasan:** • memakai polynomial projection h untuk mengambil weight dari invariant subspace; • iterasi e/f dengan coefficients nonzero; • mendapat seluruh basis
- **Definisi & notasi:** Subrepresentasi adalah subruang yang invariant terhadap semua operator representasi. Bobot h yang berbeda memungkinkan proyeksi polinomial, kemudian koefisien nonzero E, F menghubungkan seluruh basis Pm. Notasi lokal: W⊆Pm nonzero invariant.
- **Rumus & prosedur:** 1) Polynomial projections H mengisolasi satu vi dari nonzero member W. 2) Iterasi E, F dengan coefficients interior nonzero menjangkau semua vj, sehingga W=Pm.
- **Contoh & latihan:** Contoh: Untuk P2, polinomial proyeksi (H(H+2I))/8 mengambil komponen v₀ dari v₀+v₁+v₂, lalu Fv₀=2v₁ dan F²v₀=2v₂. Latihan: Bangun polinomial dalam H yang mengambil v₁ dari jumlah basis yang sama dan jelaskan bagaimana E, F menjangkau seluruh P2.
- **Batas & asumsi:** m≥0 dan field C; argumen proyeksi memerlukan bobot berbeda serta koefisien interior yang tidak lenyap.
- **Keterkaitan:** Alat: B30-13A, B30-13E, B30-14A, B30-15A, B30-17B, B30-17C, B30-17D; Pemakai: B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Penggunaan hasil: Membuktikan irreducibility model polynomial dengan isolasi komponen bobot dan jangkauan operator penaik-penurun. Selanjutnya, bangun polinomial dalam H yang mengambil v₁ dari jumlah basis yang sama dan jelaskan bagaimana E, F menjangkau seluruh P2; Catatan: Mengambil vektor tak nol dalam subrepresentasi belum menjamin bahwa vektor itu sendiri vektor bobot.

</details>

</details>

<details>
<summary><strong>Bab 18: Ekstensi sentral elementer</strong></summary>

**Catatan:** Cocycle condition diturunkan dari Jacobi, bukan diasumsikan teori kohomologi umum. Definisi Bab: ψ:L×L→k alternating; Lψ=L⊕kz, [(x, a), (y, b)]=([x, y], ψ(x, y)). Batas Bab: Tidak membangun H² atau classification ekstensi Lie.

<details>
<summary><strong>A. Condition Jacobi central</strong></summary>

**Catatan:** Cocycle condition diturunkan dari Jacobi, bukan diasumsikan teori kohomologi umum.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan Jacobi dan pisahkan L-component dengan central component dan memeriksa alasannya pada “Condition Jacobi central”.
- **Poin bahasan:** • menghitung central component cyclic sum; • memperolehψ([x, y], z)+ψ([y, z], x)+ψ([z, x], y)=0; • memeriksa other component
- **Definisi & notasi:** Notasi lokal: Lψ=L⊕kz, ψ alternating.
- **Rumus & prosedur:** 1) Expand Jacobi dan pisahkan L-component dengan central component. 2) L-component nol; central componentΣcyc ψ([x, y], z) harus nol dan condition ini juga cukup.
- **Contoh & latihan:** Pada L abelian setiap alternating ψ memenuhi condition.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-06A; Pemakai: B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: Pemeriksaan Bab pada B30-18E; Catatan: Titik verifikasi Bab: Bracket images di Lψ′ bernilai([x, y], ψ′(x, y)) / equality iffψ′−ψ=λ[, ].

</details>

<details>
<summary><strong>B. Center extension</strong></summary>

**Catatan:** Cocycle condition diturunkan dari Jacobi, bukan diasumsikan teori kohomologi umum.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Formula bracket memberi [z, (x, a)]=0, sehingga kernel p central” pada “Center extension”.
- **Poin bahasan:** • membuktikan appended z commute dengan semua; • projection ke L hom onto; • kernel central line
- **Definisi & notasi:** Notasi lokal: p:Lψ→L, z=(0, 1).
- **Rumus & prosedur:** 1) Formula bracket memberi [z, (x, a)]=0, sehingga kernel p central. 2) p menjaga bracket dan onto, memberi central extension tepat.
- **Contoh & latihan:** Center total bisa lebih besar dari kernel.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-06A, B30-11D, B30-18A; Pemakai: B30-18C, B30-18D, B30-18E; Orientasi: Pemeriksaan Bab pada B30-18E; Catatan: Titik verifikasi Bab: Bracket images di Lψ′ bernilai([x, y], ψ′(x, y)) / equality iffψ′−ψ=λ[, ].

</details>

<details>
<summary><strong>C. Heisenberg dari extension</strong></summary>

**Catatan:** Cocycle condition diturunkan dari Jacobi, bukan diasumsikan teori kohomologi umum.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Cocycle condition otomatis karena semua brackets base nol” pada “Heisenberg dari extension”.
- **Poin bahasan:** • memakai L=k² abelian, ψ((a, b), (c, d))=ad−bc; • memilih lifted basis; • mendapat [x, y]=z
- **Definisi & notasi:** Notasi lokal: L=k² abelian, ψ((a, b), (c, d))=ad−bc.
- **Rumus & prosedur:** 1) Cocycle condition otomatis karena semua brackets base nol. 2) Lift basis x, y menghasilkanψ(x, y)=1, sehingga[x, y]=z, algebra Heisenberg.
- **Contoh & latihan:** Cocycle nonzero menghasilkan nonabelian H. Pada abelian Q², ψ((a, b), (c, d))=ad−bc otomatis cocycle. Lifts x, y memberi [x, y]=z dan brackets dengan z nol, sehingga extension H. Karena quotient abelian dan ψ≠0, tidak ada Lie section.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-01D, B30-06A, B30-18A, B30-18B; Pemakai: B30-18E; Orientasi: Pemeriksaan Bab pada B30-18E; Catatan: Titik verifikasi Bab: Bracket images di Lψ′ bernilai([x, y], ψ′(x, y)) / equality iffψ′−ψ=λ[, ].

</details>

<details>
<summary><strong>D. Ganti splitting</strong></summary>

**Catatan:** Cocycle condition diturunkan dari Jacobi, bukan diasumsikan teori kohomologi umum.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung T bracket di Lψ:([x, y], ψ(x, y)+λ[x, y]) dan memeriksa alasannya pada “Ganti splitting”.
- **Poin bahasan:** • memakai linear λ:L→k dan T(x, a)=(x, a+λx); • membandingkan brackets; • memperolehψ′−ψ=λ([x, y]) untuk T:Lψ→Lψ′
- **Definisi & notasi:** Notasi lokal: T(x, a)=(x, a+λx).
- **Rumus & prosedur:** 1) Hitung T bracket di Lψ:([x, y], ψ(x, y)+λ[x, y]). 2) Bracket images di Lψ′ bernilai([x, y], ψ′(x, y)); equality iffψ′−ψ=λ[, ].
- **Contoh & latihan:** Pada abelian base perubahan splitting tidak menghapus ψ nonzero.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-06A, B30-18A, B30-18B; Pemakai: B30-18E; Orientasi: Pemeriksaan Bab pada B30-18E; Catatan: Titik verifikasi Bab: Bracket images di Lψ′ bernilai([x, y], ψ′(x, y)) / equality iffψ′−ψ=λ[, ].

</details>

<details>
<summary><strong>E. Split extension trivial</strong></summary>

**Catatan:** Cocycle condition diturunkan dari Jacobi, bukan diasumsikan teori kohomologi umum.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “s[x, y]=[sx, sy] bilaψ=0, memberi splitting Lie” pada “Split extension trivial”.
- **Poin bahasan:** • memilih ψ=0; • menunjukkan direct sum Lie; • membedakan existence linear section dan Lie section
- **Definisi & notasi:** Notasi lokal: ψ=0 dan section s(x)=(x, 0).
- **Rumus & prosedur:** 1) s[x, y]=[sx, sy] bilaψ=0, memberi splitting Lie. 2) Untuk abelian base denganψ≠0, bracket lifts tetapψz tidak nol, sehingga tidak ada Lie splitting.
- **Contoh & latihan:** Setiap vector-space sequence split, tetapi Heisenberg tidak split sebagai Lie extension abelian base.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-01C, B30-06A, B30-18A, B30-18B, B30-18C, B30-18D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Ekstensi sentral elementer; Catatan: Titik verifikasi Bab: Bracket images di Lψ′ bernilai([x, y], ψ′(x, y)) / equality iffψ′−ψ=λ[, ].

</details>

</details>

<details>
<summary><strong>Bab 19: Dossier Lie dan pemilik hasil</strong></summary>

**Catatan:** Sertifikat harus mencakup bracket, Jacobi, map dan batas field. Definisi Bab: k=Q atau C untuk dossier; structure constants, ideals dan representations dinyatakan eksplisit. Batas Bab: Tanpa Engel theorem, Lie theorem, PBW, Killing classification atau Lie manifold.

<details>
<summary><strong>A. Dossier tiga dimensi</strong></summary>

**Catatan:** Sertifikat harus mencakup bracket, Jacobi, map dan batas field.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung table brackets lalu center dari equations[v, x]=[v, y]=0 dan memeriksa alasannya pada “Dossier tiga dimensi”.
- **Poin bahasan:** • mulai tabel Heisenberg; • validasi axioms; • hitung center dan quotient
- **Definisi & notasi:** Notasi lokal: H basis x, y, z.
- **Rumus & prosedur:** 1) Hitung table brackets lalu center dari equations[v, x]=[v, y]=0. 2) Projection H→H/kz memberi abelian2 dimension dan γ3=0, sebagai certificate lengkap.
- **Contoh & latihan:** Beri certificate class2 dan abelianization dimension2. Untuk H, derived dimensions3, 1, 0 dan lower central dimensions3, 1, 0 cocok, sedangkan Borel2 memberi 2, 1, 0 versus2, 1, 1, … . Dossier perlu kedua series agar solvability tidak disalahartikan sebagai nilpotency.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-11C, B30-17E; Pemakai: B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Pemeriksaan Bab pada B30-19E; Catatan: Titik verifikasi Bab: Semua inner derivations image-nya central, tetapi Dx=x tidak central, sehingga D outer.

</details>

<details>
<summary><strong>B. Dossier dua seri</strong></summary>

**Catatan:** Sertifikat harus mencakup bracket, Jacobi, map dan batas field.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan derived masing-masing ke lalu0, dan kz lalu0 dan memeriksa alasannya pada “Dossier dua seri”.
- **Poin bahasan:** • bandingkan Borel2 dan H; • hitung derived dan lower central; • jelaskan solvable versus nilpotent
- **Definisi & notasi:** Notasi lokal: Borel2 dan H.
- **Rumus & prosedur:** 1) Tulis derived masing-masing ke lalu0, dan kz lalu0. 2) Lower central Borel stabil ke, sedangkan H mencapai0, sehingga dua notions terpisah.
- **Contoh & latihan:** Borel2 solvable nonnilpotent, H nilpotent. Untuk H, derived dimensions3, 1, 0 dan lower central dimensions3, 1, 0 cocok, sedangkan Borel2 memberi 2, 1, 0 versus2, 1, 1, … . Dossier perlu kedua series agar solvability tidak disalahartikan sebagai nilpotency.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-06C, B30-10C, B30-11B, B30-17E, B30-19A; Pemakai: B30-19E; Orientasi: Pemeriksaan Bab pada B30-19E; Catatan: Titik verifikasi Bab: Semua inner derivations image-nya central, tetapi Dx=x tidak central, sehingga D outer.

</details>

<details>
<summary><strong>C. Dossier representasi polynomial</strong></summary>

**Catatan:** Sertifikat harus mencakup bracket, Jacobi, map dan batas field.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun E, F, H pada(v0, v1, v₂) memakai coefficients i dan 2−i dan memeriksa alasannya pada “Dossier representasi polynomial”.
- **Poin bahasan:** • tulis matrices e, f, h untuk m=2; • cek relasi dan invariant weight argument; • tentukan dimensi
- **Definisi & notasi:** Notasi lokal: Pm untuk m=2.
- **Rumus & prosedur:** 1) Susun E, F, H pada(v0, v1, v₂) memakai coefficients i dan 2−i. 2) Periksa commutator EF−FE=H dan weights2, 0, −2; projections dan raising/lowering membuktikan irreducibility.
- **Contoh & latihan:** Ini irreducible3 dimensi atas C, bukan claim semua field.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E, B30-19A; Pemakai: B30-19E; Orientasi: Pemeriksaan Bab pada B30-19E; Catatan: Titik verifikasi Bab: Semua inner derivations image-nya central, tetapi Dx=x tidak central, sehingga D outer.

</details>

<details>
<summary><strong>D. Dossier outer derivation</strong></summary>

**Catatan:** Sertifikat harus mencakup bracket, Jacobi, map dan batas field.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Leibniz[x, y] memberi Dz=2z=[x, y]+[x, y]” pada “Dossier outer derivation”.
- **Poin bahasan:** • bangun D diag(1, 1, 2) pada H; • cek Leibniz; • bandingkan image inner di center
- **Definisi & notasi:** Notasi lokal: D=diag(1, 1, 2) pada H.
- **Rumus & prosedur:** 1) Leibniz[x, y] memberi Dz=2z=[x, y]+[x, y]. 2) Semua inner derivations image-nya central, tetapi Dx=x tidak central, sehingga D outer.
- **Contoh & latihan:** D tidak inner karena Dx=x bukan central.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-06C, B30-08E, B30-11B, B30-11E, B30-17E, B30-19A; Pemakai: B30-19E; Orientasi: Pemeriksaan Bab pada B30-19E; Catatan: Titik verifikasi Bab: Semua inner derivations image-nya central, tetapi Dx=x tidak central, sehingga D outer.

</details>

<details>
<summary><strong>E. Peta pemilik Lie</strong></summary>

**Catatan:** Sertifikat harus mencakup bracket, Jacobi, map dan batas field.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Klasifikasikan equationρ[x, y]=[ρx, ρy] sebagai representation Lie danρ(gh)=ρgρh sebagai representation grup” pada “Peta pemilik Lie”.
- **Poin bahasan:** • gunakan linear algebra Buku09 dan tensor29; • bedakan module23 dan group representation31; • batasi differential language
- **Definisi & notasi:** Notasi lokal: Aksi Lie linear versus aksi grup.
- **Rumus & prosedur:** 1) Klasifikasikan equationρ[x, y]=[ρx, ρy] sebagai representation Lie danρ(gh)=ρgρh sebagai representation grup. 2) Tensor construction29 dipakai pada kedua domain dengan rumus berbeda; tidak menyimpulkan integrasi Lie group.
- **Contoh & latihan:** Representasi Lie milik30, grup finite milik31, manifold milik Geometri.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E, B30-19A, B30-19B, B30-19C, B30-19D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Dossier Lie dan pemilik hasil; Catatan: Titik verifikasi Bab: Semua inner derivations image-nya central, tetapi Dx=x tidak central, sehingga D outer.

</details>

</details>
