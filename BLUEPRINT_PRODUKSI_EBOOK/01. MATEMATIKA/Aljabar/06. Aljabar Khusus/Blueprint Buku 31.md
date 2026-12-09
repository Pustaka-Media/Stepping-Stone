<h1>Teori Representasi: Representasi Grup Terhingga, Karakter, dan Dekomposisi</h1>
<h2>Daftar Bab Buku 31</h2>
<details>
<summary><h2>Bab 1: Representasi grup sebagai aksi linear</h2></summary>
  <p><strong>Catatan:</strong> Batas: representasi grup terhingga — karakter, dekomposisi, dan teorema dasarnya. Representasi aljabar Lie di Buku 30; teori modul pendukung di Buku 23. Field dan dimensi harus disebut sebelum berbicara dekomposisi. Definisi Bab: G finite, V finite-dimensional, ρ:G→GL(V) hom; ordinary theory berikut atas C kecuali disebut lain. Batas Bab: Teori grup Buku12–16 dan modul Buku23 hanya prasyarat.</p>

  <details>
  <summary><h3>A. Homomorfisme aksi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Homomorfisme aksi: contoh Generator C3 harus memenuhi A³=I memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa ρ(gh)=ρgρh dan ρ1=I; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ρ1=I dan ρ(gh)=ρgρh pada pembangkit/relasi presentasi dan memeriksa alasannya pada “Homomorfisme aksi”.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa ρ(gh)=ρgρh dan ρ1=I; • menurunkan invers; • membedakan aksi kanan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi dibahas atas medan C. Pertanyaan yang dijawab pada unit Homomorfisme aksi: memeriksa ρ(gh)=ρgρh dan ρ1=I. Notasi lokal: ρ:G→GL(V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji ρ1=I dan ρ(gh)=ρgρh pada pembangkit/relasi presentasi. Contoh kerja: Generator C3 harus memenuhi A³=I. 2) Substitusi h=g⁻¹ memberi ρ(g⁻¹)=ρg⁻¹,jadi aksi setiap elemen invertible.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Generator C3 harus memenuhi A³=I. Representasi tanda S3 memberi ρ((12))=−1, ρ((123))=1. Kernel A3, maka bukan setia. Representasi permutasi C³ justru setia karena permutation yang fixes setiap basis harus identity. Penyelesaian: Uji ρ1=I dan ρ(gh)=ρgρh pada pembangkit/relasi presentasi. Pemeriksaan: Substitusi h=g⁻¹ memberi ρ(g⁻¹)=ρg⁻¹,jadi aksi setiap elemen invertible. Latihan: membedakan aksi kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-01B, B31-01C, B31-01D, B31-01E; Orientasi: Pada B31-01B (Matrix dan basis), pembaca perlu mengganti basis dengan P; bekal dari B31-01A ialah memeriksa ρ(gh)=ρgρh dan ρ1=I. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-01A→B31-01B dipertahankan: target meminta mengganti basis dengan P, dan bekal memeriksa ρ(gh)=ρgρh dan ρ1=I dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>B. Matrix dan basis</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Matrix dan basis: contoh Conjugating semua matrices dengan P yang sama wajib memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengganti basis dengan P; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengganti basis dengan P dan memperoleh P⁻¹ρgP pada unit Matrix dan basis.</p>

  <h4>Poin bahasan</h4>
  <p>• mengganti basis dengan P; • memperoleh P⁻¹ρgP; • memahami representasi sama dalam coordinates berbeda</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Matrix dan basis: mengganti basis dengan P. Notasi lokal: P basis-change invertible.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Coordinates baru vnew=P⁻¹vold. Contoh kerja: Conjugating semua matrices dengan P yang sama wajib. 2) Image baru P⁻¹ρgPvnew menunjukkan conjugation satu P yang sama bagi seluruh g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C₂, A=diag(1,−1), P=[[1,1],[0,1]] dengan kolom P adalah basis baru dalam basis lama; P⁻¹=[[1,−1],[0,1]] dan P⁻¹AP=[[1,2],[0,−1]], yang kuadratnya I. Latihan: gunakan P=[[1,0],[1,1]] untuk A yang sama dan hitung P⁻¹AP (kunci: [[1,0],[−2,−1]], kuadratnya I).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Matrix dan basis": kesimpulan dibatasi pada fokus mengganti basis dengan P;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-01A; Pemakai: B31-01D; Orientasi: Pada B31-01D (Permutation representation), pembaca perlu memetakan basis ex ke e_(gx); bekal dari B31-01B ialah mengganti basis dengan P. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-01B→B31-01D dipertahankan: target meminta memetakan basis ex ke e_(gx), dan bekal mengganti basis dengan P dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>C. Trivial dan faithful</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Trivial dan faithful: contoh Sign S3 mempunyai kernel A3 sehingga tidak setia memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan semua matrices identity dan kernel1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan semua matrices identity dan kernel1 dan menentukan kernel representation pada unit Trivial dan faithful.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan semua matrices identity dan kernel1; • menentukan kernel representation; • memberi contoh</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Trivial dan faithful: membedakan semua matrices identity dan kernel1. Notasi lokal: kerρ={g:ρg=I}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari seluruh g yang bertindak identity. Contoh kerja: Sign S3 mempunyai kernel A3 sehingga tidak setia. 2) Pada sign S3,kernel adalah permutations genap A3; karena bukan{1},representation tidak setia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sign S3 mempunyai kernel A3 sehingga tidak setia. Penyelesaian: Cari seluruh g yang bertindak identity. Pemeriksaan: Pada sign S3,kernel adalah permutations genap A3; karena bukan{1},representation tidak setia. Latihan: memberi contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Trivial dan faithful": kesimpulan dibatasi pada fokus membedakan semua matrices identity dan kernel1;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-01A; Pemakai: B31-01E; Orientasi: Pada B31-01E (Aksi bukan Lie representation), pembaca perlu membandingkan operasi grup dan Lie bracket; bekal dari B31-01C ialah membedakan semua matrices identity dan kernel1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-01C→B31-01E dipertahankan: target meminta membandingkan operasi grup dan Lie bracket, dan bekal membedakan semua matrices identity dan kernel1 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>D. Permutation representation</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Permutation representation: contoh S3 pada C³ permutes tiga coordinate vectors memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memetakan basis ex ke e_(gx); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan basis ex ke e_(gx) dan memeriksa multiplication pada unit Permutation representation.</p>

  <h4>Poin bahasan</h4>
  <p>• memetakan basis ex ke e_(gx); • memeriksa multiplication; • menghitung dimension ukuran set</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Permutation representation: memetakan basis ex ke e_(gx). Notasi lokal: ex basis indexed grup berhingga G-set X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk aksi kiri G pada X, definisikan ρ(g)e_x=e_{g·x}. Karena ρ(g)ρ(h)e_x=e_{g·(h·x)}=e_{(gh)·x}=ρ(gh)e_x dan ρ(1)e_x=e_x pada setiap basis, ρ adalah representasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S₃ yang bertindak pada {1,2,3}, ρ((12))e₁=e₂, ρ((12))e₂=e₁ dan ρ((12))e₃=e₃. Latihan: hitung ρ((23))e₂ dan ρ((23))²e₂ (kunci: e₃ dan e₂).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Permutation representation": kesimpulan dibatasi pada fokus memetakan basis ex ke e_(gx);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-01A, B31-01B; Pemakai: B31-01E; Orientasi: Pada B31-01E (Aksi bukan Lie representation), pembaca perlu membandingkan operasi grup dan Lie bracket; bekal dari B31-01D ialah memetakan basis ex ke e_(gx). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-01D→B31-01E dipertahankan: target meminta membandingkan operasi grup dan Lie bracket, dan bekal memetakan basis ex ke e_(gx) dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>E. Aksi bukan Lie representation</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Aksi bukan Lie representation: contoh Operator nol bukan image identitas grup pada V nonzero memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan operasi grup dan Lie bracket; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji map pada identitas grup dan vektor nol Aljabar Lie dan memeriksa alasannya pada “Aksi bukan Representasi Lie”.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan operasi grup dan Lie bracket; • identitas grup harus invertible image; • memisahkan dua pemilik teori</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Aksi bukan Lie representation: membandingkan operasi grup dan Lie bracket. Notasi lokal: ρ1=I versus ρLie(0)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji map pada identitas grup dan vektor nol Aljabar Lie. Contoh kerja: Operator nol bukan image identitas grup pada V nonzero. 2) Operator nol tidak dapat image1 pada V≠0,tetapi trivial Lie aksi mengirim semua x ke0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator nol bukan image identitas grup pada V nonzero. Penyelesaian: Uji map pada identitas grup dan vektor nol Aljabar Lie. Pemeriksaan: Operator nol tidak dapat image1 pada V≠0,tetapi trivial Lie aksi mengirim semua x ke0. Latihan: memisahkan dua pemilik teori.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Aksi bukan Lie representation": kesimpulan dibatasi pada fokus membandingkan operasi grup dan Lie bracket;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-01A, B31-01C, B31-01D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-01E tentang membandingkan operasi grup dan Lie bracket, subbab berikut B31-02A (Persamaan intertwiner) mengerjakan menulis Tρs=σsT untuk generators; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-01E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
</details>
<details>
<summary><h2>Bab 2: Intertwiner dan equivalence</h2></summary>
  <p><strong>Catatan:</strong> Peta antara representasi harus equivariant untuk seluruh grup. Definisi Bab: T:V→W linear, Tρg=σgT; HomG(V, W) ruang intertwiners. Batas Bab: Nonzero intertwiner tidak otomatis isomorphism untuk reducible representations.</p>

  <details>
  <summary><h3>A. Persamaan intertwiner</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Persamaan intertwiner: contoh C2 trivial ke sign tidak mempunyai map nonzero atas C memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis Tρs=σsT untuk generators; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem linear intertwiner pada generator lalu memperluas equivariance ke seluruh grup.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis Tρs=σsT untuk generators; • memperluas melalui words; • memecahkan persamaan linear</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W). Pertanyaan yang dijawab pada unit Persamaan intertwiner: menulis Tρs=σsT untuk generators. Notasi lokal: Tρs=σsT pada generators s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equality ini juga memberi Tρ(s⁻¹)=σ(s⁻¹)T. Contoh kerja: C2 trivial ke sign tidak mempunyai map nonzero atas C. 2) Induksi panjang word memberi equivariance seluruh g; entries T diperoleh dari sistem linear ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk generator s dari C2 dengan ρs=diag(1, −1), persamaan Tρs=ρsT memaksa entri T12=T21=0 atas C. Latihan: Tentukan intertwiners dari representasi trivial satu dimensi ke representasi diagonal tersebut dan hitung dimensinya.</p>

  <h4>Batas Cakupan</h4>
  <p>C2 berhingga dan medan C pada contoh; satu matriks T yang sama harus dipakai untuk setiap pembangkit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-02B, B31-02C, B31-02D, B31-02E; Orientasi: Pada B31-02B (Kernel dan image invariant), pembaca perlu menerapkan equivariance pada kernel dan image; bekal dari B31-02A ialah menulis Tρs=σsT untuk generators. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02A→B31-02B dipertahankan: target meminta menerapkan equivariance pada kernel dan image, dan bekal menulis Tρs=σsT untuk generators dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>B. Kernel dan image invariant</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Kernel dan image invariant: contoh Rank-nullity berlaku tanpa semisimplicity memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menerapkan equivariance pada kernel dan image; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kernel dan citra peta equivariant invariant dan mengidentifikasi representasi pada keduanya.</p>

  <h4>Poin bahasan</h4>
  <p>• menerapkan equivariance pada kernel dan image; • menutup invariant subspaces; • memakai induced map</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Kernel dan image invariant: menerapkan equivariance pada kernel dan image. Notasi lokal: T:V→W equivariant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika Tv=0,maka Tρgv=σgTv=0. Contoh kerja: Rank-nullity berlaku tanpa semisimplicity. 2) Jika w=Tv,makaσgw=Tρgv∈Im T; kernel dan image invariant.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyeksi T:1⊕sign→1, T(a, b)=a, mempunyai kernel garis kedua dan citra seluruh representasi trivial yang keduanya invariant. Latihan: Uji apakah garis span(1, 1) invariant pada aksi s=diag(1, −1), lalu bandingkan dengan kernel T.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi berdimensi hingga kompleks; T linear dan equivariant, tidak harus bijektif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-02A; Pemakai: B31-02C, B31-02D, B31-02E; Orientasi: Pada B31-02C (Equivalence representasi), pembaca perlu menguji T bijective dan equivariant; bekal dari B31-02B ialah menerapkan equivariance pada kernel dan image. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02B→B31-02C dipertahankan: target meminta menguji T bijective dan equivariant, dan bekal menerapkan equivariance pada kernel dan image dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>C. Equivalence representasi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Equivalence representasi: contoh Matrix similarity individual tidak cukup tanpa satu T serentak memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji T bijective dan equivariant; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan equivalence dua representasi melalui satu intertwiner invertibel dan membuktikan inversnya equivariant.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji T bijective dan equivariant; • invers menjaga equivariance; • equivalence relation</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Equivalence representasi: menguji T bijective dan equivariant. Notasi lokal: T bijective equivariant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dari Tρg=σgT,kalikan kiri/kanan T⁻¹ untuk ρgT⁻¹=T⁻¹σg. Contoh kerja: Matrix similarity individual tidak cukup tanpa satu T serentak. 2) Invers juga equivariant,sehingga equivalence membutuhkan satu simultaneous intertwiner.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C2, matriks P=[[0, 1], [1, 0]] mengintertwine diag(1, −1) dengan diag(−1, 1) dan P⁻¹=P. Latihan: Cari semua intertwiner invertibel untuk kedua representasi ini dan jelaskan syarat pada dua entri nonzero-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain dan kodomain kompleks berdimensi sama; kesamaan karakter belum dipakai sebagai kriteria pada unit ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-02A, B31-02B; Pemakai: B31-02E; Orientasi: Pada B31-02E (Endomorphism algebra), pembaca perlu menutup composition dan addition dalam EndG(V); bekal dari B31-02C ialah menguji T bijective dan equivariant. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02C→B31-02E dipertahankan: target meminta menutup composition dan addition dalam EndG(V), dan bekal menguji T bijective dan equivariant dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>D. Direct sum action</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Direct sum action: contoh Trivial⊕sign C2 matrix diag(1,−1) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai block diagonal ρ⊕σ; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun representasi jumlah langsung dan memeriksa peta penyisipan serta proyeksi komponen.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai block diagonal ρ⊕σ; • inclusions dan projections equivariant; • menyebut invariant summands</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Direct sum action: memakai block diagonal ρ⊕σ. Notasi lokal: ρ⊕σ pada V⊕W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun blocks diag(ρg,σg). Contoh kerja: Trivial⊕sign C2 matrix diag(1,−1). 2) Block multiplication menjaga gh,dan projections/inclusions commute dengan tiap block,sehingga summands invariant.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah langsung trivial dan sign C2 mempunyai aksi diag(1, −1), dengan dua penyisipan koordinat yang equivariant. Latihan: Bentuk matriks jumlah langsung dua salinan sign dan hitung aksi generator pada vektor (2, 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang berdimensi hingga di C; blok berhubungan dengan dekomposisi yang dipilih, bukan semua subruang sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-02A, B31-02B; Pemakai: B31-02E; Orientasi: Pada B31-02E (Endomorphism algebra), pembaca perlu menutup composition dan addition dalam EndG(V); bekal dari B31-02D ialah memakai block diagonal ρ⊕σ. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02D→B31-02E dipertahankan: target meminta menutup composition dan addition dalam EndG(V), dan bekal memakai block diagonal ρ⊕σ dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>E. Endomorphism algebra</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Endomorphism algebra: contoh EndG(V) tidak selalu hanya scalars memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menutup composition dan addition dalam EndG(V); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung aljabar endomorfisme equivariant dan membedakan dimensinya menurut pengulangan tipe representasi.</p>

  <h4>Poin bahasan</h4>
  <p>• menutup composition dan addition dalam EndG(V); • identitas endomorphism; • bedakan center grup</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Endomorphism algebra: menutup composition dan addition dalam EndG(V). Notasi lokal: EndG(V)={T:Tρg=ρgT}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk T,U commuting dengan ρg,hitung(TU)ρg=TρgU=ρgTU. Contoh kerja: EndG(V) tidak selalu hanya scalars. 2) Linearity serupa memberi ketertutupan sum/scalar dan identity ada,sehingga algebra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada trivial⊕sign C2, aljabar EndG berisi diag(a, d) dan memiliki dimensi 2 karena persamaan komutasi mematikan dua entri luar diagonal. Latihan: Tentukan EndG untuk dua salinan trivial C2 dan jelaskan mengapa dimensinya naik menjadi 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Medan C; komposisi operator adalah perkalian aljabar, bukan braket Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-02A, B31-02B, B31-02C, B31-02D; Pemakai: B31-08E; Orientasi: Pada B31-08E (Commutant reducible), pembaca perlu memakai decomposition copiesVi^mi; bekal dari B31-02E ialah menutup composition dan addition dalam EndG(V). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-02E→B31-08E dipertahankan: target meminta memakai decomposition copiesVi^mi, dan bekal menutup composition dan addition dalam EndG(V) dipakai dalam alasan review: Kartu lintas-bab menyatakan: Commutant adalah endomorphism algebra sebelum block decomposition memakai Schur. Sumber B31-02E (Endomorphism algebra) membahas • menutup composition dan addition dalam EndG(V); •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Subrepresentasi dan quotient</h2></summary>
  <p><strong>Catatan:</strong> Invariant complement adalah hasil, tidak boleh diasumsikan pada semua field. Definisi Bab: W⊆V invariant bilaρgW⊆W; quotient action g(v+W)=ρg(v)+W. Batas Bab: Field umum untuk definisi; Maschke datang kemudian.</p>

  <details>
  <summary><h3>A. Menguji subrepresentation</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Menguji subrepresentation: contoh Garis(1,1,1) invariant pada permutation S3 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji generating matrices pada basis W; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ρs(wi) untuk setiap generating s dan invers dan memeriksa alasannya pada “Menguji subrepresentation”.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji generating matrices pada basis W; • memakai invers generators untuk equality; • menutup seluruh G</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh g(v+W)=ρ(g)v+W. Pertanyaan yang dijawab pada unit Menguji subrepresentation: menguji generating matrices pada basis W. Notasi lokal: W=span(wi)⊆V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ρs(wi) untuk setiap generating s dan invers. Contoh kerja: Garis(1,1,1) invariant pada permutation S3. 2) Jika semua masuk W,word products menjaga W dan aksi restriction menjadi representation.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis(1,1,1) invariant pada permutation S3. Penyelesaian: Hitung ρs(wi) untuk setiap generating s dan invers. Pemeriksaan: Jika semua masuk W,word products menjaga W dan aksi restriction menjadi representation. Latihan: menutup seluruh G.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-03B, B31-03C, B31-03D, B31-03E; Orientasi: Pada B31-03B (Quotient well-defined), pembaca perlu mengganti wakil v+w; bekal dari B31-03A ialah menguji generating matrices pada basis W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03A→B31-03B dipertahankan: target meminta mengganti wakil v+w, dan bekal menguji generating matrices pada basis W dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>B. Quotient well-defined</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Quotient well-defined: contoh Projection V→V/W equivariant memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengganti wakil v+w; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengganti wakil v+w dan difference tetap W pada unit Quotient well-defined.</p>

  <h4>Poin bahasan</h4>
  <p>• mengganti wakil v+w; • difference tetap W; • menurunkan hukum grup quotient</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Quotient well-defined: mengganti wakil v+w. Notasi lokal: q:V→V/W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Wakil v+w menghasilkan differenceρgw∈W,sehingga quotient aksi bebas wakil. Contoh kerja: Projection V→V/W equivariant. 2) qρgρh=qρgh menurunkan hukum grup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Projection V→V/W equivariant. Di F2², J=[[1, 1], [0, 1]] satisfies J²=I. Vektor tetap solve y=0, sehingga line e1 invariant tetapi tanpa invariant complement. Ordinary medan C memberi diagonalizable involution dan berbeda hypotheses. Penyelesaian: Wakil v+w menghasilkan differenceρgw∈W,sehingga quotient aksi bebas wakil. Pemeriksaan: qρgρh=qρgh menurunkan hukum grup. Latihan: menurunkan hukum grup quotient.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Quotient well-defined": kesimpulan dibatasi pada fokus mengganti wakil v+w;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-03A; Pemakai: B31-03C, B31-03D; Orientasi: Pada B31-03C (Sum dan intersection invariant), pembaca perlu memakai ketertutupan masing-masing ρg; bekal dari B31-03B ialah mengganti wakil v+w. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03B→B31-03C dipertahankan: target meminta memakai ketertutupan masing-masing ρg, dan bekal mengganti wakil v+w dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>C. Sum dan intersection invariant</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Sum dan intersection invariant: contoh Sum-zero plane dan diagonal line di C³ memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai ketertutupan masing-masing ρg; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai ketertutupan masing-masing ρg dan memperoleh lattice submodules pada unit Sum dan intersection invariant.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai ketertutupan masing-masing ρg; • memperoleh lattice submodules; • membedakan ordinary complements</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Sum dan intersection invariant: memakai ketertutupan masing-masing ρg. Notasi lokal: W, U invariant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) ρg(w+u)=ρgw+ρgu∈W+U. Contoh kerja: Sum-zero plane dan diagonal line di C³. 2) Untuk v∈W∩U,ρgv berada keduanya; invers g memberi equality subspaces.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sum-zero plane dan diagonal line di C³. Penyelesaian: ρg(w+u)=ρgw+ρgu∈W+U. Pemeriksaan: Untuk v∈W∩U,ρgv berada keduanya; invers g memberi equality subspaces. Latihan: membedakan ordinary complements.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Sum dan intersection invariant": kesimpulan dibatasi pada fokus memakai ketertutupan masing-masing ρg;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-03A, B31-03B; Pemakai: B31-07D; Orientasi: Pada B31-07D (Isotypic components), pembaca perlu mengelompokkan semua copies satu irrep; bekal dari B31-03C ialah memakai ketertutupan masing-masing ρg. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03C→B31-07D dipertahankan: target meminta mengelompokkan semua copies satu irrep, dan bekal memakai ketertutupan masing-masing ρg dipakai dalam alasan review: Kartu lintas-bab menyatakan: Sum copies invariant memberi subspace isotypic invariant. Sumber B31-03C (Sum dan intersection invariant) membahas • memakai ketertutupan masing-masing ρg; • memperoleh lattice…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>D. Reducible bukan decomposable umum</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Reducible bukan decomposable umum: contoh Ini satu counterexample modular,bukan teori modular penuh memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil C2 atas F2 bertindak J2; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil C2 atas F2 bertindak J2 dan invariant line ada pada unit Reducible bukan decomposable umum.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil C2 atas F2 bertindak J2; • invariant line ada; • menunjukkan complement tidak invariant</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Reducible bukan decomposable umum: mengambil C2 atas F2 bertindak J2. Notasi lokal: G=C2, k=F2, J=[[1, 1], [0, 1]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) J²=I dan vektor tetap memenuhi y=0. Contoh kerja: Ini satu counterexample modular,bukan teori modular penuh. 2) Complement span e1 harus invariant line lain,tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ini satu counterexample modular,bukan teori modular penuh. Penyelesaian: J²=I dan vektor tetap memenuhi y=0. Pemeriksaan: Complement span e1 harus invariant line lain,tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia. Latihan: menunjukkan complement tidak invariant.</p>

  <h4>Batas Cakupan</h4>
  <p>Medan F2; characteristic membagi order C2, tidak mengklaim Maschke.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-03A, B31-03B; Pemakai: B31-06E; Orientasi: Pada B31-06E (Kegagalan pembagian modular), pembaca perlu memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; bekal dari B31-03D ialah mengambil C2 atas F2 bertindak J2. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03D→B31-06E dipertahankan: target meminta memakai G=C2, k=F2, J=[[1, 1], [0, 1]], dan bekal mengambil C2 atas F2 bertindak J2 dipakai dalam alasan review: Kartu lintas-bab menyatakan: Jordan C2/F2 tanpa complement adalah witness konkret kegagalan averaging denominator. Sumber B31-03D (Reducible bukan decomposable umum) membahas • mengambil C2 atas F2 bertindak…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
  <details>
  <summary><h3>E. Invariant versus pointwise fixed</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Invariant versus pointwise fixed: contoh Sign line invariant tetapi bukan fixed pointwise oleh transposition memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakanρgW=W dan ρgw=w untuk semua w; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakanρgW=W dan ρgw=w untuk semua w dan memakai sign line pada unit Invariant versus pointwise fixed.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakanρgW=W dan ρgw=w untuk semua w; • memakai sign line; • menghindari istilah ambigu</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Invariant versus pointwise fixed: membedakanρgW=W dan ρgw=w untuk semua w. Notasi lokal: W sign line di S3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Transposition mengalikan semua vectors W dengan−1,sehinggaρgW=W. Contoh kerja: Sign line invariant tetapi bukan fixed pointwise oleh transposition. 2) Untuk w≠0,ρg w≠w; invariance set bukan pointwise fixing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sign line invariant tetapi bukan fixed pointwise oleh transposition. Penyelesaian: Transposition mengalikan semua vectors W dengan−1,sehinggaρgW=W. Pemeriksaan: Untuk w≠0,ρg w≠w; invariance set bukan pointwise fixing. Latihan: menghindari istilah ambigu.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Invariant versus pointwise fixed": kesimpulan dibatasi pada fokus membedakanρgW=W dan ρgw=w untuk semua w;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-03A; Pemakai: B31-05D; Orientasi: Pada B31-05D (Fixed vectors tensor), pembaca perlu membedakan V^G⊗W^G dan (V⊗W)^G; bekal dari B31-03E ialah membedakanρgW=W dan ρgw=w untuk semua w. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-03E→B31-05D dipertahankan: target meminta membedakan V^G⊗W^G dan (V⊗W)^G, dan bekal membedakanρgW=W dan ρgw=w untuk semua w dipakai dalam alasan review: Kartu lintas-bab menyatakan: Subspace invariant tidak sama fixed pointwise; sign line dipakai dalam tensor counterexample. Sumber B31-03E (Invariant versus pointwise fixed) membahas • membedakanρgW=W dan ρgw=w…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 1 (Generalities on Linear Representations).</p>

</details>
</details>
<details>
<summary><h2>Bab 4: Dual dan unitary averaging</h2></summary>
  <p><strong>Catatan:</strong> Inverse pada dual grup diperlukan agar multiplication tidak terbalik. Definisi Bab: ρ*(g)φ=φ∘ρ(g⁻¹); complex inner product positive definite. Batas Bab: Unitary averaging khusus finite G atas C.</p>

  <details>
  <summary><h3>A. Aksi contragredient</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Aksi contragredient: contoh Dual matrix=(ρ(g⁻¹))ᵀ,bukan−ρgᵀ memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa g, h pada functional; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun aksi contragredient dan membuktikan perlunya invers grup pada rumus dual.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa g, h pada functional; • invers membalik order; • memperoleh grup hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif definit. Pertanyaan yang dijawab pada unit Aksi contragredient: memeriksa g, h pada functional. Notasi lokal: ρ*(g)φ=φ∘ρ(g⁻¹).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasiρ*(g)ρ*(h)φ pada v menjadi φ(ρ(h⁻¹)ρ(g⁻¹)v). Contoh kerja: Dual matrix=(ρ(g⁻¹))ᵀ,bukan−ρgᵀ. 2) Product samaρ((gh)⁻¹),jadi dual hukum grup benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C3 dengan ρ(g)=ζ untuk ζ³=1, dual satu dimensi mempunyai ρ*(g)=ζ⁻¹=ζ² sehingga ρ*(g)ρ*(g²)=1. Latihan: Hitung dual untuk aksi diag(ζ, 1) dan periksa langsung hukum perkalian pada g·g²=1.</p>

  <h4>Batas Cakupan</h4>
  <p>G=C3 dan ruang kompleks pada contoh; ζ akar satuan primitif derajat tiga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-04B, B31-04C, B31-04D; Orientasi: Pada B31-04B (Evaluation invariant), pembaca perlu menghitung (ρ*g φ)(ρg v)=φ(v); bekal dari B31-04A ialah memeriksa g, h pada functional. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-04A→B31-04B dipertahankan: target meminta menghitung (ρ*g φ)(ρg v)=φ(v), dan bekal memeriksa g, h pada functional dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Evaluation invariant</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Evaluation invariant: contoh Dual trivial line tetap trivial memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung (ρ*g φ)(ρg v)=φ(v); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pasangan evaluasi dual-vektor invariant di bawah aksi simultan grup.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung (ρ*g φ)(ρg v)=φ(v); • menafsirkan invariant pairing; • membedakan Hermitian form</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Evaluation invariant: menghitung (ρ*g φ)(ρg v)=φ(v). Notasi lokal: ev:V*×V→C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluate ev(ρ*gφ,ρgv)=φ(ρ(g⁻¹)ρgv). Contoh kerja: Dual trivial line tetap trivial. 2) Product operators identity,maka pairing invariant bernilaiφ(v).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C2 dengan ρs=diag(1, −1), pasangan φ=(2, 3), v=(4, 5) bernilai 23 dan setelah aksi dual serta vektor tetap 2·4+(−3)(−5)=23. Latihan: Uji pasangan evaluasi yang sama bila hanya kovektornya dikenai aksi, lalu jelaskan mengapa invariansi gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Kovektor dipandang fungsional linear; pasangan ini bilinear, bukan hasil kali Hermitian sesquilinear.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-04A; Pemakai: B31-04C, B31-04E; Orientasi: Pada B31-04C (Membuat invariant inner product), pembaca perlu merata-ratakan pairing〈ρgv, ρgw〉0; bekal dari B31-04B ialah menghitung (ρ*g φ)(ρg v)=φ(v). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-04B→B31-04C dipertahankan: target meminta merata-ratakan pairing〈ρgv, ρgw〉0, dan bekal menghitung (ρ*g φ)(ρg v)=φ(v) dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Membuat invariant inner product</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Membuat invariant inner product: contoh Faktor1/∣G∣ boleh karena C memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk merata-ratakan pairing〈ρgv, ρgw〉0; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi hasil kali dalam invariant melalui perataan dan membuktikan sifat positif definitnya.</p>

  <h4>Poin bahasan</h4>
  <p>• merata-ratakan pairing〈ρgv, ρgw〉0; • reindex g; • positivity tetap strict</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Membuat invariant inner product: merata-ratakan pairing〈ρgv, ρgw〉0. Notasi lokal: 〈v, w〉G=Σg〈ρgv, ρgw〉0/∣G∣.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Reindex g↦gh untuk membuktikan invariance terhadap h. Contoh kerja: Faktor1/∣G∣ boleh karena C. 2) Untuk v≠0,setiapρgv≠0 sehingga positive sum tetap strict positive.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grup C2 menukar koordinat C² dan rata-rata bentuk positif diag(1, 5) memberi diag(3, 3), yang invariant terhadap matriks pertukaran. Latihan: Mulai dari bentuk diag(2, 8), hitung rata-rata dua konjugatnya dan periksa nilai positif pada v=(1, i).</p>

  <h4>Batas Cakupan</h4>
  <p>Medan C dan bentuk awal positif definit; faktor 1/∣G∣ terdefinisi karena G berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-04A, B31-04B; Pemakai: B31-04D, B31-04E; Orientasi: Pada B31-04D (Eigenvalues roots unity), pembaca perlu memakai G berhingga order; bekal dari B31-04C ialah merata-ratakan pairing〈ρgv, ρgw〉0. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-04C→B31-04D dipertahankan: target meminta memakai G berhingga order, dan bekal merata-ratakan pairing〈ρgv, ρgw〉0 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Eigenvalues roots unity</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Eigenvalues roots unity: contoh χ(g⁻¹)=conj χ(g) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai G berhingga order; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi karakter elemen invers dari eigenvalues akar satuan pada grup berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai G berhingga order; • minimal divides X^m−1; • diagonalizable atas C dan eigenvalues modulus1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Eigenvalues roots unity: memakai G berhingga order. Notasi lokal: g order m, A=ρg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) A^m=I membuat minimal polynomial membagi X^m−1,squarefree atas C. Contoh kerja: χ(g⁻¹)=conj χ(g). 2) Eigenvalues roots unity mempunyai modulus1; trace invers adalah conjugate trace.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C4 dengan ρg=diag(i, −1), eigenvalues akar satuan memberi χ(g)=i−1 dan χ(g⁻¹)=−i−1=conjχ(g). Latihan: Ganti g dengan g², hitung kedua karakter, lalu periksa relasi konjugasi untuk elemen itu.</p>

  <h4>Batas Cakupan</h4>
  <p>Orde elemen berhingga dan medan C; kesimpulan modulus tidak dipindahkan ke medan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-04A, B31-04C; Pemakai: B31-09D; Orientasi: Pada B31-09D (Karakter tensor dan dual), pembaca perlu memakai trace Kronecker product; bekal dari B31-04D ialah memakai G berhingga order. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-04D→B31-09D dipertahankan: target meminta memakai trace Kronecker product, dan bekal memakai G berhingga order dipakai dalam alasan review: Kartu lintas-bab menyatakan: Roots unity memberi trace inverse sama conjugate trace dalam formula character dual. Sumber B31-04D (Eigenvalues roots unity) membahas • memakai G berhingga order; • minimal…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Orthogonal complement invariant</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Orthogonal complement invariant: contoh Ini proof complex case Maschke,tetapi general nonmodular proof menyusul memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai invariant hasil kali dalam; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai invariant hasil kali dalam dan memindahkan ρg melalui pairing pada unit Orthogonal complement invariant.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai invariant hasil kali dalam; • memindahkan ρg melalui pairing; • memperoleh W⊥ invariant</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Orthogonal complement invariant: memakai invariant hasil kali dalam. Notasi lokal: W⊥ relatif invariant hasil kali dalam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk v∈W⊥,w∈W,hitung〈ρgv,w〉=〈v,ρ(g⁻¹)w〉. Contoh kerja: Ini proof complex case Maschke,tetapi general nonmodular proof menyusul. 2) Right member0 karena W invariant,jadi W⊥ invariant complement.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C2 yang menukar koordinat, W=span(1, 1) dan W⊥=span(1, −1) sama-sama invariant terhadap hasil kali dalam standar. Latihan: Tentukan komplemen ortogonal garis diagonal pada C³ dengan aksi permutasi S3 dan periksa invariansinya memakai jumlah koordinat.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil kali dalam harus positif definit dan invariant; komplemen sembarang sebelum perataan tidak diasumsikan invariant.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-04B, B31-04C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-04E tentang memakai invariant hasil kali dalam, subbab berikut B31-05A (Tensor action well-defined) mengerjakan memakai induced map ρg⊗σg; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-04E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 5: Tensor, Hom dan invariants</h2></summary>
  <p><strong>Catatan:</strong> Tensor product action grup adalah product dua operators. Definisi Bab: g(v⊗w)=ρg v⊗σg w; g·T=σg Tρ(g⁻¹) pada Hom(V, W). Batas Bab: Tensor linear algebra Buku29 dirujuk, tidak diulang.</p>

  <details>
  <summary><h3>A. Tensor action well-defined</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Tensor action well-defined: contoh Sign⊗sign S3 menjadi trivial memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai induced map ρg⊗σg; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai induced map ρg⊗σg dan memeriksa grup composition pada unit Tensor action well-defined.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai induced map ρg⊗σg; • memeriksa grup composition; • dimension product</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹). Pertanyaan yang dijawab pada unit Tensor action well-defined: memakai induced map ρg⊗σg. Notasi lokal: Tg=ρg⊗σg pada V⊗W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Product TgTh=(ρgρh)⊗ (σgσh). Contoh kerja: Sign⊗sign S3 menjadi trivial. 2) Homomorphism laws faktor memberi Tgh dan T1=I,sehingga tensor aksi well-defined.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sign⊗sign S3 menjadi trivial. Tensor sign⊗sign S3 trivial karena (−1)(−1)=1 pada transposition. Kedua factors tidak punya fixed vector nonzero, tetapi tensor line seluruhnya fixed. Hom(sign, sign) fixed dimension1, cocok dual-tensor identification. Penyelesaian: Product TgTh=(ρgρh)⊗ (σgσh). Pemeriksaan: Homomorphism laws faktor memberi Tgh dan T1=I,sehingga tensor aksi well-defined. Latihan: dimension product.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; V, W berdimensi hingga atas C; aksi g pada tensor adalah product operator.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06A; Pemakai: B31-05B, B31-05C, B31-05D; Orientasi: Pada B31-05B (Hom action sebagai conjugation), pembaca perlu menghitung g·(h·T); bekal dari B31-05A ialah memakai induced map ρg⊗σg. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-05A→B31-05B dipertahankan: target meminta menghitung g·(h·T), dan bekal memakai induced map ρg⊗σg dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Hom action sebagai conjugation</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Hom action sebagai conjugation: contoh HomG(V,W) adalah vektor tetap Hom memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung g·(h·T); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹) dan memeriksa alasannya pada “Hom aksi sebagai conjugation”.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung g·(h·T); • memakai invers product; • mendapatkan gh aksi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Hom action sebagai conjugation: menghitung g·(h·T). Notasi lokal: g·A=σgAρ(g⁻¹) pada Hom(V, W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Compute g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹). Contoh kerja: HomG(V,W) adalah vektor tetap Hom. 2) Product menjadi σ(gh)Aρ((gh)⁻¹); fixed A tepat intertwiner.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: HomG(V, W) adalah vektor tetap Hom. Penyelesaian: Compute g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹). Pemeriksaan: Product menjadi σ(gh)Aρ((gh)⁻¹); fixed A tepat intertwiner. Latihan: mendapatkan gh aksi.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; V, W complex berdimensi hingga; Hom aksi memerlukan invers ρ(g⁻¹).</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-05A; Pemakai: B31-05C, B31-05E; Orientasi: Pada B31-05C (Dual tensor Hom identification), pembaca perlu memakai V*⊗W≅Hom; bekal dari B31-05B ialah menghitung g·(h·T). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-05B→B31-05C dipertahankan: target meminta memakai V*⊗W≅Hom, dan bekal menghitung g·(h·T) dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Dual tensor Hom identification</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dual tensor Hom identification: contoh Domain V berdimensi hingga memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai V*⊗W≅Hom; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai V*⊗W≅Hom dan menunjukkan equivariance formula pada unit Dual tensor Hom identification.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai V*⊗W≅Hom; • menunjukkan equivariance formula; • menjaga dual invers</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dual tensor Hom identification: memakai V*⊗W≅Hom. Notasi lokal: Φ:V*⊗W→Hom(V, W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk φ⊗w,apply dual-tensor aksi menghasilkan(φ∘ρ(g⁻¹))⊗σgw. Contoh kerja: Domain V berdimensi hingga; uji relasi Φ:V*⊗W→Hom(V, W) dan catat asumsi yang dipakai. 2) Φ mengubahnya keσgΦ(φ⊗w)ρ(g⁻¹),sehingga isomorphism G-equivariant.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Domain V berdimensi hingga. Penyelesaian: Untuk φ⊗w,apply dual-tensor aksi menghasilkan(φ∘ρ(g⁻¹))⊗σgw. Pemeriksaan: Φ mengubahnya keσgΦ(φ⊗w)ρ(g⁻¹),sehingga isomorphism G-equivariant. Latihan: menjaga dual invers.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; V berdimensi hingga untuk tensor-Hom onto; W complex berdimensi hingga; aksi dual grup menggunakan invers.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08B, B31-05A, B31-05B; Pemakai: B31-05E; Orientasi: Pada B31-05E (Averaging operator invariants), pembaca perlu menetapkan E=Σρg/∣G∣; bekal dari B31-05C ialah memakai V*⊗W≅Hom. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-05C→B31-05E dipertahankan: target meminta menetapkan E=Σρg/∣G∣, dan bekal memakai V*⊗W≅Hom dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Fixed vectors tensor</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Fixed vectors tensor: contoh Sign mempunyai fixed0,tetapi sign⊗sign fixed line memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan V^G⊗W^G dan (V⊗W)^G; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan V^G⊗W^G dan (V⊗W)^G dan memberi proper inclusion pada unit Fixed vectors tensor.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan V^G⊗W^G dan (V⊗W)^G; • memberi proper inclusion; • memakai sign pair</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Fixed vectors tensor: membedakan V^G⊗W^G dan (V⊗W)^G. Notasi lokal: V=W=sign S3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nonzero vector sign tidak fixed transposition,jadi V^G=W^G=0. Contoh kerja: Sign mempunyai fixed0,tetapi sign⊗sign fixed line. 2) Pada tensor,dua signs multiply menjadi 1,sehingga(V⊗W)^G seluruh line.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sign mempunyai fixed0,tetapi sign⊗sign fixed line. Penyelesaian: Nonzero vector sign tidak fixed transposition,jadi V^G=W^G=0. Pemeriksaan: Pada tensor,dua signs multiply menjadi 1,sehingga(V⊗W)^G seluruh line. Latihan: memakai sign pair.</p>

  <h4>Batas Cakupan</h4>
  <p>G=S3; V=W=sign complex satu dimension; fixed berarti pointwise fixed, bukan sekadar invariant.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-03E, B31-05A; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-05D tentang membedakan V^G⊗W^G dan (V⊗W)^G, subbab berikut B31-05E (Averaging operator invariants) mengerjakan menetapkan E=Σρg/∣G∣; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-05D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Averaging operator invariants</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Averaging operator invariants: contoh Trace E sama dim V^G di characteristic0 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menetapkan E=Σρg/∣G∣; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menetapkan E=Σρg/∣G∣ dan membuktikan image fixed dan E identity di fixed pada unit Averaging operator invariants.</p>

  <h4>Poin bahasan</h4>
  <p>• menetapkan E=Σρg/∣G∣; • membuktikan image fixed dan E identity di fixed; • memperoleh E²=E</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Averaging operator invariants: menetapkan E=Σρg/∣G∣. Notasi lokal: E=Σgρg/∣G∣.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Reindex h g untuk memperolehρhE=E,sehingga image fixed. Contoh kerja: Trace E sama dim V^G di characteristic0. 2) Jika v fixed,Ev=v; akibatnya E²=E dan image tepat V^G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trace E sama dim V^G di characteristic0. Penyelesaian: Reindex h g untuk memperolehρhE=E,sehingga image fixed. Pemeriksaan: Jika v fixed,Ev=v; akibatnya E²=E dan image tepat V^G. Latihan: memperoleh E²=E.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; atas C bilangan ∣G∣ invertible; averaging berhingga sum, bukan grup integration.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-05B, B31-05C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-05E tentang menetapkan E=Σρg/∣G∣, subbab berikut B31-06A (Memilih retraction linear) mengerjakan memperluas basis W ke V; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-05E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Averaging projection Maschke</h2></summary>
  <p><strong>Catatan:</strong> Projection biasa dibuat equivariant dengan reindexing seluruh grup. Definisi Bab: k field dengan∣G∣ invertible; W invariant, P:V→W linear retraction; Pbar=Σρg Pρ(g⁻¹)/∣G∣. Batas Bab: Syarat char k tidak membagi∣G∣ wajib.</p>

  <details>
  <summary><h3>A. Memilih retraction linear</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Memilih retraction linear: contoh V berdimensi hingga sehingga pilihan basis elementer memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memperluas basis W ke V; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memperluas basis W ke V dan mendefinisikan P identity pada W dan nol complement linear pada unit Memilih retraction linear.</p>

  <h4>Poin bahasan</h4>
  <p>• memperluas basis W ke V; • mendefinisikan P identity pada W dan nol complement linear; • belum equivariant</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah P̄=Σ_g ρ(g)Pρ(g⁻¹)/|G|. Pertanyaan yang dijawab pada unit Memilih retraction linear: memperluas basis W ke V. Notasi lokal: P:V→W linear retraction. ∣G∣ invertible dalam k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Extend basis W menjadi basis V. Contoh kerja: V berdimensi hingga sehingga pilihan basis elementer. 2) Tetapkan P identity pada basis W dan nol pada tambahan basis; P|W=id meski belum equivariant.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V berdimensi hingga sehingga pilihan basis elementer. Untuk C2 acting swap coordinates, ambil W=span(1, 1), P=[[1, 0], [1, 0]]. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Image W, kernel span(1, −1), dan matrix commute dengan S. Penyelesaian: Extend basis W menjadi basis V. Pemeriksaan: Tetapkan P identity pada basis W dan nol pada tambahan basis; P|W=id meski belum equivariant. Latihan: belum equivariant.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga, k medan dan∣G∣ invertible; W invariant.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-06B, B31-06C, B31-06D, B31-06E; Orientasi: Pada B31-06B (Image dan restriction Pbar), pembaca perlu tiap conjugate image di W; bekal dari B31-06A ialah memperluas basis W ke V. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-06A→B31-06B dipertahankan: target meminta tiap conjugate image di W, dan bekal memperluas basis W ke V dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Image dan restriction Pbar</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Image dan restriction Pbar: Pbar²=Pbar mengikuti image dan restriction,bukan asumsi. Gunakan ilustrasi tersebut untuk tiap conjugate image di W; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat tiap conjugate image di W dan tiap conjugate identity pada W pada unit Image dan restriction Pbar.</p>

  <h4>Poin bahasan</h4>
  <p>• tiap conjugate image di W; • tiap conjugate identity pada W; • average tetap retraction</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Image dan restriction Pbar: tiap conjugate image di W. Notasi lokal: Pg=ρgPρ(g⁻¹).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Invariance W membuat Im Pg⊆W dan Pg(w)=w untuk w∈W. Contoh kerja: tiap conjugate image di W; tiap conjugate identity pada W; average tetap retraction. 2) Average Pbar tetap dua properties itu,sehingga Pbar²=Pbar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiap conjugate image di W; tiap conjugate identity pada W; average tetap retraction. Penyelesaian: Invariance W membuat Im Pg⊆W dan Pg(w)=w untuk w∈W. Pemeriksaan: Average Pbar tetap dua properties itu,sehingga Pbar²=Pbar. Latihan: average tetap retraction.</p>

  <h4>Batas Cakupan</h4>
  <p>∣G∣ invertible dalam k dan W invariant; P semula retraction linear. Batas khusus Image dan restriction Pbar: Pbar²=Pbar mengikuti image dan restriction,bukan asumsi. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-06A; Pemakai: B31-06C, B31-06D, B31-06E; Orientasi: Pada B31-06C (Equivariance average), pembaca perlu menghitung ρh Pbarρ(h⁻¹); bekal dari B31-06B ialah tiap conjugate image di W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-06B→B31-06C dipertahankan: target meminta menghitung ρh Pbarρ(h⁻¹), dan bekal tiap conjugate image di W dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Equivariance average</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Equivariance average: contoh ∣G∣ invertible membolehkan average memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung ρh Pbarρ(h⁻¹); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ρh Pbarρ(h⁻¹) dan substitusi index hg pada unit Equivariance average.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung ρh Pbarρ(h⁻¹); • substitusi index hg; • jumlah tidak berubah</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Equivariance average: menghitung ρh Pbarρ(h⁻¹). Notasi lokal: Pbar=ΣgPg/∣G∣.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) ConjugateρhPbarρ(h⁻¹)=ΣgP_hg/∣G∣. Contoh kerja: ∣G∣ invertible membolehkan average. 2) Permutasi index hg menjaga sum,maka Pbar commute dengan semuaρh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∣G∣ invertible membolehkan average. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Penyelesaian: ConjugateρhPbarρ(h⁻¹)=ΣgP_hg/∣G∣. Pemeriksaan: Permutasi index hg menjaga sum,maka Pbar commute dengan semuaρh. Latihan: jumlah tidak berubah.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga dan∣G∣ invertible dalam k untuk normalization sum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-06A, B31-06B; Pemakai: B31-06D, B31-06E; Orientasi: Pada B31-06D (Invariant complement kernel), pembaca perlu memakai Pbar equivariant; bekal dari B31-06C ialah menghitung ρh Pbarρ(h⁻¹). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-06C→B31-06D dipertahankan: target meminta memakai Pbar equivariant, dan bekal menghitung ρh Pbarρ(h⁻¹) dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Invariant complement kernel</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Invariant complement kernel: contoh V=W⊕ker Pbar memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai Pbar equivariant; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai Pbar equivariant dan ker Pbar invariant pada unit Invariant complement kernel.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai Pbar equivariant; • ker Pbar invariant; • menulis v=Pbar v+(v−Pbar v)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Invariant complement kernel: memakai Pbar equivariant. Notasi lokal: U=ker Pbar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equivariance memberi Pbarρgu=ρgPbaru=0,sehingga U invariant. Contoh kerja: V=W⊕ker Pbar. 2) v=Pbarv+(v−Pbarv) dengan irisan W∩U=0,maka jumlah langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V=W⊕ker Pbar. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Penyelesaian: Equivariance memberi Pbarρgu=ρgPbaru=0,sehingga U invariant. Pemeriksaan: v=Pbarv+(v−Pbarv) dengan irisan W∩U=0,maka jumlah langsung. Latihan: menulis v=Pbar v+(v−Pbar v).</p>

  <h4>Batas Cakupan</h4>
  <p>W invariant; Pbar equivariant retraction; ∣G∣ invertible dalam k pada konstruksinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-06A, B31-06B, B31-06C; Pemakai: B31-06E; Orientasi: Pada B31-06E (Kegagalan pembagian modular), pembaca perlu memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; bekal dari B31-06D ialah memakai Pbar equivariant. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-06D→B31-06E dipertahankan: target meminta memakai G=C2, k=F2, J=[[1, 1], [0, 1]], dan bekal memakai Pbar equivariant dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Kegagalan pembagian modular</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Kegagalan pembagian modular: contoh J²=I tetapi module bukan semisimple memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kegagalan Maschke pada characteristic pembagi orde grup melalui modul Jordan konkret.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; • semua invariant complement ke span e1 akan membutuhkan second eigenvector; • eigenspace hanya span e1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Kegagalan pembagian modular: memakai G=C2, k=F2, J=[[1, 1], [0, 1]]. Notasi lokal: J:C2→GL2(F2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung(J−I)(x,y)=(y,0); kernel hanya span e1. Contoh kerja: J²=I tetapi module bukan semisimple. 2) Invariant complement line harus fixed karena GL1(F2)={1},bertentangan dengan kernel tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di F2², J=[[1, 1], [0, 1]] memenuhi J²=I dan fixed vectors hanya span e1, sehingga tidak ada invariant complement bagi line tersebut. Latihan: Enumerasi tiga garis di F2² dan uji mana yang invariant, lalu hubungkan hasilnya dengan denominator ∣C2∣=0.</p>

  <h4>Batas Cakupan</h4>
  <p>G=C2 dan k=F2; averaging dengan 1/2 tidak didefinisikan dan tidak dipakai.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-03D, B31-06A, B31-06B, B31-06C, B31-06D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-06E tentang memakai G=C2, k=F2, J=[[1, 1], [0, 1]], subbab berikut B31-07A (Memilih submodule minimal) mengerjakan memilih nonzero invariant subspace berdimensi minimum; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-06E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 7: Maschke dan complete reducibility</h2></summary>
  <p><strong>Catatan:</strong> Induksi dimensi menghasilkan finite direct sum irreducibles. Definisi Bab: G finite, char k tidak membagi∣G∣; irreducible berarti nonzero tanpa proper nonzero invariant subspace. Batas Bab: Complete reducibility bukan hasil untuk setiap algebra Lie.</p>

  <details>
  <summary><h3>A. Memilih submodule minimal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Memilih submodule minimal: contoh Representasi nol adalah empty jumlah langsung,bukan irrep memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih nonzero invariant subspace berdimensi minimum; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih invariant S dengan dimensi positif minimum dan memeriksa alasannya pada “Memilih submodule minimal”.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih nonzero invariant subspace berdimensi minimum; • ia irreducible; • memakai berhingga dimension</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah langsung berhingga representasi tak tereduksi. Pertanyaan yang dijawab pada unit Memilih submodule minimal: memilih nonzero invariant subspace berdimensi minimum. Notasi lokal: S minimal nonzero invariant subspace.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih invariant S dengan dimensi positif minimum. Contoh kerja: Representasi nol adalah empty jumlah langsung,bukan irrep. 2) Proper nonzero invariant U⊂S akan lebih kecil,kontradiksi; jadi S irreducible.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Representasi nol adalah empty jumlah langsung,bukan irrep. Penyelesaian: Pilih invariant S dengan dimensi positif minimum. Pemeriksaan: Proper nonzero invariant U⊂S akan lebih kecil,kontradiksi; jadi S irreducible. Latihan: memakai berhingga dimension.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga, k medan nonmodular, representasi berdimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-07B, B31-07C, B31-07D; Orientasi: Pada B31-07B (Induksi dekomposisi), pembaca perlu mengambil complement Maschke; bekal dari B31-07A ialah memilih nonzero invariant subspace berdimensi minimum. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-07A→B31-07B dipertahankan: target meminta mengambil complement Maschke, dan bekal memilih nonzero invariant subspace berdimensi minimum dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Induksi dekomposisi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Induksi dekomposisi: contoh Tidak mengklaim summands embedded canonical memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil complement Maschke; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil complement Maschke dan dimension berkurang pada unit Induksi dekomposisi.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil complement Maschke; • dimension berkurang; • mengulangi sampai irreducibles</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Induksi dekomposisi: mengambil complement Maschke. Notasi lokal: V nonzero, S irreducible summand.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Maschke menyediakan invariant U dengan V=S⊕U. Contoh kerja: Tidak mengklaim summands embedded canonical. 2) Induksi dim U&lt;dim V memberi berhingga decomposition; V=0 menjadi empty sum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak mengklaim summands embedded canonical. Permutation C³ S3 splits diagonal line dan sum-zero plane dengan projection all-ones/3. Dimensions1+2=3. Kernel projection invariant karena permutation menjaga coordinate sum, sebagai concrete Maschke complement. Penyelesaian: Maschke menyediakan invariant U dengan V=S⊕U. Pemeriksaan: Induksi dim U&lt;dim V memberi berhingga decomposition; V=0 menjadi empty sum. Latihan: mengulangi sampai irreducibles.</p>

  <h4>Batas Cakupan</h4>
  <p>char k tidak membagi∣G∣ dan dim V berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-07A; Pemakai: B31-07C, B31-07D, B31-07E; Orientasi: Pada B31-07C (Semisimple quotient), pembaca perlu memakai dekomposisi V=W⊕U; bekal dari B31-07B ialah mengambil complement Maschke. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-07B→B31-07C dipertahankan: target meminta memakai dekomposisi V=W⊕U, dan bekal mengambil complement Maschke dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Semisimple quotient</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Semisimple quotient: contoh Medan tetap nonmodular memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai dekomposisi V=W⊕U; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai dekomposisi V=W⊕U dan quotient V/W≅U pada unit Semisimple quotient.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai dekomposisi V=W⊕U; • quotient V/W≅U; • menurunkan semisimplicity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Semisimple quotient: memakai dekomposisi V=W⊕U. Notasi lokal: V=W⊕U equivariant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Map U→V/W,u↦u+W injective karena irisan0. Contoh kerja: Medan tetap nonmodular. 2) Onto karena setiap v=w+u,dan aksi preserved; quotient isomorphic U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan tetap nonmodular. Permutation C³ S3 splits diagonal line dan sum-zero plane dengan projection all-ones/3. Dimensions1+2=3. Kernel projection invariant karena permutation menjaga coordinate sum, sebagai concrete Maschke complement. Penyelesaian: Map U→V/W,u↦u+W injective karena irisan0. Pemeriksaan: Onto karena setiap v=w+u,dan aksi preserved; quotient isomorphic U. Latihan: menurunkan semisimplicity.</p>

  <h4>Batas Cakupan</h4>
  <p>Nonmodular Maschke memberi invariant complement, tidak hanya complement linear.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-07A, B31-07B; Pemakai: B31-07D, B31-07E; Orientasi: Pada B31-07D (Isotypic components), pembaca perlu mengelompokkan semua copies satu irrep; bekal dari B31-07C ialah memakai dekomposisi V=W⊕U. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-07C→B31-07D dipertahankan: target meminta mengelompokkan semua copies satu irrep, dan bekal memakai dekomposisi V=W⊕U dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Isotypic components</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Isotypic components: contoh Dua trivial lines dalam C² tidak punya pemisahan garis kanonik memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengelompokkan semua copies satu irrep; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan seluruh summands equivalent Vi menjadi sum isotypic V[i] dan memeriksa alasannya pada “Isotypic components”.</p>

  <h4>Poin bahasan</h4>
  <p>• mengelompokkan semua copies satu irrep; • sum submodule terdefinisi; • membedakan component canonical dan basis copies</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Isotypic components: mengelompokkan semua copies satu irrep. Notasi lokal: Vi irreps pairwise nonisomorphic.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan seluruh summands equivalent Vi menjadi sum isotypic V[i]. Contoh kerja: Dua trivial lines dalam C² tidak punya pemisahan garis kanonik. 2) Schur membuat setiap equivariant map menghormati jenis,meskipun pilihan individual copies tidak canonical.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua trivial lines dalam C² tidak punya pemisahan garis kanonik. Penyelesaian: Kelompokkan seluruh summands equivalent Vi menjadi sum isotypic V[i]. Pemeriksaan: Schur membuat setiap equivariant map menghormati jenis,meskipun pilihan individual copies tidak canonical. Latihan: membedakan component canonical dan basis copies.</p>

  <h4>Batas Cakupan</h4>
  <p>k=C untuk scalar Schur dan ordinary isotypic interpretation.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-03C, B31-07A, B31-07B, B31-07C; Pemakai: B31-19E; Orientasi: Pada B31-19E (Multiplicity versus rank projector), pembaca perlu rank Pi=mi di; bekal dari B31-07D ialah mengelompokkan semua copies satu irrep. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-07D→B31-19E dipertahankan: target meminta rank Pi=mi di, dan bekal mengelompokkan semua copies satu irrep dipakai dalam alasan review: Kartu lintas-bab menyatakan: Projector central memproyeksi ke isotypic component, bukan satu chosen irreducible copy. Sumber B31-07D (Isotypic components) membahas • mengelompokkan semua copies satu irrep; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Counterexample comparison Lie</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Counterexample comparison Lie: contoh Tidak memindahkan averaging grup berhingga ke semua Lie representations memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan dan mencatat alasan Maschke tidak berlaku pada unit Counterexample comparison Lie.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan; • mencatat alasan Maschke tidak berlaku; • memisahkan hypotheses</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Counterexample comparison Lie: membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan. Notasi lokal: Jordan modules untuk grup/Lie.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada C2/F2,average tidak terdefinisi dan Jordan block tidak split. Contoh kerja: Tidak memindahkan averaging grup berhingga ke semua Lie representations. 2) Pada Lie line/C,tidak ada averaging grup berhingga yang memaksa splitting; kedua failures punya hypotheses berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak memindahkan averaging grup berhingga ke semua Lie representations. Penyelesaian: Pada C2/F2,average tidak terdefinisi dan Jordan block tidak split. Pemeriksaan: Pada Lie line/C,tidak ada averaging grup berhingga yang memaksa splitting; kedua failures punya hypotheses berbeda. Latihan: memisahkan hypotheses.</p>

  <h4>Batas Cakupan</h4>
  <p>Bedakan C2/F2 dari Aljabar Lie berdimensi1 atas C; bukan ordinary Maschke.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-15E, B31-07B, B31-07C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-07E tentang membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan, subbab berikut B31-08A (Nonzero intertwiner irrep) mengerjakan kernel invariant dan tidak seluruh V; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-07E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 8: Lemma Schur</h2></summary>
  <p><strong>Catatan:</strong> Irreducibility memberi division endomorphisms, algebraically closed memberi scalars. Definisi Bab: V, W irreducible finite-dimensional complex representations; T∈HomG(V, W). Batas Bab: Scalar conclusion membutuhkan C atau field algebraically closed.</p>

  <details>
  <summary><h3>A. Nonzero intertwiner irrep</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Nonzero intertwiner irrep: Dua nonisomorphic irreps punya Hom0. Gunakan ilustrasi tersebut untuk kernel invariant dan tidak seluruh V; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat kernel invariant dan tidak seluruh V dan image nonzero invariant pada unit Nonzero intertwiner irrep.</p>

  <h4>Poin bahasan</h4>
  <p>• kernel invariant dan tidak seluruh V; • image nonzero invariant; • memperoleh bijective T</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner; kesimpulan skalar untuk endomorfisme memakai bahwa C tertutup secara aljabar. Pertanyaan yang dijawab pada unit Nonzero intertwiner irrep: kernel invariant dan tidak seluruh V. Notasi lokal: T:V→W nonzero antara irreps.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kernel invariant tidak mungkin V, maka0. Contoh kerja: kernel invariant dan tidak seluruh V; image nonzero invariant; memperoleh bijective T. 2) Image invariant nonzero harus W; T bijective.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua nonisomorphic irreps punya Hom0. Pada representation1⊕sign C2, commutant diagonal matrices dimension2. Pada standard S3, commuting dengan R dan S memberi scalar matrices dimension1. Bandingkan intertwiner tak nol types berbeda, yang harus0. Penyelesaian: Kernel invariant tidak mungkin V, maka0. Pemeriksaan: Image invariant nonzero harus W; T bijective. Latihan: memperoleh bijective T.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie. Batas khusus Nonzero intertwiner irrep: Dua nonisomorphic irreps punya Hom0. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-08B, B31-08C, B31-08D, B31-08E; Orientasi: Pada B31-08B (Endomorphism irrep scalar), pembaca perlu memilih eigenvalue λ∈C; bekal dari B31-08A ialah kernel invariant dan tidak seluruh V. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-08A→B31-08B dipertahankan: target meminta memilih eigenvalue λ∈C, dan bekal kernel invariant dan tidak seluruh V dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Endomorphism irrep scalar</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Endomorphism irrep scalar: contoh EndG(V)=C I memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih eigenvalue λ∈C; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih eigenvalue λ∈C dan T−λI singular intertwiner pada unit Endomorphism irrep scalar.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih eigenvalue λ∈C; • T−λI singular intertwiner; • Schur pertama memaksanya zero</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Endomorphism irrep scalar: memilih eigenvalue λ∈C. Notasi lokal: T∈EndG(V), λ eigenvalue di C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) T−λI equivariant dan singular. Contoh kerja: EndG(V)=C I. 2) Schur intertwiner tak nol harus bijective; singular memaksa T−λI=0,sehingga T scalar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: EndG(V)=C I. Penyelesaian: T−λI equivariant dan singular. Pemeriksaan: Schur intertwiner tak nol harus bijective; singular memaksa T−λI=0,sehingga T scalar. Latihan: Schur pertama memaksanya zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Endomorphism irrep scalar": kesimpulan dibatasi pada fokus memilih eigenvalue λ∈C;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-08A; Pemakai: B31-08C, B31-08D, B31-08E; Orientasi: Pada B31-08C (Hom equivalent irreps), pembaca perlu memilih fixed isomorphism S; bekal dari B31-08B ialah memilih eigenvalue λ∈C. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-08B→B31-08C dipertahankan: target meminta memilih fixed isomorphism S, dan bekal memilih eigenvalue λ∈C dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Hom equivalent irreps</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Hom equivalent irreps: contoh Tidak menyatakan ada canonical isomorphism memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih fixed isomorphism S; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih fixed isomorphism S dan S⁻¹T scalar pada unit Hom equivalent irreps.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih fixed isomorphism S; • S⁻¹T scalar; • memperoleh dim Hom=1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Hom equivalent irreps: memilih fixed isomorphism S. Notasi lokal: S:V→W fixed isomorphism irreps.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) S⁻¹T∈EndG(V)=CI. Contoh kerja: Tidak menyatakan ada canonical isomorphism. 2) Jadi T=cS untuk unique c,memberi dim HomG(V,W)=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak menyatakan ada canonical isomorphism. Penyelesaian: S⁻¹T∈EndG(V)=CI. Pemeriksaan: Jadi T=cS untuk unique c,memberi dim HomG(V,W)=1. Latihan: memperoleh dim Hom=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Hom equivalent irreps": kesimpulan dibatasi pada fokus memilih fixed isomorphism S;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-08A, B31-08B; Pemakai: B31-08E; Orientasi: Pada B31-08E (Commutant reducible), pembaca perlu memakai decomposition copiesVi^mi; bekal dari B31-08C ialah memilih fixed isomorphism S. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-08C→B31-08E dipertahankan: target meminta memakai decomposition copiesVi^mi, dan bekal memilih fixed isomorphism S dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Batas field real</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Batas field real: contoh Rotation120° punya tidak ada invariant real line memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil C3 rotations pada R²; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil C3 rotations pada R² dan commuting complex structure memberi nonscalar endomorphism pada unit Batas field real.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil C3 rotations pada R²; • commuting complex structure memberi nonscalar endomorphism; • menunjukkan scalar theorem gagal atas R</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Batas field real: mengambil C3 rotations pada R². Notasi lokal: R rotation120° pada R².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) R minimal polynomial X²+X+1 tidak punya real root,sehingga representation real irreducible. Contoh kerja: Rotation120° punya tidak ada invariant real line. 2) Complex structure J commute dengan R tetapi bukan scalar real; scalar Schur tidak berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rotation120° punya tidak ada invariant real line. Penyelesaian: R minimal polynomial X²+X+1 tidak punya real root,sehingga representation real irreducible. Pemeriksaan: Complex structure J commute dengan R tetapi bukan scalar real; scalar Schur tidak berlaku. Latihan: menunjukkan scalar theorem gagal atas R.</p>

  <h4>Batas Cakupan</h4>
  <p>k=R, G=C3; algebraically closed hypothesis sengaja tidak dipenuhi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-08A, B31-08B; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-08D tentang mengambil C3 rotations pada R², subbab berikut B31-08E (Commutant reducible) mengerjakan memakai decomposition copiesVi^mi; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-08D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Commutant reducible</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Commutant reducible: contoh Untuk trivial⊕trivial,commutant M2(C) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai decomposition copiesVi^mi; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung commutant representasi reducible dengan mengelompokkan salinan irrep yang setipe.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai decomposition copiesVi^mi; • Schur membuat off-type blocks nol dan same-type scalar blocks; • memperoleh∏M_mi(C)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Commutant reducible: memakai decomposition copiesVi^mi. Notasi lokal: V=⊕i Vi^mi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Matrix blocks T_ij intertwine tiap copy; Schur membuat blocks antar types nol. Contoh kerja: Untuk trivial⊕trivial,commutant M2(C). 2) Blocks sesama type scalar,memberi EndG(V)≅∏i M_mi(C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dua salinan trivial C2, semua T∈M2(C) mengintertwine sehingga dim EndG=4, berbeda dari trivial⊕sign yang commutant-nya berdimensi 2. Latihan: Hitung dimensi EndG untuk tiga salinan trivial dan bandingkan dengan jumlah kuadrat multiplisitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi berdimensi hingga semisederhana atas C; pernyataan scalar Schur hanya untuk satu irrep.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-02E, B31-08A, B31-08B, B31-08C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-08E tentang memakai decomposition copiesVi^mi, subbab berikut B31-09A (Trace basis-independent) mengerjakan memakai tr(P⁻¹AP)=tr A; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-08E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 9: Karakter sebagai class function</h2></summary>
  <p><strong>Catatan:</strong> Trace menghapus basis, namun class order dan sizes tetap data wajib. Definisi Bab: χV(g)=trρg; S3 kelas(e), (12), (123) dengan sizes1, 3, 2. Batas Bab: Ordinary complex characters; bukan Brauer characters.</p>

  <details>
  <summary><h3>A. Trace basis-independent</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Trace basis-independent: contoh Karakter tidak mencatat pilihan basis memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai tr(P⁻¹AP)=tr A; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti basis oleh P dan gunakan tr(P⁻¹AP)=tr(APP⁻¹) dan memeriksa alasannya pada “Trace basis-independent”.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai tr(P⁻¹AP)=tr A; • menurunkan invariant equivalence; • memakai matrix trace cyclicity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang dipakai ialah (e), (12), (123), berukuran 1,3,2. Pertanyaan yang dijawab pada unit Trace basis-independent: memakai tr(P⁻¹AP)=tr A. Notasi lokal: χρ(g)=trρg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti basis oleh P dan gunakan tr(P⁻¹AP)=tr(APP⁻¹). Contoh kerja: Karakter tidak mencatat pilihan basis. 2) Hasil tr A,menunjukkan character tidak berubah basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karakter tidak mencatat pilihan basis. Classes S3 berukuran1, 3, 2. Standard trace row(2, 0, −1), permutation row(3, 1, 0), dan trivial row(1, 1, 1). Subtraction permutation−trivial menghasilkan standard; identity values mencocokkan dimensions. Penyelesaian: Ganti basis oleh P dan gunakan tr(P⁻¹AP)=tr(APP⁻¹). Pemeriksaan: Hasil tr A,menunjukkan character tidak berubah basis. Latihan: memakai matrix trace cyclicity.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-09B, B31-09C, B31-09D, B31-09E; Orientasi: Pada B31-09B (Conjugacy invariance), pembaca perlu menulis ρ(hgh⁻¹)=ρhρgρh⁻¹; bekal dari B31-09A ialah memakai tr(P⁻¹AP)=tr A. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-09A→B31-09B dipertahankan: target meminta menulis ρ(hgh⁻¹)=ρhρgρh⁻¹, dan bekal memakai tr(P⁻¹AP)=tr A dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Conjugacy invariance</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Conjugacy invariance: contoh Pada S3 cukup tiga values dengan class labels memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis ρ(hgh⁻¹)=ρhρgρh⁻¹; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis ρ(hgh⁻¹)=ρhρgρh⁻¹ dan trace sama pada unit Conjugacy invariance.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis ρ(hgh⁻¹)=ρhρgρh⁻¹; • trace sama; • memperoleh fungsi kelas</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Conjugacy invariance: menulis ρ(hgh⁻¹)=ρhρgρh⁻¹. Notasi lokal: χ(hgh⁻¹).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Homomorphism menulis image sebagaiρhρgρh⁻¹. Contoh kerja: Pada S3 cukup tiga values dengan class labels. 2) Cyclic trace mereduksi ke trρg,sehingga χ fungsi kelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada S3 cukup tiga values dengan class labels. Penyelesaian: Homomorphism menulis image sebagaiρhρgρh⁻¹. Pemeriksaan: Cyclic trace mereduksi ke trρg,sehingga χ fungsi kelas. Latihan: memperoleh fungsi kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Conjugacy invariance": kesimpulan dibatasi pada fokus menulis ρ(hgh⁻¹)=ρhρgρh⁻¹;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-09A; Pemakai: B31-09C, B31-09D; Orientasi: Pada B31-09C (Karakter direct sum), pembaca perlu memakai trace block diagonal; bekal dari B31-09B ialah menulis ρ(hgh⁻¹)=ρhρgρh⁻¹. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-09B→B31-09C dipertahankan: target meminta memakai trace block diagonal, dan bekal menulis ρ(hgh⁻¹)=ρhρgρh⁻¹ dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Karakter direct sum</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Karakter direct sum: contoh Permutation S3 character(3,1,0) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai trace block diagonal; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai trace block diagonal dan memperolehχ_(V⊕W)=χV+χW pada unit Karakter direct sum.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai trace block diagonal; • memperolehχ_(V⊕W)=χV+χW; • degree χ(1)=dim V</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Karakter direct sum: memakai trace block diagonal. Notasi lokal: χ_(V⊕W) dan χ(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Trace block diagonal ialah jumlah traces kedua blocks. Contoh kerja: Permutation S3 character(3,1,0). 2) Pada identity,tr I=dim V; untuk permutation S3 trace adalah jumlah fixed points.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Permutation S3 character(3, 1, 0). Classes S3 berukuran1, 3, 2. Standard trace row(2, 0, −1), permutation row(3, 1, 0), dan trivial row(1, 1, 1). Subtraction permutation−trivial menghasilkan standard; identity values mencocokkan dimensions. Penyelesaian: Trace block diagonal ialah jumlah traces kedua blocks. Pemeriksaan: Pada identity,tr I=dim V; untuk permutation S3 trace adalah jumlah fixed points. Latihan: degree χ(1)=dim V.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Karakter direct sum": kesimpulan dibatasi pada fokus memakai trace block diagonal;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-09A, B31-09B; Pemakai: B31-09D, B31-09E; Orientasi: Pada B31-09D (Karakter tensor dan dual), pembaca perlu memakai trace Kronecker product; bekal dari B31-09C ialah memakai trace block diagonal. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-09C→B31-09D dipertahankan: target meminta memakai trace Kronecker product, dan bekal memakai trace block diagonal dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Karakter tensor dan dual</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Karakter tensor dan dual: contoh Standard S3(2,0,−1) tensor sign tetap sama memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai trace Kronecker product; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai trace Kronecker product dan χtensor=χVχW pada unit Karakter tensor dan dual.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai trace Kronecker product; • χtensor=χVχW; • dual character conjugate karena berorde hingga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Karakter tensor dan dual: memakai trace Kronecker product. Notasi lokal: χtensor dan χdual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Trace A⊗B=Σij AiiBjj=tr A tr B. Contoh kerja: Standard S3(2,0,−1) tensor sign tetap sama. 2) Dual invers transpose memberi tr A⁻¹=conj tr A pada berhingga-order complex matrices.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Standard S3(2,0,−1) tensor sign tetap sama. Penyelesaian: Trace A⊗B=Σij AiiBjj=tr A tr B. Pemeriksaan: Dual invers transpose memberi tr A⁻¹=conj tr A pada berhingga-order complex matrices. Latihan: dual character conjugate karena berorde hingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Karakter tensor dan dual": kesimpulan dibatasi pada fokus memakai trace Kronecker product;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08D, B31-04D, B31-09A, B31-09B, B31-09C; Pemakai: B31-09E; Orientasi: Pada B31-09E (Character bukan vector eigenbasis), pembaca perlu membedakan trace values dan eigenvectors; bekal dari B31-09D ialah memakai trace Kronecker product. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-09D→B31-09E dipertahankan: target meminta membedakan trace values dan eigenvectors, dan bekal memakai trace Kronecker product dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Character bukan vector eigenbasis</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Character bukan vector eigenbasis: contoh Claim karakter menentukan representation ditunda sampai orthogonality memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan trace values dan eigenvectors; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih A dan P⁻¹AP dengan P tak trivial; traces sama tetapi coordinate eigenvectors berubah dan memeriksa alasannya pada “Character bukan vector eigenbasis”.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan trace values dan eigenvectors; • memberi dua matrices conjugate dengan basis berbeda; • menyebut berhingga complex equivalence theorem belum dibuktikan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Character bukan vector eigenbasis: membedakan trace values dan eigenvectors. Notasi lokal: Trace versus eigenvectors.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil A dan P⁻¹AP dengan P tak trivial; traces sama tetapi coordinate eigenvectors berubah. Contoh kerja: Claim karakter menentukan representation ditunda sampai orthogonality; uji relasi χ(g)=tr ρ(g) dan catat asumsi yang dipakai. 2) Jadi character bukan daftar eigenvectors; equivalence ditentukan setelah multiplicity theorem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Claim karakter menentukan representation ditunda sampai orthogonality. Penyelesaian: Ambil A dan P⁻¹AP dengan P tak trivial; traces sama tetapi coordinate eigenvectors berubah. Pemeriksaan: Jadi character bukan daftar eigenvectors; equivalence ditentukan setelah multiplicity theorem. Latihan: menyebut berhingga complex equivalence theorem belum dibuktikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Character bukan vector eigenbasis": kesimpulan dibatasi pada fokus membedakan trace values dan eigenvectors;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-09A, B31-09C, B31-09D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-09E tentang membedakan trace values dan eigenvectors, subbab berikut B31-10A (Weighted sum) mengerjakan mengelompokkan sum per conjugacy class; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-09E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 10: Inner product dan Hom averaging</h2></summary>
  <p><strong>Catatan:</strong> Inner product karakter muncul sebagai trace projector pada Hom. Definisi Bab: 〈χ, ψ〉=Σg conjχ(g)ψ(g)/∣G∣=Σkelas size(C)conjχ(c)ψ(c)/∣G∣. Batas Bab: C, finite dimension; bobot kelas tidak boleh dihapus.</p>

  <details>
  <summary><h3>A. Weighted sum</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Weighted sum: contoh Untuk S3 weights(1,3,2)/6 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengelompokkan sum per conjugacy class; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali dalam karakter dengan bobot kelas konjugasi yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>• mengelompokkan sum per conjugacy class; • memakai fungsi kelas; • menentukan urutan rows</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap kelas. Pertanyaan yang dijawab pada unit Weighted sum: mengelompokkan sum per conjugacy class. Notasi lokal: 〈χ, ψ〉=Σg conjχ(g)ψ(g)/∣G∣.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pecah G menjadi disjoint conjugacy classes. Contoh kerja: Untuk S3 weights(1,3,2)/6. 2) Fungsi kelas constant pada tiap class,sehingga kontribusi class C ialah size(C)conjχ(c)ψ(c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kelas S3 berukuran 1, 3, 2, pasangan karakter trivial dengan standar adalah (2+3·0+2·(−1))/6=0. Latihan: Hitung norm berbobot karakter permutasi (3, 1, 0) dan tentukan apakah ia irreducible berdasarkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan kelas identitas, transposisi, siklus tiga dan ukurannya 1, 3, 2 harus dipasangkan konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-10B, B31-10C, B31-10D, B31-10E; Orientasi: Pada B31-10B (Character Hom), pembaca perlu memakai Hom≅V*⊗W; bekal dari B31-10A ialah mengelompokkan sum per conjugacy class. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10A→B31-10B dipertahankan: target meminta memakai Hom≅V*⊗W, dan bekal mengelompokkan sum per conjugacy class dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Character Hom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Character Hom: contoh Hom invariants adalah intertwiner space memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai Hom≅V*⊗W; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan karakter ruang Hom sebagai hasil kali karakter dual domain dan karakter kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai Hom≅V*⊗W; • memperolehχHom(g)=conjχV(g)χW(g); • menerapkan trace average</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Character Hom: memakai Hom≅V*⊗W. Notasi lokal: Hom(V, W)≅V*⊗W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Character aksi Hom ialahχV(g⁻¹)χW(g). Contoh kerja: Hom invariants adalah intertwiner space. 2) Atas C,χV(g⁻¹)=conjχV(g),memberi integrand hasil kali dalam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk V=trivial dan W=standar S3, karakter Hom(V, W) sama dengan (2, 0, −1) karena χV(g⁻¹)=1 pada setiap kelas. Latihan: Ambil V=W=standar, hitung karakter Hom pada transposisi dan siklus tiga dari hasil kali karakter dual.</p>

  <h4>Batas Cakupan</h4>
  <p>V, W kompleks berdimensi hingga dan G berhingga; konjugasi karakter domain menggunakan orde berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-10A; Pemakai: B31-10C, B31-10D, B31-10E; Orientasi: Pada B31-10C (Trace projector), pembaca perlu memakai E²=E sehingga eigenvalues0, 1; bekal dari B31-10B ialah memakai Hom≅V*⊗W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10B→B31-10C dipertahankan: target meminta memakai E²=E sehingga eigenvalues0, 1, dan bekal memakai Hom≅V*⊗W dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Trace projector</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Trace projector: contoh Equality integers sebagai bilangan kompleks,tidak cuma modulo p memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai E²=E sehingga eigenvalues0, 1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan trace proyektor perataan sama dengan dimensi ruang intertwiner tanpa memakai daftar irreps lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai E²=E sehingga eigenvalues0, 1; • trace E=rank E; • memperoleh〈χV, χW〉=dim HomG(V, W)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Trace projector: memakai E²=E sehingga eigenvalues0, 1. Notasi lokal: EH average di Hom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) EH²=EH sehingga Hom=Im EH⊕ker EH,diagonal eigenvalues1,0. Contoh kerja: Equality integers sebagai bilangan kompleks,tidak cuma modulo p. 2) Trace EH=rank EH=dim HomG(V,W); gunakan linearitas trace untuk character sum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C2 pada V=trivial⊕sign, perataan konjugasi T↦(T+STS)/2 mematikan entri luar diagonal dan menyisakan ruang HomG berdimensi 2. Latihan: Susun matriks operator perataan pada basis E11, E12, E21, E22 dan hitung trace serta rank-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga dan medan C; E adalah operator pada ruang Hom, bukan matriks T yang sedang dirata-ratakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-10A, B31-10B; Pemakai: B31-10D, B31-10E; Orientasi: Pada B31-10D (Norm karakter), pembaca perlu mengkhususkan V=W; bekal dari B31-10C ialah memakai E²=E sehingga eigenvalues0, 1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10C→B31-10D dipertahankan: target meminta mengkhususkan V=W, dan bekal memakai E²=E sehingga eigenvalues0, 1 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Norm karakter</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Norm karakter: contoh Trivial⊕sign C2 norm²2,irrep norm²1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengkhususkan V=W; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan norm karakter dengan dimensi aljabar endomorfisme dan mendeteksi representasi yang belum irreducible.</p>

  <h4>Poin bahasan</h4>
  <p>• mengkhususkan V=W; • memperoleh dim EndG(V); • menguji irrep dan reducible</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Norm karakter: mengkhususkan V=W. Notasi lokal: 〈χV, χV〉.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hom trace formula memberi dim EndG(V). Contoh kerja: Trivial⊕sign C2 norm²2,irrep norm²1. 2) Untuk trivial⊕sign C2,commutant diagonal dimension2; untuk irrep dimension1 oleh Schur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karakter trivial⊕sign C2 bernilai (2, 0), sehingga norm kuadratnya (4+0)/2=2, sesuai dua parameter diagonal di commutant. Latihan: Hitung norm karakter dua salinan trivial, lalu bandingkan dengan dimensi aljabar matriks dua kali dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Penafsiran melalui multiplisitas dipakai setelah semisimplicity tersedia; V bukan ruang nol pada kriteria norm satu.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-10A, B31-10B, B31-10C; Pemakai: B31-11D; Orientasi: Pada B31-11D (Irreducibility norm criterion), pembaca perlu memakai Σmi² untuk norm²; bekal dari B31-10D ialah mengkhususkan V=W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10D→B31-11D dipertahankan: target meminta memakai Σmi² untuk norm², dan bekal mengkhususkan V=W dipakai dalam alasan review: Kartu lintas-bab menyatakan: Norm squared character sama dimension commutant sebelum norm1 criterion dipakai. Sumber B31-10D (Norm karakter) membahas • mengkhususkan V=W; • memperoleh dim EndG(V); • menguji…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Salah bobot class</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Salah bobot class: contoh Pada S3,trivial versus standard raw sum1,bobot sum0 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung dot product tanpa sizes; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis kesalahan perhitungan karakter akibat penghilangan ukuran kelas atau faktor normalisasi.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung dot product tanpa sizes; • membandingkan weighted product; • memberi contradiction orthogonality</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Salah bobot class: menghitung dot product tanpa sizes. Notasi lokal: S3 weights(1, 3, 2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Raw sum trivial×standard=2+0−1=1. Contoh kerja: Pada S3,trivial versus standard raw sum1,bobot sum0. 2) Weighted sum=1·2+3·0+2·(−1)=0; division6 memberi orthogonality.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah tak berbobot trivial×standar S3 adalah 2+0−1=1, tetapi jumlah berbobot 2+3·0−2=0 menunjukkan keduanya ortogonal. Latihan: Hitung norm standar dengan dan tanpa bobot kelas, lalu tunjukkan metode mana yang menghasilkan 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel ordinary S3 atas C; jumlah kelas bukan pengganti orde grup 6 dalam denominator.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-10A, B31-10B, B31-10C; Pemakai: B31-14D; Orientasi: Pada B31-14D (Tiga rows dan Gram), pembaca perlu memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); bekal dari B31-10E ialah menghitung dot product tanpa sizes. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-10E→B31-14D dipertahankan: target meminta memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1), dan bekal menghitung dot product tanpa sizes dipakai dalam alasan review: Kartu lintas-bab menyatakan: Gram tabel wajib sizes kelas1,3,2; raw sum memberi jawaban salah. Sumber B31-10E (Salah bobot class) membahas • menghitung dot product tanpa sizes; • membandingkan weighted…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 11: Orthogonality dan multiplicity</h2></summary>
  <p><strong>Catatan:</strong> Schur plus Hom formula membuktikan theorem, bukan sekadar cek tabel. Definisi Bab: χi irreducible complex characters; V≅⊕miVi. Batas Bab: Multiplicity nonnegative integer untuk actual characters, bukan semua class functions.</p>

  <details>
  <summary><h3>A. Row orthogonality</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Row orthogonality: contoh Nonisomorphic labels diperlukan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menggabungkan dim Hom dari Schur; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggabungkan dim Hom dari Schur dan memperoleh〈χi, χj〉=δij pada unit Row orthogonality.</p>

  <h4>Poin bahasan</h4>
  <p>• menggabungkan dim Hom dari Schur; • memperoleh〈χi, χj〉=δij; • menyatakan all hypotheses</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩. Pertanyaan yang dijawab pada unit Row orthogonality: menggabungkan dim Hom dari Schur. Notasi lokal: Vi, Vj irreps.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Schur memberi Hom dimension0 jika nonisomorphic dan 1 jika same type. Contoh kerja: Nonisomorphic labels diperlukan. 2) Hom trace formula mengubah dimensions itu menjadi〈χi,χj〉=δij.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nonisomorphic labels diperlukan. Character standard tensor square(4, 0, 1) mempunyai multiplicities1, 1, 1 terhadap trivial, sign, standard. Dimension check1+1+2=4. Product character theorem dan orthogonality, tidak inspeksi eigenbasis, memberi decomposition. Penyelesaian: Schur memberi Hom dimension0 jika nonisomorphic dan 1 jika same type. Pemeriksaan: Hom trace formula mengubah dimensions itu menjadi〈χi,χj〉=δij. Latihan: menyatakan all hypotheses.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-11B, B31-11C, B31-11D, B31-11E; Orientasi: Pada B31-11B (Extract multiplicity), pembaca perlu mengembangkanχV=Σmiχi; bekal dari B31-11A ialah menggabungkan dim Hom dari Schur. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11A→B31-11B dipertahankan: target meminta mengembangkanχV=Σmiχi, dan bekal menggabungkan dim Hom dari Schur dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Extract multiplicity</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Extract multiplicity: contoh Permutation S3 memberi multiplicities1,0,1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengembangkanχV=Σmiχi; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih hasil kali dalam dengan χj dan pakai linearitas dan memeriksa alasannya pada “Extract multiplicity”.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkanχV=Σmiχi; • mengambil hasil kali dalam dengan χj; • mendapatkan mj</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Extract multiplicity: mengembangkanχV=Σmiχi. Notasi lokal: χV=Σi miχi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil hasil kali dalam dengan χj dan pakai linearitas. Contoh kerja: Permutation S3 memberi multiplicities1,0,1. 2) Orthogonality membuat semua terms kecuali j nol,sehingga mj=〈χj,χV〉.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Permutation S3 memberi multiplicities1, 0, 1. Dimension check1+1+2=4. Penyelesaian: Ambil hasil kali dalam dengan χj dan pakai linearitas. Pemeriksaan: Orthogonality membuat semua terms kecuali j nol,sehingga mj=〈χj,χV〉. Latihan: mendapatkan mj.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Extract multiplicity": kesimpulan dibatasi pada fokus mengembangkanχV=Σmiχi;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-11A; Pemakai: B31-11C, B31-11D, B31-11E; Orientasi: Pada B31-11C (Uniqueness dekomposisi), pembaca perlu memakai multiplicities dari character; bekal dari B31-11B ialah mengembangkanχV=Σmiχi. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11B→B31-11C dipertahankan: target meminta memakai multiplicities dari character, dan bekal mengembangkanχV=Σmiχi dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Uniqueness dekomposisi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Uniqueness dekomposisi: contoh Ini tidak menjadikan embedded copies canonical memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai multiplicities dari character; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai multiplicities dari character dan Schur dan dekomposisi penuh menjadi representasi tak tereduksi pada unit Uniqueness dekomposisi.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai multiplicities dari character; • Schur dan dekomposisi penuh menjadi representasi tak tereduksi; • equivalence iff equal character</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Uniqueness dekomposisi: memakai multiplicities dari character. Notasi lokal: V, W semisimple dengan χV=χW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hasil kali dalam tiapχi memberi multiplicities sama. Contoh kerja: Ini tidak menjadikan embedded copies canonical. 2) Pairkan copies Vi lewat isomorphisms dan jumlah langsung maps; V≅W tanpa canonical embedded splitting.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ini tidak menjadikan embedded copies canonical. Dimension check1+1+2=4. Penyelesaian: Hasil kali dalam tiapχi memberi multiplicities sama. Pemeriksaan: Pairkan copies Vi lewat isomorphisms dan jumlah langsung maps; V≅W tanpa canonical embedded splitting. Latihan: equivalence iff equal character.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Uniqueness dekomposisi": kesimpulan dibatasi pada fokus memakai multiplicities dari character;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-11A, B31-11B; Pemakai: B31-11D; Orientasi: Pada B31-11D (Irreducibility norm criterion), pembaca perlu memakai Σmi² untuk norm²; bekal dari B31-11C ialah memakai multiplicities dari character. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11C→B31-11D dipertahankan: target meminta memakai Σmi² untuk norm², dan bekal memakai multiplicities dari character dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Irreducibility norm criterion</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Irreducibility norm criterion: contoh Fungsi kelas bernorm1 belum otomatis character memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai Σmi² untuk norm²; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kriteria irreducibility norm satu dengan membatasi objek pada karakter representasi aktual.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai Σmi² untuk norm²; • bila V nonzero norm²1 maka satu copy satu irrep; • menyatakan actual representation</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Irreducibility norm criterion: memakai Σmi² untuk norm². Notasi lokal: V≠0 actual representation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Decompose V dan hitung norm²χV=Σmi². Contoh kerja: Fungsi kelas bernorm1 belum otomatis character. 2) Jika norm²1,tepat satu mi=1 dan lainnya0,sehingga V irreducible.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karakter standar S3=(2, 0, −1) mempunyai norm (4+2)/6=1 sehingga representasi standarnya irreducible. Latihan: Buktikan norm satu memaksa tepat satu multiplisitas bernilai 1 dengan menulis norm sebagai Σmi².</p>

  <h4>Batas Cakupan</h4>
  <p>V tidak nol dan representasi kompleks grup berhingga; fungsi kelas tanpa realisasi representasi tidak memenuhi syarat kriteria.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-10D, B31-11A, B31-11B, B31-11C; Pemakai: B31-14D; Orientasi: Pada B31-14D (Tiga rows dan Gram), pembaca perlu memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); bekal dari B31-11D ialah memakai Σmi² untuk norm². Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11D→B31-14D dipertahankan: target meminta memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1), dan bekal memakai Σmi² untuk norm² dipakai dalam alasan review: Kartu lintas-bab menyatakan: Standard actual character dengan norm1 irreducible; rows bukan sekadar calon class functions. Sumber B31-11D (Irreducibility norm criterion) membahas • memakai Σmi² untuk norm²; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Tensor decomposition via characters</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Tensor decomposition via characters: contoh Standard⊗standard S3=trivial⊕sign⊕standard memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengalikan characters; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendekomposisi tensor representasi menggunakan karakter hasil kali dan orthogonality berbobot.</p>

  <h4>Poin bahasan</h4>
  <p>• mengalikan characters; • mengambil weighted products; • memeriksa dimension sum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Tensor decomposition via characters: mengalikan characters. Notasi lokal: χ_(V⊗W)=χVχW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Multiply class values entrywise. Contoh kerja: Standard⊗standard S3=trivial⊕sign⊕standard. 2) Ambil weighted inner products dengan tiap irrep dan cekΣmi di=dim V dim W untuk decomposition.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kuadrat karakter standar S3 menghasilkan (4, 0, 1), yang mempunyai hasil kali dalam 1 dengan masing-masing karakter trivial, sign, standar. Latihan: Periksa identitas dimensi 1+1+2=4 dan tentukan karakter dual standar sebelum menghitung tensor square lagi.</p>

  <h4>Batas Cakupan</h4>
  <p>Ordinary character atas C dan ukuran kelas S3 1, 3, 2; tidak mereduksi tabel ini modulo 2 atau 3.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-11A, B31-11B; Pemakai: B31-14E; Orientasi: Pada B31-14E (Dekomposisi standard tensor), pembaca perlu menghitung product row(4, 0, 1); bekal dari B31-11E ialah mengalikan characters. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-11E→B31-14E dipertahankan: target meminta menghitung product row(4, 0, 1), dan bekal mengalikan characters dipakai dalam alasan review: Kartu lintas-bab menyatakan: Tensor character entrywise product lalu inner products memberi decomposition standard square. Sumber B31-11E (Tensor decomposition via characters) membahas • mengalikan characters…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 12: Regular representation</h2></summary>
  <p><strong>Catatan:</strong> Setiap irrep muncul dan multiplicity sama dimension. Definisi Bab: A=C[G], basis eg; left regular action Lh eg=e_hg. Batas Bab: Left/right action conventions dibedakan.</p>

  <details>
  <summary><h3>A. Regular character</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Regular character: contoh S3 row(6,0,0) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung fixed basis vectors left translation; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung fixed basis vectors left translation dan hanya identity mempunyai fixed pada unit Regular character.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung fixed basis vectors left translation; • hanya identity mempunyai fixed; • χreg=(∣G∣, 0, ., 0)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}. Pertanyaan yang dijawab pada unit Regular character: menghitung fixed basis vectors left translation. Notasi lokal: A=C[G] reguler kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lh eg=e_hg fixed iff h=1. Contoh kerja: S3 row(6,0,0); uji relasi χreg=(∣G∣, 0, ., 0) dan catat asumsi yang dipakai. 2) Trace permutation matrix∣G∣ pada 1 dan 0 selainnya,memberi regular character., 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S3 row(6, 0, 0). Regular S3 row(6, 0, 0) memberi multiplicities1, 1, 2 melalui identity-only weighted sum. Dimensions1²+1²+2²=6. Setiap irrep muncul karena cyclic image C[G]→V onto dan Maschke splits kernel. Penyelesaian: Lh eg=e_hg fixed iff h=1. Pemeriksaan: Trace permutation matrix∣G∣ pada 1 dan 0 selainnya,memberi regular character. Latihan: χreg=(∣G∣, 0, ., 0).</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-12B, B31-12C, B31-12D, B31-12E; Orientasi: Pada B31-12B (Setiap irrep quotient regular), pembaca perlu memilih v≠0 di irrep V; bekal dari B31-12A ialah menghitung fixed basis vectors left translation. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-12A→B31-12B dipertahankan: target meminta memilih v≠0 di irrep V, dan bekal menghitung fixed basis vectors left translation dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Setiap irrep quotient regular</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Setiap irrep quotient regular: contoh Berhingga list irreps karena regular berdimensi hingga memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih v≠0 di irrep V; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih v≠0 di irrep V dan map A→V, a↦av onto pada unit Setiap irrep quotient regular.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih v≠0 di irrep V; • map A→V, a↦av onto; • Maschke memberi summand</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Setiap irrep quotient regular: memilih v≠0 di irrep V. Notasi lokal: v≠0 di irrep V, F:A→V, a↦av.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Image F invariant nonzero sehingga seluruh V. Contoh kerja: Berhingga list irreps karena regular berdimensi hingga. 2) Maschke memisah kernel,jadi V muncul sebagai summand regular; jumlah types berhingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berhingga list irreps karena regular berdimensi hingga. Dimensions1²+1²+2²=6. Penyelesaian: Image F invariant nonzero sehingga seluruh V. Pemeriksaan: Maschke memisah kernel,jadi V muncul sebagai summand regular; jumlah types berhingga. Latihan: Maschke memberi summand.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Setiap irrep quotient regular": kesimpulan dibatasi pada fokus memilih v≠0 di irrep V;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-12A; Pemakai: B31-12C, B31-12D, B31-12E; Orientasi: Pada B31-12C (Multiplicity regular), pembaca perlu memasukkanχreg ke hasil kali dalam; bekal dari B31-12B ialah memilih v≠0 di irrep V. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-12B→B31-12C dipertahankan: target meminta memasukkanχreg ke hasil kali dalam, dan bekal memilih v≠0 di irrep V dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Multiplicity regular</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Multiplicity regular: contoh S3 regular=1⊕sign⊕2standard memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memasukkanχreg ke hasil kali dalam; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memasukkanχreg ke hasil kali dalam dan memperoleh mi=χi(1)=di pada unit Multiplicity regular.</p>

  <h4>Poin bahasan</h4>
  <p>• memasukkanχreg ke hasil kali dalam; • memperoleh mi=χi(1)=di; • menulis regular decomposition</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Multiplicity regular: memasukkanχreg ke hasil kali dalam. Notasi lokal: χreg=(∣G∣, 0, …, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hasil kali dalam dengan χi hanya kontribusi identity. Contoh kerja: S3 regular=1⊕sign⊕2standard. 2) Multiplicity=(∣G∣/∣G∣)χi(1)=di.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S3 regular=1⊕sign⊕2standard. Dimensions1²+1²+2²=6. Penyelesaian: Hasil kali dalam dengan χi hanya kontribusi identity. Pemeriksaan: Multiplicity=(∣G∣/∣G∣)χi(1)=di. Latihan: menulis regular decomposition.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Multiplicity regular": kesimpulan dibatasi pada fokus memasukkanχreg ke hasil kali dalam;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-12A, B31-12B; Pemakai: B31-12D, B31-12E; Orientasi: Pada B31-12D (Sum squares dimensions), pembaca perlu mengevaluasi regular character di1; bekal dari B31-12C ialah memasukkanχreg ke hasil kali dalam. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-12C→B31-12D dipertahankan: target meminta mengevaluasi regular character di1, dan bekal memasukkanχreg ke hasil kali dalam dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Sum squares dimensions</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Sum squares dimensions: contoh 1²+1²+2²=6 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengevaluasi regular character di1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan identitas jumlah kuadrat dimensi dari dekomposisi regular yang lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>• mengevaluasi regular character di1; • memperoleh Σdi²=∣G∣; • memakai sebagai consistency check</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Sum squares dimensions: mengevaluasi regular character di1. Notasi lokal: A≅⊕i Vi^di.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi dimension decomposition regular. Contoh kerja: 1²+1²+2²=6. 2) Dim A=∣G∣ dan tiap block dimension di²,sehinggaΣdi²=∣G∣.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada S3, dimensi irreps 1, 1, 2 memberi 1²+1²+2²=6, sama dengan dimensi regular C[S3]. Latihan: Untuk C4, gunakan empat irreps satu dimensi untuk memeriksa jumlah kuadrat dan jelaskan asal multiplicity degree.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga di C dan kelengkapan daftar irreps harus dibuktikan sebelum jumlah diambil sebagai daftar exhaustive.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-12A, B31-12B, B31-12C; Pemakai: B31-12E; Orientasi: Pada B31-12E (Endomorphism regular), pembaca perlu setiap A-linear endomorphism ditentukan image1; bekal dari B31-12D ialah mengevaluasi regular character di1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-12D→B31-12E dipertahankan: target meminta setiap A-linear endomorphism ditentukan image1, dan bekal mengevaluasi regular character di1 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Endomorphism regular</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Endomorphism regular: End_A(A)≅A^op. Gunakan ilustrasi tersebut untuk setiap A-linear endomorphism ditentukan image1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi endomorfisme modul regular kiri dengan right multiplication dan membuktikan orientasi komposisinya.</p>

  <h4>Poin bahasan</h4>
  <p>• setiap A-linear endomorphism ditentukan image1; • ia right multiplication; • composition membalik product</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Endomorphism regular: setiap A-linear endomorphism ditentukan image1. Notasi lokal: T∈End_A(A), b=T(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) A-linearity memberi T(a)=aT(1)=ab. Contoh kerja: setiap A-linear endomorphism ditentukan image1; ia right multiplication; composition membalik product. 2) Rb∘Rc=R_cb,maka correspondence b↦Rb anti-isomorphism A→End_A(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A=C[C2], endomorfisme A-linear T ditentukan T(1)=a+bs dan T(s)=as+b, sehingga ada dua parameter bebas. Latihan: Buktikan Rb∘Rc=R_(cb) untuk right multiplication pada algebra umum dan jelaskan munculnya opposite algebra.</p>

  <h4>Batas Cakupan</h4>
  <p>A associative unital; commutativity contoh C[C2] tidak dipakai untuk menyembunyikan urutan terbalik bukti umum. Batas khusus Endomorphism regular: End_A(A)≅A^op. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-12A, B31-12B, B31-12C, B31-12D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-12E tentang setiap A-linear endomorphism ditentukan image1, subbab berikut B31-13A (Basis class sums) mengerjakan membandingkan coefficients h a h⁻¹=a; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-12E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 13: Banyaknya irreps dan completeness tabel</h2></summary>
  <p><strong>Catatan:</strong> Pusat group algebra menghitung kelas dan banyak blok secara independen. Definisi Bab: Z(A) center C[G]; class sums zC=Σg∈C g; irreps V1, ..., Vr. Batas Bab: Tidak mengasumsikan theorem jumlah irreps saat membuktikannya.</p>

  <details>
  <summary><h3>A. Basis class sums</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Basis class sums: contoh dim Z(C[S3])=3 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan coefficients h a h⁻¹=a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan coefficients h a h⁻¹=a dan coefficients konstan per kelas pada unit Basis class sums.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan coefficients h a h⁻¹=a; • coefficients konstan per kelas; • class sums independent</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui dekomposisi aljabar grup. Pertanyaan yang dijawab pada unit Basis class sums: membandingkan coefficients h a h⁻¹=a. Notasi lokal: a=Σg ag g central.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equality hah⁻¹=a memaksa coefficients constant tiap conjugacy orbit. Contoh kerja: dim Z(C[S3])=3. 2) Class sums disjoint supports memberi independent spanning basis Z(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dim Z(C[S3])=3. S3 punya tiga conjugacy classes, jadi class sums memberi center dimension3. Regular decomposition memberi commutant C×C×M2(C), center dimension3. Equality ini menjustifikasi tiga irreps exhaustive, bukan mengasumsikan rows tabel lengkap. Penyelesaian: Equality hah⁻¹=a memaksa coefficients constant tiap conjugacy orbit. Pemeriksaan: Class sums disjoint supports memberi independent spanning basis Z(A). Latihan: class sums independent.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-13B, B31-13C, B31-13D; Orientasi: Pada B31-13B (Center commutant regular), pembaca perlu memakai A^op≅End_A(A); bekal dari B31-13A ialah membandingkan coefficients h a h⁻¹=a. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-13A→B31-13B dipertahankan: target meminta memakai A^op≅End_A(A), dan bekal membandingkan coefficients h a h⁻¹=a dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Center commutant regular</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Center commutant regular: contoh Maka dim Z(A)=r memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai A^op≅End_A(A); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan regular decomposition dan block form Schur dan memeriksa alasannya pada “Center commutant regular”.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai A^op≅End_A(A); • dekomposisi regular dan Schur memberi∏M_di(C); • center tiap block satu dimensi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Center commutant regular: memakai A^op≅End_A(A). Notasi lokal: End_A(A)≅∏i M_di(C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan regular decomposition dan block form Schur. Contoh kerja: Maka dim Z(A)=r. 2) Center setiap matrix block scalar,jadi dimension center r,sama center A^op.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Maka dim Z(A)=r. Penyelesaian: Gunakan regular decomposition dan block form Schur. Pemeriksaan: Center setiap matrix block scalar,jadi dimension center r,sama center A^op. Latihan: center tiap block satu dimensi.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Center commutant regular": kesimpulan dibatasi pada fokus memakai A^op≅End_A(A);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-13A; Pemakai: B31-13C, B31-13D; Orientasi: Pada B31-13C (Jumlah irrep sama kelas), pembaca perlu menyamakan dua perhitungan dim center; bekal dari B31-13B ialah memakai A^op≅End_A(A). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-13B→B31-13C dipertahankan: target meminta menyamakan dua perhitungan dim center, dan bekal memakai A^op≅End_A(A) dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Jumlah irrep sama kelas</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Jumlah irrep sama kelas: contoh Tiga rows orthonormal S3 telah exhaustive memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyamakan dua perhitungan dim center; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyamakan dua perhitungan dim center dan memperoleh r=jumlah conjugacy classes pada unit Jumlah irrep sama kelas.</p>

  <h4>Poin bahasan</h4>
  <p>• menyamakan dua perhitungan dim center; • memperoleh r=jumlah conjugacy classes; • menutup completeness</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Jumlah irrep sama kelas: menyamakan dua perhitungan dim center. Notasi lokal: r jumlah irreps, k jumlah classes.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Class sums memberi dim Z(A)=k. Contoh kerja: Tiga rows orthonormal S3 telah exhaustive. 2) Opposite-algebra/commutant computation memberi dimension r,sehingga r=k tanpa asumsi completeness sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga rows orthonormal S3 telah exhaustive. Penyelesaian: Class sums memberi dim Z(A)=k. Pemeriksaan: Opposite-algebra/commutant computation memberi dimension r,sehingga r=k tanpa asumsi completeness sebelumnya. Latihan: menutup completeness.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Jumlah irrep sama kelas": kesimpulan dibatasi pada fokus menyamakan dua perhitungan dim center;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-13A, B31-13B; Pemakai: B31-13D, B31-13E; Orientasi: Pada B31-13D (Characters basis class functions), pembaca perlu memakai row orthogonality untuk independence; bekal dari B31-13C ialah menyamakan dua perhitungan dim center. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-13C→B31-13D dipertahankan: target meminta memakai row orthogonality untuk independence, dan bekal menyamakan dua perhitungan dim center dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Characters basis class functions</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Characters basis class functions: contoh Setiap fungsi kelas ekspansi kompleks,bukan selalu actual character memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai row orthogonality untuk independence; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai row orthogonality untuk independence dan jumlah rows sama dimension fungsi kelas pada unit Characters basis class functions.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai row orthogonality untuk independence; • jumlah rows sama dimension fungsi kelas; • memperoleh spanning</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Characters basis class functions: memakai row orthogonality untuk independence. Notasi lokal: CF(G) complex fungsi kelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nilai per class membuat dim CF(G)=k. Contoh kerja: Setiap fungsi kelas ekspansi kompleks,bukan selalu actual character. 2) r=k orthonormal characters independent,sehingga basis CF(G).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap fungsi kelas ekspansi kompleks,bukan selalu actual character. Penyelesaian: Nilai per class membuat dim CF(G)=k. Pemeriksaan: r=k orthonormal characters independent,sehingga basis CF(G). Latihan: memperoleh spanning.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Characters basis class functions": kesimpulan dibatasi pada fokus memakai row orthogonality untuk independence;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-13A, B31-13B, B31-13C; Pemakai: B31-13E; Orientasi: Pada B31-13E (Column orthogonality), pembaca perlu menulis weighted square character matrix U; bekal dari B31-13D ialah memakai row orthogonality untuk independence. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-13D→B31-13E dipertahankan: target meminta menulis weighted square character matrix U, dan bekal memakai row orthogonality untuk independence dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Column orthogonality</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Column orthogonality: contoh Σi conjχi(c)χi(d)=0 untuk kelas berbeda,diagonal∣G∣/size(C) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis weighted square character matrix U; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan orthogonality kolom dari matriks karakter ternormalisasi setelah jumlah baris dan kolom terbukti sama.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis weighted square character matrix U; • rows unitary dan square; • columns unitary juga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Column orthogonality: menulis weighted square character matrix U. Notasi lokal: U_iC=√(size(C)/∣G∣)χi(c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Row orthogonality memberi UU*=I pada square matrix U. Contoh kerja: Σi conjχi(c)χi(d)=0 untuk kelas berbeda,diagonal∣G∣/size(C). 2) Maka U*U=I; expand entries untuk column orthogonality dengan centralizer weights.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kolom identitas dan transposisi S3, jumlah 1·1+1·(−1)+2·0=0, sedangkan norm kolom transposisi 1+1+0=2=6/3. Latihan: Hitung norm kolom siklus tiga dari nilai 1, 1, −1 lalu cocokkan dengan ukuran centralizer 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Kelengkapan character basis dan kesamaan jumlah irreps dengan kelas telah tersedia; tidak memakai column orthogonality untuk membuktikan premisnya sendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-13C, B31-13D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-13E tentang menulis weighted square character matrix U, subbab berikut B31-14A (Plane sum-zero) mengerjakan memisahkan C³=diagonal⊕W; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-13E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 14: Tabel dan matrix S3</h2></summary>
  <p><strong>Catatan:</strong> Matrix konkret dan character decomposition saling memverifikasi. Definisi Bab: r=(123), s=(12); r³=s²=1, srs=r⁻¹; basis plane u=e1−e2, v=e2−e3. Batas Bab: Gunakan convention action permutation ex↦e_gx.</p>

  <details>
  <summary><h3>A. Plane sum-zero</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Plane sum-zero: contoh χW=(2,0,−1) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memisahkan C³=diagonal⊕W; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memisahkan C³=diagonal⊕W dan W invariant pada unit Plane sum-zero.</p>

  <h4>Poin bahasan</h4>
  <p>• memisahkan C³=diagonal⊕W; • W invariant; • menghitung character subtraction</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃. Pertanyaan yang dijawab pada unit Plane sum-zero: memisahkan C³=diagonal⊕W. Notasi lokal: W={(x1, x2, x3):Σxi=0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Projection ke diagonal ialah(Σxi/3)(1,1,1). Contoh kerja: χW=(2,0,−1). 2) Kernel W invariant dan complement diagonal; trace subtraction memberi(3,1,0)−(1,1,1)=(2,0,−1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: χW=(2, 0, −1). R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]] satisfy R³=S²=I, SRS=R². Traces2, 0, −1 pada identity, transposition, 3-cycle. Weighted norm1 membuktikan standard irrep actual representation. Penyelesaian: Projection ke diagonal ialah(Σxi/3)(1,1,1). Pemeriksaan: Kernel W invariant dan complement diagonal; trace subtraction memberi(3,1,0)−(1,1,1)=(2,0,−1). Latihan: menghitung character subtraction.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-14B, B31-14C, B31-14D, B31-14E, B31-14F; Orientasi: Pada B31-14B (Matrices generator standard), pembaca perlu menghitung r(u)=v, r(v)=−u−v; bekal dari B31-14A ialah memisahkan C³=diagonal⊕W. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-14A→B31-14B dipertahankan: target meminta menghitung r(u)=v, r(v)=−u−v, dan bekal memisahkan C³=diagonal⊕W dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Matrices generator standard</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Matrices generator standard: contoh R=[[0,−1],[1,−1]],S=[[-1,1],[0,1]] memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung r(u)=v, r(v)=−u−v; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan r=(123):ru=v, rv=−u−v; apply s=(12):su=−u, sv=u+v dan memeriksa alasannya pada “Matrices generator standard”.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung r(u)=v, r(v)=−u−v; • s(u)=−u, s(v)=u+v; • menulis columns</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Matrices generator standard: menghitung r(u)=v, r(v)=−u−v. Notasi lokal: u=e1−e2, v=e2−e3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Apply r=(123):ru=v,rv=−u−v; apply s=(12):su=−u,sv=u+v. Contoh kerja: R=[[0,−1],[1,−1]],S=[[-1,1],[0,1]]. 2) Masukkan coordinates sebagai columns R,S,bukan rows.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R=[[0,−1],[1,−1]],S=[[-1,1],[0,1]]. Penyelesaian: Apply r=(123):ru=v,rv=−u−v; apply s=(12):su=−u,sv=u+v. Pemeriksaan: Masukkan coordinates sebagai columns R,S,bukan rows. Latihan: menulis columns.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Matrices generator standard": kesimpulan dibatasi pada fokus menghitung r(u)=v, r(v)=−u−v;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-14A; Pemakai: B31-14C, B31-14D; Orientasi: Pada B31-14C (Validasi presentation S3), pembaca perlu memeriksa R³=I, S²=I, SRS=R⁻¹; bekal dari B31-14B ialah menghitung r(u)=v, r(v)=−u−v. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-14B→B31-14C dipertahankan: target meminta memeriksa R³=I, S²=I, SRS=R⁻¹, dan bekal menghitung r(u)=v, r(v)=−u−v dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Validasi presentation S3</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Validasi presentation S3: contoh Jangan menukar convention permutation tanpa menyesuaikan matrices memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa R³=I, S²=I, SRS=R⁻¹; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan untuk R³=I, S²=I dan memeriksa alasannya pada “Validasi presentation S3”.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa R³=I, S²=I, SRS=R⁻¹; • trace R=−1, trace S=0; • membangun representation</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Validasi presentation S3: memeriksa R³=I, S²=I, SRS=R⁻¹. Notasi lokal: R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Multiply untuk R³=I,S²=I. Contoh kerja: Jangan menukar convention permutation tanpa menyesuaikan matrices. 2) Compute SRS=R²=R⁻¹,sehingga presentation S3 terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jangan menukar convention permutation tanpa menyesuaikan matrices. Penyelesaian: Multiply untuk R³=I,S²=I. Pemeriksaan: Compute SRS=R²=R⁻¹,sehingga presentation S3 terpenuhi. Latihan: membangun representation.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Validasi presentation S3": kesimpulan dibatasi pada fokus memeriksa R³=I, S²=I, SRS=R⁻¹;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-14A, B31-14B; Pemakai: B31-14D, B31-14F; Orientasi: Pada B31-14D (Tiga rows dan Gram), pembaca perlu memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); bekal dari B31-14C ialah memeriksa R³=I, S²=I, SRS=R⁻¹. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-14C→B31-14D dipertahankan: target meminta memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1), dan bekal memeriksa R³=I, S²=I, SRS=R⁻¹ dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Tiga rows dan Gram</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Tiga rows dan Gram: contoh Sum dimension squares6 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung weighted Gram memakai sizes1, 3, 2; diagonal1 dan off-diagonal0 dan memeriksa alasannya pada “Tiga rows dan Gram”.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); • weighted Gram I3; • memakai completeness Bab13</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Tiga rows dan Gram: memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1). Notasi lokal: Rows1, ε, W pada classes e, t, r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung weighted Gram memakai sizes1,3,2; diagonal1 dan off-diagonal0. Contoh kerja: Sum dimension squares6. 2) Karena classes tiga dan rows tiga,tabel exhaustive oleh completeness theorem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sum dimension squares6. Penyelesaian: Hitung weighted Gram memakai sizes1,3,2; diagonal1 dan off-diagonal0. Pemeriksaan: Karena classes tiga dan rows tiga,tabel exhaustive oleh completeness theorem. Latihan: memakai completeness Bab13.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Tiga rows dan Gram": kesimpulan dibatasi pada fokus memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-10E, B31-11D, B31-14A, B31-14B, B31-14C; Pemakai: B31-14E, B31-14F; Orientasi: Pada B31-14E (Dekomposisi standard tensor), pembaca perlu menghitung product row(4, 0, 1); bekal dari B31-14D ialah memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-14D→B31-14E dipertahankan: target meminta menghitung product row(4, 0, 1), dan bekal memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1) dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Dekomposisi standard tensor</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dekomposisi standard tensor: contoh W⊗W≅1⊕sign⊕W memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung product row(4, 0, 1); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung product row(4, 0, 1) dan inner products1, 1, 1 pada unit Dekomposisi standard tensor.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung product row(4, 0, 1); • inner products1, 1, 1; • mencocokkan dimensions4</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dekomposisi standard tensor: menghitung product row(4, 0, 1). Notasi lokal: χW²=(4, 0, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Weighted products dengan 1,ε,W masing-masing(4+2)/6=1, (4+2)/6=1, (8−2)/6=1. Contoh kerja: W⊗W≅1⊕sign⊕W. 2) Dimensional check1+1+2=4 cocok W⊗W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: W⊗W≅1⊕sign⊕W. Penyelesaian: Weighted products dengan 1,ε,W masing-masing(4+2)/6=1, (4+2)/6=1, (8−2)/6=1. Pemeriksaan: Dimensional check1+1+2=4 cocok W⊗W. Latihan: mencocokkan dimensions4.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dekomposisi standard tensor": kesimpulan dibatasi pada fokus menghitung product row(4, 0, 1);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-11E, B31-14A, B31-14D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-14E tentang menghitung product row(4, 0, 1), subbab berikut B31-14F (Tandingan modular S3) mengerjakan membatasi ordinary table ke char0; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-14E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>F. Tandingan modular S3</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Tandingan modular S3: contoh Tidak mereduksi nilai tabel begitu saja untuk decomposition modular memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membatasi ordinary table ke char0; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membatasi ordinary table ke char0 dan menyatakan average gagal bila char2 atau 3 pada unit Tandingan modular S3.</p>

  <h4>Poin bahasan</h4>
  <p>• membatasi ordinary table ke char0; • menyatakan average gagal bila char2 atau 3; • merujuk Jordan C2 counterexample</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Tandingan modular S3: membatasi ordinary table ke char0. Notasi lokal: χordinary S3 dan modular reduction.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Maschke menggunakan denominator6,yang tidak invertible di char2 atau 3. Contoh kerja: Tidak mereduksi nilai tabel begitu saja untuk decomposition modular. 2) Oleh sebab itu decomposition ordinary tidak diwariskan hanya dengan mereduksi entries tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak mereduksi nilai tabel begitu saja untuk decomposition modular. Penyelesaian: Maschke menggunakan denominator6,yang tidak invertible di char2 atau 3. Pemeriksaan: Oleh sebab itu decomposition ordinary tidak diwariskan hanya dengan mereduksi entries tabel. Latihan: merujuk Jordan C2 counterexample.</p>

  <h4>Batas Cakupan</h4>
  <p>Ordinary tabel atas C; contrast hanya medan characteristic2 atau 3, tanpa teori modular penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-14A, B31-14C, B31-14D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-14F tentang membatasi ordinary table ke char0, subbab berikut B31-15A (Irrep abelian satu dimensi) mengerjakan tiapρg intertwines karena G abelian; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-14F dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 15: Grup abelian dan cyclic</h2></summary>
  <p><strong>Catatan:</strong> Schur memaksa image commute sebagai scalars pada irrep. Definisi Bab: G finite abelian, complex representations; Cn=〈g〉, ζ primitive nth root. Batas Bab: Tidak memindahkan hasil ke irreducibles real tanpa adjustment.</p>

  <details>
  <summary><h3>A. Irrep abelian satu dimensi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Irrep abelian satu dimensi: Untuk C3 tiga complex irreps,bukan real rotation2 sebagai complex irrep. Gunakan ilustrasi tersebut untuk tiapρg intertwines karena G abelian; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan irreps kompleks grup abelian berhingga berdimensi satu melalui komutasi aksi dan lemma Schur.</p>

  <h4>Poin bahasan</h4>
  <p>• tiapρg intertwines karena G abelian; • Schur membuat scalar; • invariant setiap line; • irreducibility memaksa dimension1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar primitif ζ berorde n. Pertanyaan yang dijawab pada unit Irrep abelian satu dimensi: tiapρg intertwines karena G abelian. Notasi lokal: G abelian, Vi complex irrep.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Semuaρg commute dengan ρh,sehinggaρg∈EndG(Vi)=CI. Contoh kerja: tiapρg intertwines karena G abelian; Schur membuat scalar; invariant setiap line; irreducibility memaksa dimension1. 2) Setiap line invariant; irreducibility memaksa dim Vi=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C2 setiap irrep kompleks berdimensi satu, dengan dua kemungkinan ρ(s)=1 atau −1 karena operator generator harus skalar dan kuadratnya identitas. Latihan: Gunakan Schur untuk menjelaskan mengapa representasi dua dimensi trivial⊕sign bukan irrep meskipun grupnya abelian.</p>

  <h4>Batas Cakupan</h4>
  <p>Medan C untuk kesimpulan skalar; irreducible mensyaratkan V tidak nol. Batas khusus Irrep abelian satu dimensi: Untuk C3 tiga complex irreps,bukan real rotation2 sebagai complex irrep. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-15B, B31-15C, B31-15D, B31-15E; Orientasi: Pada B31-15B (Karakter cyclic eksplisit), pembaca perlu mengirim generator keζj; bekal dari B31-15A ialah tiapρg intertwines karena G abelian. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-15A→B31-15B dipertahankan: target meminta mengirim generator keζj, dan bekal tiapρg intertwines karena G abelian dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Karakter cyclic eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Karakter cyclic eksplisit: contoh j=0,.,n−1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengirim generator keζj; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan seluruh karakter grup siklik dari pilihan akar satuan dan menentukan kernel masing-masing.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim generator keζj; • menurunkan χj(g^a)=ζ^(ja); • memperoleh n maps</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Karakter cyclic eksplisit: mengirim generator keζj. Notasi lokal: Cn=〈g〉, ζ primitive n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Set ρj(g)=ζj; relation gⁿ=1 terpenuhi. Contoh kerja: j=0,.,n−1. 2) Homomorphism memberi χj(g^a)=ζ^(ja),untuk j modulo n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C4, karakter χ1 mempunyai nilai (1, i, −1, −i) pada 1, g, g², g³ dan menghormati relasi g⁴=1. Latihan: Tuliskan empat nilai χ2 dan tentukan kernel representasi satu dimensinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Medan C dan n≥1; urutan pangkat g^a ditetapkan sebelum menulis baris karakter.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-15A; Pemakai: B31-15C, B31-15D, B31-15E; Orientasi: Pada B31-15C (Orthogonality geometric sum), pembaca perlu menghitung Σa ζ^((i−j)a); bekal dari B31-15B ialah mengirim generator keζj. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-15B→B31-15C dipertahankan: target meminta menghitung Σa ζ^((i−j)a), dan bekal mengirim generator keζj dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Orthogonality geometric sum</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Orthogonality geometric sum: contoh Untuk C2 rows(1,1), (1,−1) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung Σa ζ^((i−j)a); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ortogonalitas karakter siklik dengan pemisahan rasio geometrik satu dan bukan satu.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung Σa ζ^((i−j)a); • nol bila i≠j; • memperoleh norm1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Orthogonality geometric sum: menghitung Σa ζ^((i−j)a). Notasi lokal: q=ζ^(i−j).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika i≠j,q≠1 dan(1−q)Σa=0.n−1 q^a=1−qⁿ=0. Contoh kerja: Untuk C2 rows(1,1), (1,−1). 2) Maka sum0; jika i=j,sum n,memberi normalized hasil kali dalamδij.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C4, jumlah 1+i+i²+i³=0 membuktikan pasangan χ0, χ1 ortogonal setelah dibagi 4. Latihan: Hitung hasil kali dalam χ1 dengan χ3 memakai jumlah geometrik dan jelaskan mengapa hasilnya nol.</p>

  <h4>Batas Cakupan</h4>
  <p>q di C dan n berhingga; pembagian oleh 1−q hanya pada kasus q≠1.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-15A, B31-15B; Pemakai: B31-15D; Orientasi: Pada B31-15D (Diagonalization representations abelian), pembaca perlu memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional; bekal dari B31-15C ialah menghitung Σa ζ^((i−j)a). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-15C→B31-15D dipertahankan: target meminta memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional, dan bekal menghitung Σa ζ^((i−j)a) dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Diagonalization representations abelian</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Diagonalization representations abelian: contoh Semua matrices dapat didiagonal secara serentak memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi basis diagonal serentak representasi kompleks grup abelian berhingga dari dekomposisi garis invariant.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional; • memperoleh simultaneous eigenbasis; • menegaskan berhingga complex setting</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Diagonalization representations abelian: memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional. Notasi lokal: V complex rep berhingga abelian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Maschke memberi decomposition irreps. Contoh kerja: Semua matrices dapat didiagonal secara serentak. 2) Tiap irrep line,memilih basis satu vector per line membuat semuaρg diagonal sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Representasi C3 dengan aksi diag(1, ζ, ζ²) sudah terurai menjadi tiga garis eigen generator yang invariant terhadap seluruh pangkatnya. Latihan: Diberi matriks basis baru P invertibel, jelaskan cara memperoleh basis diagonal serentak untuk P⁻¹diag(1, ζ, ζ²)P.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup berhingga abelian dan ruang kompleks berdimensi hingga; satu basis digunakan untuk semua elemen grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-15A, B31-15B, B31-15C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-15D tentang memakai dekomposisi penuh menjadi representasi tak tereduksi satu-dimensional, subbab berikut B31-15E (Dual dan tensor cyclic) mengerjakan menambahkan indices modulo n untuk tensor; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-15D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Dual dan tensor cyclic</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dual dan tensor cyclic: contoh χ1⊗χ2=χ0 pada C3 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menambahkan indices modulo n untuk tensor; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung operasi tensor dan dual karakter siklik melalui aritmetika indeks modulo orde grup.</p>

  <h4>Poin bahasan</h4>
  <p>• menambahkan indices modulo n untuk tensor; • menegasi index dual; • mengenali trivial index</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dual dan tensor cyclic: menambahkan indices modulo n untuk tensor. Notasi lokal: χi⊗χj, χi* untuk Cn.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Product valuesζ^(ia)ζ^(ja)=ζ^((i+j)a). Contoh kerja: χ1⊗χ2=χ0 pada C3. 2) Invers unsur givesζ^(−ia); indices tensor ditambah dan dual dinegasi modulo n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C5, χ2⊗χ4=χ1 karena 2+4≡1 mod 5, sedangkan dual χ2 adalah χ3 karena 2+3≡0. Latihan: Tentukan χ3⊗χ3 dan dual χ4, lalu periksa nilai kedua identitas pada generator g.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh n=5 di C; penambahan indeks dilakukan modulo 5, bukan sebagai dimensi representasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-15A, B31-15B; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-15E tentang menambahkan indices modulo n untuk tensor, subbab berikut B31-16A (Balanced quotient induction) mengerjakan mengambil free symbols g⊗w linear di w; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-15E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 16: Induksi melalui cosets</h2></summary>
  <p><strong>Catatan:</strong> Induced representation dibangun sebagai balanced tensor, bukan formula karakter tanpa ruang. Definisi Bab: H≤G, W H-module; Ind_H^G W=C[G]⊗_(C[H])W; gh⊗w=g⊗hw. Batas Bab: H finite index otomatis; balanced module tensor dirujuk Buku26 dengan konstruksi lokal.</p>

  <details>
  <summary><h3>A. Balanced quotient induction</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Balanced quotient induction: contoh Left cosets gH dipakai memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil free symbols g⊗w linear di w; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil free symbols g⊗w linear di w dan memaksakan gh⊗w=g⊗hw pada unit Balanced quotient induction.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil free symbols g⊗w linear di w; • memaksakan gh⊗w=g⊗hw; • G aksi left multiplication well-defined</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw. Pertanyaan yang dijawab pada unit Balanced quotient induction: mengambil free symbols g⊗w linear di w. Notasi lokal: Ind W=C[G]⊗_(C[H])W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Quotient symbols linear di w oleh gh⊗w−g⊗hw. Contoh kerja: Left cosets gH dipakai. 2) Left multiplication a sends relation ke agh⊗w−ag⊗hw,sehingga aksi G turun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Left cosets gH dipakai. H=〈(12)〉≤S3 index3. Ind trivial mempunyai basis tiga cosets dan permutation aksi. Dimensions[G:H]·1=3; images generator memberi permutation matrices, dan character counts fixed cosets(3, 1, 0). Penyelesaian: Quotient symbols linear di w oleh gh⊗w−g⊗hw. Pemeriksaan: Left multiplication a sends relation ke agh⊗w−ag⊗hw,sehingga aksi G turun. Latihan: G aksi left multiplication well-defined.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-16B, B31-16C, B31-16D, B31-16E; Orientasi: Pada B31-16B (Coset basis induction), pembaca perlu memilih left coset representatives t; bekal dari B31-16A ialah mengambil free symbols g⊗w linear di w. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-16A→B31-16B dipertahankan: target meminta memilih left coset representatives t, dan bekal mengambil free symbols g⊗w linear di w dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Coset basis induction</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Coset basis induction: contoh dim Ind=[G:H]dim W memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih left coset representatives t; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih left coset representatives t dan decomposition C[G]=⊕t tC[H] pada unit Coset basis induction.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih left coset representatives t; • decomposition C[G]=⊕t tC[H]; • memperoleh⊕t t⊗W</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Coset basis induction: memilih left coset representatives t. Notasi lokal: t representatives left cosets G/H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap g uniquely t h,sehingga C[G]=⊕t tC[H] sebagai right module. Contoh kerja: dim Ind=[G:H]dim W. 2) Tensor tiap summand dengan W memberi⊕t W dan dimension[G:H]dim W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dim Ind=[G:H]dim W. H=〈(12)〉≤S3 index3. Penyelesaian: Setiap g uniquely t h,sehingga C[G]=⊕t tC[H] sebagai right module. Pemeriksaan: Tensor tiap summand dengan W memberi⊕t W dan dimension[G:H]dim W. Latihan: memperoleh⊕t t⊗W.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Coset basis induction": kesimpulan dibatasi pada fokus memilih left coset representatives t;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-16A; Pemakai: B31-16C, B31-16D, B31-16E; Orientasi: Pada B31-16C (Matrix action cosets), pembaca perlu menulis gt=t′h; bekal dari B31-16B ialah memilih left coset representatives t. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-16B→B31-16C dipertahankan: target meminta menulis gt=t′h, dan bekal memilih left coset representatives t dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Matrix action cosets</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Matrix action cosets: contoh Ind trivial adalah permutation module G/H memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis gt=t′h; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan g pada t⊗w menjadi t′h⊗w=t′⊗hw dan memeriksa alasannya pada “Matrix aksi cosets”.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis gt=t′h; • mengirim t⊗w ke t′⊗hw; • menjaga multiplication; • membedakan pilihan representatives</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Matrix action cosets: menulis gt=t′h. Notasi lokal: gt=t′h dengan h∈H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Apply g pada t⊗w menjadi t′h⊗w=t′⊗hw. Contoh kerja: Ind trivial adalah permutation module G/H. 2) Masukkan matrix aksi h sebagai block dari column t ke row t′; relasi quotient menjamin multiplication.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ind trivial adalah permutation module G/H. H=〈(12)〉≤S3 index3. Penyelesaian: Apply g pada t⊗w menjadi t′h⊗w=t′⊗hw. Pemeriksaan: Masukkan matrix aksi h sebagai block dari column t ke row t′; relasi quotient menjamin multiplication. Latihan: menjaga multiplication.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Matrix action cosets": kesimpulan dibatasi pada fokus menulis gt=t′h;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-16A, B31-16B; Pemakai: B31-16D, B31-16E; Orientasi: Pada B31-16D (Induction dari trivial subgroup), pembaca perlu memakai H={1}, W=C; bekal dari B31-16C ialah menulis gt=t′h. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-16C→B31-16D dipertahankan: target meminta memakai H={1}, W=C, dan bekal menulis gt=t′h dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Induction dari trivial subgroup</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Induction dari trivial subgroup: contoh Ind_1^G 1=C[G] memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai H={1}, W=C; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan induksi trivial dari subgroup identitas sama dengan representasi reguler melalui isomorfisme basis.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai H={1}, W=C; • memperoleh regular module; • cocokkan dimension dan character</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Induction dari trivial subgroup: memakai H={1}, W=C. Notasi lokal: H={1}, W=C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Balanced relations hanya scalars sehingga eg⊗1 menjadi basis indexed G. Contoh kerja: Ind_1^G 1=C[G]. 2) Left aksi permutes basis via g′g,tepat reguler kiri module.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induksi dari subgroup identitas ke C3 memberi basis 1⊗1, g⊗1, g²⊗1 dan aksi g memutar ketiga basis, yakni regular representation. Latihan: Tulis matriks aksi generator pada basis coset tersebut dan hitung trace-nya pada 1, g, g².</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga dan medan C; subgroup identitas mempunyai index ∣G∣ sehingga dimensi induksi ∣G∣.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-16A, B31-16B, B31-16C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-16D tentang memakai H={1}, W=C, subbab berikut B31-16E (Transitivity induction) mengerjakan memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-16D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Transitivity induction</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Transitivity induction: contoh Dimension indices multiply,tetapi proof map tetap diperlukan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G dan memeriksa balancing pada unit Transitivity induction.</p>

  <h4>Poin bahasan</h4>
  <p>• memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G; • memeriksa balancing; • membangun invers</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Transitivity induction: memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G. Notasi lokal: H≤K≤G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Map g⊗ (k⊗w)↦gk⊗w menghormati kedua balancing relations. Contoh kerja: Dimension indices multiply,tetapi proof map tetap diperlukan. 2) Invers g⊗w↦g⊗ (1⊗w) mempunyai kedua compositions identity pada generators.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dimension indices multiply,tetapi proof map tetap diperlukan. Penyelesaian: Map g⊗ (k⊗w)↦gk⊗w menghormati kedua balancing relations. Pemeriksaan: Invers g⊗w↦g⊗ (1⊗w) mempunyai kedua compositions identity pada generators. Latihan: membangun invers.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Transitivity induction": kesimpulan dibatasi pada fokus memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-16A, B31-16B, B31-16C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-16E tentang memetakan g⊗ (k⊗w) ke gk⊗w untuk H≤K≤G, subbab berikut B31-17A (Restriction Hom ke unit coset) mengerjakan memakai h⊗w=1⊗hw; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-16E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 17: Frobenius reciprocity elementer</h2></summary>
  <p><strong>Catatan:</strong> Bijection Hom dibuktikan lewat restriction pada 1⊗W. Definisi Bab: HomG(Ind_H^G W, V)≅HomH(W, Res_H V); F↦(w↦F(1⊗w)). Batas Bab: Arah maps dan H-action harus cocok.</p>

  <details>
  <summary><h3>A. Restriction Hom ke unit coset</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Restriction Hom ke unit coset: contoh Tidak memilih value independent untuk tiap coset memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai h⊗w=1⊗hw; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai h⊗w=1⊗hw dan membuktikan H-equivariance pada unit Restriction Hom ke unit coset.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai h⊗w=1⊗hw; • membuktikan H-equivariance; • linearity obvious</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w). Pertanyaan yang dijawab pada unit Restriction Hom ke unit coset: memakai h⊗w=1⊗hw. Notasi lokal: F:Ind W→V G-linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) f(w)=F(1⊗w); f(hw)=F(h⊗w)=hF(1⊗w). Contoh kerja: Tidak memilih value independent untuk tiap coset. 2) Jadi f H-linear,memberi restriction Hom map.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak memilih value independent untuk tiap coset. Penyelesaian: f(w)=F(1⊗w); f(hw)=F(h⊗w)=hF(1⊗w). Pemeriksaan: Jadi f H-linear,memberi restriction Hom map. Latihan: linearity obvious.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-17B, B31-17C, B31-17D, B31-17E; Orientasi: Pada B31-17B (Membangun inverse reciprocity), pembaca perlu dari f H-linear tetapkan F(g⊗w)=g f(w); bekal dari B31-17A ialah memakai h⊗w=1⊗hw. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-17A→B31-17B dipertahankan: target meminta dari f H-linear tetapkan F(g⊗w)=g f(w), dan bekal memakai h⊗w=1⊗hw dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Membangun inverse reciprocity</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Membangun inverse reciprocity: F(gh⊗w)=gh f(w)=g f(hw). Gunakan ilustrasi tersebut untuk dari f H-linear tetapkan F(g⊗w)=g f(w); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan F(g⊗w)=g f(w); gh f(w)=g f(hw) membuktikan relasi seimbang dan memeriksa alasannya pada “Membangun invers reciprocity”.</p>

  <h4>Poin bahasan</h4>
  <p>• dari f H-linear tetapkan F(g⊗w)=g f(w); • memeriksa relasi seimbang; • memperoleh G-linearity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Membangun inverse reciprocity: dari f H-linear tetapkan F(g⊗w)=g f(w). Notasi lokal: f:W→Res V H-linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan F(g⊗w)=g f(w); gh f(w)=g f(hw) membuktikan relasi seimbang. Contoh kerja: dari f H-linear tetapkan F(g⊗w)=g f(w); memeriksa relasi seimbang; memperoleh G-linearity. 2) Formula F(a g⊗w)=aF(g⊗w) memberi G-equivariance.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F(gh⊗w)=gh f(w)=g f(hw). Restrict standard ke C2 menjadi eigenlines+1 dan −1. Reciprocity memberi multiplicity standard dalam Ind1 dan Indsign masing-masing1. Lengkapi dengan trivial/sign S3 untuk Ind1=1⊕W dan Indsign=sign⊕W. Penyelesaian: Tetapkan F(g⊗w)=g f(w); gh f(w)=g f(hw) membuktikan relasi seimbang. Pemeriksaan: Formula F(a g⊗w)=aF(g⊗w) memberi G-equivariance. Latihan: memperoleh G-linearity.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Membangun inverse reciprocity: F(gh⊗w)=gh f(w)=g f(hw). Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-17A; Pemakai: B31-17C, B31-17D, B31-17E; Orientasi: Pada B31-17C (Dua maps inverse), pembaca perlu menghitung pada 1⊗w dan g⊗w; bekal dari B31-17B ialah dari f H-linear tetapkan F(g⊗w)=g f(w). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-17B→B31-17C dipertahankan: target meminta menghitung pada 1⊗w dan g⊗w, dan bekal dari f H-linear tetapkan F(g⊗w)=g f(w) dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Dua maps inverse</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dua maps inverse: contoh Tidak sekadar equality dimensions memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung pada 1⊗w dan g⊗w; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung pada 1⊗w dan g⊗w dan memakai generators spanning pada unit Dua maps inverse.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung pada 1⊗w dan g⊗w; • memakai generators spanning; • memperoleh isomorphism ruang Hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dua maps inverse: menghitung pada 1⊗w dan g⊗w. Notasi lokal: Maps F↦f dan f↦F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Starting f,evaluation F(1⊗w)=f(w). Contoh kerja: Tidak sekadar equality dimensions. 2) Starting F,G-linearity memberi gF(1⊗w)=F(g⊗w); generators span sehingga recovered F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak sekadar equality dimensions. Penyelesaian: Starting f,evaluation F(1⊗w)=f(w). Pemeriksaan: Starting F,G-linearity memberi gF(1⊗w)=F(g⊗w); generators span sehingga recovered F. Latihan: memperoleh isomorphism ruang Hom.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dua maps inverse": kesimpulan dibatasi pada fokus menghitung pada 1⊗w dan g⊗w;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-17A, B31-17B; Pemakai: B31-17D, B31-17E; Orientasi: Pada B31-17D (Character reciprocity), pembaca perlu menerapkan Hom hasil kali dalam formula; bekal dari B31-17C ialah menghitung pada 1⊗w dan g⊗w. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-17C→B31-17D dipertahankan: target meminta menerapkan Hom hasil kali dalam formula, dan bekal menghitung pada 1⊗w dan g⊗w dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Character reciprocity</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Character reciprocity: contoh Representasi kompleks biasa saja memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menerapkan Hom hasil kali dalam formula; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan Hom hasil kali dalam formula dan memperoleh〈χIndW, χV〉G=〈χW, χResV〉H pada unit Character reciprocity.</p>

  <h4>Poin bahasan</h4>
  <p>• menerapkan Hom hasil kali dalam formula; • memperoleh〈χIndW, χV〉G=〈χW, χResV〉H; • menulis bobot masing-masing</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Character reciprocity: menerapkan Hom hasil kali dalam formula. Notasi lokal: 〈χIndW, χV〉G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hom trace formula mengubah left member ke dim HomG(Ind W,V). Contoh kerja: Representasi kompleks biasa saja. 2) Reciprocity Hom menyamakannya dengan dim HomH(W,Res V),lalu ke hasil kali dalam H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Representasi kompleks biasa saja. Penyelesaian: Hom trace formula mengubah left member ke dim HomG(Ind W,V). Pemeriksaan: Reciprocity Hom menyamakannya dengan dim HomH(W,Res V),lalu ke hasil kali dalam H. Latihan: menulis bobot masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Character reciprocity": kesimpulan dibatasi pada fokus menerapkan Hom hasil kali dalam formula;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-17A, B31-17B, B31-17C; Pemakai: B31-17E; Orientasi: Pada B31-17E (Contoh Ind C2 ke S3), pembaca perlu Res standard ke transposition subgroup memiliki eigenvalues1, −1; bekal dari B31-17D ialah menerapkan Hom hasil kali dalam formula. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-17D→B31-17E dipertahankan: target meminta Res standard ke transposition subgroup memiliki eigenvalues1, −1, dan bekal menerapkan Hom hasil kali dalam formula dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Contoh Ind C2 ke S3</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Contoh Ind C2 ke S3: Ind sign=sign⊕standard,masing-masing dimension3. Gunakan ilustrasi tersebut untuk Res standard ke transposition subgroup memiliki eigenvalues1, −1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dekomposisi induksi tanda C2 ke S3 menggunakan Frobenius reciprocity.</p>

  <h4>Poin bahasan</h4>
  <p>• Res standard ke transposition subgroup memiliki eigenvalues1, −1; • multiplicities lewat reciprocity; • Ind trivial=1⊕standard</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Contoh Ind C2 ke S3: Res standard ke transposition subgroup memiliki eigenvalues1, −1. Notasi lokal: H=〈(12)〉≤S3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Restrict standard memakai S eigenvalues1,−1,sehingga Res W=1⊕εH. Contoh kerja: Res standard ke transposition subgroup memiliki eigenvalues1,−1; multiplicities lewat reciprocity; Ind trivial=1⊕standard. 2) Reciprocity memberi Ind1=1⊕W,IndεH=ε⊕W,dengan dimensions3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk H=〈(12)〉≤S3, restriksi standar ke H memuat eigenline tanda dan trivial sekali, sehingga Ind_H sign=sign⊕standar berdimensi 3. Latihan: Pakai reciprocity untuk menghitung multiplicity trivial S3 dalam Ind_H sign, lalu cocokkan jumlah dimensinya.</p>

  <h4>Batas Cakupan</h4>
  <p>H subgroup transposisi berorde 2 dan seluruh karakter ordinary kompleks; index S3:H=3. Batas khusus Contoh Ind C2 ke S3: Ind sign=sign⊕standard,masing-masing dimension3. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-17A, B31-17B, B31-17C, B31-17D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-17E tentang Res standard ke transposition subgroup memiliki eigenvalues1, −1, subbab berikut B31-18A (Restriction standard ke C2) mengerjakan memakai S eigenvalues±1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-17E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 18: Restriksi dan branching S3</h2></summary>
  <p><strong>Catatan:</strong> Pembatasan dapat memecah irrep meskipun tidak mengubah vector space. Definisi Bab: H=C2 atau C3 di S3; Res mempertahankan matrices hanya pada H. Batas Bab: Branching hanya contoh elementer, bukan symmetric-group theory umum.</p>

  <details>
  <summary><h3>A. Restriction standard ke C2</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Restriction standard ke C2: contoh Eigenline S untuk+1 adalah span(u+2v) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai S eigenvalues±1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai S eigenvalues±1 dan memberi dua eigenlines pada unit Restriction standard ke C2.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai S eigenvalues±1; • memberi dua eigenlines; • memperoleh 1⊕sign</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya. Pertanyaan yang dijawab pada unit Restriction standard ke C2: memakai S eigenvalues±1. Notasi lokal: S=[[-1, 1], [0, 1]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Solve(S−I)(a,b)=0 untuk b=2a,sehingga eigenline+1 span(u+2v). Contoh kerja: Eigenline S untuk+1 adalah span(u+2v). 2) Solve(S+I)(a,b)=0 memberi b=0,eigenline−1 span u.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Eigenline S untuk+1 adalah span(u+2v). Standard restricted C3 mempunyai eigenvaluesζ, ζ² dari R minimal polynomial X²+X+1. Sum dimensions1+1=2. Restricted sign S3 ke A3 trivial, memperlihatkan restriction dapat menambah kernel relatif subgroup. Penyelesaian: Solve(S−I)(a,b)=0 untuk b=2a,sehingga eigenline+1 span(u+2v). Pemeriksaan: Solve(S+I)(a,b)=0 memberi b=0,eigenline−1 span u. Latihan: memperoleh 1⊕sign.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-18B, B31-18C, B31-18D, B31-18E; Orientasi: Pada B31-18B (Restriction standard ke C3), pembaca perlu memakai R minimal X²+X+1; bekal dari B31-18A ialah memakai S eigenvalues±1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-18A→B31-18B dipertahankan: target meminta memakai R minimal X²+X+1, dan bekal memakai S eigenvalues±1 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Restriction standard ke C3</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Restriction standard ke C3: contoh Atas R eigenlines complex tidak tersedia memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai R minimal X²+X+1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai R minimal X²+X+1 dan dua eigenvaluesζ, ζ² pada unit Restriction standard ke C3.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai R minimal X²+X+1; • dua eigenvaluesζ, ζ²; • memperolehχ1⊕χ2</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Restriction standard ke C3: memakai R minimal X²+X+1. Notasi lokal: R²+R+I=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atas C roots X²+X+1 adalahζ,ζ² distinct. Contoh kerja: Atas R eigenlines complex tidak tersedia. 2) Decompose W menjadi dua eigenlines,memberi Res_C3 W=χ1⊕χ2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Atas R eigenlines complex tidak tersedia. Sum dimensions1+1=2. Penyelesaian: Atas C roots X²+X+1 adalahζ,ζ² distinct. Pemeriksaan: Decompose W menjadi dua eigenlines,memberi Res_C3 W=χ1⊕χ2. Latihan: memperolehχ1⊕χ2. Fokus khas subbab: bekerja eksplisit dengan polinom minimal X²+X+1 atas bilangan kompleks, menemukan dua nilai eigen berbeda ζ dan ζ², lalu menguraikan modul restriksi menjadi jumlah langsung dua garis eigen satu dimensi yang saling bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Restriction standard ke C3": kesimpulan dibatasi pada fokus memakai R minimal X²+X+1;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-18A; Pemakai: B31-18E; Orientasi: Pada B31-18E (Menguji branching dimensions), pembaca perlu jumlah dimension summands sama original; bekal dari B31-18B ialah memakai R minimal X²+X+1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-18B→B31-18E dipertahankan: target meminta jumlah dimension summands sama original, dan bekal memakai R minimal X²+X+1 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Restriction bukan faithful criterion otomatis</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Restriction bukan faithful criterion otomatis: contoh Faithfulness dihitung sebagai irisan kernel dengan H memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil sign S3 terbatas A3; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil sign S3 terbatas A3 dan menjadi trivial pada unit Restriction bukan faithful criterion otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil sign S3 terbatas A3; • menjadi trivial; • kernel bertambah relatif subgroup</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Restriction bukan faithful criterion otomatis: mengambil sign S3 terbatas A3. Notasi lokal: ker(Res_Hρ)=H∩kerρ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definition restriction membuat ρh=I iff h∈kerρ. Contoh kerja: Faithfulness dihitung sebagai irisan kernel dengan H. 2) Pada sign S3,H=A3 seluruh subgroup di kernel,sehingga restriction trivial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Faithfulness dihitung sebagai irisan kernel dengan H. Penyelesaian: Definition restriction membuat ρh=I iff h∈kerρ. Pemeriksaan: Pada sign S3,H=A3 seluruh subgroup di kernel,sehingga restriction trivial. Latihan: kernel bertambah relatif subgroup. Latihan terhitung: pada representasi tanda S₃, kernel tepat A₃ sehingga restriksi ke A₃ adalah representasi trivial satu dimensi (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Restriction bukan faithful criterion otomatis": kesimpulan dibatasi pada fokus mengambil sign S3 terbatas A3;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-18A; Pemakai: B31-18E; Orientasi: Pada B31-18E (Menguji branching dimensions), pembaca perlu jumlah dimension summands sama original; bekal dari B31-18C ialah mengambil sign S3 terbatas A3. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-18C→B31-18E dipertahankan: target meminta jumlah dimension summands sama original, dan bekal mengambil sign S3 terbatas A3 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Permutation induction comparison</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Permutation induction comparison: contoh W sum-zero dan trivial line membagi induction memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengenali S3/C2 tiga points; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali S3/C2 tiga points dan map coset ke moved point stabilizer pada unit Permutation induction comparison.</p>

  <h4>Poin bahasan</h4>
  <p>• mengenali S3/C2 tiga points; • map coset ke moved point stabilizer; • memperoleh permutation3</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Permutation induction comparison: mengenali S3/C2 tiga points. Notasi lokal: S3/H tiga cosets, H point stabilizer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Map gH↦g(point0) well-defined dan bijective equivariant. Contoh kerja: W sum-zero dan trivial line membagi induction. 2) Linear extension mengidentifikasi Ind_H1 dengan permutation module C³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: W sum-zero dan trivial line membagi induction. Penyelesaian: Map gH↦g(point0) well-defined dan bijective equivariant. Pemeriksaan: Linear extension mengidentifikasi Ind_H1 dengan permutation module C³. Latihan: memperoleh permutation3. Latihan terhitung: induksi dari subgrup C₂ penstabil titik ke S₃ berdimensi indeks [S₃:C₂]=3 (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Permutation induction comparison": kesimpulan dibatasi pada fokus mengenali S3/C2 tiga points;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-18A; Pemakai: B31-18E; Orientasi: Pada B31-18E (Menguji branching dimensions), pembaca perlu jumlah dimension summands sama original; bekal dari B31-18D ialah mengenali S3/C2 tiga points. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-18D→B31-18E dipertahankan: target meminta jumlah dimension summands sama original, dan bekal mengenali S3/C2 tiga points dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Menguji branching dimensions</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Menguji branching dimensions: Standard dim2 tetap2 pada semua restriction. Gunakan ilustrasi tersebut untuk jumlah dimension summands sama original; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung mj melalui inner products H dan memeriksa alasannya pada “Menguji branching dimensions”.</p>

  <h4>Poin bahasan</h4>
  <p>• jumlah dimension summands sama original; • multiplicity dari inner products; • menolak character noninteger multiplicities</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Menguji branching dimensions: jumlah dimension summands sama original. Notasi lokal: Res V≅⊕j mjWj.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung mj melalui inner products H. Contoh kerja: jumlah dimension summands sama original; multiplicity dari inner products; menolak character noninteger multiplicities. 2) Evaluasi identity character:dim V=Σmj dim Wj; noninteger/negative multiplicity membatalkan calon branching actual representation.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Standard dim2 tetap2 pada semua restriction. Sum dimensions1+1=2. Penyelesaian: Hitung mj melalui inner products H. Pemeriksaan: Evaluasi identity character:dim V=Σmj dim Wj; noninteger/negative multiplicity membatalkan calon branching actual representation. Latihan: menolak character noninteger multiplicities.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Menguji branching dimensions: Standard dim2 tetap2 pada semua restriction. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-18A, B31-18B, B31-18C, B31-18D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-18E tentang jumlah dimension summands sama original, subbab berikut B31-19A (Centrality coefficient character) mengerjakan mengonjugasi sum defining e_i; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-18E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 19: Projector isotypic dan central idempotents</h2></summary>
  <p><strong>Catatan:</strong> Projector dihitung dari averaging dan orthogonality, bukan perintah software. Definisi Bab: e_i=(di/∣G∣)Σg χi(g⁻¹)g∈C[G]; Pi=ρ(e_i). Batas Bab: Pi memproyeksikan isotypic component, bukan satu copy arbitrary.</p>

  <details>
  <summary><h3>A. Centrality coefficient character</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Centrality coefficient character: contoh Schur memberi aksi scalar pada irrep Vj memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengonjugasi sum defining e_i; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengonjugasi sum defining e_i dan fungsi kelas membuat coefficients tetap pada unit Centrality coefficient character.</p>

  <h4>Poin bahasan</h4>
  <p>• mengonjugasi sum defining e_i; • fungsi kelas membuat coefficients tetap; • memperoleh unsur center</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik yang sesuai. Pertanyaan yang dijawab pada unit Centrality coefficient character: mengonjugasi sum defining e_i. Notasi lokal: ei=(di/∣G∣)Σgχi(g⁻¹)g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Conjugate h ei h⁻¹ dan reindex g↦hgh⁻¹. Contoh kerja: Schur memberi aksi scalar pada irrep Vj. 2) Class-function coefficients tidak berubah,sehingga ei central dan acts scalar pada irrep.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Schur memberi aksi scalar pada irrep Vj. Penyelesaian: Conjugate h ei h⁻¹ dan reindex g↦hgh⁻¹. Pemeriksaan: Class-function coefficients tidak berubah,sehingga ei central dan acts scalar pada irrep. Latihan: memperoleh unsur center.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-19B, B31-19C, B31-19D, B31-19E; Orientasi: Pada B31-19B (Scalar central idempotent), pembaca perlu menghitung trace aksi e_i pada Vj; bekal dari B31-19A ialah mengonjugasi sum defining e_i. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-19A→B31-19B dipertahankan: target meminta menghitung trace aksi e_i pada Vj, dan bekal mengonjugasi sum defining e_i dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Scalar central idempotent</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Scalar central idempotent: contoh Ini membuktikan idempotent dan orthogonal pada regular setia module memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung trace aksi e_i pada Vj; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung trace aksi e_i pada Vj dan orthogonality memberi diδij pada unit Scalar central idempotent.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung trace aksi e_i pada Vj; • orthogonality memberi diδij; • membagi dj; • scalar aksiδij</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Scalar central idempotent: menghitung trace aksi e_i pada Vj. Notasi lokal: ei acting pada Vj.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Trace aksi equals di〈χi,χj〉=diδij. Contoh kerja: Ini membuktikan idempotent dan orthogonal pada regular setia module. 2) Schur scalar times dj equals trace; jika i=j,scalar1,selainnya0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ini membuktikan idempotent dan orthogonal pada regular setia module. Penyelesaian: Trace aksi equals di〈χi,χj〉=diδij. Pemeriksaan: Schur scalar times dj equals trace; jika i=j,scalar1,selainnya0. Latihan: membagi dj.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Scalar central idempotent": kesimpulan dibatasi pada fokus menghitung trace aksi e_i pada Vj;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-19A; Pemakai: B31-19C, B31-19D, B31-19E; Orientasi: Pada B31-19C (Resolusi identitas projector), pembaca perlu semua irreps exhausted; bekal dari B31-19B ialah menghitung trace aksi e_i pada Vj. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-19B→B31-19C dipertahankan: target meminta semua irreps exhausted, dan bekal menghitung trace aksi e_i pada Vj dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Resolusi identitas projector</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Resolusi identitas projector: PiPj=δijPi dan image type i. Gunakan ilustrasi tersebut untuk semua irreps exhausted; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat semua irreps exhausted dan Σi ei acts identity pada regular pada unit Resolusi identitas projector.</p>

  <h4>Poin bahasan</h4>
  <p>• semua irreps exhausted; • Σi ei acts identity pada regular; • memperoleh Σei=1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Resolusi identitas projector: semua irreps exhausted. Notasi lokal: Regular module setia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap ei ej dan Σei acts menurut scalarsδij dan 1 pada semua regular blocks. Contoh kerja: semua irreps exhausted; Σi ei acts identity pada regular; memperolehΣei=1. 2) Faithfulness left multiplication memberi ei ej=δij ei,Σei=1 dalam algebra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PiPj=δijPi dan image type i. Trivial central idempotent e1=(1/6)Σg g memberi all-ones/3 pada permutation C³. Rank1 adalah multiplicity trivial karena degree1. Standard projector I−e1 rank2, tetapi multiplicity standard1 karena degree2. Penyelesaian: Setiap ei ej dan Σei acts menurut scalarsδij dan 1 pada semua regular blocks. Pemeriksaan: Faithfulness left multiplication memberi ei ej=δij ei,Σei=1 dalam algebra. Latihan: memperoleh Σei=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Resolusi identitas projector: PiPj=δijPi dan image type i. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-19A, B31-19B; Pemakai: B31-19D, B31-19E; Orientasi: Pada B31-19D (Projection fixed vectors sebagai kasus), pembaca perlu memilih trivial irrep degree1; bekal dari B31-19C ialah semua irreps exhausted. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-19C→B31-19D dipertahankan: target meminta memilih trivial irrep degree1, dan bekal semua irreps exhausted dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Projection fixed vectors sebagai kasus</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Projection fixed vectors sebagai kasus: contoh Pada permutation S3,P=(1/3)all-ones matrix memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih trivial irrep degree1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan ρ untuk memperoleh average E dan memeriksa alasannya pada “Projection vektor tetap sebagai kasus”.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih trivial irrep degree1; • e_triv average; • imageV^G</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Projection fixed vectors sebagai kasus: memilih trivial irrep degree1. Notasi lokal: e_triv=Σg g/∣G∣.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Applyρ untuk memperoleh average E. Contoh kerja: Pada permutation S3,P=(1/3)all-ones matrix. 2) Image fixed V^G; pada permutation3 S3,Ev=(Σvi/3)(1,1,1),matrix all-ones/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada permutation S3, P=(1/3)all-ones matrix. Trivial central idempotent e1=(1/6)Σg g memberi all-ones/3 pada permutation C³. Rank1 adalah multiplicity trivial karena degree1. Standard projector I−e1 rank2, tetapi multiplicity standard1 karena degree2. Penyelesaian: Applyρ untuk memperoleh average E. Pemeriksaan: Image fixed V^G; pada permutation3 S3,Ev=(Σvi/3)(1,1,1),matrix all-ones/3. Latihan: imageV^G.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Projection fixed vectors sebagai kasus": kesimpulan dibatasi pada fokus memilih trivial irrep degree1;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-19A, B31-19B, B31-19C; Pemakai: B31-19E; Orientasi: Pada B31-19E (Multiplicity versus rank projector), pembaca perlu rank Pi=mi di; bekal dari B31-19D ialah memilih trivial irrep degree1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-19D→B31-19E dipertahankan: target meminta rank Pi=mi di, dan bekal memilih trivial irrep degree1 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Multiplicity versus rank projector</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Multiplicity versus rank projector: Standard isotypic di regular S3 rank4,multiplicity2. Gunakan ilustrasi tersebut untuk rank Pi=mi di; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat rank Pi=mi di dan trace Pi sama rank pada unit Multiplicity versus rank projector.</p>

  <h4>Poin bahasan</h4>
  <p>• rank Pi=mi di; • trace Pi sama rank; • membagi di untuk multiplicity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Multiplicity versus rank projector: rank Pi=mi di. Notasi lokal: Pi=ρ(ei), V[i]≅Vi^mi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pi identity pada type i dan nol pada types lain. Contoh kerja: rank Pi=mi di; trace Pi sama rank; membagi di untuk multiplicity. 2) Rank Pi=dim V[i]=mi di; divide di untuk multiplicity,bukan menyamakannya dengan rank.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rank Pi=mi di; trace Pi sama rank; membagi di untuk multiplicity. Penyelesaian: Pi identity pada type i dan nol pada types lain. Pemeriksaan: Rank Pi=dim V[i]=mi di; divide di untuk multiplicity,bukan menyamakannya dengan rank. Latihan: membagi di untuk multiplicity.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Multiplicity versus rank projector: Standard isotypic di regular S3 rank4,multiplicity2. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-07D, B31-19A, B31-19B, B31-19C, B31-19D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B31-19E tentang rank Pi=mi di, subbab berikut B31-20A (Dossier presentation dan character) mengerjakan membangun R, S standard S3; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-19E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 20: Dossier representasi finite</h2></summary>
  <p><strong>Catatan:</strong> Sertifikat matrix, karakter dan theorem dipisahkan dari source software. Definisi Bab: Seluruh dossier ordinary complex, kelas dan sizes tertulis; exceptions modular diberi field. Batas Bab: Tidak membangun Lie characters, modular character theory atau algoritme GAP.</p>

  <details>
  <summary><h3>A. Dossier presentation dan character</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier presentation dan character: contoh Tiga calculations bukan proof orthogonality umum; theorem dari Hom averaging memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membangun R, S standard S3; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung R, S standard lalu tiga relations dan memeriksa alasannya pada “Dossier presentation dan character”.</p>

  <h4>Poin bahasan</h4>
  <p>• membangun R, S standard S3; • memeriksa relasi; • menghitung tiga trace dan Gram</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta menandai secara terpisah pengecualian modular. Pertanyaan yang dijawab pada unit Dossier presentation dan character: membangun R, S standard S3. Notasi lokal: Presentation r³=s²=1, srs=r⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung R,S standard lalu tiga relations. Contoh kerja: Tiga calculations bukan proof orthogonality umum; theorem dari Hom averaging. 2) Trace pada I,S,R memberi(2,0,−1); weighted Gram menguji tabel contoh,tanpa menggantikan proof general.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga calculations bukan proof orthogonality umum; theorem dari Hom averaging. Penyelesaian: Hitung R,S standard lalu tiga relations. Pemeriksaan: Trace pada I,S,R memberi(2,0,−1); weighted Gram menguji tabel contoh,tanpa menggantikan proof general. Latihan: menghitung tiga trace dan Gram.</p>

  <h4>Batas Cakupan</h4>
  <p>G berhingga; representasi berdimensi hingga atas C; dual grup memakai invers, bukan minus aksi Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B31-20B, B31-20C, B31-20D, B31-20E; Orientasi: Pada B31-20B (Dossier dekomposisi permutation), pembaca perlu memisahkan fixed line dan sum-zero plane; bekal dari B31-20A ialah membangun R, S standard S3. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-20A→B31-20B dipertahankan: target meminta memisahkan fixed line dan sum-zero plane, dan bekal membangun R, S standard S3 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>B. Dossier dekomposisi permutation</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier dekomposisi permutation: contoh Pbar pada plane complement dapat dihitung explicit memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memisahkan fixed line dan sum-zero plane; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi Pdiag²=Pdiag dan commute dengan permutation matrices dan memeriksa alasannya pada “Dossier dekomposisi permutation”.</p>

  <h4>Poin bahasan</h4>
  <p>• memisahkan fixed line dan sum-zero plane; • menulis intertwiners inclusion/projection; • memperoleh character sum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier dekomposisi permutation: memisahkan fixed line dan sum-zero plane. Notasi lokal: Pdiag(v)=(Σvi/3)(1, 1, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verify Pdiag²=Pdiag dan commute dengan permutation matrices. Contoh kerja: Pbar pada plane complement dapat dihitung explicit. 2) Image diagonal trivial dan kernel sum-zero standard,memberi C³≅1⊕W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pbar pada plane complement dapat dihitung explicit. Penyelesaian: Verify Pdiag²=Pdiag dan commute dengan permutation matrices. Pemeriksaan: Image diagonal trivial dan kernel sum-zero standard,memberi C³≅1⊕W. Latihan: memperoleh character sum.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier dekomposisi permutation": kesimpulan dibatasi pada fokus memisahkan fixed line dan sum-zero plane;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-20A; Pemakai: B31-20C, B31-20E; Orientasi: Pada B31-20C (Dossier regular dan completeness), pembaca perlu menyusun dimensions1, 1, 2; bekal dari B31-20B ialah memisahkan fixed line dan sum-zero plane. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-20B→B31-20C dipertahankan: target meminta menyusun dimensions1, 1, 2, dan bekal memisahkan fixed line dan sum-zero plane dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>C. Dossier regular dan completeness</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier regular dan completeness: contoh Jangan menganggap software urutan baris sebagai labels memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyusun dimensions1, 1, 2; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun dimensions1, 1, 2 dan menghitung multiplicities regular pada unit Dossier regular dan completeness.</p>

  <h4>Poin bahasan</h4>
  <p>• menyusun dimensions1, 1, 2; • menghitung multiplicities regular; • membuktikan table exhaustive memakai class count</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier regular dan completeness: menyusun dimensions1, 1, 2. Notasi lokal: Regular S3, classes sizes1, 3, 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inner products reg row(6,0,0) memberi multiplicities1,1,2. Contoh kerja: Jangan menganggap software urutan baris sebagai labels. 2) Dimension sum6 dan class-count theorem membuktikan tiga irrep exhaustive.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jangan menganggap software urutan baris sebagai labels. Penyelesaian: Inner products reg row(6,0,0) memberi multiplicities1,1,2. Pemeriksaan: Dimension sum6 dan class-count theorem membuktikan tiga irrep exhaustive. Latihan: membuktikan table exhaustive memakai class count.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier regular dan completeness": kesimpulan dibatasi pada fokus menyusun dimensions1, 1, 2;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-20A, B31-20B; Pemakai: B31-20E; Orientasi: Pada B31-20E (Peta pemilik representasi), pembaca perlu merujuk konjugasi grup Buku13–15 dan tensor29; bekal dari B31-20C ialah menyusun dimensions1, 1, 2. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-20C→B31-20E dipertahankan: target meminta merujuk konjugasi grup Buku13–15 dan tensor29, dan bekal menyusun dimensions1, 1, 2 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>D. Dossier hipotesis Maschke</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier hipotesis Maschke: contoh Char k membagi orde grup adalah sumber kegagalan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengulang J C2 atas F2; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenumerasi vectors fixed J menghasilkan 0, e1 dan memeriksa alasannya pada “Dossier hipotesis Maschke”.</p>

  <h4>Poin bahasan</h4>
  <p>• mengulang J C2 atas F2; • mencari semua eigenvectors; • membuktikan no invariant complement</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier hipotesis Maschke: mengulang J C2 atas F2. Notasi lokal: J di F2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Enumerasi vectors fixed J menghasilkan 0,e1. Contoh kerja: Char k membagi orde grup adalah sumber kegagalan. 2) Complement invariant ke line e1 membutuhkan nonzero fixed vector lain,tidak ada; hipotesis nonmodular gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Char k membagi orde grup adalah sumber kegagalan. Penyelesaian: Enumerasi vectors fixed J menghasilkan 0,e1. Pemeriksaan: Complement invariant ke line e1 membutuhkan nonzero fixed vector lain,tidak ada; hipotesis nonmodular gagal. Latihan: membuktikan no invariant complement.</p>

  <h4>Batas Cakupan</h4>
  <p>k=F2, G=C2; tidak mengklaim tabel ordinary sebagai modular decomposition.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-20A; Pemakai: B31-20E; Orientasi: Pada B31-20E (Peta pemilik representasi), pembaca perlu merujuk konjugasi grup Buku13–15 dan tensor29; bekal dari B31-20D ialah mengulang J C2 atas F2. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B31-20D→B31-20E dipertahankan: target meminta merujuk konjugasi grup Buku13–15 dan tensor29, dan bekal mengulang J C2 atas F2 dipakai dalam alasan review: Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
  <details>
  <summary><h3>E. Peta pemilik representasi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Peta pemilik representasi: contoh Tidak mengulang construction grup hasil bagi atau teori aljabar Lie memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk merujuk konjugasi grup Buku13–15 dan tensor29; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan persamaan aksi grup dan Lie, serta menjelaskan mengapa fungsi kelas dan averaging grup berhingga G mengendalikan dekomposisi di buku ini.</p>

  <h4>Poin bahasan</h4>
  <p>• merujuk konjugasi grup Buku13–15 dan tensor29; • membedakan Lie30 dan module23; • membatasi induction ke dasar</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Peta pemilik representasi: merujuk konjugasi grup Buku13–15 dan tensor29. Notasi lokal: Domain grup, Liemodule dan tensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan equations ρ(gh)=ρgρh dari ρ[x,y]=[ρx,ρy]. Contoh kerja: Tidak mengulang construction grup hasil bagi atau teori aljabar Lie. 2) Jelaskan bahwa fungsi kelas dan rata-rata pada grup berhingga G menjadi alat decomposition di sini,sedangkan Braket Lie tetap Buku30.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak mengulang construction grup hasil bagi atau teori aljabar Lie. Penyelesaian: Pisahkan equations ρ(gh)=ρgρh dari ρ[x,y]=[ρx,ρy]. Pemeriksaan: Jelaskan bahwa fungsi kelas dan rata-rata pada grup berhingga G menjadi alat decomposition di sini,sedangkan Braket Lie tetap Buku30. Latihan: membatasi induction ke dasar.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Peta pemilik representasi": kesimpulan dibatasi pada fokus merujuk konjugasi grup Buku13–15 dan tensor29;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B31-20A, B31-20B, B31-20C, B31-20D; Pemakai: —; Orientasi: Penutup Buku 31: unit B31-20E mengakhiri Dossier representasi finite dengan merujuk konjugasi grup Buku13–15 dan tensor29; catat batas yang digunakan dan jangan memperluasnya ke rumpun lain; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B31-20E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: Jean-Pierre Serre, Linear Representations of Finite Groups (1977), Bab 2 (Character Theory).</p>

</details>
</details>
