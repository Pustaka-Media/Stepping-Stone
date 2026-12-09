<h1>Ideal, Kernel, dan Gelanggang Hasil Bagi: Teorema Isomorfisme</h1>
<h2>Daftar Bab Buku 18</h2>
<details>
<summary><h2>Bab 1: Homomorfisme dua operasi dan konvensi satuan</h2></summary>
  <p><strong>Catatan:</strong> Homomorfisme umum melestarikan tambah serta kali; pelestarian satuan adalah syarat tambahan yang selalu disebut.</p>
  <details>
  <summary><h3>A. Dua persamaan pelestarian</h3></summary>
  <p><strong>Catatan:</strong> Satu operasi yang terjaga belum cukup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji suatu peta terhadap tambah dan kali secara terpisah sebelum menyebutnya homomorfisme ring.</p>
  <h4>Poin bahasan</h4>
  <p>• Domain dan target; • Jumlah; • Produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ:R→S homomorfisme umum iff φ(a+b)=φ(a)+φ(b) dan φ(ab)=φ(a)φ(b) untuk semua a,b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan domain/codomain dan verifikasi dua equality universal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peta Z→Z6,k↦[k] melestarikan keduanya; latihan periksa k↦2k pada Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Ring boleh tanpa1; tidak menambahkan φ(1)=1 ke definisi umum.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: aksioma B17-01; dipakai B18-01B dan B18-02A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>B. Nol dan negatif ditentukan tambah</h3></summary>
  <p><strong>Catatan:</strong> Kernel mencari preimage nol, bukan satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan φ(0)=0 dan φ(−a)=−φ(a) tanpa menjadikannya syarat baru.</p>
  <h4>Poin bahasan</h4>
  <p>• Pembatalan aditif; • Invers tambah; • Selisih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua a∈R, homomorfisme umum memenuhi φ(0_R)=0_S dan φ(−a)=−φ(a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>φ(0)=φ(0)+φ(0); batalkan. Petakan a+(−a)=0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan proyeksi Z→Z7 untuk φ(−3) dan φ(0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan invers kali atau identitas target.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai B18-01A dan B17-02A; diperlukan kernel B18-02A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>C. Satuan citra tidak selalu satuan target</h3></summary>
  <p><strong>Catatan:</strong> Identitas image berbeda dari identitas codomain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan φ(1_R) bertindak sebagai identitas pada image dan membedakannya dari1_S.</p>
  <h4>Poin bahasan</h4>
  <p>• Citra satuan; • Identitas relatif; • Peta nonunital.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika R ber-1, φ(1_R)φ(r)=φ(r)=φ(r)φ(1_R) bagi semua r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan1r=r1=r; baru uji apakah identitas itu meluas ke seluruh S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>φ:Q→M2(Q),q↦qE11 homomorfisme umum dengan φ(1)=E11≠I2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyebut map ini unital; image subring bisa punya1 berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-04D dan B18-01A; dipakai B18-03C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>D. Homomorfisme unital</h3></summary>
  <p><strong>Catatan:</strong> Pelestarian satuan harus berstatus jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan pelestarian satuan dapat diasumsikan dan mengapa surjektif memaksanya bila kedua ring ber-1.</p>
  <h4>Poin bahasan</h4>
  <p>• Syarat tambahan; • Surjektivitas; • Keunikan satuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ unital iff φ(1_R)=1_S; homomorfisme umum surjektif antar ring ber-1 otomatis unital.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap s=φ(r), buktikan φ(1_R)s=s=sφ(1_R), lalu gunakan keunikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan proyeksi Z→Z6 yang unital dengan map sudut Q→M2(Q).</p>
  <h4>Batas Cakupan</h4>
  <p>Ring nol ber-1 boleh1=0; field nonnol ditangani terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-01C dan B17-04B; dipakai canonical quotient B18-10A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>E. Peta aditif yang gagal kali</h3></summary>
  <p><strong>Catatan:</strong> Aditif dan unital saja belum menjaga produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak dua kandidat peta ring melalui saksi pelestarian produk yang gagal.</p>
  <h4>Poin bahasan</h4>
  <p>• Map scalar; • Map transpose; • Urutan anti-homomorfisme.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ(k)=2k di Z aditif tetapi φ(1·1)≠φ(1)φ(1); transpose(AB)=BᵀAᵀ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung satu pasangan pembeda pada setiap map.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk transpose M2(Q), gunakan E12,E21 dan bandingkan E11 dengan E22.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas opposite ring; cukup diagnosis homomorfisme biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab homomorfisme sebagai uji mandiri dua pelestarian, memakai B18-01A dan B17-10B. Tidak menjadi lemma pembuktian first iso. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Kernel sebagai ideal dua sisi</h2></summary>
  <p><strong>Catatan:</strong> Kernel diperoleh dari nol target, lalu sifat ideal dibuktikan dari kedua operasi.</p>
  <details>
  <summary><h3>A. Definisi dan ambient kernel</h3></summary>
  <p><strong>Catatan:</strong> Tipe kernel harus tetap di domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerφ sebagai subset domain dan membedakannya dari image.</p>
  <h4>Poin bahasan</h4>
  <p>• Preimage nol; • Tipe unsur; • Kernel nonempty.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>kerφ={r∈R:φ(r)=0_S}; subset R, bukan S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan domain tiap variabel sebelum menyelesaikan persamaan φ(r)=0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z→Z8,k↦[k], ker=8Z; image berupa kelas residu.</p>
  <h4>Batas Cakupan</h4>
  <p>Homomorfisme umum; tidak mencari preimage1_S.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-01B; dipakai B18-02B, B18-02C, B18-02D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Kernel subgroup aditif</h3></summary>
  <p><strong>Catatan:</strong> Grup tambah memberi separuh sifat ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kerφ tertutup selisih dan memuat nol melalui sifat peta tambah.</p>
  <h4>Poin bahasan</h4>
  <p>• Nol; • Selisih; • Criterion subgroup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a,b∈kerφ maka φ(a−b)=0; jadi kerφ≤(R,+).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan φ0=0 dan pelestarian negatif; pakai uji subgroup Buku12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk peta evaluasi Z[x]→Z,f↦f(0), uji x dan2x dalam kernel.</p>
  <h4>Batas Cakupan</h4>
  <p>Absorpsi kali dibuktikan unit berikut, tidak disimpulkan dari subgroup saja.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-01B dan subgroup Buku12; menyiapkan B18-02C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Absorpsi kiri dan kanan kernel</h3></summary>
  <p><strong>Catatan:</strong> Kernel selalu memiliki dua absorpsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ra,ar masuk kernel untuk r arbitrary dan a dalam kernel.</p>
  <h4>Poin bahasan</h4>
  <p>• Perkalian kiri; • Perkalian kanan; • Nol menyerap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a∈kerφ,r∈R, φ(ra)=φ(r)0=0 dan φ(ar)=0φ(r)=0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua formula secara terpisah sebelum menamai ideal dua sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk map diagonal T2(Q)→Q×Q, tunjukkan matriks segitiga ketat diserap kedua sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Target ring boleh nonkomutatif; jangan memakai satu sisi untuk sisi lain.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-03A dan B18-02B; dipakai B18-04A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Kernel trivial dan injektif</h3></summary>
  <p><strong>Catatan:</strong> Injektivitas dikendalikan oleh satu fiber khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kerφ={0} iff φ injektif memakai selisih, bukan perbandingan ukuran.</p>
  <h4>Poin bahasan</h4>
  <p>• Arah perlu; • Selisih dua preimage; • Arah cukup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ injektif iff kerφ={0_R}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika φ(a)=φ(b), petakan a−b; jika kernel trivial maka a=b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan inklusi Z→Q dengan reduksi Z→Z8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak perlu ring finite atau φ unital.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-02A, B18-02B dan B17-02B; dipakai B18-11D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Fiber sebagai kelas aditif</h3></summary>
  <p><strong>Catatan:</strong> Fiber berbeda dari kernel hanya lewat translasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan φ(a)=φ(b) iff a−b∈kerφ dan menyatakan fiber nonempty sebagai coset.</p>
  <h4>Poin bahasan</h4>
  <p>• Equality image; • Selisih kernel; • Bentuk fiber; • Kasus fiber kosong di luar image.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ(r)=s, φ⁻¹({s})=r+kerφ; fiber kosong bila s di luar image.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dua inclusion dengan memetakan selisih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z→Z8, fiber kelas3 ialah3+8Z; bandingkan fiber(1,0) untuk map diagonal k↦(k,k) ke Z².</p>
  <h4>Batas Cakupan</h4>
  <p>Notasi inverse-image bukan invers peta; ring target image proper boleh terjadi.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-02B, B18-02D dan koset Buku12; dipakai quotient B18-08B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Image dan preimage substruktur</h2></summary>
  <p><strong>Catatan:</strong> Penjagaan struktur dibaca dari arah peta; image ideal tidak otomatis ideal di seluruh codomain.</p>
  <details>
  <summary><h3>A. Image sebagai subring</h3></summary>
  <p><strong>Catatan:</strong> Image adalah codomain efektif theorem pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan imφ tertutup selisih dan produk melalui pilihan preimage.</p>
  <h4>Poin bahasan</h4>
  <p>• Preimage dua anggota; • Closure selisih; • Closure produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>imφ={φ(r):r∈R}⊆S merupakan subring umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil u=φ(a),v=φ(b); u−v=φ(a−b),uv=φ(ab).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inklusi Z→Q mempunyai image Z yang proper di Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menganggap φ surjektif; satuan image mengikuti B18-01C.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-01A, B18-01B dan B17-15A; dipakai B18-11A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Preimage subring</h3></summary>
  <p><strong>Catatan:</strong> Preimage tidak memerlukan peta onto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan φ⁻¹(T) subring untuk T subring S dan menguji versi unital.</p>
  <h4>Poin bahasan</h4>
  <p>• Nol terangkat; • Selisih; • Produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ⁻¹(T)={r:φ(r)∈T}; jika T subring S, preimage subring R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan0_S∈T; petakan selisih/produk dua anggota preimage.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reduksi Z→Z12, T={0,4,8}; preimage4Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika membahas unital, φ dan T harus unital; klaim umum tidak memerlukannya.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-03A dan B17-15A; dipakai correspondence B18-14A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Image ring ber-1</h3></summary>
  <p><strong>Catatan:</strong> Idempoten citra satuan mempunyai fungsi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan identitas internal image walau peta tidak unital ke codomain.</p>
  <h4>Poin bahasan</h4>
  <p>• Identitas image; • Idempoten target; • Batas proper.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika R ber-1, φ(1_R)²=φ(1_R) dan menjadi satuan imφ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan B18-01C untuk semua anggota image, bukan semua codomain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Map q↦qE11 menghasilkan image QE11 dengan identitas E11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulangi proof subring sudut; fokus efek map terhadap identitas.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-01C dan B17-07C; dipakai B18-11B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Image ideal perlu onto</h3></summary>
  <p><strong>Catatan:</strong> Arah image mempunyai hipotesis tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan tandingan image ideal di codomain lalu membuktikan hasil ketika peta surjektif.</p>
  <h4>Poin bahasan</h4>
  <p>• Tandingan inklusi; • Mengangkat multiplier; • Dua absorpsi; • Ideal image relatif subring imφ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I ideal R dan φ onto S, φ(I) ideal S; tanpa onto hanya dijamin ideal imφ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk s∈S pilih r dengan φ(r)=s; sφ(i)=φ(ri) dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inklusi Z→Q membawa ideal2Z ke2Z yang bukan ideal Q sebab(1/2)·2=1∉2Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Ring umum; surjektivitas disebut tepat pada pemilihan preimage multiplier.</p>
  <h4>Keterkaitan</h4>
  <p>Gunakan B18-02C untuk pola dua absorpsi dan B18-01A untuk memetakan product. Surjektivitas menyediakan preimage multiplier codomain; hasil ini dipakai B18-14C ketika projection onto. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Preimage ideal tanpa onto</h3></summary>
  <p><strong>Catatan:</strong> Preimage ideal lebih stabil daripada image ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan preimage ideal selalu ideal dua sisi dengan multiplier dari domain.</p>
  <h4>Poin bahasan</h4>
  <p>• Subgroup preimage; • Absorpsi kiri; • Absorpsi kanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika J ideal S, φ⁻¹(J) ideal R untuk semua homomorfisme umum φ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan ra,ar dan gunakan φ(r)∈S; tidak mencari preimage elemen arbitrary S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi Z[x]→Z,f↦f(0), preimage2Z ialah polynomial berkonstanta genap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mensyaratkan onto atau unital untuk hasil ini.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-03B dan B18-02C; dipakai correspondence B18-14A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Ideal dan penyerapan multiplier ambient</h2></summary>
  <p><strong>Catatan:</strong> Ideal ditentukan oleh grup tambah serta absorpsi semua elemen ring, bukan hanya closure internal subring.</p>
  <details>
  <summary><h3>A. Definisi ideal dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Multiplier harus arbitrary dari ambient.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji subgroup aditif I⊆R bersama dua absorpsi dan membedakannya dari subring.</p>
  <h4>Poin bahasan</h4>
  <p>• Subgroup tambah; • Multiplier kiri; • Multiplier kanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I◁R berarti I≤(R,+),rI⊆I dan Ir⊆I untuk setiap r∈R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nonempty, selisih dan dua produk mixed; closure internal mengikuti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan nZ ideal Z dari r(nk)=n(rk).</p>
  <h4>Batas Cakupan</h4>
  <p>R tidak harus komutatif atau ber-1; simbol◁ untuk ideal dijelaskan terpisah dari normal subgroup.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-02C dan B17-15A; dipakai quotient B18-09A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Subring yang bukan ideal</h3></summary>
  <p><strong>Catatan:</strong> Subring unital proper tidak bisa ideal ambient unital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak Z⊆Q sebagai ideal melalui satu multiplier luar subring.</p>
  <h4>Poin bahasan</h4>
  <p>• Subring sah; • Absorpsi gagal; • Ambient eksplisit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z subring unital Q, tetapi bukan ideal Q karena(1/2)·1∉Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dahulu bahwa perkalian dua integer tidak relevan untuk semua multiplier Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: uji diagonal D2(Q) di M2(Q) dengan E12·I2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai maximal ideal atau field simple sebagai jalan pintas.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-04F dan B18-04A; dipakai kegagalan quotient B18-09F. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Ideal yang memuat satuan</h3></summary>
  <p><strong>Catatan:</strong> Ideal proper tidak berbagi satuan ambient.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan I=R ketika1_R∈I dan mengkarakterisasi ideal proper.</p>
  <h4>Poin bahasan</h4>
  <p>• Absorpsi satuan; • Seluruh ambient; • Proper ideal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam R ber-1, I ideal proper iff1_R∉I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika1∈I, r=r1∈I untuk setiap r; arah balik langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z, ideal(2) proper tetapi(1)=Z; ring nol tidak punya ideal proper.</p>
  <h4>Batas Cakupan</h4>
  <p>R ber-1; bukan syarat1∈I dalam definisi ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04A dan B17-04C; dipakai maximal B18-18A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Ideal dalam field</h3></summary>
  <p><strong>Catatan:</strong> Inverse membuat ideal field sangat terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan field hanya mempunyai ideal0 dan seluruh field menggunakan inverse unsur nonnol.</p>
  <h4>Poin bahasan</h4>
  <p>• Memilih unsur nonzero; • Menghasilkan satuan; • Menutup klasifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika F field, ideal I≠{0} memuat a≠0 dan a⁻¹a=1, sehingga I=F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan I=0; untuk kasus lain gunakan absorpsi lalu unit criterion.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji klaim2Z ideal Q dan jelaskan mengapa bukan contoh ideal field proper nonzero.</p>
  <h4>Batas Cakupan</h4>
  <p>F field nonnol; tidak menggeneralisasi ke semua ring tanpa nol-pembagi.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04C dan unit B17-05A; dipakai quotient field B18-18B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Ideal nol dan ideal seluruh ring</h3></summary>
  <p><strong>Catatan:</strong> Jangan menghapus ideal seluruh ring dari definisi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kedua extreme ideal serta dampaknya pada quotient sebelum membatasi ke ideal proper.</p>
  <h4>Poin bahasan</h4>
  <p>• Absorpsi nol; • Closure ambient; • Dua quotient ekstrem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>0={0_R} dan R ideal dua sisi; quotient R/0≅R dan R/R ring nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi definisi ideal pada dua kandidat; hitung coset yang terbentuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z6, bandingkan quotient oleh{0} dan seluruh Z6.</p>
  <h4>Batas Cakupan</h4>
  <p>Ideal tidak selalu proper; proper diwajibkan pada prime/maximal nanti.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-03A dan B18-04A; menyiapkan B18-08E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>F. Semua ideal integer berbentuk nZ</h3></summary>
  <p><strong>Catatan:</strong> Sisa minimum mengubah containment menjadi equality.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan klasifikasi ideal Z dengan elemen positif minimum dan division algorithm.</p>
  <h4>Poin bahasan</h4>
  <p>• Kasus nol; • Minimum positif; • Sisa dalam ideal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ideal I⊆Z ialah nZ untuk n≥0 unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk I≠0 pilih n lebih dari 0 minimum; a=qn+r memberi r∈I,0≤r kurang dari n, jadi r=0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ideal terkecil Z yang memuat 6 dan 10 ialah (6,10)=2Z, sebab 2=2·6−10 dan setiap kombinasi 6,10 genap; semua ideal yang memuat keduanya adalah 2Z dan Z. Latihan: tentukan ideal terkecil serta semua ideal Z yang memuat 8 dan 12 (kunci: (8,12)=4Z; semua idealnya 4Z, 2Z, Z).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya Z; ED⇒PID umum dibuktikan Buku19, tidak dianggap sudah terbukti di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04A dan well-ordering integer; dipakai CRT B18-19F. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Ideal satu sisi pada ring nonkomutatif</h2></summary>
  <p><strong>Catatan:</strong> Contoh matriks menunjukkan mengapa quotient ring membutuhkan dua absorpsi, bukan pilihan sisi sembarang.</p>
  <details>
  <summary><h3>A. Ideal kiri</h3></summary>
  <p><strong>Catatan:</strong> Nama sisi harus mengikuti letak multiplier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan matriks berkolom kedua nol membentuk ideal kiri M2(Q).</p>
  <h4>Poin bahasan</h4>
  <p>• Subgroup tambah; • Multiplier kiri umum; • Bentuk kolom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L={ [a,0;b,0]:a,b∈Q }; rL⊆L untuk semua r∈M2(Q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan [p,q;r,s][a,0;b,0]; periksa kolom kedua tetap nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan E11∈L, lalu uji E11E12 di luar L.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi ideal kiri berarti multiplier ambient di kiri.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-10B dan B18-04A; dipakai B18-05C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Ideal kanan</h3></summary>
  <p><strong>Catatan:</strong> Baris dan kolom memberi absorpsi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan matriks berbaris kedua nol ideal kanan tetapi bukan ideal kiri.</p>
  <h4>Poin bahasan</h4>
  <p>• Closure selisih; • Multiplier kanan; • Tandingan kiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>J={ [a,b;0,0]:a,b∈Q }; Jr⊆J untuk semua r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan bentuk umum dari kanan; uji E21E11∉J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan L pada unit sebelumnya dan J tanpa menukar istilah kiri/kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Ambient M2(Q), operasi matriks biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-05A dan B17-10B; dipakai B18-05D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan perkalian coset satu sisi</h3></summary>
  <p><strong>Catatan:</strong> Coset aditif belum menjamin operasi kali turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kelas sama modulo L dapat memberi produk kelas berbeda dengan mengganti wakil faktor pertama.</p>
  <h4>Poin bahasan</h4>
  <p>• Kesamaan coset; • Multiplier salah sisi; • Hasil beda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk L ideal kiri di B18-05A,0+L=E11+L tetapi0·E12+L≠E11E12+L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena E11E12=E12∉L, hasil product bergantung wakil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tulis tepat dua wakil0,E11 dan multiplier E12.</p>
  <h4>Batas Cakupan</h4>
  <p>Quotient grup aditif ada; product ring yang diusulkan tidak well-defined.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-05A dan koset Buku12; dipakai syarat B18-09A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Irisan kiri dan kanan bukan otomatis ideal dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Jangan menerapkan theorem dua sisi ke objek satu sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak inferensi bahwa L∩J ideal dua sisi dengan uji multiplier konkret.</p>
  <h4>Poin bahasan</h4>
  <p>• Irisan additive; • Bentuk sudut; • Uji mixed.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk L,J sebelumnya, L∩J=QE11; E21E11=E21∉QE11.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bentuk intersection lalu uji kedua sisi secara mandiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: uji E11E12 dan simpulkan kegagalan sisi lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Irisan dua ideal dua sisi tetap ideal, tetapi L,J di sini bukan dua sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-05A, B18-05B dan B17-04D; dipakai operasi ideal B18-07A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Ideal dua sisi M2(Q)</h3></summary>
  <p><strong>Catatan:</strong> Dua absorpsi memungkinkan isolasi setiap entri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ideal nonzero M2(Q) harus seluruh ring memakai matrix units dan koefisien nonzero.</p>
  <h4>Poin bahasan</h4>
  <p>• Memilih entri; • Mengisolasi matrix unit; • Menghasilkan satuan; • Normalisasi entri dengan scalar inverse; • Kontras dengan ideal satu sisi proper.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika A∈I mempunyai aij≠0, Eki A Ejl=aij Ekl∈I untuk semua k,l.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan oleh scalar aij⁻¹I2 agar Ekl∈I; jumlah E11+E22=I2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A=[0,2;0,0] sebagai ilustrasi proses sebelum proof umum.</p>
  <h4>Batas Cakupan</h4>
  <p>Q field dan I dua sisi; tidak memperluas ke ideal satu sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-10B dan B18-04C; dipakai pembanding ideal commutatif B18-18E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Ideal yang dibangkitkan dan kombinasi finite</h2></summary>
  <p><strong>Catatan:</strong> Generator ideal dibaca dengan multiplier ambient; dalam ring nonkomutatif harus dijaga dua sisi sekaligus.</p>
  <details>
  <summary><h3>A. Ideal principal komutatif</h3></summary>
  <p><strong>Catatan:</strong> Satuan memastikan generator berada dalam Ra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan(a)={ra:r∈R} ideal terkecil pemuat a di ring komutatif ber-1.</p>
  <h4>Poin bahasan</h4>
  <p>• Closure; • Memuat generator; • Minimalitas.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(a)=Ra untuk R komutatif ber-1;1a=a menjamin generator ikut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji selisih serta absorpsi; setiap ideal pemuat a memuat seluruh ra.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z12, hitung(8)={0,4,8}.</p>
  <h4>Batas Cakupan</h4>
  <p>R komutatif ber-1; bentuk Ra saja bukan formula umum ideal dua sisi nonkomutatif.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04A dan B18-04C; dipakai B18-06B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Beberapa generator</h3></summary>
  <p><strong>Catatan:</strong> Daftar generator bukan daftar seluruh anggota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan(a1,…,an) sebagai jumlah kombinasi finite dan menguji membership dengan sertifikat.</p>
  <h4>Poin bahasan</h4>
  <p>• Linear combination ring; • Dua inclusion; • Certificate.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam R komutatif ber-1,(a1,…,an)={Σr_i a_i:r_i∈R}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ideal lalu buktikan minimalitas; untuk membership tuliskan koefisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,(6,10)=(2), karena2=2·6−10 dan semua kombinasi genap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyebut kombinasi ini ruang vektor; koefisien ring belum field.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-06A dan B18-04F; dipakai sum ideal B18-07B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Generator dua sisi nonkomutatif</h3></summary>
  <p><strong>Catatan:</strong> Satu multiplier tidak cukup dalam ring nonkomutatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun ideal pemuat a dari jumlah finite r_i a s_i dan membedakannya dari Ra.</p>
  <h4>Poin bahasan</h4>
  <p>• Multiplier dua sisi; • Jumlah finite; • Minimalitas.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam R ber-1,(a)_two={Σr_i a s_i}; jumlah kosong0 diizinkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Absorpsi kiri/kanan terserap koefisien; gunakan a=1a1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di M2(Q), ideal dua sisi dibangkitkan E12 ialah seluruh ring; temukan E11,E22.</p>
  <h4>Batas Cakupan</h4>
  <p>Ring ber-1 diperlukan untuk formula ini memuat a langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan mandiri formula generator dua sisi memakai B18-05E dan B18-04A; operasi product ideal B18-07D mempunyai proof closure sendiri, bukan memakai formula principal ini. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Ideal polinomial evaluasi nol</h3></summary>
  <p><strong>Catatan:</strong> Syarat satu koefisien dapat mendeskripsikan ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan(x)⊆F[x] terdiri tepat polinomial berkonstanta nol dengan penggeseran indeks.</p>
  <h4>Poin bahasan</h4>
  <p>• Konstanta produk; • Faktorisasi x; • Dua arah.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk F field,(x)={f∈F[x]:f(0)=0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f=xg konstanta nol; sebaliknya geser koefisien f yang a0=0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F3[x], x³+2x∈(x), tetapi1+x∉(x).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai theorem isomorfisme dulu; bukti koefisien langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-14A, B17-14C dan B18-06A; dipakai B18-12A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Pembangkitan tak sama dengan pembangkitan subring</h3></summary>
  <p><strong>Catatan:</strong> Istilah dibangkitkan harus menyebut jenis substruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ideal dan subring pemuat2 di Q memakai dua jenis closure.</p>
  <h4>Poin bahasan</h4>
  <p>• Ambient multiplier; • Closure internal; • Hasil berbeda.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subring umum Q dibangkitkan{2} ialah2Z, tetapi ideal Q dibangkitkan2 ialah Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ideal gunakan(1/2)·2=1; untuk subring gunakan kombinasi kata integer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa menambahkan multiplier arbitrary Q mengubah hasil drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi pembangkitan subring umum B17 tetap; versi unital berbeda lagi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab pembangkitan dengan perbandingan mandiri subring dan ideal, memakai B17-16C, B17-16D dan B18-04D. Kegagalan quotient B18-09F memiliki saksi tersendiri. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Irisan, jumlah dan produk ideal</h2></summary>
  <p><strong>Catatan:</strong> Operasi ideal dikonstruksi dari definisi dan dihubungkan dengan quotient tanpa memperkenalkan dekomposisi primer.</p>
  <details>
  <summary><h3>A. Irisan ideal dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Absorpsi bertahan pada semua anggota irisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan intersection keluarga nonempty ideal dua sisi tetap ideal.</p>
  <h4>Poin bahasan</h4>
  <p>• Nol bersama; • Closure selisih; • Dua absorpsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I_t ideal R untuk setiap t∈T≠∅, ∩I_t ideal R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap sifat pada t arbitrary; tidak memerlukan ring komutatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z, (4)∩(6)=(12); periksa dua containment.</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi infinite intersection diizinkan; tidak membahas descending chain condition.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04A dan B17-16A; dipakai kernel CRT B18-19B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Jumlah dua ideal</h3></summary>
  <p><strong>Catatan:</strong> Tambah ideal mengizinkan banyak representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan I+J={i+j} ideal dan terkecil yang memuat kedua ideal.</p>
  <h4>Poin bahasan</h4>
  <p>• Closure jumlah; • Absorpsi; • Minimalitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I+J={i+j:i∈I,j∈J} untuk ideal dua sisi I,J.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan komponen dalam selisih dan produk mixed; tunjukkan inclusion I,J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,(4)+(6)=(2), bukan(10); beri witness2=6−4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyamakan jumlah ideal dengan union.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-06B dan B18-04A; dipakai comaximal B18-19A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Union ideal berantai</h3></summary>
  <p><strong>Catatan:</strong> Kondisi berantai mengatasi masalah pasangan silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan union keluarga ideal yang total terurut inklusi tetap ideal, lalu menolak union arbitrary.</p>
  <h4>Poin bahasan</h4>
  <p>• Dua anggota; • Satu ideal penampung; • Tandingan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika keluarga ideal nonempty berantai inklusi, union-nya ideal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua unsur berada dalam satu anggota lebih besar; absorpsi memakai anggota pemilik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z, union(2)∪(3) bukan ideal karena2+3=5 di luar keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai Zorn atau existence maximal di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Uji mandiri syarat berantai memakai B18-04A dan B17-16B. Tidak menjadi lemma existence maximal; theorem tersebut tidak dibuktikan pada ronde ini. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Produk ideal</h3></summary>
  <p><strong>Catatan:</strong> Definisi produk harus sudah tertutup tambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan IJ harus berisi jumlah finite produk, bukan hanya produk tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>• Definisi jumlah finite; • Closure; • Dua absorpsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IJ={Σ_(k=1)^n i_k j_k:n≥0,i_k∈I,j_k∈J} ideal dua sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan multiplier ke faktor luar; selisih gabungkan daftar suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,(4)(6)=(24); bandingkan dengan intersection(12).</p>
  <h4>Batas Cakupan</h4>
  <p>Nonkomutatif diperbolehkan, IJ belum tentu JI; jangan menghapus jumlah finite.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-07B dan B18-04A; dipakai B18-07E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Produk termuat irisan</h3></summary>
  <p><strong>Catatan:</strong> Containment umum tidak boleh dinaikkan menjadi equality.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan IJ⊆I∩J dan memperoleh equality pada kasus komutatif comaximal.</p>
  <h4>Poin bahasan</h4>
  <p>• Absorpsi tiap faktor; • Jumlah finite; • Dekomposisi satuan; • Syarat tambahan equality product dan intersection.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu IJ⊆I∩J; jika R komutatif ber-1 dan I+J=R maka IJ=I∩J.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x∈I∩J pilih u∈I,v∈J,u+v=1; x=xu+xv∈IJ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,(3)∩(5)=(15) tetapi(4)∩(6)≠(24).</p>
  <h4>Batas Cakupan</h4>
  <p>Equality memakai komutatif serta comaximal; bukan berlaku semua ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-07D dan B18-04C; dipakai CRT B18-19D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Koset aditif dan himpunan hasil bagi</h2></summary>
  <p><strong>Catatan:</strong> Struktur grup aditif memberi kelas, ukuran dan equality sebelum perkalian kelas disahkan.</p>
  <details>
  <summary><h3>A. Equality kelas melalui selisih</h3></summary>
  <p><strong>Catatan:</strong> Equality kelas bukan equality wakil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan r+I=s+I iff r−s∈I dengan I subgroup aditif.</p>
  <h4>Poin bahasan</h4>
  <p>• Arah perlu; • Arah cukup; • Keanggotaan kelas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r+I={r+i:i∈I}; equality iff r−s∈I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu wakil bersama lalu closure tambah I untuk dua containment.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,(1+4Z)=(9+4Z), bukan2+4Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya subgroup aditif cukup untuk set coset; ideal dipakai product nanti.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: koset Buku12 dan B18-02E; dipakai B18-09B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Nol quotient dan fiber proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Nol quotient adalah kelas, bukan hanya satu wakil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi nol sebagai kelas I serta menyatakan kapan satu wakil mewakili nol.</p>
  <h4>Poin bahasan</h4>
  <p>• Kelas identitas; • Membership I; • Projection fiber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>0_(R/I)=0+I=I dan r+I=I iff r∈I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dari criterion selisih dengan s=0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z12 dengan I={0,4,8}, tentukan seluruh wakil kelas nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyatakan I punya satuan; nol quotient ialah himpunan kelas.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-08A dan B18-04E; dipakai kernel projection B18-10B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Penjumlahan kelas bebas wakil</h3></summary>
  <p><strong>Catatan:</strong> Penjumlahan turun lebih mudah daripada perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan(r+I)+(s+I)=(r+s)+I tidak berubah saat dua wakil diganti.</p>
  <h4>Poin bahasan</h4>
  <p>• Penggantian wakil; • Selisih jumlah; • Hukum grup turun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika r′−r,s′−s∈I, maka(r′+s′)−(r+s)∈I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai komutativitas tambah untuk mengumpulkan dua selisih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z, I=6Z, bandingkan1+2 dengan7+8 pada kelas.</p>
  <h4>Batas Cakupan</h4>
  <p>I subgroup aditif; ideal dua sisi belum diperlukan untuk tambah.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-08A dan B17-01B; dipakai ring quotient B18-09C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Ukuran quotient finite</h3></summary>
  <p><strong>Catatan:</strong> Ukuran quotient berasal dari partisi aditif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak kelas sebagai indeks grup aditif ketika R finite.</p>
  <h4>Poin bahasan</h4>
  <p>• Coset seragam; • Partisi; • Rasio exact.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika R finite dan I ideal, card(R/I)=card R/card I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai Lagrange grup aditif, bukan asumsi kelas singleton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z12,I={0,4,8}, quotient mempunyai4 kelas masing-masing3 unsur.</p>
  <h4>Batas Cakupan</h4>
  <p>R finite; rasio cardinality integer tidak dipakai untuk ring infinite.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: Lagrange Buku12 dan B18-08A; dipakai B18-13C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Dua quotient ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Quotient tidak selalu mengurangi banyak unsur secara strict.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan R/{0} dari R/R dengan menuliskan input kelas dan identitas keduanya.</p>
  <h4>Poin bahasan</h4>
  <p>• Kelas singleton; • Kelas tunggal; • Isomorfisme natural.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R/{0} mempunyai kelas{r}; R/R mempunyai satu kelas R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat peta r+{0}↦r dan periksa tambah/kali setelah definisi product sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z3 tulis semua kelas dua quotient tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus I=R menghasilkan ring nol; field/domain quotient harus I proper.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04E dan B18-08B; dipakai B18-09E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Perkalian kelas dan aksioma quotient ring</h2></summary>
  <p><strong>Catatan:</strong> Dua absorpsi ideal menjamin operasi kali bebas wakil; hukum lain diturunkan pada kelas arbitrary.</p>
  <details>
  <summary><h3>A. Mengapa ideal dua sisi diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Well-defined adalah gerbang sebelum hukum ring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan perubahan dua wakil menambah elemen I pada hasil product.</p>
  <h4>Poin bahasan</h4>
  <p>• Ekspansi dua perubahan; • Tiga suku koreksi; • Dua absorpsi; • Kegagalan bila hanya satu absorpsi tersedia.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I ideal dua sisi dan r′=r+i,s′=s+j, r′s′−rs=rj+is+ij∈I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi absorpsi untuk tiap suku; simpulkan kelas product sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[x],I=(x²), bandingkan wakil1+x dengan1+x+x² saat dikali x.</p>
  <h4>Batas Cakupan</h4>
  <p>R ring umum; I subring saja tidak cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat dua absorpsi berasal B18-04A, sedangkan ekspansi pergantian wakil memakai B17-03D. Setelah setiap suku koreksi masuk ideal, operasi kelas B18-09B dapat didefinisikan. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Operasi kali pada quotient</h3></summary>
  <p><strong>Catatan:</strong> Peta operasi berakhir pada satu kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan product(r+I)(s+I)=rs+I dengan input kelas dan membedakannya dari product subset.</p>
  <h4>Poin bahasan</h4>
  <p>• Tipe input; • Wakil; • Kelas output.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi ring pada R/I ialah[r]·[s]=[rs], bukan seluruh himpunan semua product pasangan coset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih wakil, kalikan di R lalu kembalikan kelas; rujuk bukti A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,I=8Z, hitung(3+I)(5+I)=7+I.</p>
  <h4>Batas Cakupan</h4>
  <p>I ideal dua sisi; perkalian subset tidak dijadikan definisi.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-09A dan B18-08A; dipakai B18-09C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Asosiatif dan distributif diwarisi</h3></summary>
  <p><strong>Catatan:</strong> Mewarisi hukum tetap membutuhkan penjelasan kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tiga hukum quotient dengan kelas arbitrary, bukan enumerasi satu contoh.</p>
  <h4>Poin bahasan</h4>
  <p>• Asosiatif kali; • Distribusi kiri; • Distribusi kanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>([a][b])[c]=[(ab)c]=[a(bc)]; [a]([b]+[c])=[ab+ac].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua sisi sebagai kelas wakil; gunakan equality universal di R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: tulis proof distribusi kanan tanpa mengasumsikan ring komutatif.</p>
  <h4>Batas Cakupan</h4>
  <p>R ring dan I dua sisi; grup tambah berasal B18-08C.</p>
  <h4>Keterkaitan</h4>
  <p>Grup tambah quotient sudah dibuktikan B18-08C; asosiativitas dan distribusi di ambient memakai B17-01C dan B17-01D. Operasi kali B18-09B memungkinkan semua hukum diterjemahkan ke kelas. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Satuan dan komutativitas quotient</h3></summary>
  <p><strong>Catatan:</strong> Quotient dapat menghapus sumber nonkomutativitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan[1] identitas dan komutativitas turun dari ambient sambil menolak converse.</p>
  <h4>Poin bahasan</h4>
  <p>• Satuan kelas; • Commute terwaris; • Arah implication.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika R ber-1,1_(R/I)=1_R+I; jika R komutatif, R/I komutatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan[1][r] dan[r][1]; petakan rs=sr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R=T2(Q),I=matriks segitiga ketat; quotient diagonal komutatif walau R tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>I dua sisi; tidak menyimpulkan ambient komutatif dari quotient komutatif.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-09C dan B17-11A, B17-11D; dipakai B18-11E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Quotient nonnol iff ideal proper</h3></summary>
  <p><strong>Catatan:</strong> Properness menjamin quotient punya dua unsur berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan[1]≠[0] tepat saat I proper pada ring ber-1.</p>
  <h4>Poin bahasan</h4>
  <p>• Equality dua kelas; • Membership satuan; • Properness.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam R ber-1, R/I nonnol iff1_R∉I iff I≠R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan equality coset serta criterion ideal memuat satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan Z/(1) dan Z/(5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghapus quotient ring nol dari theorem umum; field wajib nonnol.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04C dan B18-08B; diperlukan prime/maximal B18-17A/18A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>F. Subring bukan modulus ring</h3></summary>
  <p><strong>Catatan:</strong> Struktur quotient bergantung jenis substruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan kegagalan bebas wakil pada Q/Z meski quotient grup aditif ada.</p>
  <h4>Poin bahasan</h4>
  <p>• Subgroup sah; • Dua wakil sama; • Product beda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>0+Z=1+Z dalam Q/Z, tetapi0·(1/2)+Z≠1·(1/2)+Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua wakil satu kelas dan satu multiplier tetap; tunjukkan selisih bukan integer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan ideal2Z dalam Z yang quotient ring sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Z subring Q, bukan ideal; tidak mengklaim Q/Z tidak ada sebagai grup.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04B dan B18-08A; memperkuat peran B18-09A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Proyeksi alami dan peta yang turun</h2></summary>
  <p><strong>Catatan:</strong> Proyeksi universal menghubungkan ideal dengan kernel; faktorisasi map diperoleh dari syarat penghilangan ideal.</p>
  <details>
  <summary><h3>A. Proyeksi ke kelas</h3></summary>
  <p><strong>Catatan:</strong> Onto mengikuti definisi seluruh kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan π:R→R/I surjektif serta menjaga dua operasi dan satuan bila ada.</p>
  <h4>Poin bahasan</h4>
  <p>• Definisi π; • Dua pelestarian; • Onto.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π(r)=r+I untuk semua r∈R; setiap kelas punya wakil sehingga π onto.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung π(r+s),π(rs); jika ber-1,π1=[1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan Z→Z10, bukan hanya map sebagai fungsi himpunan.</p>
  <h4>Batas Cakupan</h4>
  <p>I ideal dua sisi; φ unital tidak diwajibkan untuk R tanpa1.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-09B, B18-09C dan B18-01D; dipakai B18-10B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Kernel proyeksi tepat ideal</h3></summary>
  <p><strong>Catatan:</strong> Setiap ideal dua sisi muncul sebagai suatu kernel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kerπ=I lewat equality kelas nol dalam dua arah.</p>
  <h4>Poin bahasan</h4>
  <p>• Nol target; • Equality kelas; • Dua containment.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π(r)=0_(R/I) iff r∈I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan r+I=I dan gunakan B18-08B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R=Z12,I={0,3,6,9}, hitung kernel serta tiga kelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Ideal umum tidak harus proper; jika I=R kernel seluruh R.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-02A dan B18-08B; dipakai first iso B18-11A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Syarat map turun</h3></summary>
  <p><strong>Catatan:</strong> Arah containment menentukan sahnya peta faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan f:R→S memberi map bar f:R/I→S tepat ketika I⊆ker f.</p>
  <h4>Poin bahasan</h4>
  <p>• Kebutuhan kelas nol; • Kecukupan bebas wakil; • Formula.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>bar f(r+I)=f(r) well-defined iff I⊆ker f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah perlu petakan i+I=0+I; arah cukup gunakan selisih dua wakil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reduksi Z→Z4 turun dari Z/8Z tetapi tidak dari Z/6Z.</p>
  <h4>Batas Cakupan</h4>
  <p>f homomorfisme umum; syarat inclusion tidak dibalik.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-02E dan B18-08A; dipakai B18-10D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Pelestarian dan keunikan map faktor</h3></summary>
  <p><strong>Catatan:</strong> Faktorisasi unik belum tentu isomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan map turun menjaga tambah/kali dan merupakan satu-satunya peta dengan f=bar f∘π.</p>
  <h4>Poin bahasan</h4>
  <p>• Dua operasi kelas; • Diagram komutatif; • Onto π; • Peran onto projection pada uniqueness.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I⊆ker f, bar f([r])=f(r) dan f=bar fπ; keunikan mengikuti π onto.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pada dua kelas; untuk uniqueness pilih wakil tiap kelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z/8Z→Z4,[k]8↦[k]4, periksa penjumlahan dan produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan klaim bar f injektif; kernel lebih besar dari I mungkin.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-10A, B18-10C dan B18-01A; dipakai theorem B18-11B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Kapan map faktor injektif</h3></summary>
  <p><strong>Catatan:</strong> Quotient yang terlalu kecil meninggalkan kernel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bar f injektif iff ker f=I dengan memakai fiber nol.</p>
  <h4>Poin bahasan</h4>
  <p>• Kernel quotient; • Inclusion; • Criterion injektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan I⊆ker f, ker bar f=(ker f)/I; trivial iff ker f=I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung preimage nol lalu gunakan B18-02D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Map Z/8Z→Z4 punya kernel{[0],[4]}, jadi bukan injektif.</p>
  <h4>Batas Cakupan</h4>
  <p>R umum, I dua sisi; image bar f sama dengan image f.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-10C, B18-10D dan B18-02D; menyiapkan first iso B18-11D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Teorema isomorfisme pertama</h2></summary>
  <p><strong>Catatan:</strong> Theorem dibuktikan ke image, dengan pemisahan well-defined, homomorfisme, injeksi dan surjeksi.</p>
  <details>
  <summary><h3>A. Merumuskan domain quotient dan image</h3></summary>
  <p><strong>Catatan:</strong> Codomain theorem harus image yang sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan R/kerφ serta target imφ dengan tipe yang benar sebelum mendefinisikan isomorfisme.</p>
  <h4>Poin bahasan</h4>
  <p>• Kernel ideal; • Quotient sah; • Target efektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme φ:R→S, η:R/kerφ→imφ akan diberi η([r])=φ(r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan kerφ dua sisi, lalu pastikan setiap output berada pada target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inklusi Z→Q menghasilkan quotient Z/0 dengan target Z, bukan otomatis Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan φ onto S atau unital.</p>
  <h4>Keterkaitan</h4>
  <p>Kernel dua sisi dari B18-02C menjamin quotient sah menurut B18-09A; B18-03A menyediakan subring image sebagai target efektif. Ketiga objek ini disatukan sebelum formula kelas B18-11B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>B. Bebas wakil pada peta isomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Peta kelas harus melewati gerbang wakil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kelas sama menghasilkan output sama melalui selisih dalam kernel.</p>
  <h4>Poin bahasan</h4>
  <p>• Equality coset; • Petakan selisih; • Well-defined.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika r−s∈kerφ maka φ(r)=φ(s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pelestarian selisih; baru simpulkan η fungsi pada kelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk φ:Z→Z6, bandingkan[2] dan[8] sebagai kelas modulo kernel6Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai inverse map sebelum well-defined dibuktikan.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-02E dan B18-11A; dipakai B18-11C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>C. Dua operasi dijaga peta kelas</h3></summary>
  <p><strong>Catatan:</strong> Theorem grup saja belum memberi isomorfisme ring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan η menjaga product selain penjumlahan yang diwarisi theorem grup.</p>
  <h4>Poin bahasan</h4>
  <p>• Jumlah kelas; • Produk kelas; • Satuan image.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η([r]+[s])=φ(r)+φ(s), η([r][s])=φ(r)φ(s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rantai equality untuk dua operasi; jika R ber-1, η([1])=φ1 identitas image.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan φ:T2(Q)→Q², φ([a,b;0,c])=(a,c).</p>
  <h4>Batas Cakupan</h4>
  <p>φ:R→S homomorfisme umum dan K=kerφ dua sisi; Q² pada contoh memakai product koordinat, bukan matriks ambient.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-09B dan B18-01A, B18-01C; dipakai B18-11D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>D. Bijeksi ke image</h3></summary>
  <p><strong>Catatan:</strong> Image dan bijeksi tidak memerlukan ukuran finite.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan injektif lewat kernel dan onto lewat definisi image, tanpa argumen ukuran.</p>
  <h4>Poin bahasan</h4>
  <p>• Kernel tepat; • Preimage target; • Dua sifat terpisah; • Menolak perbandingan ukuran sebagai pengganti proof.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η([r])=η([s]) iff r−s∈kerφ iff[r]=[s]; semua φ(r) tercapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dua sifat lalu simpulkan R/kerφ≅imφ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk determinant tidak gunakan sebagai map ring; pilih constant evaluation Q[x]→Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran ring boleh infinite; determinant bukan homomorfisme tambah umum.</p>
  <h4>Keterkaitan</h4>
  <p>B18-10E memberi criterion injektif saat ideal quotient tepat kernel; B18-11B dan B18-11C telah memeriksa wakil dan dua operasi. Onto diperoleh dari definisi image; hasil diterapkan B18-11E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>E. Quotient segitiga menjadi diagonal</h3></summary>
  <p><strong>Catatan:</strong> Ambient ideal harus ikut ditulis pada aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan theorem pada map diagonal T2(Q)→Q×Q dengan menghitung kernel dan preimage pasangan.</p>
  <h4>Poin bahasan</h4>
  <p>• Map dua koordinat; • Kernel strict upper; • Onto diagonal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ([a,b;0,c])=(a,c), kerφ=QE12 dan imφ=Q×Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa product formula T2; pilih diag(a,c) sebagai preimage.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tulis T2(Q)/(QE12)≅Q×Q dan jelaskan quotient komutatif bukan field.</p>
  <h4>Batas Cakupan</h4>
  <p>Ker dua sisi di T2(Q), bukan di seluruh M2(Q).</p>
  <h4>Keterkaitan</h4>
  <p>Product segitiga B17-11A dan kernel segitiga ketat B17-11D memasok map konkret untuk B18-11A, B18-11B, B18-11C, B18-11D. B18-09D menjelaskan komutativitas quotient meski ambient tidak; hasil menjadi contoh quotient terhitung. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Evaluasi polinomial dan kernel linear</h2></summary>
  <p><strong>Catatan:</strong> Evaluasi memberi keluarga map konkret dengan theorem remainder yang telah diketahui, bukan pengulangan faktorisasi elementer.</p>
  <details>
  <summary><h3>A. Evaluasi ke koefisien</h3></summary>
  <p><strong>Catatan:</strong> Syarat commute membenarkan evaluasi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ev_a:F[x]→F menjaga dua operasi menggunakan formula koefisien.</p>
  <h4>Poin bahasan</h4>
  <p>• Substitusi finite; • Jumlah; • Produk.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F field,a∈F, ev_a(Σc_i x^i)=Σc_i a^i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Distribusikan finite dan pakai commute koefisien dengan a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F5,a=2, hitung ev(x²+1)=0 dan ev(x+1)=3.</p>
  <h4>Batas Cakupan</h4>
  <p>F komutatif; evaluasi matriks noncommuting tidak dianggap otomatis map ring.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-14C, B17-14D dan B18-01A; dipakai B18-12B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Kernel evaluasi satu titik</h3></summary>
  <p><strong>Catatan:</strong> Remainder konstanta adalah nilai evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ker ev_a=(x−a) lewat pembagian bersisa konstanta.</p>
  <h4>Poin bahasan</h4>
  <p>• Division algorithm; • Sisa; • Dua inclusion.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f=q(x−a)+r,r∈F; f(a)=r, maka kernel tepat(x−a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi f lalu evaluasi; arah balik langsung product dengan faktor nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F5,a=2, faktorkan x²+1=(x−2)(x+2).</p>
  <h4>Batas Cakupan</h4>
  <p>Division algorithm atas field dipakai dari prasyarat; struktur Euclid umum Buku19.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-12A dan remainder Buku05; dipakai B18-12C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Quotient evaluasi menjadi field</h3></summary>
  <p><strong>Catatan:</strong> Konstanta menjadi wakil unik pada modulus linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan F[x]/(x−a)≅F karena ev_a onto melalui konstanta.</p>
  <h4>Poin bahasan</h4>
  <p>• Kernel; • Onto; • Perwakilan konstanta.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kelas f+(x−a) sama dengan kelas f(a); F[x]/(x−a)≅F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih constant polynomial b untuk target b; gunakan first iso.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x]/(x−3), reduksi x²+2x menjadi15.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyebut semua quotient polynomial field; modulus linear khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-11D dan B18-12B; dipakai maximal contoh B18-18D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Dua titik dan kernel irisan</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan titik memungkinkan dua nilai independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kernel map f↦(f(a),f(b)) serta witness onto bila a≠b.</p>
  <h4>Poin bahasan</h4>
  <p>• Dua evaluasi; • Kernel intersection; • Interpolasi linear.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a≠b∈F, kernel=(x−a)∩(x−b) dan map ke F² onto.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan u(x)=(x−b)/(a−b),v(x)=(x−a)/(b−a); f=cu+dv.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F5,a=0,b=1, target(2,4) diperoleh f=2+2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Field dan a≠b wajib; tidak membuktikan interpolasi umum banyak titik.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-07A dan B18-12A; dipakai CRT B18-19G. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Ketika dua titik berimpit</h3></summary>
  <p><strong>Catatan:</strong> Dua koordinat tidak selalu dua syarat independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa map ke F² gagal onto bila a=b dan memperbaiki target theorem.</p>
  <h4>Poin bahasan</h4>
  <p>• Image diagonal; • Kernel tunggal; • Salah jumlah kondisi.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a=b, image f↦(f(a),f(a)) ialahΔ(F), bukan F².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil target(0,1) yang tak tercapai; hitung kernel masih(x−a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan map ke F3² pada titik0,0 dan0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membagi oleh a−b ketika nol; multiplicity derivative bukan topik ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab evaluasi dengan tandingan titik berimpit, memakai B17-12D dan B18-12B, B18-12D. Perbandingan kasus berbeda dan berimpit dirujuk eksplisit B18-19G. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Quotient polinomial dan contoh struktural</h2></summary>
  <p><strong>Catatan:</strong> Reduksi modulo polynomial dipakai untuk melihat field, nol-pembagi dan nilpoten; ekstensi umum tetap Buku20.</p>
  <details>
  <summary><h3>A. Wakil derajat terbatas</h3></summary>
  <p><strong>Catatan:</strong> Representasi unik memerlukan alasan selisih derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tiap kelas F[x]/(f) mempunyai wakil unik berderajat kurang dari deg f.</p>
  <h4>Poin bahasan</h4>
  <p>• Pembagian; • Eksistensi remainder; • Keunikan.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f∈F[x] monik,deg f=n≥1; kelas punya wakil Σ_(i=0)^(n−1)c_i x^i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan division algorithm; selisih dua remainder dalam(f) tak mungkin nonzero berderajat kurang dari n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mod x²+1 di Q[x], reduksi x³+2x²+3 menjadi−x+1.</p>
  <h4>Batas Cakupan</h4>
  <p>F field; deg zero tak didefinisikan, wakil nol ditangani terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-14E dan B18-08A; dipakai B18-13B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Relasi modulus untuk product</h3></summary>
  <p><strong>Catatan:</strong> Relasi mengikuti kelas modulus nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung product kelas melalui relasi α^n=−Σc_i α^i setelah well-defined tersedia.</p>
  <h4>Poin bahasan</h4>
  <p>• Simbol kelas x; • Product; • Reduksi berulang.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α=x+(f); jika f=x^n+Σ_(i kurang dari n)c_i x^i maka f(α)=0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan polynomial wakil lalu kurangi pangkat dengan relasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x]/(x²+1), hitung(1+α)(2−α)=3+α.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan field dari simbol akar saja; criterion field diperiksa B18-13F–G.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-09B dan B18-13A; konstruksi umum adjoin Buku20. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Menghitung ukuran quotient finite</h3></summary>
  <p><strong>Catatan:</strong> Cardinality saja tidak menguji field.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan q^n dari q pilihan tiap koefisien dan keunikan remainder.</p>
  <h4>Poin bahasan</h4>
  <p>• Parameter koefisien; • Pilihan independen; • Ukuran exact.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika F punya q unsur dan f monik derajat n≥1, card F[x]/(f)=q^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun bijeksi tuple F^n ke wakil remainder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F3[x]/(x²+1), ada9 kelas; bedakan ukuran ini dari irreducibility.</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran q^n tidak otomatis field; finite fields khusus Buku22.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-13A dan pencacahan; dipakai contoh irreducible B18-18D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Modulus reducible memberi nol-pembagi</h3></summary>
  <p><strong>Catatan:</strong> Memiliki akar formal tidak menjamin quotient field.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan dua kelas nonnol berproduk nol dari f=gh dengan faktor derajat positif lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <p>• Faktor proper; • Kelas faktor nonnol; • Product nol.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f=gh,1≤deg g,deg h kurang dari deg f, maka[g],[h]≠0 tetapi[g][h]=0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai derajat untuk nonzero kelas; product termasuk(f).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x]/(x²−1), gunakan[x−1] dan[x+1].</p>
  <h4>Batas Cakupan</h4>
  <p>F field; tidak memakai semua factorization algorithm Buku05.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-13A dan B17-06A; dipakai prime criterion B18-17B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Modulus kuadrat dan nilpoten</h3></summary>
  <p><strong>Catatan:</strong> Isomorfisme menjelaskan contoh pasangan terdahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi Q[x]/(x²) dengan ring pasangan D melalui kernel map eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>• Map koefisien rendah; • Kernel; • Onto.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ(Σa_i x^i)=a0+a1ε ke D dengan ε²=0; kerφ=(x²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua operasi dengan koefisien; semua a+bε tercapai; pakai first iso.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tulis[x]²=0 tetapi[x]≠0 dan inverse[2+3x]=[1/2−3x/4].</p>
  <h4>Batas Cakupan</h4>
  <p>D dibangun B17-18; bukan proof semua local ring atau nilradical.</p>
  <h4>Keterkaitan</h4>
  <p>Gunakan konstruksi B17-18A dan invers B17-18D untuk map ke D, lalu B18-11D untuk identifikasi quotient. Bandingkan unit nonkonstan B17-14G; ini bukan pengulangan konstruksi pasangan. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>F. Lemma kombinasi untuk invers kelas</h3></summary>
  <p><strong>Catatan:</strong> Minimalitas derajat menyediakan sertifikat inverse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan1∈(f,g) ketika f irreducible dan g bukan kelipatannya tanpa menunggu teori PID umum.</p>
  <h4>Poin bahasan</h4>
  <p>• Kombinasi nonzero minimum; • Normalisasi monik; • Sisa lebih kecil; • Closure kombinasi saat mengambil remainder; • Normalisasi remainder nonzero untuk kontradiksi minimum.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F field, f irreducible,g∉(f); pilih d monik berderajat minimum di antara kombinasi uf+vg nonzero.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan d=uf+vg dan bagi f=qd+r; maka r=f−qd=(1−qu)f−qvg tetap kombinasi, dengan r=0 atau deg r kurang dari deg d. Jika r≠0, kalikan r oleh invers leading coefficient agar monik tanpa mengubah derajat atau sifat kombinasi; ini menyalahi pilihan d minimum, jadi r=0, dan argumen sama untuk g menunjukkan d membagi keduanya. Karena f irreducible dan g∉(f), d tidak associate f sehingga d monik harus1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f=x²+1, g=x+1; f−(x−1)g=2, sehingga [g]⁻¹=[(1−x)/2] modulo f. Latihan: dalam Q[x]/(x²+1), cari invers [x+2] (kunci: [(2−x)/5], karena (x+2)(2−x)=4−x²≡5).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya lemma khusus polynomial di atas field; jangan klaim gcd unik tanpa normalisasi monik. ED/PID/UFD umum tetap Buku19.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: division algorithm polynomial dan B18-06B; dipakai B18-13G agar proof invers tidak sirkular. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>G. Criterion field dari irreducibility</h3></summary>
  <p><strong>Catatan:</strong> Irreducibility adalah syarat, bukan akibat notasi akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan F[x]/(f) field iff f irreducible dan membuktikan arah reducible serta inverse via gcd.</p>
  <h4>Poin bahasan</h4>
  <p>• Reducible obstruction; • Bézout polynomial; • Invers kelas.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk F field dan deg f≥1, f irreducible iff quotient field.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika[g]≠0, gcd(f,g)=1 untuk f irreducible; Bézout uf+vg=1 memberi[v] inverse[g].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x]/(x²+1), inverse[1+x]=[1−x]/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Lemma kombinasi sudah dibuktikan B18-13F; proof ED/PID/UFD umum Buku19 dan adjoin Buku20.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-13D dan B18-13F Rumus &amp; prosedur; dipakai maximal B18-18D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Korespondensi substruktur melalui quotient</h2></summary>
  <p><strong>Catatan:</strong> Korespondensi dibuktikan dengan image/preimage dan containment I; ideal serta subring umum dibedakan.</p>
  <details>
  <summary><h3>A. Mengangkat ideal dari quotient</h3></summary>
  <p><strong>Catatan:</strong> Ideal quotient mengangkat ke ideal di atas kernel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan π⁻¹(Jbar) ideal R yang selalu memuat I.</p>
  <h4>Poin bahasan</h4>
  <p>• Preimage ideal; • Kernel inclusion; • Arah lift.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π:R→R/I, Jbar ideal R/I; lift J=π⁻¹(Jbar) memuat I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan preimage ideal dan0∈Jbar; tunjukkan i dipetakan nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z→Z12, lift ideal{0,4,8} ialah4Z.</p>
  <h4>Batas Cakupan</h4>
  <p>I ideal dua sisi; tidak memerlukan commutative.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-03E dan B18-10B; dipakai B18-14C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan ideal pemuat I</h3></summary>
  <p><strong>Catatan:</strong> Containment menentukan arah quotient internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan J/I ideal R/I bila I⊆J ideal R.</p>
  <h4>Poin bahasan</h4>
  <p>• Image projection; • Multiplier kelas; • Syarat containment.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>J/I={j+I:j∈J}; karena π onto, ini ideal R/I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan image ideal onto; jelaskan mengapa notation J/I memerlukan I⊆J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,12Z⊆4Z;4Z/12Z ideal Z12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis J/I sebagai quotient bila inclusion salah.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-03D dan B18-14A; dipakai B18-14C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Dua operasi saling invers</h3></summary>
  <p><strong>Catatan:</strong> Bijeksi korespondensi memiliki dua gerbang eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan lift lalu turun serta turun lalu lift mengembalikan ideal asal.</p>
  <h4>Poin bahasan</h4>
  <p>• Onto π; • Equality kelas; • Dua equality set.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π⁻¹(J/I)=J bila I⊆J, dan π(π⁻¹(Jbar))=Jbar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk equality pertama gunakan r−j∈I⊆J; kedua gunakan onto.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftarkan ideal Z12 melalui divisor1,2,3,4,6,12 dari ideal Z di atas12Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim arbitrary image/preimage invers tanpa hipotesis onto/containment.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-14A, B18-14B dan B18-08A; dipakai B18-14D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Inklusi dan maximal di atas kernel</h3></summary>
  <p><strong>Catatan:</strong> Korespondensi menjaga arah inklusi, bukan membalikkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan correspondence melestarikan inclusion dan posisi maximal di atas I.</p>
  <h4>Poin bahasan</h4>
  <p>• Inklusi dua arah; • Properness; • Tidak ada ideal antara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk I⊆J⊆K, J/I⊆K/I; ideal maximal J di R dengan I⊆J turun maximal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bijeksi ideal dan preservation inclusion untuk memindahkan intermediate ideal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z12, ideal kelipatan2 dan3 maximal; lift ke2Z,3Z.</p>
  <h4>Batas Cakupan</h4>
  <p>R komutatif ber-1 untuk istilah maximal quotient field berikutnya; proof order bersifat umum.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-14C dan definisi inclusion; dipakai B18-18B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Subring pemuat ideal</h3></summary>
  <p><strong>Catatan:</strong> Versi subring harus konsisten dengan konvensi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan versi correspondence subring umum serta menjelaskan containment kernel tetap perlu.</p>
  <h4>Poin bahasan</h4>
  <p>• Subring lift; • Image subring; • Dua invers.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subring S⊆R dengan I⊆S berkorespondensi dengan subring S/I di R/I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi dua equality set memakai closure selisih; satuan ambient bukan syarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z→Z6, lift subring{0,2,4} ialah2Z, subring umum bukan unital Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaksakan semua subring unital; jika memilih unital harus dibatasi kedua sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab correspondence dengan versi subring umum, memakai B18-03A, B18-03B dan B17-04F. Proof theorem kedua berikutnya dibangun langsung dari projection, bukan mengasumsikan versi ini sebagai lemma wajib. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Teorema isomorfisme kedua</h2></summary>
  <p><strong>Catatan:</strong> Pembatasan proyeksi ke subring membangun isomorfisme tanpa menganggap subring itu ideal ambient.</p>
  <details>
  <summary><h3>A. Membangun subring S+I</h3></summary>
  <p><strong>Catatan:</strong> Ideal menyerap suku silang yang subring tidak kuasai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan S+I subring ketika S subring R dan I ideal dua sisi.</p>
  <h4>Poin bahasan</h4>
  <p>• Selisih; • Ekspansi product; • Empat suku.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S+I={s+i:s∈S,i∈I}; product(s+i)(t+j)=st+sj+it+ij.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan st∈S dan tiga suku lain∈I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam Z, S=4Z,I=6Z, maka S+I=2Z.</p>
  <h4>Batas Cakupan</h4>
  <p>S tidak perlu ideal untuk proof umum; tidak menuntut satuan bersama.</p>
  <h4>Keterkaitan</h4>
  <p>Closure internal S memakai criterion B17-15A; absorpsi I dari B18-04A menangani tiga suku silang. Hasil S+I menyediakan domain target pembatasan projection B18-15C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>B. Irisan S dengan I sebagai ideal S</h3></summary>
  <p><strong>Catatan:</strong> Irisan ideal dengan subring memerlukan label ambient.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan S∩I ideal di S, bukan otomatis ideal di seluruh R.</p>
  <h4>Poin bahasan</h4>
  <p>• Subgroup intersection; • Multiplier S; • Ambient berubah.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk s∈S,a∈S∩I, sa,as∈S∩I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan closure S dan absorpsi I secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R=M2(Q),S=D2(Q),I=R, hasil S∩I=S bukan ideal R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah ambient ideal secara diam-diam.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04A dan B18-07A; dipakai B18-15C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>C. Peta pembatasan proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Onto diperoleh dari menghapus komponen ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kernel serta image θ:S→(S+I)/I,s↦s+I.</p>
  <h4>Poin bahasan</h4>
  <p>• Well-defined target; • Kernel intersection; • Onto; • Menghapus komponen ideal pada target kelas.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>kerθ=S∩I; setiap(s+i)+I=s+I, jadi θ onto.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa operasi dengan restriction π; hitung kernel dan wakil target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S=4Z,I=6Z, kernel12Z dan target2Z/6Z.</p>
  <h4>Batas Cakupan</h4>
  <p>I ideal S+I; S ring umum, mungkin tanpa1.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-10A, B18-10B dan B18-15A, B18-15B; dipakai B18-15D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>D. Isomorfisme quotient pembatasan</h3></summary>
  <p><strong>Catatan:</strong> Theorem kedua adalah aplikasi peta konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan S/(S∩I)≅(S+I)/I memakai theorem pertama pada map yang sudah diperiksa.</p>
  <h4>Poin bahasan</h4>
  <p>• Domain kernel; • Target image penuh; • Formula kelas.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η(s+(S∩I))=s+I adalah isomorfisme ring.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan B18-11D lalu sebut tipe input dan output; jangan melompati kernel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tulis4Z/12Z≅2Z/6Z dari contoh sebelumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim kedua ring ber-1 ambient; identity internal tidak dibutuhkan theorem umum.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-15C dan B18-11D; dipakai B18-15E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>E. Contoh unital yang tidak mengasumsikan ideal S</h3></summary>
  <p><strong>Catatan:</strong> Subring cukup pada sisi theorem kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan R=Z[x],S=Z,I=(x) untuk memperoleh isomorfisme dengan menghitung irisan nol.</p>
  <h4>Poin bahasan</h4>
  <p>• Subring konstanta; • Irisan nol; • Image quotient.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S∩I={0},S+I=Z[x]; Z/0≅Z[x]/(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan konstanta dan kelipatan x untuk membuktikan S+I=R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa S=Z bukan ideal Z[x] walau theorem tetap berlaku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang kernel evaluasi sebagai proof baru; fokus peran subring bukan ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-06D dan B18-15D; menyiapkan theorem ketiga B18-16A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Teorema isomorfisme ketiga</h2></summary>
  <p><strong>Catatan:</strong> Dua tahap quotient dibandingkan dengan satu tahap melalui peta kelas ke kelas dengan rantai ideal yang eksplisit.</p>
  <details>
  <summary><h3>A. Rantai ideal dan target peta</h3></summary>
  <p><strong>Catatan:</strong> Quotient bertingkat mempunyai arah rantai tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan J⊆I◁R sebelum menulis map R/J→R/I.</p>
  <h4>Poin bahasan</h4>
  <p>• Containment; • Dua quotient sah; • Arah map.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>J,I ideal dua sisi R,J⊆I; θ(r+J)=r+I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jika r−s∈J maka r−s∈I; arah inclusion penting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,12Z⊆4Z; map Z12→Z4 sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan memakai I⊆J untuk map yang sama; ring boleh noncommutative.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-08A dan B18-10C; dipakai B18-16B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>B. Kernel quotient-ke-quotient</h3></summary>
  <p><strong>Catatan:</strong> Kernel pada tahap kedua berisi kelas tahap pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kerθ=I/J sebagai ideal di R/J.</p>
  <h4>Poin bahasan</h4>
  <p>• Nol target; • Membership I; • Tipe quotient.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θ(r+J)=0 iff r∈I; kerθ={i+J:i∈I}=I/J.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua containment dan sebut bahwa I/J ideal R/J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z12→Z4, kernel{[0],[4],[8]}.</p>
  <h4>Batas Cakupan</h4>
  <p>I/J subset R/J, bukan subset R tanpa kelas.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-16A dan B18-14B; dipakai B18-16C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>C. Isomorfisme quotient dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Dua quotient diringkas hanya setelah tipe kernel benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan(R/J)/(I/J)≅R/I dari map onto serta kernel yang dihitung.</p>
  <h4>Poin bahasan</h4>
  <p>• Surjektivitas; • Theorem pertama; • Rumus kelas ganda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η((r+J)+(I/J))=r+I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih wakil target untuk onto; gunakan first iso dan kernel B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tulis(Z/12Z)/{[0],[4],[8]}≅Z/4Z.</p>
  <h4>Batas Cakupan</h4>
  <p>R ring umum; notasi kelas ganda dijaga, tidak diganti dengan r begitu saja.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-16A, B18-16B dan B18-11D; dipakai B18-16D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>D. Sertifikat ukuran dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Kecocokan ukuran hanya pemeriksaan pendamping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil theorem ketiga pada ring finite dengan dua cara menghitung kelas.</p>
  <h4>Poin bahasan</h4>
  <p>• Ukuran tahap pertama; • Ukuran ideal quotient; • Ukuran akhir; • Batas bahwa equality ukuran bukan isomorfisme.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk R finite, card((R/J)/(I/J))=card R/card I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan card(R/J)=card R/card J dan card(I/J)=card I/card J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R=Z24,J={0,12},I={0,4,8,12,16,20}; hitung12,3,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Finite wajib; ukuran cocok bukan proof isomorfisme ring.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-08D dan B18-16C; dipakai validasi CRT B18-19F. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan pembalikan rantai</h3></summary>
  <p><strong>Catatan:</strong> Dua ideal dapat tak terbanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak penulisan I/J jika J bukan subset I melalui kelas yang tidak berada dalam I.</p>
  <h4>Poin bahasan</h4>
  <p>• Subset wajib; • Wakil keluar; • Perbaikan rantai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Quotient grup I/J memerlukan J≤(I,+); untuk ring gunakan ideal yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil R=Z,I=6Z,J=4Z;4∈J tetapi4∉I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: perbaiki memakai J=12Z dan tulis map quotient yang sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menganggap semua ideal otomatis terbanding; inclusion perlu dibuktikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab quotient bertingkat melalui latihan mandiri arah containment, memakai B18-16A dan B18-08A; teori kisi ideal lanjut tetap di Buku24. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Ideal prima dan quotient domain</h2></summary>
  <p><strong>Catatan:</strong> Karakterisasi prima memakai ring komutatif ber-1 nonnol dan ideal proper, bukan sekadar nama bilangan prima.</p>
  <details>
  <summary><h3>A. Definisi ideal prima proper</h3></summary>
  <p><strong>Catatan:</strong> Properness bukan tambahan opsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji implikasi ab∈P⇒a∈P atau b∈P sekaligus properness.</p>
  <h4>Poin bahasan</h4>
  <p>• Proper; • Kuantor pasangan; • Batas noncommutative.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R komutatif ber-1 nonnol; P ideal prima iff P≠R dan untuk semua a,b,ab∈P⇒a∈P atau b∈P.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan gerbang ideal, proper, lalu implication product.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z, uji(5) dan tolak(6) dengan2·3∈(6).</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi prime noncommutative tidak dibuka; P=R selalu dikeluarkan.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04A, B18-04C dan B17-06A; dipakai B18-17B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Prima iff quotient tanpa nol-pembagi</h3></summary>
  <p><strong>Catatan:</strong> Satu terjemahan kelas memberi kedua arah theorem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan P prima iff R/P domain dengan menerjemahkan product kelas nol.</p>
  <h4>Poin bahasan</h4>
  <p>• Proper quotient nonnol; • Product nol; • Dua arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk R komutatif ber-1,P proper, P prima iff R/P integral domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>[a][b]=0 iff ab∈P; [a]=0 iff a∈P; gunakan kedua definisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan Z/(5) dengan Z/(6) dan tulis saksi kelas untuk kegagalan.</p>
  <h4>Batas Cakupan</h4>
  <p>R komutatif ber-1 nonnol dan P ideal proper; domain berarti komutatif ber-1 nonnol tanpa nol-pembagi. Definisi ini mengikat Buku19; pengembangan ED/PID/UFD dan teori faktorisasi tetap milik Buku19.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-09E dan B18-17A; dipakai B18-18C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Ideal nol dan nilpoten quotient</h3></summary>
  <p><strong>Catatan:</strong> Nilpoten quotient adalah saksi kegagalan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan ideal nol prima dengan ambient domain serta menolak prima saat quotient punya nilpoten nonzero.</p>
  <h4>Poin bahasan</h4>
  <p>• Ideal nol; • Pangkat nilpoten; • Product nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika R domain maka(0) prima; domain tak punya unsur nilpoten nonzero.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika a^n=0 dan n minimum lebih dari 1, a·a^(n−1)=0 memberi dua nonzero.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x],(x²) tidak prima karena[x]≠0 tetapi[x]²=0.</p>
  <h4>Batas Cakupan</h4>
  <p>Ring komutatif ber-1; tidak membahas radical ideal atau nilradical.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan mandiri mengenali nilpoten quotient sebagai saksi gagal prima, memakai B17-07A dan B18-13E. Criterion maksimal polynomial berikutnya mempunyai proof field sendiri. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Prima tak selalu maximal</h3></summary>
  <p><strong>Catatan:</strong> Domain dan field menghasilkan tingkat ideal berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan(0) prima di Z dari maximal dengan intermediate ideal dan quotient yang bukan field.</p>
  <h4>Poin bahasan</h4>
  <p>• Domain Z; • Ideal antara; • Unit quotient.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z/(0)≅Z domain bukan field;(0)⊊(2)⊊Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan primality dengan product integer dan tolak maximal lewat inclusion strict.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: bandingkan(0) di field Q yang justru maximal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyimpulkan prima iff maximal di semua ring; finite quotient khusus nanti.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04C dan B18-17B; dipakai B18-18C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Mengangkat dan menurunkan prima</h3></summary>
  <p><strong>Catatan:</strong> Prima dapat ditelusuri lewat quotient yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan P/I prima R/I tepat ketika P prima R dengan I⊆P proper.</p>
  <h4>Poin bahasan</h4>
  <p>• Containment; • Product kelas; • Properness turun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R komutatif ber-1, I⊆P⊊R; P/I prima di R/I iff P prima di R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan product dua kelas masuk P/I lalu gunakan correspondence.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z12, ideal kelipatan2 dan3 prima karena lift2Z,3Z prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengganti prime dengan maximal sebelum theorem berikut; R/I bisa punya nol-pembagi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab prima melalui latihan mandiri lift dan turun, memakai B18-14C dan B18-17A. Contoh maksimal polynomial B18-18D memakai criterion field, bukan hasil lift ini. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Ideal maksimal dan quotient field</h2></summary>
  <p><strong>Catatan:</strong> Maximality dipindahkan ke keberadaan invers di quotient; arah sebaliknya memakai ideal antara yang memuat elemen baru.</p>
  <details>
  <summary><h3>A. Definisi maksimal dan ideal antara</h3></summary>
  <p><strong>Catatan:</strong> Maksimal tidak berarti satu ideal terbesar tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji maximality dengan meniadakan proper intermediate ideal, bukan membandingkan ukuran unsur.</p>
  <h4>Poin bahasan</h4>
  <p>• Proper ideal; • Inclusion strict; • Ideal antara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M maximal iff M≠R dan M⊆J⊆R ideal mengakibatkan J=M atau J=R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan semua kemungkinan J pada contoh kecil; jelaskan inclusion bukan urutan bilangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,(5) maximal; (4) bukan karena(4)⊊(2)⊊Z.</p>
  <h4>Batas Cakupan</h4>
  <p>R komutatif ber-1 nonnol untuk rangkaian theorem ini.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-04C, B18-04F dan inclusion himpunan; dipakai B18-18B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>B. Maksimal iff quotient field</h3></summary>
  <p><strong>Catatan:</strong> Inverse quotient muncul dari kombinasi yang menghasilkan satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua arah dengan ideal M+(a) dan invers kelas nonzero.</p>
  <h4>Poin bahasan</h4>
  <p>• Menambah elemen luar; • Menghasilkan satuan; • Menarik ideal antara; • Properness menjamin kelas nonzero berbeda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R komutatif ber-1 nonnol; M maximal iff R/M field.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika a∉M, M+(a)=R memberi1=m+ba. Baliknya inverse[a] memaksa ideal antara memuat1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z/(5), inverse[2]=[3] sesuai1=−5+3·2.</p>
  <h4>Batas Cakupan</h4>
  <p>M proper; tidak menggunakan theorem existence maximal ideal umum.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-06A, B18-04C dan B18-09E; dipakai B18-18C, B18-18D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>C. Maksimal selalu prima</h3></summary>
  <p><strong>Catatan:</strong> Arah balik memerlukan hipotesis tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan implication dari field⇒domain dan membatasi converse pada quotient finite.</p>
  <h4>Poin bahasan</h4>
  <p>• Field tanpa nol-pembagi; • Dua theorem; • Finite converse.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M maximal⇒M prima. Jika R/P finite dan P prima, quotient finite domain adalah field sehingga P maximal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai karakterisasi; finite domain proof melalui peta perkalian dirujuk Buku19 atau B17-09E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z, ideal nonzero prima maximal; ideal0 prima tetapi tidak maximal.</p>
  <h4>Batas Cakupan</h4>
  <p>Comm R ber-1; untuk finite converse wajib quotient finite, bukan hanya P finite.</p>
  <h4>Keterkaitan</h4>
  <p>Rangkai B18-17B dan B18-18B; B17-09E memberi langkah finite domain menjadi field. Tandingan B18-17D membatasi converse tanpa syarat finite, sebelum contoh polynomial B18-18D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>D. Ideal polynomial dari modulus irreducible</h3></summary>
  <p><strong>Catatan:</strong> Field koefisien harus tetap tertulis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan criterion quotient field untuk membuktikan(f) maximal di F[x].</p>
  <h4>Poin bahasan</h4>
  <p>• Irreducible; • Quotient field; • Proper modulus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F field,deg f≥1; (f) maximal iff f irreducible.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan B18-13G dan maximal-field; jangan ulang algoritme faktorisasi dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x],(x²+1) maximal; di R[x], bukan karena faktor linear.</p>
  <h4>Batas Cakupan</h4>
  <p>Irreducibility bergantung field koefisien; adjoin akar umum Buku20.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-13G dan B18-18B; menyiapkan ekstensi Buku20. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
  <details>
  <summary><h3>E. Maksimal sebagai ideal bukan subring</h3></summary>
  <p><strong>Catatan:</strong> Hipotesis komutatif melindungi criterion field.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa ideal dua sisi maximal M2(Q) tidak memenuhi criterion quotient field komutatif.</p>
  <h4>Poin bahasan</h4>
  <p>• Maximal dua sisi; • Ring noncommutative; • Batas theorem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M2(Q) mempunyai hanya ideal dua sisi0 danR;0 maximal dua sisi tetapi quotient M2(Q) bukan field.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan proof B18-05E lalu unsur singular untuk menolak field.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa ini bukan contradiction theorem maximal-field yang mensyaratkan commutative.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simple Artinian classification; tidak menyamakan maximal subring dengan maximal ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Bandingkan B18-05B tentang ideal kanan dengan B18-05E tentang ideal dua sisi M2(Q); keduanya menunjukkan jenis ideal tidak dapat dipertukarkan. B17-10E menolak quotient sebagai field dan menguji hipotesis commutative B18-18B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.4 (Ideals).</p>
  </details>
</details>
<details>
<summary><h2>Bab 19: Teorema sisa Cina sebagai isomorfisme ring</h2></summary>
  <p><strong>Catatan:</strong> Fokus pada map quotient dan dekomposisi struktural; algoritme congruence elementer tetap prasyarat Teori Bilangan.</p>
  <details>
  <summary><h3>A. Comaximal melalui kombinasi satuan</h3></summary>
  <p><strong>Catatan:</strong> Comaximal adalah equality ideal, bukan sekadar berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan I+J=R lewat witness u+v=1 dan menggunakannya untuk memisahkan dua koordinat.</p>
  <h4>Poin bahasan</h4>
  <p>• Jumlah ideal; • Witness satuan; • Proper faktor.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I,J ideal dalam R komutatif ber-1; comaximal iff ada u∈I,v∈J dengan u+v=1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan criterion ideal memuat1 pada I+J; jelaskan peran witness.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,(3)+(5)=Z karena2·3−5=1; (4)+(6) bukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Dua ideal; generalisasi banyak faktor dibatasi unit terakhir.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-07B dan B18-04C; dipakai B18-19C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>B. Map dua reduksi dan kernel</h3></summary>
  <p><strong>Catatan:</strong> Kernel dihitung sebelum klaim surjektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan θ:R→R/I×R/J homomorfisme dengan kernel I∩J.</p>
  <h4>Poin bahasan</h4>
  <p>• Dua projection; • Product target; • Kernel intersection.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θ(r)=(r+I,r+J); kerθ=I∩J.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua operasi koordinat; θr=0 iff r∈I dan r∈J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z→Z3×Z5, kernel15Z.</p>
  <h4>Batas Cakupan</h4>
  <p>I,J dua sisi cukup untuk map/kernel; comaximal baru diperlukan onto.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-12A, B18-10A dan B18-07A; dipakai B18-19C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>C. Onto dari witness comaximal</h3></summary>
  <p><strong>Catatan:</strong> Witness satuan menghasilkan formula preimage.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun preimage(a+I,b+J) dengan r=av+bu saat u+v=1.</p>
  <h4>Poin bahasan</h4>
  <p>• Memilih witness; • Pemeriksaan koordinat; • Onto eksplisit.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>u∈I,v∈J,u+v=1; r=av+bu memenuhi r≡a mod I,r≡b mod J.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan a dan b secara terpisah, gunakan v−1=−u dan u−1=−v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mod3,5, pilih u=6,v=−5 dan target(2,4); r=14 cocok.</p>
  <h4>Batas Cakupan</h4>
  <p>R komutatif ber-1; r tidak unik literal, hanya kelas modulo kernel.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-19A, B18-19B dan B17-03B; dipakai B18-19D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>D. Isomorfisme quotient ke produk</h3></summary>
  <p><strong>Catatan:</strong> Isomorfisme mempertahankan kedua operasi, bukan hanya pasangan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan R/(I∩J)≅R/I×R/J dan mengganti intersection dengan IJ hanya saat sah.</p>
  <h4>Poin bahasan</h4>
  <p>• Kernel; • Onto; • Product ideal.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I+J=R, first iso memberi R/(I∩J)≅R/I×R/J; comm R memberi I∩J=IJ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai map, kernel dan onto, lalu sebut formula kelas [r]↦([r]_I,[r]_J).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tulis Z/15Z≅Z3×Z5; tunjukkan kedua faktor field tetapi produknya bukan field.</p>
  <h4>Batas Cakupan</h4>
  <p>R comm ber-1, I,J comaximal; tidak menghapus syarat dengan alasan ukuran cocok.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B18-11D, B18-07E dan B18-19C; dipakai B18-19F. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>E. Jika comaximal gagal</h3></summary>
  <p><strong>Catatan:</strong> Gagal onto mengubah target theorem menjadi image proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung image dua reduksi mod4,6 dan menunjukkan pasangan incompatible.</p>
  <h4>Poin bahasan</h4>
  <p>• Syarat paritas; • Kernel lcm; • Image proper.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θ:Z→Z4×Z6 mempunyai image pasangan residu berparitas sama; kernel12Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kebutuhan dari parity; cukup selesaikan congruence atau enumerasi12 kelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target(0,1) tidak tercapai; image12 unsur, target24.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim Z24≅Z4×Z6; pasangan modulus tidak coprime.</p>
  <h4>Keterkaitan</h4>
  <p>Uji mandiri kegagalan onto memakai B18-19B dan congruence integer. Bandingkan dengan syarat theorem B18-19D; tidak diklaim sebagai lemma theorem yang sudah mendahuluinya. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>F. Idempoten koordinat dari CRT</h3></summary>
  <p><strong>Catatan:</strong> Isomorfisme menjelaskan pola idempoten aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengangkat(1,0),(0,1) menjadi idempoten Z15 dan memeriksa product silang nol.</p>
  <h4>Poin bahasan</h4>
  <p>• Inverse map; • Dua idempoten; • Orthogonality.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di Z15,e=10 menuju(1,0),f=6 menuju(0,1); e+f=1,ef=0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari preimage dua coordinate units; periksa e²=e,f²=f di ring awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung10²=10 dan6²=6 mod15; jelaskan product ring memiliki nol-pembagi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dekomposisi dua faktor; tidak memperluas ke primitive idempotents teori lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Alat: B17-07D, B17-12C dan B18-19D; dipakai struktur finite examples Buku22. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
  <details>
  <summary><h3>G. Banyak faktor dan titik evaluasi berbeda</h3></summary>
  <p><strong>Catatan:</strong> Faktor berbeda bukan irreducible modulus tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan CRT finite untuk ideal pairwise comaximal dan mengilustrasikannya pada faktor linear berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>• Pairwise condition; • Induksi; • Evaluasi polynomial; • Witness dari comaximalitas berpasangan; • Intersection comaximal sebagai gerbang induksi.-S03.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I1,…,In pairwise comaximal di comm R ber-1, R/∩I_k≅∏R/I_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap k kurang dari n, comaximalitas I_k+I_n=R memberi u_k∈I_k dan v_k∈I_n dengan u_k+v_k=1, sehingga u_k≡1 mod I_n. Produk e=∏_(k kurang dari n)u_k berada di ∩_(k kurang dari n)I_k dan kongruen1 mod I_n; maka e+(1−e)=1 membuktikan intersection itu comaximal dengan I_n dan mengesahkan langkah induksi dari dua faktor. Untuk ideal linear berbeda, selisih konstanta nonzero memberi witness setelah dinormalisasi oleh inversnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F5[x], modulus x(x−1) memberi quotient≅F5×F5 melalui dua evaluasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Cukup proof induksi finite dan dua titik; tidak mengajar kode interpolasi/aplikasi kripto.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: B18-12D untuk evaluasi pada titik berbeda dan B18-19D untuk CRT dua faktor. B18-12E memberi tandingan bila titik berimpit; konstruksi field irreducible tetap Buku20/22. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 16 "Rings", §16.3 (Ring Homomorphisms).</p>
  </details>
</details>
