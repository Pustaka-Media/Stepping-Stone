# Aljabar Lie: Komutator, Homomorfisme, dan Representasi Dasar

## Daftar Bab Buku 30

<details>
<summary><strong>Bab 1: Aksioma bracket dan characteristic</strong></summary>

**Catatan:** Batas: aljabar Lie — komutator, turunan, homomorfisme, dan contoh klasik termasuk representasi dasar. Grup Lie beserta sisi manifoldnya menjadi milik cabang Geometri dan Topologi; teori grup abstrak di Buku 12–16. Alternating lebih aman daripada skew sebagai aksioma. Definisi Bab: k field, L vector space, [−, −] bilinear, [x,x]=0 dan Jacobi cyclic sum nol. Batas Bab: Contoh struktural inti atas Q atau C kecuali counterexample char2.

<details>
<summary><strong>A. Bilinear bracket</strong></summary>

**Catatan:** Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Pada kasus [2a+b,c], [a,c]=a, [b,c]=b, koefisien a pada [2a+b,c] bernilai 2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien a pada [2a+b,c] untuk data [2a+b,c], [a,c]=a, [b,c]=b dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • memeriksa additivity dan scalar kedua slot; • membedakan bracket dan perkalian scalar; • mendefinisikan structure constants
- **Definisi & notasi:** Braket Lie adalah peta bilinear alternating pada ruang vektor yang memenuhi identitas Jacobi; karakteristik medan tetap menentukan konsekuensi tanda. Pada bilinear bracket, koefisien a pada [2a+b,c] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: [ei, ej]=Σr cijr er. Bracket alternating: [x,x]=0.
- **Rumus & prosedur:** 1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi [2a+b,c], [a,c]=a, [b,c]=b; substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien a pada [2a+b,c]. 2) Hitung koefisien a pada [2a+b,c] dari data [2a+b,c], [a,c]=a, [b,c]=b dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: [ei, ej]=Σk cijk ek. Pada basis a, b, c dengan [a, b]=a, [b, c]=b, [c, a]=c, Jacobi triple (a, b, c) memberi a+b+c≠0. Bandingkan bracket nol Q³, yang Jacobi 0 pada setiap triple meski dimension 3. Pada masukan [2a+b,c], [a,c]=a, [b,c]=b, koefisien a pada [2a+b,c] dihitung 2 × 1 = 2. Latihan: membedakan bracket dan perkalian scalar dengan masukan [2a+b,c], [a,c]=a, [b,c]=b; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-01A: masukan [2a+b,c], [a,c]=a, [b,c]=b hanya menguji koefisien a pada [2a+b,c]; uji alternating tidak menggantikan pemeriksaan Jacobi.
- **Keterkaitan:** Alat: —; Pemakai: B30-01B, B30-01C, B30-01D, B30-01E, B30-02A, B30-02B, B30-02C, B30-02D, B30-02E, B30-05A, B30-05B, B30-05C, B30-05D, B30-05E; Orientasi: Untuk melanjutkan ke Alternating menghasilkan skew, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Bilinear bracket; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [2a+b,c], [a,c]=a, [b,c]=b; 2 × 1 = 2 memeriksa koefisien a pada [2a+b,c]. Karena itu, jangan abaikan bahwa uji alternating tidak menggantikan pemeriksaan Jacobi

</details>

<details>
<summary><strong>B. Alternating menghasilkan skew</strong></summary>

**Catatan:** B30-01B — Alternating menghasilkan skew: Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Data [x+y,x+y], [x,y]=4e, [y,x]=−4e memberi koefisien e pada [x+y,x+y]=4 − 4 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e pada [x+y,x+y] untuk data [x+y,x+y], [x,y]=4e, [y,x]=−4e dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • mengembangkan [x+y, x+y]=0; • menghapus diagonal; • memperoleh [x, y]=−[y, x]
- **Definisi & notasi:** Braket Lie adalah peta bilinear alternating pada ruang vektor yang memenuhi identitas Jacobi; karakteristik medan tetap menentukan konsekuensi tanda. Pada alternating menghasilkan skew, koefisien e pada [x+y,x+y] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: x, y∈L, [x,x]=0.
- **Rumus & prosedur:** 1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi [x+y,x+y], [x,y]=4e, [y,x]=−4e; substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien e pada [x+y,x+y]. 2) Hitung koefisien e pada [x+y,x+y] dari data [x+y,x+y], [x,y]=4e, [y,x]=−4e dengan substitusi eksak 4 − 4 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Dalam char2 diagonal tetap aksioma terpisah. Pada basis a, b, c dengan [a, b]=a, [b, c]=b, [c, a]=c, Jacobi triple (a, b, c) memberi a+b+c≠0. Bandingkan bracket nol Q³, yang Jacobi 0 pada setiap triple meski dimension 3. Pada masukan [x+y,x+y], [x,y]=4e, [y,x]=−4e, koefisien e pada [x+y,x+y] dihitung 4 − 4 = 0. Latihan: menghapus diagonal dengan masukan [x+y,x+y], [x,y]=4e, [y,x]=−4e; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k field arbitrary; termasuk characteristic2, alternating tetap aksioma. Batas unit B30-01B: masukan [x+y,x+y], [x,y]=4e, [y,x]=−4e hanya menguji koefisien e pada [x+y,x+y]; uji alternating tidak menggantikan pemeriksaan Jacobi.
- **Keterkaitan:** Alat: B30-01A; Pemakai: B30-01C, B30-01D, B30-01E, B30-02A, B30-02B, B30-02C, B30-02D, B30-02E; Orientasi: Untuk melanjutkan ke Jacobi dalam dua bentuk, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Alternating menghasilkan skew; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 4 − 4 = 0; substitusi [x+y,x+y], [x,y]=4e, [y,x]=−4e memberi koefisien e pada [x+y,x+y] tersebut. uji alternating tidak menggantikan pemeriksaan Jacobi

</details>

<details>
<summary><strong>C. Jacobi dalam dua bentuk</strong></summary>

**Catatan:** Untuk Jacobi dalam dua bentuk, periksa hal ini: Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Data [e,[h,f]] dan [[e,h],f] pada sl2(Q) memberi koefisien h pada kedua sisi identitas derivasi=−2 × 1 = -2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien h pada kedua sisi identitas derivasi untuk data [e,[h,f]] dan [[e,h],f] pada sl2(Q) dan menjelaskan peran hipotesis yang membuat nilai -2 berlaku.
- **Poin bahasan:** • mengganti [z, x] dengan −[x, z]; • menyusun cyclic sum; • memperoleh ad_x derivation identity
- **Definisi & notasi:** Braket Lie adalah peta bilinear alternating pada ruang vektor yang memenuhi identitas Jacobi; karakteristik medan tetap menentukan konsekuensi tanda. Pada jacobi dalam dua bentuk, koefisien h pada kedua sisi identitas derivasi menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: J(x, y, z) cyclic Jacobi.
- **Rumus & prosedur:** 1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi [e,[h,f]] dan [[e,h],f] pada sl2(Q); substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien h pada kedua sisi identitas derivasi. 2) Hitung koefisien h pada kedua sisi identitas derivasi dari data [e,[h,f]] dan [[e,h],f] pada sl2(Q) dengan substitusi eksak −2 × 1 = -2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: [x, [y, z]]=[[x, y], z]+[y, [x, z]]. Pada masukan [e,[h,f]] dan [[e,h],f] pada sl2(Q), koefisien h pada kedua sisi identitas derivasi dihitung −2 × 1 = -2. Latihan: menyusun cyclic sum dengan masukan [e,[h,f]] dan [[e,h],f] pada sl2(Q); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-01C: masukan [e,[h,f]] dan [[e,h],f] pada sl2(Q) hanya menguji koefisien h pada kedua sisi identitas derivasi; uji alternating tidak menggantikan pemeriksaan Jacobi.
- **Keterkaitan:** Alat: B30-01A, B30-01B; Pemakai: B30-01D, B30-01E, B30-02A, B30-02B, B30-02C, B30-02D, B30-02E, B30-04A, B30-04B, B30-04C, B30-04D, B30-04E, B30-07A, B30-07B, B30-07C, B30-07D, B30-07E, B30-18A, B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: Untuk melanjutkan ke Lie algebra abelian, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Jacobi dalam dua bentuk; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada [e,[h,f]] dan [[e,h],f] pada sl2(Q); −2 × 1 = -2 memeriksa koefisien h pada kedua sisi identitas derivasi. Batasnya: uji alternating tidak menggantikan pemeriksaan Jacobi

</details>

<details>
<summary><strong>D. Lie algebra abelian</strong></summary>

**Catatan:** Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Pada kasus [2x+3y,x−y] pada aljabar Lie abelian, koefisien setiap basis pada bracket bernilai 0 × 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien setiap basis pada bracket untuk data [2x+3y,x−y] pada aljabar Lie abelian dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • memberi bracket identik nol; • memeriksa Jacobi tanpa syarat dimensi; • membedakan abelian dan zero space
- **Definisi & notasi:** Braket Lie adalah peta bilinear alternating pada ruang vektor yang memenuhi identitas Jacobi; karakteristik medan tetap menentukan konsekuensi tanda. Pada lie algebra abelian, koefisien setiap basis pada bracket menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L=k², [x, y]=0.
- **Rumus & prosedur:** 1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi [2x+3y,x−y] pada aljabar Lie abelian; substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien setiap basis pada braket. 2) Hitung koefisien setiap basis pada braket dari data [2x+3y,x−y] pada aljabar Lie abelian dengan substitusi eksak 0 × 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Q² dengan bracket 0 tetap Lie algebra nonzero. Pada masukan [2x+3y,x−y] pada aljabar Lie abelian, koefisien setiap basis pada bracket dihitung 0 × 1 = 0. Latihan: memeriksa Jacobi tanpa syarat dimensi dengan masukan [2x+3y,x−y] pada aljabar Lie abelian; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-01D: masukan [2x+3y,x−y] pada aljabar Lie abelian hanya menguji koefisien setiap basis pada bracket; uji alternating tidak menggantikan pemeriksaan Jacobi.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: B30-18C; Orientasi: Untuk melanjutkan ke Sertifikat bracket gagal, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Lie algebra abelian; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [2x+3y,x−y] pada aljabar Lie abelian; 0 × 1 = 0 memeriksa koefisien setiap basis pada bracket. Karena itu, jangan abaikan bahwa uji alternating tidak menggantikan pemeriksaan Jacobi

</details>

<details>
<summary><strong>E. Sertifikat bracket gagal</strong></summary>

**Catatan:** B30-01E — Sertifikat bracket gagal: Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Data Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c memberi koefisien a pada jumlah Jacobi=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien a pada jumlah Jacobi untuk data Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memilih structure constants bilinear alternating; • mengevaluasi Jacobi pada triple basis; • memberi witness nonzero
- **Definisi & notasi:** Braket Lie adalah peta bilinear alternating pada ruang vektor yang memenuhi identitas Jacobi; karakteristik medan tetap menentukan konsekuensi tanda. Pada sertifikat bracket gagal, koefisien a pada jumlah Jacobi menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: a, b, c independent, [a, b]=a, [b, c]=b, [c, a]=c.
- **Rumus & prosedur:** 1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c; substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien a pada jumlah Jacobi. 2) Hitung koefisien a pada jumlah Jacobi dari data Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Di basis a, b, c, set [a, b]=a, [b, c]=b, [c, a]=c; cyclic Jacobi=a+b+c. Pada masukan Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c, koefisien a pada jumlah Jacobi dihitung 1 × 1 = 1. Latihan: mengevaluasi Jacobi pada triple basis dengan masukan Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-01E: masukan Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c hanya menguji koefisien a pada jumlah Jacobi; uji alternating tidak menggantikan pemeriksaan Jacobi.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: —; Orientasi: Untuk melanjutkan ke Komutator dari algebra asosiatif, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Sertifikat bracket gagal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c; 1 × 1 = 1 memeriksa koefisien a pada jumlah Jacobi. uji alternating tidak menggantikan pemeriksaan Jacobi

</details>

</details>

<details>
<summary><strong>Bab 2: Komutator dari algebra asosiatif</strong></summary>

**Catatan:** Pembatalan words membuktikan Jacobi umum, bukan sampling matrix. Definisi Bab: A associative k-algebra, [x, y]=xy−yx; gln(k)=Mn(k) dengan bracket ini. Batas Bab: A tidak harus commutative; Lie bracket tidak associative umumnya.

<details>
<summary><strong>A. Alternating komutator</strong></summary>

**Catatan:** Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Pada kasus [X,X] untuk X=2E12+3E21, entri (1,1) pada komutator dengan dirinya bernilai 2 × 3 − 3 × 2 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan entri (1,1) pada komutator dengan dirinya untuk data [X,X] untuk X=2E12+3E21 dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • menghitung xx−xx; • memakai distributivity untuk bilinear; • menyatakan semua characteristic
- **Definisi & notasi:** Komutator pada aljabar asosiatif didefinisikan sebagai xy−yx; asosiativitas dan distributivitas, bukan uji contoh terbatas, menjamin identitas Lie. Pada alternating komutator, entri (1,1) pada komutator dengan dirinya menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: A associative, [x, y]=xy−yx.
- **Rumus & prosedur:** 1) Kembangkan komutator atau jumlah Jacobi pada relasi [X,X] untuk X=2E12+3E21 memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi entri (1,1) pada komutator dengan dirinya terlihat. 2) Hitung entri (1,1) pada komutator dengan dirinya dari data [X,X] untuk X=2E12+3E21 dengan substitusi eksak 2 × 3 − 3 × 2 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: [I, X]=0. E12E21=E11 dan E21E12=E22, sehingga[E12, E21]=diag(1, −1). Trace0. Hitung [h, E12]=2E12 untuk h diagonal tersebut, lalu bandingkan nested bracket associative yang gagal. Pada masukan [X,X] untuk X=2E12+3E21, entri (1,1) pada komutator dengan dirinya dihitung 2 × 3 − 3 × 2 = 0. Latihan: memakai distributivity untuk bilinear dengan masukan [X,X] untuk X=2E12+3E21; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-02A: masukan [X,X] untuk X=2E12+3E21 hanya menguji entri (1,1) pada komutator dengan dirinya; pembatalan kata memerlukan asosiativitas.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: B30-02B, B30-02C, B30-02D, B30-02E; Orientasi: Untuk melanjutkan ke Pembatalan Jacobi, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Alternating komutator; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 2 × 3 − 3 × 2 = 0; substitusi [X,X] untuk X=2E12+3E21 memberi entri (1,1) pada komutator dengan dirinya tersebut. Karena itu, jangan abaikan bahwa pembatalan kata memerlukan asosiativitas

</details>

<details>
<summary><strong>B. Pembatalan Jacobi</strong></summary>

**Catatan:** B30-02B — Pembatalan Jacobi: Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Data ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − memberi koefisien xyz pada jumlah Jacobi komutator=1 − 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien xyz pada jumlah Jacobi komutator untuk data ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • mengembangkan [x, [y, z]] dan dua cyclic terms; • memasangkan dua belas suku; • memakai associativity A
- **Definisi & notasi:** Komutator pada aljabar asosiatif didefinisikan sebagai xy−yx; asosiativitas dan distributivitas, bukan uji contoh terbatas, menjamin identitas Lie. Pada pembatalan jacobi, koefisien xyz pada jumlah Jacobi komutator menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: words xyz di free associative algebra.
- **Rumus & prosedur:** 1) Kembangkan komutator atau jumlah Jacobi pada relasi ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi koefisien xyz pada jumlah Jacobi komutator terlihat. 2) Hitung koefisien xyz pada jumlah Jacobi komutator dari data ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − dengan substitusi eksak 1 − 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: xyz−xzy−yzx+zyx ditambah cyclic terms menjadi 0. E12E21=E11 dan E21E12=E22, sehingga[E12, E21]=diag(1, −1). Trace0. Hitung [h, E12]=2E12 untuk h diagonal tersebut, lalu bandingkan nested bracket associative yang gagal. Pada masukan ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali −, koefisien xyz pada jumlah Jacobi komutator dihitung 1 − 1 = 0. Latihan: memasangkan dua belas suku dengan masukan ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali −; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-02B: masukan ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − hanya menguji koefisien xyz pada jumlah Jacobi komutator; pembatalan kata memerlukan asosiativitas.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C, B30-02A; Pemakai: B30-02C; Orientasi: Untuk melanjutkan ke Matrix units, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Pembatalan Jacobi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 1 − 1 = 0; substitusi ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − memberi koefisien xyz pada jumlah Jacobi komutator tersebut. pembatalan kata memerlukan asosiativitas

</details>

<details>
<summary><strong>C. Matrix units</strong></summary>

**Catatan:** Untuk Matrix units, periksa hal ini: Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Data [E12,E23] dengan EijEkl=δjkEil memberi koefisien E13 pada braket matriks satuan=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien E13 pada braket matriks satuan untuk data [E12,E23] dengan EijEkl=δjkEil dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai Eij Ekl=δjk Eil; • menurunkan bracket formula; • memeriksa dua index
- **Definisi & notasi:** Komutator pada aljabar asosiatif didefinisikan sebagai xy−yx; asosiativitas dan distributivitas, bukan uji contoh terbatas, menjamin identitas Lie. Pada matrix units, koefisien E13 pada braket matriks satuan menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Eij matrix units.
- **Rumus & prosedur:** 1) Kembangkan komutator atau jumlah Jacobi pada relasi [E12,E23] dengan EijEkl=δjkEil memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi koefisien E13 pada braket matriks satuan terlihat. 2) Hitung koefisien E13 pada braket matriks satuan dari data [E12,E23] dengan EijEkl=δjkEil dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: [E12, E21]=E11−E22. E12E21=E11 dan E21E12=E22, sehingga[E12, E21]=diag(1, −1). Trace0. Hitung [h, E12]=2E12 untuk h diagonal tersebut, lalu bandingkan nested bracket associative yang gagal. Pada masukan [E12,E23] dengan EijEkl=δjkEil, koefisien E13 pada braket matriks satuan dihitung 1 × 1 = 1. Latihan: menurunkan bracket formula dengan masukan [E12,E23] dengan EijEkl=δjkEil; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-02C: masukan [E12,E23] dengan EijEkl=δjkEil hanya menguji koefisien E13 pada braket matriks satuan; pembatalan kata memerlukan asosiativitas.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C, B30-02A, B30-02B; Pemakai: B30-02D, B30-02E, B30-03A, B30-03B, B30-03C, B30-03D, B30-03E, B30-11A, B30-11B, B30-11C, B30-11D, B30-11E, B30-13A, B30-13B, B30-13C, B30-13D, B30-13E, B30-13F; Orientasi: Untuk melanjutkan ke Trace commutator, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Matrix units; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada [E12,E23] dengan EijEkl=δjkEil; 1 × 1 = 1 memeriksa koefisien E13 pada braket matriks satuan. Batasnya: pembatalan kata memerlukan asosiativitas

</details>

<details>
<summary><strong>D. Trace commutator</strong></summary>

**Catatan:** Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Pada kasus tr([2E12,3E21]), jejak komutator dua matriks satuan bernilai 2 × 3 − 3 × 2 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan jejak komutator dua matriks satuan untuk data tr([2E12,3E21]) dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • menulis tr(XY)=Σij XijYji; • menukar indices; • memperoleh tr[X, Y]=0
- **Definisi & notasi:** Komutator pada aljabar asosiatif didefinisikan sebagai xy−yx; asosiativitas dan distributivitas, bukan uji contoh terbatas, menjamin identitas Lie. Pada trace commutator, jejak komutator dua matriks satuan menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: tr X=Σi Xii.
- **Rumus & prosedur:** 1) Kembangkan komutator atau jumlah Jacobi pada relasi tr([2E12,3E21]) memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi jejak komutator dua matriks satuan terlihat. 2) Hitung jejak komutator dua matriks satuan dari data tr([2E12,3E21]) dengan substitusi eksak 2 × 3 − 3 × 2 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: sln tertutup bracket, tanpa tertutup ordinary product. Pada masukan tr([2E12,3E21]), jejak komutator dua matriks satuan dihitung 2 × 3 − 3 × 2 = 0. Latihan: menukar indices dengan masukan tr([2E12,3E21]); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-02D: masukan tr([2E12,3E21]) hanya menguji jejak komutator dua matriks satuan; pembatalan kata memerlukan asosiativitas.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C, B30-02A, B30-02C; Pemakai: B30-13A; Orientasi: Untuk melanjutkan ke Bracket bukan associative, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Trace commutator; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 2 × 3 − 3 × 2 = 0; substitusi tr([2E12,3E21]) memberi jejak komutator dua matriks satuan tersebut. Karena itu, jangan abaikan bahwa pembatalan kata memerlukan asosiativitas

</details>

<details>
<summary><strong>E. Bracket bukan associative</strong></summary>

**Catatan:** B30-02E — Bracket bukan associative: Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Data [[h,e],f]−[h,[e,f]] pada sl2(Q) memberi koefisien h pada selisih bracket bersarang=2 × 1 − 0 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien h pada selisih bracket bersarang untuk data [[h,e],f]−[h,[e,f]] pada sl2(Q) dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menghitung dua nesting pada sl2; • membandingkan hasil; • menolak aksioma associative bracket
- **Definisi & notasi:** Komutator pada aljabar asosiatif didefinisikan sebagai xy−yx; asosiativitas dan distributivitas, bukan uji contoh terbatas, menjamin identitas Lie. Pada bracket bukan associative, koefisien h pada selisih bracket bersarang menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: e, f, h basis sl2.
- **Rumus & prosedur:** 1) Kembangkan komutator atau jumlah Jacobi pada relasi [[h,e],f]−[h,[e,f]] pada sl2(Q) memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi koefisien h pada selisih braket bersarang terlihat. 2) Hitung koefisien h pada selisih braket bersarang dari data [[h,e],f]−[h,[e,f]] pada sl2(Q) dengan substitusi eksak 2 × 1 − 0 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada sl2(Q), relasi [h, e]=2e, [e, f]=h memberi [[h, e], f]=2h tetapi [h, [e, f]]=[h, h]=0. Pada masukan [[h,e],f]−[h,[e,f]] pada sl2(Q), koefisien h pada selisih bracket bersarang dihitung 2 × 1 − 0 = 2. Latihan: membandingkan hasil dengan masukan [[h,e],f]−[h,[e,f]] pada sl2(Q); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Contoh sl2 atas Q dengan h≠0 dan 2 invertibel; tidak menggunakan associative multiplication sebagai braket. Batas unit B30-02E: masukan [[h,e],f]−[h,[e,f]] pada sl2(Q) hanya menguji koefisien h pada selisih bracket bersarang; pembatalan kata memerlukan asosiativitas.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C, B30-02A, B30-02C; Pemakai: —; Orientasi: Untuk melanjutkan ke Subalgebra dan generated subalgebra, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Bracket bukan associative; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 2 × 1 − 0 = 2; substitusi [[h,e],f]−[h,[e,f]] pada sl2(Q) memberi koefisien h pada selisih bracket bersarang tersebut. pembatalan kata memerlukan asosiativitas

</details>

</details>

<details>
<summary><strong>Bab 3: Subalgebra dan generated subalgebra</strong></summary>

**Catatan:** Span saja belum tentu tertutup bracket. Definisi Bab: S subspace L subalgebra bila[S, S]⊆S; generated subalgebra intersection semua yang memuat set. Batas Bab: Subalgebra bukan otomatis ideal.

<details>
<summary><strong>A. Uji closure basis</strong></summary>

**Catatan:** Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Pada kasus [h,e]=e pada S=span(h,e) dalam Borel2, koefisien e yang memastikan bracket tetap di S bernilai 1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e yang memastikan bracket tetap di S untuk data [h,e]=e pada S=span(h,e) dalam Borel2 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai bilinear bracket; • cukup memeriksa pasangan basis S; • menguji hasil dalam span
- **Definisi & notasi:** Subaljabar Lie adalah subruang linear yang tertutup terhadap braket; pembangkitan berarti mengambil irisan seluruh subaljabar yang memuat data awal. Pada uji closure basis, koefisien e yang memastikan bracket tetap di S menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: S=span(s1, …, sr).
- **Rumus & prosedur:** 1) Periksa ketertutupan subruang yang direntang pada relasi [h,e]=e pada S=ruang yang direntang oleh h,e dalam Borel2 terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung koefisien e yang memastikan braket tetap di S. 2) Hitung koefisien e yang memastikan braket tetap di S dari data [h,e]=e pada S=ruang yang direntang oleh h,e dalam Borel2 dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Upper triangular matrices subalgebra gl2. Di sl2(Q), ke dan kf masing-masing subalgebra satu dimension. Sum span(e, f) tidak closed karena[e, f]=h di luar. Generated subalgebra dari{e, f} harus menambah h, sehingga seluruh sl2. Pada masukan [h,e]=e pada S=span(h,e) dalam Borel2, koefisien e yang memastikan bracket tetap di S dihitung 1 × 1 = 1. Latihan: cukup memeriksa pasangan basis S dengan masukan [h,e]=e pada S=span(h,e) dalam Borel2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-03A: masukan [h,e]=e pada S=span(h,e) dalam Borel2 hanya menguji koefisien e yang memastikan bracket tetap di S; penutupan subruang internal tidak menyiratkan syarat ideal.
- **Keterkaitan:** Alat: B30-02C; Pemakai: B30-03B, B30-03C, B30-03D, B30-03E, B30-04A, B30-04B, B30-04C, B30-04D, B30-04E; Orientasi: Untuk melanjutkan ke Intersection subalgebras, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Uji closure basis; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [h,e]=e pada S=span(h,e) dalam Borel2; 1 × 1 = 1 memeriksa koefisien e yang memastikan bracket tetap di S. Karena itu, jangan abaikan bahwa penutupan subruang internal tidak menyiratkan syarat ideal

</details>

<details>
<summary><strong>B. Intersection subalgebras</strong></summary>

**Catatan:** B30-03B — Intersection subalgebras: Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Data span(h,e) ∩ span(h,f) dalam sl2(Q) memberi dimensi irisan dua subaljabar=2 + 2 − 3 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi irisan dua subaljabar untuk data span(h,e) ∩ span(h,f) dalam sl2(Q) dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mengambil elemen di semua subalgebra; • menjaga sum dan bracket; • memperoleh subalgebra
- **Definisi & notasi:** Subaljabar Lie adalah subruang linear yang tertutup terhadap braket; pembangkitan berarti mengambil irisan seluruh subaljabar yang memuat data awal. Pada intersection subalgebras, dimensi irisan dua subaljabar menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Si subalgebras.
- **Rumus & prosedur:** 1) Periksa ketertutupan subruang yang direntang pada relasi ruang yang direntang oleh h,e ∩ ruang yang direntang oleh h,f dalam sl2(Q) terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung dimensi irisan dua subaljabar. 2) Hitung dimensi irisan dua subaljabar dari data ruang yang direntang oleh h,e ∩ ruang yang direntang oleh h,f dalam sl2(Q) dengan substitusi eksak 2 + 2 − 3 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Generated subalgebra terdefinisi karena L kandidat. Di sl2(Q), ke dan kf masing-masing subalgebra satu dimension. Sum span(e, f) tidak closed karena[e, f]=h di luar. Generated subalgebra dari{e, f} harus menambah h, sehingga seluruh sl2. Pada masukan span(h,e) ∩ span(h,f) dalam sl2(Q), dimensi irisan dua subaljabar dihitung 2 + 2 − 3 = 1. Latihan: menjaga sum dan bracket dengan masukan span(h,e) ∩ span(h,f) dalam sl2(Q); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-03B: masukan span(h,e) ∩ span(h,f) dalam sl2(Q) hanya menguji dimensi irisan dua subaljabar; penutupan subruang internal tidak menyiratkan syarat ideal.
- **Keterkaitan:** Alat: B30-02C, B30-03A; Pemakai: B30-03C; Orientasi: Untuk melanjutkan ke Generation dengan bracket words, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Intersection subalgebras; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 2 + 2 − 3 = 1; substitusi span(h,e) ∩ span(h,f) dalam sl2(Q) memberi dimensi irisan dua subaljabar tersebut. penutupan subruang internal tidak menyiratkan syarat ideal

</details>

<details>
<summary><strong>C. Generation dengan bracket words</strong></summary>

**Catatan:** Untuk Generation dengan bracket words, periksa hal ini: Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Data subaljabar yang dibangkitkan e,f dengan [e,f]=h memberi dimensi span(e,f,h) sesudah satu bracket baru=1 + 1 + 1 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi span(e,f,h) sesudah satu bracket baru untuk data subaljabar yang dibangkitkan e,f dengan [e,f]=h dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • mulai span generator; • menambah brackets iteratif; • union tahap stabil di finite dimension
- **Definisi & notasi:** Subaljabar Lie adalah subruang linear yang tertutup terhadap braket; pembangkitan berarti mengambil irisan seluruh subaljabar yang memuat data awal. Pada generation dengan bracket words, dimensi span(e,f,h) sesudah satu bracket baru menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: S0=span A, S_(n+1)=Sn+[Sn, Sn].
- **Rumus & prosedur:** 1) Periksa ketertutupan subruang yang direntang pada relasi subaljabar yang dibangkitkan e,f dengan [e,f]=h terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung dimensi ruang yang direntang oleh e,f,h sesudah satu braket baru. 2) Hitung dimensi ruang yang direntang oleh e,f,h sesudah satu braket baru dari data subaljabar yang dibangkitkan e,f dengan [e,f]=h dengan substitusi eksak 1 + 1 + 1 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Dalam sl2, e dan f menghasilkan h lalu seluruh sl2. Pada masukan subaljabar yang dibangkitkan e,f dengan [e,f]=h, dimensi span(e,f,h) sesudah satu bracket baru dihitung 1 + 1 + 1 = 3. Latihan: menambah brackets iteratif dengan masukan subaljabar yang dibangkitkan e,f dengan [e,f]=h; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** L finite-dimensional agar iterasi subspace stabil; k=Q atau C untuk contoh. Batas unit B30-03C: masukan subaljabar yang dibangkitkan e,f dengan [e,f]=h hanya menguji dimensi span(e,f,h) sesudah satu bracket baru; penutupan subruang internal tidak menyiratkan syarat ideal.
- **Keterkaitan:** Alat: B30-02C, B30-03A, B30-03B; Pemakai: B30-03D; Orientasi: Untuk melanjutkan ke Sum subalgebra dapat gagal, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Generation dengan bracket words; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Jumlahkan kontribusi pada 1 + 1 + 1 = 3; data subaljabar yang dibangkitkan e,f dengan [e,f]=h memberi dimensi span(e,f,h) sesudah satu bracket baru tersebut. Batasnya: penutupan subruang internal tidak menyiratkan syarat ideal

</details>

<details>
<summary><strong>D. Sum subalgebra dapat gagal</strong></summary>

**Catatan:** Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Pada kasus [e,f]=h dengan S=Qe dan T=Qf, koefisien h yang berada di luar S+T bernilai 1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien h yang berada di luar S+T untuk data [e,f]=h dengan S=Qe dan T=Qf dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • menghitung cross brackets dua subalgebras; • menunjukkan hasil di luar sum; • memberi witness
- **Definisi & notasi:** Subaljabar Lie adalah subruang linear yang tertutup terhadap braket; pembangkitan berarti mengambil irisan seluruh subaljabar yang memuat data awal. Pada sum subalgebra dapat gagal, koefisien h yang berada di luar S+T menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: S=ke, T=kf di sl2.
- **Rumus & prosedur:** 1) Periksa ketertutupan subruang yang direntang pada relasi [e,f]=h dengan S=Qe dan T=Qf terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung koefisien h yang berada di luar S+T. 2) Hitung koefisien h yang berada di luar S+T dari data [e,f]=h dengan S=Qe dan T=Qf dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Qe dan Qf subalgebra sl2 tetapi span(e, f) bukan subalgebra. Pada masukan [e,f]=h dengan S=Qe dan T=Qf, koefisien h yang berada di luar S+T dihitung 1 × 1 = 1. Latihan: menunjukkan hasil di luar sum dengan masukan [e,f]=h dengan S=Qe dan T=Qf; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-03D: masukan [e,f]=h dengan S=Qe dan T=Qf hanya menguji koefisien h yang berada di luar S+T; penutupan subruang internal tidak menyiratkan syarat ideal.
- **Keterkaitan:** Alat: B30-02C, B30-03A, B30-03C; Pemakai: —; Orientasi: Untuk melanjutkan ke Subalgebra bukan ideal, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Sum subalgebra dapat gagal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [e,f]=h dengan S=Qe dan T=Qf; 1 × 1 = 1 memeriksa koefisien h yang berada di luar S+T. Karena itu, jangan abaikan bahwa penutupan subruang internal tidak menyiratkan syarat ideal

</details>

<details>
<summary><strong>E. Subalgebra bukan ideal</strong></summary>

**Catatan:** B30-03E — Subalgebra bukan ideal: Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Data [e,h]=−2e pada S=Qh memberi koefisien e yang membuktikan S bukan ideal=−2 × 1 = -2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e yang membuktikan S bukan ideal untuk data [e,h]=−2e pada S=Qh dan menjelaskan peran hipotesis yang membuat nilai -2 berlaku.
- **Poin bahasan:** • memeriksa bracket dengan elemen L di luar S; • membedakan closure internal; • memakai contoh
- **Definisi & notasi:** Subaljabar Lie adalah subruang linear yang tertutup terhadap braket; pembangkitan berarti mengambil irisan seluruh subaljabar yang memuat data awal. Pada subalgebra bukan ideal, koefisien e yang membuktikan S bukan ideal menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: S=kh di sl2.
- **Rumus & prosedur:** 1) Periksa ketertutupan subruang yang direntang pada relasi [e,h]=−2e pada S=Qh terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung koefisien e yang membuktikan S bukan ideal. 2) Hitung koefisien e yang membuktikan S bukan ideal dari data [e,h]=−2e pada S=Qh dengan substitusi eksak −2 × 1 = -2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Qh subalgebra sl2 tetapi[e, h]=−2e tidak di Qh. Pada masukan [e,h]=−2e pada S=Qh, koefisien e yang membuktikan S bukan ideal dihitung −2 × 1 = -2. Latihan: membedakan closure internal dengan masukan [e,h]=−2e pada S=Qh; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-03E: masukan [e,h]=−2e pada S=Qh hanya menguji koefisien e yang membuktikan S bukan ideal; penutupan subruang internal tidak menyiratkan syarat ideal.
- **Keterkaitan:** Alat: B30-02C, B30-03A; Pemakai: B30-06E; Orientasi: Untuk melanjutkan ke Ideal dan operasi ideal, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Subalgebra bukan ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada [e,h]=−2e pada S=Qh; −2 × 1 = -2 memeriksa koefisien e yang membuktikan S bukan ideal. penutupan subruang internal tidak menyiratkan syarat ideal

</details>

</details>

<details>
<summary><strong>Bab 4: Ideal dan operasi ideal</strong></summary>

**Catatan:** Ideal mensyaratkan bracket dengan seluruh algebra. Definisi Bab: I ideal bila[L, I]⊆I; center Z(L)={z:[z, L]=0}. Batas Bab: Semua linear spans dan sums di atas k yang tetap.

<details>
<summary><strong>A. Kernel sebagai ideal pendahuluan</strong></summary>

**Catatan:** Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Pada kasus φ(h)=1, φ(e)=0, [h,e]=e pada Borel2, dimensi ker φ=Qe bernilai 2 − 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi ker φ=Qe untuk data φ(h)=1, φ(e)=0, [h,e]=e pada Borel2 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memeriksa φ([x, i])=[φx, 0]=0; • menutup kernel; • menyebut φ bracket-preserving
- **Definisi & notasi:** Ideal Lie I adalah subruang dengan [L,I]⊆I; kondisi terhadap semua unsur L membuat kernel dan hasil bagi kompatibel dengan braket. Pada kernel sebagai ideal pendahuluan, dimensi ker φ=Qe menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: φ:L→M Lie hom, I=kerφ.
- **Rumus & prosedur:** 1) Periksa syarat ideal atau sentralitas pada relasi φ(h)=1, φ(e)=0, [h,e]=e pada Borel2; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan dimensi ker φ=Qe. 2) Hitung dimensi ker φ=Qe dari data φ(h)=1, φ(e)=0, [h,e]=e pada Borel2 dengan substitusi eksak 2 − 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Zero map memiliki kernel L. Pada Borel2 dengan [h, e]=e, derived ideal ke closed bracket dengan h dan e. Center solve[ah+be, h]=−be, [ah+be, e]=ae memberi a=b=0. Centralizer h=kh bukan ideal. Pada masukan φ(h)=1, φ(e)=0, [h,e]=e pada Borel2, dimensi ker φ=Qe dihitung 2 − 1 = 1. Latihan: menutup kernel dengan masukan φ(h)=1, φ(e)=0, [h,e]=e pada Borel2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-04A: masukan φ(h)=1, φ(e)=0, [h,e]=e pada Borel2 hanya menguji dimensi ker φ=Qe; ideal harus diuji terhadap seluruh aljabar.
- **Keterkaitan:** Alat: B30-01C, B30-03A; Pemakai: B30-04B, B30-04C, B30-04D, B30-04E, B30-06A, B30-06B, B30-06C, B30-06D, B30-06E; Orientasi: Untuk melanjutkan ke Sum dan intersection ideal, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Kernel sebagai ideal pendahuluan; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 2 − 1 = 1; substitusi φ(h)=1, φ(e)=0, [h,e]=e pada Borel2 memberi dimensi ker φ=Qe tersebut. Karena itu, jangan abaikan bahwa ideal harus diuji terhadap seluruh aljabar

</details>

<details>
<summary><strong>B. Sum dan intersection ideal</strong></summary>

**Catatan:** B30-04B — Sum dan intersection ideal: Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Data I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1 memberi dimensi I+J dengan rumus dim I+dim J−dim(I∩J)=1 + 2 − 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi I+J dengan rumus dim I+dim J−dim(I∩J) untuk data I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • mengembangkan[x, i+j]; • memakai closure masing-masing; • membuktikan intersection ideal
- **Definisi & notasi:** Ideal Lie I adalah subruang dengan [L,I]⊆I; kondisi terhadap semua unsur L membuat kernel dan hasil bagi kompatibel dengan braket. Pada sum dan intersection ideal, dimensi I+J dengan rumus dim I+dim J−dim(I∩J) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: I, J ideals.
- **Rumus & prosedur:** 1) Periksa syarat ideal atau sentralitas pada relasi I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan dimensi I+J dengan rumus dim I+dim J−dim(I∩J). 2) Hitung dimensi I+J dengan rumus dim I+dim J−dim(I∩J) dari data I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1 dengan substitusi eksak 1 + 2 − 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Sum dua ideals berbeda dari sum subalgebras umum. Pada masukan I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1, dimensi I+J dengan rumus dim I+dim J−dim(I∩J) dihitung 1 + 2 − 1 = 2. Latihan: memakai closure masing-masing dengan masukan I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-04B: masukan I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1 hanya menguji dimensi I+J dengan rumus dim I+dim J−dim(I∩J); ideal harus diuji terhadap seluruh aljabar.
- **Keterkaitan:** Alat: B30-01C, B30-03A, B30-04A; Pemakai: —; Orientasi: Untuk melanjutkan ke Derived algebra sebagai ideal, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Sum dan intersection ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 1 + 2 − 1 = 2; substitusi I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1 memberi dimensi I+J dengan rumus dim I+dim J−dim(I∩J) tersebut. ideal harus diuji terhadap seluruh aljabar

</details>

<details>
<summary><strong>C. Derived algebra sebagai ideal</strong></summary>

**Catatan:** Untuk Derived algebra sebagai ideal, periksa hal ini: Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Data peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e memberi peringkat peta bracket, yaitu dim[Borel2,Borel2]=peringkat([[0],[1]]) = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan peringkat peta bracket, yaitu dim[Borel2,Borel2] untuk data peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mendefinisikan [L, L] sebagai span brackets; • memakai Jacobi untuk invariance; • membuktikan ideal
- **Definisi & notasi:** Ideal Lie I adalah subruang dengan [L,I]⊆I; kondisi terhadap semua unsur L membuat kernel dan hasil bagi kompatibel dengan braket. Pada derived algebra sebagai ideal, peringkat peta bracket, yaitu dim[Borel2,Borel2] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: D=[L, L]=span{[x, y]}.
- **Rumus & prosedur:** 1) Periksa syarat ideal atau sentralitas pada relasi peta braket Λ²(Borel2)→Borel2 mengirim h∧e↦e; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan peringkat peta braket, yaitu dim[Borel2,Borel2]. 2) Hitung peringkat peta braket, yaitu dim[Borel2,Borel2] dari data peta braket Λ²(Borel2)→Borel2 mengirim h∧e↦e dengan substitusi eksak peringkat([[0],[1]]) = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Untuk upper triangular2×2, [L, L]=Q E12. Pada Borel2 dengan [h, e]=e, derived ideal ke closed bracket dengan h dan e. Center solve[ah+be, h]=−be, [ah+be, e]=ae memberi a=b=0. Centralizer h=kh bukan ideal. Pada masukan peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e, peringkat peta bracket, yaitu dim[Borel2,Borel2] dihitung peringkat([[0],[1]]) = 1. Latihan: memakai Jacobi untuk invariance dengan masukan peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-04C: masukan peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e hanya menguji peringkat peta bracket, yaitu dim[Borel2,Borel2]; ideal harus diuji terhadap seluruh aljabar.
- **Keterkaitan:** Alat: B30-01C, B30-03A, B30-04A; Pemakai: B30-09A, B30-09B, B30-09C, B30-09D, B30-09E; Orientasi: Untuk melanjutkan ke Center ideal, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Derived algebra sebagai ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Dengan urutan basis yang disebut pada peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e, hitung peringkat([[0], [1]])=1; hasil itu menguji peringkat peta bracket, yaitu dim[Borel2,Borel2]. Batasnya: ideal harus diuji terhadap seluruh aljabar

</details>

<details>
<summary><strong>D. Center ideal</strong></summary>

**Catatan:** Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Pada kasus A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3, dim Z(gl2(Q))=4−peringkat sistem komutator bernilai 4 − 3 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dim Z(gl2(Q))=4−peringkat sistem komutator untuk data A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • menghitung [x, z]=0; • menutup linear combination; • membedakan center dan centralizer
- **Definisi & notasi:** Ideal Lie I adalah subruang dengan [L,I]⊆I; kondisi terhadap semua unsur L membuat kernel dan hasil bagi kompatibel dengan braket. Pada center ideal, dim Z(gl2(Q))=4−peringkat sistem komutator menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Z(L)={z:[x, z]=0 semua x}.
- **Rumus & prosedur:** 1) Periksa syarat ideal atau sentralitas pada relasi A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan dim Z(gl2(Q))=4−peringkat sistem komutator. 2) Hitung dim Z(gl2(Q))=4−peringkat sistem komutator dari data A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3 dengan substitusi eksak 4 − 3 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Z(gl2)=Q I melalui matrix units. Pada Borel2 dengan [h, e]=e, derived ideal ke closed bracket dengan h dan e. Center solve[ah+be, h]=−be, [ah+be, e]=ae memberi a=b=0. Centralizer h=kh bukan ideal. Pada masukan A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3, dim Z(gl2(Q))=4−peringkat sistem komutator dihitung 4 − 3 = 1. Latihan: menutup linear combination dengan masukan A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-04D: masukan A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3 hanya menguji dim Z(gl2(Q))=4−peringkat sistem komutator; ideal harus diuji terhadap seluruh aljabar.
- **Keterkaitan:** Alat: B30-01C, B30-03A, B30-04A; Pemakai: B30-07C; Orientasi: Untuk melanjutkan ke Centralizer subalgebra, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Center ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 4 − 3 = 1; substitusi A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3 memberi dim Z(gl2(Q))=4−peringkat sistem komutator tersebut. Karena itu, jangan abaikan bahwa ideal harus diuji terhadap seluruh aljabar

</details>

<details>
<summary><strong>E. Centralizer subalgebra</strong></summary>

**Catatan:** B30-04E — Centralizer subalgebra: Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Data ad_h pada basis e,f,h berperingkat 2 dan berinti Qh memberi dim ker(ad_h)=3−peringkat(ad_h)=3 − 2 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dim ker(ad_h)=3−peringkat(ad_h) untuk data ad_h pada basis e,f,h berperingkat 2 dan berinti Qh dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mendefinisikan C_L(S) yang commute dengan S; • Jacobi membuktikan closure; • tidak menyebutnya selalu ideal
- **Definisi & notasi:** Ideal Lie I adalah subruang dengan [L,I]⊆I; kondisi terhadap semua unsur L membuat kernel dan hasil bagi kompatibel dengan braket. Pada centralizer subalgebra, dim ker(ad_h)=3−peringkat(ad_h) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: C_L(S)={x:[x, s]=0 semua s∈S}.
- **Rumus & prosedur:** 1) Periksa syarat ideal atau sentralitas pada relasi ad_h pada basis e,f,h berperingkat 2 dan berinti Qh; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan dim ker(ad_h)=3−peringkat(ad_h). 2) Hitung dim ker(ad_h)=3−peringkat(ad_h) dari data ad_h pada basis e,f,h berperingkat 2 dan berinti Qh dengan substitusi eksak 3 − 2 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Centralizer h di sl2 ialah Qh, bukan ideal. Pada masukan ad_h pada basis e,f,h berperingkat 2 dan berinti Qh, dim ker(ad_h)=3−peringkat(ad_h) dihitung 3 − 2 = 1. Latihan: Jacobi membuktikan closure dengan masukan ad_h pada basis e,f,h berperingkat 2 dan berinti Qh; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-04E: masukan ad_h pada basis e,f,h berperingkat 2 dan berinti Qh hanya menguji dim ker(ad_h)=3−peringkat(ad_h); ideal harus diuji terhadap seluruh aljabar.
- **Keterkaitan:** Alat: B30-01C, B30-03A, B30-04A; Pemakai: —; Orientasi: Untuk melanjutkan ke Homomorfisme dan isomorfisme, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Centralizer subalgebra; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 3 − 2 = 1; substitusi ad_h pada basis e,f,h berperingkat 2 dan berinti Qh memberi dim ker(ad_h)=3−peringkat(ad_h) tersebut. ideal harus diuji terhadap seluruh aljabar

</details>

</details>

<details>
<summary><strong>Bab 5: Homomorfisme dan isomorfisme</strong></summary>

**Catatan:** Linear map harus menjaga bracket, tidak sekadar dimensi. Definisi Bab: φ:L→M linear, φ[x, y]=[φx, φy]; kernel, image dalam arti linear. Batas Bab: Identitas dan composition mengikuti map yang ditulis.

<details>
<summary><strong>A. Uji hom pada basis</strong></summary>

**Catatan:** Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Pada kasus φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian, koefisien kedua sisi φ([h,e])=[φh,φe] bernilai 0 − 0 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien kedua sisi φ([h,e])=[φh,φe] untuk data φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • membandingkan φ[ei, ej] dan [φei, φej]; • memakai bilinearity untuk semua x, y; • mencari mismatch
- **Definisi & notasi:** Homomorfisme Lie adalah peta linear yang membawa setiap braket ke braket citra; bijektivitas membuat inversnya juga mempertahankan operasi. Pada uji hom pada basis, koefisien kedua sisi φ([h,e])=[φh,φe] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: φ linear, L dan M Lie.
- **Rumus & prosedur:** 1) Terapkan peta pada pembangkit dalam φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh koefisien kedua sisi φ([h,e])=[φh,φe]. 2) Hitung koefisien kedua sisi φ([h,e])=[φh,φe] dari data φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian dengan substitusi eksak 0 − 0 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Dari algebra dua dimensi [h, e]=e, peta φ(h)=1, φ(e)=0 ke Q berbraket nol memenuhi φ[h, e]=0=[1, 0]. Pada masukan φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian, koefisien kedua sisi φ([h,e])=[φh,φe] dihitung 0 − 0 = 0. Latihan: memakai bilinearity untuk semua x, y dengan masukan φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Domain [h, e]=e atas Q dan kodomain abelian; linearitas φ diasumsikan atau diperiksa tersendiri. Batas unit B30-05A: masukan φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian hanya menguji koefisien kedua sisi φ([h,e])=[φh,φe]; pemeriksaan basis hanya cukup setelah linearitas dipastikan.
- **Keterkaitan:** Alat: B30-01A; Pemakai: B30-05B, B30-05C, B30-05D, B30-05E, B30-06A, B30-06B, B30-06C, B30-06D, B30-06E, B30-07A, B30-07B, B30-07C, B30-07D, B30-07E, B30-12A, B30-12B, B30-12C, B30-12D, B30-12E, B30-14A, B30-14B, B30-14C, B30-14D, B30-14E; Orientasi: Untuk melanjutkan ke Image subalgebra, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Uji hom pada basis; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 0 − 0 = 0; substitusi φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian memberi koefisien kedua sisi φ([h,e])=[φh,φe] tersebut. Karena itu, jangan abaikan bahwa pemeriksaan basis hanya cukup setelah linearitas dipastikan

</details>

<details>
<summary><strong>B. Image subalgebra</strong></summary>

**Catatan:** B30-05B — Image subalgebra: Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Data φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian memberi komponen pertama bracket citra φ([x,y])=0 × 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan komponen pertama bracket citra φ([x,y]) untuk data φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • mengambil dua images; • bracket ialah image bracket; • menutup span
- **Definisi & notasi:** Homomorfisme Lie adalah peta linear yang membawa setiap braket ke braket citra; bijektivitas membuat inversnya juga mempertahankan operasi. Pada image subalgebra, komponen pertama bracket citra φ([x,y]) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Imφ={φx:x∈L}.
- **Rumus & prosedur:** 1) Terapkan peta pada pembangkit dalam φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh komponen pertama braket citra φ([x,y]). 2) Hitung komponen pertama braket citra φ([x,y]) dari data φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian dengan substitusi eksak 0 × 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Homomorfisme dari H ke Q² abelian yang mengirim x↦(1, 0), y↦(0, 1), z↦0 mempunyai citra seluruh Q² dan kernel Qz. Pada masukan φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian, komponen pertama bracket citra φ([x,y]) dihitung 0 × 1 = 0. Latihan: bracket ialah image bracket dengan masukan φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** H berdimensi tiga dengan [x, y]=z; kodomain pada contoh mempunyai braket nol. Batas unit B30-05B: masukan φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian hanya menguji komponen pertama bracket citra φ([x,y]); pemeriksaan basis hanya cukup setelah linearitas dipastikan.
- **Keterkaitan:** Alat: B30-01A, B30-05A; Pemakai: B30-05C; Orientasi: Untuk melanjutkan ke Injektif dan surjektif, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Image subalgebra; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian; 0 × 1 = 0 memeriksa komponen pertama bracket citra φ([x,y]). pemeriksaan basis hanya cukup setelah linearitas dipastikan

</details>

<details>
<summary><strong>C. Injektif dan surjektif</strong></summary>

**Catatan:** Untuk Injektif dan surjektif, periksa hal ini: Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Data φ(a,b)=a+b dari Q² abelian ke Q memberi dimensi ker φ=Q(1,−1)=2 − 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi ker φ=Q(1,−1) untuk data φ(a,b)=a+b dari Q² abelian ke Q dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai kernel nol untuk injeksi linear; • image=M untuk onto; • membedakan isomorphism dan nonzero map
- **Definisi & notasi:** Homomorfisme Lie adalah peta linear yang membawa setiap braket ke braket citra; bijektivitas membuat inversnya juga mempertahankan operasi. Pada injektif dan surjektif, dimensi ker φ=Q(1,−1) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: kerφ dan Imφ.
- **Rumus & prosedur:** 1) Terapkan peta pada pembangkit dalam φ(a,b)=a+b dari Q² abelian ke Q, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh dimensi ker φ=Q(1,−1). 2) Hitung dimensi ker φ=Q(1,−1) dari data φ(a,b)=a+b dari Q² abelian ke Q dengan substitusi eksak 2 − 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada φ:Q²→Q abelian, φ(a, b)=a+b, kernel Q(1, −1) berdimensi satu dan citra Q sehingga φ surjektif tetapi tidak injektif. Pada masukan φ(a,b)=a+b dari Q² abelian ke Q, dimensi ker φ=Q(1,−1) dihitung 2 − 1 = 1. Latihan: image=M untuk onto dengan masukan φ(a,b)=a+b dari Q² abelian ke Q; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Semua algebra pada contoh abelian atas Q; dimensi hingga hanya diperlukan untuk penggunaan perhitungan rank-nullity. Batas unit B30-05C: masukan φ(a,b)=a+b dari Q² abelian ke Q hanya menguji dimensi ker φ=Q(1,−1); pemeriksaan basis hanya cukup setelah linearitas dipastikan.
- **Keterkaitan:** Alat: B30-01A, B30-05A, B30-05B; Pemakai: B30-05D; Orientasi: Untuk melanjutkan ke Invers menjaga bracket, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Injektif dan surjektif; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Pertahankan suku pengurang pada 2 − 1 = 1; substitusi φ(a,b)=a+b dari Q² abelian ke Q memberi dimensi ker φ=Q(1,−1) tersebut. Batasnya: pemeriksaan basis hanya cukup setelah linearitas dipastikan

</details>

<details>
<summary><strong>D. Invers menjaga bracket</strong></summary>

**Catatan:** Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Pada kasus φ(h)=h, φ(e)=2e dengan [h,e]=e, koefisien e pada [φh,φe]=φ([h,e]) bernilai 1 × 2 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e pada [φh,φe]=φ([h,e]) untuk data φ(h)=h, φ(e)=2e dengan [h,e]=e dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menerapkan φ bijective pada desired identity; • memakai injectivity; • memperoleh inverse hom
- **Definisi & notasi:** Homomorfisme Lie adalah peta linear yang membawa setiap braket ke braket citra; bijektivitas membuat inversnya juga mempertahankan operasi. Pada invers menjaga bracket, koefisien e pada [φh,φe]=φ([h,e]) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: φ bijective Lie hom.
- **Rumus & prosedur:** 1) Terapkan peta pada pembangkit dalam φ(h)=h, φ(e)=2e dengan [h,e]=e, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh koefisien e pada [φh,φe]=φ([h,e]). 2) Hitung koefisien e pada [φh,φe]=φ([h,e]) dari data φ(h)=h, φ(e)=2e dengan [h,e]=e dengan substitusi eksak 1 × 2 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Peta φ(h)=h, φ(e)=2e pada algebra [h, e]=e bijektif dan menjaga [h, 2e]=2e; inversnya mengirim e↦e/2. Pada masukan φ(h)=h, φ(e)=2e dengan [h,e]=e, koefisien e pada [φh,φe]=φ([h,e]) dihitung 1 × 2 = 2. Latihan: memakai injectivity dengan masukan φ(h)=h, φ(e)=2e dengan [h,e]=e; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Field Q pada penskalaan e/2; λ harus tidak nol untuk invers linear pada keluarga latihan. Batas unit B30-05D: masukan φ(h)=h, φ(e)=2e dengan [h,e]=e hanya menguji koefisien e pada [φh,φe]=φ([h,e]); pemeriksaan basis hanya cukup setelah linearitas dipastikan.
- **Keterkaitan:** Alat: B30-01A, B30-05A, B30-05C; Pemakai: B30-05E; Orientasi: Untuk melanjutkan ke Mengubah basis structure constants, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Invers menjaga bracket; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada φ(h)=h, φ(e)=2e dengan [h,e]=e; 1 × 2 = 2 memeriksa koefisien e pada [φh,φe]=φ([h,e]). Karena itu, jangan abaikan bahwa pemeriksaan basis hanya cukup setelah linearitas dipastikan

</details>

<details>
<summary><strong>E. Mengubah basis structure constants</strong></summary>

**Catatan:** B30-05E — Mengubah basis structure constants: Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Data h′=h, e′=3e dengan [h,e]=e memberi koefisien e′ pada [h′,e′]=3 ÷ 3 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e′ pada [h′,e′] untuk data h′=h, e′=3e dengan [h,e]=e dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mengangkut bracket lewat P invertible; • menghitung constants baru; • menjaga Jacobi
- **Definisi & notasi:** Homomorfisme Lie adalah peta linear yang membawa setiap braket ke braket citra; bijektivitas membuat inversnya juga mempertahankan operasi. Pada mengubah basis structure constants, koefisien e′ pada [h′,e′] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: P basis-change invertible.
- **Rumus & prosedur:** 1) Terapkan peta pada pembangkit dalam h′=h, e′=3e dengan [h,e]=e, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh koefisien e′ pada [h′,e′]. 2) Hitung koefisien e′ pada [h′,e′] dari data h′=h, e′=3e dengan [h,e]=e dengan substitusi eksak 3 ÷ 3 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada basis baru h′=h, e′=3e untuk [h, e]=e, diperoleh [h′, e′]=3e=e′ sehingga konstanta struktur tetap 1. Pada masukan h′=h, e′=3e dengan [h,e]=e, koefisien e′ pada [h′,e′] dihitung 3 ÷ 3 = 1. Latihan: menghitung constants baru dengan masukan h′=h, e′=3e dengan [h,e]=e; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Matriks perubahan basis harus invertibel; contoh di Q dengan basis h, e dan h′, e′ yang dibedakan. Batas unit B30-05E: masukan h′=h, e′=3e dengan [h,e]=e hanya menguji koefisien e′ pada [h′,e′]; pemeriksaan basis hanya cukup setelah linearitas dipastikan.
- **Keterkaitan:** Alat: B30-01A, B30-05A, B30-05D; Pemakai: B30-13F; Orientasi: Untuk melanjutkan ke Quotient dan teorema isomorfisme, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Mengubah basis structure constants; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pembagi 3 tidak nol; dari data h′=h, e′=3e dengan [h,e]=e, perhitungan 3 ÷ 3 = 1 menguji koefisien e′ pada [h′,e′]. pemeriksaan basis hanya cukup setelah linearitas dipastikan

</details>

</details>

<details>
<summary><strong>Bab 6: Quotient dan teorema isomorfisme</strong></summary>

**Catatan:** Ideal tepat syarat independensi wakil bracket quotient. Definisi Bab: I ideal, L/I vector quotient, [x+I, y+I]=[x, y]+I. Batas Bab: Subalgebra tanpa ideal tidak memberi quotient Lie umum.

<details>
<summary><strong>A. Bebas wakil quotient</strong></summary>

**Catatan:** Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Pada kasus Borel2/ Qe dengan [h+Qe,h+Qe], koefisien braket kelas wakil h bernilai 0 × 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien braket kelas wakil h untuk data Borel2/ Qe dengan [h+Qe,h+Qe] dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • mengganti x dengan x+i, y dengan y+j; • residual brackets berada I; • operasi well-defined
- **Definisi & notasi:** Untuk ideal I, braket kelas koset ditetapkan oleh [x+I,y+I]=[x,y]+I; ideal menjamin hasil ini bebas dari wakil yang dipilih. Pada bebas wakil quotient, koefisien braket kelas wakil h menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: I ideal, [x+I, y+I].
- **Rumus & prosedur:** 1) Pilih wakil koset pada Borel2/ Qe dengan [h+Qe,h+Qe] dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan koefisien braket kelas wakil h. 2) Hitung koefisien braket kelas wakil h dari data Borel2/ Qe dengan [h+Qe,h+Qe] dengan substitusi eksak 0 × 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: [x+i, y+j]−[x, y]=[i, y]+[x, j]+[i, j]. Quotient Borel2/ke mempunyai basis h+ke dan bracket nol. Map h+ke↦1 isomorphism dengan abelian Q. Sebaliknya quotient vector space oleh kh tidak memberi bracket bebas wakil karena[e, h]=−e di luar kh. Pada masukan Borel2/ Qe dengan [h+Qe,h+Qe], koefisien braket kelas wakil h dihitung 0 × 1 = 0. Latihan: residual brackets berada I dengan masukan Borel2/ Qe dengan [h+Qe,h+Qe]; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-06A: masukan Borel2/ Qe dengan [h+Qe,h+Qe] hanya menguji koefisien braket kelas wakil h; wakil koset boleh diganti hanya karena subruang adalah ideal.
- **Keterkaitan:** Alat: B30-04A, B30-05A; Pemakai: B30-06B, B30-06C, B30-06D, B30-06E, B30-18A, B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: Untuk melanjutkan ke Aksioma turun, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari Bebas wakil quotient; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada Borel2/ Qe dengan [h+Qe,h+Qe]; 0 × 1 = 0 memeriksa koefisien braket kelas wakil h. Karena itu, jangan abaikan bahwa wakil koset boleh diganti hanya karena subruang adalah ideal

</details>

<details>
<summary><strong>B. Aksioma turun</strong></summary>

**Catatan:** B30-06B — Aksioma turun: Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Data H/Qz dengan basis kelas x+Qz,y+Qz memberi dimensi hasil bagi Heisenberg=3 − 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi hasil bagi Heisenberg untuk data H/Qz dengan basis kelas x+Qz,y+Qz dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menggunakan projection linear; • menurunkan alternating dan Jacobi; • menghindari pemilihan wakil khusus
- **Definisi & notasi:** Untuk ideal I, braket kelas koset ditetapkan oleh [x+I,y+I]=[x,y]+I; ideal menjamin hasil ini bebas dari wakil yang dipilih. Pada aksioma turun, dimensi hasil bagi Heisenberg menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: q:L→L/I.
- **Rumus & prosedur:** 1) Pilih wakil koset pada H/Qz dengan basis kelas x+Qz,y+Qz dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan dimensi hasil bagi Heisenberg. 2) Hitung dimensi hasil bagi Heisenberg dari data H/Qz dengan basis kelas x+Qz,y+Qz dengan substitusi eksak 3 − 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Quotient Heisenberg oleh center menjadi abelian2 dimensi. Pada masukan H/Qz dengan basis kelas x+Qz,y+Qz, dimensi hasil bagi Heisenberg dihitung 3 − 1 = 2. Latihan: menurunkan alternating dan Jacobi dengan masukan H/Qz dengan basis kelas x+Qz,y+Qz; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-06B: masukan H/Qz dengan basis kelas x+Qz,y+Qz hanya menguji dimensi hasil bagi Heisenberg; wakil koset boleh diganti hanya karena subruang adalah ideal.
- **Keterkaitan:** Alat: B30-04A, B30-05A, B30-06A; Pemakai: B30-06C, B30-06D; Orientasi: Untuk melanjutkan ke First isomorphism Lie, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari Aksioma turun; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 3 − 1 = 2; substitusi H/Qz dengan basis kelas x+Qz,y+Qz memberi dimensi hasil bagi Heisenberg tersebut. wakil koset boleh diganti hanya karena subruang adalah ideal

</details>

<details>
<summary><strong>C. First isomorphism Lie</strong></summary>

**Catatan:** Untuk First isomorphism Lie, periksa hal ini: Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Data φ(h)=1, φ(e)=0 pada Borel2 memberi selisih dimensi Im φ dan Borel2/kerφ=1 − 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan selisih dimensi Im φ dan Borel2/kerφ untuk data φ(h)=1, φ(e)=0 pada Borel2 dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • membentuk x+kerφ↦φx; • membuktikan bijeksi linear; • menjaga bracket
- **Definisi & notasi:** Untuk ideal I, braket kelas koset ditetapkan oleh [x+I,y+I]=[x,y]+I; ideal menjamin hasil ini bebas dari wakil yang dipilih. Pada first isomorphism lie, selisih dimensi Im φ dan Borel2/kerφ menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: φ̄:L/kerφ→Imφ.
- **Rumus & prosedur:** 1) Pilih wakil koset pada φ(h)=1, φ(e)=0 pada Borel2 dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan selisih dimensi Im φ dan Borel2/kerφ. 2) Hitung selisih dimensi Im φ dan Borel2/kerφ dari data φ(h)=1, φ(e)=0 pada Borel2 dengan substitusi eksak 1 − 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: gl2/sl2≅k abelian via trace pada char0. Quotient Borel2/ke mempunyai basis h+ke dan bracket nol. Map h+ke↦1 isomorphism dengan abelian Q. Sebaliknya quotient vector space oleh kh tidak memberi bracket bebas wakil karena[e, h]=−e di luar kh. Pada masukan φ(h)=1, φ(e)=0 pada Borel2, selisih dimensi Im φ dan Borel2/kerφ dihitung 1 − 1 = 0. Latihan: membuktikan bijeksi linear dengan masukan φ(h)=1, φ(e)=0 pada Borel2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-06C: masukan φ(h)=1, φ(e)=0 pada Borel2 hanya menguji selisih dimensi Im φ dan Borel2/kerφ; wakil koset boleh diganti hanya karena subruang adalah ideal.
- **Keterkaitan:** Alat: B30-04A, B30-05A, B30-06A, B30-06B; Pemakai: B30-06D, B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Untuk melanjutkan ke Correspondence ideal, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari First isomorphism Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Pertahankan suku pengurang pada 1 − 1 = 0; substitusi φ(h)=1, φ(e)=0 pada Borel2 memberi selisih dimensi Im φ dan Borel2/kerφ tersebut. Batasnya: wakil koset boleh diganti hanya karena subruang adalah ideal

</details>

<details>
<summary><strong>D. Correspondence ideal</strong></summary>

**Catatan:** Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Pada kasus ideal Borel2 yang memuat Qe: Qe dan Borel2, banyak ideal yang berkorespondensi pada Borel2/Qe bernilai 1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan banyak ideal yang berkorespondensi pada Borel2/Qe untuk data ideal Borel2 yang memuat Qe: Qe dan Borel2 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • memakai preimage ideal quotient; • memeriksa image ideal yang memuat I; • membuktikan inverse maps
- **Definisi & notasi:** Untuk ideal I, braket kelas koset ditetapkan oleh [x+I,y+I]=[x,y]+I; ideal menjamin hasil ini bebas dari wakil yang dipilih. Pada correspondence ideal, banyak ideal yang berkorespondensi pada Borel2/Qe menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: J ideal L containing I.
- **Rumus & prosedur:** 1) Pilih wakil koset pada ideal Borel2 yang memuat Qe: Qe dan Borel2 dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan banyak ideal yang berkorespondensi pada Borel2/Qe. 2) Hitung banyak ideal yang berkorespondensi pada Borel2/Qe dari data ideal Borel2 yang memuat Qe: Qe dan Borel2 dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Ideals di L/I bersesuaian ideals L di atas I. Pada masukan ideal Borel2 yang memuat Qe: Qe dan Borel2, banyak ideal yang berkorespondensi pada Borel2/Qe dihitung 1 + 1 = 2. Latihan: memeriksa image ideal yang memuat I dengan masukan ideal Borel2 yang memuat Qe: Qe dan Borel2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-06D: masukan ideal Borel2 yang memuat Qe: Qe dan Borel2 hanya menguji banyak ideal yang berkorespondensi pada Borel2/Qe; wakil koset boleh diganti hanya karena subruang adalah ideal.
- **Keterkaitan:** Alat: B30-04A, B30-05A, B30-06A, B30-06B, B30-06C; Pemakai: —; Orientasi: Untuk melanjutkan ke Mengapa Qh gagal quotient, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari Correspondence ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data ideal Borel2 yang memuat Qe: Qe dan Borel2 memberi banyak ideal yang berkorespondensi pada Borel2/Qe tersebut. Karena itu, jangan abaikan bahwa wakil koset boleh diganti hanya karena subruang adalah ideal

</details>

<details>
<summary><strong>E. Mengapa Qh gagal quotient</strong></summary>

**Catatan:** B30-06E — Mengapa Qh gagal quotient: Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Data [e,h]=−2e modulo S=Qh memberi koefisien kelas e+Qh pada bracket wakil=−2 × 1 = -2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien kelas e+Qh pada bracket wakil untuk data [e,h]=−2e modulo S=Qh dan menjelaskan peran hipotesis yang membuat nilai -2 berlaku.
- **Poin bahasan:** • menghitung perbedaan[e, h] saat h jadi wakil0; • hasil nonzero mod Qh; • menyimpulkan tidak well-defined
- **Definisi & notasi:** Untuk ideal I, braket kelas koset ditetapkan oleh [x+I,y+I]=[x,y]+I; ideal menjamin hasil ini bebas dari wakil yang dipilih. Pada mengapa qh gagal quotient, koefisien kelas e+Qh pada bracket wakil menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: S=kh⊂sl2.
- **Rumus & prosedur:** 1) Pilih wakil koset pada [e,h]=−2e modulo S=Qh dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan koefisien kelas e+Qh pada braket wakil. 2) Hitung koefisien kelas e+Qh pada braket wakil dari data [e,h]=−2e modulo S=Qh dengan substitusi eksak −2 × 1 = -2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: sl2/Qh bukan quotient Lie dengan rumus biasa. Pada masukan [e,h]=−2e modulo S=Qh, koefisien kelas e+Qh pada bracket wakil dihitung −2 × 1 = -2. Latihan: hasil nonzero mod Qh dengan masukan [e,h]=−2e modulo S=Qh; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-06E: masukan [e,h]=−2e modulo S=Qh hanya menguji koefisien kelas e+Qh pada bracket wakil; wakil koset boleh diganti hanya karena subruang adalah ideal.
- **Keterkaitan:** Alat: B30-03E, B30-04A, B30-05A, B30-06A; Pemakai: —; Orientasi: Untuk melanjutkan ke Adjoint dan pusat, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari Mengapa Qh gagal quotient; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada [e,h]=−2e modulo S=Qh; −2 × 1 = -2 memeriksa koefisien kelas e+Qh pada bracket wakil. wakil koset boleh diganti hanya karena subruang adalah ideal

</details>

</details>

<details>
<summary><strong>Bab 7: Adjoint dan pusat</strong></summary>

**Catatan:** Jacobi menjadi representasi internal pertama. Definisi Bab: ad_x:L→L, y↦[x, y]; End(L) memakai commutator. Batas Bab: Faithful iff Z(L)=0, bukan otomatis.

<details>
<summary><strong>A. Linearity adjoint</strong></summary>

**Catatan:** Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Pada kasus ad_h(e)=[h,e]=2e pada sl2, koefisien e pada citra ad_h(e) bernilai 2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e pada citra ad_h(e) untuk data ad_h(e)=[h,e]=2e pada sl2 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • memeriksa ad_(ax+by)=a ad_x+b ad_y; • menuliskan matrix dari bracket; • menentukan domain
- **Definisi & notasi:** Peta adjoin mengirim x ke operator ad_x(y)=[x,y]; identitas Jacobi memastikan peta tersebut menghormati braket operator. Pada linearity adjoint, koefisien e pada citra ad_h(e) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ad_x(y)=[x, y].
- **Rumus & prosedur:** 1) Gunakan ad_x(y)=[x,y] pada relasi ad_h(e)=[h,e]=2e pada sl2; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai koefisien e pada citra ad_h(e). 2) Hitung koefisien e pada citra ad_h(e) dari data ad_h(e)=[h,e]=2e pada sl2 dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: ad_h pada(e, f, h) ialah diag(2, −2, 0). Pada masukan ad_h(e)=[h,e]=2e pada sl2, koefisien e pada citra ad_h(e) dihitung 2 × 1 = 2. Latihan: menuliskan matrix dari bracket dengan masukan ad_h(e)=[h,e]=2e pada sl2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-07A: masukan ad_h(e)=[h,e]=2e pada sl2 hanya menguji koefisien e pada citra ad_h(e); kernel adjoin sama dengan pusat, bukan selalu nol.
- **Keterkaitan:** Alat: B30-01C, B30-05A; Pemakai: B30-07B, B30-07C, B30-07D, B30-07E, B30-13A, B30-13B, B30-13C, B30-13D, B30-13E, B30-13F; Orientasi: Untuk melanjutkan ke Homomorfisme adjoint, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Linearity adjoint; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada ad_h(e)=[h,e]=2e pada sl2; 2 × 1 = 2 memeriksa koefisien e pada citra ad_h(e). Karena itu, jangan abaikan bahwa kernel adjoin sama dengan pusat, bukan selalu nol

</details>

<details>
<summary><strong>B. Homomorfisme adjoint</strong></summary>

**Catatan:** B30-07B — Homomorfisme adjoint: Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Data [ad_e,ad_f](e) pada sl2 memberi koefisien e pada [ad_e,ad_f](e)=ad_h(e)=2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e pada [ad_e,ad_f](e)=ad_h(e) untuk data [ad_e,ad_f](e) pada sl2 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • memakai Jacobi dalam bentuk derivation; • memperoleh [ad_x, ad_y]=ad_[x, y]; • menguji basis
- **Definisi & notasi:** Peta adjoin mengirim x ke operator ad_x(y)=[x,y]; identitas Jacobi memastikan peta tersebut menghormati braket operator. Pada homomorfisme adjoint, koefisien e pada [ad_e,ad_f](e)=ad_h(e) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ad:L→End(L).
- **Rumus & prosedur:** 1) Gunakan ad_x(y)=[x,y] pada relasi [ad_e,ad_f](e) pada sl2; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai koefisien e pada [ad_e,ad_f](e)=ad_h(e). 2) Hitung koefisien e pada [ad_e,ad_f](e)=ad_h(e) dari data [ad_e,ad_f](e) pada sl2 dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: ad:[L, L] tidak berarti iterasi scalar. Pada Heisenberg H, ad_x(y)=z, ad_y(x)=−z, ad_z=0. Kernel adjoint kz dimension 1, sehingga image dimension 2. Compute commutator[ad_x, ad_y]=0=ad_z, sejalan hom identity. Pada masukan [ad_e,ad_f](e) pada sl2, koefisien e pada [ad_e,ad_f](e)=ad_h(e) dihitung 2 × 1 = 2. Latihan: memperoleh [ad_x, ad_y]=ad_[x, y] dengan masukan [ad_e,ad_f](e) pada sl2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-07B: masukan [ad_e,ad_f](e) pada sl2 hanya menguji koefisien e pada [ad_e,ad_f](e)=ad_h(e); kernel adjoin sama dengan pusat, bukan selalu nol.
- **Keterkaitan:** Alat: B30-01C, B30-05A, B30-07A; Pemakai: B30-07C, B30-08A, B30-08B, B30-08C, B30-08D, B30-08E; Orientasi: Untuk melanjutkan ke Kernel adjoint, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Homomorfisme adjoint; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada [ad_e,ad_f](e) pada sl2; 2 × 1 = 2 memeriksa koefisien e pada [ad_e,ad_f](e)=ad_h(e). kernel adjoin sama dengan pusat, bukan selalu nol

</details>

<details>
<summary><strong>C. Kernel adjoint</strong></summary>

**Catatan:** Untuk Kernel adjoint, periksa hal ini: Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Data H dengan pusat Qz dan ker(ad)=Qz memberi dimensi ad(H)=dim H−dim Z(H)=3 − 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi ad(H)=dim H−dim Z(H) untuk data H dengan pusat Qz dan ker(ad)=Qz dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menulis ad_x=0 iff[x, L]=0; • memperoleh ker ad=Z(L); • memakai isomorphism theorem
- **Definisi & notasi:** Peta adjoin mengirim x ke operator ad_x(y)=[x,y]; identitas Jacobi memastikan peta tersebut menghormati braket operator. Pada kernel adjoint, dimensi ad(H)=dim H−dim Z(H) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ker ad dan Z(L).
- **Rumus & prosedur:** 1) Gunakan ad_x(y)=[x,y] pada relasi H dengan pusat Qz dan ker(ad)=Qz; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai dimensi ad(H)=dim H−dim Z(H). 2) Hitung dimensi ad(H)=dim H−dim Z(H) dari data H dengan pusat Qz dan ker(ad)=Qz dengan substitusi eksak 3 − 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: L/Z(L)≅ad(L). Pada Heisenberg H, ad_x(y)=z, ad_y(x)=−z, ad_z=0. Kernel adjoint kz dimension 1, sehingga image dimension 2. Compute commutator[ad_x, ad_y]=0=ad_z, sejalan hom identity. Pada masukan H dengan pusat Qz dan ker(ad)=Qz, dimensi ad(H)=dim H−dim Z(H) dihitung 3 − 1 = 2. Latihan: memperoleh ker ad=Z(L) dengan masukan H dengan pusat Qz dan ker(ad)=Qz; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-07C: masukan H dengan pusat Qz dan ker(ad)=Qz hanya menguji dimensi ad(H)=dim H−dim Z(H); kernel adjoin sama dengan pusat, bukan selalu nol.
- **Keterkaitan:** Alat: B30-01C, B30-04D, B30-05A, B30-07A, B30-07B; Pemakai: B30-07D, B30-07E; Orientasi: Untuk melanjutkan ke Center gln, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Kernel adjoint; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Pertahankan suku pengurang pada 3 − 1 = 2; substitusi H dengan pusat Qz dan ker(ad)=Qz memberi dimensi ad(H)=dim H−dim Z(H) tersebut. Batasnya: kernel adjoin sama dengan pusat, bukan selalu nol

</details>

<details>
<summary><strong>D. Center gln</strong></summary>

**Catatan:** Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Pada kasus X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3, dim solusi sentral=4−peringkat sistem komutator bernilai 4 − 3 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dim solusi sentral=4−peringkat sistem komutator untuk data X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai commute dengan diagonal matrix units; • memaksa off-diagonal nol; • memakai Eij untuk diagonal sama
- **Definisi & notasi:** Peta adjoin mengirim x ke operator ad_x(y)=[x,y]; identitas Jacobi memastikan peta tersebut menghormati braket operator. Pada center gln, dim solusi sentral=4−peringkat sistem komutator menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: X=(xij) commute semua Eij.
- **Rumus & prosedur:** 1) Gunakan ad_x(y)=[x,y] pada relasi X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai dim solusi sentral=4−peringkat sistem komutator. 2) Hitung dim solusi sentral=4−peringkat sistem komutator dari data X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3 dengan substitusi eksak 4 − 3 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Atas Q, Z(gl2)=Q I. Pada Heisenberg H, ad_x(y)=z, ad_y(x)=−z, ad_z=0. Kernel adjoint kz dimension 1, sehingga image dimension 2. Compute commutator[ad_x, ad_y]=0=ad_z, sejalan hom identity. Pada masukan X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3, dim solusi sentral=4−peringkat sistem komutator dihitung 4 − 3 = 1. Latihan: memaksa off-diagonal nol dengan masukan X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-07D: masukan X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3 hanya menguji dim solusi sentral=4−peringkat sistem komutator; kernel adjoin sama dengan pusat, bukan selalu nol.
- **Keterkaitan:** Alat: B30-01C, B30-05A, B30-07A, B30-07C; Pemakai: —; Orientasi: Untuk melanjutkan ke Kasus adjoint nol, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Center gln; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 4 − 3 = 1; substitusi X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3 memberi dim solusi sentral=4−peringkat sistem komutator tersebut. Karena itu, jangan abaikan bahwa kernel adjoin sama dengan pusat, bukan selalu nol

</details>

<details>
<summary><strong>E. Kasus adjoint nol</strong></summary>

**Catatan:** B30-07E — Kasus adjoint nol: Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Data ad pada aljabar Lie abelian Q³ memberi peringkat ad ketika semua bracket nol=0 × 3 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan peringkat ad ketika semua bracket nol untuk data ad pada aljabar Lie abelian Q³ dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • mengambil algebra abelian nonzero; • ad setiap elemen nol; • menjelaskan tidak faithful
- **Definisi & notasi:** Peta adjoin mengirim x ke operator ad_x(y)=[x,y]; identitas Jacobi memastikan peta tersebut menghormati braket operator. Pada kasus adjoint nol, peringkat ad ketika semua bracket nol menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L abelian nonzero.
- **Rumus & prosedur:** 1) Gunakan ad_x(y)=[x,y] pada relasi ad pada aljabar Lie abelian Q³; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai peringkat ad ketika semua braket nol. 2) Hitung peringkat ad ketika semua braket nol dari data ad pada aljabar Lie abelian Q³ dengan substitusi eksak 0 × 3 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Abelian1 dimensi dapat punya representasi faithful berbeda dari ad. Pada masukan ad pada aljabar Lie abelian Q³, peringkat ad ketika semua bracket nol dihitung 0 × 3 = 0. Latihan: ad setiap elemen nol dengan masukan ad pada aljabar Lie abelian Q³; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-07E: masukan ad pada aljabar Lie abelian Q³ hanya menguji peringkat ad ketika semua bracket nol; kernel adjoin sama dengan pusat, bukan selalu nol.
- **Keterkaitan:** Alat: B30-01C, B30-05A, B30-07A, B30-07C; Pemakai: B30-14B; Orientasi: Untuk melanjutkan ke Derivasi Lie sebagai algebra, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Kasus adjoint nol; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada ad pada aljabar Lie abelian Q³; 0 × 3 = 0 memeriksa peringkat ad ketika semua bracket nol. kernel adjoin sama dengan pusat, bukan selalu nol

</details>

</details>

<details>
<summary><strong>Bab 8: Derivasi Lie sebagai algebra</strong></summary>

**Catatan:** Leibniz bracket adalah identitas aljabar, tanpa limit kalkulus. Definisi Bab: D∈End(L), D[x, y]=[Dx, y]+[x, Dy]; Der(L) ruang derivasi, ad(L) inner derivations. Batas Bab: Tidak mengklaim setiap derivasi inner.

<details>
<summary><strong>A. Uji derivasi basis</strong></summary>

**Catatan:** Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Pada kasus D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z, koefisien z pada D[x,y]=[Dx,y]+[x,Dy] bernilai 1 + 2 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien z pada D[x,y]=[Dx,y]+[x,Dy] untuk data D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • memasukkan bracket basis; • memperoleh equations linear entries D; • memakai bilinearity
- **Definisi & notasi:** Derivasi Lie adalah operator linear D yang memenuhi D[x,y]=[Dx,y]+[x,Dy]; komutator derivasi kembali memenuhi aturan Leibniz. Pada uji derivasi basis, koefisien z pada D[x,y]=[Dx,y]+[x,Dy] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: D matrix unknown, D[ei, ej].
- **Rumus & prosedur:** 1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z; bila ada dua operator, susun komutatornya sebelum menetapkan koefisien z pada D[x,y]=[Dx,y]+[x,Dy]. 2) Hitung koefisien z pada D[x,y]=[Dx,y]+[x,Dy] dari data D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z dengan substitusi eksak 1 + 2 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada algebra abelian semua End(L) derivations. Di H, diagonal D(x)=x, D(y)=2y, D(z)=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Karena image setiap inner derivation contained kz, D bukan inner. Uji pasangan lain yang bracket-nya0. Pada masukan D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z, koefisien z pada D[x,y]=[Dx,y]+[x,Dy] dihitung 1 + 2 = 3. Latihan: memperoleh equations linear entries D dengan masukan D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-08A: masukan D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z hanya menguji koefisien z pada D[x,y]=[Dx,y]+[x,Dy]; aturan derivasi berlaku pada braket, bukan turunan kalkulus.
- **Keterkaitan:** Alat: B30-07B; Pemakai: B30-08B, B30-08C, B30-08D, B30-08E; Orientasi: Untuk melanjutkan ke Komutator dua derivasi, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Uji derivasi basis; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 2 = 3; data D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z memberi koefisien z pada D[x,y]=[Dx,y]+[x,Dy] tersebut. Karena itu, jangan abaikan bahwa aturan derivasi berlaku pada braket, bukan turunan kalkulus

</details>

<details>
<summary><strong>B. Komutator dua derivasi</strong></summary>

**Catatan:** B30-08B — Komutator dua derivasi: Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Data [E12,E21]=E11−E22 pada End(Q²) memberi entri (1,1) komutator dua derivasi aljabar abelian=1 × 1 − 0 × 0 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan entri (1,1) komutator dua derivasi aljabar abelian untuk data [E12,E21]=E11−E22 pada End(Q²) dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mengembangkan DE[x, y] dan ED[x, y]; • membatalkan mixed terms; • memperoleh [D, E] derivation
- **Definisi & notasi:** Derivasi Lie adalah operator linear D yang memenuhi D[x,y]=[Dx,y]+[x,Dy]; komutator derivasi kembali memenuhi aturan Leibniz. Pada komutator dua derivasi, entri (1,1) komutator dua derivasi aljabar abelian menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: D, E∈Der(L).
- **Rumus & prosedur:** 1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi [E12,E21]=E11−E22 pada End(Q²); bila ada dua operator, susun komutatornya sebelum menetapkan entri (1,1) komutator dua derivasi aljabar abelian. 2) Hitung entri (1,1) komutator dua derivasi aljabar abelian dari data [E12,E21]=E11−E22 pada End(Q²) dengan substitusi eksak 1 × 1 − 0 × 0 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Der(L) Lie subalgebra End(L). Di H, diagonal D(x)=x, D(y)=2y, D(z)=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Karena image setiap inner derivation contained kz, D bukan inner. Uji pasangan lain yang bracket-nya0. Pada masukan [E12,E21]=E11−E22 pada End(Q²), entri (1,1) komutator dua derivasi aljabar abelian dihitung 1 × 1 − 0 × 0 = 1. Latihan: membatalkan mixed terms dengan masukan [E12,E21]=E11−E22 pada End(Q²); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-08B: masukan [E12,E21]=E11−E22 pada End(Q²) hanya menguji entri (1,1) komutator dua derivasi aljabar abelian; aturan derivasi berlaku pada braket, bukan turunan kalkulus.
- **Keterkaitan:** Alat: B30-07B, B30-08A; Pemakai: B30-08D; Orientasi: Untuk melanjutkan ke Inner sebagai derivasi, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Komutator dua derivasi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 1 × 1 − 0 × 0 = 1; substitusi [E12,E21]=E11−E22 pada End(Q²) memberi entri (1,1) komutator dua derivasi aljabar abelian tersebut. aturan derivasi berlaku pada braket, bukan turunan kalkulus

</details>

<details>
<summary><strong>C. Inner sebagai derivasi</strong></summary>

**Catatan:** Untuk Inner sebagai derivasi, periksa hal ini: Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Data ad_x(y)=[x,y]=z pada H memberi koefisien z citra derivasi dalam ad_x(y)=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien z citra derivasi dalam ad_x(y) untuk data ad_x(y)=[x,y]=z pada H dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • menerapkan Jacobi untuk ad_x; • menunjukkan linear image; • membedakan x dan operator
- **Definisi & notasi:** Derivasi Lie adalah operator linear D yang memenuhi D[x,y]=[Dx,y]+[x,Dy]; komutator derivasi kembali memenuhi aturan Leibniz. Pada inner sebagai derivasi, koefisien z citra derivasi dalam ad_x(y) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ad_x bracket operator.
- **Rumus & prosedur:** 1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi ad_x(y)=[x,y]=z pada H; bila ada dua operator, susun komutatornya sebelum menetapkan koefisien z citra derivasi dalam ad_x(y). 2) Hitung koefisien z citra derivasi dalam ad_x(y) dari data ad_x(y)=[x,y]=z pada H dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: ad_e(f)=h. Di H, diagonal D(x)=x, D(y)=2y, D(z)=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Karena image setiap inner derivation contained kz, D bukan inner. Uji pasangan lain yang bracket-nya0. Pada masukan ad_x(y)=[x,y]=z pada H, koefisien z citra derivasi dalam ad_x(y) dihitung 1 × 1 = 1. Latihan: menunjukkan linear image dengan masukan ad_x(y)=[x,y]=z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-08C: masukan ad_x(y)=[x,y]=z pada H hanya menguji koefisien z citra derivasi dalam ad_x(y); aturan derivasi berlaku pada braket, bukan turunan kalkulus.
- **Keterkaitan:** Alat: B30-07B, B30-08A; Pemakai: B30-08D, B30-08E; Orientasi: Untuk melanjutkan ke Inner ideal di Der, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Inner sebagai derivasi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada ad_x(y)=[x,y]=z pada H; 1 × 1 = 1 memeriksa koefisien z citra derivasi dalam ad_x(y). Batasnya: aturan derivasi berlaku pada braket, bukan turunan kalkulus

</details>

<details>
<summary><strong>D. Inner ideal di Der</strong></summary>

**Catatan:** Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Pada kasus D=diag(1,1,2), [x,y]=z pada H, koefisien z pada [D,ad_x](y) bernilai 2 − 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien z pada [D,ad_x](y) untuk data D=diag(1,1,2), [x,y]=z pada H dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • menghitung commutator[D, ad_x](y); • memakai Leibniz; • memperoleh ad_(Dx)(y)
- **Definisi & notasi:** Derivasi Lie adalah operator linear D yang memenuhi D[x,y]=[Dx,y]+[x,Dy]; komutator derivasi kembali memenuhi aturan Leibniz. Pada inner ideal di der, koefisien z pada [D,ad_x](y) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: D∈Der(L), [D, ad_x].
- **Rumus & prosedur:** 1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi D=diag(1,1,2), [x,y]=z pada H; bila ada dua operator, susun komutatornya sebelum menetapkan koefisien z pada [D,ad_x](y). 2) Hitung koefisien z pada [D,ad_x](y) dari data D=diag(1,1,2), [x,y]=z pada H dengan substitusi eksak 2 − 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada H, derivasi diagonal D(x)=x, D(y)=y, D(z)=2z memenuhi [D, ad_x](y)=Dz−[x, Dy]=z=ad_Dx(y). Pada masukan D=diag(1,1,2), [x,y]=z pada H, koefisien z pada [D,ad_x](y) dihitung 2 − 1 = 1. Latihan: memakai Leibniz dengan masukan D=diag(1,1,2), [x,y]=z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Braket pada Der(L) adalah komutator operator; D harus derivation sebelum aturan Leibniz digunakan. Batas unit B30-08D: masukan D=diag(1,1,2), [x,y]=z pada H hanya menguji koefisien z pada [D,ad_x](y); aturan derivasi berlaku pada braket, bukan turunan kalkulus.
- **Keterkaitan:** Alat: B30-07B, B30-08A, B30-08B, B30-08C; Pemakai: B30-08E; Orientasi: Untuk melanjutkan ke Outer derivation konkret, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Inner ideal di Der; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 2 − 1 = 1; substitusi D=diag(1,1,2), [x,y]=z pada H memberi koefisien z pada [D,ad_x](y) tersebut. Karena itu, jangan abaikan bahwa aturan derivasi berlaku pada braket, bukan turunan kalkulus

</details>

<details>
<summary><strong>E. Outer derivation konkret</strong></summary>

**Catatan:** B30-08E — Outer derivation konkret: Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Data D=id pada aljabar Lie abelian Q memberi koefisien x pada D(x)=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien x pada D(x) untuk data D=id pada aljabar Lie abelian Q dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai abelian line; • semua ad nol; • memilih identity derivation nonzero
- **Definisi & notasi:** Derivasi Lie adalah operator linear D yang memenuhi D[x,y]=[Dx,y]+[x,Dy]; komutator derivasi kembali memenuhi aturan Leibniz. Pada outer derivation konkret, koefisien x pada D(x) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L=k abelian, D=id.
- **Rumus & prosedur:** 1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi D=id pada aljabar Lie abelian Q; bila ada dua operator, susun komutatornya sebelum menetapkan koefisien x pada D(x). 2) Hitung koefisien x pada D(x) dari data D=id pada aljabar Lie abelian Q dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada Lie abelian Q satu dimensi, D=id memenuhi Leibniz karena semua braket nol tetapi setiap ad_x=0 sehingga D outer. Pada masukan D=id pada aljabar Lie abelian Q, koefisien x pada D(x) dihitung 1 × 1 = 1. Latihan: semua ad nol dengan masukan D=id pada aljabar Lie abelian Q; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Contoh algebra abelian nonzero; nol operator sendiri bukan outer karena termasuk ad(L). Batas unit B30-08E: masukan D=id pada aljabar Lie abelian Q hanya menguji koefisien x pada D(x); aturan derivasi berlaku pada braket, bukan turunan kalkulus.
- **Keterkaitan:** Alat: B30-07B, B30-08A, B30-08C, B30-08D; Pemakai: B30-19D; Orientasi: Untuk melanjutkan ke Seri turunan, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Outer derivation konkret; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada D=id pada aljabar Lie abelian Q; 1 × 1 = 1 memeriksa koefisien x pada D(x). aturan derivasi berlaku pada braket, bukan turunan kalkulus

</details>

</details>

<details>
<summary><strong>Bab 9: Seri turunan</strong></summary>

**Catatan:** Solvable diukur derived series, bukan lower central series. Definisi Bab: L^(0)=L, L^(r+1)=[L^(r), L^(r)]; bracket subspaces berarti span. Batas Bab: Derived length dicatat dari index tahap nol pertama.

<details>
<summary><strong>A. Derived series menurun</strong></summary>

**Catatan:** Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Pada kasus Borel2: L′=Qe dan L″=0, panjang derived series Borel2 bernilai 1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan panjang derived series Borel2 untuk data Borel2: L′=Qe dan L″=0 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • memakai ideal derived sebelumnya; • membuktikan nested sequence; • menghitung contoh abelian
- **Definisi & notasi:** Seri turunan berulang mengganti setiap Lie algebra dengan span seluruh braket unsur pada tahap itu; solvabilitas berarti seri akhirnya nol. Pada derived series menurun, panjang derived series Borel2 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L^(r+1)=[L^(r), L^(r)].
- **Rumus & prosedur:** 1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut Borel2: L′=Qe dan L″=0; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung panjang turunan seri Borel2. 2) Hitung panjang turunan seri Borel2 dari data Borel2: L′=Qe dan L″=0 dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: L abelian nonzero punya L^(1)=0, length1. Borel2 mempunyai L′=ke, L″=0, derived length2. Pada sl2(Q), e=[h, e]/2, f=−[h, f]/2, h=[e, f], jadi L′=L dan derived series tidak mencapai0. Dua computations memisahkan solvable dari perfect. Pada masukan Borel2: L′=Qe dan L″=0, panjang derived series Borel2 dihitung 1 + 1 = 2. Latihan: membuktikan nested sequence dengan masukan Borel2: L′=Qe dan L″=0; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-09A: masukan Borel2: L′=Qe dan L″=0 hanya menguji panjang derived series Borel2; seri turunan berbeda dari seri pusat bawah.
- **Keterkaitan:** Alat: B30-04C; Pemakai: B30-09B, B30-09C, B30-09D, B30-09E, B30-10A, B30-10B, B30-10C, B30-10D, B30-10E; Orientasi: Untuk melanjutkan ke Borel dua dimensi, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Derived series menurun; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data Borel2: L′=Qe dan L″=0 memberi panjang derived series Borel2 tersebut. Karena itu, jangan abaikan bahwa seri turunan berbeda dari seri pusat bawah

</details>

<details>
<summary><strong>B. Borel dua dimensi</strong></summary>

**Catatan:** B30-09B — Borel dua dimensi: Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Data [h,e]=e pada Borel2 memberi dimensi L′=Qe=peringkat([[1]]) = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi L′=Qe untuk data [h,e]=e pada Borel2 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai basis h, e dengan [h, e]=e; • menghitung derived=ke lalu0; • menyatakan length2
- **Definisi & notasi:** Seri turunan berulang mengganti setiap Lie algebra dengan span seluruh braket unsur pada tahap itu; solvabilitas berarti seri akhirnya nol. Pada borel dua dimensi, dimensi L′=Qe menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L=span(h, e), [h, e]=e.
- **Rumus & prosedur:** 1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut [h,e]=e pada Borel2; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung dimensi L′=Qe. 2) Hitung dimensi L′=Qe dari data [h,e]=e pada Borel2 dengan substitusi eksak peringkat([[1]]) = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Representasi h=diag(1, 0), e=E12. Borel2 mempunyai L′=ke, L″=0, derived length2. Pada sl2(Q), e=[h, e]/2, f=−[h, f]/2, h=[e, f], jadi L′=L dan derived series tidak mencapai0. Dua computations memisahkan solvable dari perfect. Pada masukan [h,e]=e pada Borel2, dimensi L′=Qe dihitung peringkat([[1]]) = 1. Latihan: menghitung derived=ke lalu0 dengan masukan [h,e]=e pada Borel2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-09B: masukan [h,e]=e pada Borel2 hanya menguji dimensi L′=Qe; seri turunan berbeda dari seri pusat bawah.
- **Keterkaitan:** Alat: B30-04C, B30-09A; Pemakai: B30-09C; Orientasi: Untuk melanjutkan ke Subalgebra dan quotient solvable, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Borel dua dimensi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Dengan urutan basis yang disebut pada [h,e]=e pada Borel2, hitung peringkat([[1]])=1; hasil itu menguji dimensi L′=Qe. seri turunan berbeda dari seri pusat bawah

</details>

<details>
<summary><strong>C. Subalgebra dan quotient solvable</strong></summary>

**Catatan:** Untuk Subalgebra dan quotient solvable, periksa hal ini: Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Data S=Qe abelian sebagai subaljabar Borel2 memberi dimensi derived S′=0 × 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi derived S′ untuk data S=Qe abelian sebagai subaljabar Borel2 dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • membandingkan derived terms inklusi dan projection; • memakai termination; • membuktikan inheritance
- **Definisi & notasi:** Seri turunan berulang mengganti setiap Lie algebra dengan span seluruh braket unsur pada tahap itu; solvabilitas berarti seri akhirnya nol. Pada subalgebra dan quotient solvable, dimensi derived S′ menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: S≤L, q:L→L/I.
- **Rumus & prosedur:** 1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut S=Qe abelian sebagai subaljabar Borel2; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung dimensi turunan S′. 2) Hitung dimensi turunan S′ dari data S=Qe abelian sebagai subaljabar Borel2 dengan substitusi eksak 0 × 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Tidak memerlukan classification Lie algebras. Borel2 mempunyai L′=ke, L″=0, derived length2. Pada sl2(Q), e=[h, e]/2, f=−[h, f]/2, h=[e, f], jadi L′=L dan derived series tidak mencapai0. Dua computations memisahkan solvable dari perfect. Pada masukan S=Qe abelian sebagai subaljabar Borel2, dimensi derived S′ dihitung 0 × 1 = 0. Latihan: memakai termination dengan masukan S=Qe abelian sebagai subaljabar Borel2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-09C: masukan S=Qe abelian sebagai subaljabar Borel2 hanya menguji dimensi derived S′; seri turunan berbeda dari seri pusat bawah.
- **Keterkaitan:** Alat: B30-04C, B30-09A, B30-09B; Pemakai: B30-09D; Orientasi: Untuk melanjutkan ke Extension solvable, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Subalgebra dan quotient solvable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada S=Qe abelian sebagai subaljabar Borel2; 0 × 1 = 0 memeriksa dimensi derived S′. Batasnya: seri turunan berbeda dari seri pusat bawah

</details>

<details>
<summary><strong>D. Extension solvable</strong></summary>

**Catatan:** Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Pada kasus I abelian dan L/I solvable panjang 2, batas panjang seri solvable L dari 1+2 bernilai 1 + 2 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan batas panjang seri solvable L dari 1+2 untuk data I abelian dan L/I solvable panjang 2 dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • bila I dan L/I solvable, maka satu derived term L berada I; • iterasi derived I; • mendapat bound length sum
- **Definisi & notasi:** Seri turunan berulang mengganti setiap Lie algebra dengan span seluruh braket unsur pada tahap itu; solvabilitas berarti seri akhirnya nol. Pada extension solvable, batas panjang seri solvable L dari 1+2 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: I solvable length a, L/I length b.
- **Rumus & prosedur:** 1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut I abelian dan L/I solvable panjang 2; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung batas panjang seri solvable L dari 1+2. 2) Hitung batas panjang seri solvable L dari 1+2 dari data I abelian dan L/I solvable panjang 2 dengan substitusi eksak 1 + 2 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Normality analog grup tidak dipakai sebagai pengganti proof. Pada masukan I abelian dan L/I solvable panjang 2, batas panjang seri solvable L dari 1+2 dihitung 1 + 2 = 3. Latihan: iterasi derived I dengan masukan I abelian dan L/I solvable panjang 2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-09D: masukan I abelian dan L/I solvable panjang 2 hanya menguji batas panjang seri solvable L dari 1+2; seri turunan berbeda dari seri pusat bawah.
- **Keterkaitan:** Alat: B30-04C, B30-09A, B30-09C; Pemakai: —; Orientasi: Untuk melanjutkan ke Perfect bukan solvable, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Extension solvable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 2 = 3; data I abelian dan L/I solvable panjang 2 memberi batas panjang seri solvable L dari 1+2 tersebut. Karena itu, jangan abaikan bahwa seri turunan berbeda dari seri pusat bawah

</details>

<details>
<summary><strong>E. Perfect bukan solvable</strong></summary>

**Catatan:** B30-09E — Perfect bukan solvable: Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Data sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h memberi dimensi [sl2,sl2] untuk sertifikat perfect=1 + 1 + 1 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi [sl2,sl2] untuk sertifikat perfect untuk data sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • mengenali[L, L]=L nonzero; • series konstan; • memberi contoh sl2 char0
- **Definisi & notasi:** Seri turunan berulang mengganti setiap Lie algebra dengan span seluruh braket unsur pada tahap itu; solvabilitas berarti seri akhirnya nol. Pada perfect bukan solvable, dimensi [sl2,sl2] untuk sertifikat perfect menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L=sl2 pada characteristic0.
- **Rumus & prosedur:** 1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung dimensi [sl2,sl2] untuk sertifikat perfect. 2) Hitung dimensi [sl2,sl2] untuk sertifikat perfect dari data sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h dengan substitusi eksak 1 + 1 + 1 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada sl2(Q), rumus e=[h, e]/2, f=−[h, f]/2, h=[e, f] menunjukkan seluruh basis berada di [L, L], sehingga seri turunan tetap L. Pada masukan sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h, dimensi [sl2,sl2] untuk sertifikat perfect dihitung 1 + 1 + 1 = 3. Latihan: series konstan dengan masukan sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** sl2 atas Q pada contoh dan division 2 sah; algebra nol dikecualikan dari implikasi non-solvable. Batas unit B30-09E: masukan sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h hanya menguji dimensi [sl2,sl2] untuk sertifikat perfect; seri turunan berbeda dari seri pusat bawah.
- **Keterkaitan:** Alat: B30-04C, B30-09A; Pemakai: B30-14D; Orientasi: Untuk melanjutkan ke Lower central dan nilpotency, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Perfect bukan solvable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Jumlahkan kontribusi pada 1 + 1 + 1 = 3; data sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h memberi dimensi [sl2,sl2] untuk sertifikat perfect tersebut. seri turunan berbeda dari seri pusat bawah

</details>

</details>

<details>
<summary><strong>Bab 10: Lower central dan nilpotency</strong></summary>

**Catatan:** Bracket selalu dengan L, membedakan nilpotent dari solvable. Definisi Bab: γ1=L, γ_(r+1)=[L, γr]; class c bila γ_(c+1)=0, γc≠0. Batas Bab: Algebra nol diberi class0 secara konvensi.

<details>
<summary><strong>A. Ideal lower central</strong></summary>

**Catatan:** Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Pada kasus [E12,E23]=E13 pada matriks segitiga atas ketat 3×3, kelas nilpotensi dari γ2=QE13, γ3=0 bernilai 1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kelas nilpotensi dari γ2=QE13, γ3=0 untuk data [E12,E23]=E13 pada matriks segitiga atas ketat 3×3 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • memakai Jacobi untuk bracket subspaces; • membuktikan γr ideals; • menutup sequence
- **Definisi & notasi:** Seri pusat bawah didefinisikan dengan γ1=L dan γr+1=[L,γr]; nilpotensi berarti ada tahap hingga yang menjadi nol. Pada ideal lower central, kelas nilpotensi dari γ2=QE13, γ3=0 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: γ1=L, γ_(r+1)=[L, γr].
- **Rumus & prosedur:** 1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data [E12,E23]=E13 pada matriks segitiga atas ketat 3×3; identifikasi basis yang tetap atau hilang, lalu tetapkan kelas nilpotensi dari γ2=QE13, γ3=0 tanpa melampaui tahap yang diketahui. 2) Hitung kelas nilpotensi dari γ2=QE13, γ3=0 dari data [E12,E23]=E13 pada matriks segitiga atas ketat 3×3 dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Abelian nonzero class1. Pada strictly upper triangular3×3, bracket [E12, E23]=E13 dan E13 central. Lower central dimensions3, 1, 0 memberi class2. Pada Borel2, γ2=ke =γ3, sehingga solvable tetapi tidak nilpotent. Pada masukan [E12,E23]=E13 pada matriks segitiga atas ketat 3×3, kelas nilpotensi dari γ2=QE13, γ3=0 dihitung 1 + 1 = 2. Latihan: membuktikan γr ideals dengan masukan [E12,E23]=E13 pada matriks segitiga atas ketat 3×3; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-10A: masukan [E12,E23]=E13 pada matriks segitiga atas ketat 3×3 hanya menguji kelas nilpotensi dari γ2=QE13, γ3=0; nilpotensi tidak boleh disimpulkan hanya dari solvabilitas.
- **Keterkaitan:** Alat: B30-09A; Pemakai: B30-10B, B30-10C, B30-10D, B30-10E, B30-11A, B30-11B, B30-11C, B30-11D, B30-11E; Orientasi: Untuk melanjutkan ke Nilpotent mengimplikasikan solvable, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Ideal lower central; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data [E12,E23]=E13 pada matriks segitiga atas ketat 3×3 memberi kelas nilpotensi dari γ2=QE13, γ3=0 tersebut. Karena itu, jangan abaikan bahwa nilpotensi tidak boleh disimpulkan hanya dari solvabilitas

</details>

<details>
<summary><strong>B. Nilpotent mengimplikasikan solvable</strong></summary>

**Catatan:** B30-10B — Nilpotent mengimplikasikan solvable: Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Data peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z memberi peringkat peta bracket, yaitu dim H′=peringkat([[0,0,0],[0,0,0],[1,0,0]]) = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan peringkat peta bracket, yaitu dim H′ untuk data peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • membuktikan L^(r)⊆γ_(r+1) via induction; • memakai termination lower central; • tidak perlu bound optimal
- **Definisi & notasi:** Seri pusat bawah didefinisikan dengan γ1=L dan γr+1=[L,γr]; nilpotensi berarti ada tahap hingga yang menjadi nol. Pada nilpotent mengimplikasikan solvable, peringkat peta bracket, yaitu dim H′ menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L^(r)⊆γ_(r+1).
- **Rumus & prosedur:** 1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data peta braket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z; identifikasi basis yang tetap atau hilang, lalu tetapkan peringkat peta braket, yaitu dim H′ tanpa melampaui tahap yang diketahui. 2) Hitung peringkat peta braket, yaitu dim H′ dari data peta braket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z dengan substitusi eksak peringkat([[0,0,0],[0,0,0],[1,0,0]]) = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Heisenberg class2 juga solvable. Pada strictly upper triangular3×3, bracket [E12, E23]=E13 dan E13 central. Lower central dimensions3, 1, 0 memberi class2. Pada Borel2, γ2=ke =γ3, sehingga solvable tetapi tidak nilpotent. Pada masukan peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z, peringkat peta bracket, yaitu dim H′ dihitung peringkat([[0,0,0],[0,0,0],[1,0,0]]) = 1. Latihan: memakai termination lower central dengan masukan peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-10B: masukan peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z hanya menguji peringkat peta bracket, yaitu dim H′; nilpotensi tidak boleh disimpulkan hanya dari solvabilitas.
- **Keterkaitan:** Alat: B30-09A, B30-10A; Pemakai: B30-10C, B30-10E; Orientasi: Untuk melanjutkan ke Solvable tidak nilpotent, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Nilpotent mengimplikasikan solvable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Dengan urutan basis yang disebut pada peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z, hitung peringkat([[0, 0, 0], [0, 0, 0], [1, 0, 0]])=1; hasil itu menguji peringkat peta bracket, yaitu dim H′. nilpotensi tidak boleh disimpulkan hanya dari solvabilitas

</details>

<details>
<summary><strong>C. Solvable tidak nilpotent</strong></summary>

**Catatan:** Untuk Solvable tidak nilpotent, periksa hal ini: Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Data Borel2: [h,e]=e dan γr=Qe untuk r≥2 memberi koefisien e pada γ4=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e pada γ4 untuk data Borel2: [h,e]=e dan γr=Qe untuk r≥2 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai [h, e]=e; • lower central γ2=ke dan γr=ke selanjutnya; • derived tetap terminates
- **Definisi & notasi:** Seri pusat bawah didefinisikan dengan γ1=L dan γr+1=[L,γr]; nilpotensi berarti ada tahap hingga yang menjadi nol. Pada solvable tidak nilpotent, koefisien e pada γ4 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Borel2[h, e]=e.
- **Rumus & prosedur:** 1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data Borel2: [h,e]=e dan γr=Qe untuk r≥2; identifikasi basis yang tetap atau hilang, lalu tetapkan koefisien e pada γ4 tanpa melampaui tahap yang diketahui. 2) Hitung koefisien e pada γ4 dari data Borel2: [h,e]=e dan γr=Qe untuk r≥2 dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Borel2 menjadi certificate pemisahan. Pada strictly upper triangular3×3, bracket [E12, E23]=E13 dan E13 central. Lower central dimensions3, 1, 0 memberi class2. Pada Borel2, γ2=ke =γ3, sehingga solvable tetapi tidak nilpotent. Pada masukan Borel2: [h,e]=e dan γr=Qe untuk r≥2, koefisien e pada γ4 dihitung 1 × 1 = 1. Latihan: lower central γ2=ke dan γr=ke selanjutnya dengan masukan Borel2: [h,e]=e dan γr=Qe untuk r≥2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-10C: masukan Borel2: [h,e]=e dan γr=Qe untuk r≥2 hanya menguji koefisien e pada γ4; nilpotensi tidak boleh disimpulkan hanya dari solvabilitas.
- **Keterkaitan:** Alat: B30-09A, B30-10A, B30-10B; Pemakai: B30-19B; Orientasi: Untuk melanjutkan ke Center algebra nilpotent, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Solvable tidak nilpotent; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada Borel2: [h,e]=e dan γr=Qe untuk r≥2; 1 × 1 = 1 memeriksa koefisien e pada γ4. Batasnya: nilpotensi tidak boleh disimpulkan hanya dari solvabilitas

</details>

<details>
<summary><strong>D. Center algebra nilpotent</strong></summary>

**Catatan:** Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Pada kasus v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0, dim Z(H)=3−peringkat dua kendala sentralitas bernilai 3 − 2 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dim Z(H)=3−peringkat dua kendala sentralitas untuk data v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mengambil γc terakhir nonzero; • [L, γc]=0; • menaruh γc di center
- **Definisi & notasi:** Seri pusat bawah didefinisikan dengan γ1=L dan γr+1=[L,γr]; nilpotensi berarti ada tahap hingga yang menjadi nol. Pada center algebra nilpotent, dim Z(H)=3−peringkat dua kendala sentralitas menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: γc≠0, γ_(c+1)=0.
- **Rumus & prosedur:** 1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0; identifikasi basis yang tetap atau hilang, lalu tetapkan dim Z(H)=3−peringkat dua kendala sentralitas tanpa melampaui tahap yang diketahui. 2) Hitung dim Z(H)=3−peringkat dua kendala sentralitas dari data v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0 dengan substitusi eksak 3 − 2 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Nonzero nilpotent finite class pasti center nonzero. Pada masukan v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0, dim Z(H)=3−peringkat dua kendala sentralitas dihitung 3 − 2 = 1. Latihan: [L, γc]=0 dengan masukan v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-10D: masukan v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0 hanya menguji dim Z(H)=3−peringkat dua kendala sentralitas; nilpotensi tidak boleh disimpulkan hanya dari solvabilitas.
- **Keterkaitan:** Alat: B30-09A, B30-10A; Pemakai: —; Orientasi: Untuk melanjutkan ke Upper triangular ketat, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Center algebra nilpotent; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 3 − 2 = 1; substitusi v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0 memberi dim Z(H)=3−peringkat dua kendala sentralitas tersebut. Karena itu, jangan abaikan bahwa nilpotensi tidak boleh disimpulkan hanya dari solvabilitas

</details>

<details>
<summary><strong>E. Upper triangular ketat</strong></summary>

**Catatan:** B30-10E — Upper triangular ketat: Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Data [E12,E23]=E13 pada matriks segitiga atas ketat memberi koefisien E13 pada braket dua matriks basis berurutan=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien E13 pada braket dua matriks basis berurutan untuk data [E12,E23]=E13 pada matriks segitiga atas ketat dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai superdiagonal distance products; • bracket menaikkan distance; • memperoleh nilpotency bound n−1
- **Definisi & notasi:** Seri pusat bawah didefinisikan dengan γ1=L dan γr+1=[L,γr]; nilpotensi berarti ada tahap hingga yang menjadi nol. Pada upper triangular ketat, koefisien E13 pada braket dua matriks basis berurutan menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Un strictly upper triangular n×n.
- **Rumus & prosedur:** 1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data [E12,E23]=E13 pada matriks segitiga atas ketat; identifikasi basis yang tetap atau hilang, lalu tetapkan koefisien E13 pada braket dua matriks basis berurutan tanpa melampaui tahap yang diketahui. 2) Hitung koefisien E13 pada braket dua matriks basis berurutan dari data [E12,E23]=E13 pada matriks segitiga atas ketat dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada matriks strictly upper triangular tiga kali tiga, [E12, E23]=E13 dan E13 sentral sehingga γ2=QE13, γ3=0. Pada masukan [E12,E23]=E13 pada matriks segitiga atas ketat, koefisien E13 pada braket dua matriks basis berurutan dihitung 1 × 1 = 1. Latihan: bracket menaikkan distance dengan masukan [E12,E23]=E13 pada matriks segitiga atas ketat; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Ukuran n finite dan n≥2 untuk klaim kelas n−1; braket adalah komutator atas Q. Batas unit B30-10E: masukan [E12,E23]=E13 pada matriks segitiga atas ketat hanya menguji koefisien E13 pada braket dua matriks basis berurutan; nilpotensi tidak boleh disimpulkan hanya dari solvabilitas.
- **Keterkaitan:** Alat: B30-09A, B30-10A, B30-10B; Pemakai: —; Orientasi: Untuk melanjutkan ke Heisenberg sebagai contoh lengkap, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Upper triangular ketat; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada [E12,E23]=E13 pada matriks segitiga atas ketat; 1 × 1 = 1 memeriksa koefisien E13 pada braket dua matriks basis berurutan. nilpotensi tidak boleh disimpulkan hanya dari solvabilitas

</details>

</details>

<details>
<summary><strong>Bab 11: Heisenberg sebagai contoh lengkap</strong></summary>

**Catatan:** Satu central bracket memberi quotient, center dan derivasi yang terukur. Definisi Bab: H basis x, y, z, [x, y]=z, [x, z]=[y, z]=0 atas Q. Batas Bab: H berdimensi3, bukan grup Heisenberg atau manifold.

<details>
<summary><strong>A. Jacobi Heisenberg</strong></summary>

**Catatan:** Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Pada kasus [x,y]=z, z sentral pada H; Jacobi(x,y,x), koefisien z pada jumlah Jacobi(x,y,x) bernilai 0 × 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien z pada jumlah Jacobi(x,y,x) untuk data [x,y]=z, z sentral pada H; Jacobi(x,y,x) dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • inner bracket selalu kelipatan z; • outer bracket nol; • Jacobi terpenuhi
- **Definisi & notasi:** Aljabar Heisenberg berdimensi tiga memiliki [x,y]=z dan z sentral; relasi ini menentukan bracket, pusat, dan seri pusat bawahnya. Pada jacobi heisenberg, koefisien z pada jumlah Jacobi(x,y,x) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: H span(x, y, z), [x, y]=z central.
- **Rumus & prosedur:** 1) Substitusikan relasi [x,y]=z dan sentralitas z pada data [x,y]=z, z sentral pada H; Jacobi(x,y,x); hitung braket atau kendala koordinat yang tersisa hingga memperoleh koefisien z pada jumlah Jacobi(x,y,x). 2) Hitung koefisien z pada jumlah Jacobi(x,y,x) dari data [x,y]=z, z sentral pada H; Jacobi(x,y,x) dengan substitusi eksak 0 × 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Dalam H dengan [x, y]=z dan z sentral, suku Jacobi [x, [y, x]]=[x, −z]=0 dan dua suku siklik lainnya juga nol. Pada masukan [x,y]=z, z sentral pada H; Jacobi(x,y,x), koefisien z pada jumlah Jacobi(x,y,x) dihitung 0 × 1 = 0. Latihan: outer bracket nol dengan masukan [x,y]=z, z sentral pada H; Jacobi(x,y,x); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** H atas Q; braket didefinisikan bilinear dan alternating sebelum Jacobi diperiksa. Batas unit B30-11A: masukan [x,y]=z, z sentral pada H; Jacobi(x,y,x) hanya menguji koefisien z pada jumlah Jacobi(x,y,x); semua klaim memakai bracket Heisenberg yang dinyatakan.
- **Keterkaitan:** Alat: B30-02C, B30-10A; Pemakai: B30-11B, B30-11C, B30-11D, B30-11E; Orientasi: Untuk melanjutkan ke Center dan derived H, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Jacobi Heisenberg; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [x,y]=z, z sentral pada H; Jacobi(x,y,x); 0 × 1 = 0 memeriksa koefisien z pada jumlah Jacobi(x,y,x). Karena itu, jangan abaikan bahwa semua klaim memakai bracket Heisenberg yang dinyatakan

</details>

<details>
<summary><strong>B. Center dan derived H</strong></summary>

**Catatan:** B30-11B — Center dan derived H: Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Data v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H memberi dimensi Z(H) dari syarat a=b=0=3 − 2 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi Z(H) dari syarat a=b=0 untuk data v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • menghitung [ax+by+cz, x] dan [y]; • memaksa a=b=0; • memperoleh Z(H)=[H, H]=Qz
- **Definisi & notasi:** Aljabar Heisenberg berdimensi tiga memiliki [x,y]=z dan z sentral; relasi ini menentukan bracket, pusat, dan seri pusat bawahnya. Pada center dan derived h, dimensi Z(H) dari syarat a=b=0 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: v=ax+by+cz di H.
- **Rumus & prosedur:** 1) Substitusikan relasi [x,y]=z dan sentralitas z pada data v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H; hitung braket atau kendala koordinat yang tersisa hingga memperoleh dimensi Z(H) dari syarat a=b=0. 2) Hitung dimensi Z(H) dari syarat a=b=0 dari data v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H dengan substitusi eksak 3 − 2 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Untuk v=ax+by+cz, persamaan [v, x]=−bz dan [v, y]=az memberi Z(H)=Qz sedangkan [H, H]=Qz. Pada masukan v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H, dimensi Z(H) dari syarat a=b=0 dihitung 3 − 2 = 1. Latihan: memaksa a=b=0 dengan masukan v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Koefisien a, b, c di Q; equality pusat dan turunan merupakan sifat khusus H, bukan identitas umum Lie. Batas unit B30-11B: masukan v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H hanya menguji dimensi Z(H) dari syarat a=b=0; semua klaim memakai bracket Heisenberg yang dinyatakan.
- **Keterkaitan:** Alat: B30-02C, B30-10A, B30-11A; Pemakai: B30-11C, B30-11D, B30-11E, B30-12A, B30-12B, B30-12C, B30-12D, B30-12E, B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Untuk melanjutkan ke Nilpotency H, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Center dan derived H; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 3 − 2 = 1; substitusi v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H memberi dimensi Z(H) dari syarat a=b=0 tersebut. semua klaim memakai bracket Heisenberg yang dinyatakan

</details>

<details>
<summary><strong>C. Nilpotency H</strong></summary>

**Catatan:** Untuk Nilpotency H, periksa hal ini: Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Data γ1=H, γ2=Qz, γ3=0 pada H memberi kelas nilpotensi H=1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kelas nilpotensi H untuk data γ1=H, γ2=Qz, γ3=0 pada H dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menghitung γ2=Qz, γ3=0; • memeriksa γ2 nonzero; • nilpotency class2
- **Definisi & notasi:** Aljabar Heisenberg berdimensi tiga memiliki [x,y]=z dan z sentral; relasi ini menentukan bracket, pusat, dan seri pusat bawahnya. Pada nilpotency h, kelas nilpotensi H menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: γ2(H)=kz.
- **Rumus & prosedur:** 1) Substitusikan relasi [x,y]=z dan sentralitas z pada data γ1=H, γ2=Qz, γ3=0 pada H; hitung braket atau kendala koordinat yang tersisa hingga memperoleh kelas nilpotensi H. 2) Hitung kelas nilpotensi H dari data γ1=H, γ2=Qz, γ3=0 pada H dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Seri pusat bawah H memberikan γ1=H, γ2=Qz, γ3=0 sehingga kelas nilpotensi tepat 2 karena z≠0. Pada masukan γ1=H, γ2=Qz, γ3=0 pada H, kelas nilpotensi H dihitung 1 + 1 = 2. Latihan: memeriksa γ2 nonzero dengan masukan γ1=H, γ2=Qz, γ3=0 pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Algebra contoh H tidak nol dan z basis nonzero; konvensi kelas nol hanya untuk algebra nol. Batas unit B30-11C: masukan γ1=H, γ2=Qz, γ3=0 pada H hanya menguji kelas nilpotensi H; semua klaim memakai bracket Heisenberg yang dinyatakan.
- **Keterkaitan:** Alat: B30-02C, B30-10A, B30-11A, B30-11B; Pemakai: B30-19A; Orientasi: Untuk melanjutkan ke Ideal Heisenberg, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Nilpotency H; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Jumlahkan kontribusi pada 1 + 1 = 2; data γ1=H, γ2=Qz, γ3=0 pada H memberi kelas nilpotensi H tersebut. Batasnya: semua klaim memakai bracket Heisenberg yang dinyatakan

</details>

<details>
<summary><strong>D. Ideal Heisenberg</strong></summary>

**Catatan:** Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Pada kasus I=Qx+Qz dan [y,x]=−z pada H, dimensi ideal I bernilai 1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi ideal I untuk data I=Qx+Qz dan [y,x]=−z pada H dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menguji span(x, z); • bracket L masuk Qz; • quotient satu dimensi abelian
- **Definisi & notasi:** Aljabar Heisenberg berdimensi tiga memiliki [x,y]=z dan z sentral; relasi ini menentukan bracket, pusat, dan seri pusat bawahnya. Pada ideal heisenberg, dimensi ideal I menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: I=span(x, z) di H.
- **Rumus & prosedur:** 1) Substitusikan relasi [x,y]=z dan sentralitas z pada data I=Qx+Qz dan [y,x]=−z pada H; hitung braket atau kendala koordinat yang tersisa hingga memperoleh dimensi ideal I. 2) Hitung dimensi ideal I dari data I=Qx+Qz dan [y,x]=−z pada H dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Subruang I=Qx+Qz di H memenuhi [y, x]=−z∈I dan [H, z]=0 sehingga ideal; hasil bagi H/I berdimensi satu. Pada masukan I=Qx+Qz dan [y,x]=−z pada H, dimensi ideal I dihitung 1 + 1 = 2. Latihan: bracket L masuk Qz dengan masukan I=Qx+Qz dan [y,x]=−z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** I pada contoh subruang atas Q; pemeriksaan meliputi x, y, z dari H, bukan hanya basis I. Batas unit B30-11D: masukan I=Qx+Qz dan [y,x]=−z pada H hanya menguji dimensi ideal I; semua klaim memakai bracket Heisenberg yang dinyatakan.
- **Keterkaitan:** Alat: B30-02C, B30-10A, B30-11A, B30-11B; Pemakai: B30-18B; Orientasi: Untuk melanjutkan ke Derivasi diagonal H, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Ideal Heisenberg; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data I=Qx+Qz dan [y,x]=−z pada H memberi dimensi ideal I tersebut. Karena itu, jangan abaikan bahwa semua klaim memakai bracket Heisenberg yang dinyatakan

</details>

<details>
<summary><strong>E. Derivasi diagonal H</strong></summary>

**Catatan:** B30-11E — Derivasi diagonal H: Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Data D(x)=x, D(y)=2y, D(z)=3z pada H memberi koefisien z pada D[x,y]=1 + 2 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien z pada D[x,y] untuk data D(x)=x, D(y)=2y, D(z)=3z pada H dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • menetapkan Dx=ax, Dy=by; • Leibniz memaksa Dz=(a+b)z; • memeriksa pasangan lain
- **Definisi & notasi:** Aljabar Heisenberg berdimensi tiga memiliki [x,y]=z dan z sentral; relasi ini menentukan bracket, pusat, dan seri pusat bawahnya. Pada derivasi diagonal h, koefisien z pada D[x,y] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Dx=ax, Dy=by, Dz=cz.
- **Rumus & prosedur:** 1) Substitusikan relasi [x,y]=z dan sentralitas z pada data D(x)=x, D(y)=2y, D(z)=3z pada H; hitung braket atau kendala koordinat yang tersisa hingga memperoleh koefisien z pada D[x,y]. 2) Hitung koefisien z pada D[x,y] dari data D(x)=x, D(y)=2y, D(z)=3z pada H dengan substitusi eksak 1 + 2 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Peta diagonal D dengan Dx=x, Dy=2y, Dz=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Pada masukan D(x)=x, D(y)=2y, D(z)=3z pada H, koefisien z pada D[x,y] dihitung 1 + 2 = 3. Latihan: Leibniz memaksa Dz=(a+b)z dengan masukan D(x)=x, D(y)=2y, D(z)=3z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** D diagonal dalam basis x, y, z dan field Q; operator tak diagonal tidak diklasifikasikan oleh syarat tunggal ini. Batas unit B30-11E: masukan D(x)=x, D(y)=2y, D(z)=3z pada H hanya menguji koefisien z pada D[x,y]; semua klaim memakai bracket Heisenberg yang dinyatakan.
- **Keterkaitan:** Alat: B30-02C, B30-10A, B30-11A, B30-11B; Pemakai: B30-19D; Orientasi: Untuk melanjutkan ke Automorfisme Heisenberg secara aljabar, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Derivasi diagonal H; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Jumlahkan kontribusi pada 1 + 2 = 3; data D(x)=x, D(y)=2y, D(z)=3z pada H memberi koefisien z pada D[x,y] tersebut. semua klaim memakai bracket Heisenberg yang dinyatakan

</details>

</details>

<details>
<summary><strong>Bab 12: Automorfisme Heisenberg secara aljabar</strong></summary>

**Catatan:** Aksi pada quotient menentukan skala pusat tetapi masih menyisakan central shifts. Definisi Bab: H basis x, y, z, [x, y]=z; A=[[a, b], [c, d]], φx=ax+cy+pz, φy=bx+dy+qz. Batas Bab: Ini matrix algebraic description, bukan kajian Lie group/manifold.

<details>
<summary><strong>A. Citra pusat automorfisme</strong></summary>

**Catatan:** Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Pada kasus φ(x)=2x, φ(y)=y, φ(z)=2z pada H, faktor skala automorfisme pada pusat Qz bernilai 2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan faktor skala automorfisme pada pusat Qz untuk data φ(x)=2x, φ(y)=y, φ(z)=2z pada H dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • memakai Z(H)=kz characteristic; • φz=λz dengan λ≠0; • memakai bracket generator
- **Definisi & notasi:** Automorfisme Heisenberg adalah peta linear bijektif yang mempertahankan [x,y]=z; aksi pada hasil bagi dan komponen pusat saling terikat. Pada citra pusat automorfisme, faktor skala automorfisme pada pusat Qz menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: φ automorphism H.
- **Rumus & prosedur:** 1) Hitung citra pembangkit pada φ(x)=2x, φ(y)=y, φ(z)=2z pada H, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan faktor skala automorfisme pada pusat Qz. 2) Hitung faktor skala automorfisme pada pusat Qz dari data φ(x)=2x, φ(y)=y, φ(z)=2z pada H dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Automorfisme H dengan x↦2x, y↦y, z↦2z mengirim garis pusat Qz ke dirinya dan tidak mengirim z menjadi nol. Pada masukan φ(x)=2x, φ(y)=y, φ(z)=2z pada H, faktor skala automorfisme pada pusat Qz dihitung 2 × 1 = 2. Latihan: φz=λz dengan λ≠0 dengan masukan φ(x)=2x, φ(y)=y, φ(z)=2z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Peta harus bijektif; preservasi pusat sebagai himpunan memakai surjektivitas, bukan sekadar linearitas. Batas unit B30-12A: masukan φ(x)=2x, φ(y)=y, φ(z)=2z pada H hanya menguji faktor skala automorfisme pada pusat Qz; skala pada pusat wajib cocok dengan determinan peta hasil bagi.
- **Keterkaitan:** Alat: B30-05A, B30-11B; Pemakai: B30-12B, B30-12C, B30-12D, B30-12E; Orientasi: Untuk melanjutkan ke Skala determinant pusat, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Citra pusat automorfisme; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada φ(x)=2x, φ(y)=y, φ(z)=2z pada H; 2 × 1 = 2 memeriksa faktor skala automorfisme pada pusat Qz. Karena itu, jangan abaikan bahwa skala pada pusat wajib cocok dengan determinan peta hasil bagi

</details>

<details>
<summary><strong>B. Skala determinant pusat</strong></summary>

**Catatan:** B30-12B — Skala determinant pusat: Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Data φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z memberi koefisien z pada [φx,φy]=1 × 3 − 1 × 2 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien z pada [φx,φy] untuk data φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • menghitung [φx, φy]=(ad−bc)z; • membandingkan φ[x, y]; • memperoleh λ=det A
- **Definisi & notasi:** Automorfisme Heisenberg adalah peta linear bijektif yang mempertahankan [x,y]=z; aksi pada hasil bagi dan komponen pusat saling terikat. Pada skala determinant pusat, koefisien z pada [φx,φy] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: φx=ax+cy+pz, φy=bx+dy+qz.
- **Rumus & prosedur:** 1) Hitung citra pembangkit pada φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan koefisien z pada [φx,φy]. 2) Hitung koefisien z pada [φx,φy] dari data φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z dengan substitusi eksak 1 × 3 − 1 × 2 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Untuk φx=x+y dan φy=2x+3y, braket [φx, φy]=(3−2)z=z sehingga φz harus z. Pada masukan φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z, koefisien z pada [φx,φy] dihitung 1 × 3 − 1 × 2 = 1. Latihan: membandingkan φ[x, y] dengan masukan φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Matriks A berukuran dua atas Q; penambahan komponen pusat tidak memengaruhi perhitungan braket. Batas unit B30-12B: masukan φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z hanya menguji koefisien z pada [φx,φy]; skala pada pusat wajib cocok dengan determinan peta hasil bagi.
- **Keterkaitan:** Alat: B30-05A, B30-11B, B30-12A; Pemakai: B30-12C, B30-12D, B30-12E; Orientasi: Untuk melanjutkan ke Central shifts bebas, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Skala determinant pusat; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 1 × 3 − 1 × 2 = 1; substitusi φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z memberi koefisien z pada [φx,φy] tersebut. skala pada pusat wajib cocok dengan determinan peta hasil bagi

</details>

<details>
<summary><strong>C. Central shifts bebas</strong></summary>

**Catatan:** Untuk Central shifts bebas, periksa hal ini: Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Data φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H memberi koefisien z pada [φx,φy]=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien z pada [φx,φy] untuk data φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • menambahkan pz, qz pada images generator; • central brackets tidak berubah; • memperluas map linear
- **Definisi & notasi:** Automorfisme Heisenberg adalah peta linear bijektif yang mempertahankan [x,y]=z; aksi pada hasil bagi dan komponen pusat saling terikat. Pada central shifts bebas, koefisien z pada [φx,φy] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: p, q central shifts.
- **Rumus & prosedur:** 1) Hitung citra pembangkit pada φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan koefisien z pada [φx,φy]. 2) Hitung koefisien z pada [φx,φy] dari data φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Geser x↦x+5z, y↦y−2z, z↦z; braket dua citra tetap z dan invers diperoleh dengan pergeseran −5z dan +2z. Pada masukan φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H, koefisien z pada [φx,φy] dihitung 1 × 1 = 1. Latihan: central brackets tidak berubah dengan masukan φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Aksi pada H/Qz identitas pada keluarga ini; rumus penjumlahan parameter tidak dipakai untuk seluruh automorfisme dengan A umum. Batas unit B30-12C: masukan φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H hanya menguji koefisien z pada [φx,φy]; skala pada pusat wajib cocok dengan determinan peta hasil bagi.
- **Keterkaitan:** Alat: B30-05A, B30-11B, B30-12A, B30-12B; Pemakai: B30-12D, B30-12E; Orientasi: Untuk melanjutkan ke Matrix automorfisme lengkap, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Central shifts bebas; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H; 1 × 1 = 1 memeriksa koefisien z pada [φx,φy]. Batasnya: skala pada pusat wajib cocok dengan determinan peta hasil bagi

</details>

<details>
<summary><strong>D. Matrix automorfisme lengkap</strong></summary>

**Catatan:** Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Pada kasus A=diag(2,3), φ(z)=det(A)z pada H, faktor skala pusat det(A) bernilai 2 × 3 = 6.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan faktor skala pusat det(A) untuk data A=diag(2,3), φ(z)=det(A)z pada H dan menjelaskan peran hipotesis yang membuat nilai 6 berlaku.
- **Poin bahasan:** • menulis matrix columns(a, c, p), (b, d, q), (0, 0, det A); • determinant total(det A)²; • membuktikan semua map formula bijective hom
- **Definisi & notasi:** Automorfisme Heisenberg adalah peta linear bijektif yang mempertahankan [x,y]=z; aksi pada hasil bagi dan komponen pusat saling terikat. Pada matrix automorfisme lengkap, faktor skala pusat det(A) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: M columns(a, c, p), (b, d, q), (0, 0, det A).
- **Rumus & prosedur:** 1) Hitung citra pembangkit pada A=diag(2,3), φ(z)=det(A)z pada H, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan faktor skala pusat det(A). 2) Hitung faktor skala pusat det(A) dari data A=diag(2,3), φ(z)=det(A)z pada H dengan substitusi eksak 2 × 3 = 6; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Jika A=diag(2, 3) dan pergeseran pusat nol, matriks penuh φ adalah diag(2, 3, 6) dengan determinan 36=(det A)². Pada masukan A=diag(2,3), φ(z)=det(A)z pada H, faktor skala pusat det(A) dihitung 2 × 3 = 6. Latihan: determinant total(det A)² dengan masukan A=diag(2,3), φ(z)=det(A)z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** A invertibel atas Q untuk automorfisme; p, q sembarang skalar dan tidak mengubah syarat invertibilitas. Batas unit B30-12D: masukan A=diag(2,3), φ(z)=det(A)z pada H hanya menguji faktor skala pusat det(A); skala pada pusat wajib cocok dengan determinan peta hasil bagi.
- **Keterkaitan:** Alat: B30-05A, B30-11B, B30-12A, B30-12B, B30-12C; Pemakai: B30-12E; Orientasi: Untuk melanjutkan ke Aksi quotient bukan faithful, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Matrix automorfisme lengkap; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada A=diag(2,3), φ(z)=det(A)z pada H; 2 × 3 = 6 memeriksa faktor skala pusat det(A). Karena itu, jangan abaikan bahwa skala pada pusat wajib cocok dengan determinan peta hasil bagi

</details>

<details>
<summary><strong>E. Aksi quotient bukan faithful</strong></summary>

**Catatan:** B30-12E — Aksi quotient bukan faithful: Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Data φ(x)=x+z, φ(y)=y, φ(z)=z pada H memberi koefisien x+Z pada pφ(x) dalam H/Z=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien x+Z pada pφ(x) dalam H/Z untuk data φ(x)=x+z, φ(y)=y, φ(z)=z pada H dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mengambil central shift nonzero; • induced map H/Z(H) identity; • φ sendiri bukan identity
- **Definisi & notasi:** Automorfisme Heisenberg adalah peta linear bijektif yang mempertahankan [x,y]=z; aksi pada hasil bagi dan komponen pusat saling terikat. Pada aksi quotient bukan faithful, koefisien x+Z pada pφ(x) dalam H/Z menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: φx=x+z, φy=y.
- **Rumus & prosedur:** 1) Hitung citra pembangkit pada φ(x)=x+z, φ(y)=y, φ(z)=z pada H, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan koefisien x+Z pada pφ(x) dalam H/Z. 2) Hitung koefisien x+Z pada pφ(x) dalam H/Z dari data φ(x)=x+z, φ(y)=y, φ(z)=z pada H dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pergeseran x↦x+z, y↦y, z↦z bukan identitas H, tetapi kedua kelas x+Qz, y+Qz tetap pada hasil bagi. Pada masukan φ(x)=x+z, φ(y)=y, φ(z)=z pada H, koefisien x+Z pada pφ(x) dalam H/Z dihitung 1 × 1 = 1. Latihan: induced map H/Z(H) identity dengan masukan φ(x)=x+z, φ(y)=y, φ(z)=z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Yang dibandingkan adalah automorfisme algebra H dan aksi terinduksinya pada hasil bagi; bukan representasi adjoint H. Batas unit B30-12E: masukan φ(x)=x+z, φ(y)=y, φ(z)=z pada H hanya menguji koefisien x+Z pada pφ(x) dalam H/Z; skala pada pusat wajib cocok dengan determinan peta hasil bagi.
- **Keterkaitan:** Alat: B30-05A, B30-11B, B30-12A, B30-12B, B30-12C, B30-12D; Pemakai: —; Orientasi: Untuk melanjutkan ke sl2 dan perubahan characteristic, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Aksi quotient bukan faithful; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada φ(x)=x+z, φ(y)=y, φ(z)=z pada H; 1 × 1 = 1 memeriksa koefisien x+Z pada pφ(x) dalam H/Z. skala pada pusat wajib cocok dengan determinan peta hasil bagi

</details>

</details>

<details>
<summary><strong>Bab 13: sl2 dan perubahan characteristic</strong></summary>

**Catatan:** Tiga relasi mengendalikan contoh, namun division2 wajib sah. Definisi Bab: k=Q atau C, e=E12, f=E21, h=diag(1, −1); sl2 span(e, f, h). Batas Bab: Characteristic0 untuk simplicity dan weight arguments di sini.

<details>
<summary><strong>A. Tabel sl2</strong></summary>

**Catatan:** Periksa karakteristik sebelum membagi relasi dengan 2. Pada kasus [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q), koefisien e pada [h,e] bernilai 2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e pada [h,e] untuk data [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q) dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menghitung [h, e]=2e, [h, f]=−2f, [e, f]=h; • melengkapi diagonal nol dan skew; • memeriksa closure
- **Definisi & notasi:** sl2(k) adalah ruang matriks trace-nol dua kali dua dengan braket komutator; karakteristik medan membatasi argumen yang membagi dengan dua. Pada tabel sl2, koefisien e pada [h,e] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: e=E12, f=E21, h=E11−E22.
- **Rumus & prosedur:** 1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q); susun koefisien basis atau kendala ideal untuk memperoleh koefisien e pada [h,e]. 2) Hitung koefisien e pada [h,e] dari data [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q) dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Sembilan ordered pairs basis. Di sl2(Q), ad_h mempunyai eigenvalues2, −2, 0 pada e, f, h. Projection ke e-weight ialah t(t+2)/8 dievaluasi t=ad_h. Terapkan pada e+f+h untuk mendapat e sebelum ideal closure menjangkau basis lain. Pada masukan [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q), koefisien e pada [h,e] dihitung 2 × 1 = 2. Latihan: melengkapi diagonal nol dan skew dengan masukan [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-13A: masukan [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q) hanya menguji koefisien e pada [h,e]; pembagian dengan dua hanya sah pada karakteristik bukan dua.
- **Keterkaitan:** Alat: B30-02C, B30-02D, B30-07A; Pemakai: B30-13B, B30-13C, B30-13D, B30-13E, B30-13F, B30-14A, B30-14B, B30-14C, B30-14D, B30-14E, B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: Untuk melanjutkan ke Center sl2, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Tabel sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q); 2 × 1 = 2 memeriksa koefisien e pada [h,e]. Karena itu, jangan abaikan bahwa pembagian dengan dua hanya sah pada karakteristik bukan dua

</details>

<details>
<summary><strong>B. Center sl2</strong></summary>

**Catatan:** B30-13B — Center sl2: Periksa karakteristik sebelum membagi relasi dengan 2. Data v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0 memberi dimensi Z(sl2(Q))=3 − 3 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi Z(sl2(Q)) untuk data v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0 dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • mengkomutasi ae+bf+ch dengan h; • a=b=0; • bracket dengan e memaksa c=0
- **Definisi & notasi:** sl2(k) adalah ruang matriks trace-nol dua kali dua dengan braket komutator; karakteristik medan membatasi argumen yang membagi dengan dua. Pada center sl2, dimensi Z(sl2(Q)) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: v=ae+bf+ch di sl2.
- **Rumus & prosedur:** 1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0; susun koefisien basis atau kendala ideal untuk memperoleh dimensi Z(sl2(Q)). 2) Hitung dimensi Z(sl2(Q)) dari data v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0 dengan substitusi eksak 3 − 3 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Z(sl2)=0 sehingga ad faithful. Di sl2(Q), ad_h mempunyai eigenvalues2, −2, 0 pada e, f, h. Projection ke e-weight ialah t(t+2)/8 dievaluasi t=ad_h. Terapkan pada e+f+h untuk mendapat e sebelum ideal closure menjangkau basis lain. Pada masukan v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0, dimensi Z(sl2(Q)) dihitung 3 − 3 = 0. Latihan: a=b=0 dengan masukan v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-13B: masukan v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0 hanya menguji dimensi Z(sl2(Q)); pembagian dengan dua hanya sah pada karakteristik bukan dua.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A; Pemakai: B30-13C, B30-13E, B30-13F; Orientasi: Untuk melanjutkan ke Ideal sl2, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Center sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 3 − 3 = 0; substitusi v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0 memberi dimensi Z(sl2(Q)) tersebut. pembagian dengan dua hanya sah pada karakteristik bukan dua

</details>

<details>
<summary><strong>C. Ideal sl2</strong></summary>

**Catatan:** Untuk Ideal sl2, periksa hal ini: Periksa karakteristik sebelum membagi relasi dengan 2. Data ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya memberi dimensi ideal yang dibangkitkan=1 + 1 + 1 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi ideal yang dibangkitkan untuk data ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • memakai eigenspace projection polynomial ad_h; • nonzero ideal mengandung satu e, f atau h; • brackets menghasilkan semua basis
- **Definisi & notasi:** sl2(k) adalah ruang matriks trace-nol dua kali dua dengan braket komutator; karakteristik medan membatasi argumen yang membagi dengan dua. Pada ideal sl2, dimensi ideal yang dibangkitkan menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: I nonzero ideal sl2, k char0.
- **Rumus & prosedur:** 1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data ideal tak nol I di sl2(Q) memuat e,f atau h; braket menghasilkan ketiganya; susun koefisien basis atau kendala ideal untuk memperoleh dimensi ideal yang dibangkitkan. 2) Hitung dimensi ideal yang dibangkitkan dari data ideal tak nol I di sl2(Q) memuat e,f atau h; braket menghasilkan ketiganya dengan substitusi eksak 1 + 1 + 1 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Membuktikan simplicity sl2, tanpa classification semisimple. Di sl2(Q), ad_h mempunyai eigenvalues2, −2, 0 pada e, f, h. Projection ke e-weight ialah t(t+2)/8 dievaluasi t=ad_h. Terapkan pada e+f+h untuk mendapat e sebelum ideal closure menjangkau basis lain. Pada masukan ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya, dimensi ideal yang dibangkitkan dihitung 1 + 1 + 1 = 3. Latihan: nonzero ideal mengandung satu e, f atau h dengan masukan ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-13C: masukan ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya hanya menguji dimensi ideal yang dibangkitkan; pembagian dengan dua hanya sah pada karakteristik bukan dua.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A, B30-13B; Pemakai: B30-13E, B30-13F; Orientasi: Untuk melanjutkan ke Trace-zero bukan associative subalgebra, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Ideal sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Jumlahkan kontribusi pada 1 + 1 + 1 = 3; data ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya memberi dimensi ideal yang dibangkitkan tersebut. Batasnya: pembagian dengan dua hanya sah pada karakteristik bukan dua

</details>

<details>
<summary><strong>D. Trace-zero bukan associative subalgebra</strong></summary>

**Catatan:** Periksa karakteristik sebelum membagi relasi dengan 2. Pada kasus h=diag(1,−1), h²=I2 pada sl2(Q), jejak h² yang keluar dari sl2 bernilai 1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan jejak h² yang keluar dari sl2 untuk data h=diag(1,−1), h²=I2 pada sl2(Q) dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • mengalikan h²=I; • trace I=2; • menyatakan closure hanya bracket
- **Definisi & notasi:** sl2(k) adalah ruang matriks trace-nol dua kali dua dengan braket komutator; karakteristik medan membatasi argumen yang membagi dengan dua. Pada trace-zero bukan associative subalgebra, jejak h² yang keluar dari sl2 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: h=diag(1, −1).
- **Rumus & prosedur:** 1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data h=diag(1,−1), h²=I2 pada sl2(Q); susun koefisien basis atau kendala ideal untuk memperoleh jejak h² yang keluar dari sl2. 2) Hitung jejak h² yang keluar dari sl2 dari data h=diag(1,−1), h²=I2 pada sl2(Q) dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Jangan menyamakan Lie subalgebra dan associative subalgebra. Pada masukan h=diag(1,−1), h²=I2 pada sl2(Q), jejak h² yang keluar dari sl2 dihitung 1 + 1 = 2. Latihan: trace I=2 dengan masukan h=diag(1,−1), h²=I2 pada sl2(Q); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-13D: masukan h=diag(1,−1), h²=I2 pada sl2(Q) hanya menguji jejak h² yang keluar dari sl2; pembagian dengan dua hanya sah pada karakteristik bukan dua.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A; Pemakai: B30-14C; Orientasi: Untuk melanjutkan ke Char2 contrast, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Trace-zero bukan associative subalgebra; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data h=diag(1,−1), h²=I2 pada sl2(Q) memberi jejak h² yang keluar dari sl2 tersebut. Karena itu, jangan abaikan bahwa pembagian dengan dua hanya sah pada karakteristik bukan dua

</details>

<details>
<summary><strong>E. Char2 contrast</strong></summary>

**Catatan:** B30-13E — Char2 contrast: Periksa karakteristik sebelum membagi relasi dengan 2. Data [I2,I2]=0 pada matriks atas F2 memberi koefisien komutator I2 dengan dirinya=1 − 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien komutator I2 dengan dirinya untuk data [I2,I2]=0 pada matriks atas F2 dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • mereduksi trace condition; • I menjadi tracezero dan central; • simplicity gagal; • relasi2e menjadi 0
- **Definisi & notasi:** sl2(k) adalah ruang matriks trace-nol dua kali dua dengan braket komutator; karakteristik medan membatasi argumen yang membagi dengan dua. Pada char2 contrast, koefisien komutator I2 dengan dirinya menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: sl2(F2), I=diag(1, 1).
- **Rumus & prosedur:** 1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data [I2,I2]=0 pada matriks atas F2; susun koefisien basis atau kendala ideal untuk memperoleh koefisien komutator I2 dengan dirinya. 2) Hitung koefisien komutator I2 dengan dirinya dari data [I2,I2]=0 pada matriks atas F2 dengan substitusi eksak 1 − 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Dalam sl2(F2), I=diag(1, 1) mempunyai trace 0 dan berkomutasi dengan semua matriks, sehingga pusat nonzero dan simplicity gagal. Pada masukan [I2,I2]=0 pada matriks atas F2, koefisien komutator I2 dengan dirinya dihitung 1 − 1 = 0. Latihan: I menjadi tracezero dan central dengan masukan [I2,I2]=0 pada matriks atas F2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Field F2 pada counterexample; theorem simplicity karakteristik nol tidak diterapkan di sini. Batas unit B30-13E: masukan [I2,I2]=0 pada matriks atas F2 hanya menguji koefisien komutator I2 dengan dirinya; pembagian dengan dua hanya sah pada karakteristik bukan dua.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A, B30-13B, B30-13C; Pemakai: B30-17E; Orientasi: Untuk melanjutkan ke Dossier koefisien struktur sl2, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Char2 contrast; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 1 − 1 = 0; substitusi [I2,I2]=0 pada matriks atas F2 memberi koefisien komutator I2 dengan dirinya tersebut. pembagian dengan dua hanya sah pada karakteristik bukan dua

</details>

<details>
<summary><strong>F. Dossier koefisien struktur sl2</strong></summary>

**Catatan:** Untuk Dossier koefisien struktur sl2, periksa hal ini: Periksa karakteristik sebelum membagi relasi dengan 2. Data [h,e]=2e dalam tabel bracket sl2(Q) memberi koefisien e pada ad_h(e)=2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien e pada ad_h(e) untuk data [h,e]=2e dalam tabel bracket sl2(Q) dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menulis matrices ad_e, ad_f, ad_h; • memeriksa commutator operator; • mencocokkan bracket asal
- **Definisi & notasi:** sl2(k) adalah ruang matriks trace-nol dua kali dua dengan braket komutator; karakteristik medan membatasi argumen yang membagi dengan dua. Pada dossier koefisien struktur sl2, koefisien e pada ad_h(e) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ad_e, ad_f, ad_h dalam basis(e, f, h).
- **Rumus & prosedur:** 1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data [h,e]=2e dalam tabel braket sl2(Q); susun koefisien basis atau kendala ideal untuk memperoleh koefisien e pada ad_h(e). 2) Hitung koefisien e pada ad_h(e) dari data [h,e]=2e dalam tabel braket sl2(Q) dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Dalam basis (e, f, h), ad_h=diag(2, −2, 0) dan kolom ad_e berturut-turut 0, h, −2e, sehingga [ad_e, ad_f]=ad_h dapat dihitung matriks. Pada masukan [h,e]=2e dalam tabel bracket sl2(Q), koefisien e pada ad_h(e) dihitung 2 × 1 = 2. Latihan: memeriksa commutator operator dengan masukan [h,e]=2e dalam tabel bracket sl2(Q); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Field Q serta basis berurutan e, f, h; perubahan urutan basis mengubah semua matriks secara serentak. Batas unit B30-13F: masukan [h,e]=2e dalam tabel bracket sl2(Q) hanya menguji koefisien e pada ad_h(e); pembagian dengan dua hanya sah pada karakteristik bukan dua.
- **Keterkaitan:** Alat: B30-02C, B30-05E, B30-07A, B30-13A, B30-13B, B30-13C; Pemakai: —; Orientasi: Untuk melanjutkan ke Representasi Lie dasar, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Dossier koefisien struktur sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada [h,e]=2e dalam tabel bracket sl2(Q); 2 × 1 = 2 memeriksa koefisien e pada ad_h(e). Batasnya: pembagian dengan dua hanya sah pada karakteristik bukan dua

</details>

</details>

<details>
<summary><strong>Bab 14: Representasi Lie dasar</strong></summary>

**Catatan:** Representasi Lie menjaga bracket, bukan multiplication associative generator. Definisi Bab: ρ:L→gl(V) linear denganρ[x, y]=ρxρy−ρyρx. Batas Bab: Ini berbeda dari group hom G→GL(V) Buku31.

<details>
<summary><strong>A. Aksi pada vector</strong></summary>

**Catatan:** Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Pada kasus ρ(h)=diag(1,−1), ρ(e)=E12 pada Q², koefisien E12 pada [ρh,ρe] bernilai 1 × 1 + 1 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien E12 pada [ρh,ρe] untuk data ρ(h)=diag(1,−1), ρ(e)=E12 pada Q² dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menulis x·v=ρ(x)v; • menurunkan [x, y]·v=x·(y·v)−y·(x·v); • memakai Jacobi L
- **Definisi & notasi:** Representasi Lie adalah homomorfisme dari Lie algebra ke aljabar operator linear; aksi vektor harus mengubah braket menjadi komutator operator. Pada aksi pada vector, koefisien E12 pada [ρh,ρe] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ρ:L→End(V), x·v=ρx(v).
- **Rumus & prosedur:** 1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai ρ(h)=diag(1,−1), ρ(e)=E12 pada Q²; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh koefisien E12 pada [ρh,ρe]. 2) Hitung koefisien E12 pada [ρh,ρe] dari data ρ(h)=diag(1,−1), ρ(e)=E12 pada Q² dengan substitusi eksak 1 × 1 + 1 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Representation tidak harus mengirim setiap x ke invertible matrix. Pada masukan ρ(h)=diag(1,−1), ρ(e)=E12 pada Q², koefisien E12 pada [ρh,ρe] dihitung 1 × 1 + 1 × 1 = 2. Latihan: menurunkan [x, y]·v=x·(y·v)−y·(x·v) dengan masukan ρ(h)=diag(1,−1), ρ(e)=E12 pada Q²; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-14A: masukan ρ(h)=diag(1,−1), ρ(e)=E12 pada Q² hanya menguji koefisien E12 pada [ρh,ρe]; representasi tidak mengharuskan setiap operator invertibel.
- **Keterkaitan:** Alat: B30-05A, B30-13A; Pemakai: B30-14B, B30-14C, B30-14D, B30-14E, B30-16A, B30-16B, B30-16C, B30-16D, B30-16E, B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: Untuk melanjutkan ke Representasi trivial, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari Aksi pada vector; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 × 1 + 1 × 1 = 2; data ρ(h)=diag(1,−1), ρ(e)=E12 pada Q² memberi koefisien E12 pada [ρh,ρe] tersebut. Karena itu, jangan abaikan bahwa representasi tidak mengharuskan setiap operator invertibel

</details>

<details>
<summary><strong>B. Representasi trivial</strong></summary>

**Catatan:** B30-14B — Representasi trivial: Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Data ρ(x)=0 pada ruang trivial Q² memberi jejak ρ(x)=0 × 2 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan jejak ρ(x) untuk data ρ(x)=0 pada ruang trivial Q² dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • mengirim semua x ke operator0; • memeriksa relasi; • mengenali setiap subspace invariant
- **Definisi & notasi:** Representasi Lie adalah homomorfisme dari Lie algebra ke aljabar operator linear; aksi vektor harus mengubah braket menjadi komutator operator. Pada representasi trivial, jejak ρ(x) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ρx=0 pada V.
- **Rumus & prosedur:** 1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai ρ(x)=0 pada ruang trivial Q²; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh jejak ρ(x). 2) Hitung jejak ρ(x) dari data ρ(x)=0 pada ruang trivial Q² dengan substitusi eksak 0 × 2 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Dimension V tidak perlu0. Natural sl2 action pada Q² memberi e(0, 1)=(1, 0), f(1, 0)=(0, 1). Tidak ada common invariant line karena e, f menghubungkan kedua basis. Trivial action Q² berbeda:semua lines invariant dan kernel seluruh L. Pada masukan ρ(x)=0 pada ruang trivial Q², jejak ρ(x) dihitung 0 × 2 = 0. Latihan: memeriksa relasi dengan masukan ρ(x)=0 pada ruang trivial Q²; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-14B: masukan ρ(x)=0 pada ruang trivial Q² hanya menguji jejak ρ(x); representasi tidak mengharuskan setiap operator invertibel.
- **Keterkaitan:** Alat: B30-05A, B30-07E, B30-13A, B30-14A; Pemakai: B30-14E; Orientasi: Untuk melanjutkan ke Representasi natural sl2, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari Representasi trivial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada ρ(x)=0 pada ruang trivial Q²; 0 × 2 = 0 memeriksa jejak ρ(x). representasi tidak mengharuskan setiap operator invertibel

</details>

<details>
<summary><strong>C. Representasi natural sl2</strong></summary>

**Catatan:** Untuk Representasi natural sl2, periksa hal ini: Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Data e=E12, e(0,1)=(1,0) pada representasi natural memberi koefisien pertama e(0,1)=1 × 1 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien pertama e(0,1) untuk data e=E12, e(0,1)=(1,0) pada representasi natural dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai inclusion matrices2×2; • menguji tiga relasi; • menghitung e, f pada standard basis
- **Definisi & notasi:** Representasi Lie adalah homomorfisme dari Lie algebra ke aljabar operator linear; aksi vektor harus mengubah braket menjadi komutator operator. Pada representasi natural sl2, koefisien pertama e(0,1) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ρ:sl2↪M2(k).
- **Rumus & prosedur:** 1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai e=E12, e(0,1)=(1,0) pada representasi natural; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh koefisien pertama e(0,1). 2) Hitung koefisien pertama e(0,1) dari data e=E12, e(0,1)=(1,0) pada representasi natural dengan substitusi eksak 1 × 1 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Natural2 dimensi faithful. Natural sl2 action pada Q² memberi e(0, 1)=(1, 0), f(1, 0)=(0, 1). Tidak ada common invariant line karena e, f menghubungkan kedua basis. Trivial action Q² berbeda:semua lines invariant dan kernel seluruh L. Pada masukan e=E12, e(0,1)=(1,0) pada representasi natural, koefisien pertama e(0,1) dihitung 1 × 1 = 1. Latihan: menguji tiga relasi dengan masukan e=E12, e(0,1)=(1,0) pada representasi natural; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-14C: masukan e=E12, e(0,1)=(1,0) pada representasi natural hanya menguji koefisien pertama e(0,1); representasi tidak mengharuskan setiap operator invertibel.
- **Keterkaitan:** Alat: B30-05A, B30-13A, B30-13D, B30-14A; Pemakai: B30-14E; Orientasi: Untuk melanjutkan ke One-dimensional Lie action, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari Representasi natural sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada e=E12, e(0,1)=(1,0) pada representasi natural; 1 × 1 = 1 memeriksa koefisien pertama e(0,1). Batasnya: representasi tidak mengharuskan setiap operator invertibel

</details>

<details>
<summary><strong>D. One-dimensional Lie action</strong></summary>

**Catatan:** Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Pada kasus ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif, ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 bernilai 0 ÷ 2 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 untuk data ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • commutator scalars nol; • action harus vanish pada [L, L]; • faktor melalui abelianization
- **Definisi & notasi:** Representasi Lie adalah homomorfisme dari Lie algebra ke aljabar operator linear; aksi vektor harus mengubah braket menjadi komutator operator. Pada one-dimensional lie action, ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ρ:L→gl1(k)=k.
- **Rumus & prosedur:** 1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena braket skalar komutatif; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh ρ(e) pada representasi satu dimensi sl2 setelah membagi 2. 2) Hitung ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 dari data ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena braket skalar komutatif dengan substitusi eksak 0 ÷ 2 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: sl2 hanya punya one-dimensional trivial representation. Natural sl2 action pada Q² memberi e(0, 1)=(1, 0), f(1, 0)=(0, 1). Tidak ada common invariant line karena e, f menghubungkan kedua basis. Trivial action Q² berbeda:semua lines invariant dan kernel seluruh L. Pada masukan ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif, ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 dihitung 0 ÷ 2 = 0. Latihan: action harus vanish pada [L, L] dengan masukan ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-14D: masukan ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif hanya menguji ρ(e) pada representasi satu dimensi sl2 setelah membagi 2; representasi tidak mengharuskan setiap operator invertibel.
- **Keterkaitan:** Alat: B30-05A, B30-09E, B30-13A, B30-14A; Pemakai: B30-14E; Orientasi: Untuk melanjutkan ke Intertwiner Lie, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari One-dimensional Lie action; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pembagi 2 tidak nol; dari data ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif, perhitungan 0 ÷ 2 = 0 menguji ρ(e) pada representasi satu dimensi sl2 setelah membagi 2. Karena itu, jangan abaikan bahwa representasi tidak mengharuskan setiap operator invertibel

</details>

<details>
<summary><strong>E. Intertwiner Lie</strong></summary>

**Catatan:** B30-14E — Intertwiner Lie: Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Data T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 memberi dimensi ruang peta linear yang menghormati aksi sl2 pada Q²=4 − 3 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi ruang peta linear yang menghormati aksi sl2 pada Q² untuk data T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mensyaratkan Tρx=σxT; • kernel/image invariant; • menyusun linear equations
- **Definisi & notasi:** Representasi Lie adalah homomorfisme dari Lie algebra ke aljabar operator linear; aksi vektor harus mengubah braket menjadi komutator operator. Pada intertwiner lie, dimensi ruang peta linear yang menghormati aksi sl2 pada Q² menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: T:V→W intertwiner Lie.
- **Rumus & prosedur:** 1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh dimensi ruang peta linear yang menghormati aksi sl2 pada Q². 2) Hitung dimensi ruang peta linear yang menghormati aksi sl2 pada Q² dari data T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 dengan substitusi eksak 4 − 3 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Scalar identity intertwines setiap representation dengan dirinya. Pada masukan T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3, dimensi ruang peta linear yang menghormati aksi sl2 pada Q² dihitung 4 − 3 = 1. Latihan: kernel/image invariant dengan masukan T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-14E: masukan T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 hanya menguji dimensi ruang peta linear yang menghormati aksi sl2 pada Q²; representasi tidak mengharuskan setiap operator invertibel.
- **Keterkaitan:** Alat: B30-05A, B30-13A, B30-14A, B30-14B, B30-14C, B30-14D; Pemakai: B30-15A, B30-15B, B30-15C, B30-15D, B30-15E; Orientasi: Untuk melanjutkan ke Subrepresentasi, quotient dan dual Lie, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari Intertwiner Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 4 − 3 = 1; substitusi T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 memberi dimensi ruang peta linear yang menghormati aksi sl2 pada Q² tersebut. representasi tidak mengharuskan setiap operator invertibel

</details>

</details>

<details>
<summary><strong>Bab 15: Subrepresentasi, quotient dan dual Lie</strong></summary>

**Catatan:** Invariance dan tanda minus memastikan dual menjaga bracket. Definisi Bab: W invariant bilaρ(L)W⊆W; ρ*(x)φ=−φ∘ρ(x). Batas Bab: Dual memakai minus, bukan group inverse per elemen x.

<details>
<summary><strong>A. Subrepresentation invariant</strong></summary>

**Catatan:** Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Pada kasus [f,e]=−h, W=Qe pada modul adjoint sl2, koefisien h yang keluar dari W bernilai −1 × 1 = -1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien h yang keluar dari W untuk data [f,e]=−h, W=Qe pada modul adjoint sl2 dan menjelaskan peran hipotesis yang membuat nilai -1 berlaku.
- **Poin bahasan:** • menguji generator L pada basis W; • memakai linearity untuk semua L; • membatasi aksi
- **Definisi & notasi:** Subrepresentasi adalah subruang invariant terhadap semua operator aksi; invariansi diperlukan agar aksi pada hasil bagi terdefinisi. Pada subrepresentation invariant, koefisien h yang keluar dari W menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: W invariant subspace V.
- **Rumus & prosedur:** 1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan [f,e]=−h, W=Qe pada modul adjoint sl2; periksa penutupan atau hasil bagi dengan basis, lalu hitung koefisien h yang keluar dari W. 2) Hitung koefisien h yang keluar dari W dari data [f,e]=−h, W=Qe pada modul adjoint sl2 dengan substitusi eksak −1 × 1 = -1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Qe di adjoint sl2 tidak invariant terhadap f. Pada masukan [f,e]=−h, W=Qe pada modul adjoint sl2, koefisien h yang keluar dari W dihitung −1 × 1 = -1. Latihan: memakai linearity untuk semua L dengan masukan [f,e]=−h, W=Qe pada modul adjoint sl2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-15A: masukan [f,e]=−h, W=Qe pada modul adjoint sl2 hanya menguji koefisien h yang keluar dari W; aksi koset memerlukan subruang invariant.
- **Keterkaitan:** Alat: B30-14E; Pemakai: B30-15B, B30-15C, B30-15D, B30-15E, B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: Untuk melanjutkan ke Quotient representation, bawa hipotesis aksi koset memerlukan subruang invariant dari Subrepresentation invariant; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [f,e]=−h, W=Qe pada modul adjoint sl2; −1 × 1 = -1 memeriksa koefisien h yang keluar dari W. Karena itu, jangan abaikan bahwa aksi koset memerlukan subruang invariant

</details>

<details>
<summary><strong>B. Quotient representation</strong></summary>

**Catatan:** B30-15B — Quotient representation: Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Data H/Qz dengan kelas x+Qz,y+Qz memberi dimensi representasi hasil bagi H/Qz=3 − 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi representasi hasil bagi H/Qz untuk data H/Qz dengan kelas x+Qz,y+Qz dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • mendefinisikan x·(v+W)=xv+W; • memakai invariance W; • menurunkan identity commutator
- **Definisi & notasi:** Subrepresentasi adalah subruang invariant terhadap semua operator aksi; invariansi diperlukan agar aksi pada hasil bagi terdefinisi. Pada quotient representation, dimensi representasi hasil bagi H/Qz menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: q:V→V/W.
- **Rumus & prosedur:** 1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan H/Qz dengan kelas x+Qz,y+Qz; periksa penutupan atau hasil bagi dengan basis, lalu hitung dimensi representasi hasil bagi H/Qz. 2) Hitung dimensi representasi hasil bagi H/Qz dari data H/Qz dengan kelas x+Qz,y+Qz dengan substitusi eksak 3 − 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Tanpa invariance formula quotient ambigu. Untuk Lie line Qx, ambilρx=[[0, 1], [0, 0]]. Span e1 invariant, namun invariant complement tidak ada karena eigenspace hanya ke1. Dual matrix−ρxᵀ=[[0, 0], [−1, 0]] memenuhi sign convention. Pada masukan H/Qz dengan kelas x+Qz,y+Qz, dimensi representasi hasil bagi H/Qz dihitung 3 − 1 = 2. Latihan: memakai invariance W dengan masukan H/Qz dengan kelas x+Qz,y+Qz; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-15B: masukan H/Qz dengan kelas x+Qz,y+Qz hanya menguji dimensi representasi hasil bagi H/Qz; aksi koset memerlukan subruang invariant.
- **Keterkaitan:** Alat: B30-14E, B30-15A; Pemakai: B30-15D, B30-15E; Orientasi: Untuk melanjutkan ke Direct sum Lie action, bawa hipotesis aksi koset memerlukan subruang invariant dari Quotient representation; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 3 − 1 = 2; substitusi H/Qz dengan kelas x+Qz,y+Qz memberi dimensi representasi hasil bagi H/Qz tersebut. aksi koset memerlukan subruang invariant

</details>

<details>
<summary><strong>C. Direct sum Lie action</strong></summary>

**Catatan:** Untuk Direct sum Lie action, periksa hal ini: Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Data Q trivial ⊕ Q² natural sl2 memberi dimensi representasi jumlah langsung=1 + 2 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi representasi jumlah langsung untuk data Q trivial ⊕ Q² natural sl2 dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • membuat block diagonal matrices; • bracket bekerja per block; • memeriksa invariant summands
- **Definisi & notasi:** Subrepresentasi adalah subruang invariant terhadap semua operator aksi; invariansi diperlukan agar aksi pada hasil bagi terdefinisi. Pada direct sum lie action, dimensi representasi jumlah langsung menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ρ⊕σ pada V⊕W.
- **Rumus & prosedur:** 1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan Q trivial ⊕ Q² natural sl2; periksa penutupan atau hasil bagi dengan basis, lalu hitung dimensi representasi jumlah langsung. 2) Hitung dimensi representasi jumlah langsung dari data Q trivial ⊕ Q² natural sl2 dengan substitusi eksak 1 + 2 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Trivial line⊕natural sl2 berdimensi3. Untuk Lie line Qx, ambilρx=[[0, 1], [0, 0]]. Span e1 invariant, namun invariant complement tidak ada karena eigenspace hanya ke1. Dual matrix−ρxᵀ=[[0, 0], [−1, 0]] memenuhi sign convention. Pada masukan Q trivial ⊕ Q² natural sl2, dimensi representasi jumlah langsung dihitung 1 + 2 = 3. Latihan: bracket bekerja per block dengan masukan Q trivial ⊕ Q² natural sl2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-15C: masukan Q trivial ⊕ Q² natural sl2 hanya menguji dimensi representasi jumlah langsung; aksi koset memerlukan subruang invariant.
- **Keterkaitan:** Alat: B30-14E, B30-15A; Pemakai: B30-15E; Orientasi: Untuk melanjutkan ke Tanda dual Lie, bawa hipotesis aksi koset memerlukan subruang invariant dari Direct sum Lie action; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Jumlahkan kontribusi pada 1 + 2 = 3; data Q trivial ⊕ Q² natural sl2 memberi dimensi representasi jumlah langsung tersebut. Batasnya: aksi koset memerlukan subruang invariant

</details>

<details>
<summary><strong>D. Tanda dual Lie</strong></summary>

**Catatan:** Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Pada kasus ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1), koefisien φ1 pada aksi dual hφ1 bernilai −1 × 1 = -1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien φ1 pada aksi dual hφ1 untuk data ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1) dan menjelaskan peran hipotesis yang membuat nilai -1 berlaku.
- **Poin bahasan:** • menghitung commutator dua negative transposes; • memperoleh −ρ([x, y])ᵀ; • membuktikan hom
- **Definisi & notasi:** Subrepresentasi adalah subruang invariant terhadap semua operator aksi; invariansi diperlukan agar aksi pada hasil bagi terdefinisi. Pada tanda dual lie, koefisien φ1 pada aksi dual hφ1 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ρ*(x)φ=−φ∘ρ(x).
- **Rumus & prosedur:** 1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1); periksa penutupan atau hasil bagi dengan basis, lalu hitung koefisien φ1 pada aksi dual hφ1. 2) Hitung koefisien φ1 pada aksi dual hφ1 dari data ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1) dengan substitusi eksak −1 × 1 = -1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Tanpa minus, transpose membalik commutator. Untuk Lie line Qx, ambilρx=[[0, 1], [0, 0]]. Span e1 invariant, namun invariant complement tidak ada karena eigenspace hanya ke1. Dual matrix−ρxᵀ=[[0, 0], [−1, 0]] memenuhi sign convention. Pada masukan ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1), koefisien φ1 pada aksi dual hφ1 dihitung −1 × 1 = -1. Latihan: memperoleh −ρ([x, y])ᵀ dengan masukan ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-15D: masukan ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1) hanya menguji koefisien φ1 pada aksi dual hφ1; aksi koset memerlukan subruang invariant.
- **Keterkaitan:** Alat: B30-14E, B30-15A, B30-15B; Pemakai: B30-16A, B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: Untuk melanjutkan ke Irreducible dan indecomposable, bawa hipotesis aksi koset memerlukan subruang invariant dari Tanda dual Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1); −1 × 1 = -1 memeriksa koefisien φ1 pada aksi dual hφ1. Karena itu, jangan abaikan bahwa aksi koset memerlukan subruang invariant

</details>

<details>
<summary><strong>E. Irreducible dan indecomposable</strong></summary>

**Catatan:** B30-15E — Irreducible dan indecomposable: Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Data ρ(x)=J2=[[0,1],[0,0]] pada L=Qx memberi dimensi subruang invariant span(e1)=peringkat([[1],[0]]) = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi subruang invariant span(e1) untuk data ρ(x)=J2=[[0,1],[0,0]] pada L=Qx dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mendefinisikan irreducible sebagai tiada proper nonzero invariant subspace; • mendefinisikan indecomposable sebagai tiada invariant direct-sum splitting; • memberi Jordan action satu-dimensional L yang indecomposable reducible
- **Definisi & notasi:** Subrepresentasi adalah subruang invariant terhadap semua operator aksi; invariansi diperlukan agar aksi pada hasil bagi terdefinisi. Pada irreducible dan indecomposable, dimensi subruang invariant span(e1) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L=kx, ρx=J2 satu Jordan block.
- **Rumus & prosedur:** 1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan ρ(x)=J2=[[0,1],[0,0]] pada L=Qx; periksa penutupan atau hasil bagi dengan basis, lalu hitung dimensi subruang invarian ruang yang direntang oleh e1. 2) Hitung dimensi subruang invarian ruang yang direntang oleh e1 dari data ρ(x)=J2=[[0,1],[0,0]] pada L=Qx dengan substitusi eksak peringkat([[1],[0]]) = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Satu operator Jordan2 memberi indecomposable tetapi reducible. Pada masukan ρ(x)=J2=[[0,1],[0,0]] pada L=Qx, dimensi subruang invariant span(e1) dihitung peringkat([[1],[0]]) = 1. Latihan: mendefinisikan indecomposable sebagai tiada invariant direct-sum splitting dengan masukan ρ(x)=J2=[[0,1],[0,0]] pada L=Qx; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-15E: masukan ρ(x)=J2=[[0,1],[0,0]] pada L=Qx hanya menguji dimensi subruang invariant span(e1); aksi koset memerlukan subruang invariant.
- **Keterkaitan:** Alat: B30-14E, B30-15A, B30-15B, B30-15C; Pemakai: B31-07E; Orientasi: Untuk melanjutkan ke Tensor dan Hom representasi Lie, bawa hipotesis aksi koset memerlukan subruang invariant dari Irreducible dan indecomposable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Dengan urutan basis yang disebut pada ρ(x)=J2=[[0,1],[0,0]] pada L=Qx, hitung peringkat([[1], [0]])=1; hasil itu menguji dimensi subruang invariant span(e1). aksi koset memerlukan subruang invariant

</details>

</details>

<details>
<summary><strong>Bab 16: Tensor dan Hom representasi Lie</strong></summary>

**Catatan:** Aksi tensor adalah sum, berbeda dari product pada grup. Definisi Bab: ρ_(V⊗W)(x)=ρV(x)⊗I+I⊗ρW(x); Hom action x·T=σxT−Tρx. Batas Bab: Tensor algebra Buku29 sebagai bekal, tidak dibangun ulang.

<details>
<summary><strong>A. Diagonal tensor Lie</strong></summary>

**Catatan:** Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Pada kasus T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1, eigenvalue tensor diagonal pada e1⊗e1 bernilai 1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan eigenvalue tensor diagonal pada e1⊗e1 untuk data T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menerapkan x pada v⊗w di dua slots; • memeriksa bilinear descent; • menulis operator sum
- **Definisi & notasi:** Aksi Lie diagonal pada tensor murni menjumlahkan aksi di setiap faktor; aturan ini berbeda dari perkalian aksi yang dipakai representasi grup. Pada diagonal tensor lie, eigenvalue tensor diagonal pada e1⊗e1 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Tx=ρVx⊗I+I⊗ρWx.
- **Rumus & prosedur:** 1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh eigenvalue tensor diagonal pada e1⊗e1. 2) Hitung eigenvalue tensor diagonal pada e1⊗e1 dari data T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1 dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Untuk h natural sl2, eigenvalues tensor adalah 2, 0, 0, −2. Pada masukan T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1, eigenvalue tensor diagonal pada e1⊗e1 dihitung 1 + 1 = 2. Latihan: memeriksa bilinear descent dengan masukan T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-16A: masukan T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1 hanya menguji eigenvalue tensor diagonal pada e1⊗e1; aksi tensor Lie adalah jumlah operator pada faktor.
- **Keterkaitan:** Alat: B30-14A, B30-15D; Pemakai: B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: Untuk melanjutkan ke Bracket tensor action, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Diagonal tensor Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1 memberi eigenvalue tensor diagonal pada e1⊗e1 tersebut. Karena itu, jangan abaikan bahwa aksi tensor Lie adalah jumlah operator pada faktor

</details>

<details>
<summary><strong>B. Bracket tensor action</strong></summary>

**Catatan:** B30-16B — Bracket tensor action: Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Data [T_h,T_e]=T_[h,e], [h,e]=2e memberi koefisien T_e pada bracket operator tensor=2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien T_e pada bracket operator tensor untuk data [T_h,T_e]=T_[h,e], [h,e]=2e dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • mengembangkan commutator sums; • cross terms commute; • mendapat aksi[x, y]
- **Definisi & notasi:** Aksi Lie diagonal pada tensor murni menjumlahkan aksi di setiap faktor; aturan ini berbeda dari perkalian aksi yang dipakai representasi grup. Pada bracket tensor action, koefisien T_e pada bracket operator tensor menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Tx pada tensor.
- **Rumus & prosedur:** 1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada [T_h,T_e]=T_[h,e], [h,e]=2e; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh koefisien T_e pada braket operator tensor. 2) Hitung koefisien T_e pada braket operator tensor dari data [T_h,T_e]=T_[h,e], [h,e]=2e dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Bukan ρx⊗σx yang linear dalam x. Pada natural sl2, h=diag(1, −1). Aksi h di Q²⊗Q² mempunyai weights2, 0, 0, −2, sebagai sum weights faktor. Formula product h⊗h justru weights1, −1, −1, 1 dan tidak linear dalam h. Pada masukan [T_h,T_e]=T_[h,e], [h,e]=2e, koefisien T_e pada bracket operator tensor dihitung 2 × 1 = 2. Latihan: cross terms commute dengan masukan [T_h,T_e]=T_[h,e], [h,e]=2e; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-16B: masukan [T_h,T_e]=T_[h,e], [h,e]=2e hanya menguji koefisien T_e pada bracket operator tensor; aksi tensor Lie adalah jumlah operator pada faktor.
- **Keterkaitan:** Alat: B30-14A, B30-15D, B30-16A; Pemakai: B30-16C, B30-16D, B30-16E; Orientasi: Untuk melanjutkan ke Hom sebagai dual tensor, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Bracket tensor action; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Kalikan koefisien yang dinyatakan pada [T_h,T_e]=T_[h,e], [h,e]=2e; 2 × 1 = 2 memeriksa koefisien T_e pada bracket operator tensor. aksi tensor Lie adalah jumlah operator pada faktor

</details>

<details>
<summary><strong>C. Hom sebagai dual tensor</strong></summary>

**Catatan:** Untuk Hom sebagai dual tensor, periksa hal ini: Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Data T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 memberi dimensi Hom_sl2(Q²,Q²) dari sistem komutator=4 − 3 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi Hom_sl2(Q²,Q²) dari sistem komutator untuk data T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai V*⊗W≅Hom; • menurunkan σxT−Tρx; • memeriksa invariant maps
- **Definisi & notasi:** Aksi Lie diagonal pada tensor murni menjumlahkan aksi di setiap faktor; aturan ini berbeda dari perkalian aksi yang dipakai representasi grup. Pada hom sebagai dual tensor, dimensi Hom_sl2(Q²,Q²) dari sistem komutator menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: x·A=σxA−Aρx pada Hom(V, W).
- **Rumus & prosedur:** 1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh dimensi Hom_sl2(Q²,Q²) dari sistem komutator. 2) Hitung dimensi Hom_sl2(Q²,Q²) dari sistem komutator dari data T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 dengan substitusi eksak 4 − 3 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Hom invariants tepat intertwiners Lie. Pada natural sl2, h=diag(1, −1). Aksi h di Q²⊗Q² mempunyai weights2, 0, 0, −2, sebagai sum weights faktor. Formula product h⊗h justru weights1, −1, −1, 1 dan tidak linear dalam h. Pada masukan T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3, dimensi Hom_sl2(Q²,Q²) dari sistem komutator dihitung 4 − 3 = 1. Latihan: menurunkan σxT−Tρx dengan masukan T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-16C: masukan T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 hanya menguji dimensi Hom_sl2(Q²,Q²) dari sistem komutator; aksi tensor Lie adalah jumlah operator pada faktor.
- **Keterkaitan:** Alat: B29-08B, B30-14A, B30-15D, B30-16A, B30-16B; Pemakai: B30-16E; Orientasi: Untuk melanjutkan ke Symmetric dan exterior invariant, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Hom sebagai dual tensor; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Pertahankan suku pengurang pada 4 − 3 = 1; substitusi T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 memberi dimensi Hom_sl2(Q²,Q²) dari sistem komutator tersebut. Batasnya: aksi tensor Lie adalah jumlah operator pada faktor

</details>

<details>
<summary><strong>D. Symmetric dan exterior invariant</strong></summary>

**Catatan:** Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Pada kasus Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2, aksi h pada e1∧e2 ketika tr(h)=0 bernilai 1 − 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan aksi h pada e1∧e2 ketika tr(h)=0 untuk data Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2 dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • aksi tensor menjaga commutation dan square ideal; • turun ke S^rV danΛ^rV; • menghitung degree
- **Definisi & notasi:** Aksi Lie diagonal pada tensor murni menjumlahkan aksi di setiap faktor; aturan ini berbeda dari perkalian aksi yang dipakai representasi grup. Pada symmetric dan exterior invariant, aksi h pada e1∧e2 ketika tr(h)=0 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Tr aksi induced pada quotient symmetric/exterior.
- **Rumus & prosedur:** 1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh aksi h pada e1∧e2 ketika tr(h)=0. 2) Hitung aksi h pada e1∧e2 ketika tr(h)=0 dari data Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2 dengan substitusi eksak 1 − 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Λ² natural sl2 trivial karena trace0. Pada natural sl2, h=diag(1, −1). Aksi h di Q²⊗Q² mempunyai weights2, 0, 0, −2, sebagai sum weights faktor. Formula product h⊗h justru weights1, −1, −1, 1 dan tidak linear dalam h. Pada masukan Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2, aksi h pada e1∧e2 ketika tr(h)=0 dihitung 1 − 1 = 0. Latihan: turun ke S^rV danΛ^rV dengan masukan Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-16D: masukan Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2 hanya menguji aksi h pada e1∧e2 ketika tr(h)=0; aksi tensor Lie adalah jumlah operator pada faktor.
- **Keterkaitan:** Alat: B29-13D, B30-14A, B30-15D, B30-16A, B30-16B; Pemakai: B30-17A; Orientasi: Untuk melanjutkan ke Perbedaan tensor group, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Symmetric dan exterior invariant; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 1 − 1 = 0; substitusi Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2 memberi aksi h pada e1∧e2 ketika tr(h)=0 tersebut. Karena itu, jangan abaikan bahwa aksi tensor Lie adalah jumlah operator pada faktor

</details>

<details>
<summary><strong>E. Perbedaan tensor group</strong></summary>

**Catatan:** B30-16E — Perbedaan tensor group: Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Data h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1 memberi eigenvalue jumlah aksi dua slot=1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan eigenvalue jumlah aksi dua slot untuk data h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • membandingkan ρ(g)⊗σ(g) dengan sum operator Lie; • menguji identity dan linearity; • menulis pemilik bab
- **Definisi & notasi:** Aksi Lie diagonal pada tensor murni menjumlahkan aksi di setiap faktor; aturan ini berbeda dari perkalian aksi yang dipakai representasi grup. Pada perbedaan tensor group, eigenvalue jumlah aksi dua slot menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Group tensor product vs Lie tensor sum.
- **Rumus & prosedur:** 1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh eigenvalue jumlah aksi dua slot. 2) Hitung eigenvalue jumlah aksi dua slot dari data h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1 dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Tidak menurunkan Lie group lewat differentiating di buku ini. Pada masukan h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1, eigenvalue jumlah aksi dua slot dihitung 1 + 1 = 2. Latihan: menguji identity dan linearity dengan masukan h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-16E: masukan h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1 hanya menguji eigenvalue jumlah aksi dua slot; aksi tensor Lie adalah jumlah operator pada faktor.
- **Keterkaitan:** Alat: B30-14A, B30-15D, B30-16A, B30-16B, B30-16C; Pemakai: —; Orientasi: Untuk melanjutkan ke Model polynomial sl2, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Perbedaan tensor group; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Jumlahkan kontribusi pada 1 + 1 = 2; data h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1 memberi eigenvalue jumlah aksi dua slot tersebut. aksi tensor Lie adalah jumlah operator pada faktor

</details>

</details>

<details>
<summary><strong>Bab 17: Model polynomial sl2</strong></summary>

**Catatan:** Formal partial derivative menghasilkan keluarga representasi irreducible yang dibuktikan langsung. Definisi Bab: k=C, m≥0, Pm homogeneous degree m pada x, y; e=x∂y, f=y∂x, h=x∂x−y∂y. Batas Bab: Formal derivative aljabar; tanpa integrasi ke Lie group atau classification semua irreps.

<details>
<summary><strong>A. Formal derivations polynomial</strong></summary>

**Catatan:** Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Pada kasus e=x∂y, f=y∂x pada x²y, koefisien xy² pada f(x²y) bernilai 2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien xy² pada f(x²y) untuk data e=x∂y, f=y∂x pada x²y dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • mendefinisikan ∂x(x^ay^b)=a x^(a−1)y^b; • membuktikan Leibniz pada monomials; • memperluas linear
- **Definisi & notasi:** Pada P_m, operator diferensial formal memberi aksi sl2 pada monomial; bobot dan koefisien raising-lowering ditentukan oleh pangkat. Pada formal derivations polynomial, koefisien xy² pada f(x²y) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ∂x(x^ay^b)=a x^(a−1)y^b.
- **Rumus & prosedur:** 1) Terapkan e=x∂y, f=y∂x, dan h pada monomial di e=x∂y, f=y∂x pada x²y; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk koefisien xy² pada f(x²y). 2) Hitung koefisien xy² pada f(x²y) dari data e=x∂y, f=y∂x pada x²y dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada monomial x²y, operator e=x∂y memberi x³ sedangkan f=y∂x memberi 2xy²; keduanya menjaga derajat total 3. Pada masukan e=x∂y, f=y∂x pada x²y, koefisien xy² pada f(x²y) dihitung 2 × 1 = 2. Latihan: membuktikan Leibniz pada monomials dengan masukan e=x∂y, f=y∂x pada x²y; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Koefisien kompleks dan eksponen bilangan bulat tidak negatif; tidak memakai limit analitik. Batas unit B30-17A: masukan e=x∂y, f=y∂x pada x²y hanya menguji koefisien xy² pada f(x²y); rumus bobot memakai basis monomial dan koefisien persis.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-16D; Pemakai: B30-17B, B30-17C, B30-17D; Orientasi: Untuk melanjutkan ke Basis weights, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Formal derivations polynomial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada e=x∂y, f=y∂x pada x²y; 2 × 1 = 2 memeriksa koefisien xy² pada f(x²y). Karena itu, jangan abaikan bahwa rumus bobot memakai basis monomial dan koefisien persis

</details>

<details>
<summary><strong>B. Basis weights</strong></summary>

**Catatan:** B30-17B — Basis weights: Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Data v2=x y² dalam P3, h(v_i)=(3−2i)v_i memberi bobot h pada v2=3 − 2 × 2 = -1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan bobot h pada v2 untuk data v2=x y² dalam P3, h(v_i)=(3−2i)v_i dan menjelaskan peran hipotesis yang membuat nilai -1 berlaku.
- **Poin bahasan:** • memakai vi=x^(m−i)y^i; • menghitung hvi=(m−2i)vi; • membedakan m+1 eigenvalues
- **Definisi & notasi:** Pada P_m, operator diferensial formal memberi aksi sl2 pada monomial; bobot dan koefisien raising-lowering ditentukan oleh pangkat. Pada basis weights, bobot h pada v2 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: vi=x^(m−i)y^i.
- **Rumus & prosedur:** 1) Terapkan e=x∂y, f=y∂x, dan h pada monomial di v2=x y² dalam P3, h(v_i)=(3−2i)v_i; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk bobot h pada v2. 2) Hitung bobot h pada v2 dari data v2=x y² dalam P3, h(v_i)=(3−2i)v_i dengan substitusi eksak 3 − 2 × 2 = -1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Dalam P3 dengan vi=x^(3−i)y^i, hvi=(3−2i)vi sehingga bobot berturut-turut 3, 1, −1, −3. Pada masukan v2=x y² dalam P3, h(v_i)=(3−2i)v_i, bobot h pada v2 dihitung 3 − 2 × 2 = -1. Latihan: menghitung hvi=(m−2i)vi dengan masukan v2=x y² dalam P3, h(v_i)=(3−2i)v_i; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Field C, m bilangan bulat tidak negatif; perbedaan bobot dapat gagal setelah reduksi karakteristik. Batas unit B30-17B: masukan v2=x y² dalam P3, h(v_i)=(3−2i)v_i hanya menguji bobot h pada v2; rumus bobot memakai basis monomial dan koefisien persis.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-17A; Pemakai: B30-17C, B30-17D, B30-17E; Orientasi: Untuk melanjutkan ke Raising dan lowering, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Basis weights; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 3 − 2 × 2 = -1; substitusi v2=x y² dalam P3, h(v_i)=(3−2i)v_i memberi bobot h pada v2 tersebut. rumus bobot memakai basis monomial dan koefisien persis

</details>

<details>
<summary><strong>C. Raising dan lowering</strong></summary>

**Catatan:** Untuk Raising dan lowering, periksa hal ini: Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Data e(v2)=2v1 dan f(v1)=2v2 pada P3 memberi koefisien v1 pada e(v2)=2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien v1 pada e(v2) untuk data e(v2)=2v1 dan f(v1)=2v2 pada P3 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • menghitung evi=i v_(i−1); • fvi=(m−i)v_(i+1); • memberi zero pada endpoints
- **Definisi & notasi:** Pada P_m, operator diferensial formal memberi aksi sl2 pada monomial; bobot dan koefisien raising-lowering ditentukan oleh pangkat. Pada raising dan lowering, koefisien v1 pada e(v2) menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: e=x∂y, f=y∂x.
- **Rumus & prosedur:** 1) Terapkan e=x∂y, f=y∂x, dan h pada monomial di e(v2)=2v1 dan f(v1)=2v2 pada P3; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk koefisien v1 pada e(v2). 2) Hitung koefisien v1 pada e(v2) dari data e(v2)=2v1 dan f(v1)=2v2 pada P3 dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada P3, e(v₂)=2v₁ dan f(v₁)=2v₂, sedangkan e(v₀)=0 serta f(v₃)=0 pada dua ujung rantai. Pada masukan e(v2)=2v1 dan f(v1)=2v2 pada P3, koefisien v1 pada e(v2) dihitung 2 × 1 = 2. Latihan: fvi=(m−i)v_(i+1) dengan masukan e(v2)=2v1 dan f(v1)=2v2 pada P3; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** m≥0 dan koefisien di C; iterasi antar bobot interior memakai koefisien nonzero. Batas unit B30-17C: masukan e(v2)=2v1 dan f(v1)=2v2 pada P3 hanya menguji koefisien v1 pada e(v2); rumus bobot memakai basis monomial dan koefisien persis.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-17A, B30-17B; Pemakai: B30-17D, B30-17E; Orientasi: Untuk melanjutkan ke Relasi operator polynomial, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Raising dan lowering; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Kalikan koefisien yang dinyatakan pada e(v2)=2v1 dan f(v1)=2v2 pada P3; 2 × 1 = 2 memeriksa koefisien v1 pada e(v2). Batasnya: rumus bobot memakai basis monomial dan koefisien persis

</details>

<details>
<summary><strong>D. Relasi operator polynomial</strong></summary>

**Catatan:** Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Pada kasus [H,E]=2E pada P1, koefisien E pada komutator operator bernilai 2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien E pada komutator operator untuk data [H,E]=2E pada P1 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • memasukkan tiga formulas pada vi; • memperoleh [h, e]=2e, [h, f]=−2f, [e, f]=h; • menutup Pm
- **Definisi & notasi:** Pada P_m, operator diferensial formal memberi aksi sl2 pada monomial; bobot dan koefisien raising-lowering ditentukan oleh pangkat. Pada relasi operator polynomial, koefisien E pada komutator operator menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: E, F, H matrices basis vi.
- **Rumus & prosedur:** 1) Terapkan e=x∂y, f=y∂x, dan h pada monomial di [H,E]=2E pada P1; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk koefisien E pada komutator operator. 2) Hitung koefisien E pada komutator operator dari data [H,E]=2E pada P1 dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada P1, matriks E=[[0, 1], [0, 0]], F=[[0, 0], [1, 0]], H=diag(1, −1) memenuhi EF−FE=H. Pada masukan [H,E]=2E pada P1, koefisien E pada komutator operator dihitung 2 × 1 = 2. Latihan: memperoleh [h, e]=2e, [h, f]=−2f, [e, f]=h dengan masukan [H,E]=2E pada P1; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** Ruang Pm kompleks berdimensi m+1; urutan basis vi tetap saat matriks dikalikan. Batas unit B30-17D: masukan [H,E]=2E pada P1 hanya menguji koefisien E pada komutator operator; rumus bobot memakai basis monomial dan koefisien persis.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-17A, B30-17B, B30-17C; Pemakai: B30-17E; Orientasi: Untuk melanjutkan ke Irreducibility Pm, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Relasi operator polynomial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [H,E]=2E pada P1; 2 × 1 = 2 memeriksa koefisien E pada komutator operator. Karena itu, jangan abaikan bahwa rumus bobot memakai basis monomial dan koefisien persis

</details>

<details>
<summary><strong>E. Irreducibility Pm</strong></summary>

**Catatan:** B30-17E — Irreducibility Pm: Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Data H(v0)=2v0 pada P2, p0=H(H+2I)/8 memberi nilai p0 pada v0=2 × (2 + 2 × 1) ÷ 8 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan nilai p0 pada v0 untuk data H(v0)=2v0 pada P2, p0=H(H+2I)/8 dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai polynomial projection h untuk mengambil weight dari invariant subspace; • iterasi e/f dengan coefficients nonzero; • mendapat seluruh basis
- **Definisi & notasi:** Pada P_m, operator diferensial formal memberi aksi sl2 pada monomial; bobot dan koefisien raising-lowering ditentukan oleh pangkat. Pada irreducibility pm, nilai p0 pada v0 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: W⊆Pm nonzero invariant.
- **Rumus & prosedur:** 1) Gunakan H(v0)=2v0 pada polinomial P2 untuk menerapkan p0=H(H+2I)/8; substitusikan nilai eigen berulang dan hitung koefisien v0 bagi nilai p0 pada v0. 2) Hitung nilai p0 pada v0 dari data H(v0)=2v0 pada P2, p0=H(H+2I)/8 dengan substitusi eksak 2 × (2 + 2 × 1) ÷ 8 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Untuk P2, polinomial proyeksi (H(H+2I))/8 mengambil komponen v₀ dari v₀+v₁+v₂, lalu Fv₀=2v₁ dan F²v₀=2v₂. Pada masukan H(v0)=2v0 pada P2, p0=H(H+2I)/8, nilai p0 pada v0 dihitung 2 × (2 + 2 × 1) ÷ 8 = 1. Latihan: iterasi e/f dengan coefficients nonzero dengan masukan H(v0)=2v0 pada P2, p0=H(H+2I)/8; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** m≥0 dan field C; argumen proyeksi memerlukan bobot berbeda serta koefisien interior yang tidak lenyap. Batas unit B30-17E: masukan H(v0)=2v0 pada P2, p0=H(H+2I)/8 hanya menguji nilai p0 pada v0; rumus bobot memakai basis monomial dan koefisien persis.
- **Keterkaitan:** Alat: B30-13A, B30-13E, B30-14A, B30-15A, B30-17B, B30-17C, B30-17D; Pemakai: B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Untuk melanjutkan ke Ekstensi sentral elementer, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Irreducibility Pm; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pembagi None tidak nol; dari data H(v0)=2v0 pada P2, p0=H(H+2I)/8, perhitungan 2 × (2 + 2 × 1) ÷ 8 = 1 menguji nilai p0 pada v0. rumus bobot memakai basis monomial dan koefisien persis

</details>

</details>

<details>
<summary><strong>Bab 18: Ekstensi sentral elementer</strong></summary>

**Catatan:** Cocycle condition diturunkan dari Jacobi, bukan diasumsikan teori kohomologi umum. Definisi Bab: ψ:L×L→k alternating; Lψ=L⊕kz, [(x, a), (y, b)]=([x, y], ψ(x, y)). Batas Bab: Tidak membangun H² atau classification ekstensi Lie.

<details>
<summary><strong>A. Condition Jacobi central</strong></summary>

**Catatan:** Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Pada kasus L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral, suku pusat Jacobi pada basis u,v,w bernilai 0 + 0 + 0 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan suku pusat Jacobi pada basis u,v,w untuk data L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • menghitung central component cyclic sum; • memperolehψ([x, y], z)+ψ([y, z], x)+ψ([z, x], y)=0; • memeriksa other component
- **Definisi & notasi:** Ekstensi sentral menambahkan kernel satu dimensi yang commute dengan seluruh aljabar; komponen ψ menentukan bracket campuran dan harus memenuhi Jacobi. Pada condition jacobi central, suku pusat Jacobi pada basis u,v,w menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Lψ=L⊕kz, ψ alternating.
- **Rumus & prosedur:** 1) Evaluasi ψ dan braket dasar pada L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan suku pusat Jacobi pada basis u,v,w. 2) Hitung suku pusat Jacobi pada basis u,v,w dari data L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral dengan substitusi eksak 0 + 0 + 0 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada L abelian setiap alternating ψ memenuhi condition. Pada masukan L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral, suku pusat Jacobi pada basis u,v,w dihitung 0 + 0 + 0 = 0. Latihan: memperolehψ([x, y], z)+ψ([y, z], x)+ψ([z, x], y)=0 dengan masukan L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-18A: masukan L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral hanya menguji suku pusat Jacobi pada basis u,v,w; identitas Jacobi pusat harus diperiksa pada ψ.
- **Keterkaitan:** Alat: B30-01C, B30-06A; Pemakai: B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: Untuk melanjutkan ke Center extension, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Condition Jacobi central; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 0 + 0 + 0 = 0; data L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral memberi suku pusat Jacobi pada basis u,v,w tersebut. Karena itu, jangan abaikan bahwa identitas Jacobi pusat harus diperiksa pada ψ

</details>

<details>
<summary><strong>B. Center extension</strong></summary>

**Catatan:** B30-18B — Center extension: Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Data p:H→Q², ker p=Qz sentral pada Heisenberg memberi dimensi garis inti sentral=3 − 2 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi garis inti sentral untuk data p:H→Q², ker p=Qz sentral pada Heisenberg dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • membuktikan appended z commute dengan semua; • projection ke L hom onto; • kernel central line
- **Definisi & notasi:** Ekstensi sentral menambahkan kernel satu dimensi yang commute dengan seluruh aljabar; komponen ψ menentukan bracket campuran dan harus memenuhi Jacobi. Pada center extension, dimensi garis inti sentral menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: p:Lψ→L, z=(0, 1).
- **Rumus & prosedur:** 1) Evaluasi ψ dan braket dasar pada p:H→Q², ker p=Qz sentral pada Heisenberg; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan dimensi garis inti sentral. 2) Hitung dimensi garis inti sentral dari data p:H→Q², ker p=Qz sentral pada Heisenberg dengan substitusi eksak 3 − 2 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Center total bisa lebih besar dari kernel. Pada masukan p:H→Q², ker p=Qz sentral pada Heisenberg, dimensi garis inti sentral dihitung 3 − 2 = 1. Latihan: projection ke L hom onto dengan masukan p:H→Q², ker p=Qz sentral pada Heisenberg; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-18B: masukan p:H→Q², ker p=Qz sentral pada Heisenberg hanya menguji dimensi garis inti sentral; identitas Jacobi pusat harus diperiksa pada ψ.
- **Keterkaitan:** Alat: B30-01C, B30-06A, B30-11D, B30-18A; Pemakai: B30-18C, B30-18D, B30-18E; Orientasi: Untuk melanjutkan ke Heisenberg dari extension, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Center extension; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Pertahankan suku pengurang pada 3 − 2 = 1; substitusi p:H→Q², ker p=Qz sentral pada Heisenberg memberi dimensi garis inti sentral tersebut. identitas Jacobi pusat harus diperiksa pada ψ

</details>

<details>
<summary><strong>C. Heisenberg dari extension</strong></summary>

**Catatan:** Untuk Heisenberg dari extension, periksa hal ini: Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Data ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc memberi nilai cocycle pada pasangan basis=1 × 1 − 0 × 0 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan nilai cocycle pada pasangan basis untuk data ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • memakai L=k² abelian, ψ((a, b), (c, d))=ad−bc; • memilih lifted basis; • mendapat [x, y]=z
- **Definisi & notasi:** Ekstensi sentral menambahkan kernel satu dimensi yang commute dengan seluruh aljabar; komponen ψ menentukan bracket campuran dan harus memenuhi Jacobi. Pada heisenberg dari extension, nilai cocycle pada pasangan basis menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: L=k² abelian, ψ((a, b), (c, d))=ad−bc.
- **Rumus & prosedur:** 1) Evaluasi ψ dan braket dasar pada ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan nilai cocycle pada pasangan basis. 2) Hitung nilai cocycle pada pasangan basis dari data ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc dengan substitusi eksak 1 × 1 − 0 × 0 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Cocycle nonzero menghasilkan nonabelian H. Pada abelian Q², ψ((a, b), (c, d))=ad−bc otomatis cocycle. Lifts x, y memberi [x, y]=z dan brackets dengan z nol, sehingga extension H. Karena quotient abelian dan ψ≠0, tidak ada Lie section. Pada masukan ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc, nilai cocycle pada pasangan basis dihitung 1 × 1 − 0 × 0 = 1. Latihan: memilih lifted basis dengan masukan ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-18C: masukan ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc hanya menguji nilai cocycle pada pasangan basis; identitas Jacobi pusat harus diperiksa pada ψ.
- **Keterkaitan:** Alat: B30-01C, B30-01D, B30-06A, B30-18A, B30-18B; Pemakai: B30-18E; Orientasi: Untuk melanjutkan ke Ganti splitting, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Heisenberg dari extension; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Pertahankan suku pengurang pada 1 × 1 − 0 × 0 = 1; substitusi ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc memberi nilai cocycle pada pasangan basis tersebut. Batasnya: identitas Jacobi pusat harus diperiksa pada ψ

</details>

<details>
<summary><strong>D. Ganti splitting</strong></summary>

**Catatan:** Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Pada kasus L=Q² abelian, T(x,a)=(x,a+λx), λ([x,y]) ketika bracket basis nol bernilai 0 × 1 = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan λ([x,y]) ketika bracket basis nol untuk data L=Q² abelian, T(x,a)=(x,a+λx) dan menjelaskan peran hipotesis yang membuat nilai 0 berlaku.
- **Poin bahasan:** • memakai linear λ:L→k dan T(x, a)=(x, a+λx); • membandingkan brackets; • memperolehψ′−ψ=λ([x, y]) untuk T:Lψ→Lψ′
- **Definisi & notasi:** Ekstensi sentral menambahkan kernel satu dimensi yang commute dengan seluruh aljabar; komponen ψ menentukan bracket campuran dan harus memenuhi Jacobi. Pada ganti splitting, λ([x,y]) ketika bracket basis nol menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: T(x, a)=(x, a+λx).
- **Rumus & prosedur:** 1) Evaluasi ψ dan braket dasar pada L=Q² abelian, T(x,a)=(x,a+λx); hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan λ([x,y]) ketika braket basis nol. 2) Hitung λ([x,y]) ketika braket basis nol dari data L=Q² abelian, T(x,a)=(x,a+λx) dengan substitusi eksak 0 × 1 = 0; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Pada abelian base perubahan splitting tidak menghapus ψ nonzero. Pada masukan L=Q² abelian, T(x,a)=(x,a+λx), λ([x,y]) ketika bracket basis nol dihitung 0 × 1 = 0. Latihan: membandingkan brackets dengan masukan L=Q² abelian, T(x,a)=(x,a+λx); nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-18D: masukan L=Q² abelian, T(x,a)=(x,a+λx) hanya menguji λ([x,y]) ketika bracket basis nol; identitas Jacobi pusat harus diperiksa pada ψ.
- **Keterkaitan:** Alat: B30-01C, B30-06A, B30-18A, B30-18B; Pemakai: B30-18E; Orientasi: Untuk melanjutkan ke Split extension trivial, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Ganti splitting; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada L=Q² abelian, T(x,a)=(x,a+λx); 0 × 1 = 0 memeriksa λ([x,y]) ketika bracket basis nol. Karena itu, jangan abaikan bahwa identitas Jacobi pusat harus diperiksa pada ψ

</details>

<details>
<summary><strong>E. Split extension trivial</strong></summary>

**Catatan:** B30-18E — Split extension trivial: Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Data ψ=0, L=Q² dan pusat tambahan Qz memberi dimensi ekstensi langsung L⊕Qz=2 + 1 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi ekstensi langsung L⊕Qz untuk data ψ=0, L=Q² dan pusat tambahan Qz dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • memilih ψ=0; • menunjukkan direct sum Lie; • membedakan existence linear section dan Lie section
- **Definisi & notasi:** Ekstensi sentral menambahkan kernel satu dimensi yang commute dengan seluruh aljabar; komponen ψ menentukan bracket campuran dan harus memenuhi Jacobi. Pada split extension trivial, dimensi ekstensi langsung L⊕Qz menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: ψ=0 dan section s(x)=(x, 0).
- **Rumus & prosedur:** 1) Evaluasi ψ dan braket dasar pada ψ=0, L=Q² dan pusat tambahan Qz; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan dimensi ekstensi langsung L⊕Qz. 2) Hitung dimensi ekstensi langsung L⊕Qz dari data ψ=0, L=Q² dan pusat tambahan Qz dengan substitusi eksak 2 + 1 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Setiap vector-space sequence split, tetapi Heisenberg tidak split sebagai Lie extension abelian base. Pada masukan ψ=0, L=Q² dan pusat tambahan Qz, dimensi ekstensi langsung L⊕Qz dihitung 2 + 1 = 3. Latihan: menunjukkan direct sum Lie dengan masukan ψ=0, L=Q² dan pusat tambahan Qz; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-18E: masukan ψ=0, L=Q² dan pusat tambahan Qz hanya menguji dimensi ekstensi langsung L⊕Qz; identitas Jacobi pusat harus diperiksa pada ψ.
- **Keterkaitan:** Alat: B30-01C, B30-06A, B30-18A, B30-18B, B30-18C, B30-18D; Pemakai: —; Orientasi: Untuk melanjutkan ke Dossier Lie dan pemilik hasil, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Split extension trivial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Jumlahkan kontribusi pada 2 + 1 = 3; data ψ=0, L=Q² dan pusat tambahan Qz memberi dimensi ekstensi langsung L⊕Qz tersebut. identitas Jacobi pusat harus diperiksa pada ψ

</details>

</details>

<details>
<summary><strong>Bab 19: Dossier Lie dan pemilik hasil</strong></summary>

**Catatan:** Sertifikat harus mencakup bracket, Jacobi, map dan batas field. Definisi Bab: k=Q atau C untuk dossier; structure constants, ideals dan representations dinyatakan eksplisit. Batas Bab: Tanpa Engel theorem, Lie theorem, PBW, Killing classification atau Lie manifold.

<details>
<summary><strong>A. Dossier tiga dimensi</strong></summary>

**Catatan:** Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Pada kasus H dengan [x,y]=z sentral dan basis x,y,z, dimensi Z(H)=Qz bernilai peringkat([[1]]) = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi Z(H)=Qz untuk data H dengan [x,y]=z sentral dan basis x,y,z dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • mulai tabel Heisenberg; • validasi axioms; • hitung center dan quotient
- **Definisi & notasi:** Dossier Lie adalah sertifikat terbatas yang merangkum bracket, peta, dan hipotesis satu contoh; sertifikat tidak memperluas klaim ke semua medan. Pada dossier tiga dimensi, dimensi Z(H)=Qz menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: H basis x, y, z.
- **Rumus & prosedur:** 1) Baca hanya data tersurat pada H dengan [x,y]=z sentral dan basis x,y,z, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai dimensi Z(H)=Qz. 2) Hitung dimensi Z(H)=Qz dari data H dengan [x,y]=z sentral dan basis x,y,z dengan substitusi eksak peringkat([[1]]) = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Beri certificate class2 dan abelianization dimension 2. Untuk H, derived dimensions3, 1, 0 dan lower central dimensions3, 1, 0 cocok, sedangkan Borel2 memberi 2, 1, 0 versus2, 1, 1, … . Dossier perlu kedua series agar solvability tidak disalahartikan sebagai nilpotency. Pada masukan H dengan [x,y]=z sentral dan basis x,y,z, dimensi Z(H)=Qz dihitung peringkat([[1]]) = 1. Latihan: validasi axioms dengan masukan H dengan [x,y]=z sentral dan basis x,y,z; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-19A: masukan H dengan [x,y]=z sentral dan basis x,y,z hanya menguji dimensi Z(H)=Qz; contoh dossier bukan klasifikasi seluruh Lie algebra.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-11C, B30-17E; Pemakai: B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Untuk melanjutkan ke Dossier dua seri, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Dossier tiga dimensi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Dengan urutan basis yang disebut pada H dengan [x,y]=z sentral dan basis x,y,z, hitung peringkat([[1]])=1; hasil itu menguji dimensi Z(H)=Qz. Karena itu, jangan abaikan bahwa contoh dossier bukan klasifikasi seluruh Lie algebra

</details>

<details>
<summary><strong>B. Dossier dua seri</strong></summary>

**Catatan:** B30-19B — Dossier dua seri: Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Data Borel2: L′=Qe dan L″=0 memberi panjang seri turunan Borel2=1 + 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan panjang seri turunan Borel2 untuk data Borel2: L′=Qe dan L″=0 dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • bandingkan Borel2 dan H; • hitung derived dan lower central; • jelaskan solvable versus nilpotent
- **Definisi & notasi:** Dossier Lie adalah sertifikat terbatas yang merangkum bracket, peta, dan hipotesis satu contoh; sertifikat tidak memperluas klaim ke semua medan. Pada dossier dua seri, panjang seri turunan Borel2 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Borel2 dan H.
- **Rumus & prosedur:** 1) Baca hanya data tersurat pada Borel2: L′=Qe dan L″=0, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai panjang seri turunan Borel2. 2) Hitung panjang seri turunan Borel2 dari data Borel2: L′=Qe dan L″=0 dengan substitusi eksak 1 + 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Borel2 solvable nonnilpotent, H nilpotent. Untuk H, derived dimensions3, 1, 0 dan lower central dimensions3, 1, 0 cocok, sedangkan Borel2 memberi 2, 1, 0 versus2, 1, 1, … . Dossier perlu kedua series agar solvability tidak disalahartikan sebagai nilpotency. Pada masukan Borel2: L′=Qe dan L″=0, panjang seri turunan Borel2 dihitung 1 + 1 = 2. Latihan: hitung derived dan lower central dengan masukan Borel2: L′=Qe dan L″=0; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-19B: masukan Borel2: L′=Qe dan L″=0 hanya menguji panjang seri turunan Borel2; contoh dossier bukan klasifikasi seluruh Lie algebra.
- **Keterkaitan:** Alat: B30-06C, B30-10C, B30-11B, B30-17E, B30-19A; Pemakai: B30-19E; Orientasi: Untuk melanjutkan ke Dossier representasi polynomial, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Dossier dua seri; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Jumlahkan kontribusi pada 1 + 1 = 2; data Borel2: L′=Qe dan L″=0 memberi panjang seri turunan Borel2 tersebut. contoh dossier bukan klasifikasi seluruh Lie algebra

</details>

<details>
<summary><strong>C. Dossier representasi polynomial</strong></summary>

**Catatan:** Untuk Dossier representasi polynomial, periksa hal ini: Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Data P2=span(x²,xy,y²) untuk aksi sl2 memberi dimensi modul polinomial P2=1 + 1 + 1 = 3.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan dimensi modul polinomial P2 untuk data P2=span(x²,xy,y²) untuk aksi sl2 dan menjelaskan peran hipotesis yang membuat nilai 3 berlaku.
- **Poin bahasan:** • tulis matrices e, f, h untuk m=2; • cek relasi dan invariant weight argument; • tentukan dimensi
- **Definisi & notasi:** Dossier Lie adalah sertifikat terbatas yang merangkum bracket, peta, dan hipotesis satu contoh; sertifikat tidak memperluas klaim ke semua medan. Pada dossier representasi polynomial, dimensi modul polinomial P2 menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Pm untuk m=2.
- **Rumus & prosedur:** 1) Baca hanya data tersurat pada P2=ruang yang direntang oleh x²,xy,y² untuk aksi sl2, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai dimensi modul polinomial P2. 2) Hitung dimensi modul polinomial P2 dari data P2=ruang yang direntang oleh x²,xy,y² untuk aksi sl2 dengan substitusi eksak 1 + 1 + 1 = 3; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Ini irreducible3 dimensi atas C, bukan claim semua field. Pada masukan P2=span(x²,xy,y²) untuk aksi sl2, dimensi modul polinomial P2 dihitung 1 + 1 + 1 = 3. Latihan: cek relasi dan invariant weight argument dengan masukan P2=span(x²,xy,y²) untuk aksi sl2; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-19C: masukan P2=span(x²,xy,y²) untuk aksi sl2 hanya menguji dimensi modul polinomial P2; contoh dossier bukan klasifikasi seluruh Lie algebra.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E, B30-19A; Pemakai: B30-19E; Orientasi: Untuk melanjutkan ke Dossier outer derivation, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Dossier representasi polynomial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Uji ulang kasus ini—Jumlahkan kontribusi pada 1 + 1 + 1 = 3; data P2=span(x²,xy,y²) untuk aksi sl2 memberi dimensi modul polinomial P2 tersebut. Batasnya: contoh dossier bukan klasifikasi seluruh Lie algebra

</details>

<details>
<summary><strong>D. Dossier outer derivation</strong></summary>

**Catatan:** Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Pada kasus D=diag(1,1,2), [x,y]=z pada H, koefisien z pada D[x,y] bernilai 2 × 1 = 2.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan koefisien z pada D[x,y] untuk data D=diag(1,1,2), [x,y]=z pada H dan menjelaskan peran hipotesis yang membuat nilai 2 berlaku.
- **Poin bahasan:** • bangun D diag(1, 1, 2) pada H; • cek Leibniz; • bandingkan image inner di center
- **Definisi & notasi:** Dossier Lie adalah sertifikat terbatas yang merangkum bracket, peta, dan hipotesis satu contoh; sertifikat tidak memperluas klaim ke semua medan. Pada dossier outer derivation, koefisien z pada D[x,y] menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: D=diag(1, 1, 2) pada H.
- **Rumus & prosedur:** 1) Baca hanya data tersurat pada D=diag(1,1,2), [x,y]=z pada H, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai koefisien z pada D[x,y]. 2) Hitung koefisien z pada D[x,y] dari data D=diag(1,1,2), [x,y]=z pada H dengan substitusi eksak 2 × 1 = 2; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: D tidak inner karena Dx=x bukan central. Pada masukan D=diag(1,1,2), [x,y]=z pada H, koefisien z pada D[x,y] dihitung 2 × 1 = 2. Latihan: cek Leibniz dengan masukan D=diag(1,1,2), [x,y]=z pada H; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-19D: masukan D=diag(1,1,2), [x,y]=z pada H hanya menguji koefisien z pada D[x,y]; contoh dossier bukan klasifikasi seluruh Lie algebra.
- **Keterkaitan:** Alat: B30-06C, B30-08E, B30-11B, B30-11E, B30-17E, B30-19A; Pemakai: B30-19E; Orientasi: Untuk melanjutkan ke Peta pemilik Lie, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Dossier outer derivation; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada D=diag(1,1,2), [x,y]=z pada H; 2 × 1 = 2 memeriksa koefisien z pada D[x,y]. Karena itu, jangan abaikan bahwa contoh dossier bukan klasifikasi seluruh Lie algebra

</details>

<details>
<summary><strong>E. Peta pemilik Lie</strong></summary>

**Catatan:** B30-19E — Peta pemilik Lie: Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Data ρ(t)=diag(1,0) pada Q² untuk Lie line abelian memberi jejak ρ(t) sebagai uji aksi linear=1 + 0 = 1.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan jejak ρ(t) sebagai uji aksi linear untuk data ρ(t)=diag(1,0) pada Q² untuk Lie line abelian dan menjelaskan peran hipotesis yang membuat nilai 1 berlaku.
- **Poin bahasan:** • gunakan linear algebra Buku09 dan tensor29; • bedakan module23 dan group representation31; • batasi differential language
- **Definisi & notasi:** Dossier Lie adalah sertifikat terbatas yang merangkum bracket, peta, dan hipotesis satu contoh; sertifikat tidak memperluas klaim ke semua medan. Pada peta pemilik lie, jejak ρ(t) sebagai uji aksi linear menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: Aksi Lie linear versus aksi grup.
- **Rumus & prosedur:** 1) Baca hanya data tersurat pada ρ(t)=diag(1,0) pada Q² untuk Lie line abelian, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai jejak ρ(t) sebagai uji aksi linear. 2) Hitung jejak ρ(t) sebagai uji aksi linear dari data ρ(t)=diag(1,0) pada Q² untuk Lie line abelian dengan substitusi eksak 1 + 0 = 1; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur.
- **Contoh & latihan:** Contoh: Representasi Lie milik30, grup finite milik31, manifold milik Geometri. Pada masukan ρ(t)=diag(1,0) pada Q² untuk Lie line abelian, jejak ρ(t) sebagai uji aksi linear dihitung 1 + 0 = 1. Latihan: bedakan module23 dan group representation31 dengan masukan ρ(t)=diag(1,0) pada Q² untuk Lie line abelian; nyatakan apakah hipotesis yang sama masih berlaku.
- **Batas & asumsi:** k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. Batas unit B30-19E: masukan ρ(t)=diag(1,0) pada Q² untuk Lie line abelian hanya menguji jejak ρ(t) sebagai uji aksi linear; contoh dossier bukan klasifikasi seluruh Lie algebra.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E, B30-19A, B30-19B, B30-19C, B30-19D; Pemakai: —; Orientasi: Untuk melanjutkan ke penerapan Lie pada representasi grup hingga, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Peta pemilik Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Verifikasi: Jumlahkan kontribusi pada 1 + 0 = 1; data ρ(t)=diag(1,0) pada Q² untuk Lie line abelian memberi jejak ρ(t) sebagai uji aksi linear tersebut. contoh dossier bukan klasifikasi seluruh Lie algebra

</details>

</details>
