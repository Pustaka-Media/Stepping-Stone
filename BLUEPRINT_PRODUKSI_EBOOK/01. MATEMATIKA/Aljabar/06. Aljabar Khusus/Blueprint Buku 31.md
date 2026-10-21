# Teori Representasi: Representasi Grup Terhingga, Karakter, dan Dekomposisi

## Daftar Bab Buku 31

<details>
<summary><strong>Bab 1: Representasi grup sebagai aksi linear</strong></summary>

**Catatan:** Batas: representasi grup terhingga — karakter, dekomposisi, dan teorema dasarnya. Representasi aljabar Lie di Buku 30; teori modul pendukung di Buku 23. Field dan dimensi harus disebut sebelum berbicara dekomposisi. Definisi Bab: G finite, V finite-dimensional, ρ:G→GL(V) hom; ordinary theory berikut atas C kecuali disebut lain. Batas Bab: Teori grup Buku12–16 dan modul Buku23 hanya prasyarat.

<details>
<summary><strong>A. Homomorfisme aksi</strong></summary>

**Catatan:** Catatan unit Homomorfisme aksi: contoh Generator C3 harus memenuhi A³=I memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa ρ(gh)=ρgρh dan ρ1=I; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menguji ρ1=I dan ρ(gh)=ρgρh pada pembangkit/relasi presentasi dan memeriksa alasannya pada “Homomorfisme aksi”.
- **Poin bahasan:** • memeriksa ρ(gh)=ρgρh dan ρ1=I; • menurunkan invers; • membedakan aksi kanan
- **Definisi & notasi:** Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi dibahas atas medan C. Pertanyaan yang dijawab pada unit Homomorfisme aksi: memeriksa ρ(gh)=ρgρh dan ρ1=I. Notasi lokal: ρ:G→GL(V).
- **Rumus & prosedur:** 1) Uji ρ1=I dan ρ(gh)=ρgρh pada pembangkit/relasi presentasi. Terapkan pada contoh kerja: Generator C3 harus memenuhi A³=I; uji relasi ρ(gh)=ρgρh dan catat asumsi yang dipakai. 2) Substitusi h=g⁻¹ memberi ρ(g⁻¹)=ρg⁻¹,jadi aksi setiap elemen invertible. Cocokkan jawaban dengan fokus unit: menurunkan invers; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρgρh.
- **Contoh & latihan:** Contoh: Generator C3 harus memenuhi A³=I. Representasi tanda S3 memberi ρ((12))=−1, ρ((123))=1. Kernel A3, maka bukan setia. Representasi permutasi C³ justru setia karena permutation yang fixes setiap basis harus identity. Penyelesaian: Uji ρ1=I dan ρ(gh)=ρgρh pada pembangkit/relasi presentasi. Pemeriksaan: Substitusi h=g⁻¹ memberi ρ(g⁻¹)=ρg⁻¹,jadi aksi setiap elemen invertible. Latihan: membedakan aksi kanan. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Homomorfisme aksi: contoh Generator C3 harus memenuhi A³=I menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-01B, B31-01C, B31-01D, B31-01E; Orientasi: Pada B31-01B (Matrix dan basis), pembaca perlu mengganti basis dengan P; bekal dari B31-01A ialah memeriksa ρ(gh)=ρgρh dan ρ1=I. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-01A→B31-01B dipertahankan: target meminta mengganti basis dengan P, dan bekal memeriksa ρ(gh)=ρgρh dan ρ1=I dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-01: B31-01A (Homomorfisme aksi) menetapkan bekal Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Matrix dan basis</strong></summary>

**Catatan:** Catatan unit Matrix dan basis: contoh Conjugating semua matrices dengan P yang sama wajib memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengganti basis dengan P; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengganti basis dengan P dan memperoleh P⁻¹ρgP pada unit Matrix dan basis. Bukti capaian berupa memahami representasi sama dalam coordinates berbeda disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengganti basis dengan P; • memperoleh P⁻¹ρgP; • memahami representasi sama dalam coordinates berbeda
- **Definisi & notasi:** Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi dibahas atas medan C. Pertanyaan yang dijawab pada unit Matrix dan basis: mengganti basis dengan P. Notasi lokal: P basis-change invertible.
- **Rumus & prosedur:** 1) Coordinates baru vnew=P⁻¹vold. Terapkan pada contoh kerja: Conjugating semua matrices dengan P yang sama wajib; uji relasi vnew=P⁻¹vold dan catat asumsi yang dipakai. 2) Image baru P⁻¹ρgPvnew menunjukkan conjugation satu P yang sama bagi seluruh g. Cocokkan jawaban dengan fokus unit: memperoleh P⁻¹ρgP; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi vnew=P⁻¹vold.
- **Contoh & latihan:** Contoh: Conjugating semua matrices dengan P yang sama wajib. Penyelesaian: Coordinates baru vnew=P⁻¹vold. Pemeriksaan: Image baru P⁻¹ρgPvnew menunjukkan conjugation satu P yang sama bagi seluruh g. Latihan: memahami representasi sama dalam coordinates berbeda. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Matrix dan basis: contoh Conjugating semua matrices dengan P yang sama wajib menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-01A; Pemakai: B31-01D; Orientasi: Pada B31-01D (Permutation representation), pembaca perlu memetakan basis ex ke e_(gx); bekal dari B31-01B ialah mengganti basis dengan P. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-01B→B31-01D dipertahankan: target meminta memetakan basis ex ke e_(gx), dan bekal mengganti basis dengan P dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-01: B31-01B (Matrix dan basis) menetapkan bekal Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Trivial dan faithful</strong></summary>

**Catatan:** Catatan unit Trivial dan faithful: contoh Sign S3 mempunyai kernel A3 sehingga tidak setia memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan semua matrices identity dan kernel1; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat membedakan semua matrices identity dan kernel1 dan menentukan kernel representation pada unit Trivial dan faithful. Bukti capaian berupa memberi contoh disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • membedakan semua matrices identity dan kernel1; • menentukan kernel representation; • memberi contoh
- **Definisi & notasi:** Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi dibahas atas medan C. Pertanyaan yang dijawab pada unit Trivial dan faithful: membedakan semua matrices identity dan kernel1. Notasi lokal: kerρ={g:ρg=I}.
- **Rumus & prosedur:** 1) Cari seluruh g yang bertindak identity. Terapkan pada contoh kerja: Sign S3 mempunyai kernel A3 sehingga tidak setia; uji relasi kerρ={g:ρg=I} dan catat asumsi yang dipakai. 2) Pada sign S3,kernel adalah permutations genap A3; karena bukan{1},representation tidak setia. Cocokkan jawaban dengan fokus unit: menentukan kernel representation; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi kerρ={g:ρg=I}.
- **Contoh & latihan:** Contoh: Sign S3 mempunyai kernel A3 sehingga tidak setia. Penyelesaian: Cari seluruh g yang bertindak identity. Pemeriksaan: Pada sign S3,kernel adalah permutations genap A3; karena bukan{1},representation tidak setia. Latihan: memberi contoh. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Trivial dan faithful: contoh Sign S3 mempunyai kernel A3 sehingga tidak setia menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-01A; Pemakai: B31-01E; Orientasi: Pada B31-01E (Aksi bukan Lie representation), pembaca perlu membandingkan operasi grup dan Lie bracket; bekal dari B31-01C ialah membedakan semua matrices identity dan kernel1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-01C→B31-01E dipertahankan: target meminta membandingkan operasi grup dan Lie bracket, dan bekal membedakan semua matrices identity dan kernel1 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-01: B31-01C (Trivial dan faithful) menetapkan bekal Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Permutation representation</strong></summary>

**Catatan:** Catatan unit Permutation representation: contoh S3 pada C³ permutes tiga coordinate vectors memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memetakan basis ex ke e_(gx); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memetakan basis ex ke e_(gx) dan memeriksa multiplication pada unit Permutation representation. Bukti capaian berupa menghitung dimension ukuran set disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memetakan basis ex ke e_(gx); • memeriksa multiplication; • menghitung dimension ukuran set
- **Definisi & notasi:** Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi dibahas atas medan C. Pertanyaan yang dijawab pada unit Permutation representation: memetakan basis ex ke e_(gx). Notasi lokal: ex basis indexed grup berhingga G-set X.
- **Rumus & prosedur:** 1) Tetapkanρg ex=e_gx. Terapkan pada contoh kerja: S3 pada C³ permutes tiga coordinate vectors; uji relasi ex=e_gx dan catat asumsi yang dipakai. 2) ρgρh ex=e_(gh)x membuktikan hukum grup pada basis,sehingga pada seluruh span. Cocokkan jawaban dengan fokus unit: memeriksa multiplication; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ex=e_gx.
- **Contoh & latihan:** Contoh: S3 pada C³ permutes tiga coordinate vectors. Penyelesaian: Tetapkanρg ex=e_gx. Pemeriksaan: ρgρh ex=e_(gh)x membuktikan hukum grup pada basis,sehingga pada seluruh span. Latihan: menghitung dimension ukuran set. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Permutation representation: contoh S3 pada C³ permutes tiga coordinate vectors menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-01A, B31-01B; Pemakai: B31-01E; Orientasi: Pada B31-01E (Aksi bukan Lie representation), pembaca perlu membandingkan operasi grup dan Lie bracket; bekal dari B31-01D ialah memetakan basis ex ke e_(gx). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-01D→B31-01E dipertahankan: target meminta membandingkan operasi grup dan Lie bracket, dan bekal memetakan basis ex ke e_(gx) dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-01: B31-01D (Permutation representation) menetapkan bekal Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Aksi bukan Lie representation</strong></summary>

**Catatan:** Catatan unit Aksi bukan Lie representation: contoh Operator nol bukan image identitas grup pada V nonzero memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan operasi grup dan Lie bracket; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menguji map pada identitas grup dan vektor nol Aljabar Lie dan memeriksa alasannya pada “Aksi bukan Representasi Lie”.
- **Poin bahasan:** • membandingkan operasi grup dan Lie bracket; • identitas grup harus invertible image; • memisahkan dua pemilik teori
- **Definisi & notasi:** Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi dibahas atas medan C. Pertanyaan yang dijawab pada unit Aksi bukan Lie representation: membandingkan operasi grup dan Lie bracket. Notasi lokal: ρ1=I versus ρLie(0)=0.
- **Rumus & prosedur:** 1) Uji map pada identitas grup dan vektor nol Aljabar Lie. Terapkan pada contoh kerja: Operator nol bukan image identitas grup pada V nonzero; uji relasi ρ1=I dan catat asumsi yang dipakai. 2) Operator nol tidak dapat image1 pada V≠0,tetapi trivial Lie aksi mengirim semua x ke0. Cocokkan jawaban dengan fokus unit: identitas grup harus invertible image; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ1=I.
- **Contoh & latihan:** Contoh: Operator nol bukan image identitas grup pada V nonzero. Penyelesaian: Uji map pada identitas grup dan vektor nol Aljabar Lie. Pemeriksaan: Operator nol tidak dapat image1 pada V≠0,tetapi trivial Lie aksi mengirim semua x ke0. Latihan: memisahkan dua pemilik teori. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Aksi bukan Lie representation: contoh Operator nol bukan image identitas grup pada V nonzero menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-01A, B31-01C, B31-01D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-01E tentang membandingkan operasi grup dan Lie bracket, subbab berikut B31-02A (Persamaan intertwiner) mengerjakan menulis Tρs=σsT untuk generators; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-01E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 2: Intertwiner dan equivalence</strong></summary>

**Catatan:** Peta antara representasi harus equivariant untuk seluruh grup. Definisi Bab: T:V→W linear, Tρg=σgT; HomG(V, W) ruang intertwiners. Batas Bab: Nonzero intertwiner tidak otomatis isomorphism untuk reducible representations.

<details>
<summary><strong>A. Persamaan intertwiner</strong></summary>

**Catatan:** Catatan unit Persamaan intertwiner: contoh C2 trivial ke sign tidak mempunyai map nonzero atas C memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis Tρs=σsT untuk generators; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan sistem linear intertwiner pada generator lalu memperluas equivariance ke seluruh grup.
- **Poin bahasan:** • menulis Tρs=σsT untuk generators; • memperluas melalui words; • memecahkan persamaan linear
- **Definisi & notasi:** Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W). Pertanyaan yang dijawab pada unit Persamaan intertwiner: menulis Tρs=σsT untuk generators. Notasi lokal: Tρs=σsT pada generators s.
- **Rumus & prosedur:** 1) Equality ini juga memberi Tρ(s⁻¹)=σ(s⁻¹)T. Terapkan pada contoh kerja: C2 trivial ke sign tidak mempunyai map nonzero atas C; uji relasi Tρs=σsT dan catat asumsi yang dipakai. 2) Induksi panjang word memberi equivariance seluruh g; entries T diperoleh dari sistem linear ini. Cocokkan jawaban dengan fokus unit: memperluas melalui words; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Tρs=σsT.
- **Contoh & latihan:** Contoh: Untuk generator s dari C2 dengan ρs=diag(1, −1), persamaan Tρs=ρsT memaksa entri T12=T21=0 atas C. Latihan: Tentukan intertwiners dari representasi trivial satu dimensi ke representasi diagonal tersebut dan hitung dimensinya.
- **Batas & asumsi:** C2 berhingga dan medan C pada contoh; satu matriks T yang sama harus dipakai untuk setiap pembangkit. Batas khusus Persamaan intertwiner: contoh C2 trivial ke sign tidak mempunyai map nonzero atas C menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-02B, B31-02C, B31-02D, B31-02E; Orientasi: Pada B31-02B (Kernel dan image invariant), pembaca perlu menerapkan equivariance pada kernel dan image; bekal dari B31-02A ialah menulis Tρs=σsT untuk generators. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02A→B31-02B dipertahankan: target meminta menerapkan equivariance pada kernel dan image, dan bekal menulis Tρs=σsT untuk generators dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-02: B31-02A (Persamaan intertwiner) menetapkan bekal Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W).…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Kernel dan image invariant</strong></summary>

**Catatan:** Catatan unit Kernel dan image invariant: contoh Rank-nullity berlaku tanpa semisimplicity memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menerapkan equivariance pada kernel dan image; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kernel dan citra peta equivariant invariant dan mengidentifikasi representasi pada keduanya.
- **Poin bahasan:** • menerapkan equivariance pada kernel dan image; • menutup invariant subspaces; • memakai induced map
- **Definisi & notasi:** Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W). Pertanyaan yang dijawab pada unit Kernel dan image invariant: menerapkan equivariance pada kernel dan image. Notasi lokal: T:V→W equivariant.
- **Rumus & prosedur:** 1) Jika Tv=0,maka Tρgv=σgTv=0. Terapkan pada contoh kerja: Rank-nullity berlaku tanpa semisimplicity; uji relasi Tv=0 dan catat asumsi yang dipakai. 2) Jika w=Tv,makaσgw=Tρgv∈Im T; kernel dan image invariant. Cocokkan jawaban dengan fokus unit: menutup invariant subspaces; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Tv=0.
- **Contoh & latihan:** Contoh: Proyeksi T:1⊕sign→1, T(a, b)=a, mempunyai kernel garis kedua dan citra seluruh representasi trivial yang keduanya invariant. Latihan: Uji apakah garis span(1, 1) invariant pada aksi s=diag(1, −1), lalu bandingkan dengan kernel T.
- **Batas & asumsi:** Representasi berdimensi hingga kompleks; T linear dan equivariant, tidak harus bijektif. Batas khusus Kernel dan image invariant: contoh Rank-nullity berlaku tanpa semisimplicity menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-02A; Pemakai: B31-02C, B31-02D, B31-02E; Orientasi: Pada B31-02C (Equivalence representasi), pembaca perlu menguji T bijective dan equivariant; bekal dari B31-02B ialah menerapkan equivariance pada kernel dan image. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02B→B31-02C dipertahankan: target meminta menguji T bijective dan equivariant, dan bekal menerapkan equivariance pada kernel dan image dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-02: B31-02B (Kernel dan image invariant) menetapkan bekal Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Equivalence representasi</strong></summary>

**Catatan:** Catatan unit Equivalence representasi: contoh Matrix similarity individual tidak cukup tanpa satu T serentak memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji T bijective dan equivariant; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan equivalence dua representasi melalui satu intertwiner invertibel dan membuktikan inversnya equivariant.
- **Poin bahasan:** • menguji T bijective dan equivariant; • invers menjaga equivariance; • equivalence relation
- **Definisi & notasi:** Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W). Pertanyaan yang dijawab pada unit Equivalence representasi: menguji T bijective dan equivariant. Notasi lokal: T bijective equivariant.
- **Rumus & prosedur:** 1) Dari Tρg=σgT,kalikan kiri/kanan T⁻¹ untuk ρgT⁻¹=T⁻¹σg. Terapkan pada contoh kerja: Matrix similarity individual tidak cukup tanpa satu T serentak; uji relasi Tρg=σgT dan catat asumsi yang dipakai. 2) Invers juga equivariant,sehingga equivalence membutuhkan satu simultaneous intertwiner. Cocokkan jawaban dengan fokus unit: invers menjaga equivariance; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Tρg=σgT.
- **Contoh & latihan:** Contoh: Pada C2, matriks P=[[0, 1], [1, 0]] mengintertwine diag(1, −1) dengan diag(−1, 1) dan P⁻¹=P. Latihan: Cari semua intertwiner invertibel untuk kedua representasi ini dan jelaskan syarat pada dua entri nonzero-nya.
- **Batas & asumsi:** Domain dan kodomain kompleks berdimensi sama; kesamaan karakter belum dipakai sebagai kriteria pada unit ini. Batas khusus Equivalence representasi: contoh Matrix similarity individual tidak cukup tanpa satu T serentak menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-02A, B31-02B; Pemakai: B31-02E; Orientasi: Pada B31-02E (Endomorphism algebra), pembaca perlu menutup composition dan addition dalam EndG(V); bekal dari B31-02C ialah menguji T bijective dan equivariant. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02C→B31-02E dipertahankan: target meminta menutup composition dan addition dalam EndG(V), dan bekal menguji T bijective dan equivariant dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-02: B31-02C (Equivalence representasi) menetapkan bekal Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W).…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Direct sum action</strong></summary>

**Catatan:** Catatan unit Direct sum action: contoh Trivial⊕sign C2 matrix diag(1,−1) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai block diagonal ρ⊕σ; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membangun representasi jumlah langsung dan memeriksa peta penyisipan serta proyeksi komponen.
- **Poin bahasan:** • memakai block diagonal ρ⊕σ; • inclusions dan projections equivariant; • menyebut invariant summands
- **Definisi & notasi:** Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W). Pertanyaan yang dijawab pada unit Direct sum action: memakai block diagonal ρ⊕σ. Notasi lokal: ρ⊕σ pada V⊕W.
- **Rumus & prosedur:** 1) Susun blocks diag(ρg,σg). Terapkan pada contoh kerja: Trivial⊕sign C2 matrix diag(1,−1); uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Block multiplication menjaga gh,dan projections/inclusions commute dengan tiap block,sehingga summands invariant. Cocokkan jawaban dengan fokus unit: inclusions dan projections equivariant; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Jumlah langsung trivial dan sign C2 mempunyai aksi diag(1, −1), dengan dua penyisipan koordinat yang equivariant. Latihan: Bentuk matriks jumlah langsung dua salinan sign dan hitung aksi generator pada vektor (2, 3).
- **Batas & asumsi:** Ruang berdimensi hingga di C; blok berhubungan dengan dekomposisi yang dipilih, bukan semua subruang sembarang. Batas khusus Direct sum action: contoh Trivial⊕sign C2 matrix diag(1,−1) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-02A, B31-02B; Pemakai: B31-02E; Orientasi: Pada B31-02E (Endomorphism algebra), pembaca perlu menutup composition dan addition dalam EndG(V); bekal dari B31-02D ialah memakai block diagonal ρ⊕σ. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02D→B31-02E dipertahankan: target meminta menutup composition dan addition dalam EndG(V), dan bekal memakai block diagonal ρ⊕σ dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-02: B31-02D (Direct sum action) menetapkan bekal Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W).…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Endomorphism algebra</strong></summary>

**Catatan:** Catatan unit Endomorphism algebra: contoh EndG(V) tidak selalu hanya scalars memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menutup composition dan addition dalam EndG(V); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung aljabar endomorfisme equivariant dan membedakan dimensinya menurut pengulangan tipe representasi.
- **Poin bahasan:** • menutup composition dan addition dalam EndG(V); • identitas endomorphism; • bedakan center grup
- **Definisi & notasi:** Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W). Pertanyaan yang dijawab pada unit Endomorphism algebra: menutup composition dan addition dalam EndG(V). Notasi lokal: EndG(V)={T:Tρg=ρgT}.
- **Rumus & prosedur:** 1) Untuk T,U commuting dengan ρg,hitung(TU)ρg=TρgU=ρgTU. Terapkan pada contoh kerja: EndG(V) tidak selalu hanya scalars; uji relasi ρg,hitung(TU)ρg=TρgU=ρgTU dan catat asumsi yang dipakai. 2) Linearity serupa memberi ketertutupan sum/scalar dan identity ada,sehingga algebra. Cocokkan jawaban dengan fokus unit: identitas endomorphism; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρg,hitung(TU)ρg=TρgU=ρgTU.
- **Contoh & latihan:** Contoh: Pada trivial⊕sign C2, aljabar EndG berisi diag(a, d) dan memiliki dimensi 2 karena persamaan komutasi mematikan dua entri luar diagonal. Latihan: Tentukan EndG untuk dua salinan trivial C2 dan jelaskan mengapa dimensinya naik menjadi 4.
- **Batas & asumsi:** Medan C; komposisi operator adalah perkalian aljabar, bukan braket Lie. Batas khusus Endomorphism algebra: contoh EndG(V) tidak selalu hanya scalars menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-02A, B31-02B, B31-02C, B31-02D; Pemakai: B31-08E; Orientasi: Pada B31-08E (Commutant reducible), pembaca perlu memakai decomposition copiesVi^mi; bekal dari B31-02E ialah menutup composition dan addition dalam EndG(V). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02E→B31-08E dipertahankan: target meminta memakai decomposition copiesVi^mi, dan bekal menutup composition dan addition dalam EndG(V) dipakai dalam alasan review: Kartu lintas-bab menyatakan: Commutant adalah endomorphism algebra sebelum block decomposition memakai Schur. Sumber B31-02E (Endomorphism algebra) membahas • menutup composition dan addition dalam EndG(V); •…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

</details>

<details>
<summary><strong>Bab 3: Subrepresentasi dan quotient</strong></summary>

**Catatan:** Invariant complement adalah hasil, tidak boleh diasumsikan pada semua field. Definisi Bab: W⊆V invariant bilaρgW⊆W; quotient action g(v+W)=ρg(v)+W. Batas Bab: Field umum untuk definisi; Maschke datang kemudian.

<details>
<summary><strong>A. Menguji subrepresentation</strong></summary>

**Catatan:** Catatan unit Menguji subrepresentation: contoh Garis(1,1,1) invariant pada permutation S3 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji generating matrices pada basis W; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung ρs(wi) untuk setiap generating s dan invers dan memeriksa alasannya pada “Menguji subrepresentation”.
- **Poin bahasan:** • menguji generating matrices pada basis W; • memakai invers generators untuk equality; • menutup seluruh G
- **Definisi & notasi:** Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh g(v+W)=ρ(g)v+W. Pertanyaan yang dijawab pada unit Menguji subrepresentation: menguji generating matrices pada basis W. Notasi lokal: W=span(wi)⊆V.
- **Rumus & prosedur:** 1) Hitung ρs(wi) untuk setiap generating s dan invers. Terapkan pada contoh kerja: Garis(1,1,1) invariant pada permutation S3; uji relasi W=span(wi)⊆V dan catat asumsi yang dipakai. 2) Jika semua masuk W,word products menjaga W dan aksi restriction menjadi representation. Cocokkan jawaban dengan fokus unit: memakai invers generators untuk equality; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi W=span(wi)⊆V.
- **Contoh & latihan:** Contoh: Garis(1,1,1) invariant pada permutation S3. Penyelesaian: Hitung ρs(wi) untuk setiap generating s dan invers. Pemeriksaan: Jika semua masuk W,word products menjaga W dan aksi restriction menjadi representation. Latihan: menutup seluruh G. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Menguji subrepresentation: contoh Garis(1,1,1) invariant pada permutation S3 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-03B, B31-03C, B31-03D, B31-03E; Orientasi: Pada B31-03B (Quotient well-defined), pembaca perlu mengganti wakil v+w; bekal dari B31-03A ialah menguji generating matrices pada basis W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03A→B31-03B dipertahankan: target meminta mengganti wakil v+w, dan bekal menguji generating matrices pada basis W dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-03: B31-03A (Menguji subrepresentation) menetapkan bekal Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Quotient well-defined</strong></summary>

**Catatan:** Catatan unit Quotient well-defined: contoh Projection V→V/W equivariant memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengganti wakil v+w; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengganti wakil v+w dan difference tetap W pada unit Quotient well-defined. Bukti capaian berupa menurunkan hukum grup quotient disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengganti wakil v+w; • difference tetap W; • menurunkan hukum grup quotient
- **Definisi & notasi:** Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh g(v+W)=ρ(g)v+W. Pertanyaan yang dijawab pada unit Quotient well-defined: mengganti wakil v+w. Notasi lokal: q:V→V/W.
- **Rumus & prosedur:** 1) Wakil v+w menghasilkan differenceρgw∈W,sehingga quotient aksi bebas wakil. Terapkan pada contoh kerja: Projection V→V/W equivariant; uji relasi differenceρgw∈W dan catat asumsi yang dipakai. 2) qρgρh=qρgh menurunkan hukum grup. Cocokkan jawaban dengan fokus unit: difference tetap W; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi differenceρgw∈W.
- **Contoh & latihan:** Contoh: Projection V→V/W equivariant. Di F2², J=[[1, 1], [0, 1]] satisfies J²=I. Vektor tetap solve y=0, sehingga line e1 invariant tetapi tanpa invariant complement. Ordinary medan C memberi diagonalizable involution dan berbeda hypotheses. Penyelesaian: Wakil v+w menghasilkan differenceρgw∈W,sehingga quotient aksi bebas wakil. Pemeriksaan: qρgρh=qρgh menurunkan hukum grup. Latihan: menurunkan hukum grup quotient. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Quotient well-defined: contoh Projection V→V/W equivariant menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-03A; Pemakai: B31-03C, B31-03D; Orientasi: Pada B31-03C (Sum dan intersection invariant), pembaca perlu memakai ketertutupan masing-masing ρg; bekal dari B31-03B ialah mengganti wakil v+w. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03B→B31-03C dipertahankan: target meminta memakai ketertutupan masing-masing ρg, dan bekal mengganti wakil v+w dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-03: B31-03B (Quotient well-defined) menetapkan bekal Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh g(v+W)=ρ(g)v+W.…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Sum dan intersection invariant</strong></summary>

**Catatan:** Catatan unit Sum dan intersection invariant: contoh Sum-zero plane dan diagonal line di C³ memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai ketertutupan masing-masing ρg; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai ketertutupan masing-masing ρg dan memperoleh lattice submodules pada unit Sum dan intersection invariant. Bukti capaian berupa membedakan ordinary complements disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai ketertutupan masing-masing ρg; • memperoleh lattice submodules; • membedakan ordinary complements
- **Definisi & notasi:** Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh g(v+W)=ρ(g)v+W. Pertanyaan yang dijawab pada unit Sum dan intersection invariant: memakai ketertutupan masing-masing ρg. Notasi lokal: W, U invariant.
- **Rumus & prosedur:** 1) ρg(w+u)=ρgw+ρgu∈W+U. Terapkan pada contoh kerja: Sum-zero plane dan diagonal line di C³; uji relasi ρg(w+u)=ρgw+ρgu∈W+U dan catat asumsi yang dipakai. 2) Untuk v∈W∩U,ρgv berada keduanya; invers g memberi equality subspaces. Cocokkan jawaban dengan fokus unit: memperoleh lattice submodules; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρg(w+u)=ρgw+ρgu∈W+U.
- **Contoh & latihan:** Contoh: Sum-zero plane dan diagonal line di C³. Penyelesaian: ρg(w+u)=ρgw+ρgu∈W+U. Pemeriksaan: Untuk v∈W∩U,ρgv berada keduanya; invers g memberi equality subspaces. Latihan: membedakan ordinary complements. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Sum dan intersection invariant: contoh Sum-zero plane dan diagonal line di C³ menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-03A, B31-03B; Pemakai: B31-07D; Orientasi: Pada B31-07D (Isotypic components), pembaca perlu mengelompokkan semua copies satu irrep; bekal dari B31-03C ialah memakai ketertutupan masing-masing ρg. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03C→B31-07D dipertahankan: target meminta mengelompokkan semua copies satu irrep, dan bekal memakai ketertutupan masing-masing ρg dipakai dalam alasan review: Kartu lintas-bab menyatakan: Sum copies invariant memberi subspace isotypic invariant. Sumber B31-03C (Sum dan intersection invariant) membahas • memakai ketertutupan masing-masing ρg; • memperoleh lattice…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Reducible bukan decomposable umum</strong></summary>

**Catatan:** Catatan unit Reducible bukan decomposable umum: contoh Ini satu counterexample modular,bukan teori modular penuh memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil C2 atas F2 bertindak J2; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengambil C2 atas F2 bertindak J2 dan invariant line ada pada unit Reducible bukan decomposable umum. Bukti capaian berupa menunjukkan complement tidak invariant disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengambil C2 atas F2 bertindak J2; • invariant line ada; • menunjukkan complement tidak invariant
- **Definisi & notasi:** Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh g(v+W)=ρ(g)v+W. Pertanyaan yang dijawab pada unit Reducible bukan decomposable umum: mengambil C2 atas F2 bertindak J2. Notasi lokal: G=C2, k=F2, J=[[1, 1], [0, 1]].
- **Rumus & prosedur:** 1) J²=I dan vektor tetap memenuhi y=0. Terapkan pada contoh kerja: Ini satu counterexample modular,bukan teori modular penuh; uji relasi J²=I dan catat asumsi yang dipakai. 2) Complement span e1 harus invariant line lain,tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia. Cocokkan jawaban dengan fokus unit: invariant line ada; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi J²=I.
- **Contoh & latihan:** Contoh: Ini satu counterexample modular,bukan teori modular penuh. Penyelesaian: J²=I dan vektor tetap memenuhi y=0. Pemeriksaan: Complement span e1 harus invariant line lain,tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia. Latihan: menunjukkan complement tidak invariant. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** Medan F2; characteristic membagi order C2, tidak mengklaim Maschke. Batas khusus Reducible bukan decomposable umum: contoh Ini satu counterexample modular,bukan teori modular penuh menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-03A, B31-03B; Pemakai: B31-06E; Orientasi: Pada B31-06E (Kegagalan pembagian modular), pembaca perlu memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; bekal dari B31-03D ialah mengambil C2 atas F2 bertindak J2. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03D→B31-06E dipertahankan: target meminta memakai G=C2, k=F2, J=[[1, 1], [0, 1]], dan bekal mengambil C2 atas F2 bertindak J2 dipakai dalam alasan review: Kartu lintas-bab menyatakan: Jordan C2/F2 tanpa complement adalah witness konkret kegagalan averaging denominator. Sumber B31-03D (Reducible bukan decomposable umum) membahas • mengambil C2 atas F2 bertindak…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Invariant versus pointwise fixed</strong></summary>

**Catatan:** Catatan unit Invariant versus pointwise fixed: contoh Sign line invariant tetapi bukan fixed pointwise oleh transposition memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakanρgW=W dan ρgw=w untuk semua w; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat membedakanρgW=W dan ρgw=w untuk semua w dan memakai sign line pada unit Invariant versus pointwise fixed. Bukti capaian berupa menghindari istilah ambigu disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • membedakanρgW=W dan ρgw=w untuk semua w; • memakai sign line; • menghindari istilah ambigu
- **Definisi & notasi:** Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh g(v+W)=ρ(g)v+W. Pertanyaan yang dijawab pada unit Invariant versus pointwise fixed: membedakanρgW=W dan ρgw=w untuk semua w. Notasi lokal: W sign line di S3.
- **Rumus & prosedur:** 1) Transposition mengalikan semua vectors W dengan−1,sehinggaρgW=W. Terapkan pada contoh kerja: Sign line invariant tetapi bukan fixed pointwise oleh transposition; uji relasi membedakanρgW=W dan catat asumsi yang dipakai. 2) Untuk w≠0,ρg w≠w; invariance set bukan pointwise fixing. Cocokkan jawaban dengan fokus unit: memakai sign line; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi membedakanρgW=W.
- **Contoh & latihan:** Contoh: Sign line invariant tetapi bukan fixed pointwise oleh transposition. Penyelesaian: Transposition mengalikan semua vectors W dengan−1,sehinggaρgW=W. Pemeriksaan: Untuk w≠0,ρg w≠w; invariance set bukan pointwise fixing. Latihan: menghindari istilah ambigu. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Invariant versus pointwise fixed: contoh Sign line invariant tetapi bukan fixed pointwise oleh transposition menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-03A; Pemakai: B31-05D; Orientasi: Pada B31-05D (Fixed vectors tensor), pembaca perlu membedakan V^G⊗W^G dan (V⊗W)^G; bekal dari B31-03E ialah membedakanρgW=W dan ρgw=w untuk semua w. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03E→B31-05D dipertahankan: target meminta membedakan V^G⊗W^G dan (V⊗W)^G, dan bekal membedakanρgW=W dan ρgw=w untuk semua w dipakai dalam alasan review: Kartu lintas-bab menyatakan: Subspace invariant tidak sama fixed pointwise; sign line dipakai dalam tensor counterexample. Sumber B31-03E (Invariant versus pointwise fixed) membahas • membedakanρgW=W dan ρgw=w…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

</details>

<details>
<summary><strong>Bab 4: Dual dan unitary averaging</strong></summary>

**Catatan:** Inverse pada dual grup diperlukan agar multiplication tidak terbalik. Definisi Bab: ρ*(g)φ=φ∘ρ(g⁻¹); complex inner product positive definite. Batas Bab: Unitary averaging khusus finite G atas C.

<details>
<summary><strong>A. Aksi contragredient</strong></summary>

**Catatan:** Catatan unit Aksi contragredient: contoh Dual matrix=(ρ(g⁻¹))ᵀ,bukan−ρgᵀ memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa g, h pada functional; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membangun aksi contragredient dan membuktikan perlunya invers grup pada rumus dual.
- **Poin bahasan:** • memeriksa g, h pada functional; • invers membalik order; • memperoleh grup hom
- **Definisi & notasi:** Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif definit. Pertanyaan yang dijawab pada unit Aksi contragredient: memeriksa g, h pada functional. Notasi lokal: ρ*(g)φ=φ∘ρ(g⁻¹).
- **Rumus & prosedur:** 1) Evaluasiρ*(g)ρ*(h)φ pada v menjadi φ(ρ(h⁻¹)ρ(g⁻¹)v). Terapkan pada contoh kerja: Dual matrix=(ρ(g⁻¹))ᵀ,bukan−ρgᵀ; uji relasi ρ*(g)φ=φ∘ρ(g⁻¹) dan catat asumsi yang dipakai. 2) Product samaρ((gh)⁻¹),jadi dual hukum grup benar. Cocokkan jawaban dengan fokus unit: invers membalik order; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ*(g)φ=φ∘ρ(g⁻¹).
- **Contoh & latihan:** Contoh: Pada C3 dengan ρ(g)=ζ untuk ζ³=1, dual satu dimensi mempunyai ρ*(g)=ζ⁻¹=ζ² sehingga ρ*(g)ρ*(g²)=1. Latihan: Hitung dual untuk aksi diag(ζ, 1) dan periksa langsung hukum perkalian pada g·g²=1.
- **Batas & asumsi:** G=C3 dan ruang kompleks pada contoh; ζ akar satuan primitif derajat tiga. Batas khusus Aksi contragredient: contoh Dual matrix=(ρ(g⁻¹))ᵀ,bukan−ρgᵀ menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-04B, B31-04C, B31-04D; Orientasi: Pada B31-04B (Evaluation invariant), pembaca perlu menghitung (ρ*g φ)(ρg v)=φ(v); bekal dari B31-04A ialah memeriksa g, h pada functional. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-04A→B31-04B dipertahankan: target meminta menghitung (ρ*g φ)(ρg v)=φ(v), dan bekal memeriksa g, h pada functional dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-04: B31-04A (Aksi contragredient) menetapkan bekal Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Evaluation invariant</strong></summary>

**Catatan:** Catatan unit Evaluation invariant: contoh Dual trivial line tetap trivial memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung (ρ*g φ)(ρg v)=φ(v); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pasangan evaluasi dual-vektor invariant di bawah aksi simultan grup.
- **Poin bahasan:** • menghitung (ρ*g φ)(ρg v)=φ(v); • menafsirkan invariant pairing; • membedakan Hermitian form
- **Definisi & notasi:** Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif definit. Pertanyaan yang dijawab pada unit Evaluation invariant: menghitung (ρ*g φ)(ρg v)=φ(v). Notasi lokal: ev:V*×V→C.
- **Rumus & prosedur:** 1) Evaluate ev(ρ*gφ,ρgv)=φ(ρ(g⁻¹)ρgv). Terapkan pada contoh kerja: Dual trivial line tetap trivial; uji relasi v)=φ(v) dan catat asumsi yang dipakai. 2) Product operators identity,maka pairing invariant bernilaiφ(v). Cocokkan jawaban dengan fokus unit: menafsirkan invariant pairing; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi v)=φ(v).
- **Contoh & latihan:** Contoh: Pada C2 dengan ρs=diag(1, −1), pasangan φ=(2, 3), v=(4, 5) bernilai 23 dan setelah aksi dual serta vektor tetap 2·4+(−3)(−5)=23. Latihan: Uji pasangan evaluasi yang sama bila hanya kovektornya dikenai aksi, lalu jelaskan mengapa invariansi gagal.
- **Batas & asumsi:** Kovektor dipandang fungsional linear; pasangan ini bilinear, bukan hasil kali Hermitian sesquilinear. Batas khusus Evaluation invariant: contoh Dual trivial line tetap trivial menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-04A; Pemakai: B31-04C, B31-04E; Orientasi: Pada B31-04C (Membuat invariant inner product), pembaca perlu merata-ratakan pairing〈ρgv, ρgw〉0; bekal dari B31-04B ialah menghitung (ρ*g φ)(ρg v)=φ(v). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-04B→B31-04C dipertahankan: target meminta merata-ratakan pairing〈ρgv, ρgw〉0, dan bekal menghitung (ρ*g φ)(ρg v)=φ(v) dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-04: B31-04B (Evaluation invariant) menetapkan bekal Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Membuat invariant inner product</strong></summary>

**Catatan:** Catatan unit Membuat invariant inner product: contoh Faktor1/∣G∣ boleh karena C memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk merata-ratakan pairing〈ρgv, ρgw〉0; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mengonstruksi hasil kali dalam invariant melalui perataan dan membuktikan sifat positif definitnya.
- **Poin bahasan:** • merata-ratakan pairing〈ρgv, ρgw〉0; • reindex g; • positivity tetap strict
- **Definisi & notasi:** Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif definit. Pertanyaan yang dijawab pada unit Membuat invariant inner product: merata-ratakan pairing〈ρgv, ρgw〉0. Notasi lokal: 〈v, w〉G=Σg〈ρgv, ρgw〉0/∣G∣.
- **Rumus & prosedur:** 1) Reindex g↦gh untuk membuktikan invariance terhadap h. Terapkan pada contoh kerja: Faktor1/∣G∣ boleh karena C; uji relasi g↦gh dan catat asumsi yang dipakai. 2) Untuk v≠0,setiapρgv≠0 sehingga positive sum tetap strict positive. Cocokkan jawaban dengan fokus unit: reindex g; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi g↦gh.
- **Contoh & latihan:** Contoh: Grup C2 menukar koordinat C² dan rata-rata bentuk positif diag(1, 5) memberi diag(3, 3), yang invariant terhadap matriks pertukaran. Latihan: Mulai dari bentuk diag(2, 8), hitung rata-rata dua konjugatnya dan periksa nilai positif pada v=(1, i).
- **Batas & asumsi:** Medan C dan bentuk awal positif definit; faktor 1/∣G∣ terdefinisi karena G berhingga. Batas khusus Membuat invariant inner product: contoh Faktor1/∣G∣ boleh karena C menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-04A, B31-04B; Pemakai: B31-04D, B31-04E; Orientasi: Pada B31-04D (Eigenvalues roots unity), pembaca perlu memakai G berhingga order; bekal dari B31-04C ialah merata-ratakan pairing〈ρgv, ρgw〉0. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-04C→B31-04D dipertahankan: target meminta memakai G berhingga order, dan bekal merata-ratakan pairing〈ρgv, ρgw〉0 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-04: B31-04C (Membuat invariant inner product) menetapkan bekal Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Eigenvalues roots unity</strong></summary>

**Catatan:** Catatan unit Eigenvalues roots unity: contoh χ(g⁻¹)=conj χ(g) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai G berhingga order; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan relasi karakter elemen invers dari eigenvalues akar satuan pada grup berhingga.
- **Poin bahasan:** • memakai G berhingga order; • minimal divides X^m−1; • diagonalizable atas C dan eigenvalues modulus1
- **Definisi & notasi:** Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif definit. Pertanyaan yang dijawab pada unit Eigenvalues roots unity: memakai G berhingga order. Notasi lokal: g order m, A=ρg.
- **Rumus & prosedur:** 1) A^m=I membuat minimal polynomial membagi X^m−1,squarefree atas C. Terapkan pada contoh kerja: χ(g⁻¹)=conj χ(g); uji relasi A^m=I dan catat asumsi yang dipakai. 2) Eigenvalues roots unity mempunyai modulus1; trace invers adalah conjugate trace. Cocokkan jawaban dengan fokus unit: minimal divides X^m−1; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi A^m=I.
- **Contoh & latihan:** Contoh: Pada C4 dengan ρg=diag(i, −1), eigenvalues akar satuan memberi χ(g)=i−1 dan χ(g⁻¹)=−i−1=conjχ(g). Latihan: Ganti g dengan g², hitung kedua karakter, lalu periksa relasi konjugasi untuk elemen itu.
- **Batas & asumsi:** Orde elemen berhingga dan medan C; kesimpulan modulus tidak dipindahkan ke medan umum. Batas khusus Eigenvalues roots unity: contoh χ(g⁻¹)=conj χ(g) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-04A, B31-04C; Pemakai: B31-09D; Orientasi: Pada B31-09D (Karakter tensor dan dual), pembaca perlu memakai trace Kronecker product; bekal dari B31-04D ialah memakai G berhingga order. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-04D→B31-09D dipertahankan: target meminta memakai trace Kronecker product, dan bekal memakai G berhingga order dipakai dalam alasan review: Kartu lintas-bab menyatakan: Roots unity memberi trace inverse sama conjugate trace dalam formula character dual. Sumber B31-04D (Eigenvalues roots unity) membahas • memakai G berhingga order; • minimal…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Orthogonal complement invariant</strong></summary>

**Catatan:** Catatan unit Orthogonal complement invariant: contoh Ini proof complex case Maschke,tetapi general nonmodular proof menyusul memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai invariant hasil kali dalam; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai invariant hasil kali dalam dan memindahkan ρg melalui pairing pada unit Orthogonal complement invariant. Bukti capaian berupa memperoleh W⊥ invariant disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai invariant hasil kali dalam; • memindahkan ρg melalui pairing; • memperoleh W⊥ invariant
- **Definisi & notasi:** Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif definit. Pertanyaan yang dijawab pada unit Orthogonal complement invariant: memakai invariant hasil kali dalam. Notasi lokal: W⊥ relatif invariant hasil kali dalam.
- **Rumus & prosedur:** 1) Untuk v∈W⊥,w∈W,hitung〈ρgv,w〉=〈v,ρ(g⁻¹)w〉. Terapkan pada contoh kerja: Ini proof complex case Maschke,tetapi general nonmodular proof menyusul; uji relasi v∈W⊥ dan catat asumsi yang dipakai. 2) Right member0 karena W invariant,jadi W⊥ invariant complement. Cocokkan jawaban dengan fokus unit: memindahkan ρg melalui pairing; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi v∈W⊥.
- **Contoh & latihan:** Contoh: Untuk C2 yang menukar koordinat, W=span(1, 1) dan W⊥=span(1, −1) sama-sama invariant terhadap hasil kali dalam standar. Latihan: Tentukan komplemen ortogonal garis diagonal pada C³ dengan aksi permutasi S3 dan periksa invariansinya memakai jumlah koordinat.
- **Batas & asumsi:** Hasil kali dalam harus positif definit dan invariant; komplemen sembarang sebelum perataan tidak diasumsikan invariant. Batas khusus Orthogonal complement invariant: contoh Ini proof complex case Maschke,tetapi general nonmodular proof menyusul menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-04B, B31-04C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-04E tentang memakai invariant hasil kali dalam, subbab berikut B31-05A (Tensor action well-defined) mengerjakan memakai induced map ρg⊗σg; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-04E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 5: Tensor, Hom dan invariants</strong></summary>

**Catatan:** Tensor product action grup adalah product dua operators. Definisi Bab: g(v⊗w)=ρg v⊗σg w; g·T=σg Tρ(g⁻¹) pada Hom(V, W). Batas Bab: Tensor linear algebra Buku29 dirujuk, tidak diulang.

<details>
<summary><strong>A. Tensor action well-defined</strong></summary>

**Catatan:** Catatan unit Tensor action well-defined: contoh Sign⊗sign S3 menjadi trivial memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai induced map ρg⊗σg; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai induced map ρg⊗σg dan memeriksa grup composition pada unit Tensor action well-defined. Bukti capaian berupa dimension product disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai induced map ρg⊗σg; • memeriksa grup composition; • dimension product
- **Definisi & notasi:** Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹). Pertanyaan yang dijawab pada unit Tensor action well-defined: memakai induced map ρg⊗σg. Notasi lokal: Tg=ρg⊗σg pada V⊗W.
- **Rumus & prosedur:** 1) Product TgTh=(ρgρh)⊗ (σgσh). Terapkan pada contoh kerja: Sign⊗sign S3 menjadi trivial; uji relasi TgTh=(ρgρh)⊗ dan catat asumsi yang dipakai. 2) Homomorphism laws faktor memberi Tgh dan T1=I,sehingga tensor aksi well-defined. Cocokkan jawaban dengan fokus unit: memeriksa grup composition; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi TgTh=(ρgρh)⊗.
- **Contoh & latihan:** Contoh: Sign⊗sign S3 menjadi trivial. Tensor sign⊗sign S3 trivial karena (−1)(−1)=1 pada transposition. Kedua factors tidak punya fixed vector nonzero, tetapi tensor line seluruhnya fixed. Hom(sign, sign) fixed dimension1, cocok dual-tensor identification. Penyelesaian: Product TgTh=(ρgρh)⊗ (σgσh). Pemeriksaan: Homomorphism laws faktor memberi Tgh dan T1=I,sehingga tensor aksi well-defined. Latihan: dimension product. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; V, W berdimensi hingga atas C; aksi g pada tensor adalah product operator. Batas khusus Tensor action well-defined: contoh Sign⊗sign S3 menjadi trivial menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B29-06A; Pemakai: B31-05B, B31-05C, B31-05D; Orientasi: Pada B31-05B (Hom action sebagai conjugation), pembaca perlu menghitung g·(h·T); bekal dari B31-05A ialah memakai induced map ρg⊗σg. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-05A→B31-05B dipertahankan: target meminta menghitung g·(h·T), dan bekal memakai induced map ρg⊗σg dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-05: B31-05A (Tensor action well-defined) menetapkan bekal Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹). Pertanyaan…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Hom action sebagai conjugation</strong></summary>

**Catatan:** Catatan unit Hom action sebagai conjugation: contoh HomG(V,W) adalah vektor tetap Hom memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung g·(h·T); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹) dan memeriksa alasannya pada “Hom aksi sebagai conjugation”.
- **Poin bahasan:** • menghitung g·(h·T); • memakai invers product; • mendapatkan gh aksi
- **Definisi & notasi:** Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹). Pertanyaan yang dijawab pada unit Hom action sebagai conjugation: menghitung g·(h·T). Notasi lokal: g·A=σgAρ(g⁻¹) pada Hom(V, W).
- **Rumus & prosedur:** 1) Compute g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹). Terapkan pada contoh kerja: HomG(V,W) adalah vektor tetap Hom; uji relasi g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹) dan catat asumsi yang dipakai. 2) Product menjadi σ(gh)Aρ((gh)⁻¹); fixed A tepat intertwiner. Cocokkan jawaban dengan fokus unit: memakai invers product; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹).
- **Contoh & latihan:** Contoh: HomG(V, W) adalah vektor tetap Hom. Tensor sign⊗sign S3 trivial karena (−1)(−1)=1 pada transposition. Kedua factors tidak punya fixed vector nonzero, tetapi tensor line seluruhnya fixed. Hom(sign, sign) fixed dimension1, cocok dual-tensor identification. Penyelesaian: Compute g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹). Pemeriksaan: Product menjadi σ(gh)Aρ((gh)⁻¹); fixed A tepat intertwiner. Latihan: mendapatkan gh aksi. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; V, W complex berdimensi hingga; Hom aksi memerlukan invers ρ(g⁻¹). Batas khusus Hom action sebagai conjugation: contoh HomG(V,W) adalah vektor tetap Hom menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-05A; Pemakai: B31-05C, B31-05E; Orientasi: Pada B31-05C (Dual tensor Hom identification), pembaca perlu memakai V*⊗W≅Hom; bekal dari B31-05B ialah menghitung g·(h·T). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-05B→B31-05C dipertahankan: target meminta memakai V*⊗W≅Hom, dan bekal menghitung g·(h·T) dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-05: B31-05B (Hom action sebagai conjugation) menetapkan bekal Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹).…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Dual tensor Hom identification</strong></summary>

**Catatan:** Catatan unit Dual tensor Hom identification: contoh Domain V berdimensi hingga memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai V*⊗W≅Hom; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai V*⊗W≅Hom dan menunjukkan equivariance formula pada unit Dual tensor Hom identification. Bukti capaian berupa menjaga dual invers disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai V*⊗W≅Hom; • menunjukkan equivariance formula; • menjaga dual invers
- **Definisi & notasi:** Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹). Pertanyaan yang dijawab pada unit Dual tensor Hom identification: memakai V*⊗W≅Hom. Notasi lokal: Φ:V*⊗W→Hom(V, W).
- **Rumus & prosedur:** 1) Untuk φ⊗w,apply dual-tensor aksi menghasilkan(φ∘ρ(g⁻¹))⊗σgw. Terapkan pada contoh kerja: Domain V berdimensi hingga; uji relasi Φ:V*⊗W→Hom(V, W) dan catat asumsi yang dipakai. 2) Φ mengubahnya keσgΦ(φ⊗w)ρ(g⁻¹),sehingga isomorphism G-equivariant. Cocokkan jawaban dengan fokus unit: menunjukkan equivariance formula; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Φ:V*⊗W→Hom(V, W).
- **Contoh & latihan:** Contoh: Domain V berdimensi hingga. Tensor sign⊗sign S3 trivial karena (−1)(−1)=1 pada transposition. Kedua factors tidak punya fixed vector nonzero, tetapi tensor line seluruhnya fixed. Hom(sign, sign) fixed dimension1, cocok dual-tensor identification. Penyelesaian: Untuk φ⊗w,apply dual-tensor aksi menghasilkan(φ∘ρ(g⁻¹))⊗σgw. Pemeriksaan: Φ mengubahnya keσgΦ(φ⊗w)ρ(g⁻¹),sehingga isomorphism G-equivariant. Latihan: menjaga dual invers. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; V berdimensi hingga untuk tensor-Hom onto; W complex berdimensi hingga; aksi dual grup menggunakan invers. Batas khusus Dual tensor Hom identification: contoh Domain V berdimensi hingga menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B29-08B, B31-05A, B31-05B; Pemakai: B31-05E; Orientasi: Pada B31-05E (Averaging operator invariants), pembaca perlu menetapkan E=Σρg/∣G∣; bekal dari B31-05C ialah memakai V*⊗W≅Hom. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-05C→B31-05E dipertahankan: target meminta menetapkan E=Σρg/∣G∣, dan bekal memakai V*⊗W≅Hom dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-05: B31-05C (Dual tensor Hom identification) menetapkan bekal Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹).…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Fixed vectors tensor</strong></summary>

**Catatan:** Catatan unit Fixed vectors tensor: contoh Sign mempunyai fixed0,tetapi sign⊗sign fixed line memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan V^G⊗W^G dan (V⊗W)^G; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat membedakan V^G⊗W^G dan (V⊗W)^G dan memberi proper inclusion pada unit Fixed vectors tensor. Bukti capaian berupa memakai sign pair disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • membedakan V^G⊗W^G dan (V⊗W)^G; • memberi proper inclusion; • memakai sign pair
- **Definisi & notasi:** Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹). Pertanyaan yang dijawab pada unit Fixed vectors tensor: membedakan V^G⊗W^G dan (V⊗W)^G. Notasi lokal: V=W=sign S3.
- **Rumus & prosedur:** 1) Nonzero vector sign tidak fixed transposition,jadi V^G=W^G=0. Terapkan pada contoh kerja: Sign mempunyai fixed0,tetapi sign⊗sign fixed line; uji relasi V^G=W^G=0 dan catat asumsi yang dipakai. 2) Pada tensor,dua signs multiply menjadi 1,sehingga(V⊗W)^G seluruh line. Cocokkan jawaban dengan fokus unit: memberi proper inclusion; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi V^G=W^G=0.
- **Contoh & latihan:** Contoh: Sign mempunyai fixed0,tetapi sign⊗sign fixed line. Penyelesaian: Nonzero vector sign tidak fixed transposition,jadi V^G=W^G=0. Pemeriksaan: Pada tensor,dua signs multiply menjadi 1,sehingga(V⊗W)^G seluruh line. Latihan: memakai sign pair. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G=S3; V=W=sign complex satu dimension; fixed berarti pointwise fixed, bukan sekadar invariant. Batas khusus Fixed vectors tensor: contoh Sign mempunyai fixed0,tetapi sign⊗sign fixed line menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-03E, B31-05A; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-05D tentang membedakan V^G⊗W^G dan (V⊗W)^G, subbab berikut B31-05E (Averaging operator invariants) mengerjakan menetapkan E=Σρg/∣G∣; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-05D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

<details>
<summary><strong>E. Averaging operator invariants</strong></summary>

**Catatan:** Catatan unit Averaging operator invariants: contoh Trace E sama dim V^G di characteristic0 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menetapkan E=Σρg/∣G∣; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menetapkan E=Σρg/∣G∣ dan membuktikan image fixed dan E identity di fixed pada unit Averaging operator invariants. Bukti capaian berupa memperoleh E²=E disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menetapkan E=Σρg/∣G∣; • membuktikan image fixed dan E identity di fixed; • memperoleh E²=E
- **Definisi & notasi:** Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹). Pertanyaan yang dijawab pada unit Averaging operator invariants: menetapkan E=Σρg/∣G∣. Notasi lokal: E=Σgρg/∣G∣.
- **Rumus & prosedur:** 1) Reindex h g untuk memperolehρhE=E,sehingga image fixed. Terapkan pada contoh kerja: Trace E sama dim V^G di characteristic0; uji relasi E=Σρg/∣G∣ dan catat asumsi yang dipakai. 2) Jika v fixed,Ev=v; akibatnya E²=E dan image tepat V^G. Cocokkan jawaban dengan fokus unit: membuktikan image fixed dan E identity di fixed; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi E=Σρg/∣G∣.
- **Contoh & latihan:** Contoh: Trace E sama dim V^G di characteristic0. Penyelesaian: Reindex h g untuk memperolehρhE=E,sehingga image fixed. Pemeriksaan: Jika v fixed,Ev=v; akibatnya E²=E dan image tepat V^G. Latihan: memperoleh E²=E. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; atas C bilangan ∣G∣ invertible; averaging berhingga sum, bukan grup integration. Batas khusus Averaging operator invariants: contoh Trace E sama dim V^G di characteristic0 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-05B, B31-05C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-05E tentang menetapkan E=Σρg/∣G∣, subbab berikut B31-06A (Memilih retraction linear) mengerjakan memperluas basis W ke V; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-05E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 6: Averaging projection Maschke</strong></summary>

**Catatan:** Projection biasa dibuat equivariant dengan reindexing seluruh grup. Definisi Bab: k field dengan∣G∣ invertible; W invariant, P:V→W linear retraction; Pbar=Σρg Pρ(g⁻¹)/∣G∣. Batas Bab: Syarat char k tidak membagi∣G∣ wajib.

<details>
<summary><strong>A. Memilih retraction linear</strong></summary>

**Catatan:** Catatan unit Memilih retraction linear: contoh V berdimensi hingga sehingga pilihan basis elementer memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memperluas basis W ke V; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memperluas basis W ke V dan mendefinisikan P identity pada W dan nol complement linear pada unit Memilih retraction linear. Bukti capaian berupa belum equivariant disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memperluas basis W ke V; • mendefinisikan P identity pada W dan nol complement linear; • belum equivariant
- **Definisi & notasi:** Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah P̄=Σ_g ρ(g)Pρ(g⁻¹)/|G|. Pertanyaan yang dijawab pada unit Memilih retraction linear: memperluas basis W ke V. Notasi lokal: P:V→W linear retraction. ∣G∣ invertible dalam k.
- **Rumus & prosedur:** 1) Extend basis W menjadi basis V. Terapkan pada contoh kerja: V berdimensi hingga sehingga pilihan basis elementer; uji relasi P:V→W dan catat asumsi yang dipakai. 2) Tetapkan P identity pada basis W dan nol pada tambahan basis; P|W=id meski belum equivariant. Cocokkan jawaban dengan fokus unit: mendefinisikan P identity pada W dan nol complement linear; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi P:V→W.
- **Contoh & latihan:** Contoh: V berdimensi hingga sehingga pilihan basis elementer. Untuk C2 acting swap coordinates, ambil W=span(1, 1), P=[[1, 0], [1, 0]]. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Image W, kernel span(1, −1), dan matrix commute dengan S. Penyelesaian: Extend basis W menjadi basis V. Pemeriksaan: Tetapkan P identity pada basis W dan nol pada tambahan basis; P|W=id meski belum equivariant. Latihan: belum equivariant. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga, k medan dan∣G∣ invertible; W invariant. Batas khusus Memilih retraction linear: contoh V berdimensi hingga sehingga pilihan basis elementer menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-06B, B31-06C, B31-06D, B31-06E; Orientasi: Pada B31-06B (Image dan restriction Pbar), pembaca perlu tiap conjugate image di W; bekal dari B31-06A ialah memperluas basis W ke V. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-06A→B31-06B dipertahankan: target meminta tiap conjugate image di W, dan bekal memperluas basis W ke V dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-06: B31-06A (Memilih retraction linear) menetapkan bekal Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Image dan restriction Pbar</strong></summary>

**Catatan:** Catatan unit Image dan restriction Pbar: Pbar²=Pbar mengikuti image dan restriction,bukan asumsi. Gunakan ilustrasi tersebut untuk tiap conjugate image di W; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat tiap conjugate image di W dan tiap conjugate identity pada W pada unit Image dan restriction Pbar. Bukti capaian berupa average tetap retraction disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • tiap conjugate image di W; • tiap conjugate identity pada W; • average tetap retraction
- **Definisi & notasi:** Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah P̄=Σ_g ρ(g)Pρ(g⁻¹)/|G|. Pertanyaan yang dijawab pada unit Image dan restriction Pbar: tiap conjugate image di W. Notasi lokal: Pg=ρgPρ(g⁻¹).
- **Rumus & prosedur:** 1) Invariance W membuat Im Pg⊆W dan Pg(w)=w untuk w∈W. Terapkan pada contoh kerja: tiap conjugate image di W; tiap conjugate identity pada W; average tetap retraction; uji relasi Pg⊆W dan catat asumsi yang dipakai. 2) Average Pbar tetap dua properties itu,sehingga Pbar²=Pbar. Cocokkan jawaban dengan fokus unit: tiap conjugate identity pada W; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Pg⊆W.
- **Contoh & latihan:** Contoh: tiap conjugate image di W; tiap conjugate identity pada W; average tetap retraction. Penyelesaian: Invariance W membuat Im Pg⊆W dan Pg(w)=w untuk w∈W. Pemeriksaan: Average Pbar tetap dua properties itu,sehingga Pbar²=Pbar. Latihan: average tetap retraction. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** ∣G∣ invertible dalam k dan W invariant; P semula retraction linear. Batas khusus Image dan restriction Pbar: Pbar²=Pbar mengikuti image dan restriction,bukan asumsi. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-06A; Pemakai: B31-06C, B31-06D, B31-06E; Orientasi: Pada B31-06C (Equivariance average), pembaca perlu menghitung ρh Pbarρ(h⁻¹); bekal dari B31-06B ialah tiap conjugate image di W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-06B→B31-06C dipertahankan: target meminta menghitung ρh Pbarρ(h⁻¹), dan bekal tiap conjugate image di W dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-06: B31-06B (Image dan restriction Pbar) menetapkan bekal Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Equivariance average</strong></summary>

**Catatan:** Catatan unit Equivariance average: contoh ∣G∣ invertible membolehkan average memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung ρh Pbarρ(h⁻¹); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menghitung ρh Pbarρ(h⁻¹) dan substitusi index hg pada unit Equivariance average. Bukti capaian berupa jumlah tidak berubah disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menghitung ρh Pbarρ(h⁻¹); • substitusi index hg; • jumlah tidak berubah
- **Definisi & notasi:** Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah P̄=Σ_g ρ(g)Pρ(g⁻¹)/|G|. Pertanyaan yang dijawab pada unit Equivariance average: menghitung ρh Pbarρ(h⁻¹). Notasi lokal: Pbar=ΣgPg/∣G∣.
- **Rumus & prosedur:** 1) ConjugateρhPbarρ(h⁻¹)=ΣgP_hg/∣G∣. Terapkan pada contoh kerja: ∣G∣ invertible membolehkan average; uji relasi ConjugateρhPbarρ(h⁻¹)=ΣgP_hg/∣G∣ dan catat asumsi yang dipakai. 2) Permutasi index hg menjaga sum,maka Pbar commute dengan semuaρh. Cocokkan jawaban dengan fokus unit: substitusi index hg; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ConjugateρhPbarρ(h⁻¹)=ΣgP_hg/∣G∣.
- **Contoh & latihan:** Contoh: ∣G∣ invertible membolehkan average. Untuk C2 acting swap coordinates, ambil W=span(1, 1), P=[[1, 0], [1, 0]]. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Image W, kernel span(1, −1), dan matrix commute dengan S. Penyelesaian: ConjugateρhPbarρ(h⁻¹)=ΣgP_hg/∣G∣. Pemeriksaan: Permutasi index hg menjaga sum,maka Pbar commute dengan semuaρh. Latihan: jumlah tidak berubah. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga dan∣G∣ invertible dalam k untuk normalization sum. Batas khusus Equivariance average: contoh ∣G∣ invertible membolehkan average menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-06A, B31-06B; Pemakai: B31-06D, B31-06E; Orientasi: Pada B31-06D (Invariant complement kernel), pembaca perlu memakai Pbar equivariant; bekal dari B31-06C ialah menghitung ρh Pbarρ(h⁻¹). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-06C→B31-06D dipertahankan: target meminta memakai Pbar equivariant, dan bekal menghitung ρh Pbarρ(h⁻¹) dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-06: B31-06C (Equivariance average) menetapkan bekal Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Invariant complement kernel</strong></summary>

**Catatan:** Catatan unit Invariant complement kernel: contoh V=W⊕ker Pbar memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai Pbar equivariant; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai Pbar equivariant dan ker Pbar invariant pada unit Invariant complement kernel. Bukti capaian berupa menulis v=Pbar v+(v−Pbar v) disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai Pbar equivariant; • ker Pbar invariant; • menulis v=Pbar v+(v−Pbar v)
- **Definisi & notasi:** Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah P̄=Σ_g ρ(g)Pρ(g⁻¹)/|G|. Pertanyaan yang dijawab pada unit Invariant complement kernel: memakai Pbar equivariant. Notasi lokal: U=ker Pbar.
- **Rumus & prosedur:** 1) Equivariance memberi Pbarρgu=ρgPbaru=0,sehingga U invariant. Terapkan pada contoh kerja: V=W⊕ker Pbar; uji relasi v=Pbar dan catat asumsi yang dipakai. 2) v=Pbarv+(v−Pbarv) dengan irisan W∩U=0,maka jumlah langsung. Cocokkan jawaban dengan fokus unit: ker Pbar invariant; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi v=Pbar.
- **Contoh & latihan:** Contoh: V=W⊕ker Pbar. Untuk C2 acting swap coordinates, ambil W=span(1, 1), P=[[1, 0], [1, 0]]. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Image W, kernel span(1, −1), dan matrix commute dengan S. Penyelesaian: Equivariance memberi Pbarρgu=ρgPbaru=0,sehingga U invariant. Pemeriksaan: v=Pbarv+(v−Pbarv) dengan irisan W∩U=0,maka jumlah langsung. Latihan: menulis v=Pbar v+(v−Pbar v). Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** W invariant; Pbar equivariant retraction; ∣G∣ invertible dalam k pada konstruksinya. Batas khusus Invariant complement kernel: contoh V=W⊕ker Pbar menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-06A, B31-06B, B31-06C; Pemakai: B31-06E; Orientasi: Pada B31-06E (Kegagalan pembagian modular), pembaca perlu memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; bekal dari B31-06D ialah memakai Pbar equivariant. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-06D→B31-06E dipertahankan: target meminta memakai G=C2, k=F2, J=[[1, 1], [0, 1]], dan bekal memakai Pbar equivariant dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-06: B31-06D (Invariant complement kernel) menetapkan bekal Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Kegagalan pembagian modular</strong></summary>

**Catatan:** Catatan unit Kegagalan pembagian modular: contoh J²=I tetapi module bukan semisimple memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan kegagalan Maschke pada characteristic pembagi orde grup melalui modul Jordan konkret.
- **Poin bahasan:** • memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; • semua invariant complement ke span e1 akan membutuhkan second eigenvector; • eigenspace hanya span e1
- **Definisi & notasi:** Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah P̄=Σ_g ρ(g)Pρ(g⁻¹)/|G|. Pertanyaan yang dijawab pada unit Kegagalan pembagian modular: memakai G=C2, k=F2, J=[[1, 1], [0, 1]]. Notasi lokal: J:C2→GL2(F2).
- **Rumus & prosedur:** 1) Hitung(J−I)(x,y)=(y,0); kernel hanya span e1. Terapkan pada contoh kerja: J²=I tetapi module bukan semisimple; uji relasi G=C2 dan catat asumsi yang dipakai. 2) Invariant complement line harus fixed karena GL1(F2)={1},bertentangan dengan kernel tunggal. Cocokkan jawaban dengan fokus unit: semua invariant complement ke span e1 akan membutuhkan second eigenvector; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi G=C2.
- **Contoh & latihan:** Contoh: Di F2², J=[[1, 1], [0, 1]] memenuhi J²=I dan fixed vectors hanya span e1, sehingga tidak ada invariant complement bagi line tersebut. Latihan: Enumerasi tiga garis di F2² dan uji mana yang invariant, lalu hubungkan hasilnya dengan denominator ∣C2∣=0.
- **Batas & asumsi:** G=C2 dan k=F2; averaging dengan 1/2 tidak didefinisikan dan tidak dipakai. Batas khusus Kegagalan pembagian modular: contoh J²=I tetapi module bukan semisimple menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-03D, B31-06A, B31-06B, B31-06C, B31-06D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-06E tentang memakai G=C2, k=F2, J=[[1, 1], [0, 1]], subbab berikut B31-07A (Memilih submodule minimal) mengerjakan memilih nonzero invariant subspace berdimensi minimum; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-06E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 7: Maschke dan complete reducibility</strong></summary>

**Catatan:** Induksi dimensi menghasilkan finite direct sum irreducibles. Definisi Bab: G finite, char k tidak membagi∣G∣; irreducible berarti nonzero tanpa proper nonzero invariant subspace. Batas Bab: Complete reducibility bukan hasil untuk setiap algebra Lie.

<details>
<summary><strong>A. Memilih submodule minimal</strong></summary>

**Catatan:** Catatan unit Memilih submodule minimal: contoh Representasi nol adalah empty jumlah langsung,bukan irrep memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih nonzero invariant subspace berdimensi minimum; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu memilih invariant S dengan dimensi positif minimum dan memeriksa alasannya pada “Memilih submodule minimal”.
- **Poin bahasan:** • memilih nonzero invariant subspace berdimensi minimum; • ia irreducible; • memakai berhingga dimension
- **Definisi & notasi:** Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah langsung berhingga representasi tak tereduksi. Pertanyaan yang dijawab pada unit Memilih submodule minimal: memilih nonzero invariant subspace berdimensi minimum. Notasi lokal: S minimal nonzero invariant subspace.
- **Rumus & prosedur:** 1) Pilih invariant S dengan dimensi positif minimum. Terapkan pada contoh kerja: Representasi nol adalah empty jumlah langsung,bukan irrep; uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Proper nonzero invariant U⊂S akan lebih kecil,kontradiksi; jadi S irreducible. Cocokkan jawaban dengan fokus unit: ia irreducible; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Representasi nol adalah empty jumlah langsung,bukan irrep. Penyelesaian: Pilih invariant S dengan dimensi positif minimum. Pemeriksaan: Proper nonzero invariant U⊂S akan lebih kecil,kontradiksi; jadi S irreducible. Latihan: memakai berhingga dimension. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga, k medan nonmodular, representasi berdimensi hingga. Batas khusus Memilih submodule minimal: contoh Representasi nol adalah empty jumlah langsung,bukan irrep menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-07B, B31-07C, B31-07D; Orientasi: Pada B31-07B (Induksi dekomposisi), pembaca perlu mengambil complement Maschke; bekal dari B31-07A ialah memilih nonzero invariant subspace berdimensi minimum. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-07A→B31-07B dipertahankan: target meminta mengambil complement Maschke, dan bekal memilih nonzero invariant subspace berdimensi minimum dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-07: B31-07A (Memilih submodule minimal) menetapkan bekal Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Induksi dekomposisi</strong></summary>

**Catatan:** Catatan unit Induksi dekomposisi: contoh Tidak mengklaim summands embedded canonical memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil complement Maschke; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengambil complement Maschke dan dimension berkurang pada unit Induksi dekomposisi. Bukti capaian berupa mengulangi sampai irreducibles disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengambil complement Maschke; • dimension berkurang; • mengulangi sampai irreducibles
- **Definisi & notasi:** Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah langsung berhingga representasi tak tereduksi. Pertanyaan yang dijawab pada unit Induksi dekomposisi: mengambil complement Maschke. Notasi lokal: V nonzero, S irreducible summand.
- **Rumus & prosedur:** 1) Maschke menyediakan invariant U dengan V=S⊕U. Terapkan pada contoh kerja: Tidak mengklaim summands embedded canonical; uji relasi V=S⊕U dan catat asumsi yang dipakai. 2) Induksi dim U<dim V memberi berhingga decomposition; V=0 menjadi empty sum. Cocokkan jawaban dengan fokus unit: dimension berkurang; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi V=S⊕U.
- **Contoh & latihan:** Contoh: Tidak mengklaim summands embedded canonical. Permutation C³ S3 splits diagonal line dan sum-zero plane dengan projection all-ones/3. Dimensions1+2=3. Kernel projection invariant karena permutation menjaga coordinate sum, sebagai concrete Maschke complement. Penyelesaian: Maschke menyediakan invariant U dengan V=S⊕U. Pemeriksaan: Induksi dim U<dim V memberi berhingga decomposition; V=0 menjadi empty sum. Latihan: mengulangi sampai irreducibles. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** char k tidak membagi∣G∣ dan dim V berhingga. Batas khusus Induksi dekomposisi: contoh Tidak mengklaim summands embedded canonical menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-07A; Pemakai: B31-07C, B31-07D, B31-07E; Orientasi: Pada B31-07C (Semisimple quotient), pembaca perlu memakai dekomposisi V=W⊕U; bekal dari B31-07B ialah mengambil complement Maschke. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-07B→B31-07C dipertahankan: target meminta memakai dekomposisi V=W⊕U, dan bekal mengambil complement Maschke dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-07: B31-07B (Induksi dekomposisi) menetapkan bekal Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Semisimple quotient</strong></summary>

**Catatan:** Catatan unit Semisimple quotient: contoh Medan tetap nonmodular memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai dekomposisi V=W⊕U; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai dekomposisi V=W⊕U dan quotient V/W≅U pada unit Semisimple quotient. Bukti capaian berupa menurunkan semisimplicity disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai dekomposisi V=W⊕U; • quotient V/W≅U; • menurunkan semisimplicity
- **Definisi & notasi:** Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah langsung berhingga representasi tak tereduksi. Pertanyaan yang dijawab pada unit Semisimple quotient: memakai dekomposisi V=W⊕U. Notasi lokal: V=W⊕U equivariant.
- **Rumus & prosedur:** 1) Map U→V/W,u↦u+W injective karena irisan0. Terapkan pada contoh kerja: Medan tetap nonmodular; uji relasi V=W⊕U dan catat asumsi yang dipakai. 2) Onto karena setiap v=w+u,dan aksi preserved; quotient isomorphic U. Cocokkan jawaban dengan fokus unit: quotient V/W≅U; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi V=W⊕U.
- **Contoh & latihan:** Contoh: Medan tetap nonmodular. Permutation C³ S3 splits diagonal line dan sum-zero plane dengan projection all-ones/3. Dimensions1+2=3. Kernel projection invariant karena permutation menjaga coordinate sum, sebagai concrete Maschke complement. Penyelesaian: Map U→V/W,u↦u+W injective karena irisan0. Pemeriksaan: Onto karena setiap v=w+u,dan aksi preserved; quotient isomorphic U. Latihan: menurunkan semisimplicity. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** Nonmodular Maschke memberi invariant complement, tidak hanya complement linear. Batas khusus Semisimple quotient: contoh Medan tetap nonmodular menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-07A, B31-07B; Pemakai: B31-07D, B31-07E; Orientasi: Pada B31-07D (Isotypic components), pembaca perlu mengelompokkan semua copies satu irrep; bekal dari B31-07C ialah memakai dekomposisi V=W⊕U. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-07C→B31-07D dipertahankan: target meminta mengelompokkan semua copies satu irrep, dan bekal memakai dekomposisi V=W⊕U dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-07: B31-07C (Semisimple quotient) menetapkan bekal Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Isotypic components</strong></summary>

**Catatan:** Catatan unit Isotypic components: contoh Dua trivial lines dalam C² tidak punya pemisahan garis kanonik memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengelompokkan semua copies satu irrep; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mengelompokkan seluruh summands equivalent Vi menjadi sum isotypic V[i] dan memeriksa alasannya pada “Isotypic components”.
- **Poin bahasan:** • mengelompokkan semua copies satu irrep; • sum submodule terdefinisi; • membedakan component canonical dan basis copies
- **Definisi & notasi:** Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah langsung berhingga representasi tak tereduksi. Pertanyaan yang dijawab pada unit Isotypic components: mengelompokkan semua copies satu irrep. Notasi lokal: Vi irreps pairwise nonisomorphic.
- **Rumus & prosedur:** 1) Kelompokkan seluruh summands equivalent Vi menjadi sum isotypic V[i]. Terapkan pada contoh kerja: Dua trivial lines dalam C² tidak punya pemisahan garis kanonik; uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Schur membuat setiap equivariant map menghormati jenis,meskipun pilihan individual copies tidak canonical. Cocokkan jawaban dengan fokus unit: sum submodule terdefinisi; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Dua trivial lines dalam C² tidak punya pemisahan garis kanonik. Penyelesaian: Kelompokkan seluruh summands equivalent Vi menjadi sum isotypic V[i]. Pemeriksaan: Schur membuat setiap equivariant map menghormati jenis,meskipun pilihan individual copies tidak canonical. Latihan: membedakan component canonical dan basis copies. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** k=C untuk scalar Schur dan ordinary isotypic interpretation. Batas khusus Isotypic components: contoh Dua trivial lines dalam C² tidak punya pemisahan garis kanonik menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-03C, B31-07A, B31-07B, B31-07C; Pemakai: B31-19E; Orientasi: Pada B31-19E (Multiplicity versus rank projector), pembaca perlu rank Pi=mi di; bekal dari B31-07D ialah mengelompokkan semua copies satu irrep. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-07D→B31-19E dipertahankan: target meminta rank Pi=mi di, dan bekal mengelompokkan semua copies satu irrep dipakai dalam alasan review: Kartu lintas-bab menyatakan: Projector central memproyeksi ke isotypic component, bukan satu chosen irreducible copy. Sumber B31-07D (Isotypic components) membahas • mengelompokkan semua copies satu irrep; •…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Counterexample comparison Lie</strong></summary>

**Catatan:** Catatan unit Counterexample comparison Lie: contoh Tidak memindahkan averaging grup berhingga ke semua Lie representations memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan dan mencatat alasan Maschke tidak berlaku pada unit Counterexample comparison Lie. Bukti capaian berupa memisahkan hypotheses disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan; • mencatat alasan Maschke tidak berlaku; • memisahkan hypotheses
- **Definisi & notasi:** Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah langsung berhingga representasi tak tereduksi. Pertanyaan yang dijawab pada unit Counterexample comparison Lie: membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan. Notasi lokal: Jordan modules untuk grup/Lie.
- **Rumus & prosedur:** 1) Pada C2/F2,average tidak terdefinisi dan Jordan block tidak split. Terapkan pada contoh kerja: Tidak memindahkan averaging grup berhingga ke semua Lie representations; uji relasi ρ([x,y])=[ρ(x),ρ(y)] dan catat asumsi yang dipakai. 2) Pada Lie line/C,tidak ada averaging grup berhingga yang memaksa splitting; kedua failures punya hypotheses berbeda. Cocokkan jawaban dengan fokus unit: mencatat alasan Maschke tidak berlaku; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ([x,y])=[ρ(x),ρ(y)].
- **Contoh & latihan:** Contoh: Tidak memindahkan averaging grup berhingga ke semua Lie representations. Penyelesaian: Pada C2/F2,average tidak terdefinisi dan Jordan block tidak split. Pemeriksaan: Pada Lie line/C,tidak ada averaging grup berhingga yang memaksa splitting; kedua failures punya hypotheses berbeda. Latihan: memisahkan hypotheses. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** Bedakan C2/F2 dari Aljabar Lie berdimensi1 atas C; bukan ordinary Maschke. Batas khusus Counterexample comparison Lie: contoh Tidak memindahkan averaging grup berhingga ke semua Lie representations menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B30-15E, B31-07B, B31-07C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-07E tentang membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan, subbab berikut B31-08A (Nonzero intertwiner irrep) mengerjakan kernel invariant dan tidak seluruh V; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-07E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 8: Lemma Schur</strong></summary>

**Catatan:** Irreducibility memberi division endomorphisms, algebraically closed memberi scalars. Definisi Bab: V, W irreducible finite-dimensional complex representations; T∈HomG(V, W). Batas Bab: Scalar conclusion membutuhkan C atau field algebraically closed.

<details>
<summary><strong>A. Nonzero intertwiner irrep</strong></summary>

**Catatan:** Catatan unit Nonzero intertwiner irrep: Dua nonisomorphic irreps punya Hom0. Gunakan ilustrasi tersebut untuk kernel invariant dan tidak seluruh V; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat kernel invariant dan tidak seluruh V dan image nonzero invariant pada unit Nonzero intertwiner irrep. Bukti capaian berupa memperoleh bijective T disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • kernel invariant dan tidak seluruh V; • image nonzero invariant; • memperoleh bijective T
- **Definisi & notasi:** Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner; kesimpulan skalar untuk endomorfisme memakai bahwa C tertutup secara aljabar. Pertanyaan yang dijawab pada unit Nonzero intertwiner irrep: kernel invariant dan tidak seluruh V. Notasi lokal: T:V→W nonzero antara irreps.
- **Rumus & prosedur:** 1) Kernel invariant tidak mungkin V, maka0. Terapkan pada contoh kerja: kernel invariant dan tidak seluruh V; image nonzero invariant; memperoleh bijective T; uji relasi T:V→W dan catat asumsi yang dipakai. 2) Image invariant nonzero harus W; T bijective. Cocokkan jawaban dengan fokus unit: image nonzero invariant; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi T:V→W.
- **Contoh & latihan:** Contoh: Dua nonisomorphic irreps punya Hom0. Pada representation1⊕sign C2, commutant diagonal matrices dimension2. Pada standard S3, commuting dengan R dan S memberi scalar matrices dimension1. Bandingkan intertwiner tak nol types berbeda, yang harus0. Penyelesaian: Kernel invariant tidak mungkin V, maka0. Pemeriksaan: Image invariant nonzero harus W; T bijective. Latihan: memperoleh bijective T. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Nonzero intertwiner irrep: Dua nonisomorphic irreps punya Hom0. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-08B, B31-08C, B31-08D, B31-08E; Orientasi: Pada B31-08B (Endomorphism irrep scalar), pembaca perlu memilih eigenvalue λ∈C; bekal dari B31-08A ialah kernel invariant dan tidak seluruh V. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-08A→B31-08B dipertahankan: target meminta memilih eigenvalue λ∈C, dan bekal kernel invariant dan tidak seluruh V dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-08: B31-08A (Nonzero intertwiner irrep) menetapkan bekal Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Endomorphism irrep scalar</strong></summary>

**Catatan:** Catatan unit Endomorphism irrep scalar: contoh EndG(V)=C I memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih eigenvalue λ∈C; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memilih eigenvalue λ∈C dan T−λI singular intertwiner pada unit Endomorphism irrep scalar. Bukti capaian berupa Schur pertama memaksanya zero disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memilih eigenvalue λ∈C; • T−λI singular intertwiner; • Schur pertama memaksanya zero
- **Definisi & notasi:** Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner; kesimpulan skalar untuk endomorfisme memakai bahwa C tertutup secara aljabar. Pertanyaan yang dijawab pada unit Endomorphism irrep scalar: memilih eigenvalue λ∈C. Notasi lokal: T∈EndG(V), λ eigenvalue di C.
- **Rumus & prosedur:** 1) T−λI equivariant dan singular. Terapkan pada contoh kerja: EndG(V)=C I; uji relasi λ∈C dan catat asumsi yang dipakai. 2) Schur intertwiner tak nol harus bijective; singular memaksa T−λI=0,sehingga T scalar. Cocokkan jawaban dengan fokus unit: T−λI singular intertwiner; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi λ∈C.
- **Contoh & latihan:** Contoh: EndG(V)=C I. Pada representation1⊕sign C2, commutant diagonal matrices dimension2. Pada standard S3, commuting dengan R dan S memberi scalar matrices dimension1. Bandingkan intertwiner tak nol types berbeda, yang harus0. Penyelesaian: T−λI equivariant dan singular. Pemeriksaan: Schur intertwiner tak nol harus bijective; singular memaksa T−λI=0,sehingga T scalar. Latihan: Schur pertama memaksanya zero. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Endomorphism irrep scalar: contoh EndG(V)=C I menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-08A; Pemakai: B31-08C, B31-08D, B31-08E; Orientasi: Pada B31-08C (Hom equivalent irreps), pembaca perlu memilih fixed isomorphism S; bekal dari B31-08B ialah memilih eigenvalue λ∈C. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-08B→B31-08C dipertahankan: target meminta memilih fixed isomorphism S, dan bekal memilih eigenvalue λ∈C dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-08: B31-08B (Endomorphism irrep scalar) menetapkan bekal Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Hom equivalent irreps</strong></summary>

**Catatan:** Catatan unit Hom equivalent irreps: contoh Tidak menyatakan ada canonical isomorphism memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih fixed isomorphism S; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memilih fixed isomorphism S dan S⁻¹T scalar pada unit Hom equivalent irreps. Bukti capaian berupa memperoleh dim Hom=1 disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memilih fixed isomorphism S; • S⁻¹T scalar; • memperoleh dim Hom=1
- **Definisi & notasi:** Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner; kesimpulan skalar untuk endomorfisme memakai bahwa C tertutup secara aljabar. Pertanyaan yang dijawab pada unit Hom equivalent irreps: memilih fixed isomorphism S. Notasi lokal: S:V→W fixed isomorphism irreps.
- **Rumus & prosedur:** 1) S⁻¹T∈EndG(V)=CI. Terapkan pada contoh kerja: Tidak menyatakan ada canonical isomorphism; uji relasi Hom=1 dan catat asumsi yang dipakai. 2) Jadi T=cS untuk unique c,memberi dim HomG(V,W)=1. Cocokkan jawaban dengan fokus unit: S⁻¹T scalar; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Hom=1.
- **Contoh & latihan:** Contoh: Tidak menyatakan ada canonical isomorphism. Pada representation1⊕sign C2, commutant diagonal matrices dimension2. Pada standard S3, commuting dengan R dan S memberi scalar matrices dimension1. Bandingkan intertwiner tak nol types berbeda, yang harus0. Penyelesaian: S⁻¹T∈EndG(V)=CI. Pemeriksaan: Jadi T=cS untuk unique c,memberi dim HomG(V,W)=1. Latihan: memperoleh dim Hom=1. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Hom equivalent irreps: contoh Tidak menyatakan ada canonical isomorphism menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-08A, B31-08B; Pemakai: B31-08E; Orientasi: Pada B31-08E (Commutant reducible), pembaca perlu memakai decomposition copiesVi^mi; bekal dari B31-08C ialah memilih fixed isomorphism S. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-08C→B31-08E dipertahankan: target meminta memakai decomposition copiesVi^mi, dan bekal memilih fixed isomorphism S dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-08: B31-08C (Hom equivalent irreps) menetapkan bekal Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Batas field real</strong></summary>

**Catatan:** Catatan unit Batas field real: contoh Rotation120° punya tidak ada invariant real line memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil C3 rotations pada R²; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengambil C3 rotations pada R² dan commuting complex structure memberi nonscalar endomorphism pada unit Batas field real. Bukti capaian berupa menunjukkan scalar theorem gagal atas R disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengambil C3 rotations pada R²; • commuting complex structure memberi nonscalar endomorphism; • menunjukkan scalar theorem gagal atas R
- **Definisi & notasi:** Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner; kesimpulan skalar untuk endomorfisme memakai bahwa C tertutup secara aljabar. Pertanyaan yang dijawab pada unit Batas field real: mengambil C3 rotations pada R². Notasi lokal: R rotation120° pada R².
- **Rumus & prosedur:** 1) R minimal polynomial X²+X+1 tidak punya real root,sehingga representation real irreducible. Terapkan pada contoh kerja: Rotation120° punya tidak ada invariant real line; uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Complex structure J commute dengan R tetapi bukan scalar real; scalar Schur tidak berlaku. Cocokkan jawaban dengan fokus unit: commuting complex structure memberi nonscalar endomorphism; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Rotation120° punya tidak ada invariant real line. Penyelesaian: R minimal polynomial X²+X+1 tidak punya real root,sehingga representation real irreducible. Pemeriksaan: Complex structure J commute dengan R tetapi bukan scalar real; scalar Schur tidak berlaku. Latihan: menunjukkan scalar theorem gagal atas R. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** k=R, G=C3; algebraically closed hypothesis sengaja tidak dipenuhi. Batas khusus Batas field real: contoh Rotation120° punya tidak ada invariant real line menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-08A, B31-08B; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-08D tentang mengambil C3 rotations pada R², subbab berikut B31-08E (Commutant reducible) mengerjakan memakai decomposition copiesVi^mi; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-08D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

<details>
<summary><strong>E. Commutant reducible</strong></summary>

**Catatan:** Catatan unit Commutant reducible: contoh Untuk trivial⊕trivial,commutant M2(C) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai decomposition copiesVi^mi; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung commutant representasi reducible dengan mengelompokkan salinan irrep yang setipe.
- **Poin bahasan:** • memakai decomposition copiesVi^mi; • Schur membuat off-type blocks nol dan same-type scalar blocks; • memperoleh∏M_mi(C)
- **Definisi & notasi:** Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner; kesimpulan skalar untuk endomorfisme memakai bahwa C tertutup secara aljabar. Pertanyaan yang dijawab pada unit Commutant reducible: memakai decomposition copiesVi^mi. Notasi lokal: V=⊕i Vi^mi.
- **Rumus & prosedur:** 1) Matrix blocks T_ij intertwine tiap copy; Schur membuat blocks antar types nol. Terapkan pada contoh kerja: Untuk trivial⊕trivial,commutant M2(C); uji relasi V=⊕i dan catat asumsi yang dipakai. 2) Blocks sesama type scalar,memberi EndG(V)≅∏i M_mi(C). Cocokkan jawaban dengan fokus unit: Schur membuat off-type blocks nol dan same-type scalar blocks; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi V=⊕i.
- **Contoh & latihan:** Contoh: Pada dua salinan trivial C2, semua T∈M2(C) mengintertwine sehingga dim EndG=4, berbeda dari trivial⊕sign yang commutant-nya berdimensi 2. Latihan: Hitung dimensi EndG untuk tiga salinan trivial dan bandingkan dengan jumlah kuadrat multiplisitas.
- **Batas & asumsi:** Representasi berdimensi hingga semisederhana atas C; pernyataan scalar Schur hanya untuk satu irrep. Batas khusus Commutant reducible: contoh Untuk trivial⊕trivial,commutant M2(C) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-02E, B31-08A, B31-08B, B31-08C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-08E tentang memakai decomposition copiesVi^mi, subbab berikut B31-09A (Trace basis-independent) mengerjakan memakai tr(P⁻¹AP)=tr A; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-08E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 9: Karakter sebagai class function</strong></summary>

**Catatan:** Trace menghapus basis, namun class order dan sizes tetap data wajib. Definisi Bab: χV(g)=trρg; S3 kelas(e), (12), (123) dengan sizes1, 3, 2. Batas Bab: Ordinary complex characters; bukan Brauer characters.

<details>
<summary><strong>A. Trace basis-independent</strong></summary>

**Catatan:** Catatan unit Trace basis-independent: contoh Karakter tidak mencatat pilihan basis memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai tr(P⁻¹AP)=tr A; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mengganti basis oleh P dan gunakan tr(P⁻¹AP)=tr(APP⁻¹) dan memeriksa alasannya pada “Trace basis-independent”.
- **Poin bahasan:** • memakai tr(P⁻¹AP)=tr A; • menurunkan invariant equivalence; • memakai matrix trace cyclicity
- **Definisi & notasi:** Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang dipakai ialah (e), (12), (123), berukuran 1,3,2. Pertanyaan yang dijawab pada unit Trace basis-independent: memakai tr(P⁻¹AP)=tr A. Notasi lokal: χρ(g)=trρg.
- **Rumus & prosedur:** 1) Ganti basis oleh P dan gunakan tr(P⁻¹AP)=tr(APP⁻¹). Terapkan pada contoh kerja: Karakter tidak mencatat pilihan basis; uji relasi tr(P⁻¹AP)=tr dan catat asumsi yang dipakai. 2) Hasil tr A,menunjukkan character tidak berubah basis. Cocokkan jawaban dengan fokus unit: menurunkan invariant equivalence; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi tr(P⁻¹AP)=tr.
- **Contoh & latihan:** Contoh: Karakter tidak mencatat pilihan basis. Classes S3 berukuran1, 3, 2. Standard trace row(2, 0, −1), permutation row(3, 1, 0), dan trivial row(1, 1, 1). Subtraction permutation−trivial menghasilkan standard; identity values mencocokkan dimensions. Penyelesaian: Ganti basis oleh P dan gunakan tr(P⁻¹AP)=tr(APP⁻¹). Pemeriksaan: Hasil tr A,menunjukkan character tidak berubah basis. Latihan: memakai matrix trace cyclicity. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Trace basis-independent: contoh Karakter tidak mencatat pilihan basis menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-09B, B31-09C, B31-09D, B31-09E; Orientasi: Pada B31-09B (Conjugacy invariance), pembaca perlu menulis ρ(hgh⁻¹)=ρhρgρh⁻¹; bekal dari B31-09A ialah memakai tr(P⁻¹AP)=tr A. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-09A→B31-09B dipertahankan: target meminta menulis ρ(hgh⁻¹)=ρhρgρh⁻¹, dan bekal memakai tr(P⁻¹AP)=tr A dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-09: B31-09A (Trace basis-independent) menetapkan bekal Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Conjugacy invariance</strong></summary>

**Catatan:** Catatan unit Conjugacy invariance: contoh Pada S3 cukup tiga values dengan class labels memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis ρ(hgh⁻¹)=ρhρgρh⁻¹; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menulis ρ(hgh⁻¹)=ρhρgρh⁻¹ dan trace sama pada unit Conjugacy invariance. Bukti capaian berupa memperoleh fungsi kelas disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menulis ρ(hgh⁻¹)=ρhρgρh⁻¹; • trace sama; • memperoleh fungsi kelas
- **Definisi & notasi:** Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang dipakai ialah (e), (12), (123), berukuran 1,3,2. Pertanyaan yang dijawab pada unit Conjugacy invariance: menulis ρ(hgh⁻¹)=ρhρgρh⁻¹. Notasi lokal: χ(hgh⁻¹).
- **Rumus & prosedur:** 1) Homomorphism menulis image sebagaiρhρgρh⁻¹. Terapkan pada contoh kerja: Pada S3 cukup tiga values dengan class labels; uji relasi ρ(hgh⁻¹)=ρhρgρh⁻¹ dan catat asumsi yang dipakai. 2) Cyclic trace mereduksi ke trρg,sehingga χ fungsi kelas. Cocokkan jawaban dengan fokus unit: trace sama; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(hgh⁻¹)=ρhρgρh⁻¹.
- **Contoh & latihan:** Contoh: Pada S3 cukup tiga values dengan class labels. Penyelesaian: Homomorphism menulis image sebagaiρhρgρh⁻¹. Pemeriksaan: Cyclic trace mereduksi ke trρg,sehingga χ fungsi kelas. Latihan: memperoleh fungsi kelas. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Conjugacy invariance: contoh Pada S3 cukup tiga values dengan class labels menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-09A; Pemakai: B31-09C, B31-09D; Orientasi: Pada B31-09C (Karakter direct sum), pembaca perlu memakai trace block diagonal; bekal dari B31-09B ialah menulis ρ(hgh⁻¹)=ρhρgρh⁻¹. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-09B→B31-09C dipertahankan: target meminta memakai trace block diagonal, dan bekal menulis ρ(hgh⁻¹)=ρhρgρh⁻¹ dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-09: B31-09B (Conjugacy invariance) menetapkan bekal Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Karakter direct sum</strong></summary>

**Catatan:** Catatan unit Karakter direct sum: contoh Permutation S3 character(3,1,0) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai trace block diagonal; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai trace block diagonal dan memperolehχ_(V⊕W)=χV+χW pada unit Karakter direct sum. Bukti capaian berupa degree χ(1)=dim V disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai trace block diagonal; • memperolehχ_(V⊕W)=χV+χW; • degree χ(1)=dim V
- **Definisi & notasi:** Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang dipakai ialah (e), (12), (123), berukuran 1,3,2. Pertanyaan yang dijawab pada unit Karakter direct sum: memakai trace block diagonal. Notasi lokal: χ_(V⊕W) dan χ(1).
- **Rumus & prosedur:** 1) Trace block diagonal ialah jumlah traces kedua blocks. Terapkan pada contoh kerja: Permutation S3 character(3,1,0); uji relasi memperolehχ_(V⊕W)=χV+χW dan catat asumsi yang dipakai. 2) Pada identity,tr I=dim V; untuk permutation S3 trace adalah jumlah fixed points. Cocokkan jawaban dengan fokus unit: memperolehχ_(V⊕W)=χV+χW; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi memperolehχ_(V⊕W)=χV+χW.
- **Contoh & latihan:** Contoh: Permutation S3 character(3, 1, 0). Classes S3 berukuran1, 3, 2. Standard trace row(2, 0, −1), permutation row(3, 1, 0), dan trivial row(1, 1, 1). Subtraction permutation−trivial menghasilkan standard; identity values mencocokkan dimensions. Penyelesaian: Trace block diagonal ialah jumlah traces kedua blocks. Pemeriksaan: Pada identity,tr I=dim V; untuk permutation S3 trace adalah jumlah fixed points. Latihan: degree χ(1)=dim V. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Karakter direct sum: contoh Permutation S3 character(3,1,0) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-09A, B31-09B; Pemakai: B31-09D, B31-09E; Orientasi: Pada B31-09D (Karakter tensor dan dual), pembaca perlu memakai trace Kronecker product; bekal dari B31-09C ialah memakai trace block diagonal. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-09C→B31-09D dipertahankan: target meminta memakai trace Kronecker product, dan bekal memakai trace block diagonal dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-09: B31-09C (Karakter direct sum) menetapkan bekal Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang dipakai…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Karakter tensor dan dual</strong></summary>

**Catatan:** Catatan unit Karakter tensor dan dual: contoh Standard S3(2,0,−1) tensor sign tetap sama memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai trace Kronecker product; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai trace Kronecker product dan χtensor=χVχW pada unit Karakter tensor dan dual. Bukti capaian berupa dual character conjugate karena berorde hingga disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai trace Kronecker product; • χtensor=χVχW; • dual character conjugate karena berorde hingga
- **Definisi & notasi:** Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang dipakai ialah (e), (12), (123), berukuran 1,3,2. Pertanyaan yang dijawab pada unit Karakter tensor dan dual: memakai trace Kronecker product. Notasi lokal: χtensor dan χdual.
- **Rumus & prosedur:** 1) Trace A⊗B=Σij AiiBjj=tr A tr B. Terapkan pada contoh kerja: Standard S3(2,0,−1) tensor sign tetap sama; uji relasi χtensor=χVχW dan catat asumsi yang dipakai. 2) Dual invers transpose memberi tr A⁻¹=conj tr A pada berhingga-order complex matrices. Cocokkan jawaban dengan fokus unit: χtensor=χVχW; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi χtensor=χVχW.
- **Contoh & latihan:** Contoh: Standard S3(2,0,−1) tensor sign tetap sama. Penyelesaian: Trace A⊗B=Σij AiiBjj=tr A tr B. Pemeriksaan: Dual invers transpose memberi tr A⁻¹=conj tr A pada berhingga-order complex matrices. Latihan: dual character conjugate karena berorde hingga. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Karakter tensor dan dual: contoh Standard S3(2,0,−1) tensor sign tetap sama menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B29-08D, B31-04D, B31-09A, B31-09B, B31-09C; Pemakai: B31-09E; Orientasi: Pada B31-09E (Character bukan vector eigenbasis), pembaca perlu membedakan trace values dan eigenvectors; bekal dari B31-09D ialah memakai trace Kronecker product. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-09D→B31-09E dipertahankan: target meminta membedakan trace values dan eigenvectors, dan bekal memakai trace Kronecker product dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-09: B31-09D (Karakter tensor dan dual) menetapkan bekal Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Character bukan vector eigenbasis</strong></summary>

**Catatan:** Catatan unit Character bukan vector eigenbasis: contoh Claim karakter menentukan representation ditunda sampai orthogonality memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan trace values dan eigenvectors; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu memilih A dan P⁻¹AP dengan P tak trivial; traces sama tetapi coordinate eigenvectors berubah dan memeriksa alasannya pada “Character bukan vector eigenbasis”.
- **Poin bahasan:** • membedakan trace values dan eigenvectors; • memberi dua matrices conjugate dengan basis berbeda; • menyebut berhingga complex equivalence theorem belum dibuktikan
- **Definisi & notasi:** Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang dipakai ialah (e), (12), (123), berukuran 1,3,2. Pertanyaan yang dijawab pada unit Character bukan vector eigenbasis: membedakan trace values dan eigenvectors. Notasi lokal: Trace versus eigenvectors.
- **Rumus & prosedur:** 1) Ambil A dan P⁻¹AP dengan P tak trivial; traces sama tetapi coordinate eigenvectors berubah. Terapkan pada contoh kerja: Claim karakter menentukan representation ditunda sampai orthogonality; uji relasi χ(g)=tr ρ(g) dan catat asumsi yang dipakai. 2) Jadi character bukan daftar eigenvectors; equivalence ditentukan setelah multiplicity theorem. Cocokkan jawaban dengan fokus unit: memberi dua matrices conjugate dengan basis berbeda; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi χ(g)=tr ρ(g).
- **Contoh & latihan:** Contoh: Claim karakter menentukan representation ditunda sampai orthogonality. Penyelesaian: Ambil A dan P⁻¹AP dengan P tak trivial; traces sama tetapi coordinate eigenvectors berubah. Pemeriksaan: Jadi character bukan daftar eigenvectors; equivalence ditentukan setelah multiplicity theorem. Latihan: menyebut berhingga complex equivalence theorem belum dibuktikan. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Character bukan vector eigenbasis: contoh Claim karakter menentukan representation ditunda sampai orthogonality menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-09A, B31-09C, B31-09D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-09E tentang membedakan trace values dan eigenvectors, subbab berikut B31-10A (Weighted sum) mengerjakan mengelompokkan sum per conjugacy class; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-09E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 10: Inner product dan Hom averaging</strong></summary>

**Catatan:** Inner product karakter muncul sebagai trace projector pada Hom. Definisi Bab: 〈χ, ψ〉=Σg conjχ(g)ψ(g)/∣G∣=Σkelas size(C)conjχ(c)ψ(c)/∣G∣. Batas Bab: C, finite dimension; bobot kelas tidak boleh dihapus.

<details>
<summary><strong>A. Weighted sum</strong></summary>

**Catatan:** Catatan unit Weighted sum: contoh Untuk S3 weights(1,3,2)/6 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengelompokkan sum per conjugacy class; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung hasil kali dalam karakter dengan bobot kelas konjugasi yang tepat.
- **Poin bahasan:** • mengelompokkan sum per conjugacy class; • memakai fungsi kelas; • menentukan urutan rows
- **Definisi & notasi:** Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap kelas. Pertanyaan yang dijawab pada unit Weighted sum: mengelompokkan sum per conjugacy class. Notasi lokal: 〈χ, ψ〉=Σg conjχ(g)ψ(g)/∣G∣.
- **Rumus & prosedur:** 1) Pecah G menjadi disjoint conjugacy classes. Terapkan pada contoh kerja: Untuk S3 weights(1,3,2)/6; uji relasi ψ〉=Σg dan catat asumsi yang dipakai. 2) Fungsi kelas constant pada tiap class,sehingga kontribusi class C ialah size(C)conjχ(c)ψ(c). Cocokkan jawaban dengan fokus unit: memakai fungsi kelas; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ψ〉=Σg.
- **Contoh & latihan:** Contoh: Pada kelas S3 berukuran 1, 3, 2, pasangan karakter trivial dengan standar adalah (2+3·0+2·(−1))/6=0. Latihan: Hitung norm berbobot karakter permutasi (3, 1, 0) dan tentukan apakah ia irreducible berdasarkan hasilnya.
- **Batas & asumsi:** Urutan kelas identitas, transposisi, siklus tiga dan ukurannya 1, 3, 2 harus dipasangkan konsisten. Batas khusus Weighted sum: contoh Untuk S3 weights(1,3,2)/6 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-10B, B31-10C, B31-10D, B31-10E; Orientasi: Pada B31-10B (Character Hom), pembaca perlu memakai Hom≅V*⊗W; bekal dari B31-10A ialah mengelompokkan sum per conjugacy class. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10A→B31-10B dipertahankan: target meminta memakai Hom≅V*⊗W, dan bekal mengelompokkan sum per conjugacy class dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-10: B31-10A (Weighted sum) menetapkan bekal Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Character Hom</strong></summary>

**Catatan:** Catatan unit Character Hom: contoh Hom invariants adalah intertwiner space memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai Hom≅V*⊗W; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan karakter ruang Hom sebagai hasil kali karakter dual domain dan karakter kodomain.
- **Poin bahasan:** • memakai Hom≅V*⊗W; • memperolehχHom(g)=conjχV(g)χW(g); • menerapkan trace average
- **Definisi & notasi:** Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap kelas. Pertanyaan yang dijawab pada unit Character Hom: memakai Hom≅V*⊗W. Notasi lokal: Hom(V, W)≅V*⊗W.
- **Rumus & prosedur:** 1) Character aksi Hom ialahχV(g⁻¹)χW(g). Terapkan pada contoh kerja: Hom invariants adalah intertwiner space; uji relasi memperolehχHom(g)=conjχV(g)χW(g) dan catat asumsi yang dipakai. 2) Atas C,χV(g⁻¹)=conjχV(g),memberi integrand hasil kali dalam. Cocokkan jawaban dengan fokus unit: memperolehχHom(g)=conjχV(g)χW(g); pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi memperolehχHom(g)=conjχV(g)χW(g).
- **Contoh & latihan:** Contoh: Untuk V=trivial dan W=standar S3, karakter Hom(V, W) sama dengan (2, 0, −1) karena χV(g⁻¹)=1 pada setiap kelas. Latihan: Ambil V=W=standar, hitung karakter Hom pada transposisi dan siklus tiga dari hasil kali karakter dual.
- **Batas & asumsi:** V, W kompleks berdimensi hingga dan G berhingga; konjugasi karakter domain menggunakan orde berhingga. Batas khusus Character Hom: contoh Hom invariants adalah intertwiner space menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-10A; Pemakai: B31-10C, B31-10D, B31-10E; Orientasi: Pada B31-10C (Trace projector), pembaca perlu memakai E²=E sehingga eigenvalues0, 1; bekal dari B31-10B ialah memakai Hom≅V*⊗W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10B→B31-10C dipertahankan: target meminta memakai E²=E sehingga eigenvalues0, 1, dan bekal memakai Hom≅V*⊗W dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-10: B31-10B (Character Hom) menetapkan bekal Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Trace projector</strong></summary>

**Catatan:** Catatan unit Trace projector: contoh Equality integers sebagai bilangan kompleks,tidak cuma modulo p memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai E²=E sehingga eigenvalues0, 1; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan trace proyektor perataan sama dengan dimensi ruang intertwiner tanpa memakai daftar irreps lengkap.
- **Poin bahasan:** • memakai E²=E sehingga eigenvalues0, 1; • trace E=rank E; • memperoleh〈χV, χW〉=dim HomG(V, W)
- **Definisi & notasi:** Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap kelas. Pertanyaan yang dijawab pada unit Trace projector: memakai E²=E sehingga eigenvalues0, 1. Notasi lokal: EH average di Hom.
- **Rumus & prosedur:** 1) EH²=EH sehingga Hom=Im EH⊕ker EH,diagonal eigenvalues1,0. Terapkan pada contoh kerja: Equality integers sebagai bilangan kompleks,tidak cuma modulo p; uji relasi E²=E dan catat asumsi yang dipakai. 2) Trace EH=rank EH=dim HomG(V,W); gunakan linearitas trace untuk character sum. Cocokkan jawaban dengan fokus unit: trace E=rank E; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi E²=E.
- **Contoh & latihan:** Contoh: Untuk C2 pada V=trivial⊕sign, perataan konjugasi T↦(T+STS)/2 mematikan entri luar diagonal dan menyisakan ruang HomG berdimensi 2. Latihan: Susun matriks operator perataan pada basis E11, E12, E21, E22 dan hitung trace serta rank-nya.
- **Batas & asumsi:** G berhingga dan medan C; E adalah operator pada ruang Hom, bukan matriks T yang sedang dirata-ratakan. Batas khusus Trace projector: contoh Equality integers sebagai bilangan kompleks,tidak cuma modulo p menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-10A, B31-10B; Pemakai: B31-10D, B31-10E; Orientasi: Pada B31-10D (Norm karakter), pembaca perlu mengkhususkan V=W; bekal dari B31-10C ialah memakai E²=E sehingga eigenvalues0, 1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10C→B31-10D dipertahankan: target meminta mengkhususkan V=W, dan bekal memakai E²=E sehingga eigenvalues0, 1 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-10: B31-10C (Trace projector) menetapkan bekal Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Norm karakter</strong></summary>

**Catatan:** Catatan unit Norm karakter: contoh Trivial⊕sign C2 norm²2,irrep norm²1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengkhususkan V=W; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mengaitkan norm karakter dengan dimensi aljabar endomorfisme dan mendeteksi representasi yang belum irreducible.
- **Poin bahasan:** • mengkhususkan V=W; • memperoleh dim EndG(V); • menguji irrep dan reducible
- **Definisi & notasi:** Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap kelas. Pertanyaan yang dijawab pada unit Norm karakter: mengkhususkan V=W. Notasi lokal: 〈χV, χV〉.
- **Rumus & prosedur:** 1) Hom trace formula memberi dim EndG(V). Terapkan pada contoh kerja: Trivial⊕sign C2 norm²2,irrep norm²1; uji relasi V=W dan catat asumsi yang dipakai. 2) Untuk trivial⊕sign C2,commutant diagonal dimension2; untuk irrep dimension1 oleh Schur. Cocokkan jawaban dengan fokus unit: memperoleh dim EndG(V); pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi V=W.
- **Contoh & latihan:** Contoh: Karakter trivial⊕sign C2 bernilai (2, 0), sehingga norm kuadratnya (4+0)/2=2, sesuai dua parameter diagonal di commutant. Latihan: Hitung norm karakter dua salinan trivial, lalu bandingkan dengan dimensi aljabar matriks dua kali dua.
- **Batas & asumsi:** Penafsiran melalui multiplisitas dipakai setelah semisimplicity tersedia; V bukan ruang nol pada kriteria norm satu. Batas khusus Norm karakter: contoh Trivial⊕sign C2 norm²2,irrep norm²1 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-10A, B31-10B, B31-10C; Pemakai: B31-11D; Orientasi: Pada B31-11D (Irreducibility norm criterion), pembaca perlu memakai Σmi² untuk norm²; bekal dari B31-10D ialah mengkhususkan V=W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10D→B31-11D dipertahankan: target meminta memakai Σmi² untuk norm², dan bekal mengkhususkan V=W dipakai dalam alasan review: Kartu lintas-bab menyatakan: Norm squared character sama dimension commutant sebelum norm1 criterion dipakai. Sumber B31-10D (Norm karakter) membahas • mengkhususkan V=W; • memperoleh dim EndG(V); • menguji…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Salah bobot class</strong></summary>

**Catatan:** Catatan unit Salah bobot class: contoh Pada S3,trivial versus standard raw sum1,bobot sum0 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung dot product tanpa sizes; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mendiagnosis kesalahan perhitungan karakter akibat penghilangan ukuran kelas atau faktor normalisasi.
- **Poin bahasan:** • menghitung dot product tanpa sizes; • membandingkan weighted product; • memberi contradiction orthogonality
- **Definisi & notasi:** Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap kelas. Pertanyaan yang dijawab pada unit Salah bobot class: menghitung dot product tanpa sizes. Notasi lokal: S3 weights(1, 3, 2).
- **Rumus & prosedur:** 1) Raw sum trivial×standard=2+0−1=1. Terapkan pada contoh kerja: Pada S3,trivial versus standard raw sum1,bobot sum0; uji relasi trivial×standard=2+0−1=1 dan catat asumsi yang dipakai. 2) Weighted sum=1·2+3·0+2·(−1)=0; division6 memberi orthogonality. Cocokkan jawaban dengan fokus unit: membandingkan weighted product; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi trivial×standard=2+0−1=1.
- **Contoh & latihan:** Contoh: Jumlah tak berbobot trivial×standar S3 adalah 2+0−1=1, tetapi jumlah berbobot 2+3·0−2=0 menunjukkan keduanya ortogonal. Latihan: Hitung norm standar dengan dan tanpa bobot kelas, lalu tunjukkan metode mana yang menghasilkan 1.
- **Batas & asumsi:** Tabel ordinary S3 atas C; jumlah kelas bukan pengganti orde grup 6 dalam denominator. Batas khusus Salah bobot class: contoh Pada S3,trivial versus standard raw sum1,bobot sum0 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-10A, B31-10B, B31-10C; Pemakai: B31-14D; Orientasi: Pada B31-14D (Tiga rows dan Gram), pembaca perlu memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); bekal dari B31-10E ialah menghitung dot product tanpa sizes. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10E→B31-14D dipertahankan: target meminta memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1), dan bekal menghitung dot product tanpa sizes dipakai dalam alasan review: Kartu lintas-bab menyatakan: Gram tabel wajib sizes kelas1,3,2; raw sum memberi jawaban salah. Sumber B31-10E (Salah bobot class) membahas • menghitung dot product tanpa sizes; • membandingkan weighted…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

</details>

<details>
<summary><strong>Bab 11: Orthogonality dan multiplicity</strong></summary>

**Catatan:** Schur plus Hom formula membuktikan theorem, bukan sekadar cek tabel. Definisi Bab: χi irreducible complex characters; V≅⊕miVi. Batas Bab: Multiplicity nonnegative integer untuk actual characters, bukan semua class functions.

<details>
<summary><strong>A. Row orthogonality</strong></summary>

**Catatan:** Catatan unit Row orthogonality: contoh Nonisomorphic labels diperlukan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menggabungkan dim Hom dari Schur; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menggabungkan dim Hom dari Schur dan memperoleh〈χi, χj〉=δij pada unit Row orthogonality. Bukti capaian berupa menyatakan all hypotheses disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menggabungkan dim Hom dari Schur; • memperoleh〈χi, χj〉=δij; • menyatakan all hypotheses
- **Definisi & notasi:** Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩. Pertanyaan yang dijawab pada unit Row orthogonality: menggabungkan dim Hom dari Schur. Notasi lokal: Vi, Vj irreps.
- **Rumus & prosedur:** 1) Schur memberi Hom dimension0 jika nonisomorphic dan 1 jika same type. Terapkan pada contoh kerja: Nonisomorphic labels diperlukan; uji relasi χj〉=δij dan catat asumsi yang dipakai. 2) Hom trace formula mengubah dimensions itu menjadi〈χi,χj〉=δij. Cocokkan jawaban dengan fokus unit: memperoleh〈χi, χj〉=δij; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi χj〉=δij.
- **Contoh & latihan:** Contoh: Nonisomorphic labels diperlukan. Character standard tensor square(4, 0, 1) mempunyai multiplicities1, 1, 1 terhadap trivial, sign, standard. Dimension check1+1+2=4. Product character theorem dan orthogonality, tidak inspeksi eigenbasis, memberi decomposition. Penyelesaian: Schur memberi Hom dimension0 jika nonisomorphic dan 1 jika same type. Pemeriksaan: Hom trace formula mengubah dimensions itu menjadi〈χi,χj〉=δij. Latihan: menyatakan all hypotheses. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Row orthogonality: contoh Nonisomorphic labels diperlukan menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-11B, B31-11C, B31-11D, B31-11E; Orientasi: Pada B31-11B (Extract multiplicity), pembaca perlu mengembangkanχV=Σmiχi; bekal dari B31-11A ialah menggabungkan dim Hom dari Schur. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11A→B31-11B dipertahankan: target meminta mengembangkanχV=Σmiχi, dan bekal menggabungkan dim Hom dari Schur dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-11: B31-11A (Row orthogonality) menetapkan bekal Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩. Pertanyaan…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Extract multiplicity</strong></summary>

**Catatan:** Catatan unit Extract multiplicity: contoh Permutation S3 memberi multiplicities1,0,1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengembangkanχV=Σmiχi; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu memilih hasil kali dalam dengan χj dan pakai linearitas dan memeriksa alasannya pada “Extract multiplicity”.
- **Poin bahasan:** • mengembangkanχV=Σmiχi; • mengambil hasil kali dalam dengan χj; • mendapatkan mj
- **Definisi & notasi:** Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩. Pertanyaan yang dijawab pada unit Extract multiplicity: mengembangkanχV=Σmiχi. Notasi lokal: χV=Σi miχi.
- **Rumus & prosedur:** 1) Ambil hasil kali dalam dengan χj dan pakai linearitas. Terapkan pada contoh kerja: Permutation S3 memberi multiplicities1,0,1; uji relasi mengembangkanχV=Σmiχi dan catat asumsi yang dipakai. 2) Orthogonality membuat semua terms kecuali j nol,sehingga mj=〈χj,χV〉. Cocokkan jawaban dengan fokus unit: mengambil hasil kali dalam dengan χj; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi mengembangkanχV=Σmiχi.
- **Contoh & latihan:** Contoh: Permutation S3 memberi multiplicities1, 0, 1. Character standard tensor square(4, 0, 1) mempunyai multiplicities1, 1, 1 terhadap trivial, sign, standard. Dimension check1+1+2=4. Product character theorem dan orthogonality, tidak inspeksi eigenbasis, memberi decomposition. Penyelesaian: Ambil hasil kali dalam dengan χj dan pakai linearitas. Pemeriksaan: Orthogonality membuat semua terms kecuali j nol,sehingga mj=〈χj,χV〉. Latihan: mendapatkan mj. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Extract multiplicity: contoh Permutation S3 memberi multiplicities1,0,1 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-11A; Pemakai: B31-11C, B31-11D, B31-11E; Orientasi: Pada B31-11C (Uniqueness dekomposisi), pembaca perlu memakai multiplicities dari character; bekal dari B31-11B ialah mengembangkanχV=Σmiχi. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11B→B31-11C dipertahankan: target meminta memakai multiplicities dari character, dan bekal mengembangkanχV=Σmiχi dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-11: B31-11B (Extract multiplicity) menetapkan bekal Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩.…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Uniqueness dekomposisi</strong></summary>

**Catatan:** Catatan unit Uniqueness dekomposisi: contoh Ini tidak menjadikan embedded copies canonical memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai multiplicities dari character; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai multiplicities dari character dan Schur dan dekomposisi penuh menjadi representasi tak tereduksi pada unit Uniqueness dekomposisi. Bukti capaian berupa equivalence iff equal character disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai multiplicities dari character; • Schur dan dekomposisi penuh menjadi representasi tak tereduksi; • equivalence iff equal character
- **Definisi & notasi:** Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩. Pertanyaan yang dijawab pada unit Uniqueness dekomposisi: memakai multiplicities dari character. Notasi lokal: V, W semisimple dengan χV=χW.
- **Rumus & prosedur:** 1) Hasil kali dalam tiapχi memberi multiplicities sama. Terapkan pada contoh kerja: Ini tidak menjadikan embedded copies canonical; uji relasi χV=χW dan catat asumsi yang dipakai. 2) Pairkan copies Vi lewat isomorphisms dan jumlah langsung maps; V≅W tanpa canonical embedded splitting. Cocokkan jawaban dengan fokus unit: Schur dan dekomposisi penuh menjadi representasi tak tereduksi; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi χV=χW.
- **Contoh & latihan:** Contoh: Ini tidak menjadikan embedded copies canonical. Character standard tensor square(4, 0, 1) mempunyai multiplicities1, 1, 1 terhadap trivial, sign, standard. Dimension check1+1+2=4. Product character theorem dan orthogonality, tidak inspeksi eigenbasis, memberi decomposition. Penyelesaian: Hasil kali dalam tiapχi memberi multiplicities sama. Pemeriksaan: Pairkan copies Vi lewat isomorphisms dan jumlah langsung maps; V≅W tanpa canonical embedded splitting. Latihan: equivalence iff equal character. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Uniqueness dekomposisi: contoh Ini tidak menjadikan embedded copies canonical menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-11A, B31-11B; Pemakai: B31-11D; Orientasi: Pada B31-11D (Irreducibility norm criterion), pembaca perlu memakai Σmi² untuk norm²; bekal dari B31-11C ialah memakai multiplicities dari character. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11C→B31-11D dipertahankan: target meminta memakai Σmi² untuk norm², dan bekal memakai multiplicities dari character dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-11: B31-11C (Uniqueness dekomposisi) menetapkan bekal Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩.…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Irreducibility norm criterion</strong></summary>

**Catatan:** Catatan unit Irreducibility norm criterion: contoh Fungsi kelas bernorm1 belum otomatis character memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai Σmi² untuk norm²; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kriteria irreducibility norm satu dengan membatasi objek pada karakter representasi aktual.
- **Poin bahasan:** • memakai Σmi² untuk norm²; • bila V nonzero norm²1 maka satu copy satu irrep; • menyatakan actual representation
- **Definisi & notasi:** Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩. Pertanyaan yang dijawab pada unit Irreducibility norm criterion: memakai Σmi² untuk norm². Notasi lokal: V≠0 actual representation.
- **Rumus & prosedur:** 1) Decompose V dan hitung norm²χV=Σmi². Terapkan pada contoh kerja: Fungsi kelas bernorm1 belum otomatis character; uji relasi norm²χV=Σmi² dan catat asumsi yang dipakai. 2) Jika norm²1,tepat satu mi=1 dan lainnya0,sehingga V irreducible. Cocokkan jawaban dengan fokus unit: bila V nonzero norm²1 maka satu copy satu irrep; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi norm²χV=Σmi².
- **Contoh & latihan:** Contoh: Karakter standar S3=(2, 0, −1) mempunyai norm (4+2)/6=1 sehingga representasi standarnya irreducible. Latihan: Buktikan norm satu memaksa tepat satu multiplisitas bernilai 1 dengan menulis norm sebagai Σmi².
- **Batas & asumsi:** V tidak nol dan representasi kompleks grup berhingga; fungsi kelas tanpa realisasi representasi tidak memenuhi syarat kriteria. Batas khusus Irreducibility norm criterion: contoh Fungsi kelas bernorm1 belum otomatis character menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-10D, B31-11A, B31-11B, B31-11C; Pemakai: B31-14D; Orientasi: Pada B31-14D (Tiga rows dan Gram), pembaca perlu memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); bekal dari B31-11D ialah memakai Σmi² untuk norm². Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11D→B31-14D dipertahankan: target meminta memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1), dan bekal memakai Σmi² untuk norm² dipakai dalam alasan review: Kartu lintas-bab menyatakan: Standard actual character dengan norm1 irreducible; rows bukan sekadar calon class functions. Sumber B31-11D (Irreducibility norm criterion) membahas • memakai Σmi² untuk norm²; •…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Tensor decomposition via characters</strong></summary>

**Catatan:** Catatan unit Tensor decomposition via characters: contoh Standard⊗standard S3=trivial⊕sign⊕standard memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengalikan characters; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mendekomposisi tensor representasi menggunakan karakter hasil kali dan orthogonality berbobot.
- **Poin bahasan:** • mengalikan characters; • mengambil weighted products; • memeriksa dimension sum
- **Definisi & notasi:** Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩. Pertanyaan yang dijawab pada unit Tensor decomposition via characters: mengalikan characters. Notasi lokal: χ_(V⊗W)=χVχW.
- **Rumus & prosedur:** 1) Multiply class values entrywise. Terapkan pada contoh kerja: Standard⊗standard S3=trivial⊕sign⊕standard; uji relasi χ_(V⊗W)=χVχW dan catat asumsi yang dipakai. 2) Ambil weighted inner products dengan tiap irrep dan cekΣmi di=dim V dim W untuk decomposition. Cocokkan jawaban dengan fokus unit: mengambil weighted products; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi χ_(V⊗W)=χVχW.
- **Contoh & latihan:** Contoh: Kuadrat karakter standar S3 menghasilkan (4, 0, 1), yang mempunyai hasil kali dalam 1 dengan masing-masing karakter trivial, sign, standar. Latihan: Periksa identitas dimensi 1+1+2=4 dan tentukan karakter dual standar sebelum menghitung tensor square lagi.
- **Batas & asumsi:** Ordinary character atas C dan ukuran kelas S3 1, 3, 2; tidak mereduksi tabel ini modulo 2 atau 3. Batas khusus Tensor decomposition via characters: contoh Standard⊗standard S3=trivial⊕sign⊕standard menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-11A, B31-11B; Pemakai: B31-14E; Orientasi: Pada B31-14E (Dekomposisi standard tensor), pembaca perlu menghitung product row(4, 0, 1); bekal dari B31-11E ialah mengalikan characters. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11E→B31-14E dipertahankan: target meminta menghitung product row(4, 0, 1), dan bekal mengalikan characters dipakai dalam alasan review: Kartu lintas-bab menyatakan: Tensor character entrywise product lalu inner products memberi decomposition standard square. Sumber B31-11E (Tensor decomposition via characters) membahas • mengalikan characters…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

</details>

<details>
<summary><strong>Bab 12: Regular representation</strong></summary>

**Catatan:** Setiap irrep muncul dan multiplicity sama dimension. Definisi Bab: A=C[G], basis eg; left regular action Lh eg=e_hg. Batas Bab: Left/right action conventions dibedakan.

<details>
<summary><strong>A. Regular character</strong></summary>

**Catatan:** Catatan unit Regular character: contoh S3 row(6,0,0) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung fixed basis vectors left translation; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menghitung fixed basis vectors left translation dan hanya identity mempunyai fixed pada unit Regular character. Bukti capaian berupa χreg=(∣G∣, 0, ., 0) disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menghitung fixed basis vectors left translation; • hanya identity mempunyai fixed; • χreg=(∣G∣, 0, ., 0)
- **Definisi & notasi:** Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit Regular character: menghitung fixed basis vectors left translation. Notasi lokal: A=C[G] reguler kiri.
- **Rumus & prosedur:** 1) Lh eg=e_hg fixed iff h=1. Terapkan pada contoh kerja: S3 row(6,0,0); uji relasi χreg=(∣G∣, 0, ., 0) dan catat asumsi yang dipakai. 2) Trace permutation matrix∣G∣ pada 1 dan 0 selainnya,memberi regular character. Cocokkan jawaban dengan fokus unit: hanya identity mempunyai fixed; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi χreg=(∣G∣, 0, ., 0).
- **Contoh & latihan:** Contoh: S3 row(6, 0, 0). Regular S3 row(6, 0, 0) memberi multiplicities1, 1, 2 melalui identity-only weighted sum. Dimensions1²+1²+2²=6. Setiap irrep muncul karena cyclic image C[G]→V onto dan Maschke splits kernel. Penyelesaian: Lh eg=e_hg fixed iff h=1. Pemeriksaan: Trace permutation matrix∣G∣ pada 1 dan 0 selainnya,memberi regular character. Latihan: χreg=(∣G∣, 0, ., 0). Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Regular character: contoh S3 row(6,0,0) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-12B, B31-12C, B31-12D, B31-12E; Orientasi: Pada B31-12B (Setiap irrep quotient regular), pembaca perlu memilih v≠0 di irrep V; bekal dari B31-12A ialah menghitung fixed basis vectors left translation. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-12A→B31-12B dipertahankan: target meminta memilih v≠0 di irrep V, dan bekal menghitung fixed basis vectors left translation dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-12: B31-12A (Regular character) menetapkan bekal Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit Regular…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Setiap irrep quotient regular</strong></summary>

**Catatan:** Catatan unit Setiap irrep quotient regular: contoh Berhingga list irreps karena regular berdimensi hingga memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih v≠0 di irrep V; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memilih v≠0 di irrep V dan map A→V, a↦av onto pada unit Setiap irrep quotient regular. Bukti capaian berupa Maschke memberi summand disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memilih v≠0 di irrep V; • map A→V, a↦av onto; • Maschke memberi summand
- **Definisi & notasi:** Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit Setiap irrep quotient regular: memilih v≠0 di irrep V. Notasi lokal: v≠0 di irrep V, F:A→V, a↦av.
- **Rumus & prosedur:** 1) Image F invariant nonzero sehingga seluruh V. Terapkan pada contoh kerja: Berhingga list irreps karena regular berdimensi hingga; uji relasi A→V dan catat asumsi yang dipakai. 2) Maschke memisah kernel,jadi V muncul sebagai summand regular; jumlah types berhingga. Cocokkan jawaban dengan fokus unit: map A→V, a↦av onto; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi A→V.
- **Contoh & latihan:** Contoh: Berhingga list irreps karena regular berdimensi hingga. Regular S3 row(6, 0, 0) memberi multiplicities1, 1, 2 melalui identity-only weighted sum. Dimensions1²+1²+2²=6. Setiap irrep muncul karena cyclic image C[G]→V onto dan Maschke splits kernel. Penyelesaian: Image F invariant nonzero sehingga seluruh V. Pemeriksaan: Maschke memisah kernel,jadi V muncul sebagai summand regular; jumlah types berhingga. Latihan: Maschke memberi summand. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Setiap irrep quotient regular: contoh Berhingga list irreps karena regular berdimensi hingga menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-12A; Pemakai: B31-12C, B31-12D, B31-12E; Orientasi: Pada B31-12C (Multiplicity regular), pembaca perlu memasukkanχreg ke hasil kali dalam; bekal dari B31-12B ialah memilih v≠0 di irrep V. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-12B→B31-12C dipertahankan: target meminta memasukkanχreg ke hasil kali dalam, dan bekal memilih v≠0 di irrep V dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-12: B31-12B (Setiap irrep quotient regular) menetapkan bekal Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Multiplicity regular</strong></summary>

**Catatan:** Catatan unit Multiplicity regular: contoh S3 regular=1⊕sign⊕2standard memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memasukkanχreg ke hasil kali dalam; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memasukkanχreg ke hasil kali dalam dan memperoleh mi=χi(1)=di pada unit Multiplicity regular. Bukti capaian berupa menulis regular decomposition disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memasukkanχreg ke hasil kali dalam; • memperoleh mi=χi(1)=di; • menulis regular decomposition
- **Definisi & notasi:** Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit Multiplicity regular: memasukkanχreg ke hasil kali dalam. Notasi lokal: χreg=(∣G∣, 0, …, 0).
- **Rumus & prosedur:** 1) Hasil kali dalam dengan χi hanya kontribusi identity. Terapkan pada contoh kerja: S3 regular=1⊕sign⊕2standard; uji relasi mi=χi(1)=di dan catat asumsi yang dipakai. 2) Multiplicity=(∣G∣/∣G∣)χi(1)=di. Cocokkan jawaban dengan fokus unit: memperoleh mi=χi(1)=di; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi mi=χi(1)=di.
- **Contoh & latihan:** Contoh: S3 regular=1⊕sign⊕2standard. Regular S3 row(6, 0, 0) memberi multiplicities1, 1, 2 melalui identity-only weighted sum. Dimensions1²+1²+2²=6. Setiap irrep muncul karena cyclic image C[G]→V onto dan Maschke splits kernel. Penyelesaian: Hasil kali dalam dengan χi hanya kontribusi identity. Pemeriksaan: Multiplicity=(∣G∣/∣G∣)χi(1)=di. Latihan: menulis regular decomposition. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Multiplicity regular: contoh S3 regular=1⊕sign⊕2standard menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-12A, B31-12B; Pemakai: B31-12D, B31-12E; Orientasi: Pada B31-12D (Sum squares dimensions), pembaca perlu mengevaluasi regular character di1; bekal dari B31-12C ialah memasukkanχreg ke hasil kali dalam. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-12C→B31-12D dipertahankan: target meminta mengevaluasi regular character di1, dan bekal memasukkanχreg ke hasil kali dalam dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-12: B31-12C (Multiplicity regular) menetapkan bekal Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Sum squares dimensions</strong></summary>

**Catatan:** Catatan unit Sum squares dimensions: contoh 1²+1²+2²=6 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengevaluasi regular character di1; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan identitas jumlah kuadrat dimensi dari dekomposisi regular yang lengkap.
- **Poin bahasan:** • mengevaluasi regular character di1; • memperoleh Σdi²=∣G∣; • memakai sebagai consistency check
- **Definisi & notasi:** Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit Sum squares dimensions: mengevaluasi regular character di1. Notasi lokal: A≅⊕i Vi^di.
- **Rumus & prosedur:** 1) Evaluasi dimension decomposition regular. Terapkan pada contoh kerja: 1²+1²+2²=6; uji relasi Σdi²=∣G∣ dan catat asumsi yang dipakai. 2) Dim A=∣G∣ dan tiap block dimension di²,sehinggaΣdi²=∣G∣. Cocokkan jawaban dengan fokus unit: memperoleh Σdi²=∣G∣; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Σdi²=∣G∣.
- **Contoh & latihan:** Contoh: Pada S3, dimensi irreps 1, 1, 2 memberi 1²+1²+2²=6, sama dengan dimensi regular C[S3]. Latihan: Untuk C4, gunakan empat irreps satu dimensi untuk memeriksa jumlah kuadrat dan jelaskan asal multiplicity degree.
- **Batas & asumsi:** G berhingga di C dan kelengkapan daftar irreps harus dibuktikan sebelum jumlah diambil sebagai daftar exhaustive. Batas khusus Sum squares dimensions: contoh 1²+1²+2²=6 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-12A, B31-12B, B31-12C; Pemakai: B31-12E; Orientasi: Pada B31-12E (Endomorphism regular), pembaca perlu setiap A-linear endomorphism ditentukan image1; bekal dari B31-12D ialah mengevaluasi regular character di1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-12D→B31-12E dipertahankan: target meminta setiap A-linear endomorphism ditentukan image1, dan bekal mengevaluasi regular character di1 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-12: B31-12D (Sum squares dimensions) menetapkan bekal Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit Sum…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Endomorphism regular</strong></summary>

**Catatan:** Catatan unit Endomorphism regular: End_A(A)≅A^op. Gunakan ilustrasi tersebut untuk setiap A-linear endomorphism ditentukan image1; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi endomorfisme modul regular kiri dengan right multiplication dan membuktikan orientasi komposisinya.
- **Poin bahasan:** • setiap A-linear endomorphism ditentukan image1; • ia right multiplication; • composition membalik product
- **Definisi & notasi:** Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit Endomorphism regular: setiap A-linear endomorphism ditentukan image1. Notasi lokal: T∈End_A(A), b=T(1).
- **Rumus & prosedur:** 1) A-linearity memberi T(a)=aT(1)=ab. Terapkan pada contoh kerja: setiap A-linear endomorphism ditentukan image1; ia right multiplication; composition membalik product; uji relasi T(a)=aT(1)=ab dan catat asumsi yang dipakai. 2) Rb∘Rc=R_cb,maka correspondence b↦Rb anti-isomorphism A→End_A(A). Cocokkan jawaban dengan fokus unit: ia right multiplication; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi T(a)=aT(1)=ab.
- **Contoh & latihan:** Contoh: Untuk A=C[C2], endomorfisme A-linear T ditentukan T(1)=a+bs dan T(s)=as+b, sehingga ada dua parameter bebas. Latihan: Buktikan Rb∘Rc=R_(cb) untuk right multiplication pada algebra umum dan jelaskan munculnya opposite algebra.
- **Batas & asumsi:** A associative unital; commutativity contoh C[C2] tidak dipakai untuk menyembunyikan urutan terbalik bukti umum. Batas khusus Endomorphism regular: End_A(A)≅A^op. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-12A, B31-12B, B31-12C, B31-12D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-12E tentang setiap A-linear endomorphism ditentukan image1, subbab berikut B31-13A (Basis class sums) mengerjakan membandingkan coefficients h a h⁻¹=a; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-12E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 13: Banyaknya irreps dan completeness tabel</strong></summary>

**Catatan:** Pusat group algebra menghitung kelas dan banyak blok secara independen. Definisi Bab: Z(A) center C[G]; class sums zC=Σg∈C g; irreps V1, ..., Vr. Batas Bab: Tidak mengasumsikan theorem jumlah irreps saat membuktikannya.

<details>
<summary><strong>A. Basis class sums</strong></summary>

**Catatan:** Catatan unit Basis class sums: contoh dim Z(C[S3])=3 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan coefficients h a h⁻¹=a; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat membandingkan coefficients h a h⁻¹=a dan coefficients konstan per kelas pada unit Basis class sums. Bukti capaian berupa class sums independent disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • membandingkan coefficients h a h⁻¹=a; • coefficients konstan per kelas; • class sums independent
- **Definisi & notasi:** Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui dekomposisi aljabar grup. Pertanyaan yang dijawab pada unit Basis class sums: membandingkan coefficients h a h⁻¹=a. Notasi lokal: a=Σg ag g central.
- **Rumus & prosedur:** 1) Equality hah⁻¹=a memaksa coefficients constant tiap conjugacy orbit. Terapkan pada contoh kerja: dim Z(C[S3])=3; uji relasi h⁻¹=a dan catat asumsi yang dipakai. 2) Class sums disjoint supports memberi independent spanning basis Z(A). Cocokkan jawaban dengan fokus unit: coefficients konstan per kelas; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi h⁻¹=a.
- **Contoh & latihan:** Contoh: dim Z(C[S3])=3. S3 punya tiga conjugacy classes, jadi class sums memberi center dimension3. Regular decomposition memberi commutant C×C×M2(C), center dimension3. Equality ini menjustifikasi tiga irreps exhaustive, bukan mengasumsikan rows tabel lengkap. Penyelesaian: Equality hah⁻¹=a memaksa coefficients constant tiap conjugacy orbit. Pemeriksaan: Class sums disjoint supports memberi independent spanning basis Z(A). Latihan: class sums independent. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Basis class sums: contoh dim Z(C[S3])=3 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-13B, B31-13C, B31-13D; Orientasi: Pada B31-13B (Center commutant regular), pembaca perlu memakai A^op≅End_A(A); bekal dari B31-13A ialah membandingkan coefficients h a h⁻¹=a. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-13A→B31-13B dipertahankan: target meminta memakai A^op≅End_A(A), dan bekal membandingkan coefficients h a h⁻¹=a dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-13: B31-13A (Basis class sums) menetapkan bekal Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui dekomposisi…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Center commutant regular</strong></summary>

**Catatan:** Catatan unit Center commutant regular: contoh Maka dim Z(A)=r memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai A^op≅End_A(A); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan regular decomposition dan block form Schur dan memeriksa alasannya pada “Center commutant regular”.
- **Poin bahasan:** • memakai A^op≅End_A(A); • dekomposisi regular dan Schur memberi∏M_di(C); • center tiap block satu dimensi
- **Definisi & notasi:** Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui dekomposisi aljabar grup. Pertanyaan yang dijawab pada unit Center commutant regular: memakai A^op≅End_A(A). Notasi lokal: End_A(A)≅∏i M_di(C).
- **Rumus & prosedur:** 1) Gunakan regular decomposition dan block form Schur. Terapkan pada contoh kerja: Maka dim Z(A)=r; uji relasi Z(A)=r dan catat asumsi yang dipakai. 2) Center setiap matrix block scalar,jadi dimension center r,sama center A^op. Cocokkan jawaban dengan fokus unit: dekomposisi regular dan Schur memberi∏M_di(C); pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Z(A)=r.
- **Contoh & latihan:** Contoh: Maka dim Z(A)=r. S3 punya tiga conjugacy classes, jadi class sums memberi center dimension3. Regular decomposition memberi commutant C×C×M2(C), center dimension3. Equality ini menjustifikasi tiga irreps exhaustive, bukan mengasumsikan rows tabel lengkap. Penyelesaian: Gunakan regular decomposition dan block form Schur. Pemeriksaan: Center setiap matrix block scalar,jadi dimension center r,sama center A^op. Latihan: center tiap block satu dimensi. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Center commutant regular: contoh Maka dim Z(A)=r menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-13A; Pemakai: B31-13C, B31-13D; Orientasi: Pada B31-13C (Jumlah irrep sama kelas), pembaca perlu menyamakan dua perhitungan dim center; bekal dari B31-13B ialah memakai A^op≅End_A(A). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-13B→B31-13C dipertahankan: target meminta menyamakan dua perhitungan dim center, dan bekal memakai A^op≅End_A(A) dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-13: B31-13B (Center commutant regular) menetapkan bekal Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Jumlah irrep sama kelas</strong></summary>

**Catatan:** Catatan unit Jumlah irrep sama kelas: contoh Tiga rows orthonormal S3 telah exhaustive memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyamakan dua perhitungan dim center; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menyamakan dua perhitungan dim center dan memperoleh r=jumlah conjugacy classes pada unit Jumlah irrep sama kelas. Bukti capaian berupa menutup completeness disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menyamakan dua perhitungan dim center; • memperoleh r=jumlah conjugacy classes; • menutup completeness
- **Definisi & notasi:** Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui dekomposisi aljabar grup. Pertanyaan yang dijawab pada unit Jumlah irrep sama kelas: menyamakan dua perhitungan dim center. Notasi lokal: r jumlah irreps, k jumlah classes.
- **Rumus & prosedur:** 1) Class sums memberi dim Z(A)=k. Terapkan pada contoh kerja: Tiga rows orthonormal S3 telah exhaustive; uji relasi r=jumlah dan catat asumsi yang dipakai. 2) Opposite-algebra/commutant computation memberi dimension r,sehingga r=k tanpa asumsi completeness sebelumnya. Cocokkan jawaban dengan fokus unit: memperoleh r=jumlah conjugacy classes; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi r=jumlah.
- **Contoh & latihan:** Contoh: Tiga rows orthonormal S3 telah exhaustive. S3 punya tiga conjugacy classes, jadi class sums memberi center dimension3. Regular decomposition memberi commutant C×C×M2(C), center dimension3. Equality ini menjustifikasi tiga irreps exhaustive, bukan mengasumsikan rows tabel lengkap. Penyelesaian: Class sums memberi dim Z(A)=k. Pemeriksaan: Opposite-algebra/commutant computation memberi dimension r,sehingga r=k tanpa asumsi completeness sebelumnya. Latihan: menutup completeness. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Jumlah irrep sama kelas: contoh Tiga rows orthonormal S3 telah exhaustive menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-13A, B31-13B; Pemakai: B31-13D, B31-13E; Orientasi: Pada B31-13D (Characters basis class functions), pembaca perlu memakai row orthogonality untuk independence; bekal dari B31-13C ialah menyamakan dua perhitungan dim center. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-13C→B31-13D dipertahankan: target meminta memakai row orthogonality untuk independence, dan bekal menyamakan dua perhitungan dim center dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-13: B31-13C (Jumlah irrep sama kelas) menetapkan bekal Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Characters basis class functions</strong></summary>

**Catatan:** Catatan unit Characters basis class functions: contoh Setiap fungsi kelas ekspansi kompleks,bukan selalu actual character memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai row orthogonality untuk independence; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai row orthogonality untuk independence dan jumlah rows sama dimension fungsi kelas pada unit Characters basis class functions. Bukti capaian berupa memperoleh spanning disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai row orthogonality untuk independence; • jumlah rows sama dimension fungsi kelas; • memperoleh spanning
- **Definisi & notasi:** Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui dekomposisi aljabar grup. Pertanyaan yang dijawab pada unit Characters basis class functions: memakai row orthogonality untuk independence. Notasi lokal: CF(G) complex fungsi kelas.
- **Rumus & prosedur:** 1) Nilai per class membuat dim CF(G)=k. Terapkan pada contoh kerja: Setiap fungsi kelas ekspansi kompleks,bukan selalu actual character; uji relasi CF(G)=k dan catat asumsi yang dipakai. 2) r=k orthonormal characters independent,sehingga basis CF(G). Cocokkan jawaban dengan fokus unit: jumlah rows sama dimension fungsi kelas; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi CF(G)=k.
- **Contoh & latihan:** Contoh: Setiap fungsi kelas ekspansi kompleks,bukan selalu actual character. Penyelesaian: Nilai per class membuat dim CF(G)=k. Pemeriksaan: r=k orthonormal characters independent,sehingga basis CF(G). Latihan: memperoleh spanning. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Characters basis class functions: contoh Setiap fungsi kelas ekspansi kompleks,bukan selalu actual character menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-13A, B31-13B, B31-13C; Pemakai: B31-13E; Orientasi: Pada B31-13E (Column orthogonality), pembaca perlu menulis weighted square character matrix U; bekal dari B31-13D ialah memakai row orthogonality untuk independence. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-13D→B31-13E dipertahankan: target meminta menulis weighted square character matrix U, dan bekal memakai row orthogonality untuk independence dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-13: B31-13D (Characters basis class functions) menetapkan bekal Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Column orthogonality</strong></summary>

**Catatan:** Catatan unit Column orthogonality: contoh Σi conjχi(c)χi(d)=0 untuk kelas berbeda,diagonal∣G∣/size(C) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis weighted square character matrix U; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan orthogonality kolom dari matriks karakter ternormalisasi setelah jumlah baris dan kolom terbukti sama.
- **Poin bahasan:** • menulis weighted square character matrix U; • rows unitary dan square; • columns unitary juga
- **Definisi & notasi:** Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui dekomposisi aljabar grup. Pertanyaan yang dijawab pada unit Column orthogonality: menulis weighted square character matrix U. Notasi lokal: U_iC=√(size(C)/∣G∣)χi(c).
- **Rumus & prosedur:** 1) Row orthogonality memberi UU*=I pada square matrix U. Terapkan pada contoh kerja: Σi conjχi(c)χi(d)=0 untuk kelas berbeda,diagonal∣G∣/size(C); uji relasi UU*=I dan catat asumsi yang dipakai. 2) Maka U*U=I; expand entries untuk column orthogonality dengan centralizer weights. Cocokkan jawaban dengan fokus unit: rows unitary dan square; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi UU*=I.
- **Contoh & latihan:** Contoh: Untuk kolom identitas dan transposisi S3, jumlah 1·1+1·(−1)+2·0=0, sedangkan norm kolom transposisi 1+1+0=2=6/3. Latihan: Hitung norm kolom siklus tiga dari nilai 1, 1, −1 lalu cocokkan dengan ukuran centralizer 3.
- **Batas & asumsi:** Kelengkapan character basis dan kesamaan jumlah irreps dengan kelas telah tersedia; tidak memakai column orthogonality untuk membuktikan premisnya sendiri. Batas khusus Column orthogonality: contoh Σi conjχi(c)χi(d)=0 untuk kelas berbeda,diagonal∣G∣/size(C) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-13C, B31-13D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-13E tentang menulis weighted square character matrix U, subbab berikut B31-14A (Plane sum-zero) mengerjakan memisahkan C³=diagonal⊕W; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-13E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 14: Tabel dan matrix S3</strong></summary>

**Catatan:** Matrix konkret dan character decomposition saling memverifikasi. Definisi Bab: r=(123), s=(12); r³=s²=1, srs=r⁻¹; basis plane u=e1−e2, v=e2−e3. Batas Bab: Gunakan convention action permutation ex↦e_gx.

<details>
<summary><strong>A. Plane sum-zero</strong></summary>

**Catatan:** Catatan unit Plane sum-zero: contoh χW=(2,0,−1) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memisahkan C³=diagonal⊕W; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memisahkan C³=diagonal⊕W dan W invariant pada unit Plane sum-zero. Bukti capaian berupa menghitung character subtraction disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memisahkan C³=diagonal⊕W; • W invariant; • menghitung character subtraction
- **Definisi & notasi:** Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang dijawab pada unit Plane sum-zero: memisahkan C³=diagonal⊕W. Notasi lokal: W={(x1, x2, x3):Σxi=0}.
- **Rumus & prosedur:** 1) Projection ke diagonal ialah(Σxi/3)(1,1,1). Terapkan pada contoh kerja: χW=(2,0,−1); uji relasi C³=diagonal⊕W dan catat asumsi yang dipakai. 2) Kernel W invariant dan complement diagonal; trace subtraction memberi(3,1,0)−(1,1,1)=(2,0,−1). Cocokkan jawaban dengan fokus unit: W invariant; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi C³=diagonal⊕W.
- **Contoh & latihan:** Contoh: χW=(2, 0, −1). R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]] satisfy R³=S²=I, SRS=R². Traces2, 0, −1 pada identity, transposition, 3-cycle. Weighted norm1 membuktikan standard irrep actual representation. Penyelesaian: Projection ke diagonal ialah(Σxi/3)(1,1,1). Pemeriksaan: Kernel W invariant dan complement diagonal; trace subtraction memberi(3,1,0)−(1,1,1)=(2,0,−1). Latihan: menghitung character subtraction. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Plane sum-zero: contoh χW=(2,0,−1) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-14B, B31-14C, B31-14D, B31-14E, B31-14F; Orientasi: Pada B31-14B (Matrices generator standard), pembaca perlu menghitung r(u)=v, r(v)=−u−v; bekal dari B31-14A ialah memisahkan C³=diagonal⊕W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-14A→B31-14B dipertahankan: target meminta menghitung r(u)=v, r(v)=−u−v, dan bekal memisahkan C³=diagonal⊕W dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-14: B31-14A (Plane sum-zero) menetapkan bekal Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang dijawab…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Matrices generator standard</strong></summary>

**Catatan:** Catatan unit Matrices generator standard: contoh R=[[0,−1],[1,−1]],S=[[-1,1],[0,1]] memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung r(u)=v, r(v)=−u−v; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan r=(123):ru=v, rv=−u−v; apply s=(12):su=−u, sv=u+v dan memeriksa alasannya pada “Matrices generator standard”.
- **Poin bahasan:** • menghitung r(u)=v, r(v)=−u−v; • s(u)=−u, s(v)=u+v; • menulis columns
- **Definisi & notasi:** Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang dijawab pada unit Matrices generator standard: menghitung r(u)=v, r(v)=−u−v. Notasi lokal: u=e1−e2, v=e2−e3.
- **Rumus & prosedur:** 1) Apply r=(123):ru=v,rv=−u−v; apply s=(12):su=−u,sv=u+v. Terapkan pada contoh kerja: R=[[0,−1],[1,−1]],S=[[-1,1],[0,1]]; uji relasi r(u)=v dan catat asumsi yang dipakai. 2) Masukkan coordinates sebagai columns R,S,bukan rows. Cocokkan jawaban dengan fokus unit: s(u)=−u, s(v)=u+v; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi r(u)=v.
- **Contoh & latihan:** Contoh: R=[[0,−1],[1,−1]],S=[[-1,1],[0,1]]. Penyelesaian: Apply r=(123):ru=v,rv=−u−v; apply s=(12):su=−u,sv=u+v. Pemeriksaan: Masukkan coordinates sebagai columns R,S,bukan rows. Latihan: menulis columns. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Matrices generator standard: contoh R=[[0,−1],[1,−1]],S=[[-1,1],[0,1]] menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-14A; Pemakai: B31-14C, B31-14D; Orientasi: Pada B31-14C (Validasi presentation S3), pembaca perlu memeriksa R³=I, S²=I, SRS=R⁻¹; bekal dari B31-14B ialah menghitung r(u)=v, r(v)=−u−v. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-14B→B31-14C dipertahankan: target meminta memeriksa R³=I, S²=I, SRS=R⁻¹, dan bekal menghitung r(u)=v, r(v)=−u−v dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-14: B31-14B (Matrices generator standard) menetapkan bekal Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Validasi presentation S3</strong></summary>

**Catatan:** Catatan unit Validasi presentation S3: contoh Jangan menukar convention permutation tanpa menyesuaikan matrices memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa R³=I, S²=I, SRS=R⁻¹; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mengalikan untuk R³=I, S²=I dan memeriksa alasannya pada “Validasi presentation S3”.
- **Poin bahasan:** • memeriksa R³=I, S²=I, SRS=R⁻¹; • trace R=−1, trace S=0; • membangun representation
- **Definisi & notasi:** Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang dijawab pada unit Validasi presentation S3: memeriksa R³=I, S²=I, SRS=R⁻¹. Notasi lokal: R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]].
- **Rumus & prosedur:** 1) Multiply untuk R³=I,S²=I. Terapkan pada contoh kerja: Jangan menukar convention permutation tanpa menyesuaikan matrices; uji relasi R³=I dan catat asumsi yang dipakai. 2) Compute SRS=R²=R⁻¹,sehingga presentation S3 terpenuhi. Cocokkan jawaban dengan fokus unit: trace R=−1, trace S=0; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi R³=I.
- **Contoh & latihan:** Contoh: Jangan menukar convention permutation tanpa menyesuaikan matrices. Penyelesaian: Multiply untuk R³=I,S²=I. Pemeriksaan: Compute SRS=R²=R⁻¹,sehingga presentation S3 terpenuhi. Latihan: membangun representation. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Validasi presentation S3: contoh Jangan menukar convention permutation tanpa menyesuaikan matrices menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-14A, B31-14B; Pemakai: B31-14D, B31-14F; Orientasi: Pada B31-14D (Tiga rows dan Gram), pembaca perlu memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); bekal dari B31-14C ialah memeriksa R³=I, S²=I, SRS=R⁻¹. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-14C→B31-14D dipertahankan: target meminta memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1), dan bekal memeriksa R³=I, S²=I, SRS=R⁻¹ dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-14: B31-14C (Validasi presentation S3) menetapkan bekal Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Tiga rows dan Gram</strong></summary>

**Catatan:** Catatan unit Tiga rows dan Gram: contoh Sum dimension squares6 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung weighted Gram memakai sizes1, 3, 2; diagonal1 dan off-diagonal0 dan memeriksa alasannya pada “Tiga rows dan Gram”.
- **Poin bahasan:** • memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); • weighted Gram I3; • memakai completeness Bab13
- **Definisi & notasi:** Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang dijawab pada unit Tiga rows dan Gram: memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1). Notasi lokal: Rows1, ε, W pada classes e, t, r.
- **Rumus & prosedur:** 1) Hitung weighted Gram memakai sizes1,3,2; diagonal1 dan off-diagonal0. Terapkan pada contoh kerja: Sum dimension squares6; uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Karena classes tiga dan rows tiga,tabel exhaustive oleh completeness theorem. Cocokkan jawaban dengan fokus unit: weighted Gram I3; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Sum dimension squares6. R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]] satisfy R³=S²=I, SRS=R². Traces2, 0, −1 pada identity, transposition, 3-cycle. Weighted norm1 membuktikan standard irrep actual representation. Penyelesaian: Hitung weighted Gram memakai sizes1,3,2; diagonal1 dan off-diagonal0. Pemeriksaan: Karena classes tiga dan rows tiga,tabel exhaustive oleh completeness theorem. Latihan: memakai completeness Bab13. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Tiga rows dan Gram: contoh Sum dimension squares6 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-10E, B31-11D, B31-14A, B31-14B, B31-14C; Pemakai: B31-14E, B31-14F; Orientasi: Pada B31-14E (Dekomposisi standard tensor), pembaca perlu menghitung product row(4, 0, 1); bekal dari B31-14D ialah memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-14D→B31-14E dipertahankan: target meminta menghitung product row(4, 0, 1), dan bekal memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1) dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-14: B31-14D (Tiga rows dan Gram) menetapkan bekal Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Dekomposisi standard tensor</strong></summary>

**Catatan:** Catatan unit Dekomposisi standard tensor: contoh W⊗W≅1⊕sign⊕W memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung product row(4, 0, 1); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menghitung product row(4, 0, 1) dan inner products1, 1, 1 pada unit Dekomposisi standard tensor. Bukti capaian berupa mencocokkan dimensions4 disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menghitung product row(4, 0, 1); • inner products1, 1, 1; • mencocokkan dimensions4
- **Definisi & notasi:** Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang dijawab pada unit Dekomposisi standard tensor: menghitung product row(4, 0, 1). Notasi lokal: χW²=(4, 0, 1).
- **Rumus & prosedur:** 1) Weighted products dengan 1,ε,W masing-masing(4+2)/6=1, (4+2)/6=1, (8−2)/6=1. Terapkan pada contoh kerja: W⊗W≅1⊕sign⊕W; uji relasi masing-masing(4+2)/6=1 dan catat asumsi yang dipakai. 2) Dimensional check1+1+2=4 cocok W⊗W. Cocokkan jawaban dengan fokus unit: inner products1, 1, 1; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi masing-masing(4+2)/6=1.
- **Contoh & latihan:** Contoh: W⊗W≅1⊕sign⊕W. R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]] satisfy R³=S²=I, SRS=R². Traces2, 0, −1 pada identity, transposition, 3-cycle. Weighted norm1 membuktikan standard irrep actual representation. Penyelesaian: Weighted products dengan 1,ε,W masing-masing(4+2)/6=1, (4+2)/6=1, (8−2)/6=1. Pemeriksaan: Dimensional check1+1+2=4 cocok W⊗W. Latihan: mencocokkan dimensions4. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Dekomposisi standard tensor: contoh W⊗W≅1⊕sign⊕W menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-11E, B31-14A, B31-14D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-14E tentang menghitung product row(4, 0, 1), subbab berikut B31-14F (Tandingan modular S3) mengerjakan membatasi ordinary table ke char0; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-14E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

<details>
<summary><strong>F. Tandingan modular S3</strong></summary>

**Catatan:** Catatan unit Tandingan modular S3: contoh Tidak mereduksi nilai tabel begitu saja untuk decomposition modular memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membatasi ordinary table ke char0; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat membatasi ordinary table ke char0 dan menyatakan average gagal bila char2 atau 3 pada unit Tandingan modular S3. Bukti capaian berupa merujuk Jordan C2 counterexample disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • membatasi ordinary table ke char0; • menyatakan average gagal bila char2 atau 3; • merujuk Jordan C2 counterexample
- **Definisi & notasi:** Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang dijawab pada unit Tandingan modular S3: membatasi ordinary table ke char0. Notasi lokal: χordinary S3 dan modular reduction.
- **Rumus & prosedur:** 1) Maschke menggunakan denominator6,yang tidak invertible di char2 atau 3. Terapkan pada contoh kerja: Tidak mereduksi nilai tabel begitu saja untuk decomposition modular; uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Oleh sebab itu decomposition ordinary tidak diwariskan hanya dengan mereduksi entries tabel. Cocokkan jawaban dengan fokus unit: menyatakan average gagal bila char2 atau 3; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Tidak mereduksi nilai tabel begitu saja untuk decomposition modular. Penyelesaian: Maschke menggunakan denominator6,yang tidak invertible di char2 atau 3. Pemeriksaan: Oleh sebab itu decomposition ordinary tidak diwariskan hanya dengan mereduksi entries tabel. Latihan: merujuk Jordan C2 counterexample. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** Ordinary tabel atas C; contrast hanya medan characteristic2 atau 3, tanpa teori modular penuh. Batas khusus Tandingan modular S3: contoh Tidak mereduksi nilai tabel begitu saja untuk decomposition modular menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-14A, B31-14C, B31-14D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-14F tentang membatasi ordinary table ke char0, subbab berikut B31-15A (Irrep abelian satu dimensi) mengerjakan tiapρg intertwines karena G abelian; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-14F dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 15: Grup abelian dan cyclic</strong></summary>

**Catatan:** Schur memaksa image commute sebagai scalars pada irrep. Definisi Bab: G finite abelian, complex representations; Cn=〈g〉, ζ primitive nth root. Batas Bab: Tidak memindahkan hasil ke irreducibles real tanpa adjustment.

<details>
<summary><strong>A. Irrep abelian satu dimensi</strong></summary>

**Catatan:** Catatan unit Irrep abelian satu dimensi: Untuk C3 tiga complex irreps,bukan real rotation2 sebagai complex irrep. Gunakan ilustrasi tersebut untuk tiapρg intertwines karena G abelian; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan irreps kompleks grup abelian berhingga berdimensi satu melalui komutasi aksi dan lemma Schur.
- **Poin bahasan:** • tiapρg intertwines karena G abelian; • Schur membuat scalar; • invariant setiap line; • irreducibility memaksa dimension1
- **Definisi & notasi:** Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar primitif ζ berorde n. Pertanyaan yang dijawab pada unit Irrep abelian satu dimensi: tiapρg intertwines karena G abelian. Notasi lokal: G abelian, Vi complex irrep.
- **Rumus & prosedur:** 1) Semuaρg commute dengan ρh,sehinggaρg∈EndG(Vi)=CI. Terapkan pada contoh kerja: tiapρg intertwines karena G abelian; Schur membuat scalar; invariant setiap line; irreducibility memaksa dimension1; uji relasi ρh,sehinggaρg∈EndG(Vi)=CI dan catat asumsi yang dipakai. 2) Setiap line invariant; irreducibility memaksa dim Vi=1. Cocokkan jawaban dengan fokus unit: Schur membuat scalar; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρh,sehinggaρg∈EndG(Vi)=CI.
- **Contoh & latihan:** Contoh: Pada C2 setiap irrep kompleks berdimensi satu, dengan dua kemungkinan ρ(s)=1 atau −1 karena operator generator harus skalar dan kuadratnya identitas. Latihan: Gunakan Schur untuk menjelaskan mengapa representasi dua dimensi trivial⊕sign bukan irrep meskipun grupnya abelian.
- **Batas & asumsi:** Medan C untuk kesimpulan skalar; irreducible mensyaratkan V tidak nol. Batas khusus Irrep abelian satu dimensi: Untuk C3 tiga complex irreps,bukan real rotation2 sebagai complex irrep. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-15B, B31-15C, B31-15D, B31-15E; Orientasi: Pada B31-15B (Karakter cyclic eksplisit), pembaca perlu mengirim generator keζj; bekal dari B31-15A ialah tiapρg intertwines karena G abelian. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-15A→B31-15B dipertahankan: target meminta mengirim generator keζj, dan bekal tiapρg intertwines karena G abelian dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-15: B31-15A (Irrep abelian satu dimensi) menetapkan bekal Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Karakter cyclic eksplisit</strong></summary>

**Catatan:** Catatan unit Karakter cyclic eksplisit: contoh j=0,.,n−1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengirim generator keζj; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan seluruh karakter grup siklik dari pilihan akar satuan dan menentukan kernel masing-masing.
- **Poin bahasan:** • mengirim generator keζj; • menurunkan χj(g^a)=ζ^(ja); • memperoleh n maps
- **Definisi & notasi:** Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar primitif ζ berorde n. Pertanyaan yang dijawab pada unit Karakter cyclic eksplisit: mengirim generator keζj. Notasi lokal: Cn=〈g〉, ζ primitive n.
- **Rumus & prosedur:** 1) Set ρj(g)=ζj; relation gⁿ=1 terpenuhi. Terapkan pada contoh kerja: j=0,.,n−1; uji relasi χj(g^a)=ζ^(ja) dan catat asumsi yang dipakai. 2) Homomorphism memberi χj(g^a)=ζ^(ja),untuk j modulo n. Cocokkan jawaban dengan fokus unit: menurunkan χj(g^a)=ζ^(ja); pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi χj(g^a)=ζ^(ja).
- **Contoh & latihan:** Contoh: Untuk C4, karakter χ1 mempunyai nilai (1, i, −1, −i) pada 1, g, g², g³ dan menghormati relasi g⁴=1. Latihan: Tuliskan empat nilai χ2 dan tentukan kernel representasi satu dimensinya.
- **Batas & asumsi:** Medan C dan n≥1; urutan pangkat g^a ditetapkan sebelum menulis baris karakter. Batas khusus Karakter cyclic eksplisit: contoh j=0,.,n−1 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-15A; Pemakai: B31-15C, B31-15D, B31-15E; Orientasi: Pada B31-15C (Orthogonality geometric sum), pembaca perlu menghitung Σa ζ^((i−j)a); bekal dari B31-15B ialah mengirim generator keζj. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-15B→B31-15C dipertahankan: target meminta menghitung Σa ζ^((i−j)a), dan bekal mengirim generator keζj dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-15: B31-15B (Karakter cyclic eksplisit) menetapkan bekal Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Orthogonality geometric sum</strong></summary>

**Catatan:** Catatan unit Orthogonality geometric sum: contoh Untuk C2 rows(1,1), (1,−1) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung Σa ζ^((i−j)a); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ortogonalitas karakter siklik dengan pemisahan rasio geometrik satu dan bukan satu.
- **Poin bahasan:** • menghitung Σa ζ^((i−j)a); • nol bila i≠j; • memperoleh norm1
- **Definisi & notasi:** Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar primitif ζ berorde n. Pertanyaan yang dijawab pada unit Orthogonality geometric sum: menghitung Σa ζ^((i−j)a). Notasi lokal: q=ζ^(i−j).
- **Rumus & prosedur:** 1) Jika i≠j,q≠1 dan(1−q)Σa=0.n−1 q^a=1−qⁿ=0. Terapkan pada contoh kerja: Untuk C2 rows(1,1), (1,−1); uji relasi dan(1−q)Σa=0 dan catat asumsi yang dipakai. 2) Maka sum0; jika i=j,sum n,memberi normalized hasil kali dalamδij. Cocokkan jawaban dengan fokus unit: nol bila i≠j; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi dan(1−q)Σa=0.
- **Contoh & latihan:** Contoh: Pada C4, jumlah 1+i+i²+i³=0 membuktikan pasangan χ0, χ1 ortogonal setelah dibagi 4. Latihan: Hitung hasil kali dalam χ1 dengan χ3 memakai jumlah geometrik dan jelaskan mengapa hasilnya nol.
- **Batas & asumsi:** q di C dan n berhingga; pembagian oleh 1−q hanya pada kasus q≠1. Batas khusus Orthogonality geometric sum: contoh Untuk C2 rows(1,1), (1,−1) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-15A, B31-15B; Pemakai: B31-15D; Orientasi: Pada B31-15D (Diagonalization representations abelian), pembaca perlu memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional; bekal dari B31-15C ialah menghitung Σa ζ^((i−j)a). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-15C→B31-15D dipertahankan: target meminta memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional, dan bekal menghitung Σa ζ^((i−j)a) dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-15: B31-15C (Orthogonality geometric sum) menetapkan bekal Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Diagonalization representations abelian</strong></summary>

**Catatan:** Catatan unit Diagonalization representations abelian: contoh Semua matrices dapat didiagonal secara serentak memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mengonstruksi basis diagonal serentak representasi kompleks grup abelian berhingga dari dekomposisi garis invariant.
- **Poin bahasan:** • memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional; • memperoleh simultaneous eigenbasis; • menegaskan berhingga complex setting
- **Definisi & notasi:** Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar primitif ζ berorde n. Pertanyaan yang dijawab pada unit Diagonalization representations abelian: memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional. Notasi lokal: V complex rep berhingga abelian.
- **Rumus & prosedur:** 1) Maschke memberi decomposition irreps. Terapkan pada contoh kerja: Semua matrices dapat didiagonal secara serentak; uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Tiap irrep line,memilih basis satu vector per line membuat semuaρg diagonal sekaligus. Cocokkan jawaban dengan fokus unit: memperoleh simultaneous eigenbasis; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Representasi C3 dengan aksi diag(1, ζ, ζ²) sudah terurai menjadi tiga garis eigen generator yang invariant terhadap seluruh pangkatnya. Latihan: Diberi matriks basis baru P invertibel, jelaskan cara memperoleh basis diagonal serentak untuk P⁻¹diag(1, ζ, ζ²)P.
- **Batas & asumsi:** Grup berhingga abelian dan ruang kompleks berdimensi hingga; satu basis digunakan untuk semua elemen grup. Batas khusus Diagonalization representations abelian: contoh Semua matrices dapat didiagonal secara serentak menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-15A, B31-15B, B31-15C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-15D tentang memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional, subbab berikut B31-15E (Dual dan tensor cyclic) mengerjakan menambahkan indices modulo n untuk tensor; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-15D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

<details>
<summary><strong>E. Dual dan tensor cyclic</strong></summary>

**Catatan:** Catatan unit Dual dan tensor cyclic: contoh χ1⊗χ2=χ0 pada C3 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menambahkan indices modulo n untuk tensor; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung operasi tensor dan dual karakter siklik melalui aritmetika indeks modulo orde grup.
- **Poin bahasan:** • menambahkan indices modulo n untuk tensor; • menegasi index dual; • mengenali trivial index
- **Definisi & notasi:** Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar primitif ζ berorde n. Pertanyaan yang dijawab pada unit Dual dan tensor cyclic: menambahkan indices modulo n untuk tensor. Notasi lokal: χi⊗χj, χi* untuk Cn.
- **Rumus & prosedur:** 1) Product valuesζ^(ia)ζ^(ja)=ζ^((i+j)a). Terapkan pada contoh kerja: χ1⊗χ2=χ0 pada C3; uji relasi valuesζ^(ia)ζ^(ja)=ζ^((i+j)a) dan catat asumsi yang dipakai. 2) Invers unsur givesζ^(−ia); indices tensor ditambah dan dual dinegasi modulo n. Cocokkan jawaban dengan fokus unit: menegasi index dual; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi valuesζ^(ia)ζ^(ja)=ζ^((i+j)a).
- **Contoh & latihan:** Contoh: Pada C5, χ2⊗χ4=χ1 karena 2+4≡1 mod 5, sedangkan dual χ2 adalah χ3 karena 2+3≡0. Latihan: Tentukan χ3⊗χ3 dan dual χ4, lalu periksa nilai kedua identitas pada generator g.
- **Batas & asumsi:** Contoh n=5 di C; penambahan indeks dilakukan modulo 5, bukan sebagai dimensi representasi. Batas khusus Dual dan tensor cyclic: contoh χ1⊗χ2=χ0 pada C3 menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-15A, B31-15B; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-15E tentang menambahkan indices modulo n untuk tensor, subbab berikut B31-16A (Balanced quotient induction) mengerjakan mengambil free symbols g⊗w linear di w; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-15E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 16: Induksi melalui cosets</strong></summary>

**Catatan:** Induced representation dibangun sebagai balanced tensor, bukan formula karakter tanpa ruang. Definisi Bab: H≤G, W H-module; Ind_H^G W=C[G]⊗_(C[H])W; gh⊗w=g⊗hw. Batas Bab: H finite index otomatis; balanced module tensor dirujuk Buku26 dengan konstruksi lokal.

<details>
<summary><strong>A. Balanced quotient induction</strong></summary>

**Catatan:** Catatan unit Balanced quotient induction: contoh Left cosets gH dipakai memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil free symbols g⊗w linear di w; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengambil free symbols g⊗w linear di w dan memaksakan gh⊗w=g⊗hw pada unit Balanced quotient induction. Bukti capaian berupa G aksi left multiplication well-defined disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengambil free symbols g⊗w linear di w; • memaksakan gh⊗w=g⊗hw; • G aksi left multiplication well-defined
- **Definisi & notasi:** Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada unit Balanced quotient induction: mengambil free symbols g⊗w linear di w. Notasi lokal: Ind W=C[G]⊗_(C[H])W.
- **Rumus & prosedur:** 1) Quotient symbols linear di w oleh gh⊗w−g⊗hw. Terapkan pada contoh kerja: Left cosets gH dipakai; uji relasi gh⊗w=g⊗hw dan catat asumsi yang dipakai. 2) Left multiplication a sends relation ke agh⊗w−ag⊗hw,sehingga aksi G turun. Cocokkan jawaban dengan fokus unit: memaksakan gh⊗w=g⊗hw; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi gh⊗w=g⊗hw.
- **Contoh & latihan:** Contoh: Left cosets gH dipakai. H=〈(12)〉≤S3 index3. Ind trivial mempunyai basis tiga cosets dan permutation aksi. Dimensions[G:H]·1=3; images generator memberi permutation matrices, dan character counts fixed cosets(3, 1, 0). Penyelesaian: Quotient symbols linear di w oleh gh⊗w−g⊗hw. Pemeriksaan: Left multiplication a sends relation ke agh⊗w−ag⊗hw,sehingga aksi G turun. Latihan: G aksi left multiplication well-defined. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Balanced quotient induction: contoh Left cosets gH dipakai menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-16B, B31-16C, B31-16D, B31-16E; Orientasi: Pada B31-16B (Coset basis induction), pembaca perlu memilih left coset representatives t; bekal dari B31-16A ialah mengambil free symbols g⊗w linear di w. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-16A→B31-16B dipertahankan: target meminta memilih left coset representatives t, dan bekal mengambil free symbols g⊗w linear di w dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-16: B31-16A (Balanced quotient induction) menetapkan bekal Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Coset basis induction</strong></summary>

**Catatan:** Catatan unit Coset basis induction: contoh dim Ind=[G:H]dim W memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih left coset representatives t; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memilih left coset representatives t dan decomposition C[G]=⊕t tC[H] pada unit Coset basis induction. Bukti capaian berupa memperoleh⊕t t⊗W disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memilih left coset representatives t; • decomposition C[G]=⊕t tC[H]; • memperoleh⊕t t⊗W
- **Definisi & notasi:** Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada unit Coset basis induction: memilih left coset representatives t. Notasi lokal: t representatives left cosets G/H.
- **Rumus & prosedur:** 1) Setiap g uniquely t h,sehingga C[G]=⊕t tC[H] sebagai right module. Terapkan pada contoh kerja: dim Ind=[G:H]dim W; uji relasi C[G]=⊕t dan catat asumsi yang dipakai. 2) Tensor tiap summand dengan W memberi⊕t W dan dimension[G:H]dim W. Cocokkan jawaban dengan fokus unit: decomposition C[G]=⊕t tC[H]; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi C[G]=⊕t.
- **Contoh & latihan:** Contoh: dim Ind=[G:H]dim W. H=〈(12)〉≤S3 index3. Ind trivial mempunyai basis tiga cosets dan permutation aksi. Dimensions[G:H]·1=3; images generator memberi permutation matrices, dan character counts fixed cosets(3, 1, 0). Penyelesaian: Setiap g uniquely t h,sehingga C[G]=⊕t tC[H] sebagai right module. Pemeriksaan: Tensor tiap summand dengan W memberi⊕t W dan dimension[G:H]dim W. Latihan: memperoleh⊕t t⊗W. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Coset basis induction: contoh dim Ind=[G:H]dim W menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-16A; Pemakai: B31-16C, B31-16D, B31-16E; Orientasi: Pada B31-16C (Matrix action cosets), pembaca perlu menulis gt=t′h; bekal dari B31-16B ialah memilih left coset representatives t. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-16B→B31-16C dipertahankan: target meminta menulis gt=t′h, dan bekal memilih left coset representatives t dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-16: B31-16B (Coset basis induction) menetapkan bekal Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada unit…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Matrix action cosets</strong></summary>

**Catatan:** Catatan unit Matrix action cosets: contoh Ind trivial adalah permutation module G/H memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis gt=t′h; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan g pada t⊗w menjadi t′h⊗w=t′⊗hw dan memeriksa alasannya pada “Matrix aksi cosets”.
- **Poin bahasan:** • menulis gt=t′h; • mengirim t⊗w ke t′⊗hw; • menjaga multiplication; • membedakan pilihan representatives
- **Definisi & notasi:** Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada unit Matrix action cosets: menulis gt=t′h. Notasi lokal: gt=t′h dengan h∈H.
- **Rumus & prosedur:** 1) Apply g pada t⊗w menjadi t′h⊗w=t′⊗hw. Terapkan pada contoh kerja: Ind trivial adalah permutation module G/H; uji relasi gt=t′h dan catat asumsi yang dipakai. 2) Masukkan matrix aksi h sebagai block dari column t ke row t′; relasi quotient menjamin multiplication. Cocokkan jawaban dengan fokus unit: mengirim t⊗w ke t′⊗hw; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi gt=t′h.
- **Contoh & latihan:** Contoh: Ind trivial adalah permutation module G/H. H=〈(12)〉≤S3 index3. Ind trivial mempunyai basis tiga cosets dan permutation aksi. Dimensions[G:H]·1=3; images generator memberi permutation matrices, dan character counts fixed cosets(3, 1, 0). Penyelesaian: Apply g pada t⊗w menjadi t′h⊗w=t′⊗hw. Pemeriksaan: Masukkan matrix aksi h sebagai block dari column t ke row t′; relasi quotient menjamin multiplication. Latihan: menjaga multiplication. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Matrix action cosets: contoh Ind trivial adalah permutation module G/H menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-16A, B31-16B; Pemakai: B31-16D, B31-16E; Orientasi: Pada B31-16D (Induction dari trivial subgroup), pembaca perlu memakai H={1}, W=C; bekal dari B31-16C ialah menulis gt=t′h. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-16C→B31-16D dipertahankan: target meminta memakai H={1}, W=C, dan bekal menulis gt=t′h dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-16: B31-16C (Matrix action cosets) menetapkan bekal Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada unit…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Induction dari trivial subgroup</strong></summary>

**Catatan:** Catatan unit Induction dari trivial subgroup: contoh Ind_1^G 1=C[G] memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai H={1}, W=C; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan induksi trivial dari subgroup identitas sama dengan representasi reguler melalui isomorfisme basis.
- **Poin bahasan:** • memakai H={1}, W=C; • memperoleh regular module; • cocokkan dimension dan character
- **Definisi & notasi:** Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada unit Induction dari trivial subgroup: memakai H={1}, W=C. Notasi lokal: H={1}, W=C.
- **Rumus & prosedur:** 1) Balanced relations hanya scalars sehingga eg⊗1 menjadi basis indexed G. Terapkan pada contoh kerja: Ind_1^G 1=C[G]; uji relasi H={1} dan catat asumsi yang dipakai. 2) Left aksi permutes basis via g′g,tepat reguler kiri module. Cocokkan jawaban dengan fokus unit: memperoleh regular module; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi H={1}.
- **Contoh & latihan:** Contoh: Induksi dari subgroup identitas ke C3 memberi basis 1⊗1, g⊗1, g²⊗1 dan aksi g memutar ketiga basis, yakni regular representation. Latihan: Tulis matriks aksi generator pada basis coset tersebut dan hitung trace-nya pada 1, g, g².
- **Batas & asumsi:** G berhingga dan medan C; subgroup identitas mempunyai index ∣G∣ sehingga dimensi induksi ∣G∣. Batas khusus Induction dari trivial subgroup: contoh Ind_1^G 1=C[G] menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-16A, B31-16B, B31-16C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-16D tentang memakai H={1}, W=C, subbab berikut B31-16E (Transitivity induction) mengerjakan memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-16D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

<details>
<summary><strong>E. Transitivity induction</strong></summary>

**Catatan:** Catatan unit Transitivity induction: contoh Dimension indices multiply,tetapi proof map tetap diperlukan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G dan memeriksa balancing pada unit Transitivity induction. Bukti capaian berupa membangun invers disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G; • memeriksa balancing; • membangun invers
- **Definisi & notasi:** Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada unit Transitivity induction: memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G. Notasi lokal: H≤K≤G.
- **Rumus & prosedur:** 1) Map g⊗ (k⊗w)↦gk⊗w menghormati kedua balancing relations. Terapkan pada contoh kerja: Dimension indices multiply,tetapi proof map tetap diperlukan; uji relasi H≤K≤G dan catat asumsi yang dipakai. 2) Invers g⊗w↦g⊗ (1⊗w) mempunyai kedua compositions identity pada generators. Cocokkan jawaban dengan fokus unit: memeriksa balancing; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi H≤K≤G.
- **Contoh & latihan:** Contoh: Dimension indices multiply,tetapi proof map tetap diperlukan. Penyelesaian: Map g⊗ (k⊗w)↦gk⊗w menghormati kedua balancing relations. Pemeriksaan: Invers g⊗w↦g⊗ (1⊗w) mempunyai kedua compositions identity pada generators. Latihan: membangun invers. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Transitivity induction: contoh Dimension indices multiply,tetapi proof map tetap diperlukan menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-16A, B31-16B, B31-16C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-16E tentang memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G, subbab berikut B31-17A (Restriction Hom ke unit coset) mengerjakan memakai h⊗w=1⊗hw; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-16E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 17: Frobenius reciprocity elementer</strong></summary>

**Catatan:** Bijection Hom dibuktikan lewat restriction pada 1⊗W. Definisi Bab: HomG(Ind_H^G W, V)≅HomH(W, Res_H V); F↦(w↦F(1⊗w)). Batas Bab: Arah maps dan H-action harus cocok.

<details>
<summary><strong>A. Restriction Hom ke unit coset</strong></summary>

**Catatan:** Catatan unit Restriction Hom ke unit coset: contoh Tidak memilih value independent untuk tiap coset memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai h⊗w=1⊗hw; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai h⊗w=1⊗hw dan membuktikan H-equivariance pada unit Restriction Hom ke unit coset. Bukti capaian berupa linearity obvious disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai h⊗w=1⊗hw; • membuktikan H-equivariance; • linearity obvious
- **Definisi & notasi:** Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang dijawab pada unit Restriction Hom ke unit coset: memakai h⊗w=1⊗hw. Notasi lokal: F:Ind W→V G-linear.
- **Rumus & prosedur:** 1) f(w)=F(1⊗w); f(hw)=F(h⊗w)=hF(1⊗w). Terapkan pada contoh kerja: Tidak memilih value independent untuk tiap coset; uji relasi h⊗w=1⊗hw dan catat asumsi yang dipakai. 2) Jadi f H-linear,memberi restriction Hom map. Cocokkan jawaban dengan fokus unit: membuktikan H-equivariance; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi h⊗w=1⊗hw.
- **Contoh & latihan:** Contoh: Tidak memilih value independent untuk tiap coset. Penyelesaian: f(w)=F(1⊗w); f(hw)=F(h⊗w)=hF(1⊗w). Pemeriksaan: Jadi f H-linear,memberi restriction Hom map. Latihan: linearity obvious. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Restriction Hom ke unit coset: contoh Tidak memilih value independent untuk tiap coset menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-17B, B31-17C, B31-17D, B31-17E; Orientasi: Pada B31-17B (Membangun inverse reciprocity), pembaca perlu dari f H-linear tetapkan F(g⊗w)=g f(w); bekal dari B31-17A ialah memakai h⊗w=1⊗hw. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-17A→B31-17B dipertahankan: target meminta dari f H-linear tetapkan F(g⊗w)=g f(w), dan bekal memakai h⊗w=1⊗hw dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-17: B31-17A (Restriction Hom ke unit coset) menetapkan bekal Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Membangun inverse reciprocity</strong></summary>

**Catatan:** Catatan unit Membangun inverse reciprocity: F(gh⊗w)=gh f(w)=g f(hw). Gunakan ilustrasi tersebut untuk dari f H-linear tetapkan F(g⊗w)=g f(w); jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan F(g⊗w)=g f(w); gh f(w)=g f(hw) membuktikan relasi seimbang dan memeriksa alasannya pada “Membangun invers reciprocity”.
- **Poin bahasan:** • dari f H-linear tetapkan F(g⊗w)=g f(w); • memeriksa relasi seimbang; • memperoleh G-linearity
- **Definisi & notasi:** Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang dijawab pada unit Membangun inverse reciprocity: dari f H-linear tetapkan F(g⊗w)=g f(w). Notasi lokal: f:W→Res V H-linear.
- **Rumus & prosedur:** 1) Tetapkan F(g⊗w)=g f(w); gh f(w)=g f(hw) membuktikan relasi seimbang. Terapkan pada contoh kerja: dari f H-linear tetapkan F(g⊗w)=g f(w); memeriksa relasi seimbang; memperoleh G-linearity; uji relasi F(g⊗w)=g dan catat asumsi yang dipakai. 2) Formula F(a g⊗w)=aF(g⊗w) memberi G-equivariance. Cocokkan jawaban dengan fokus unit: memeriksa relasi seimbang; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi F(g⊗w)=g.
- **Contoh & latihan:** Contoh: F(gh⊗w)=gh f(w)=g f(hw). Restrict standard ke C2 menjadi eigenlines+1 dan −1. Reciprocity memberi multiplicity standard dalam Ind1 dan Indsign masing-masing1. Lengkapi dengan trivial/sign S3 untuk Ind1=1⊕W dan Indsign=sign⊕W. Penyelesaian: Tetapkan F(g⊗w)=g f(w); gh f(w)=g f(hw) membuktikan relasi seimbang. Pemeriksaan: Formula F(a g⊗w)=aF(g⊗w) memberi G-equivariance. Latihan: memperoleh G-linearity. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Membangun inverse reciprocity: F(gh⊗w)=gh f(w)=g f(hw). Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-17A; Pemakai: B31-17C, B31-17D, B31-17E; Orientasi: Pada B31-17C (Dua maps inverse), pembaca perlu menghitung pada 1⊗w dan g⊗w; bekal dari B31-17B ialah dari f H-linear tetapkan F(g⊗w)=g f(w). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-17B→B31-17C dipertahankan: target meminta menghitung pada 1⊗w dan g⊗w, dan bekal dari f H-linear tetapkan F(g⊗w)=g f(w) dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-17: B31-17B (Membangun inverse reciprocity) menetapkan bekal Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Dua maps inverse</strong></summary>

**Catatan:** Catatan unit Dua maps inverse: contoh Tidak sekadar equality dimensions memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung pada 1⊗w dan g⊗w; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menghitung pada 1⊗w dan g⊗w dan memakai generators spanning pada unit Dua maps inverse. Bukti capaian berupa memperoleh isomorphism ruang Hom disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menghitung pada 1⊗w dan g⊗w; • memakai generators spanning; • memperoleh isomorphism ruang Hom
- **Definisi & notasi:** Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang dijawab pada unit Dua maps inverse: menghitung pada 1⊗w dan g⊗w. Notasi lokal: Maps F↦f dan f↦F.
- **Rumus & prosedur:** 1) Starting f,evaluation F(1⊗w)=f(w). Terapkan pada contoh kerja: Tidak sekadar equality dimensions; uji relasi F(1⊗w)=f(w) dan catat asumsi yang dipakai. 2) Starting F,G-linearity memberi gF(1⊗w)=F(g⊗w); generators span sehingga recovered F. Cocokkan jawaban dengan fokus unit: memakai generators spanning; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi F(1⊗w)=f(w).
- **Contoh & latihan:** Contoh: Tidak sekadar equality dimensions. Restrict standard ke C2 menjadi eigenlines+1 dan −1. Reciprocity memberi multiplicity standard dalam Ind1 dan Indsign masing-masing1. Lengkapi dengan trivial/sign S3 untuk Ind1=1⊕W dan Indsign=sign⊕W. Penyelesaian: Starting f,evaluation F(1⊗w)=f(w). Pemeriksaan: Starting F,G-linearity memberi gF(1⊗w)=F(g⊗w); generators span sehingga recovered F. Latihan: memperoleh isomorphism ruang Hom. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Dua maps inverse: contoh Tidak sekadar equality dimensions menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-17A, B31-17B; Pemakai: B31-17D, B31-17E; Orientasi: Pada B31-17D (Character reciprocity), pembaca perlu menerapkan Hom hasil kali dalam formula; bekal dari B31-17C ialah menghitung pada 1⊗w dan g⊗w. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-17C→B31-17D dipertahankan: target meminta menerapkan Hom hasil kali dalam formula, dan bekal menghitung pada 1⊗w dan g⊗w dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-17: B31-17C (Dua maps inverse) menetapkan bekal Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang dijawab pada unit…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Character reciprocity</strong></summary>

**Catatan:** Catatan unit Character reciprocity: contoh Representasi kompleks biasa saja memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menerapkan Hom hasil kali dalam formula; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menerapkan Hom hasil kali dalam formula dan memperoleh〈χIndW, χV〉G=〈χW, χResV〉H pada unit Character reciprocity. Bukti capaian berupa menulis bobot masing-masing disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menerapkan Hom hasil kali dalam formula; • memperoleh〈χIndW, χV〉G=〈χW, χResV〉H; • menulis bobot masing-masing
- **Definisi & notasi:** Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang dijawab pada unit Character reciprocity: menerapkan Hom hasil kali dalam formula. Notasi lokal: 〈χIndW, χV〉G.
- **Rumus & prosedur:** 1) Hom trace formula mengubah left member ke dim HomG(Ind W,V). Terapkan pada contoh kerja: Representasi kompleks biasa saja; uji relasi χV〉G=〈χW dan catat asumsi yang dipakai. 2) Reciprocity Hom menyamakannya dengan dim HomH(W,Res V),lalu ke hasil kali dalam H. Cocokkan jawaban dengan fokus unit: memperoleh〈χIndW, χV〉G=〈χW, χResV〉H; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi χV〉G=〈χW.
- **Contoh & latihan:** Contoh: Representasi kompleks biasa saja. Restrict standard ke C2 menjadi eigenlines+1 dan −1. Reciprocity memberi multiplicity standard dalam Ind1 dan Indsign masing-masing1. Lengkapi dengan trivial/sign S3 untuk Ind1=1⊕W dan Indsign=sign⊕W. Penyelesaian: Hom trace formula mengubah left member ke dim HomG(Ind W,V). Pemeriksaan: Reciprocity Hom menyamakannya dengan dim HomH(W,Res V),lalu ke hasil kali dalam H. Latihan: menulis bobot masing-masing. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Character reciprocity: contoh Representasi kompleks biasa saja menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-17A, B31-17B, B31-17C; Pemakai: B31-17E; Orientasi: Pada B31-17E (Contoh Ind C2 ke S3), pembaca perlu Res standard ke transposition subgroup memiliki eigenvalues1, −1; bekal dari B31-17D ialah menerapkan Hom hasil kali dalam formula. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-17D→B31-17E dipertahankan: target meminta Res standard ke transposition subgroup memiliki eigenvalues1, −1, dan bekal menerapkan Hom hasil kali dalam formula dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-17: B31-17D (Character reciprocity) menetapkan bekal Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang dijawab pada…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Contoh Ind C2 ke S3</strong></summary>

**Catatan:** Catatan unit Contoh Ind C2 ke S3: Ind sign=sign⊕standard,masing-masing dimension3. Gunakan ilustrasi tersebut untuk Res standard ke transposition subgroup memiliki eigenvalues1, −1; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dekomposisi induksi tanda C2 ke S3 menggunakan Frobenius reciprocity.
- **Poin bahasan:** • Res standard ke transposition subgroup memiliki eigenvalues1, −1; • multiplicities lewat reciprocity; • Ind trivial=1⊕standard
- **Definisi & notasi:** Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang dijawab pada unit Contoh Ind C2 ke S3: Res standard ke transposition subgroup memiliki eigenvalues1, −1. Notasi lokal: H=〈(12)〉≤S3.
- **Rumus & prosedur:** 1) Restrict standard memakai S eigenvalues1,−1,sehingga Res W=1⊕εH. Terapkan pada contoh kerja: Res standard ke transposition subgroup memiliki eigenvalues1,−1; multiplicities lewat reciprocity; Ind trivial=1⊕standard; uji relasi trivial=1⊕standard dan catat asumsi yang dipakai. 2) Reciprocity memberi Ind1=1⊕W,IndεH=ε⊕W,dengan dimensions3. Cocokkan jawaban dengan fokus unit: multiplicities lewat reciprocity; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi trivial=1⊕standard.
- **Contoh & latihan:** Contoh: Untuk H=〈(12)〉≤S3, restriksi standar ke H memuat eigenline tanda dan trivial sekali, sehingga Ind_H sign=sign⊕standar berdimensi 3. Latihan: Pakai reciprocity untuk menghitung multiplicity trivial S3 dalam Ind_H sign, lalu cocokkan jumlah dimensinya.
- **Batas & asumsi:** H subgroup transposisi berorde 2 dan seluruh karakter ordinary kompleks; index S3:H=3. Batas khusus Contoh Ind C2 ke S3: Ind sign=sign⊕standard,masing-masing dimension3. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-17A, B31-17B, B31-17C, B31-17D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-17E tentang Res standard ke transposition subgroup memiliki eigenvalues1, −1, subbab berikut B31-18A (Restriction standard ke C2) mengerjakan memakai S eigenvalues±1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-17E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 18: Restriksi dan branching S3</strong></summary>

**Catatan:** Pembatasan dapat memecah irrep meskipun tidak mengubah vector space. Definisi Bab: H=C2 atau C3 di S3; Res mempertahankan matrices hanya pada H. Batas Bab: Branching hanya contoh elementer, bukan symmetric-group theory umum.

<details>
<summary><strong>A. Restriction standard ke C2</strong></summary>

**Catatan:** Catatan unit Restriction standard ke C2: contoh Eigenline S untuk+1 adalah span(u+2v) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai S eigenvalues±1; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai S eigenvalues±1 dan memberi dua eigenlines pada unit Restriction standard ke C2. Bukti capaian berupa memperoleh 1⊕sign disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai S eigenvalues±1; • memberi dua eigenlines; • memperoleh 1⊕sign
- **Definisi & notasi:** Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya. Pertanyaan yang dijawab pada unit Restriction standard ke C2: memakai S eigenvalues±1. Notasi lokal: S=[[-1, 1], [0, 1]].
- **Rumus & prosedur:** 1) Solve(S−I)(a,b)=0 untuk b=2a,sehingga eigenline+1 span(u+2v). Terapkan pada contoh kerja: Eigenline S untuk+1 adalah span(u+2v); uji relasi Solve(S−I)(a,b)=0 dan catat asumsi yang dipakai. 2) Solve(S+I)(a,b)=0 memberi b=0,eigenline−1 span u. Cocokkan jawaban dengan fokus unit: memberi dua eigenlines; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Solve(S−I)(a,b)=0.
- **Contoh & latihan:** Contoh: Eigenline S untuk+1 adalah span(u+2v). Standard restricted C3 mempunyai eigenvaluesζ, ζ² dari R minimal polynomial X²+X+1. Sum dimensions1+1=2. Restricted sign S3 ke A3 trivial, memperlihatkan restriction dapat menambah kernel relatif subgroup. Penyelesaian: Solve(S−I)(a,b)=0 untuk b=2a,sehingga eigenline+1 span(u+2v). Pemeriksaan: Solve(S+I)(a,b)=0 memberi b=0,eigenline−1 span u. Latihan: memperoleh 1⊕sign. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Restriction standard ke C2: contoh Eigenline S untuk+1 adalah span(u+2v) menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-18B, B31-18C, B31-18D, B31-18E; Orientasi: Pada B31-18B (Restriction standard ke C3), pembaca perlu memakai R minimal X²+X+1; bekal dari B31-18A ialah memakai S eigenvalues±1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-18A→B31-18B dipertahankan: target meminta memakai R minimal X²+X+1, dan bekal memakai S eigenvalues±1 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-18: B31-18A (Restriction standard ke C2) menetapkan bekal Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya.…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Restriction standard ke C3</strong></summary>

**Catatan:** Catatan unit Restriction standard ke C3: contoh Atas R eigenlines complex tidak tersedia memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai R minimal X²+X+1; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat memakai R minimal X²+X+1 dan dua eigenvaluesζ, ζ² pada unit Restriction standard ke C3. Bukti capaian berupa memperolehχ1⊕χ2 disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • memakai R minimal X²+X+1; • dua eigenvaluesζ, ζ²; • memperolehχ1⊕χ2
- **Definisi & notasi:** Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya. Pertanyaan yang dijawab pada unit Restriction standard ke C3: memakai R minimal X²+X+1. Notasi lokal: R²+R+I=0.
- **Rumus & prosedur:** 1) Atas C roots X²+X+1 adalahζ,ζ² distinct. Terapkan pada contoh kerja: Atas R eigenlines complex tidak tersedia; uji relasi R²+R+I=0 dan catat asumsi yang dipakai. 2) Decompose W menjadi dua eigenlines,memberi Res_C3 W=χ1⊕χ2. Cocokkan jawaban dengan fokus unit: dua eigenvaluesζ, ζ²; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi R²+R+I=0.
- **Contoh & latihan:** Contoh: Atas R eigenlines complex tidak tersedia. Standard restricted C3 mempunyai eigenvaluesζ, ζ² dari R minimal polynomial X²+X+1. Sum dimensions1+1=2. Restricted sign S3 ke A3 trivial, memperlihatkan restriction dapat menambah kernel relatif subgroup. Penyelesaian: Atas C roots X²+X+1 adalahζ,ζ² distinct. Pemeriksaan: Decompose W menjadi dua eigenlines,memberi Res_C3 W=χ1⊕χ2. Latihan: memperolehχ1⊕χ2. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Restriction standard ke C3: contoh Atas R eigenlines complex tidak tersedia menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-18A; Pemakai: B31-18E; Orientasi: Pada B31-18E (Menguji branching dimensions), pembaca perlu jumlah dimension summands sama original; bekal dari B31-18B ialah memakai R minimal X²+X+1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-18B→B31-18E dipertahankan: target meminta jumlah dimension summands sama original, dan bekal memakai R minimal X²+X+1 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-18: B31-18B (Restriction standard ke C3) menetapkan bekal Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya.…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Restriction bukan faithful criterion otomatis</strong></summary>

**Catatan:** Catatan unit Restriction bukan faithful criterion otomatis: contoh Faithfulness dihitung sebagai irisan kernel dengan H memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil sign S3 terbatas A3; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengambil sign S3 terbatas A3 dan menjadi trivial pada unit Restriction bukan faithful criterion otomatis. Bukti capaian berupa kernel bertambah relatif subgroup disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengambil sign S3 terbatas A3; • menjadi trivial; • kernel bertambah relatif subgroup
- **Definisi & notasi:** Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya. Pertanyaan yang dijawab pada unit Restriction bukan faithful criterion otomatis: mengambil sign S3 terbatas A3. Notasi lokal: ker(Res_Hρ)=H∩kerρ.
- **Rumus & prosedur:** 1) Definition restriction membuat ρh=I iff h∈kerρ. Terapkan pada contoh kerja: Faithfulness dihitung sebagai irisan kernel dengan H; uji relasi ρh=I dan catat asumsi yang dipakai. 2) Pada sign S3,H=A3 seluruh subgroup di kernel,sehingga restriction trivial. Cocokkan jawaban dengan fokus unit: menjadi trivial; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρh=I.
- **Contoh & latihan:** Contoh: Faithfulness dihitung sebagai irisan kernel dengan H. Penyelesaian: Definition restriction membuat ρh=I iff h∈kerρ. Pemeriksaan: Pada sign S3,H=A3 seluruh subgroup di kernel,sehingga restriction trivial. Latihan: kernel bertambah relatif subgroup. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Restriction bukan faithful criterion otomatis: contoh Faithfulness dihitung sebagai irisan kernel dengan H menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-18A; Pemakai: B31-18E; Orientasi: Pada B31-18E (Menguji branching dimensions), pembaca perlu jumlah dimension summands sama original; bekal dari B31-18C ialah mengambil sign S3 terbatas A3. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-18C→B31-18E dipertahankan: target meminta jumlah dimension summands sama original, dan bekal mengambil sign S3 terbatas A3 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-18: B31-18C (Restriction bukan faithful criterion otomatis) menetapkan bekal Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Permutation induction comparison</strong></summary>

**Catatan:** Catatan unit Permutation induction comparison: contoh W sum-zero dan trivial line membagi induction memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengenali S3/C2 tiga points; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengenali S3/C2 tiga points dan map coset ke moved point stabilizer pada unit Permutation induction comparison. Bukti capaian berupa memperoleh permutation3 disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengenali S3/C2 tiga points; • map coset ke moved point stabilizer; • memperoleh permutation3
- **Definisi & notasi:** Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya. Pertanyaan yang dijawab pada unit Permutation induction comparison: mengenali S3/C2 tiga points. Notasi lokal: S3/H tiga cosets, H point stabilizer.
- **Rumus & prosedur:** 1) Map gH↦g(point0) well-defined dan bijective equivariant. Terapkan pada contoh kerja: W sum-zero dan trivial line membagi induction; uji relasi gH↦g(point0) dan catat asumsi yang dipakai. 2) Linear extension mengidentifikasi Ind_H1 dengan permutation module C³. Cocokkan jawaban dengan fokus unit: map coset ke moved point stabilizer; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi gH↦g(point0).
- **Contoh & latihan:** Contoh: W sum-zero dan trivial line membagi induction. Penyelesaian: Map gH↦g(point0) well-defined dan bijective equivariant. Pemeriksaan: Linear extension mengidentifikasi Ind_H1 dengan permutation module C³. Latihan: memperoleh permutation3. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Permutation induction comparison: contoh W sum-zero dan trivial line membagi induction menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-18A; Pemakai: B31-18E; Orientasi: Pada B31-18E (Menguji branching dimensions), pembaca perlu jumlah dimension summands sama original; bekal dari B31-18D ialah mengenali S3/C2 tiga points. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-18D→B31-18E dipertahankan: target meminta jumlah dimension summands sama original, dan bekal mengenali S3/C2 tiga points dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-18: B31-18D (Permutation induction comparison) menetapkan bekal Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Menguji branching dimensions</strong></summary>

**Catatan:** Catatan unit Menguji branching dimensions: Standard dim2 tetap2 pada semua restriction. Gunakan ilustrasi tersebut untuk jumlah dimension summands sama original; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung mj melalui inner products H dan memeriksa alasannya pada “Menguji branching dimensions”.
- **Poin bahasan:** • jumlah dimension summands sama original; • multiplicity dari inner products; • menolak character noninteger multiplicities
- **Definisi & notasi:** Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya. Pertanyaan yang dijawab pada unit Menguji branching dimensions: jumlah dimension summands sama original. Notasi lokal: Res V≅⊕j mjWj.
- **Rumus & prosedur:** 1) Hitung mj melalui inner products H. Terapkan pada contoh kerja: jumlah dimension summands sama original; multiplicity dari inner products; menolak character noninteger multiplicities; uji relasi V=Σmj dan catat asumsi yang dipakai. 2) Evaluasi identity character:dim V=Σmj dim Wj; noninteger/negative multiplicity membatalkan calon branching actual representation. Cocokkan jawaban dengan fokus unit: multiplicity dari inner products; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi V=Σmj.
- **Contoh & latihan:** Contoh: Standard dim2 tetap2 pada semua restriction. Standard restricted C3 mempunyai eigenvaluesζ, ζ² dari R minimal polynomial X²+X+1. Sum dimensions1+1=2. Restricted sign S3 ke A3 trivial, memperlihatkan restriction dapat menambah kernel relatif subgroup. Penyelesaian: Hitung mj melalui inner products H. Pemeriksaan: Evaluasi identity character:dim V=Σmj dim Wj; noninteger/negative multiplicity membatalkan calon branching actual representation. Latihan: menolak character noninteger multiplicities. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Menguji branching dimensions: Standard dim2 tetap2 pada semua restriction. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-18A, B31-18B, B31-18C, B31-18D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-18E tentang jumlah dimension summands sama original, subbab berikut B31-19A (Centrality coefficient character) mengerjakan mengonjugasi sum defining e_i; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-18E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 19: Projector isotypic dan central idempotents</strong></summary>

**Catatan:** Projector dihitung dari averaging dan orthogonality, bukan perintah software. Definisi Bab: e_i=(di/∣G∣)Σg χi(g⁻¹)g∈C[G]; Pi=ρ(e_i). Batas Bab: Pi memproyeksikan isotypic component, bukan satu copy arbitrary.

<details>
<summary><strong>A. Centrality coefficient character</strong></summary>

**Catatan:** Catatan unit Centrality coefficient character: contoh Schur memberi aksi scalar pada irrep Vj memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengonjugasi sum defining e_i; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat mengonjugasi sum defining e_i dan fungsi kelas membuat coefficients tetap pada unit Centrality coefficient character. Bukti capaian berupa memperoleh unsur center disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • mengonjugasi sum defining e_i; • fungsi kelas membuat coefficients tetap; • memperoleh unsur center
- **Definisi & notasi:** Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik yang sesuai. Pertanyaan yang dijawab pada unit Centrality coefficient character: mengonjugasi sum defining e_i. Notasi lokal: ei=(di/∣G∣)Σgχi(g⁻¹)g.
- **Rumus & prosedur:** 1) Conjugate h ei h⁻¹ dan reindex g↦hgh⁻¹. Terapkan pada contoh kerja: Schur memberi aksi scalar pada irrep Vj; uji relasi g↦hgh⁻¹ dan catat asumsi yang dipakai. 2) Class-function coefficients tidak berubah,sehingga ei central dan acts scalar pada irrep. Cocokkan jawaban dengan fokus unit: fungsi kelas membuat coefficients tetap; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi g↦hgh⁻¹.
- **Contoh & latihan:** Contoh: Schur memberi aksi scalar pada irrep Vj. Penyelesaian: Conjugate h ei h⁻¹ dan reindex g↦hgh⁻¹. Pemeriksaan: Class-function coefficients tidak berubah,sehingga ei central dan acts scalar pada irrep. Latihan: memperoleh unsur center. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Centrality coefficient character: contoh Schur memberi aksi scalar pada irrep Vj menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-19B, B31-19C, B31-19D, B31-19E; Orientasi: Pada B31-19B (Scalar central idempotent), pembaca perlu menghitung trace aksi e_i pada Vj; bekal dari B31-19A ialah mengonjugasi sum defining e_i. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-19A→B31-19B dipertahankan: target meminta menghitung trace aksi e_i pada Vj, dan bekal mengonjugasi sum defining e_i dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-19: B31-19A (Centrality coefficient character) menetapkan bekal Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Scalar central idempotent</strong></summary>

**Catatan:** Catatan unit Scalar central idempotent: contoh Ini membuktikan idempotent dan orthogonal pada regular setia module memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung trace aksi e_i pada Vj; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menghitung trace aksi e_i pada Vj dan orthogonality memberi diδij pada unit Scalar central idempotent. Bukti capaian berupa membagi dj disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menghitung trace aksi e_i pada Vj; • orthogonality memberi diδij; • membagi dj; • scalar aksiδij
- **Definisi & notasi:** Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik yang sesuai. Pertanyaan yang dijawab pada unit Scalar central idempotent: menghitung trace aksi e_i pada Vj. Notasi lokal: ei acting pada Vj.
- **Rumus & prosedur:** 1) Trace aksi equals di〈χi,χj〉=diδij. Terapkan pada contoh kerja: Ini membuktikan idempotent dan orthogonal pada regular setia module; uji relasi di〈χi,χj〉=diδij dan catat asumsi yang dipakai. 2) Schur scalar times dj equals trace; jika i=j,scalar1,selainnya0. Cocokkan jawaban dengan fokus unit: orthogonality memberi diδij; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi di〈χi,χj〉=diδij.
- **Contoh & latihan:** Contoh: Ini membuktikan idempotent dan orthogonal pada regular setia module. Penyelesaian: Trace aksi equals di〈χi,χj〉=diδij. Pemeriksaan: Schur scalar times dj equals trace; jika i=j,scalar1,selainnya0. Latihan: membagi dj. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Scalar central idempotent: contoh Ini membuktikan idempotent dan orthogonal pada regular setia module menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-19A; Pemakai: B31-19C, B31-19D, B31-19E; Orientasi: Pada B31-19C (Resolusi identitas projector), pembaca perlu semua irreps exhausted; bekal dari B31-19B ialah menghitung trace aksi e_i pada Vj. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-19B→B31-19C dipertahankan: target meminta semua irreps exhausted, dan bekal menghitung trace aksi e_i pada Vj dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-19: B31-19B (Scalar central idempotent) menetapkan bekal Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Resolusi identitas projector</strong></summary>

**Catatan:** Catatan unit Resolusi identitas projector: PiPj=δijPi dan image type i. Gunakan ilustrasi tersebut untuk semua irreps exhausted; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat semua irreps exhausted dan Σi ei acts identity pada regular pada unit Resolusi identitas projector. Bukti capaian berupa memperoleh Σei=1 disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • semua irreps exhausted; • Σi ei acts identity pada regular; • memperoleh Σei=1
- **Definisi & notasi:** Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik yang sesuai. Pertanyaan yang dijawab pada unit Resolusi identitas projector: semua irreps exhausted. Notasi lokal: Regular module setia.
- **Rumus & prosedur:** 1) Setiap ei ej dan Σei acts menurut scalarsδij dan 1 pada semua regular blocks. Terapkan pada contoh kerja: semua irreps exhausted; Σi ei acts identity pada regular; memperolehΣei=1; uji relasi Σei=1 dan catat asumsi yang dipakai. 2) Faithfulness left multiplication memberi ei ej=δij ei,Σei=1 dalam algebra. Cocokkan jawaban dengan fokus unit: Σi ei acts identity pada regular; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Σei=1.
- **Contoh & latihan:** Contoh: PiPj=δijPi dan image type i. Trivial central idempotent e1=(1/6)Σg g memberi all-ones/3 pada permutation C³. Rank1 adalah multiplicity trivial karena degree1. Standard projector I−e1 rank2, tetapi multiplicity standard1 karena degree2. Penyelesaian: Setiap ei ej dan Σei acts menurut scalarsδij dan 1 pada semua regular blocks. Pemeriksaan: Faithfulness left multiplication memberi ei ej=δij ei,Σei=1 dalam algebra. Latihan: memperoleh Σei=1. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Resolusi identitas projector: PiPj=δijPi dan image type i. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-19A, B31-19B; Pemakai: B31-19D, B31-19E; Orientasi: Pada B31-19D (Projection fixed vectors sebagai kasus), pembaca perlu memilih trivial irrep degree1; bekal dari B31-19C ialah semua irreps exhausted. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-19C→B31-19D dipertahankan: target meminta memilih trivial irrep degree1, dan bekal semua irreps exhausted dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-19: B31-19C (Resolusi identitas projector) menetapkan bekal Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Projection fixed vectors sebagai kasus</strong></summary>

**Catatan:** Catatan unit Projection fixed vectors sebagai kasus: contoh Pada permutation S3,P=(1/3)all-ones matrix memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih trivial irrep degree1; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan ρ untuk memperoleh average E dan memeriksa alasannya pada “Projection vektor tetap sebagai kasus”.
- **Poin bahasan:** • memilih trivial irrep degree1; • e_triv average; • imageV^G
- **Definisi & notasi:** Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik yang sesuai. Pertanyaan yang dijawab pada unit Projection fixed vectors sebagai kasus: memilih trivial irrep degree1. Notasi lokal: e_triv=Σg g/∣G∣.
- **Rumus & prosedur:** 1) Applyρ untuk memperoleh average E. Terapkan pada contoh kerja: Pada permutation S3,P=(1/3)all-ones matrix; uji relasi e_triv=Σg dan catat asumsi yang dipakai. 2) Image fixed V^G; pada permutation3 S3,Ev=(Σvi/3)(1,1,1),matrix all-ones/3. Cocokkan jawaban dengan fokus unit: e_triv average; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi e_triv=Σg.
- **Contoh & latihan:** Contoh: Pada permutation S3, P=(1/3)all-ones matrix. Trivial central idempotent e1=(1/6)Σg g memberi all-ones/3 pada permutation C³. Rank1 adalah multiplicity trivial karena degree1. Standard projector I−e1 rank2, tetapi multiplicity standard1 karena degree2. Penyelesaian: Applyρ untuk memperoleh average E. Pemeriksaan: Image fixed V^G; pada permutation3 S3,Ev=(Σvi/3)(1,1,1),matrix all-ones/3. Latihan: imageV^G. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Projection fixed vectors sebagai kasus: contoh Pada permutation S3,P=(1/3)all-ones matrix menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-19A, B31-19B, B31-19C; Pemakai: B31-19E; Orientasi: Pada B31-19E (Multiplicity versus rank projector), pembaca perlu rank Pi=mi di; bekal dari B31-19D ialah memilih trivial irrep degree1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-19D→B31-19E dipertahankan: target meminta rank Pi=mi di, dan bekal memilih trivial irrep degree1 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-19: B31-19D (Projection fixed vectors sebagai kasus) menetapkan bekal Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Multiplicity versus rank projector</strong></summary>

**Catatan:** Catatan unit Multiplicity versus rank projector: Standard isotypic di regular S3 rank4,multiplicity2. Gunakan ilustrasi tersebut untuk rank Pi=mi di; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat rank Pi=mi di dan trace Pi sama rank pada unit Multiplicity versus rank projector. Bukti capaian berupa membagi di untuk multiplicity disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • rank Pi=mi di; • trace Pi sama rank; • membagi di untuk multiplicity
- **Definisi & notasi:** Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik yang sesuai. Pertanyaan yang dijawab pada unit Multiplicity versus rank projector: rank Pi=mi di. Notasi lokal: Pi=ρ(ei), V[i]≅Vi^mi.
- **Rumus & prosedur:** 1) Pi identity pada type i dan nol pada types lain. Terapkan pada contoh kerja: rank Pi=mi di; trace Pi sama rank; membagi di untuk multiplicity; uji relasi Pi=mi dan catat asumsi yang dipakai. 2) Rank Pi=dim V[i]=mi di; divide di untuk multiplicity,bukan menyamakannya dengan rank. Cocokkan jawaban dengan fokus unit: trace Pi sama rank; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Pi=mi.
- **Contoh & latihan:** Contoh: rank Pi=mi di; trace Pi sama rank; membagi di untuk multiplicity. Penyelesaian: Pi identity pada type i dan nol pada types lain. Pemeriksaan: Rank Pi=dim V[i]=mi di; divide di untuk multiplicity,bukan menyamakannya dengan rank. Latihan: membagi di untuk multiplicity. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Multiplicity versus rank projector: Standard isotypic di regular S3 rank4,multiplicity2. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-07D, B31-19A, B31-19B, B31-19C, B31-19D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-19E tentang rank Pi=mi di, subbab berikut B31-20A (Dossier presentation dan character) mengerjakan membangun R, S standard S3; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-19E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>

<details>
<summary><strong>Bab 20: Dossier representasi finite</strong></summary>

**Catatan:** Sertifikat matrix, karakter dan theorem dipisahkan dari source software. Definisi Bab: Seluruh dossier ordinary complex, kelas dan sizes tertulis; exceptions modular diberi field. Batas Bab: Tidak membangun Lie characters, modular character theory atau algoritme GAP.

<details>
<summary><strong>A. Dossier presentation dan character</strong></summary>

**Catatan:** Catatan unit Dossier presentation dan character: contoh Tiga calculations bukan proof orthogonality umum; theorem dari Hom averaging memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membangun R, S standard S3; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung R, S standard lalu tiga relations dan memeriksa alasannya pada “Dossier presentation dan character”.
- **Poin bahasan:** • membangun R, S standard S3; • memeriksa relasi; • menghitung tiga trace dan Gram
- **Definisi & notasi:** Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta menandai secara terpisah pengecualian modular. Pertanyaan yang dijawab pada unit Dossier presentation dan character: membangun R, S standard S3. Notasi lokal: Presentation r³=s²=1, srs=r⁻¹.
- **Rumus & prosedur:** 1) Hitung R,S standard lalu tiga relations. Terapkan pada contoh kerja: Tiga calculations bukan proof orthogonality umum; theorem dari Hom averaging; uji relasi r³=s²=1 dan catat asumsi yang dipakai. 2) Trace pada I,S,R memberi(2,0,−1); weighted Gram menguji tabel contoh,tanpa menggantikan proof general. Cocokkan jawaban dengan fokus unit: memeriksa relasi; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi r³=s²=1.
- **Contoh & latihan:** Contoh: Tiga calculations bukan proof orthogonality umum; theorem dari Hom averaging. Penyelesaian: Hitung R,S standard lalu tiga relations. Pemeriksaan: Trace pada I,S,R memberi(2,0,−1); weighted Gram menguji tabel contoh,tanpa menggantikan proof general. Latihan: menghitung tiga trace dan Gram. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Dossier presentation dan character: contoh Tiga calculations bukan proof orthogonality umum; theorem dari Hom averaging menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: —; Pemakai: B31-20B, B31-20C, B31-20D, B31-20E; Orientasi: Pada B31-20B (Dossier dekomposisi permutation), pembaca perlu memisahkan fixed line dan sum-zero plane; bekal dari B31-20A ialah membangun R, S standard S3. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-20A→B31-20B dipertahankan: target meminta memisahkan fixed line dan sum-zero plane, dan bekal membangun R, S standard S3 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-20: B31-20A (Dossier presentation dan character) menetapkan bekal Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>B. Dossier dekomposisi permutation</strong></summary>

**Catatan:** Catatan unit Dossier dekomposisi permutation: contoh Pbar pada plane complement dapat dihitung explicit memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memisahkan fixed line dan sum-zero plane; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi Pdiag²=Pdiag dan commute dengan permutation matrices dan memeriksa alasannya pada “Dossier dekomposisi permutation”.
- **Poin bahasan:** • memisahkan fixed line dan sum-zero plane; • menulis intertwiners inclusion/projection; • memperoleh character sum
- **Definisi & notasi:** Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta menandai secara terpisah pengecualian modular. Pertanyaan yang dijawab pada unit Dossier dekomposisi permutation: memisahkan fixed line dan sum-zero plane. Notasi lokal: Pdiag(v)=(Σvi/3)(1, 1, 1).
- **Rumus & prosedur:** 1) Verify Pdiag²=Pdiag dan commute dengan permutation matrices. Terapkan pada contoh kerja: Pbar pada plane complement dapat dihitung explicit; uji relasi Pdiag²=Pdiag dan catat asumsi yang dipakai. 2) Image diagonal trivial dan kernel sum-zero standard,memberi C³≅1⊕W. Cocokkan jawaban dengan fokus unit: menulis intertwiners inclusion/projection; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi Pdiag²=Pdiag.
- **Contoh & latihan:** Contoh: Pbar pada plane complement dapat dihitung explicit. Penyelesaian: Verify Pdiag²=Pdiag dan commute dengan permutation matrices. Pemeriksaan: Image diagonal trivial dan kernel sum-zero standard,memberi C³≅1⊕W. Latihan: memperoleh character sum. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Dossier dekomposisi permutation: contoh Pbar pada plane complement dapat dihitung explicit menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-20A; Pemakai: B31-20C, B31-20E; Orientasi: Pada B31-20C (Dossier regular dan completeness), pembaca perlu menyusun dimensions1, 1, 2; bekal dari B31-20B ialah memisahkan fixed line dan sum-zero plane. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-20B→B31-20C dipertahankan: target meminta menyusun dimensions1, 1, 2, dan bekal memisahkan fixed line dan sum-zero plane dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-20: B31-20B (Dossier dekomposisi permutation) menetapkan bekal Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>C. Dossier regular dan completeness</strong></summary>

**Catatan:** Catatan unit Dossier regular dan completeness: contoh Jangan menganggap software urutan baris sebagai labels memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyusun dimensions1, 1, 2; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca dapat menyusun dimensions1, 1, 2 dan menghitung multiplicities regular pada unit Dossier regular dan completeness. Bukti capaian berupa membuktikan table exhaustive memakai class count disertai penjelasan atas asumsi yang dipakai.
- **Poin bahasan:** • menyusun dimensions1, 1, 2; • menghitung multiplicities regular; • membuktikan table exhaustive memakai class count
- **Definisi & notasi:** Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta menandai secara terpisah pengecualian modular. Pertanyaan yang dijawab pada unit Dossier regular dan completeness: menyusun dimensions1, 1, 2. Notasi lokal: Regular S3, classes sizes1, 3, 2.
- **Rumus & prosedur:** 1) Inner products reg row(6,0,0) memberi multiplicities1,1,2. Terapkan pada contoh kerja: Jangan menganggap software urutan baris sebagai labels; uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Dimension sum6 dan class-count theorem membuktikan tiga irrep exhaustive. Cocokkan jawaban dengan fokus unit: menghitung multiplicities regular; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Jangan menganggap software urutan baris sebagai labels. Penyelesaian: Inner products reg row(6,0,0) memberi multiplicities1,1,2. Pemeriksaan: Dimension sum6 dan class-count theorem membuktikan tiga irrep exhaustive. Latihan: membuktikan table exhaustive memakai class count. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Dossier regular dan completeness: contoh Jangan menganggap software urutan baris sebagai labels menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-20A, B31-20B; Pemakai: B31-20E; Orientasi: Pada B31-20E (Peta pemilik representasi), pembaca perlu merujuk konjugasi grup Buku13–15 dan tensor29; bekal dari B31-20C ialah menyusun dimensions1, 1, 2. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-20C→B31-20E dipertahankan: target meminta merujuk konjugasi grup Buku13–15 dan tensor29, dan bekal menyusun dimensions1, 1, 2 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-20: B31-20C (Dossier regular dan completeness) menetapkan bekal Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>D. Dossier hipotesis Maschke</strong></summary>

**Catatan:** Catatan unit Dossier hipotesis Maschke: contoh Char k membagi orde grup adalah sumber kegagalan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengulang J C2 atas F2; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu mengenumerasi vectors fixed J menghasilkan 0, e1 dan memeriksa alasannya pada “Dossier hipotesis Maschke”.
- **Poin bahasan:** • mengulang J C2 atas F2; • mencari semua eigenvectors; • membuktikan no invariant complement
- **Definisi & notasi:** Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta menandai secara terpisah pengecualian modular. Pertanyaan yang dijawab pada unit Dossier hipotesis Maschke: mengulang J C2 atas F2. Notasi lokal: J di F2.
- **Rumus & prosedur:** 1) Enumerasi vectors fixed J menghasilkan 0,e1. Terapkan pada contoh kerja: Char k membagi orde grup adalah sumber kegagalan; uji relasi ρ(gh)=ρ(g)ρ(h) dan catat asumsi yang dipakai. 2) Complement invariant ke line e1 membutuhkan nonzero fixed vector lain,tidak ada; hipotesis nonmodular gagal. Cocokkan jawaban dengan fokus unit: mencari semua eigenvectors; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρ(g)ρ(h).
- **Contoh & latihan:** Contoh: Char k membagi orde grup adalah sumber kegagalan. Penyelesaian: Enumerasi vectors fixed J menghasilkan 0,e1. Pemeriksaan: Complement invariant ke line e1 membutuhkan nonzero fixed vector lain,tidak ada; hipotesis nonmodular gagal. Latihan: membuktikan no invariant complement. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** k=F2, G=C2; tidak mengklaim tabel ordinary sebagai modular decomposition. Batas khusus Dossier hipotesis Maschke: contoh Char k membagi orde grup adalah sumber kegagalan menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-20A; Pemakai: B31-20E; Orientasi: Pada B31-20E (Peta pemilik representasi), pembaca perlu merujuk konjugasi grup Buku13–15 dan tensor29; bekal dari B31-20D ialah mengulang J C2 atas F2. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-20D→B31-20E dipertahankan: target meminta merujuk konjugasi grup Buku13–15 dan tensor29, dan bekal mengulang J C2 atas F2 dipakai dalam alasan review: Dipertahankan dari kartu dependensi B31-20: B31-20D (Dossier hipotesis Maschke) menetapkan bekal Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta menandai…. Ini prasyarat konten, bukan sekadar kedekatan topik

</details>

<details>
<summary><strong>E. Peta pemilik representasi</strong></summary>

**Catatan:** Catatan unit Peta pemilik representasi: contoh Tidak mengulang construction grup hasil bagi atau teori aljabar Lie memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk merujuk konjugasi grup Buku13–15 dan tensor29; jangan memperluasnya ke semua kasus.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan persamaan aksi grup dan Lie, serta menjelaskan mengapa fungsi kelas dan averaging grup berhingga G mengendalikan dekomposisi di buku ini.
- **Poin bahasan:** • merujuk konjugasi grup Buku13–15 dan tensor29; • membedakan Lie30 dan module23; • membatasi induction ke dasar
- **Definisi & notasi:** Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta menandai secara terpisah pengecualian modular. Pertanyaan yang dijawab pada unit Peta pemilik representasi: merujuk konjugasi grup Buku13–15 dan tensor29. Notasi lokal: Domain grup, Liemodule dan tensor.
- **Rumus & prosedur:** 1) Pisahkan equations ρ(gh)=ρgρh dari ρ[x,y]=[ρx,ρy]. Terapkan pada contoh kerja: Tidak mengulang construction grup hasil bagi atau teori aljabar Lie; uji relasi ρ(gh)=ρgρh dan catat asumsi yang dipakai. 2) Jelaskan bahwa fungsi kelas dan rata-rata pada grup berhingga G menjadi alat decomposition di sini,sedangkan Braket Lie tetap Buku30. Cocokkan jawaban dengan fokus unit: membedakan Lie30 dan module23; pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi ρ(gh)=ρgρh.
- **Contoh & latihan:** Contoh: Tidak mengulang construction grup hasil bagi atau teori aljabar Lie. Penyelesaian: Pisahkan equations ρ(gh)=ρgρh dari ρ[x,y]=[ρx,ρy]. Pemeriksaan: Jelaskan bahwa fungsi kelas dan rata-rata pada grup berhingga G menjadi alat decomposition di sini,sedangkan Braket Lie tetap Buku30. Latihan: membatasi induction ke dasar. Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum atau hanya pada contoh ini.
- **Batas & asumsi:** G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Peta pemilik representasi: contoh Tidak mengulang construction grup hasil bagi atau teori aljabar Lie menunjukkan satu kasus; generalisasi memerlukan argumen terpisah. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.
- **Keterkaitan:** Alat: B31-20A, B31-20B, B31-20C, B31-20D; Pemakai: —; Orientasi: Penutup Buku 31: unit B31-20E mengakhiri Dossier representasi finite dengan merujuk konjugasi grup Buku13–15 dan tensor29; catat batas yang digunakan dan jangan memperluasnya ke rumpun lain; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-20E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat

</details>

</details>
