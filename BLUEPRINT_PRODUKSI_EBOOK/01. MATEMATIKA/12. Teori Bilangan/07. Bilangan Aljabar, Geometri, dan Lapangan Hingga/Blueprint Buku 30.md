<h1>Gelanggang Bilangan dan Kegagalan Faktorisasi Unik</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> bilangan aljabar, gelanggang bilangan bulat aljabar, kegagalan faktorisasi unik (distingsi tak tereduksi dan prima), serta pengukuran kegagalannya melalui faktorisasi ideal, grup kelas ideal, bilangan kelas, dan batas Minkowski; fondasi teori gelanggang komutatif dan domain Dedekind umum berada di cabang Aljabar Buku 24–25, kajian bilangan Gauss Z[i] berada di Buku 29, studi mendalam lapangan bilangan kuadrat beserta grup unit dan normanya berada di Buku 31, teori bilangan atas polinomial dan lapangan hingga berada di Buku 32, serta geometri bilangan dan titik kisi secara menyeluruh berada di Buku 33.</p>

<p><strong>Daftar Pustaka Terverifikasi:</strong> (1) Stewart, I. &amp; Tall, D. (2015). <em>Algebraic Number Theory and Fermat's Last Theorem</em> (ed. ke-4). CRC Press / Taylor &amp; Francis. ISBN 978-1-4987-3839-2. (2) Marcus, D. A. (2018). <em>Number Fields</em> (ed. ke-2). Springer International Publishing. ISBN 978-3-319-90233-3. (3) Ireland, K. &amp; Rosen, M. (1990). <em>A Classical Introduction to Modern Number Theory</em> (ed. ke-2). Springer-Verlag New York. ISBN 978-1-4419-3094-1. (4) Hardy, G. H. &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (ed. ke-6, ed. D. R. Heath-Brown, J. H. Silverman, &amp; A. Wiles). Oxford University Press. ISBN 978-0-19-921986-5.</p>

<details>
<summary><h2>Bab 1: Bilangan Aljabar dan Bilangan Bulat Aljabar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun fondasi umum teori bilangan aljabar: definisi bilangan aljabar, polinomial minimal, serta bilangan bulat aljabar (akar polinomial monik berkoefisien bulat) yang membentuk gelanggang O_K.</p>

  <details>
  <summary><h3>A. Definisi bilangan aljabar dan polinomial minimal atas Q</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan bilangan aljabar sebagai akar polinomial tak nol di Q[x] dan menunjukkan keunikan polinomial minimal monik tak tereduksinya.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan polinomial minimal dan derajat suatu bilangan aljabar sederhana seperti √2 + √3 atau ζ_3.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan bilangan aljabar vs transendental (e, π); derajat extension deg(α) = deg(m_α); sifat ketunggalan m_α(x) ∈ Q[x] (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>α ∈ C bersifat aljabar atas Q ⇔ ∃ f(x) ∈ Q[x], f ≠ 0, f(α) = 0; polinomial minimal m_α(x) bersifat monik, tak tereduksi atas Q, dan berderajat minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Susun persamaan polinomial yang menghilangkan akar; (2) Jadikan koefisien utama 1; (3) Buktikan tak tereduksi atas Q (misalnya memakai kriteria Eisenstein atau uji akar rasional).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk α = √2 + √3: α² = 5 + 2√6 ⇒ (α² − 5)² = 24 ⇒ α⁴ − 10α² + 1 = 0 (berderajat 4, tak tereduksi atas Q). Untuk α = (−1 + i√3)/2: m_α(x) = x² + x + 1. Latihan: tentukan polinomial minimal dari √5 − 1 dan (1 + √−7)/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori ekstensi lapangan Galois umum dari cabang Aljabar Buku 22–23.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk menuju definisi bilangan bulat aljabar di Subbab 1B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap polinomial yang memiliki α sebagai akar otomatis adalah polinomial minimalnya.</p>

  </details>

  <details>
  <summary><h3>B. Bilangan bulat aljabar dan syarat monik di Z[x]</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan bilangan bulat aljabar sebagai akar polinomial monik berkoefisien di Z serta membuktikan irisan himpunan bilangan bulat aljabar dengan Q tepat adalah Z.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji apakah suatu bilangan kuadrat atau pecahan aljabar termasuk bilangan bulat aljabar.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi monik berkoefisien bulat; bukti A ∩ Q = Z menggunakan teorema akar rasional (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>α ∈ A (bilangan bulat aljabar) ⇔ ∃ f(x) ∈ Z[x] monik dengan f(α) = 0; berlaku ekuivalensi α ∈ A ⇔ m_α(x) ∈ Z[x].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) Cari polinomial minimal monik m_α(x) atas Q; (2) Periksa apakah seluruh koefisiennya berada di Z (tidak ada penyebut selain 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji α = (1 + √5)/2: m_α(x) = x² − x − 1 ∈ Z[x] ⇒ bulat aljabar! Uji β = (1 + √3)/2: m_β(x) = x² − x − 1/2 ∉ Z[x] ⇒ bukan bulat aljabar! Uji γ = 1/2: m_γ(x) = x − 1/2 ∉ Z[x] ⇒ bukan bulat aljabar. Latihan: uji (1 + √−3)/2 dan (1 + √−5)/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membatasi hanya pada kasus kuadrat; syarat berlaku untuk derajat sebarang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas intuisi bilangan bulat biasa Z dan bilangan Gauss Z[i] (Buku 29).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap bilangan bulat aljabar tidak boleh memuat pecahan 1/2 (padahal (1+√5)/2 bulat aljabar!).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa himpunan bilangan bulat aljabar membentuk gelanggang</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan secara konseptual bukti non-trivial bahwa jumlah dan hasil kali dua bilangan bulat aljabar tetap merupakan bilangan bulat aljabar.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerapkan karakterisasi subgrup aditif berhingga untuk membuktikan α + β dan αβ bulat aljabar.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema ekuivalensi: α bulat aljabar ⇔ terdapat subgrup aditif M ≠ 0 di C yang dibangun secara berhingga dengan αM ⊆ M; pembuktian ketertutupan A (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika αM ⊆ M dan βN ⊆ N, maka pada MN = ⟨m_i n_j⟩ berlaku (α + β)MN ⊆ MN dan (αβ)MN ⊆ MN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi praktis tanpa matriks besar: gunakan basis bersama {1, α, ..., α^{m−1}} · {1, β, ..., β^{n−1}} untuk membangun sistem homogen dan determinan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena √2 (x²−2=0) dan √3 (x²−3=0) bulat aljabar, maka √2 + √3 pasti bulat aljabar — terbukti langsung oleh m(x) = x⁴ − 10x² + 1 ∈ Z[x]! Latihan: verifikasi bahwa ω = (1+√5)/2 dan i = √−1 menghasilkan ω + i sebagai bilangan bulat aljabar.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti teknis lemma Nakayama atau determinan umum disimpan pada cabang Aljabar Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin gelanggang bilangan O_K = A ∩ K benar-benar tertutup terhadap penjumlahan dan perkalian.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan ketertutupan A dengan menjumlahkan koefisien polinomial minimal secara langsung.</p>

  </details>

  <details>
  <summary><h3>D. Lapangan bilangan K dan gelanggang bilangan O_K</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan lapangan bilangan aljabar K (ekstensi berhingga atas Q) dan gelanggang bilangan bulat aljabarnya O_K = K ∩ A.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan antara ordo non-maksimal seperti Z[√−3] dan gelanggang bilangan penuh O_K = Z[(1+√−3)/2].</p>

  <h4>Poin bahasan</h4>
  <p>Definisi K = Q(θ) dengan [K : Q] = n; definisi O_K = K ∩ A; fakta bahwa setiap α ∈ K dapat ditulis sebagai β/m dengan β ∈ O_K dan m ∈ Z_+ (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>O_K = K ∩ A; lapangan pecahan Frac(O_K) = K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah Z[√d] hanya berupa subgelanggang (ordo) di dalam O_K atau sudah sama persis dengan O_K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk K = Q(√−3): O_K = Z[(1+√−3)/2] = Z[ζ_3] (bilangan Eisenstein), sedangkan Z[√−3] adalah subgelanggang sejati berindeks 2 di dalamnya! Untuk K = Q(√−5): karena −5 ≡ 3 (mod 4), O_K tepat adalah Z[√−5]. Latihan: tentukan O_K untuk K = Q(√−7) dan K = Q(√−6).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam unit dan basis lapangan kuadrat khusus menjadi milik Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan objek utama Buku 30 (gelanggang penuh O_K) dari subgelanggang buatan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelanggang bilangan dari Q(√d) selalu sama dengan Z[√d] untuk semua d bebas kuadrat.</p>

  </details>

  <details>
  <summary><h3>E. Contoh kegagalan sifat dasar di subgelanggang non-maksimal</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan secara cepat bahwa Z[√−3] gagal menjadi domain faktorisasi unik (dan bahkan tidak tertutup integral) karena melupakan (1+√−3)/2.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa Z[√−3] gagal karena dua faktorisasi 4 = 2·2 = (1+√−3)(1−√−3).</p>

  <h4>Poin bahasan</h4>
  <p>Kontras antara Z[√−3] (bukan UFD, tidak tertutup integral) dan Z[ζ_3] (EUCLIDEAN, UFD!) (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√−3]: N(a + b√−3) = a² + 3b²; tidak ada elemen bernorma 2 sehingga 2, 1+√−3, 1−√−3 semuanya tak tereduksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa ω = (1+√−3)/2 berada di O_K = Z[ω], memenuhi ω² − ω + 1 = 0, dan memiliki norma N(ω) = 1 (unit), sehingga 1 + √−3 = 2ω dan 1 − √−3 = 2ω̄ adalah asosiasi dari 2 di O_K = Z[ω].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−3], 4 = 2·2 = (1+√−3)(1−√−3) tampak seperti kegagalan faktorisasi unik; tetapi di gelanggang penuh O_K = Z[ω], 1+√−3 = 2ω dengan ω unit sehingga kedua faktorisasi SAMA! Latihan: periksa apakah (1+√−5)/2 dapat memperbaiki kegagalan 6 = 2·3 di Z[√−5] (tidak, karena (1+√−5)/2 bukan bulat aljabar!).</p>

  <h4>Batas Cakupan</h4>
  <p>Kegagalan sejati di gelanggang penuh O_K dimulai pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi peringatan awal sebelum memasuki kegagalan faktorisasi unik sejati pada Bab 3–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kegagalan faktorisasi unik dapat disembuhkan hanya dengan menambahkan pecahan setengah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Struktur Keterbagian, Unit, Asosiasi, dan Norma</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun perkakas aritmetika dasar di dalam gelanggang bilangan O_K: fungsi norma N(α), jejak Tr(α), karakterisasi unit N(u) = ±1, dan relasi asosiasi.</p>

  <details>
  <summary><h3>A. Fungsi norma N(α) dan sifat multiplikatifnya</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan norma aljabar N_{K/Q}(α) sebagai hasil kali seluruh embedding Galois σ_i(α) dan membuktikan sifat N(αβ) = N(α)N(β).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung N(a + b√d) = a² − db² dan menggunakannya untuk membuktikan sifat keterbagian.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi norma sebagai determinan perkalian kiri oleh α; sifat N(α) ∈ Z untuk semua α ∈ O_K; sifat multiplikatif penuh (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk α ∈ K = Q(√d): N(a + b√d) = a² − db²; Tr(a + b√d) = 2a; berlaku N(αβ) = N(α)N(β).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika α | β di O_K, maka N(α) | N(β) di Z! Ini menjadi saringan tercepat untuk menguji ketaktereduksian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], N(a + b√−5) = a² + 5b². Contoh: N(2) = 4, N(3) = 9, N(1 + √−5) = 6, N(2 + √−5) = 9. Karena 2 | (1+√−5) menuntut 4 | 6 (salah!), langsung terbukti 2 ∤ (1+√−5)! Latihan: hitung N(α) dan Tr(α) untuk α = (1 + √−7)/2 dan β = 3 + 2√−2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan norma pada ekstensi derajat lebih dari 4 secara manual.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan perluasan umum norma Gauss a² + b² (Buku 29).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa N(α) = N(β) berarti α membagi β di O_K (contoh tandingan: di Z[√−5], N(3) = N(2+√−5) = 9 tetapi 3 ∤ 2+√−5).</p>

  </details>

  <details>
  <summary><h3>B. Karakterisasi unit: u ∈ O_K^× ⇔ N(u) = ±1</h3></summary>

  <p><strong>Brief:</strong> Membuktikan bahwa sebuah elemen u ∈ O_K memiliki invers perkalian di O_K jika dan hanya jika normanya bernilai +1 atau −1.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menemukan seluruh unit di gelanggang kuadrat imajiner Z[√−5] dan Z[√−6].</p>

  <h4>Poin bahasan</h4>
  <p>Arah (⇒): u v = 1 ⇒ N(u)N(v) = 1 ⇒ N(u) = ±1. Arah (⇐): bila N(u) = ±1, maka u^{−1} = ± Π_{σ≠id} σ(u) ∈ O_K (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>O_K^× = {u ∈ O_K : N(u) = ±1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk d kurang dari 0, selesaikan persamaan a² + |d|b² = 1 dalam bilangan bulat (atau untuk d ≡ 1 mod 4: (2a+b)² + |d|b² = 4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5]: a² + 5b² = 1 hanya punya solusi (a, b) = (±1, 0), sehingga unitnya hanya {±1}. Bandingkan dengan Z[i] ({±1, ±i}, Buku 29) dan Z[ω] (6 unit!). Untuk d lebih dari 0 (mis. Z[√2], unit 1+√2 ber-norma −1), unit berjumlah tak hingga (Buku 31). Latihan: tentukan seluruh grup unit dari Z[√−6] dan Z[(1+√−11)/2].</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur penuh grup unit Dirichlet pada lapangan real dibahas khusus di Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat mutlak untuk memeriksa relasi asosiasi α ~ β pada Bab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap grup unit setiap gelanggang kuadrat imajiner pasti berisi 4 elemen seperti Z[i].</p>

  </details>

  <details>
  <summary><h3>C. Relasi asosiasi dan bukti ketaktereduksian lewat norma</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan asosiasi α ~ β (α = uβ dengan u unit) serta kriteria cukup: jika |N(α)| prima maka α tak tereduksi.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa elemen dengan norma prima pasti tak tereduksi, sekaligus menunjukkan konversnya palsu.</p>

  <h4>Poin bahasan</h4>
  <p>Jika α = βγ dengan β, γ bukan unit, maka |N(α)| = |N(β)||N(γ)| dengan keduanya ≥ 2; contoh elemen tak tereduksi bernorma komposit (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>α tak tereduksi ⇔ α ≠ 0, α ∉ O_K^×, dan (α = βγ ⇒ β ∈ O_K^× ∨ γ ∈ O_K^×).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan α tak tereduksi di O_K: (1) Hitung |N(α)|; (2) Daftar semua faktor sejati m | |N(α)| dengan 1 kurang dari m kurang dari |N(α)|; (3) Buktikan persamaan |N(β)| = m tidak punya solusi di O_K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5]: N(2) = 4 (faktor sejati m = 2). Cek a² + 5b² = 2: tidak punya solusi bulat! Jadi 2 tak tereduksi meski normanya 4! Begitu pula N(3) = 9 (faktor m = 3: a² + 5b² = 3 tak bersolusi) dan N(1+√−5) = 6 (m = 2, 3 tak bersolusi). Latihan: buktikan 1 + √−6 tak tereduksi di Z[√−6].</p>

  <h4>Batas Cakupan</h4>
  <p>Ketaktereduksian tidak otomatis sama dengan keprimaan (dibahas tajam pada Bab 3).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat uji cepat yang dipakai berulang kali di Bab 3–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan α tereduksi hanya karena |N(α)| adalah bilangan komposit.</p>

  </details>

  <details>
  <summary><h3>D. Jaminan eksistensi faktorisasi menjadi elemen tak tereduksi</h3></summary>

  <p><strong>Brief:</strong> Membuktikan bahwa meskipun ketunggalan faktorisasi gagal, setiap elemen tak nol bukan unit di O_K tetap memiliki setidaknya satu faktorisasi berhingga menjadi elemen tak tereduksi.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan keberadaan faktorisasi lewat induksi kuat pada nilai mutlak norma |N(α)|.</p>

  <h4>Poin bahasan</h4>
  <p>Induksi kuat atas |N(α)| ≥ 2: bila α tak tereduksi selesai; bila α = βγ (bukan unit), maka 1 kurang dari |N(β)|, |N(γ)| kurang dari |N(α)| sehingga proses berhenti berhingga (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat Noetherian / atomik: setiap gelanggang bilangan O_K adalah domain atomik (setiap α ≠ 0, ∉ O_K^× adalah produk berhingga elemen tak tereduksi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip urutan baik pada himpunan nilai |N(α)| ∈ Z_+ untuk menjamin tidak ada rantai faktorisasi sejati tak berhingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], elemen 6 = 2·3 = (1+√−5)(1−√−5) memiliki dua faktorisasi berbeda, namun keduanya tetap berakhir dalam 2 langkah! Latihan: buktikan bahwa jika domain bulat memiliki fungsi norma N: R\{0} → Z_+ multiplikatif dengan N(u) = 1 ⇔ unit, maka setiap elemen non-unit terfaktor menjadi elemen tak tereduksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada gelanggang non-Noetherian umum seperti gelanggang semua bilangan bulat aljabar A.</p>

  <h4>Keterkaitan</h4>
  <p>Memisahkan secara tegas antara 'eksistensi faktorisasi' (selalu benar di O_K!) dan 'ketunggalan faktorisasi' (bisa gagal!).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa kegagalan UFD di Z[√−5] berarti ada elemen yang bisa difaktorkan terus-menerus tanpa berhenti.</p>

  </details>

  <details>
  <summary><h3>E. Jejak dan diskriminan dasar untuk menguji keutuhan gelanggang</h3></summary>

  <p><strong>Brief:</strong> Memperkenalkan konsep diskriminan d_K dari basis integral O_K sebagai tanda tangan geometris gelanggang bilangan.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung diskriminan lapangan kuadrat Q(√d): d jika d ≡ 1 (mod 4), dan 4d jika d ≡ 2, 3 (mod 4).</p>

  <h4>Poin bahasan</h4>
  <p>Rumus d_K = (det [σ_i(ω_j)])²; sifat penting bahwa d_K tidak bergantung pada pilihan basis integral (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk K = Q(√d) (d bebas kuadrat): d_K = d (bila d ≡ 1 mod 4); d_K = 4d (bila d ≡ 2, 3 mod 4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan basis integral {1, ω}: untuk d ≡ 1 mod 4, ω = (1+√d)/2 sehingga det = √d → d_K = d. Untuk d ≡ 2, 3 mod 4, ω = √d sehingga det = 2√d → d_K = 4d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q(√−5) memiliki d_K = −20; Q(√−3) memiliki d_K = −3; Q(√−7) memiliki d_K = −7; Q(√−6) memiliki d_K = −24. Latihan: hitung diskriminan untuk Q(√5), Q(√2), dan Q(√−19).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diskriminan relatif untuk ekstensi K/L umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter kunci batas Minkowski pada Bab 12 dan teori kelas ideal Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira diskriminan dari Q(√d) selalu bernilai 4d untuk setiap d bebas kuadrat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Elemen Tak Tereduksi versus Elemen Prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini membongkar pembedaan paling mendasar di balik kegagalan faktorisasi unik: mengapa sifat 'tak tereduksi' (irreducible) berbeda dengan sifat 'prima' (prime) di gelanggang bilangan umum.</p>

  <details>
  <summary><h3>A. Definisi formal elemen prima (Lemma Euclid) di domain integral</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan elemen prima p ∈ R melalui sifat keterbagian produk: p | ab ⇒ p | a ∨ p | b.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa setiap elemen prima di domain integral otomatis tak tereduksi.</p>

  <h4>Poin bahasan</h4>
  <p>Jika p prima dan p = ab, maka p | a atau p | b; tanpa kehilangan keumuman p | a ⇒ a = pc ⇒ p = pbc ⇒ bc = 1 ⇒ b unit (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p prima ⇔ p ≠ 0, p ∉ R^×, dan (∀ a, b ∈ R, p | ab ⇒ p | a ∨ p | b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bedakan dua istilah: 'tak tereduksi' memeriksa dekomposisi p = ab; 'prima' memeriksa keterbagian produk p | ab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z, kedua konsep identik karena identitas Bézout berlaku. Di gelanggang bilangan umum, 'prima ⇒ tak tereduksi' selalu benar, sedangkan konversnya sering gagal! Latihan: buktikan bahwa jika p prima dan p | a_1 a_2 ... a_k, maka p membagi setidaknya satu a_i.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada domain integral komutatif; tidak membahas ideal prima cincin non-komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Lemma Euclid dari Buku 02–03 ke domain integral sembarang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'irreducible' dan 'prime' seolah sinonim mutlak di luar Z.</p>

  </details>

  <details>
  <summary><h3>B. Bukti p | ab gagal: 2 tak tereduksi namun bukan prima di Z[√−5]</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan contoh klasik paling terkenal bahwa elemen 2, 3, 1+√−5, dan 1−√−5 di Z[√−5] semuanya tak tereduksi tetapi tidak satu pun bersifat prima.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan 2 tidak prima di Z[√−5] menggunakan pemeriksaan norma.</p>

  <h4>Poin bahasan</h4>
  <p>Fakta 2 | 6 = (1+√−5)(1−√−5); bukti 2 ∤ (1+√−5) dan 2 ∤ (1−√−5) dari N(2) = 4 ∤ 6 = N(1±√−5) (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√−5]: 2 | (1+√−5)(1−√−5), tetapi 2 ∤ (1+√−5) dan 2 ∤ (1−√−5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan pula bahwa 3 bukan prima: 3 | 6 = (1+√−5)(1−√−5) tetapi N(3) = 9 ∤ 6!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Demikian pula (1+√−5) bukan prima karena (1+√−5) | 6 = 2·3, sementara N(1+√−5) = 6 tidak membagi N(2) = 4 maupun N(3) = 9! Latihan: buktikan bahwa 5 dan 1+√−6 di Z[√−6] bukan prima dengan contoh serupa.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis faktorisasi ideal dari 2, 3, dan 1+√−5 baru dikerjakan penuh di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jantung penjelasan mengapa UFD runtuh pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan 2 | (1+√−5)(1−√−5) tanpa membuktikan 2 tak tereduksi terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>C. Teorema kunci: UFD ⇔ setiap elemen tak tereduksi adalah prima</h3></summary>

  <p><strong>Brief:</strong> Membuktikan karakterisasi aljabar bahwa pada domain atomik (termasuk seluruh O_K), keunikan faktorisasi setara persis dengan equivalensi 'tak tereduksi ⇔ prima'.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kedua arah teorema menggunakan penghapusan bertahap faktor prima.</p>

  <h4>Poin bahasan</h4>
  <p>Arah (⇒): bila p tak tereduksi dan p | ab, faktorkan a, b ke tak tereduksi sehingga oleh keunikan p berasosiasi dengan salah satu faktor a atau b. Arah (⇐): induksi panjang faktorisasi (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap O_K: O_K adalah UFD ⇔ (∀ α ∈ O_K, α tak tereduksi ⇒ α prima).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jadi untuk membuktikan suatu gelanggang O_K bukan UFD, cukup temukan satu saja elemen tak tereduksi yang gagal menjadi prima!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], penemuan elemen 2 (tak tereduksi tapi tak prima) langsung membuktikan Z[√−5] bukan UFD tanpa perlu memeriksa elemen lain. Latihan: gunakan teorema ini untuk membuktikan Z[√−10] bukan UFD lewat 10 = 2·5 = √−10 · (−√−10).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas domain Schreier atau domain non-atomik umum.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah pencarian dua faktorisasi menjadi uji keprimaan satu elemen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila dua faktorisasi ditemukan, otomatis gagal UFD tanpa mengecek apakah kedua faktorisasi itu saling berasosiasi.</p>

  </details>

  <details>
  <summary><h3>D. Menguji asosiasi pada dua faktorisasi berbeda</h3></summary>

  <p><strong>Brief:</strong> Melatih ketelitian untuk memastikan dua faktorisasi seperti 6 = 2·3 dan 6 = (1+√−5)(1−√−5) benar-benar tidak berasosiasi (bukan sekadar dikalikan unit).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menggunakan rasio α/β dan norma untuk membuktikan dua elemen bukan asosiasi.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan asosiasi: α ~ β ⇒ |N(α)| = |N(β)|; di Z[√−5] unit hanya {±1}, sehingga asosiasi dari 2 hanyalah 2 dan −2 (Hardy &amp; Wright, 2008).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>α ~ β ⇔ α = uβ untuk suatu u ∈ O_K^×.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: cek apakah |N(α)| ≠ |N(β)| (langsung bukan asosiasi!). Bila sama, hitung α/β dan periksa apakah berada di O_K^×.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 6 = 2·3 = (1+√−5)(1−√−5): N(2) = 4, N(3) = 9, sedangkan N(1±√−5) = 6; karena 6 berbeda dari 4 dan 9, tidak mungkin terjadi asosiasi! Bandingkan dengan 2 = (1+i)(1−i) = (−i)(1+i)² di Z[i]: keduanya adalah asosiasi karena −i unit! Latihan: buktikan 1 + √−5 dan 1 − √−5 tidak berasosiasi di Z[√−5].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menekankan kehati-hatian cek asosiasi sebelum mengklaim kegagalan UFD.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan umum yang sering terjadi saat membandingkan Z[i] (Buku 29) dan Z[√−5] (Buku 30).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 5 = (2+i)(2−i) = (1+2i)(1−2i) di Z[i] adalah kegagalan UFD (padahal 1+2i = i(2−i) adalah asosiasi!).</p>

  </details>

  <details>
  <summary><h3>E. Apakah identitas Bézout gagal bersama UFD?</h3></summary>

  <p><strong>Brief:</strong> Membuktikan bahwa jika setiap elemen tak tereduksi memiliki identitas Bézout (PID), maka gelanggang pasti UFD; dan menunjukkan kegagalan Bézout pada (2, 1+√−5).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan tidak ada x, y ∈ Z[√−5] sehingga 2x + (1+√−5)y = 1.</p>

  <h4>Poin bahasan</h4>
  <p>Jika 2x + (1+√−5)y = 1, kalikan dengan (1−√−5) menghasilkan 2[(1−√−5)x + 3y] = 1−√−5 ⇒ 2 | (1−√−5) — kontradiksi! (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PID ⇒ UFD; di Z[√−5] ideal ⟨2, 1+√−5⟩ bersifat tak utama (bukan principal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Trik pengali: bila 2x + αy = 1, kalikan dengan konjugat ᾱ sehingga 2(ᾱx + (N(α)/2)y) = ᾱ, memaksa 2 | ᾱ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], ideal I = ⟨2, 1+√−5⟩ tidak dapat ditulis sebagai ⟨γ⟩ untuk γ ∈ Z[√−5] mana pun (karena γ harus membagi 2 dan 1+√−5 sehingga γ unit, namun 1 ∉ I!). Latihan: buktikan ⟨3, 1+√−5⟩ bukan ideal utama di Z[√−5].</p>

  <h4>Batas Cakupan</h4>
  <p>Hierarki penuh ED ⊂ PID ⊂ UFD dirujuk dari cabang Aljabar Buku 24–25.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan langsung dari kegagalan UFD (Bab 4) menuju penemuan ideal Dedekind (Bab 9–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila 1 ∉ ⟨2, 1+√−5⟩ maka harus ada elemen bukan unit yang membagi keduanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Katalog Kegagalan Faktorisasi Unik di Gelanggang Kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengoleksi dan menganalisis contoh-contoh nyata kegagalan UFD pada gelanggang bilangan kuadrat imajiner maupun real (seperti Z[√−5], Z[√−6], Z[√−14], dan Z[√10]).</p>

  <details>
  <summary><h3>A. Kajian mendalam Z[√−5]: 6, 9, dan 21 memiliki faktorisasi ganda</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan bahwa kegagalan faktorisasi unik di Z[√−5] bukan kejadian langka satu angka (6 saja), tetapi berulang pada 9, 21, dan tak berhingga bilangan lainnya.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menemukan dan membuktikan dua faktorisasi tak tereduksi berbeda untuk 6, 9, dan 21 di Z[√−5].</p>

  <h4>Poin bahasan</h4>
  <p>6 = 2·3 = (1+√−5)(1−√−5); 9 = 3·3 = (2+√−5)(2−√−5); 21 = 3·7 = (1+2√−5)(1−2√−5) = (4+√−5)(4−√−5) (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Norma: N(2)=4, N(3)=9, N(7)=49, N(1±√−5)=6, N(2±√−5)=9, N(1±2√−5)=21, N(4±√−5)=21.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan 21 bahkan memiliki tiga faktorisasi tak tereduksi yang berbeda! Uji ketaktereduksian semuanya dengan memeriksa bahwa a² + 5b² = 2, 3, 7 tidak memiliki solusi bulat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi 21: 3·7 = 21; (1+2√−5)(1−2√−5) = 1 + 20 = 21; (4+√−5)(4−√−5) = 16 + 5 = 21! Semuanya ber-norma 3, 7, atau 21 dan tidak ada solusi a² + 5b² ∈ {3, 7}. Latihan: cari dua faktorisasi berbeda untuk 14 dan 46 di Z[√−5].</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan seragam atas seluruh faktorisasi ini memakai grup kelas C_2 di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi koleksi contoh konkret terkaya untuk diuji ulang pada Bab 10 (faktorisasi ideal).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya bilangan genap 6 yang gagal difaktorkan secara unik di Z[√−5].</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan pada Z[√−6] dan Z[√−10]</h3></summary>

  <p><strong>Brief:</strong> Memperlihatkan pola kegagalan identik pada d = −6 (6 = 2·3 = −(√−6)²) dan d = −10 (10 = 2·5 = −(√−10)²).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan Z[√−6] dan Z[√−10] keduanya gagal menjadi UFD.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan a² + 6b² = 2, 3 tak bersolusi; persamaan a² + 10b² = 2, 5 tak bersolusi (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√−6]: 6 = 2·3 = (−√−6)(√−6); di Z[√−10]: 10 = 2·5 = (−√−10)(√−10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Juga perhatikan 10 = 2·5 = (2+√−6)(2−√−6) di Z[√−6] dan 14 = 2·7 = (2+√−10)(2−√−10) di Z[√−10]!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−6], cek N(2±√−6) = 4 + 6 = 10; N(2) = 4, N(5) = 25; tidak ada solusi a² + 6b² ∈ {2, 5}, sehingga 2, 5, 2±√−6 semuanya tak tereduksi! Latihan: cari dua faktorisasi berbeda untuk 15 di Z[√−6] dan untuk 6 di Z[√−10].</p>

  <h4>Batas Cakupan</h4>
  <p>Status bilangan kelas h(−6) = 2 dan h(−10) = 2 baru dirangkum di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa kegagalan UFD bukan sifat aneh khusus −5 saja.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa −1 adalah unit saat membandingkan (−√−6)(√−6) = 6 dengan −6.</p>

  </details>

  <details>
  <summary><h3>C. Kegagalan UFD pada bilangan bulat kuadrat real Z[√10]</h3></summary>

  <p><strong>Brief:</strong> Menyingkirkan anggapan salah bahwa kegagalan UFD hanya terjadi pada lapangan kuadrat imajiner (d kurang dari 0) dengan membedah Z[√10].</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan 2, 3, dan 4 ± √10 tak tereduksi di Z[√10] memakai aritmetika modulo 5.</p>

  <h4>Poin bahasan</h4>
  <p>Di Z[√10], N(a + b√10) = a² − 10b²; modulo 5 diperoleh N(α) ≡ a² ∈ {0, 1, 4} (mod 5), sehingga tidak ada elemen bernorma ±2 atau ±3! (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√10]: 6 = 2 · 3 = (4 + √10)(4 − √10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Meskipun Z[√10] memiliki tak berhingga banyak unit (unit dasar 3 + √10 ber-norma −1!), hal itu tidak memulihkan UFD karena N(2)=4, N(3)=9, N(4±√10)=6 semuanya tidak berasosiasi!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek N(4+√10) = 16 − 10 = 6. Karena tak ada a² − 10b² = ±2 atau ±3 (residu kuadratik mod 5 hanya {0, 1, 4}), keempat faktor 2, 3, 4+√10, 4−√10 terbukti tak tereduksi! Latihan: buktikan Z[√15] bukan UFD menggunakan 6 = 2·3 = (√15+3)(√15−3) atau mod 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian penuh unit dasar 3 + √10 menjadi milik Buku 31 dan persamaan Pell Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa jumlah unit tak hingga tidak menjamin keunikan faktorisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyimpulkan 2 tereduksi di Z[√10] karena ada tak berhingga solusi persamaan Pell a² − 10b² = ±1.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan faktorisasi dengan panjang faktor berbeda</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan fenomena yang lebih mengejutkan lagi (terjadi bila grup kelas memiliki orde ≥ 3): satu elemen yang memiliki dua faktorisasi tak tereduksi dengan BANYAK FAKTOR berbeda!</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa di Z[√−14] (atau Z[(1+√−23)/2]), suatu elemen dapat berupa hasil kali 2 faktor sekaligus hasil kali 3 faktor.</p>

  <h4>Poin bahasan</h4>
  <p>Pada lapangan dengan grup kelas Z/3Z seperti K = Q(√−23) (O_K = Z[(1+√−23)/2]), elemen 8 = 2·2·2 = ((3+√−23)/2)·((3−√−23)/2) memiliki panjang 3 vs panjang 2! (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gelanggang setengah-faktorial (half-factorial domain): semua faktorisasi berpanjang sama ⇔ h_K ≤ 2 (Teorema Carlitz, 1960).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung norma di O_K = Z[(1+√−23)/2]: N(a + b(1+√−23)/2) = a² + ab + 6b² = ((2a+b)² + 23b²)/4. Cek apakah ada solusi bernorma 2 atau 4 selain ±2!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[(1+√−23)/2]: N(2) = 4, N((3±√−23)/2) = (9 + 23)/4 = 8! Tidak ada solusi (2a+b)² + 23b² = 8 (karena 23 lebih dari 8). Jadi 2 dan (3±√−23)/2 semuanya tak tereduksi — maka 8 = 2³ = ((3+√−23)/2)((3−√−23)/2) adalah faktorisasi panjang 3 vs panjang 2! Latihan: di Z[√−14], tunjukkan bahwa elemen 81 memiliki faktorisasi panjang 4 dan panjang 2, yaitu 81 = 3⁴ = (5 + 2√−14)(5 − 2√−14).</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Carlitz (h_K ≤ 2 ⇔ half-factorial) dikutip sebagai penghubung konseptual ke Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan betapa parahnya kegagalan UFD saat bilangan kelas h_K ≥ 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa meskipun faktorisasinya tidak unik, banyaknya faktor tak tereduksi pasti selalu sama.</p>

  </details>

  <details>
  <summary><h3>E. Sifat khusus Z[√−5] saat membandingkan N = a² + 5b²</h3></summary>

  <p><strong>Brief:</strong> Menghubungkan kegagalan UFD di Z[√−5] dengan pertanyaan klasik Fermat: bilangan prima mana yang dapat ditulis sebagai p = x² + 5y²?</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan mengapa 3 dan 7 tidak dapat ditulis sebagai x² + 5y² sementara 3·7 = 21 dapat ditulis!</p>

  <h4>Poin bahasan</h4>
  <p>Kaitan dengan bentuk kuadratik biner x² + 5y² dan 2x² + 2xy + 3y² (dua kelas bentuk berdiskriminan −20!); p ≡ 1, 9 (mod 20) vs p ≡ 3, 7 (mod 20) (Hardy &amp; Wright, 2008).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prima ganjil p (p ≠ 5): p = x² + 5y² ⇔ p ≡ 1, 9 (mod 20); 2p = x² + 5y² ⇔ p ≡ 3, 7 (mod 20).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan sifat luar biasa: 3 tidak berbentuk x² + 5y², 7 tidak berbentuk x² + 5y², tetapi 3 · 7 = 21 = 1² + 5·2² = 4² + 5·1²!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek p = 29 (≡ 9 mod 20): 29 = 3² + 5·2². Cek p = 3 (≡ 3 mod 20): 2·3 = 6 = 1² + 5·1². Cek p = 7 (≡ 7 mod 20): 2·7 = 14 = 3² + 5·1². Latihan: tentukan prima p ≤ 60 yang dapat ditulis sebagai x² + 5y².</p>

  <h4>Batas Cakupan</h4>
  <p>Teori genus Gauss umum tidak dibahas penuh di bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak nyata kegagalan UFD terhadap masalah klasik representasi prima oleh bentuk kuadratik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila dua prima p, q gagal ditulis x² + 5y², maka hasil kalinya pq juga pasti gagal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Krisis Sejarah: Kegagalan Bukti Lamé atas Teorema Terakhir Fermat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengisahkan momen paling menentukan dalam lahirnya teori bilangan aljabar modern: kekeliruan Gabriel Lamé (1847) yang mengasumsikan UFD di gelanggang siklotomik Z[ζ_p] serta respons revolusioner Ernst Kummer.</p>

  <details>
  <summary><h3>A. Strategi faktorisasi x^p + y^p = z^p di Z[ζ_p]</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan bagaimana persamaan Fermat x^p + y^p = z^p terfaktorisasi rapi menjadi Π_{k=0}^{p−1} (x + ζ_p^k y) = z^p di gelanggang siklotomik Z[ζ_p].</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menulis pemfaktoran x^p + y^p = z^p untuk p = 3 dan p = 5 di Z[ζ_p].</p>

  <h4>Poin bahasan</h4>
  <p>Definisi ζ_p = e^{2πi/p}; pemfaktoran linier lengkap; klaim Lamé (1847) bahwa jika faktor saling koprima maka masing-masing adalah pangkat ke-p dikali unit (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x^p + y^p = (x + y)(x + ζ_p y)(x + ζ_p^2 y) ... (x + ζ_p^{p−1} y) = z^p (untuk p ganjil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah argumen Lamé yang menggoda: asumsikan (tidak sah!) Z[ζ_p] adalah UFD, buktikan faktor (x + ζ_p^k y) saling koprima (kasus I: p ∤ z), simpulkan tiap faktor adalah u · α^p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 3: x³ + y³ = (x + y)(x + ωy)(x + ω²y) di mana Z[ω] memang UFD (bilangan Eisenstein), sehingga argumen berhasil untuk p = 3! Latihan: tulis pemfaktoran x⁵ + y⁵ di Z[ζ_5] dan tunjukkan selisih (x + ζ^i y) − (x + ζ^j y) = (ζ^i − ζ^j)y.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti lengkap Wiles (1995) atas Teorema Terakhir Fermat.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi motivasi historis kuat mengapa kegagalan UFD bukan sekadar keingintahuan akademis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira langkah 'jika ab = z^p dan fpb(a, b) = 1 maka a = u α^p' selalu berlaku di setiap gelanggang bilangan.</p>

  </details>

  <details>
  <summary><h3>B. Intervensi Liouville dan penemuan kegagalan UFD di Z[ζ_{23}]</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan kritik tajam Joseph Liouville (1847) terhadap asumsi Lamé dan fakta bahwa Z[ζ_p] mulai gagal menjadi UFD tepat pada p = 23.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan mengapa bukti Lamé runtuh mulai p = 23 dan daftar lengkap prima p dengan Z[ζ_p] UFD.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema Uchida–Masley–Montgomery: Z[ζ_p] adalah UFD ⇔ p ≤ 19 (untuk p prima: 2, 3, 5, 7, 11, 13, 17, 19); pada p = 23, bilangan kelas h(Q(ζ_{23})) = 3! (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar prima p dengan Z[ζ_p] UFD: p ∈ {2, 3, 5, 7, 11, 13, 17, 19}. Pertama gagal: p = 23 (h = 3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan keterkaitan menakjubkan: Q(ζ_{23}) memuat sublapangan kuadrat Q(√−23) yang gagal UFD tepat pada Bab 4D!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 23, h(Q(ζ_{23})) = 3, kemudian melonjak cepat: p = 29 (h = 8), p = 31 (h = 9), p = 37 (h = 37 — prima ireguler pertama!). Latihan: buktikan bahwa untuk setiap prima p ≡ 3 (mod 4), Q(ζ_p) memuat sublapangan kuadrat Q(√−p).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti Uchida–Masley–Montgomery berada di luar ruang lingkup buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kegagalan Q(√−23) (Bab 4D) dengan keruntuhan bukti Lamé.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa Z[ζ_p] gagal menjadi UFD sejak p = 5 atau p = 7 (keduanya sebenarnya masih UFD!).</p>

  </details>

  <details>
  <summary><h3>C. Gagasan bilangan ideal Ernst Kummer (1844–1847)</h3></summary>

  <p><strong>Brief:</strong> Memaparkan lompatan pemikiran Ernst Kummer yang menciptakan 'bilangan ideal' (cikal bakal teori ideal Dedekind) untuk memulihkan keunikan faktorisasi.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan analogi intuitif bilangan ideal sebagai 'faktor tersembunyi' yang menjelaskan 6 = 2·3 = (1+√−5)(1−√−5).</p>

  <h4>Poin bahasan</h4>
  <p>Meskipun 2, 3, 1+√−5, 1−√−5 tak tereduksi di Z[√−5], masing-masing berperilaku seolah tersusun dari dua 'faktor ideal' p_1, p_2, p_3, p_4: 2 = p_1², 3 = p_2 p_3, 1+√−5 = p_1 p_2, 1−√−5 = p_1 p_3 (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekonstruksi formal: 6 = 2 · 3 = (p_1 p_1)(p_2 p_3) = (p_1 p_2)(p_1 p_3) = (1+√−5)(1−√−5)!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ide besar: kedua faktorisasi 6 hanyalah pengelompokan ulang yang berbeda dari 4 faktor ideal tunggal yang sama!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan aritmetika biasa: 60 = 4·15 = 6·10 tampak berbeda hanya bila kita tidak mengenal prima 2, 3, 5! Kummer menemukan 'prima sejati' yang tersembunyi di balik Z[√−5]. Latihan: rancang pengelompokan ideal serupa untuk 9 = 3·3 = (2+√−5)(2−√−5)!</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi modern ideal Dedekind sebagai submodul dibahas tuntas di Bab 9–10.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan jembatan konseptual paling penting antara kegagalan UFD (Bab 4) dan solusinya (Bab 9–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan ideal adalah bilangan kompleks biasa yang kebetulan belum ditemukan oleh Lamé.</p>

  </details>

  <details>
  <summary><h3>D. Prima reguler Kummer (p ∤ h(Q(ζ_p))) dan p = 37</h3></summary>

  <p><strong>Brief:</strong> Menyatakan kriteria hebat Kummer: jika p tidak membagi bilangan kelas h_p = h(Q(ζ_p)), maka Teorema Terakhir Fermat benar untuk eksponen p.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memahami mengapa kegagalan UFD pada p = 23 tidak menghentikan bukti Kummer karena 23 ∤ 3!</p>

  <h4>Poin bahasan</h4>
  <p>Prima p reguler ⇔ p ∤ h_p (ekuivalen p tidak membagi pembilang bilangan Bernoulli B_2, ..., B_{p−3}); prima ireguler pertama di bawah 100 adalah 37, 59, 67 (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Kummer (1847): p prima reguler ⇒ x^p + y^p = z^p tidak punya solusi bulat tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci logika: meski h(Q(ζ_{23})) = 3 ≠ 1 (gagal UFD!), karena fpb(23, 3) = 1, dalam grup kelas C_{23} jika [I]^{23} = [O_K] maka [I] = [O_K] — ideal tetap utama!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 23: h = 3 dan 23 ∤ 3 ⇒ p = 23 reguler (terbukti!). Untuk p = 37: h = 37 sehingga 37 | 37 ⇒ p = 37 ireguler! Latihan: periksa apakah dari data h(Q(ζ_{29})) = 8 dan h(Q(ζ_{31})) = 9, prima 29 dan 31 bersifat reguler.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria bilangan Bernoulli secara teknis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan betapa kuatnya pengukuran kegagalan UFD (bilangan kelas h_K) bahkan saat h_K lebih dari 1!</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p = 23 bersifat ireguler hanya karena Z[ζ_{23}] bukan UFD.</p>

  </details>

  <details>
  <summary><h3>E. Dari bilangan ideal Kummer ke ideal Dedekind</h3></summary>

  <p><strong>Brief:</strong> Menutup narasi sejarah dengan peralihan dari 'bilangan ideal' Kummer (yang tidak eksis sebagai elemen tunggal) menjadi 'ideal' Richard Dedekind (himpunan bagian tertutup di O_K).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan pendekatan Kummer (definisi lokal keterbagian) dan pendekatan Dedekind (objek himpunan global).</p>

  <h4>Poin bahasan</h4>
  <p>Dedekind (1871) mendefinisikan ideal I = {x ∈ O_K : x habis dibagi bilangan ideal Kummer}, sehingga ideal menjadi objek nyata di dalam teori himpunan (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peralihan: 'p_1 | x' (Kummer) ↔ 'x ∈ p_1 = ⟨2, 1+√−5⟩' (Dedekind).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada setiap gelanggang bilangan O_K (derajat berapa pun), definisi Dedekind memulihkan Teorema Faktorisasi Unik untuk seluruh ideal tak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan ideal p_1 yang membagi 2 dan 1+√−5 diwujudkan secara konkret oleh Dedekind sebagai himpunan I = {2a + (1+√−5)b : a, b ∈ Z[√−5]}. Latihan: periksa bahwa I tertutup terhadap penjumlahan dan perkalian oleh sembarang elemen Z[√−5].</p>

  <h4>Batas Cakupan</h4>
  <p>Aksioma formal Domain Dedekind diuraikan lengkap pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan langsung dari krisis historis ke teori ideal modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa ideal adalah penemuan terpisah yang tidak ada hubungannya dengan upaya Kummer membuktikan FLT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Lapangan Kuadrat Imajiner dengan UFD (Teorema Heegner-Baker-Stark)</h2></summary>

<p><strong>Catatan:</strong> Sebelum melangkah ke perbaikan kegagalan UFD melalui ideal, bab ini memetakan tepat gelanggang bilangan kuadrat imajiner mana saja yang masih beruntung memiliki sifat UFD — tepat 9 buah!</p>

  <details>
  <summary><h3>A. Daftar lengkap sembilan bilangan Heegner</h3></summary>

  <p><strong>Brief:</strong> Menyajikan Teorema Baker–Heegner–Stark bahwa untuk d bebas kuadrat negatif, O_K (dengan K = Q(√d)) adalah UFD jika dan hanya jika d ∈ {−1, −2, −3, −7, −11, −19, −43, −67, −163}.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyebutkan sembilan bilangan Heegner dan membedakan lima yang Euclidean dari empat yang PID tapi tak Euclidean.</p>

  <h4>Poin bahasan</h4>
  <p>Sembilan nilai d: {−1, −2, −3, −7, −11} (norma-Euclidean) dan {−19, −43, −67, −163} (PID tetapi bukan Euclidean!); sejarah bukti Heegner (1952), Baker (1966), Stark (1967) (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>h(Q(√d)) = 1 (d kurang dari 0 bebas kuadrat) ⇔ d ∈ {−1, −2, −3, −7, −11, −19, −43, −67, −163}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuk O_K: hanya d = −1, −2 yang memenuhi d ≡ 2, 3 (mod 4) (O_K = Z[√d]); tujuh nilai lainnya memenuhi d ≡ 1 (mod 4) (O_K = Z[(1+√d)/2]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat nilai terbesar {−19, −43, −67, −163} adalah contoh klasik paling terkenal di aljabar abstrak tentang domain yang PID (sehingga UFD) namun BUKAN domain Euclidean! Latihan: tuliskan diskriminan d_K untuk seluruh 9 lapangan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti analitik Baker–Heegner–Stark berada jauh di luar cakupan buku pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi peta lengkap dunia UFD kuadrat imajiner agar pembaca tahu persis di mana kegagalan UFD dimulai.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa Z[√−19] adalah UFD (yang UFD adalah gelanggang penuh Z[(1+√−19)/2], bukan Z[√−19]!).</p>

  </details>

  <details>
  <summary><h3>B. Mengapa O_K pada d = −19 adalah PID tetapi bukan Euclidean</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan ide Motzkin (1949) tentang 'sisi universal' (universal side divisor) untuk membuktikan bahwa Z[(1+√−19)/2] sama sekali tidak bisa diberi fungsi Euclidean mana pun.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan perbedaan 'tidak norma-Euclidean' dan 'tidak Euclidean terhadap fungsi mana pun'.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi side divisor u ∈ R bukan 0, bukan unit sehingga ∀ x ∈ R, ∃ z ∈ {0} ∪ R^× dengan u | (x − z); unit di Z[(1+√−19)/2] hanyalah {±1}, sehingga side divisor harus punya norma ≤ 3, padahal norma terkecil bukan unit adalah 5! (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[(1+√−19)/2]: N(a + b(1+√−19)/2) = a² + ab + 5b²; untuk b ≠ 0, nilai terkecil adalah 5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek syarat x = 2: 2 − 0 = 2, 2 − 1 = 1, 2 − (−1) = 3. Jadi setiap side divisor harus membagi 2 atau 3, yang mustahil karena elemen terkecil bernorma 4 (yaitu 2) dan 5!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasilnya membuktikan secara mutlak tidak mungkin ada algoritma pembagian Euclid apa pun pada Z[(1+√−19)/2]! Latihan: verifikasi bahwa N(a + b(1+√−19)/2) ≠ 2, 3 untuk semua bulat a, b.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti bahwa Z[(1+√−19)/2] tetap PID dikerjakan menggunakan sifat Dedekind–Hasse.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan batas antara domain Euclidean (ED) dan domain ideal utama (PID).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bukti 'bukan norma-Euclidean' otomatis membuktikan 'bukan Euclidean'.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan ajaib d = −163 dengan polinomial prima Euler n² + n + 41</h3></summary>

  <p><strong>Brief:</strong> Menghubungkan keunikan faktorisasi Z[(1+√−163)/2] dengan fakta terkenal bahwa f(n) = n² + n + 41 menghasilkan bilangan prima untuk seluruh n = 0, 1, ..., 39.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan kaitan antara nilai f(n) = n² + n + 41 dan norma N(n + (1+√−163)/2).</p>

  <h4>Poin bahasan</h4>
  <p>Hitung N(n + (1+√−163)/2) = n² + n + (1 + 163)/4 = n² + n + 41; teorema Rabinowitsch (1913): h(Q(√−d)) = 1 (d ≡ 3 mod 4) ⇔ n² + n + (d+1)/4 prima untuk semua 0 ≤ n ≤ (d−7)/4 (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d = 163 ⇒ (d+1)/4 = 41 dan (d−7)/4 = 39.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek seluruh 9 nilai d ≡ 3 (mod 4) di daftar Heegner: d = 7 → 2; d = 11 → 3; d = 19 → 5 (prima untuk n=0..3); d = 43 → 11 (prima untuk n=0..9); d = 67 → 17 (prima untuk n=0..15); d = 163 → 41 (prima untuk n=0..39)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 40, f(40) = 40² + 40 + 41 = 41² (akhirnya komposit!). Fakta bahwa f(n) prima untuk 40 nilai berturut-turut adalah cermin langsung dari UFD pada Z[(1+√−163)/2]! Latihan: uji polinomial n² + n + 17 untuk n = 0..15 dan konfirmasikan semuanya prima.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti Rabinowitsch arah balik secara penuh di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori bilangan aljabar tingkat lanjut dengan rumus penghasil prima klasik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira n² + n + 41 terus menghasilkan prima untuk semua n ≥ 0.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa batas d = −19, −43, −67, −163 juga tidak berlanjut</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan contoh kegagalan UFD langsung pada nilai d berikutnya seperti d = −23, −31, −35, dan −39 menggunakan norma-norma kecil.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan Q(√−35) dan Q(√−39) gagal UFD dari kegagalan keprimaan n² + n + (d+1)/4.</p>

  <h4>Poin bahasan</h4>
  <p>Pada d = −35: (35+1)/4 = 9 = 3² (komposit di n = 0!); pada d = −39: (39+1)/4 = 10 = 2·5 (komposit di n = 0!) (Hardy &amp; Wright, 2008).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tes cepat Rabinowitsch: bila n = 0 saja sudah menghasilkan (d+1)/4 komposit (d ≥ 11), maka O_K langsung gugur bukan UFD!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup uji f(n) = n² + n + (d+1)/4 untuk n = 0, 1, 2; begitu muncul bilangan komposit kurang dari ((d+1)/4)², O_K dipastikan gagal UFD!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = −23: (23+1)/4 = 6 = 2·3 (langsung komposit di n = 0!). Untuk d = −31: (31+1)/4 = 8 = 2³ (langsung komposit di n = 0!). Untuk d = −47: (47+1)/4 = 12 (langsung komposit!). Latihan: pakai tes cepat Rabinowitsch untuk membuktikan d = −51 dan d = −59 gagal UFD.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya bekerja untuk d ≡ 3 (mod 4) (dengan tanda negatif −d).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan saringan instan untuk menguji ribuan nilai d tanpa menghitung batas Minkowski.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus (d+1)/4 untuk K = Q(√−5) (di sini d = 5 ≡ 1 mod 4, sehingga −5 ≡ 3 mod 4 dan O_K = Z[√−5]; rumus (d+1)/4 hanya berlaku untuk Q(√−d) dengan d &gt; 0 dan d ≡ 3 mod 4).</p>

  </details>

  <details>
  <summary><h3>E. Status terbuka pada lapangan kuadrat real (d lebih dari 0)</h3></summary>

  <p><strong>Brief:</strong> Menyontraskan tuntasnya daftar 9 bilangan Heegner (d kurang dari 0) dengan masalah terbuka terbesar: apakah terdapat tak berhingga banyak lapangan kuadrat real dengan h_K = 1?</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyebutkan contoh lapangan kuadrat real dengan UFD (d = 2, 3, 5, 6, 7, 11, 13, 14, ...) serta kegagalan pertamanya (d = 10).</p>

  <h4>Poin bahasan</h4>
  <p>Dugaan Gauss (1801) bahwa tak berhingga banyak d lebih dari 0 memiliki h(Q(√d)) = 1; heuristik Cohen–Lenstra (1984) memprediksi sekitar 75,4% prima p ≡ 1 (mod 4) memiliki h = 1 (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh d lebih dari 0 dengan h = 1: {2, 3, 5, 6, 7, 11, 13, 14, 17, 19, ...}; contoh pertama gagal: d = 10 (h = 2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ini menegaskan kontras dramatis antara kasus imajiner (tepat 9 buah) dan kasus real (masih terbuka hingga kini!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 1..15 (bebas kuadrat), satu-satunya yang gagal UFD hanyalah d = 10 dan d = 15 (keduanya h = 2)! Latihan: cari dua faktorisasi berbeda untuk 6 di Z[√15].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas heuristik Cohen–Lenstra secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan pengetahuan modern pada Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa karena d kurang dari 0 hanya punya 9 UFD, maka d lebih dari 0 juga hanya punya sedikit UFD.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Aritmetika Ideal di Dalam Gelanggang Bilangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun bahasa formal ideal (definisi, ideal utama, jumlah, hasil kali, dan keterbagian ideal) yang menjadi mesin pemulih keunikan faktorisasi pada Bab 9–10.</p>

  <details>
  <summary><h3>A. Definisi ideal, ideal utama, dan pembangun ⟨α_1, ..., α_k⟩</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan ideal I ⊆ O_K, ideal utama ⟨α⟩ = α O_K, serta ideal yang dibangun dua elemen ⟨α, β⟩.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memeriksa keanggotaan suatu elemen di dalam ideal ⟨2, 1+√−5⟩.</p>

  <h4>Poin bahasan</h4>
  <p>Aksioma ideal: tertutup terhadap penjumlahan/pengurangan dan penyerapan perkalian oleh seluruh elemen O_K (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨α_1, ..., α_k⟩ = {r_1 α_1 + ... + r_k α_k : r_i ∈ O_K}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ⟨α, β⟩ = O_K (ideal satuan) dengan mengecek apakah 1 dapat ditulis sebagai kombinasi linear α r_1 + β r_2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], ideal P_2 = ⟨2, 1+√−5⟩ berisi semua elemen a + b√−5 dengan a ≡ b (mod 2) (indeks 2 di Z[√−5]!). Cek: 2 ∈ P_2 (2 ≡ 0 mod 2), 1+√−5 ∈ P_2 (1 ≡ 1 mod 2), sedangkan 1 ∉ P_2! Latihan: tentukan ciri paritas atau kongruensi untuk elemen-elemen ideal P_3 = ⟨3, 1+√−5⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang dasar teori ideal gelanggang umum dari cabang Aljabar Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Mengwujudkan secara konkret 'bilangan ideal' Kummer (Bab 5C) sebagai himpunan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan pembangun {2, 1+√−5} hanya menghasilkan kombinasi Z-linear alih-alih O_K-linear.</p>

  </details>

  <details>
  <summary><h3>B. Penjumlahan dan perkalian ideal I + J dan IJ</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan jumlah ideal I + J dan hasil kali ideal IJ, serta membuktikan bahwa perkalian ideal bersifat komutatif, asosiatif, dan distributif terhadap +.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung hasil kali dua ideal dua-pembangun ⟨a, b⟩⟨c, d⟩ = ⟨ac, ad, bc, bd⟩.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi I + J = {x + y : x ∈ I, y ∈ J} dan IJ = {Σ x_i y_i : x_i ∈ I, y_i ∈ J}; catatan penting bahwa {xy : x ∈ I, y ∈ J} belum tentu tertutup terhadap penjumlahan (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨α_1, α_2⟩ · ⟨β_1, β_2⟩ = ⟨α_1 β_1, α_1 β_2, α_2 β_1, α_2 β_2⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyederhanaan: tulis keempat pembangun hasil kali, tarik keluar faktor persekutuan terbesar (bila ada), dan buang pembangun yang sudah merupakan kelipatan pembangun lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung P_2² di Z[√−5] dengan P_2 = ⟨2, 1+√−5⟩: P_2² = ⟨4, 2+2√−5, (1+√−5)²⟩ = ⟨4, 2+2√−5, −4+2√−5⟩ = ⟨2⟩⟨2, 1+√−5, −2+√−5⟩. Perhatikan bahwa (1 + √−5) − (−2 + √−5) = 3 dan 3 − 2 = 1, sehingga 1 ∈ ⟨2, 1+√−5, −2+√−5⟩ = O_K ⇒ P_2² = ⟨2⟩. Latihan: buktikan P_3 P_3' = ⟨3⟩ untuk P_3 = ⟨3, 1+√−5⟩ dan P_3' = ⟨3, 1−√−5⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menekankan manipulasi pembangun berhingga di O_K.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan langsung faktorisasi ideal 6 di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hasil kali IJ hanya sebagai himpunan produk tunggal {xy} tanpa penjumlahan berhingga.</p>

  </details>

  <details>
  <summary><h3>C. Keterbagian ideal: I | J ⇔ J ⊆ I ('mengandung berarti membagi')</h3></summary>

  <p><strong>Brief:</strong> Memperjelas slogan paling terkenal di teori bilangan aljabar: untuk ideal di O_K, relasi inklusi terbalik tepat sama dengan keterbagian ideal.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan secara intuitif mengapa ⟨6⟩ ⊂ ⟨2⟩ bersesuaian dengan 2 | 6.</p>

  <h4>Poin bahasan</h4>
  <p>Pada ideal utama: ⟨b⟩ ⊆ ⟨a⟩ ⇔ a | b; definisi I | J ⇔ ∃ K sehingga J = IK (berlaku ekuivalen J ⊆ I di Domain Dedekind!) (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di O_K: I | J ⇔ J ⊆ I (tautan inklusi berbalik arah!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali membaca P | ⟨n⟩, langsung artikan bahwa elemen n berada di dalam ideal prima P (n ∈ P).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], karena 2 ∈ P_2 = ⟨2, 1+√−5⟩ dan 1+√−5 ∈ P_2, maka ⟨2⟩ ⊂ P_2 dan ⟨1+√−5⟩ ⊂ P_2, sehingga P_2 | ⟨2⟩ dan P_2 | ⟨1+√−5⟩! Latihan: periksa apakah ⟨2⟩ merupakan himpunan bagian sejati dari P_2 = ⟨2, 1+√−5⟩ atau sebaliknya, lalu nyatakan dalam relasi keterbagian ideal.</p>

  <h4>Batas Cakupan</h4>
  <p>Arah (J ⊆ I ⇒ I | J) khusus benar di Domain Dedekind (dibuktikan Bab 9), tidak di semua gelanggang komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Memulihkan bahasa keterbagian 'p | n' dalam bentuk himpunan.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik arah inklusi sehingga keliru menulis I | J ⇔ I ⊆ J.</p>

  </details>

  <details>
  <summary><h3>D. Ideal prima dan ideal maksimal di O_K</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan ideal prima (IJ ⊆ P ⇒ I ⊆ P ∨ J ⊆ P) dan ideal maksimal, serta membuktikan bahwa di O_K setiap ideal prima tak nol pasti maksimal.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan O_K/I berhingga untuk setiap ideal tak nol I sehingga setiap ideal prima tak nol bersifat maksimal.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat O_K/I berhingga (memiliki tepat |N(I)| elemen); domain integral berhingga pasti lapangan ⇒ P maksimal! (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P ideal prima tak nol di O_K ⇔ O_K / P adalah lapangan berhingga (sehingga P maksimal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji apakah P_2 = ⟨2, 1+√−5⟩ adalah ideal prima, hitung gelanggang kuosien Z[√−5] / P_2 ≅ F_2 (lapangan berorde 2!) ⇒ langsung terbukti prima dan maksimal!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada P_3 = ⟨3, 1+√−5⟩: Z[√−5]/P_3 ≅ Z[x]/(3, x²+5, x+1) ≅ Z/(3, 6) = F_3 (lapangan berorde 3!) ⇒ prima dan maksimal! Latihan: tunjukkan ideal ⟨2⟩ di Z[√−5] bukan ideal prima dengan menunjukkan kuosiennya memuat pembagi nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori lapangan hingga secara umum menjadi milik Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin tidak ada rantai ideal prima bertingkat lebih dari 1 di O_K (dimensi Krull = 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa ideal utama ⟨p⟩ (dengan p prima di Z) selalu tetap menjadi ideal prima di O_K.</p>

  </details>

  <details>
  <summary><h3>E. Sifat ideal konjugat I · Ī = ⟨N(I)⟩ pada lapangan kuadrat</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan identitas sederhana namun amat sakti di lapangan kuadrat: untuk setiap ideal I, hasil kali dengan konjugatnya selalu merupakan ideal utama ⟨N(I)⟩.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung I · Ī untuk membalik ideal secara langsung tanpa teori ideal pecahan abstrak.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat konjugasi Galois α → ᾱ; pada ideal P_2 = ⟨2, 1+√−5⟩, P̄_2 = ⟨2, 1−√−5⟩ = P_2 (ideal teramifikasi!) dan P_2² = ⟨2⟩ (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I · Ī = ⟨N(I)⟩ (selalu ideal utama!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus ini untuk melihat invers ideal I^{−1} = (1/N(I)) Ī dan menyusun pembuktian faktorisasi ideal pada Bab 9–10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada P_3 = ⟨3, 1+√−5⟩: P̄_3 = ⟨3, 1−√−5⟩; hasil kali P_3 P̄_3 = ⟨9, 3−3√−5, 3+3√−5, 6⟩ = ⟨3⟩⟨3, 1−√−5, 1+√−5, 2⟩ = ⟨3⟩! (Perhatikan 3 − 2 = 1!). Latihan: hitung Q · Q̄ untuk Q = ⟨7, 1+2√−5⟩ di Z[√−5].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada ekstensi kuadrat; perluasan ke ekstensi derajat n memakai seluruh konjugat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat hitung paling cepat untuk memfaktorkan ideal di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira I · Ī = I² untuk semua ideal (hanya berlaku bila I = Ī, seperti pada P_2 yang teramifikasi).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Norma Ideal N(I) = |O_K / I|</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas fungsi norma dari elemen N(α) menjadi norma ideal N(I) = |O_K / I|, membuktikan sifat multiplikatif N(IJ) = N(I)N(J), dan menjadikannya alat deteksi ideal utama.</p>

  <details>
  <summary><h3>A. Definisi norma ideal sebagai indeks aditif N(I) = |O_K / I|</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan N(I) sebagai banyaknya kelas residu di dalam gelanggang kuosien O_K / I dan menunjukkan N(⟨α⟩) = |N(α)|.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung N(⟨2⟩) = 4, N(P_2) = 2, dan N(P_3) = 3 di Z[√−5].</p>

  <h4>Poin bahasan</h4>
  <p>Sifat keselarasan dengan elemen: untuk ideal utama ⟨α⟩, N(⟨α⟩) = |N_{K/Q}(α)|; untuk ideal nol, tak terdefinisi/0 (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N(I) = [O_K : I] = |O_K / I| ∈ Z_+.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung N(⟨p, α⟩) di lapangan kuadrat: gunakan isomorfisme kuosien O_K / ⟨p, α⟩ ≅ Z[x]/(p, f(x), α(x)) dan hitung jumlah elemennya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5]: N(⟨2⟩) = 2² = 4; N(P_2) = |F_2| = 2; N(P_3) = |F_3| = 3; N(⟨1+√−5⟩) = |1²+5·1²| = 6 = 2·3 = N(P_2)N(P_3)! Latihan: hitung N(⟨5⟩) dan N(⟨5, √−5⟩) di Z[√−5].</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti determinan kisi penuh N(I) = |det(M)| dibahas di Buku 33 (Minkowski).</p>

  <h4>Keterkaitan</h4>
  <p>Memperpanjang konsep norma elemen (Bab 2A) menjadi ukuran universal bagi semua ideal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung N(I) dengan mencari satu elemen pembangun padahal I belum tentu ideal utama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti sifat multiplikatif N(IJ) = N(I)N(J)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan secara ringkas mengapa norma ideal bersifat multiplikatif penuh dan menjadi kunci pembuktian bahwa ideal bernorma prima selalu ideal prima.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menggunakan N(IJ) = N(I)N(J) untuk membuktikan P_2 = ⟨2, 1+√−5⟩ dan P_3 = ⟨3, 1+√−5⟩ adalah ideal prima.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti dengan faktorisasi prima ideal dan indeks subgrup [O_K : IJ] = [O_K : I][I : IJ] = N(I)N(J) (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∀ I, J ideal tak nol di O_K: N(IJ) = N(I) · N(J).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Akibat langsung: jika N(I) = p (bilangan prima di Z), maka I tidak dapat dipecah menjadi produk dua ideal sejati ⇒ I wajib merupakan ideal prima!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena N(P_2) = 2 (prima) dan N(P_3) = 3 (prima), langsung terbukti tanpa menguji elemen kuosien bahwa P_2 dan P_3 adalah ideal prima! Latihan: gunakan sifat ini untuk membuktikan bahwa bila I | J maka N(I) | N(J).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti isomorfisme I / IJ ≅ O_K / J.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan uji keprimaan ideal secepat uji keprimaan elemen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa N(I) = p² berarti I tidak mungkin ideal prima (salah! untuk p inersia, ⟨p⟩ tetap ideal prima dengan norma p²!).</p>

  </details>

  <details>
  <summary><h3>C. Menguji ketidak-utamaan ideal melalui norma ideal</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan cara tercepat membuktikan suatu ideal bukan ideal utama: jika N(I) = m namun tidak ada elemen α ∈ O_K dengan |N(α)| = m, maka I pasti non-utama!</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan P_2, P_3, dan P_7 di Z[√−5] semuanya adalah ideal non-utama.</p>

  <h4>Poin bahasan</h4>
  <p>Jika I = ⟨α⟩ maka |N(α)| = N(I); kontraposisinya langsung mendeteksi ideal non-utama (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I ideal utama ⇒ ∃ α ∈ O_K sehingga |N(α)| = N(I).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung N(I); (2) Uji persamaan norma |N(α)| = N(I) di O_K; (3) Bila tak punya solusi bulat, I terbukti BUKAN ideal utama!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5]: N(P_2) = 2, N(P_3) = 3, N(P_7) = 7; tidak ada satu pun solusi a² + 5b² ∈ {2, 3, 7} ⇒ ketiganya non-utama! Latihan: buktikan ideal ⟨2, √−6⟩ dan ⟨3, √−6⟩ di Z[√−6] bersifat non-utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversnya tidak selalu berlaku (bisa ada α bernorma N(I) yang bukan anggota I).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat bukti utama untuk menunjukkan bahwa grup kelas ideal Cl(O_K) tidak trivial.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan I adalah ideal utama hanya karena ada elemen α ∈ O_K dengan |N(α)| = N(I) (perlu dicek pula α ∈ I!).</p>

  </details>

  <details>
  <summary><h3>D. Hubungan N(I) dengan eksponen I^m utama (sifat finit)</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan bahwa untuk setiap ideal I tak nol, selalu terdapat pangkat positif m sehingga I^m adalah ideal utama (misalnya N(I) ∈ I).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menunjukkan fakta bahwa I selalu membagi ideal utama ⟨N(I)⟩.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema Lagrange pada grup aditif berhingga O_K/I: untuk setiap x ∈ O_K berlaku N(I) · x ∈ I, khususnya N(I) · 1 = N(I) ∈ I ⇒ I | ⟨N(I)⟩! (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∀ I ≠ 0: N(I) ∈ I ⇔ ⟨N(I)⟩ ⊆ I ⇔ I | ⟨N(I)⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fakta sederhana ini juga berarti hanya ada berhingga banyaknya ideal di O_K dengan norma ≤ B (dipakai pada bukti batas Minkowski Bab 12!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], N(P_2) = 2 ∈ P_2 (sehingga P_2 | ⟨2⟩), dan N(P_3) = 3 ∈ P_3 (sehingga P_3 | ⟨3⟩). Latihan: gunakan fakta N(I) ∈ I untuk membuktikan bahwa banyak ideal ber-norma ≤ B di O_K adalah berhingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melanjutkan ke fungsi zeta Dedekind ζ_K(s) = Σ N(I)^{−s} (jenjang lanjut).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani sifat aljabar ideal dengan finitness grup kelas pada Bab 12–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira N(I) ∈ I berarti I = ⟨N(I)⟩ (salah: hanya I | ⟨N(I)⟩, bukan sama!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan tabel norma elemen vs norma ideal</h3></summary>

  <p><strong>Brief:</strong> Menyusun panduan perbandingan paralel antara sifat norma elemen N(α) dan norma ideal N(I) di gelanggang bilangan O_K.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan tanda (negatif vs positif) dan sifat multiplikatif kedua konsep norma.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan N(α) ∈ Z (bisa negatif pada lapangan real!) vs N(I) ∈ Z_+ (selalu positif!); N(⟨α⟩) = |N(α)| (Hardy &amp; Wright, 2008).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N(I) = |O_K / I| ≥ 1; N(⟨α⟩) = |N(α)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda mutlak setiap kali berpindah dari norma elemen ke norma ideal pada lapangan kuadrat real (misalnya di Z[√2], N(1+√2) = −1, tetapi N(⟨1+√2⟩) = 1!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lapangan kuadrat imajiner N(α) selalu ≥ 0 sehingga tidak perlu tanda mutlak; pada lapangan real wajib berhati-hati. Latihan: bandingkan N(α) dan N(⟨α⟩) untuk α = 2 + √5 dan α = 3 − √10.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas norma relatif N_{L/K}(I).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok persiapan ideal Bab 7–8 sebelum memasuki Teorema Faktorisasi Unik Ideal di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis N(I) = −1 atau melupakan tanda mutlak pada hubungan N(⟨α⟩) = |N(α)|.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Domain Dedekind dan Pemulihan Faktorisasi Unik Ideal</h2></summary>

<p><strong>Catatan:</strong> Bab puncak ini merumuskan tiga aksioma Domain Dedekind (Noetherian, tertutup integral, dimensi Krull 1), membuktikan seluruh O_K adalah Domain Dedekind, dan menyatakan Teorema Faktorisasi Unik Ideal.</p>

  <details>
  <summary><h3>A. Tiga aksioma Domain Dedekind dan sifat O_K</h3></summary>

  <p><strong>Brief:</strong> Memaparkan tiga syarat aksiomatik Domain Dedekind serta alasan mengapa setiap gelanggang bilangan O_K memenuhi ketiganya.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyebutkan ketiga aksioma Dedekind dan menunjukkan contoh gelanggang yang melanggar masing-masing.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga aksioma: (1) Noetherian; (2) Tertutup secara integral di lapangan pecahannya; (3) Setiap ideal prima tak nol bersifat maksimal (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain Dedekind = Noetherian + Integrally Closed + Dimensi Krull ≤ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh pelanggaran: (1) Gelanggang semua bulat aljabar A bukan Noetherian; (2) Subgelanggang Z[√−3] tidak tertutup integral (melupakan (1+√−3)/2); (3) Gelanggang Z[x] berdimensi Krull 2 (ideal ⟨x⟩ ⊂ ⟨2, x⟩!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kontras mencolok: Z[√−3] BUKAN Domain Dedekind sehingga gagal memulihkan faktorisasi ideal (ideal ⟨2, 1+√−3⟩ tidak terfaktor unik!), sedangkan Z[(1+√−3)/2] ADALAH Domain Dedekind! Latihan: periksa aksioma mana yang gagal pada Z[2i] di dalam Q(i).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian teknis lengkap Noetherian memakai basis Z-modul berhingga O_K ≅ Z^n.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara struktural mengapa kita wajib mendefinisikan O_K penuh di Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap subgelanggang Z[√d] otomatis merupakan Domain Dedekind.</p>

  </details>

  <details>
  <summary><h3>B. Ideal pecahan (fractional ideals) dan sifat invertibel</h3></summary>

  <p><strong>Brief:</strong> Memperkenalkan konsep ideal pecahan I = (1/d) J (dengan d ∈ Z_+ dan J ⊆ O_K ideal biasa) untuk membentuk invers perkalian bagi setiap ideal tak nol.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memverifikasi invers ideal I^{−1} = {x ∈ K : xI ⊆ O_K} pada contoh lapangan kuadrat.</p>

  <h4>Poin bahasan</h4>
  <p>Di Domain Dedekind, setiap ideal pecahan tak nol bersifat invertibel: I · I^{−1} = O_K; himpunan seluruh ideal pecahan membentuk grup abelian Id(O_K) (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I^{−1} = {x ∈ K : xI ⊆ O_K}; di lapangan kuadrat I^{−1} = (1 / N(I)) · Ī.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi di lapangan kuadrat: (1) Hitung konjugat Ī; (2) Bagi setiap pembangun dengan N(I); (3) Verifikasi I · I^{−1} = O_K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], invers dari P_2 = ⟨2, 1+√−5⟩ adalah P_2^{−1} = (1/2) P_2 = ⟨1, (1+√−5)/2⟩. Cek: P_2 · P_2^{−1} = (1/2) P_2² = (1/2) ⟨2⟩ = O_K! Latihan: hitung invers ideal pecahan dari P_3 = ⟨3, 1+√−5⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gelanggang lokal valuasi diskrit (DVR) O_{K, P}.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan struktur grup Id(O_K) yang menjadi pembilang Grup Kelas Ideal pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ideal pecahan selalu harus merupakan himpunan bagian dari O_K.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Faktorisasi Unik Ideal di Domain Dedekind</h3></summary>

  <p><strong>Brief:</strong> Menyatakan dan menguraikan kerangka bukti teorema agung Dedekind: setiap ideal sejati tak nol I di O_K dapat difaktorkan secara unik (hingga urutan) menjadi hasil kali ideal-ideal prima.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan peran eksistensi (Noetherian), ketunggalan (sifat invertibel ideal prima), dan pemulihan atas kegagalan elemen.</p>

  <h4>Poin bahasan</h4>
  <p>I = P_1^{e_1} P_2^{e_2} ... P_r^{e_r}; bukti eksistensi lewat maksimalitas rantai naik (ACC); bukti ketunggalan lewat pembatalan I · I^{−1} = O_K (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∀ I ideal sejati tak nol di O_K: I = ∏_{i=1}^r P_i^{e_i} (unik hingga permutasi faktor).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan kemiripan total dengan Teorema Dasar Aritmatika (Buku 02): sekarang ideal prima memainkan peran bilangan prima, dan ideal utama ⟨α⟩ memainkan peran bilangan bulat!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan ideal utama P(O_K) menjadi subgrup dari Id(O_K); bila P(O_K) = Id(O_K) maka O_K kembali menjadi UFD elemen biasa! Latihan: tuliskan padanan 5 sifat dasar keterbagian Z dalam bahasa ideal O_K.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian teknis seluruh lemma pembantu dirujuk ke Marcus (2018) Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mahkota teoretis Buku 30 yang langsung diaplikasikan di Bab 10–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa faktorisasi ideal unik hanya berlaku untuk ideal utama ⟨n⟩ (berlaku untuk seluruh ideal tak nol di O_K!).</p>

  </details>

  <details>
  <summary><h3>D. Keterbagian ideal, FPB = I + J, dan KPK = I ∩ J</h3></summary>

  <p><strong>Brief:</strong> Menerjemahkan ulang konsep FPB dan KPK ke dalam bahasa ideal: FPB(I, J) = I + J dan KPK(I, J) = I ∩ J.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung FPB dan KPK dua ideal di Z[√−5] langsung dari eksponen faktorisasi prima idealnya.</p>

  <h4>Poin bahasan</h4>
  <p>Jika I = Π P_i^{a_i} dan J = Π P_i^{b_i}, maka I + J = Π P_i^{min(a_i, b_i)} dan I ∩ J = Π P_i^{max(a_i, b_i)} (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I + J = FPB(I, J); I ∩ J = KPK(I, J); berlaku (I + J)(I ∩ J) = IJ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua ideal I, J disebut koprima jika dan hanya jika I + J = O_K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5], untuk I = ⟨2⟩ = P_2² dan J = ⟨1+√−5⟩ = P_2 P_3: FPB = I + J = P_2 = ⟨2, 1+√−5⟩; KPK = I ∩ J = P_2² P_3! Cek norma: N(I+J)·N(I∩J) = 2·12 = 24 = 4·6 = N(I)N(J)! Latihan: hitung FPB dan KPK untuk ⟨3⟩ dan ⟨1+√−5⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat distributivitas kisi ideal secara abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali FPB–KPK Buku 03 dengan faktorisasi ideal Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira I + J = KPK karena simbol '+' (sebenarnya I + J lebih besar sebagai himpunan sehingga merupakan FPB!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan arsitektur: memulihkan UFD lewat ideal</h3></summary>

  <p><strong>Brief:</strong> Menyusun peta sintesis yang merangkum bagaimana setiap rintangan Bab 3–5 diselesaikan secara sempurna oleh struktur ideal Bab 7–9.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu merangkum perbedaan antara 'faktorisasi elemen' dan 'faktorisasi ideal' beserta kapan keduanya bersatu.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel pemetaan 5 konsep: elemen prima ↔ ideal prima; faktorisasi elemen ↔ faktorisasi ideal; N(α) ↔ N(I); fpb(a,b) ↔ I+J; UFD ↔ h_K = 1 (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>h_K = |Cl(O_K)| = |Id(O_K) / P(O_K)|; UFD ⇔ h_K = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini sebagai jembatan penjelas menuju contoh-contoh eksplisit Bab 10 dan Teorema Dedekind–Kummer Bab 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika seluruh ideal prima di O_K adalah utama, setiap ideal prima P_i = ⟨π_i⟩ kembali menjadi elemen prima, sehingga faktorisasi ideal langsung runtuh menjadi faktorisasi elemen unik! Latihan: tuliskan 1 paragraf mengapa Z[√−5] gagal menjadi UFD tetapi berhasil memiliki faktorisasi ideal unik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran kuantitatif penuh grup kelas Cl(O_K) dibahas tuntas pada Bab 12–14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian teoretis ideal dan membuka blok aplikasi komputasional Bab 10–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira teori ideal hanya berlaku pada gelanggang kuadrat (berlaku pada semua lapangan bilangan derajat berhingga n!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Rekonsiliasi Faktorisasi Unik di Z[√−5] dan Z[√−6]</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara eksplisit bahwa seluruh contoh kegagalan faktorisasi unik dari Bab 4 (seperti 6, 9, dan 21 di Z[√−5] serta 6 dan 10 di Z[√−6]) kembali menjadi unik ketika ditulis sebagai faktorisasi ideal prima.</p>

  <details>
  <summary><h3>A. Faktorisasi ideal lengkap bagi ⟨6⟩ = P_2² P_3 P_3' di Z[√−5]</h3></summary>

  <p><strong>Brief:</strong> Menghitung dan memverifikasi keempat ideal prima P_2, P_3, P_3' sehingga ⟨2⟩ = P_2², ⟨3⟩ = P_3 P_3', ⟨1+√−5⟩ = P_2 P_3, dan ⟨1−√−5⟩ = P_2 P_3'.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan secara eksplisit bahwa kedua faktorisasi 6 menghasilkan tepat produk ideal prima yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>P_2 = ⟨2, 1+√−5⟩; P_3 = ⟨3, 1+√−5⟩; P_3' = ⟨3, 1−√−5⟩; N(P_2) = 2, N(P_3) = N(P_3') = 3 (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨6⟩ = ⟨2⟩⟨3⟩ = P_2² (P_3 P_3') = (P_2 P_3)(P_2 P_3') = ⟨1+√−5⟩⟨1−√−5⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi ⟨1+√−5⟩ = P_2 P_3: (1) Hitung P_2 P_3 = ⟨6, 2+2√−5, 3+3√−5, −4+2√−5⟩; (2) Perhatikan 1+√−5 = (3+3√−5) − (2+2√−5) ∈ P_2 P_3, sehingga ⟨1+√−5⟩ ⊆ P_2 P_3; (3) Bandingkan norma: N(⟨1+√−5⟩) = 6 = 2·3 = N(P_2 P_3), sehingga kedua ideal wajib sama persis!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Trik perbandingan norma memangkas kerja setengah! Karena N(⟨1+√−5⟩) = 6 = N(P_2)N(P_3) dan ⟨1+√−5⟩ ⊆ P_2 P_3, tidak perlu lagi membuktikan inklusi balik. Latihan: buktikan ⟨1−√−5⟩ = P_2 P_3' memakai trik norma yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus d lebih dari 0 di subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan secara tuntas misteri utama 6 = 2·3 = (1+√−5)(1−√−5) dari Bab 3B dan Bab 4A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan inklusi ⟨1+√−5⟩ ⊆ P_2 P_3 sebelum menyamakan dua ideal ber-norma 6.</p>

  </details>

  <details>
  <summary><h3>B. Rekonsiliasi ⟨9⟩ dan ⟨21⟩ di Z[√−5]</h3></summary>

  <p><strong>Brief:</strong> Menerapkan trik perbandingan norma untuk menguraikan faktorisasi ganda ⟨9⟩ = ⟨3⟩² = ⟨2+√−5⟩⟨2−√−5⟩ dan ketiga faktorisasi ⟨21⟩.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menunjukkan bahwa seluruh 3 faktorisasi 21 hanyalah pengelompokan ulang dari P_3 P_3' P_7 P_7'.</p>

  <h4>Poin bahasan</h4>
  <p>Dengan P_7 = ⟨7, 3+√−5⟩ dan P_7' = ⟨7, 3−√−5⟩ (karena 3² + 5 = 14 ≡ 0 mod 7): ⟨2+√−5⟩ = P_3'² dan ⟨2−√−5⟩ = P_3² (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨9⟩ = P_3² P_3'²; ⟨21⟩ = P_3 P_3' P_7 P_7'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keanggotaan modulo 3: karena 2 + √−5 = 3 − (1 − √−5), maka 2 + √−5 ∈ P_3' dan 2 + √−5 ∉ P_3 (sebab (2+√−5) − (1+√−5) = 1 ∉ P_3), sehingga ⟨2 + √−5⟩ = P_3'² dan konjugatnya ⟨2 − √−5⟩ = P_3².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Faktorisasi ⟨21⟩: (1) 3·7 = (P_3 P_3')(P_7 P_7'); (2) 4+√−5 ∈ P_3 ∩ P_7' ⇒ ⟨4+√−5⟩ = P_3 P_7' (dan ⟨4−√−5⟩ = P_3' P_7); (3) 1+2√−5 ∈ P_3' ∩ P_7' ⇒ ⟨1+2√−5⟩ = P_3' P_7' (dan ⟨1−2√−5⟩ = P_3 P_7)! Latihan: verifikasi N(⟨4+√−5⟩) = 21 = 3·7 dan periksa 4+√−5 ∈ P_3 ∩ P_7'.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ideal-ideal utama yang berasal dari Bab 4A.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan konsistensi penuh teori Dedekind pada banyak contoh sekaligus.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa ⟨2+√−5⟩ = P_3 P_3' (itu adalah ⟨3⟩; ⟨2+√−5⟩ = P_3² karena bukan kelipatan 3!).</p>

  </details>

  <details>
  <summary><h3>C. Faktorisasi ideal di Z[√−6] untuk ⟨6⟩ dan ⟨10⟩</h3></summary>

  <p><strong>Brief:</strong> Menerapkan metode yang sama pada Z[√−6] untuk memulihkan keunikan ⟨6⟩ = ⟨2⟩⟨3⟩ = ⟨√−6⟩² dan ⟨10⟩ = ⟨2⟩⟨5⟩ = ⟨2+√−6⟩⟨2−√−6⟩.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan ideal prima P_2, P_3, P_5, P_5' di Z[√−6] dan menguji seluruh hasil kalinya.</p>

  <h4>Poin bahasan</h4>
  <p>P_2 = ⟨2, √−6⟩, P_3 = ⟨3, √−6⟩, P_5 = ⟨5, 2+√−6⟩, P_5' = ⟨5, 2−√−6⟩; berlaku P_2² = ⟨2⟩, P_3² = ⟨3⟩, P_2 P_3 = ⟨√−6⟩ (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨6⟩ = P_2² P_3² = (P_2 P_3)²; ⟨10⟩ = P_2² P_5 P_5' = (P_2 P_5)(P_2 P_5').</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan sifat unik di Z[√−6]: baik 2 maupun 3 sama-sama teramifikasi (⟨2⟩ = P_2², ⟨3⟩ = P_3²), sehingga produk P_2 P_3 kebetulan menjadi ideal utama ⟨√−6⟩!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek ⟨√−6⟩ = P_2 P_3: karena √−6 ∈ P_2 dan √−6 ∈ P_3, maka √−6 ∈ P_2 ∩ P_3 = P_2 P_3 (karena P_2, P_3 koprima!); bandingkan norma 6 = 2·3 ⇒ sama! Latihan: verifikasi ⟨2+√−6⟩ = P_2 P_5 dan ⟨2−√−6⟩ = P_2 P_5' di Z[√−6].</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan kelas [P_2] = [P_3] di grup kelas Z/2Z dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi contoh kedua dari katalog kegagalan Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa P_2 P_3 tidak mungkin utama padahal baik P_2 maupun P_3 sendiri non-utama.</p>

  </details>

  <details>
  <summary><h3>D. Rekonsiliasi panjang berbeda di Z[(1+√−23)/2]</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan bagaimana faktorisasi panjang-3 versus panjang-2 yaitu 8 = 2³ = ((3+√−23)/2)((3−√−23)/2) menyatu menjadi 6 ideal prima!</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguraikan ⟨2⟩ = P_2 P_2' dan ⟨(3+√−23)/2⟩ = P_2³ sehingga keduanya tepat adalah P_2³ P_2'³.</p>

  <h4>Poin bahasan</h4>
  <p>Di O_K = Z[ω] (ω = (1+√−23)/2): ω² − ω + 6 = 0 ≡ ω(ω − 1) (mod 2) ⇒ P_2 = ⟨2, ω⟩ dan P_2' = ⟨2, ω − 1⟩ (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨8⟩ = ⟨2⟩³ = P_2³ P_2'³ = ⟨(3+√−23)/2⟩ · ⟨(3−√−23)/2⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa P_2³ memiliki norma 2³ = 8 dan memuat (3±√−23)/2 (yaitu ω + 1 dan 2 − ω!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ω + 1 = (3+√−23)/2: cek ω + 1 = (ω − 1) + 2 ∈ P_2' ⇒ ⟨ω + 1⟩ = P_2'³! Konjugatnya ⟨2 − ω⟩ = P_2³! Jadi kedua faktorisasi sebenarnya adalah P_2³ · P_2'³! Latihan: cek bahwa orde kelas [P_2] dalam Cl(O_K) adalah tepat 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi panjang faktorisasi; struktur penuh grup kelas Z/3Z dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan paradoks panjang faktor berbeda yang muncul di Bab 4D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa P_2 = P_2' (di sini 2 terbelah, bukan teramifikasi, karena −23 ≡ 1 mod 8!).</p>

  </details>

  <details>
  <summary><h3>E. Faktorisasi ideal di gelanggang real Z[√10]</h3></summary>

  <p><strong>Brief:</strong> Membuktikan rekonsiliasi 6 = 2·3 = (4+√10)(4−√10) di gelanggang bilangan kuadrat real Z[√10].</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguraikan ⟨2⟩ = P_2², ⟨3⟩ = P_3 P_3', dan ⟨4+√10⟩ = P_2 P_3 di Z[√10].</p>

  <h4>Poin bahasan</h4>
  <p>P_2 = ⟨2, √10⟩ (teramifikasi), P_3 = ⟨3, 1+√10⟩, P_3' = ⟨3, 1−√10⟩ (terbelah karena 10 ≡ 1 mod 3) (Hardy &amp; Wright, 2008).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨6⟩ = P_2² P_3 P_3' = (P_2 P_3)(P_2 P_3') = ⟨4+√10⟩⟨4−√10⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek 4 + √10 = 2·2 + √10 ∈ P_2 dan 4 + √10 = 3 + (1+√10) ∈ P_3 ⇒ ⟨4+√10⟩ ⊆ P_2 P_3; bandingkan norma: |16 − 10| = 6 = 2·3 ⇒ sama!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan kemiripan struktur total antara Z[√−5] (d = −5) dan Z[√10] (d = 10): keduanya memiliki h_K = 2 dan kegagalan 6 = 2·3 yang identik secara ideal! Latihan: faktorkan ideal ⟨2⟩, ⟨5⟩, dan ⟨6⟩ di Z[√10].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan unit dasar 3 + √10 (milik Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rekonsiliasi seluruh contoh Bab 4 secara tuntas.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil nilai mutlak norma pada lapangan real (N(4+√10) = 6, tetapi N(2+√10) = −6 yang norma idealnya tetap +6!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Teorema Dedekind-Kummer untuk Pemfaktoran Prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan algoritma resmi paling cepat untuk memfaktorkan ideal utama ⟨p⟩ menjadi ideal-ideal prima di O_K = Z[θ] hanya dengan memfaktorkan polinomial minimal f(x) modulo p!</p>

  <details>
  <summary><h3>A. Pernyataan Teorema Dedekind-Kummer dan syarat indeks p ∤ [O_K : Z[θ]]</h3></summary>

  <p><strong>Brief:</strong> Menyatakan teorema Dedekind–Kummer bahwa faktorisasi f(x) ≡ Π g_i(x)^{e_i} (mod p) tepat berkorespondensi dengan faktorisasi ⟨p⟩ = Π ⟨p, g_i(θ)⟩^{e_i}.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerapkan Teorema Dedekind–Kummer untuk memfaktorkan ⟨p⟩ di sembarang gelanggang kuadrat dan kubik sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Jika O_K = Z[θ] (atau p ∤ [O_K : Z[θ]]) dan f(x) = m_θ(x) terfaktor modulo p sebagai Π g_i(x)^{e_i}, maka ⟨p⟩ = Π P_i^{e_i} dengan P_i = ⟨p, g_i(θ)⟩ dan N(P_i) = p^{deg(g_i)} (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f(x) ≡ ∏ g_i(x)^{e_i} (mod p) ⇒ ⟨p⟩ = ∏ ⟨p, g_i(θ)⟩^{e_i}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 3 tahap: (1) Pastikan p tidak membagi indeks [O_K : Z[θ]]; (2) Faktorkan f(x) mod p menjadi faktor monik tak tereduksi g_i; (3) Bentuk ideal prima P_i = ⟨p, g_i(θ)⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z[√−5] (f(x) = x² + 5): di p = 2, x²+5 ≡ (x+1)² (mod 2) ⇒ ⟨2⟩ = ⟨2, √−5+1⟩² (teramifikasi!). Di p = 3, x²+5 ≡ x²−1 = (x−1)(x+1) (mod 3) ⇒ ⟨3⟩ = ⟨3, √−5−1⟩⟨3, √−5+1⟩ (terbelah!). Di p = 11, x²+5 tak tereduksi mod 11 ⇒ ⟨11⟩ prima (inersia!). Latihan: faktorkan ⟨2⟩, ⟨3⟩, ⟨5⟩, dan ⟨7⟩ di Z[√−6] memakai f(x) = x² + 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh isomorfisme O_K/⟨p⟩ ≅ F_p[x]/(f(x)) dirujuk ke Marcus (2018) Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah pencarian ideal prima dari tebak-tebakan menjadi algoritma mekanis pasti.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Dedekind–Kummer pada Z[√−3] di p = 2 padahal indeks [O_K : Z[√−3]] = 2 habis dibagi 2!</p>

  </details>

  <details>
  <summary><h3>B. Tiga nasib prima rasional p di lapangan kuadrat: terbelah, inersia, teramifikasi</h3></summary>

  <p><strong>Brief:</strong> Mengklasifikasikan perilaku ⟨p⟩ di lapangan kuadrat Q(√d) menjadi tepat tiga kemungkinan berdasarkan simbol Legendre (d_K / p).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan apakah prima p terbelah, inersia, atau teramifikasi di Q(√d) dalam satu detik.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga kasus (p ganjil): (a) p | d_K → teramifikasi (⟨p⟩ = P²); (b) (d/p) = +1 → terbelah (⟨p⟩ = P P̄); (c) (d/p) = −1 → inersia (⟨p⟩ prima) (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>e_i (indeks ramifikasi) dan f_i (derajat inersia) memenuhi Σ e_i f_i = [K : Q] = 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk p = 2: periksa d_K mod 8 — d_K ≡ 1 (mod 8) terbelah; d_K ≡ 5 (mod 8) inersia; d_K ≡ 0 (mod 4) teramifikasi!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Q(√−5) (d_K = −20): teramifikasi hanya di p = 2 dan 5 (pembagi −20!); di p = 3, (−5/3) = (1/3) = +1 (terbelah); di p = 11, (−5/11) = −1 (inersia). Latihan: klasifikasikan p = 2, 3, 5, 7, 11, 13 di Q(√−7) (d_K = −7).</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan hukum pemfaktoran ke ekstensi siklotomik atau kubik memerlukan teori Galois.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung simbol Legendre (Rumpun 04) dengan faktorisasi ideal (Buku 30).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p = 2 selalu teramifikasi (di Q(√−7), d_K = −7 ≡ 1 mod 8 sehingga ⟨2⟩ justru terbelah!).</p>

  </details>

  <details>
  <summary><h3>C. Teorema ramifikasi diskriminan: p teramifikasi ⇔ p | d_K</h3></summary>

  <p><strong>Brief:</strong> Menekankan teorema besar bahwa hanya ada berhingga banyak prima rasional p yang teramifikasi di suatu lapangan bilangan K — tepat para pembagi diskriminan d_K.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan seluruh prima teramifikasi di suatu lapangan bilangan kuadrat hanya dengan memfaktorkan d_K.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh: Q(√−5) (d_K = −20) hanya teramifikasi di {2, 5}; Q(√−19) (d_K = −19) hanya teramifikasi di {19} (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p teramifikasi di O_K ⇔ p | d_K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa faktor prima dari d_K (bukan sekadar d!), karena untuk d ≡ 2, 3 (mod 4) angka 2 selalu muncul di d_K = 4d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Q(√−3), d_K = −3 sehingga p = 2 tidak teramifikasi (⟨2⟩ inersia!). Di Q(√−1), d_K = −4 sehingga hanya p = 2 teramifikasi (⟨2⟩ = ⟨1+i⟩²!). Latihan: daftar seluruh prima yang teramifikasi di Q(√−15), Q(√−14), dan Q(√10).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti umum untuk derajat n memerlukan konsep diferent D_{K/Q}.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan himpunan prima teramifikasi sebagai sifat mendalam diskriminan Bab 2E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan p = 2 teramifikasi di Q(√−3) karena salah melihat d = −3 ≡ 1 mod 4.</p>

  </details>

  <details>
  <summary><h3>D. Contoh pemfaktoran prima pada lapangan kubik Q(∛2)</h3></summary>

  <p><strong>Brief:</strong> Memperluas pandangan pembaca melampaui lapangan kuadrat dengan memfaktorkan ⟨2⟩, ⟨3⟩, ⟨5⟩, dan ⟨7⟩ di Z[∛2] (f(x) = x³ − 2).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung Σ e_i f_i = 3 pada contoh nyata lapangan berderajat 3.</p>

  <h4>Poin bahasan</h4>
  <p>O_K = Z[∛2] (d_K = −108 = −2²·3³); ⟨2⟩ = ⟨∛2⟩³ (ramifikasi total); di p = 5, x³ − 2 ≡ (x − 3)(x² + 3x + 4) (mod 5) (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[∛2]: ⟨2⟩ = P_2³; ⟨3⟩ = ⟨3, ∛2 − 2⟩³; ⟨5⟩ = P_5 Q_5 dengan N(P_5) = 5, N(Q_5) = 25.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu identitas fundamental e_1 f_1 + ... + e_g f_g = 3: pada p = 5, (1)(1) + (1)(2) = 3!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di p = 5, cek (x − 3)(x² + 3x + 4) = x³ − 5x − 12 ≡ x³ − 2 (mod 5)! Jadi ⟨5⟩ terpecah menjadi satu ideal ber-norma 5 dan satu ideal prima ber-norma 25! Latihan: faktorkan ⟨7⟩ di Z[∛2] dengan mengecek apakah 2 adalah residu kubik modulo 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus lapangan kubik non-monogenik (contoh Dedekind).</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan bahwa metode Dedekind–Kummer bekerja mulus di atas derajat 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah kuadratik x² + 3x + 4 benar-benar tak tereduksi modulo 5 (diskriminan 9 − 16 = −7 ≡ 3 bukan kuadrat mod 5!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan langkah operasional Dedekind-Kummer untuk derajat n</h3></summary>

  <p><strong>Brief:</strong> Menyusun checklist praktis 4 langkah untuk memfaktorkan ⟨p⟩ di O_K = Z[θ] serta catatan peringatan tentang kasus non-monogenik.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memverifikasi kelengkapan faktorisasi ideal dengan mengecek hasil kali norma Π N(P_i)^{e_i} = p^n.</p>

  <h4>Poin bahasan</h4>
  <p>Pengecekan wajib: (1) p ∤ [O_K : Z[θ]]; (2) g_i monik tak tereduksi mod p; (3) Σ e_i deg(g_i) = n; (4) Π N(P_i)^{e_i} = p^n (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N(⟨p⟩) = p^n = ∏ p^{e_i f_i}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengakhiri perhitungan, selalu cek jumlah derajat Σ e_i f_i harus sama persis dengan derajat lapangan [K : Q].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z[√−5] (n = 2): bila satu faktor linier x − r ditemukan, faktor lainnya pasti x + r (selisih konjugat). Latihan: rancang tabel faktorisasi ⟨p⟩ untuk p = 2, 3, 5, 7, 11 pada Z[√−14].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan algoritma Round 2 Zassenhaus untuk p pembagi indeks.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebagai kotak alat utama untuk menghitung grup kelas ideal di Bab 12–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila x² + 5 tak tereduksi mod 11, maka tidak ada ideal prima di atas 11 (ada: ideal ⟨11⟩ itu sendiri ber-norma 121!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas Minkowski sebagai Mesin Penghitung Kelas Ideal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara memakai hasil geometri bilangan (Teorema Minkowski, Buku 33) untuk menjamin setiap kelas ideal memuat ideal integral ber-norma kecil ≤ M_K, sehingga grup kelas Cl(O_K) terbukti berhingga!</p>

  <details>
  <summary><h3>A. Pernyataan batas Minkowski M_K dan maknanya</h3></summary>

  <p><strong>Brief:</strong> Memperkenalkan konstanta batas Minkowski M_K yang hanya bergantung pada derajat n, banyak embedding kompleks 2r_2, dan diskriminan d_K.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung batas Minkowski M_K untuk lapangan kuadrat real maupun imajiner.</p>

  <h4>Poin bahasan</h4>
  <p>M_K = (n! / n^n) · (4/π)^{r_2} · √|d_K|; setiap kelas ideal [I] ∈ Cl(O_K) memuat ideal integral J dengan N(J) ≤ M_K (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lapangan kuadrat (n = 2): imajiner (r_2 = 1) ⇒ M_K = (2/π) √|d_K|; real (r_2 = 0) ⇒ M_K = (1/2) √|d_K|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung d_K (Bab 2E); (2) Substitusi ke (2/π)√|d_K| atau (1/2)√d_K; (3) Bulatkan ke bawah menjadi ⌊M_K⌋ untuk daftar prima yang wajib dicek!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung M_K: Z[√−5] (d_K = −20) ⇒ (2/π)√20 ≈ 2,85 ⇒ cukup cek p ≤ 2! Z[√−6] (d_K = −24) ⇒ 3,12 ⇒ cek p ≤ 3! Z[√10] (d_K = 40) ⇒ (1/2)√40 ≈ 3,16 ⇒ cek p ≤ 3! Latihan: hitung ⌊M_K⌋ untuk Q(√−14), Q(√−23), dan Q(√−19).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti geometris Teorema Tubuh Cembung Minkowski sendiri menjadi milik Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung eksplisit satu-satunya untuk menentukan bilangan kelas h_K secara manual.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor (4/π)^{r_2} pada lapangan kuadrat imajiner (atau justru memakainya pada lapangan real!).</p>

  </details>

  <details>
  <summary><h3>B. Bukti bahwa Cl(O_K) adalah grup berhingga</h3></summary>

  <p><strong>Brief:</strong> Merangkai fakta Minkowski (N(J) ≤ M_K) dengan fakta finitness ideal ber-norma ≤ B (Bab 8D) untuk membuktikan |Cl(O_K)| kurang dari ∞.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan dua langkah utama bukti keterhinggaan bilangan kelas h_K.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap kelas di Cl(O_K) diwakili oleh ideal integral J dengan N(J) ≤ M_K; karena hanya ada berhingga ideal ber-norma ≤ M_K, maka grup Cl(O_K) berhingga! (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>h_K = |Cl(O_K)| ≤ |{J ideal integral : N(J) ≤ M_K}| kurang dari ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bahkan lebih kuat: grup Cl(O_K) dibangkitkan seluruhnya oleh kelas-kelas ideal prima [P] dengan N(P) ≤ M_K!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z[√−5], ⌊M_K⌋ = 2! Karena hanya ada satu ideal prima ber-norma ≤ 2 yaitu P_2 = ⟨2, 1+√−5⟩, seluruh grup kelas Cl(Z[√−5]) pasti dibangun oleh [P_2] saja! Latihan: gunakan fakta ini untuk membuktikan bahwa Q(√−1), Q(√−2), Q(√−3), Q(√−7), dan Q(√−11) semuanya punya h_K = 1!</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas analitik Brauer–Siegel atas h_K.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup salah satu teorema puncak dalam seluruh teori bilangan aljabar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila semua ideal prima p ≤ M_K terbelah, maka h_K harus lebih dari 1 (bisa tetap utama seperti di Q(√−7)!).</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi kilat: membuktikan h_K = 1 saat M_K kurang dari 2</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan betapa cepatnya membuktikan sifat UFD untuk d = −1, −2, −3, −7, 2, 3, 5 menggunakan syarat ⌊M_K⌋ = 1.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan 7 gelanggang kuadrat sekaligus sebagai UFD dalam waktu kurang dari 3 menit.</p>

  <h4>Poin bahasan</h4>
  <p>Bila M_K kurang dari 2, satu-satunya ideal ber-norma ≤ M_K adalah O_K sendiri (N = 1) sehingga Cl(O_K) trivial ⇒ h_K = 1 ⇒ UFD! (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M_K kurang dari 2 ⇔ |d_K| kurang dari π² ≈ 9,87 (imajiner) atau d_K kurang dari 16 (real).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek daftar |d_K| kurang dari 9,87: {−3, −4, −7, −8} yaitu Q(√−3), Q(√−1), Q(√−7), Q(√−2)! Cek d_K kurang dari 16 (real): {5, 8, 12, 13} yaitu Q(√5), Q(√2), Q(√3), Q(√13)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 8 lapangan itu otomatis terbukti PID dan UFD tanpa satu pun pembagian Euclid! Untuk d = −11 (M_K = 2,11), cukup cek p = 2 yang ternyata inersia (⟨2⟩ utama!) sehingga h(−11) = 1 juga! Latihan: buktikan h(Q(√6)) = 1 dan h(Q(√17)) = 1 memakai batas Minkowski.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencapai batas ⌊M_K⌋ ≥ 2 membutuhkan pengecekan ideal prima di atas 2, 3, ...</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan efisiensi dramatis batas Minkowski.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira M_K ≥ 2 otomatis berarti h_K ≥ 2 (perlu dicek apakah ideal prima di bawah M_K bersifat utama atau tidak).</p>

  </details>

  <details>
  <summary><h3>D. Prosedur standar 4 langkah menghitung Cl(O_K)</h3></summary>

  <p><strong>Brief:</strong> Menyusun algoritma baku 4 langkah untuk menghitung seluruh struktur grup kelas ideal Cl(O_K) pada lapangan kuadrat mana pun.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjalankan algoritma 4 langkah secara urut pada lapangan Q(√−14) atau Q(√−23).</p>

  <h4>Poin bahasan</h4>
  <p>Langkah: (1) Hitung d_K dan ⌊M_K⌋; (2) Faktorkan semua ⟨p⟩ dengan p ≤ ⌊M_K⌋ memakai Dedekind–Kummer; (3) Uji keutamaan tiap ideal prima P; (4) Tentukan relasi antarkelas [P_i] memakai elemen kecil α ∈ O_K (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembangkit Cl(O_K) = {[P] : P | ⟨p⟩ untuk p ≤ ⌊M_K⌋}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menemukan relasi antarkelas di langkah (4), hitung faktorisasi ideal dari elemen berbentuk a + bω dengan norma kecil hasil kali prima ≤ M_K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z[√−5]: (1) ⌊M_K⌋ = 2; (2) ⟨2⟩ = P_2²; (3) P_2 non-utama (a²+5b² ≠ 2); (4) P_2² = ⟨2⟩ utama ⇒ orde [P_2] = 2 ⇒ Cl(Z[√−5]) ≅ Z/2Z! Latihan: jalankan 4 langkah yang sama untuk membuktikan Cl(Q(√−10)) ≅ Z/2Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk |d_K| lebih dari 200, lebih praktis memakai metode reduksi bentuk kuadratik Gauss.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur sentral yang digunakan langsung pada Bab 13 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada langkah (3) setelah menemukan ideal non-utama tanpa menentukan orde eksak atau relasi antarkelasnya.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan lengkap Cl(Q(√−19)) = 1</h3></summary>

  <p><strong>Brief:</strong> Membuktikan secara tegas menggunakan batas Minkowski bahwa lapangan non-Euclidean terkenal Q(√−19) benar-benar memiliki h_K = 1 (sehingga PID &amp; UFD!).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memverifikasi mengapa p = 2 inersia di Z[(1+√−19)/2] langsung membuktikan h_K = 1.</p>

  <h4>Poin bahasan</h4>
  <p>d_K = −19 ⇒ M_K = (2/π)√19 ≈ 2,77 ⇒ ⌊M_K⌋ = 2; f(x) = x² − x + 5 ≡ x² + x + 1 (mod 2) tak tereduksi ⇒ ⟨2⟩ prima (utama!) (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⌊M_K⌋ = 2, ⟨2⟩ inersia ⇒ Cl(Q(√−19)) = {1} ⇒ h(−19) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup periksa bahwa f(0) = 5 ≡ 1 dan f(1) = 5 ≡ 1 (mod 2) sehingga f(x) tidak punya akar di F_2!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hanya dalam 3 baris, bukti bahwa Z[(1+√−19)/2] adalah PID/UFD tuntas tanpa perlu menguji satu pun elemen selain polinomial x² − x + 5 mod 2! Latihan: buktikan h(Q(√−43)) = 1 (⌊M_K⌋ = 4; cek p = 2 dan p = 3!).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti bahwa Z[(1+√−19)/2] bukan Euclidean sudah diberikan di Bab 6B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat bersama Bab 6B (non-Euclidean), Bab 11A (Dedekind–Kummer), dan Bab 12A (Minkowski).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk d = −19 ≡ 1 (mod 4) polinomial minimalnya adalah x² − x + 5 (bukan x² + 19!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Grup Kelas Ideal Cl(O_K) sebagai Pengukur Kegagalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji struktur aljabar Grup Kelas Ideal Cl(O_K) = Id(O_K) / P(O_K) — baik orde maupun tipe grupnya (seperti Z/2Z, Z/3Z, Z/4Z, dan Z/2Z × Z/2Z) — sebagai ukuran presisi kegagalan UFD.</p>

  <details>
  <summary><h3>A. Definisi grup kuosien Cl(O_K) = Id(O_K) / P(O_K)</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan relasi ekuivalensi ideal I ~ J (αI = βJ untuk suatu α, β ∈ O_K\{0}) dan grup abelian Cl(O_K).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memeriksa apakah dua ideal berada di kelas ekuivalensi yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Subgrup ideal utama P(O_K) ⊆ Id(O_K); kelas identitas [O_K] berisi seluruh ideal utama; invers kelas [I]^{−1} = [Ī] di lapangan kuadrat (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I ~ J ⇔ [I] = [J] ⇔ ∃ α, β ∈ O_K\{0}, ⟨α⟩I = ⟨β⟩J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di Z[√−5], karena ⟨1+√−5⟩ = P_2 P_3 dan P_2² = ⟨2⟩ utama, maka [P_2][P_3] = [O_K] ⇒ [P_3] = [P_2]^{−1} = [P_2]!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil mengejutkan: meskipun P_2 dan P_3 adalah ideal berbeda (ber-norma 2 vs 3), keduanya berada pada kelas ideal yang sama! Latihan: buktikan [P_7] = [P_2] di Z[√−5] memakai elemen 3 + √−5 (N = 14).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi medan kelas Hilbert (Hilbert class field).</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan secara persis tujuan judul buku ini: 'pengukuran kegagalan faktorisasi unik'.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua ideal dalam kelas yang sama harus memiliki norma yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Cl(Q(√−14)) ≅ Z/4Z (kelas siklik orde 4)</h3></summary>

  <p><strong>Brief:</strong> Menjalankan perhitungan lengkap contoh klasik grup kelas siklik orde 4 pada Q(√−14) (d_K = −56).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa orde [P_3] adalah tepat 4 dan [P_3]² = [P_2].</p>

  <h4>Poin bahasan</h4>
  <p>d_K = −56 ⇒ M_K = (2/π)√56 ≈ 4,76 ⇒ ⌊M_K⌋ = 4; prima aktif: 2 dan 3; ⟨2⟩ = P_2², ⟨3⟩ = P_3 P_3' (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√−14]: P_2 = ⟨2, √−14⟩; P_3 = ⟨3, 1+√−14⟩; cek elemen 2 + √−14 (norma 18 = 2 · 3²)!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari N(2 + √−14) = 18 = 2·3² diperoleh ⟨2+√−14⟩ = P_2 P_3² ⇒ [P_3]² = [P_2]^{−1} = [P_2] ≠ [O_K] ⇒ orde [P_3] = 4!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena [P_2] non-utama (a² + 14b² ≠ 2), maka [P_3]² ≠ [O_K], sedangkan [P_3]⁴ = [P_2]² = [O_K]! Jadi Cl(Q(√−14)) ≅ Z/4Z dengan elemen {[O_K], [P_3], [P_2], [P_3']}! Latihan: buktikan pula [P_3] ≠ [P_3'] langsung dari elemen ber-norma 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melanjutkan ke faktorisasi 27 di Z[√−14].</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan grup kelas pertama yang berorde 4 (siklik).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan grup kelas berorde 4 otomatis adalah Z/2Z × Z/2Z tanpa mengecek apakah [P_3]² = [O_K].</p>

  </details>

  <details>
  <summary><h3>C. Contoh grup kelas non-siklik: Z/2Z × Z/2Z pada Q(√−21)</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan contoh grup kelas terkecil yang BUKAN siklik (grup Klein empat) pada d = −21 (d_K = −84).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan setiap pembangkit Cl(Q(√−21)) berorde 2 dan tidak saling sama.</p>

  <h4>Poin bahasan</h4>
  <p>d_K = −84 ⇒ M_K = (2/π)√84 ≈ 5,83 ⇒ ⌊M_K⌋ = 5; prima teramifikasi: 2, 3, 7! Di p = 5: x² + 21 ≡ x² + 1 = (x−2)(x+2) mod 5 (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨2⟩ = P_2², ⟨3⟩ = P_3², ⟨7⟩ = P_7² ⇒ seluruh pembangkit [P_2], [P_3], [P_7] berorde membagi 2!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena N(√−21) = 21 = 3·7, maka ⟨√−21⟩ = P_3 P_7 sehingga [P_3] = [P_7]! Sedangkan P_2 P_3 tidak utama (a² + 21b² = 6 tak bersolusi!), jadi [P_2] ≠ [P_3]!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan demikian Cl(Q(√−21)) = {[O_K], [P_2], [P_3], [P_2 P_3]} ≅ Z/2Z × Z/2Z! (Dan [P_5] = [P_2 P_3] karena elemen 3 + √−21 memiliki norma 30 = 2·3·5). Latihan: faktorkan ⟨3+√−21⟩ untuk membuktikan [P_5] = [P_2 P_3].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada membedakan Z/4Z (Bab 13B) dari Z/2Z × Z/2Z (Bab 13C).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa struktur grup kelas tidak selalu siklik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila h_K = 4, semua lapangan kuadrat punya grup kelas isomorfis.</p>

  </details>

  <details>
  <summary><h3>D. Teorema Carlitz: batas h_K ≤ 2 untuk panjang faktorisasi sama</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan teorema Carlitz (1960) yang memberi makna aritmetik langsung bagi ambang h_K = 2 versus h_K ≥ 3.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengaitkan nilai h_K = 1, 2, dan ≥ 3 dengan tiga tingkat keparahan kegagalan faktorisasi elemen.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga tingkat: h_K = 1 (UFD penuh); h_K = 2 (tidak unik, tetapi semua faktorisasi tak tereduksi berpanjang sama / half-factorial); h_K ≥ 3 (muncul faktorisasi berpanjang berbeda!) (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>h_K = 1 ⇔ UFD; h_K ≤ 2 ⇔ half-factorial domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh kontras yang sudah kita buktikan: Z[√−5] (h = 2: semua faktorisasi 6, 9, 21 panjangnya 2!) vs Z[(1+√−23)/2] (h = 3: elemen 8 punya panjang 2 dan 3!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada h_K = 2, setiap elemen tak tereduksi terdiri dari 1 ideal prima utama ATAU 2 ideal prima non-utama; sehingga tiap pasangan non-utama selalu saling bertukar menjaga jumlah faktor tetap! Latihan: berikan contoh elemen berfaktor panjang berbeda pada Q(√−14) yang memiliki h_K = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh arah konvers Teorema Carlitz (h_K ≥ 3 ⇒ ada panjang berbeda) di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali Bab 4D (panjang 2 vs 3) dengan ukuran formal Grup Kelas Ideal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa h_K = 2 sudah mengizinkan faktorisasi berpanjang 2 dan 3.</p>

  </details>

  <details>
  <summary><h3>E. Tabel ringkasan bilangan kelas h_K untuk d = −1 hingga −23</h3></summary>

  <p><strong>Brief:</strong> Menyajikan tabel acuan lengkap nilai d, d_K, ⌊M_K⌋, h_K, dan struktur grup Cl(O_K) untuk seluruh bilangan bebas kuadrat dari −1 hingga −23.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membandingkan seberapa sering h_K = 1, 2, 3, 4 muncul pada rentang awal lapangan kuadrat imajiner.</p>

  <h4>Poin bahasan</h4>
  <p>Nilai h_K: d=−1(1), −2(1), −3(1), −5(2), −6(2), −7(1), −10(2), −11(1), −13(2), −14(4), −15(2), −17(4), −19(1), −21(4), −22(2), −23(3) (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup kelas berorde 4: d = −14 (Z/4Z), d = −17 (Z/4Z), d = −21 (Z/2Z × Z/2Z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini sebagai alat cek silang saat mengerjakan seluruh soal latihan Bab 10–18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan lonjakan pertama ke non-siklik terjadi di d = −21 (Z/2Z × Z/2Z), sementara h_K = 3 pertama muncul di d = −23 (Z/3Z). Latihan: pilih dua nilai d dari tabel dengan h_K = 2 yang belum dibahas (mis. −13 dan −15) lalu buktikan h_K = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel terbatas pada −23 ≤ d ≤ −1.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan peta referensi cepat untuk Bab 14–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira d = −4, −8, −9, −12, −16, −18, −20 sebagai nilai bebas kuadrat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Hubungan Grup Kelas dengan Bentuk Kuadratik Biner</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaitkan secara singkat teori ideal Dedekind dengan warisan asli Gauss (Disquisitiones Arithmeticae, 1801): klasifikasi bentuk kuadratik biner ax² + bxy + cy² berdiskriminan tetap D.</p>

  <details>
  <summary><h3>A. Pemetaan ideal I ke bentuk kuadratik biner ax² + bxy + cy²</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan bagaimana basis integral {α, β} dari ideal I menghasilkan bentuk kuadratik Q(x, y) = N(xα + yβ) / N(I) berdiskriminan D = d_K.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengubah ideal P_2 = ⟨2, 1+√−5⟩ menjadi bentuk 2x² + 2xy + 3y².</p>

  <h4>Poin bahasan</h4>
  <p>Basis ⟨2, 1+√−5⟩ → N(2x + (1+√−5)y)/2 = ((2x+y)² + 5y²)/2 = 2x² + 2xy + 3y²; diskriminan b² − 4ac = 4 − 24 = −20 = d_K! (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_I(x, y) = N(xα + yβ) / N(I); diskriminan b² − 4ac = d_K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk utama O_K = ⟨1, √−5⟩ menghasilkan x² + 5y² (diskriminan −20). Bentuk non-utama P_2 menghasilkan 2x² + 2xy + 3y² (diskriminan −20).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek jumlah kelas bentuk tereduksi berdiskriminan −20: tepat dua yaitu x² + 5y² dan 2x² + 2xy + 3y² — persis sama dengan h(Q(√−5)) = 2! Latihan: ubah ideal P_2 = ⟨2, √−6⟩ di Z[√−6] menjadi bentuk kuadratik tereduksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan aksi SL_2(Z) dan komposisi Gauss secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori ideal modern Dedekind dengan teori klasik bentuk kuadratik Gauss.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil N(xα + yβ) dengan N(I) sehingga diskriminannya menjadi salah faktor N(I)².</p>

  </details>

  <details>
  <summary><h3>B. Syarat bentuk kuadratik tereduksi (D kurang dari 0)</h3></summary>

  <p><strong>Brief:</strong> Menyatakan syarat sederhana Gauss −a kurang dari b ≤ a ≤ c (dengan b ≥ 0 bila a = c) untuk mendaftar seluruh kelas ideal berdiskriminan D kurang dari 0.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mencari semua bentuk kuadratik tereduksi untuk D = −20, −23, dan −24.</p>

  <h4>Poin bahasan</h4>
  <p>Dari b² − 4ac = D dan |b| ≤ a ≤ c diperoleh batas ketat a ≤ √(|D|/3) (Hardy &amp; Wright, 2008).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Terreduksi (D kurang dari 0): −a kurang dari b ≤ a ≤ c, dengan b ≥ 0 bila a = c; berlaku 3a² ≤ |D|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung batas atas ⌊√(|D|/3)⌋; (2) Uji semua a positif ≤ batas dan b dengan −a kurang dari b ≤ a berparitas sama dengan D; (3) Hitung c = (b² − D)/(4a) dan pastikan c bulat dengan c ≥ a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk D = −23: ⌊√(23/3)⌋ = 2. Cek a = 1: b = 1 → c = 6 (x²+xy+6y²). Cek a = 2: b = ±1 → c = 3 (2x²+xy+3y² dan 2x²−xy+3y²). Total 3 bentuk ⇒ h(−23) = 3! Latihan: cari seluruh bentuk kuadratik tereduksi untuk D = −24 dan D = −56.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk diskriminan negatif D kurang dari 0.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alternatif hitung h_K yang sering lebih cepat daripada batas Minkowski.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat b ≥ 0 ketika a = c sehingga menghitung ganda dua bentuk ekuivalen.</p>

  </details>

  <details>
  <summary><h3>C. Kapan prima p terwakili oleh x² + 5y² vs 2x² + 2xy + 3y²</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan secara tuntas mengapa prima p terbelah di Z[√−5] selalu terwakili oleh tepat salah satu dari dua bentuk: x² + 5y² atau 2x² + 2xy + 3y².</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memprediksi apakah 29, 31, atau 41 terwakili oleh x² + 5y² atau 2x² + 2xy + 3y².</p>

  <h4>Poin bahasan</h4>
  <p>Jika P | ⟨p⟩ utama → p = N(α) = x² + 5y² (p ≡ 1, 9 mod 20); jika P non-utama → P ~ P_2 → p = 2x² + 2xy + 3y² (p ≡ 3, 7 mod 20) (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p ∈ {1, 9} mod 20 ⇒ p = x² + 5y²; p ∈ {3, 7} mod 20 ⇒ p = 2x² + 2xy + 3y².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ini menjelaskan secara menyeluruh mengapa di Bab 4E prima 3 dan 7 gagal ditulis x² + 5y² tetapi 2·3 = 6 dan 2·7 = 14 berhasil!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji p = 23 (≡ 3 mod 20): untuk (x, y) = (−2, 3), diperoleh 2(−2)² + 2(−2)(3) + 3(3)² = 8 − 12 + 27 = 23. Uji p = 29 (≡ 9 mod 20): 29 = 3² + 5·2² ✓! Latihan: nyatakan p = 41 dan p = 43 dalam bentuk yang sesuai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melanjutkan ke syarat kongruensi umum untuk h_K ≥ 3 (seperti p = x² + 27y²).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup teka-teki klasik representasi prima yang dimulai pada Bab 4E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila p ≡ 1, 3, 7, 9 (mod 20) maka p selalu bisa ditulis sebagai x² + 5y².</p>

  </details>

  <details>
  <summary><h3>D. Daftar semua bilangan kuadrat imajiner berkelas h_K = 2</h3></summary>

  <p><strong>Brief:</strong> Menyatakan hasil Baker dan Stark (1971) bahwa terdapat tepat 18 lapangan kuadrat imajiner dengan bilangan kelas h_K = 2.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyebutkan beberapa nilai awal d dengan h_K = 2 dan membedakannya dari daftar 9 bilangan Heegner.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar 18 nilai d (bebas kuadrat negatif) dengan h_K = 2: −5, −6, −10, −13, −15, −22, −35, −37, −51, −58, −91, −115, −123, −187, −235, −267, −403, −427 (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>h(Q(√d)) = 2 (d kurang dari 0 bebas kuadrat) ⇔ 18 nilai di atas; nilai terbesar d = −427.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan sifat luar biasa: setelah h_K = 1 (9 buah, maks −163) dan h_K = 2 (18 buah, maks −427), setiap bilangan kelas h tertentu hanya memiliki berhingga banyak lapangan kuadrat imajiner (teorema Heilbronn, 1934)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Enam nilai terkecil adalah −5, −6, −10, −13, −15, dan −22 — dan keempat nilai pertamanya sudah pernah kita jumpai langsung pada buku ini! Latihan: hitung diskriminan d_K dan ⌊M_K⌋ untuk d = −13 dan d = −15.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti Baker–Stark–Heilbronn di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kelanjutan alami dari Teorema Heegner–Baker–Stark (Bab 6A).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa −427 ≡ 3 (mod 4) berarti Z[√−427] memiliki h = 2 (yang h = 2 adalah gelanggang penuh Z[(1+√−427)/2]!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan kaitan historis Gauss–Kummer–Dedekind</h3></summary>

  <p><strong>Brief:</strong> Menyatukan tiga tradisi besar abad ke-19 ke dalam satu peta korespondensi: bentuk kuadratik (Gauss), bilangan ideal (Kummer), dan ideal modern (Dedekind).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu merangkum evolusi historis dari kegagalan UFD hingga struktur Grup Kelas Ideal modern.</p>

  <h4>Poin bahasan</h4>
  <p>Evolusi 1801 (Gauss: komposisi bentuk) → 1847 (Kummer: bilangan ideal untuk FLT) → 1871 (Dedekind: ideal dan faktorisasi unik) → 1966–67 (Baker–Stark: penyelesaian h = 1) (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta paralel: h(D) Gauss = |Cl(O_K)| Dedekind = ukuran kegagalan UFD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bagan kronologis singkat untuk melihat mengapa satu masalah saja melahirkan seluruh disiplin teori bilangan aljabar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa Gauss telah menghitung ratusan h(D) enam puluh tahun sebelum Dedekind mendefinisikan ideal secara formal! Latihan: susun esai singkat 1 halaman yang membandingkan konsep 'kelas bentuk' Gauss dan 'kelas ideal' Dedekind.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada garis besar konseptual sejarah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok teori inti Bab 9–14 sebelum memasuki latihan pemecahan masalah dan audit Bab 15–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memandang teori bentuk kuadratik dan teori ideal sebagai dua cabang yang sama sekali terpisah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Persamaan Diophantine dengan Bantuan Ideal dan UFD</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara elegan menyelesaikan persamaan Diophantine seperti y² + 2 = x³ dan y² + 5 = x³ menggunakan faktorisasi di O_K, termasuk kapan kegagalan UFD wajib ditangani dengan grup kelas!</p>

  <details>
  <summary><h3>A. Menyelesaikan y² + 2 = x³ menggunakan UFD di Z[√−2]</h3></summary>

  <p><strong>Brief:</strong> Mempraktikkan langkah klasik Fermat/Euler menyelesaikan y² + 2 = x³ dengan memfaktorkannya menjadi (y + √−2)(y − √−2) = x³ di dalam gelanggang UFD Z[√−2].</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menemukan seluruh solusi bulat (x, y) = (3, ±5) dari y² + 2 = x³.</p>

  <h4>Poin bahasan</h4>
  <p>UFD Z[√−2] (h = 1, unit {±1}); pembuktian koprima (y+√−2) dan (y−√−2); penyamaan y + √−2 = (a + b√−2)³ (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>y² + 2 = x³ ⇒ y + √−2 = (a + b√−2)³ = (a³ − 6ab²) + (3a²b − 2b³)√−2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan bagian imajiner: 1 = b(3a² − 2b²). Karena a, b ∈ Z, maka b = ±1; uji 3a² − 2 = 1 → a = ±1 (dan 3a² − 2 = −1 tak bersolusi!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Substitusi a = ±1, b = 1 menghasilkan y = a(a² − 6b²) = ±5 dan x = a² + 2b² = 3! Jadi satu-satunya solusi bulat adalah (x, y) = (3, ±5)! Latihan: selesaikan y² + 1 = x³ di Z[i] menggunakan metode identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib selalu mengecek apakah gelanggang O_K benar-benar UFD sebelum menulis faktor = u · α³!</p>

  <h4>Keterkaitan</h4>
  <p>Memberi tolok ukur 'kasus mulus' sebelum masuk ke kasus non-UFD di Subbab 15B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa faktor y + √−2 dan y − √−2 saling koprima (khususnya kasus y genap harus ditolak mod 4!).</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan y² + 5 = x³ saat Z[√−5] BUKAN UFD</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan keajaiban bahwa meski Z[√−5] bukan UFD (h = 2), kita tetap dapat menyelesaikan y² + 5 = x³ memakai faktorisasi ideal karena fpb(3, h) = fpb(3, 2) = 1!</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan persamaan y² + 5 = x³ tidak memiliki solusi bulat sama sekali.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah: (1) Buktikan ⟨y+√−5⟩ dan ⟨y−√−5⟩ koprima (kasus y ganjil gagal mod 4!); (2) Dari ⟨y+√−5⟩⟨y−√−5⟩ = ⟨x⟩³ diperoleh ⟨y+√−5⟩ = I³; (3) Karena fpb(3, 2) = 1, [I]³ = [O_K] ⇒ [I] = [O_K] ⇒ I UTAMA! (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨y + √−5⟩ = I³ ∧ h_K = 2 ⇒ fpb(3, 2) = 1 ⇒ I = ⟨a + b√−5⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan y + √−5 = (a + b√−5)³ ⇒ 1 = b(3a² − 5b²). Jika b = 1: 3a² = 6 (tak ada solusi bulat!); jika b = −1: 3a² = 4 (tak ada solusi bulat!) ⇒ kontradiksi!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hanya karena h(Q(√−5)) = 2 koprima dengan eksponen 3, seluruh bahaya non-UFD lenyap dalam satu baris argumen grup Lagrange! Persamaan y² + 5 = x³ terbukti tidak memiliki solusi bulat! Latihan: buktikan pula y² + 6 = x³ tidak memiliki solusi bulat (h(−6) = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Trik fpb(p, h_K) = 1 hanya bekerja bila p ∤ h_K (bandingkan dengan prima reguler Kummer di Bab 5D!).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara brilian argumen Kummer (Bab 5D), Grup Kelas (Bab 13), dan persamaan Diophantine.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis y + √−5 = (a + b√−5)³ tanpa membenarkannya melalui fpb(3, h_K) = 1.</p>

  </details>

  <details>
  <summary><h3>C. Kasus sulit: kapan eksponen membagi bilangan kelas (p | h_K)</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan peringatan keras lewat y² + 23 = x³ (di mana h = 3 membagi eksponen 3!) bahwa metode naif gagal menemukan solusi (3, ±2)!</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa pada y² + 23 = x³, ideal I dari ⟨y+√−23⟩ = I³ bersifat NON-utama untuk solusi (3, 2).</p>

  <h4>Poin bahasan</h4>
  <p>Pada (x, y) = (3, 2): 2² + 23 = 27 = 3³; di Z[(1+√−23)/2], ideal ⟨2+√−23⟩ ber-norma 27 = 3³, dan faktornya P_3³ bersifat utama padahal P_3 non-utama! (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[(1+√−23)/2]: y² + 23 = x³ punya solusi (3, ±2) di mana ⟨2 + √−23⟩ = P_3³ dengan P_3 NON-utama!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek bahayanya: jika seseorang memaksa menulis 2 + √−23 = (a + bω)³, ia tidak akan pernah menemukan solusi (3, 2) karena 2 + √−23 bukan pangkat tiga elemen mana pun di Z[ω]!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inilah tepat alasan mengapa bukti Lamé gagal pada p = 37 (karena 37 | h_37): ideal utama I^p tidak memaksa I menjadi ideal utama saat p | h_K! Latihan: periksa norma elemen 2 + √−23 dan tunjukkan tidak ada elemen α ∈ Z[(1+√−23)/2] dengan α³ = 2 + √−23.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kurva eliptik untuk menyelesaikan y² + 23 = x³ secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas metode faktorisasi ideal dan mengapa p ∤ h_K bukan sekadar formalitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa contoh tandingan pada persamaan y² + d = x³ selalu muncul hanya saat h_K lebih dari 3.</p>

  </details>

  <details>
  <summary><h3>D. Menggunakan metode fpb(n, h_K) = 1 untuk y² + 11 = x³</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan secara komparatif keluarga persamaan Mordell y² + k = x³ dengan memeriksa nilai k = 2, 5, 6, 11, dan 23.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memilih metode pembuktian yang sah untuk suatu nilai k berdasarkan nilai h(Q(√−k)).</p>

  <h4>Poin bahasan</h4>
  <p>Tabel cepat: k=2 (h=1, sah), k=5 (h=2, sah untuk x³), k=6 (h=2, sah untuk x³), k=11 (h=1, tetapi hati-hati bentuk ω=(1+√−11)/2!), k=23 (h=3, GAGAL untuk x³!) (Hardy &amp; Wright, 2008).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah untuk y² + k = x^p: p ∤ h(Q(√−k)) DAN periksa kasus y, k tak koprima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk k = 11, O_K = Z[(1+√−11)/2] (bukan Z[√−11]!), sehingga wajib memperhitungkan kemungkinan pecahan setengah pada y + √−11 = ((a+b√−11)/2)³!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 11, solusi (3, ±4) memang berasal dari bentuk pecahan: ((−1+√−11)/2)³ = (−1+33 + (3−11)√−11)/8 = (32 − 8√−11)/8 = 4 − √−11 (dengan N((−1+√−11)/2) = (1+11)/4 = 3). Latihan: selesaikan penuh y² + 11 = x³ di Z[(1+√−11)/2].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus y² − k = x³ (di mana unit tak hingga menambah kompleksitas).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh pelajaran Bab 1D, Bab 6A, dan Bab 15B–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan y² + 11 = x³ di dalam Z[√−11] sehingga melewatkan solusi sejati (x, y) = (3, ±4).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pemakaian faktorisasi di O_K untuk Diophantine</h3></summary>

  <p><strong>Brief:</strong> Menyusun checklist wajib 4 butir sebelum memakai teknik penyamaan pangkat 'ab = z^n ⇒ a = u α^n' di persamaan Diophantine.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengaudit solusi persamaan Diophantine aljabar untuk menemukan asumsi tersembunyi yang tidak sah.</p>

  <h4>Poin bahasan</h4>
  <p>Empat syarat wajib: (1) Pakai gelanggang penuh O_K; (2) Buktikan ideal ⟨a⟩ dan ⟨b⟩ koprima; (3) Pastikan n ∤ h_K; (4) Perhitungkan seluruh unit u ∈ O_K^× (terutama bila u ≠ ±1 atau tak hingga) (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist: [O_K penuh] ∧ [⟨a⟩ + ⟨b⟩ = O_K] ∧ [fpb(n, h_K) = 1] ∧ [cek semua u ∈ O_K^×].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila salah satu dari 4 syarat gagal, hentikan metode penyamaan pangkat dan tangani kasus pengecualian secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pelanggaran syarat (4): pada Z[ω] (unit 6 buah), pangkat tiga tidak menyerap unit ω, sehingga harus diuji u ∈ {1, ω, ω²}! Latihan: temukan syarat mana yang dilanggar pada 2 klaim palsu penyelesaian y² + 23 = x³ dan y² + 1 = x⁵.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada metode faktorisasi elemen/ideal aljabar standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebagai standar disiplin bagi penyelesaian Diophantine Buku 20–23.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor unit u pada lapangan dengan lebih dari 2 unit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Struktur Ordo Non-Maksimal dan Subgelanggang Z[√d]</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara ringkas fenomena subgelanggang (ordo) O_f = Z + f O_K di dalam gelanggang penuh O_K — menjelaskan mengapa Z[√−3] gagal meskipun berada di dalam Z[ω].</p>

  <details>
  <summary><h3>A. Definisi konduktor f dan ordo O_f = Z + f O_K</h3></summary>

  <p><strong>Brief:</strong> Mendefinisikan ordo berkonduktor f ≥ 1 di dalam lapangan kuadrat dan menunjukkan O_K sendiri adalah kasus maksimal f = 1.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan nilai konduktor f dari Z[√d] di dalam O_K.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk d ≡ 1 (mod 4), O_K = Z[(1+√d)/2], sehingga Z[√d] = Z + 2 O_K memiliki konduktor f = 2; untuk d ≡ 2, 3 (mod 4), f = 1 (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>O_f = Z + f O_K = {a + bfω : a, b ∈ Z}; indeks aditif [O_K : O_f] = f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek diskriminan ordo: d(O_f) = f² · d_K! Misalnya untuk Z[√−3], f = 2 dan d_K = −3 ⇒ d(Z[√−3]) = 4(−3) = −12.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z[√−7] memiliki f = 2 dan diskriminan −28; Z[√−19] memiliki f = 2 dan diskriminan −76; Z[2i] memiliki f = 2 dan diskriminan −16. Latihan: tentukan konduktor dan diskriminan dari Z[3i] dan Z[√5].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas formula kelas ideal umum h(O_f) dari h(O_K) secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara struktural perbedaan yang pertama kali muncul pada Bab 1D–E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap subgelanggang Z[√d] berdiskriminan sama dengan d_K.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa faktorisasi ideal gagal di ordo non-maksimal O_f</h3></summary>

  <p><strong>Brief:</strong> Menunjukkan contoh konkret kegagalan sifat invertibel ideal pada konduktor f: ideal P = ⟨f, fω⟩ di O_f tidak memiliki invers ideal di O_f!</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa ideal ⟨2, 1+√−3⟩ di Z[√−3] memenuhi P² = ⟨2⟩P ≠ ⟨2⟩.</p>

  <h4>Poin bahasan</h4>
  <p>Di Z[√−3], hitung P = ⟨2, 1+√−3⟩: P² = ⟨4, 2+2√−3, −2+2√−3⟩ = ⟨2⟩⟨2, 1+√−3, −1+√−3⟩ = ⟨2⟩P! Jika P invertibel, pembatalan memberi P = O_f (kontradiksi!) (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√−3]: P² = ⟨2⟩ · P (pelanggaran hukum pembatalan ideal!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: sifat pembatalan ideal I J = I K ⇒ J = K gagal tepat pada ideal yang tidak koprima terhadap konduktor ⟨f⟩!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−3], ideal ⟨2⟩ tidak dapat difaktorkan menjadi produk ideal prima mana pun karena ⟨2⟩ ⊂ P dan P² = 2P (sehingga P tidak membagi 2 secara bersih!). Latihan: buktikan ideal P = ⟨2, 2i⟩ di Z[2i] memenuhi P² = ⟨2⟩P.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori ideal invertibel yang koprima terhadap f hanya disinggung singkat di Subbab 16C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh tandingan nyata untuk aksioma ke-2 Domain Dedekind di Bab 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira faktorisasi ideal unik Dedekind tetap berlaku pada Z[√−3] dan Z[2i].</p>

  </details>

  <details>
  <summary><h3>C. Ideal yang koprima terhadap konduktor tetap terfaktor unik</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan secara konseptual bahwa masalah di O_f terisolasi hanya pada prima pembagi konduktor f; seluruh ideal koprima terhadap f tetap terfaktor unik.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan ideal 'aman' (koprima dengan f) dari ideal 'singular' (tidak koprima dengan f).</p>

  <h4>Poin bahasan</h4>
  <p>Jika I + f O_f = O_f, maka I berkorespondensi 1–1 secara perkalian dengan ideal di O_K yang koprima terhadap f O_K (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Z[√−3] (f = 2): seluruh ideal ber-norma ganjil tetap terfaktor unik menjadi ideal prima!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa norma N(I): bila fpb(N(I), f) = 1, maka I aman dan invertibel; bila fpb(N(I), f) lebih dari 1, perlu waspada!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−3], ideal ⟨3⟩ = ⟨√−3⟩² dan ⟨7⟩ = ⟨2+√−3⟩⟨2−√−3⟩ tetap terfaktor unik seperti di Z[ω] karena 3 dan 7 koprima terhadap f = 2! Latihan: uji keutamaan dan faktorisasi ⟨5⟩ dan ⟨7⟩ di Z[√−3].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kurva eliptik CM yang menggunakan ordo O_f.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan paradoks mengapa sebagian sifat aritmetik di Z[√−3] masih terasa normal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh teori ideal gagal total di Z[√−3] bahkan untuk bilangan ganjil.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung bilangan kelas h(O_f) untuk d = −3, −7 (f = 2)</h3></summary>

  <p><strong>Brief:</strong> Menyajikan contoh kontras menarik: meskipun Z[√−7] memiliki konduktor f = 2, bilangan kelasnya tetap h(Z[√−7]) = 1 menurut rumus kelas ordo Dedekind.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menggunakan rumus Dedekind untuk memeriksa perbedaan h(Z[√−3]) dan h(Z[√−7]).</p>

  <h4>Poin bahasan</h4>
  <p>Rumus kelas ordo h(O_f) = h(O_K) · (f / [O_K^× : O_f^×]) · Π_{p|f} (1 − (d_K/p)/p) (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d = −3, f = 2: h = 1 · (2/3) · (1 − (−1)/2) = (2/3)(3/2) = 1. Untuk d = −7, f = 2: h = 1 · (2/1) · (1 − (1)/2) = 2(1/2) = 1!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa faktor [O_K^× : O_f^×] untuk d = −3: Z[ω] punya 6 unit, Z[√−3] hanya punya 2 unit, jadi indeks unit = 3!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kontras yang benar-benar gagal: d = −11, f = 2 (Z[√−11]): (d_K/2) = (−11/2) = −1 (inersia), indeks unit = 1 ⇒ h(Z[√−11]) = 1 · 2 · (1 + 1/2) = 3! Latihan: hitung h(Z[√−19]) dan bandingkan dengan h(Q(√−19)) = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya digunakan untuk ilustrasi perbandingan ordo vs gelanggang maksimal.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan betapa kuatnya pengaruh konduktor f terhadap struktur kelas.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor indeks unit [O_K^× : O_f^×] = 3 pada d = −3 atau = 2 pada d = −1.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan disiplin penggunaan O_K versus subgelanggang</h3></summary>

  <p><strong>Brief:</strong> Menegaskan aturan emas teori bilangan aljabar: selalu kerjakan teorema Dedekind, Minkowski, dan faktorisasi unik di gelanggang penuh O_K.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memilih gelanggang kerja yang tepat untuk suatu lapangan Q(√d) sebelum memulai perhitungan.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan: d ≡ 1 (mod 4) → pakai Z[(1+√d)/2]; d ≡ 2, 3 (mod 4) → pakai Z[√d] (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>O_K = Z[ω] dengan ω = (1+√d)/2 (d ≡ 1 mod 4) atau ω = √d (d ≡ 2, 3 mod 4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa d mod 4 sebagai baris pertama sebelum menghitung norma, unit, diskriminan, atau ideal!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh uji 4 bilangan negatif: −5 ≡ 3 (pakai √−5), −6 ≡ 2 (pakai √−6), −7 ≡ 1 (pakai (1+√−7)/2!), −11 ≡ 1 (pakai (1+√−11)/2!). Latihan: tuliskan basis O_K untuk d = 13, 14, 15, dan 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk derajat n ≥ 3, pencarian basis integral bisa lebih halus daripada aturan mod 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teknis ordo non-maksimal sebelum masuk ke Bab 17 (Audit).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa dalam modulo 4 bilangan negatif −5 bersisa 3 (bukan −1 tanpa konversi), dan −7 bersisa 1 (bukan 3!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Audit Kekeliruan Umum pada Gelanggang Bilangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit lima sumber kesalahan paling sering terjadi dalam teori bilangan aljabar dasar: asumsi UFD diam-diam, arah inklusi ideal, syarat Dedekind–Kummer, penentuan O_K, dan norma lapangan real.</p>

  <details>
  <summary><h3>A. Salah menggunakan d mod 4 untuk bilangan negatif</h3></summary>

  <p><strong>Brief:</strong> Mendiagnosis kekeliruan paling konyol namun sangat sering terjadi: salah menentukan −5 mod 4 atau −7 mod 4 sehingga memilih gelanggang O_K yang keliru.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memastikan residu modulo 4 yang tepat untuk sembarang bilangan bulat negatif.</p>

  <h4>Poin bahasan</h4>
  <p>−7 = (−2)(4) + 1 ≡ 1 (mod 4) (sehingga pakai (1+√−7)/2!); −5 = (−2)(4) + 3 ≡ 3 (mod 4) (sehingga pakai √−5!) (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan aman: tambahkan kelipatan 4 positif hingga berada di {0, 1, 2, 3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji pula secara langsung: untuk α = (1+√d)/2, hitung N(α) = (1 − d)/4; ia bulat jika dan hanya jika d ≡ 1 (mod 4)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji d = −19: (1 − (−19))/4 = 20/4 = 5 (BULAT ⇒ pakai (1+√−19)/2!). Uji d = −14: (1 − (−14))/4 = 15/4 (bukan bulat ⇒ pakai √−14!). Latihan: uji d = −23, −29, −31, dan −33 memakai rumus (1 − d)/4.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk d bebas kuadrat.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan fatal di baris pertama setiap soal teori bilangan aljabar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa karena 7 ≡ 3 (mod 4), maka −7 juga ≡ 3 (mod 4).</p>

  </details>

  <details>
  <summary><h3>B. Mengira ideal prima = ideal utama</h3></summary>

  <p><strong>Brief:</strong> Membedakan secara tajam antara sifat prima (ideal) dan sifat utama (ideal yang dibangkitkan oleh 1 elemen).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memberikan contoh ideal prima non-utama dan ideal utama non-prima di Z[√−5].</p>

  <h4>Poin bahasan</h4>
  <p>Di Z[√−5]: P_2 = ⟨2, 1+√−5⟩ adalah ideal prima NON-utama; ⟨2⟩ adalah ideal utama NON-prima! (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua sifat independen: {Prima, Non-Prima} × {Utama, Non-Utama}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat kuadran penuh di Z[√−5]: (1) Utama &amp; Prima: ⟨11⟩; (2) Utama &amp; Non-Prima: ⟨2⟩; (3) Non-Utama &amp; Prima: P_2 = ⟨2, 1+√−5⟩; (4) Non-Utama &amp; Non-Prima: P_2 P_3² = ⟨1+√−5⟩ P_3 (sebab [P_2 P_3²] = [P_2] = [P_3] ≠ [O_K] dan merupakan hasil kali dua ideal sejati).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memiliki contoh di keempat kuadran sekaligus membuktikan kedua sifat benar-benar berbeda! Latihan: carilah satu contoh ideal pada masing-masing keempat kuadran di Z[√−6].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak ada contoh ideal non-utama di dalam Z atau Z[i].</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan pemahaman konseptual Bab 7D dan Bab 8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut ideal ⟨2⟩ sebagai ideal prima hanya karena 2 elemen tak tereduksi di Z[√−5].</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan tanda mutlak norma pada lapangan kuadrat real</h3></summary>

  <p><strong>Brief:</strong> Mencegah galat tanda ketika membandingkan N(α) dengan N(⟨α⟩) atau memeriksa syarat ketaktereduksian di Z[√d] untuk d lebih dari 0.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa α tak tereduksi bila N(α) = −p (norma negatif prima).</p>

  <h4>Poin bahasan</h4>
  <p>Di Z[√10], N(2 + √10) = 4 − 10 = −6; nilai mutlaknya 6, dan persamaan a² − 10b² = ±2, ±3 yang wajib diuji (bukan hanya +2, +3!) (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lapangan real: uji |N(β)| = m ⇔ N(β) = +m ATAU N(β) = −m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kegagalan mengecek kasus negatif (−m) bisa membuat sebuah bukti ketaktereduksian menjadi cacat atau melewatkan faktor sejati!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√2], N(1+√2) = −1 tetapi 1+√2 tetap UNIT karena |N| = 1! Di Z[√3], N(1+√3) = −2, sehingga 1+√3 tak tereduksi (dan prima!) karena |−2| = 2 prima. Latihan: uji ketaktereduksian 3 + √10 di Z[√10] dengan mengecek baik +1, −1 maupun faktor 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjadi isu saat d lebih dari 0.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat ketelitian Bab 2A–C dan Bab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyelesaikan a² − db² = +2 lalu menyimpulkan tak ada elemen bernorma ±2 padahal a² − db² = −2 punya solusi.</p>

  </details>

  <details>
  <summary><h3>D. Salah arah inklusi keterbagian ideal dan pembatalan</h3></summary>

  <p><strong>Brief:</strong> Mendiagnosis kekeliruan saat menggunakan I ⊆ J untuk membagi serta saat membatalkan ideal di ordo non-maksimal.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memperbaiki klaim palsu seperti '⟨6⟩ | ⟨2⟩' atau 'P_2² = 2P_2 ⇒ P_2 = ⟨2⟩'.</p>

  <h4>Poin bahasan</h4>
  <p>Benar: ⟨6⟩ ⊂ ⟨2⟩ berarti ⟨2⟩ | ⟨6⟩. Pembatalan IJ = IK ⇒ J = K hanya sah untuk ideal invertibel (semua ideal tak nol di O_K, bukan di Z[√−3]!) (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>J ⊆ I ⇔ I | J; pembatalan sah ⇔ I invertibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali melihat tanda '⊆', ingatlah bahwa himpunan yang lebih KECIL adalah kelipatan dari himpunan yang lebih BESAR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam Z biasa: 6Z = {..., −6, 0, 6, ...} jauh lebih jarang (kecil) daripada 2Z = {..., −2, 0, 2, ...}, dan memang 2 | 6! Latihan: perbaiki tiga pernyataan keterbagian ideal yang sengaja dibalik arahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan galat notasi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan disiplin Bab 7C dan Bab 16B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ⟨2⟩ ⊆ ⟨6⟩ saat ingin menyatakan 2 membagi 6.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pemakaian Teorema Dedekind-Kummer</h3></summary>

  <p><strong>Brief:</strong> Menyusun checklist wajib untuk memastikan syarat p ∤ [O_K : Z[θ]] terpenuhi sebelum memfaktorkan polinomial minimal mod p.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mendeteksi kapan polinomial minimal harus diganti sebelum menggunakan Dedekind–Kummer.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh wajib: pada Q(√−7) dengan p = 2, f(x) = x² + 7 gagal dipakai (karena 2 | [O_K : Z[√−7]]); ganti menjadi g(x) = x² − x + 2 ≡ x(x − 1) (mod 2) yang sah! (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah: pakai polinomial minimal dari pembangkit penuh O_K = Z[ω].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga cek cepat: (1) Hitung d mod 4; (2) Tulis m_ω(x); (3) Faktorkan m_ω(x) modulo p menjadi faktor monik tak tereduksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan hasil salah dan benar di Q(√−7) untuk p = 2: x² + 7 ≡ (x+1)² (mod 2) (salah: meramalkan teramifikasi!); yang benar x² − x + 2 ≡ x(x−1) (mod 2) (benar: terbelah ⟨2⟩ = P_2 P̄_2!). Latihan: faktorkan ⟨2⟩ di Q(√−15) dan Q(√−23) dengan m_ω(x) yang benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada lapangan kuadrat yang selalu monogenik O_K = Z[ω].</p>

  <h4>Keterkaitan</h4>
  <p>Menyelamatkan pembaca dari kesalahan fatal paling populer pada Bab 11A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan x² − d mod 2 untuk lapangan dengan d ≡ 1 (mod 4).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Integratif dan Jembatan ke Buku 31–33</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh perangkat Buku 30—O_K, norma, unit, kegagalan UFD, Dedekind–Kummer, batas Minkowski, Grup Kelas Ideal, bentuk kuadratik, dan Diophantine—dalam 6 studi kasus integratif.</p>

  <details>
  <summary><h3>A. Audit penuh lapangan Q(√−15) (d_K = −15, h = 2)</h3></summary>

  <p><strong>Brief:</strong> Menjalankan seluruh alur 4 langkah Bab 12D dari nol hingga selesai untuk membuktikan Cl(Q(√−15)) ≅ Z/2Z dan merekalisasikan kegagalan faktorisasi 4 = 2·2.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyusun laporan audit lengkap satu halaman untuk Q(√−15).</p>

  <h4>Poin bahasan</h4>
  <p>d = −15 ≡ 1 (mod 4) ⇒ O_K = Z[ω], ω = (1+√−15)/2, m_ω(x) = x² − x + 4; d_K = −15; ⌊M_K⌋ = ⌊(2/π)√15⌋ = 2 (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di p = 2: x² − x + 4 ≡ x(x − 1) (mod 2) ⇒ ⟨2⟩ = P_2 P̄_2 dengan P_2 = ⟨2, ω⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan P_2 non-utama: N(a + bω) = a² + ab + 4b² = 2 tidak punya solusi bulat! Selanjutnya hitung ω² − ω + 4 = 0 ⇒ ω(ω − 1) = −4 ⇒ ⟨ω⟩⟨ω − 1⟩ = ⟨4⟩ = P_2² P̄_2²!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terlihat kegagalan UFD klasik: 4 = 2·2 = ω(1−ω) di Z[ω] (semua ber-norma 4, tak tereduksi)! Dan bukti Cl(Q(√−15)) ≅ Z/2Z selesai karena P_2 non-utama, N(ω) = 4, ω ∈ P_2 = ⟨2, ω⟩, dan ω ∉ P̄_2 = ⟨2, 1−ω⟩, sehingga ⟨ω⟩ = P_2² (utama!) dan orde [P_2] = 2. Latihan: lengkapi verifikasi ⟨1−ω⟩ = P̄_2² dan ubah P_2 menjadi bentuk kuadratik 2x² + xy + 2y².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melanjutkan ke perhitungan untuk d = −35 atau d = −51.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1, 2, 4, 10, 11, 12, 13, dan 14 dalam satu proyek tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Z[√−15] alih-alih Z[(1+√−15)/2] untuk menghitung diskriminan dan batas Minkowski.</p>

  </details>

  <details>
  <summary><h3>B. Audit penuh lapangan Q(√−17) (d_K = −68, h = 4, siklik)</h3></summary>

  <p><strong>Brief:</strong> Menghitung seluruh struktur grup kelas Cl(Q(√−17)) ≅ Z/4Z menggunakan batas Minkowski ⌊M_K⌋ = 5.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa orde kelas [P_3] adalah 4 di Z[√−17].</p>

  <h4>Poin bahasan</h4>
  <p>d = −17 ≡ 3 (mod 4) ⇒ O_K = Z[√−17], d_K = −68; M_K = (2/π)√68 ≈ 5,25 ⇒ ⌊M_K⌋ = 5; prima aktif: 2, 3, 5 (Ireland &amp; Rosen, 1990).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨2⟩ = P_2²; ⟨3⟩ = P_3 P_3'; ⟨5⟩ = inersia (sebab (−17/5) = (3/5) = −1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji elemen 1 + √−17 (norma 18 = 2 · 3²): diperoleh ⟨1+√−17⟩ = P_2 P_3² ⇒ [P_3]² = [P_2] ≠ [O_K] (karena a² + 17b² ≠ 2!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena [P_3]² = [P_2] non-utama dan [P_3]⁴ = [P_2]² = [O_K], terbukti Cl(Q(√−17)) ≅ Z/4Z! Latihan: tuliskan seluruh 4 bentuk kuadratik tereduksi berdiskriminan D = −68 dan cocokkan dengan {[O_K], [P_3], [P_2], [P_3']}.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan berhenti pada orde 4 tanpa memperluas ke D lebih besar.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan secara langsung dengan struktur Z/4Z pada Q(√−14) (Bab 13B).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira (−17/5) = +1 karena salah menghitung −17 ≡ 3 (mod 5).</p>

  </details>

  <details>
  <summary><h3>C. Uji komparatif persamaan y² + 13 = x³ di Z[√−13]</h3></summary>

  <p><strong>Brief:</strong> Menerapkan checklist lengkap Bab 15E untuk menyelesaikan persamaan y² + 13 = x³ memakai fakta h(Q(√−13)) = 2.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan fpb(3, h) = 1 dan menurunkan syarat bulat dari y + √−13 = (a + b√−13)³.</p>

  <h4>Poin bahasan</h4>
  <p>d = −13 ≡ 3 (mod 4) ⇒ O_K = Z[√−13], d_K = −52, h = 2; uji koprima dan kasus y ganjil/genap (Stewart &amp; Tall, 2015).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1 = b(3a² − 13b²) ⇒ b = ±1 ⇒ 3a² − 13 = ±1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kedua persamaan: (a) 3a² = 14 (tidak bulat!); (b) 3a² = 12 ⇒ a = ±2! Substitusi ke x = a² + 13b² = 4 + 13 = 17, y = ±70!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hanya dengan aljabar sederhana + fakta h = 2, ditemukan solusi raksasa tersembunyi (x, y) = (17, ±70) (cek: 70² + 13 = 4.913 = 17³!)! Latihan: selesaikan persamaan y² + 10 = x³ (h(−10) = 2) dengan metode identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib mengecek apakah kasus fpb(y+√−13, y−√−13) ≠ 1 (yaitu 2 | (y+√−13) saat y ganjil) mungkin terjadi!</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keampuhan penuh teori bilangan aljabar untuk menemukan solusi non-trivial (17, ±70).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan y² + 13 = x³ tidak punya solusi bulat karena gagal menemukan solusi kecil.</p>

  </details>

  <details>
  <summary><h3>D. Rekonsiliasi faktorisasi ganda pada 14 dan 46 di Z[√−5]</h3></summary>

  <p><strong>Brief:</strong> Melengkapi latihan penguraian ideal di Z[√−5] untuk dua bilangan genap tak terduga: 14 = 2·7 = (3+√−5)(3−√−5) dan 46 = 2·23.</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan ⟨3+√−5⟩ = P_2 P_7 dan mengidentifikasi dua faktorisasi berbeda untuk 46.</p>

  <h4>Poin bahasan</h4>
  <p>Di Z[√−5], ⟨7⟩ = P_7 P_7' (norma 7) dan ⟨23⟩ = P_{23} P_{23}' (norma 23 karena 23 ≡ 3 mod 20) (Hardy &amp; Wright, 2008).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨14⟩ = P_2² P_7 P_7' = (P_2 P_7)(P_2 P_7'); ⟨46⟩ = P_2² P_{23} P_{23}'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari elemen ber-norma 46: a² + 5b² = 46 ⇒ b = 3 → a² = 1 → a = ±1! Jadi 46 = (1+3√−5)(1−3√−5)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi 46 = 2·23 = (1+3√−5)(1−3√−5) (1 + 45 = 46!); keduanya terurai tepat menjadi P_2² P_{23} P_{23}'! Latihan: buktikan 1+3√−5 tak tereduksi di Z[√−5] dan tunjukkan kelas [P_{23}] = [P_2].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi konkret di Z[√−5].</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya intuisi komputasional Bab 10A–B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 23 terwakili oleh x² + 5y² padahal 23 ≡ 3 mod 20 (yang ada adalah 2·23 = 46!).</p>

  </details>

  <details>
  <summary><h3>E. Rancangan mini-proyek pembandingan tiga gelanggang Z[i], Z[√−5], Z[√−23]</h3></summary>

  <p><strong>Brief:</strong> Menyusun tabel evaluasi komparatif tiga gelanggang yang mewakili tiga rezim utama buku ini: h = 1 (UFD), h = 2 (half-factorial), dan h = 3 (panjang faktor berbeda).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan dalam satu halaman perbedaan struktur, diskriminan, batas Minkowski, dan perilaku faktorisasi ketiga gelanggang.</p>

  <h4>Poin bahasan</h4>
  <p>Trio pembanding: Z[i] (d_K = −4, h = 1, 4 unit); Z[√−5] (d_K = −20, h = 2, 2 unit); Z[(1+√−23)/2] (d_K = −23, h = 3, 2 unit) (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter wajib: O_K, d_K, ⌊M_K⌋, unit, h_K, struktur Cl(O_K), status UFD, status panjang faktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks 8 baris × 3 kolom dan verifikasi setiap entri memakai teorema dari Bab 1–13.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga gelanggang membentuk tangga konseptual sempurna: (1) h=1 → UFD murni; (2) h=2 → tidak unik tapi seragam panjang; (3) h=3 → panjang pun tak seragam! Latihan: tambahkan kolom ke-4 untuk Z[√10] (d_K = 40, unit tak hingga, h = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melanjutkan ke lapangan derajat ≥ 3 di proyek ringkasan ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh argumen utama Buku 30 dengan kontras visual yang kuat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar jumlah unit dengan bilangan kelas (keduanya adalah dua invarian independen dari O_K!).</p>

  </details>

  <details>
  <summary><h3>F. Sintesis Buku 30 dan jembatan ke Buku 31–33</h3></summary>

  <p><strong>Brief:</strong> Merangkum seluruh jalur konseptual Buku 30 dan memetakan pembagian tugas menuju Buku 31 (Lapangan Kuadrat, Unit, dan Norm), Buku 32 (Polinomial &amp; Lapangan Hingga), dan Buku 33 (Geometri Bilangan Minkowski).</p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memetakan 18 bab Buku 30 ke dalam struktur kurikulum Rumpun 07.</p>

  <h4>Poin bahasan</h4>
  <p>Alur penuh: Bilangan Aljabar &amp; O_K (Bab 1–2) → Prima vs Tak Tereduksi &amp; Katalog Kegagalan (Bab 3–4) → Krisis Lamé/Kummer &amp; 9 Heegner (Bab 5–6) → Ideal, Norma &amp; Dedekind (Bab 7–9) → Rekonsiliasi &amp; Dedekind–Kummer (Bab 10–11) → Minkowski, Grup Kelas &amp; Bentuk Kuadratik (Bab 12–14) → Diophantine, Ordo, Audit &amp; Proyek (Bab 15–18) (Marcus, 2018).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta transisi Rumpun 07: unit real &amp; persamaan Pell → Buku 31; lapangan hingga F_q &amp; polinomial → Buku 32; bukti penuh Teorema Minkowski → Buku 33.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa penguasaan: mampu membuktikan 2 tak prima di Z[√−5], memfaktorkan ⟨6⟩ menjadi ideal prima, menerapkan Dedekind–Kummer, menghitung M_K, dan menentukan Cl(Q(√−14)) ≅ Z/4Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek akhir penutup: pilih salah satu d ∈ {−13, −22, −26}; susun lembar analisis utuh berisi O_K, d_K, unit, satu contoh kegagalan UFD, rekonsiliasi idealnya, batas Minkowski, dan bukti struktur grup kelasnya. Latihan: tuliskan satu pertanyaan tentang unit dasar lapangan kuadrat real yang akan dijawab di Buku 31.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan bukti Teorema Unit Dirichlet ataupun Teorema Minkowski di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 30 dan menyambungkan estafet Rumpun 07 menuju Buku 31 (Lapangan Bilangan Kuadrat, Unit, dan Normnya).</p>

  <h4>Kesalahan umum</h4>
  <p>Memandang kegagalan UFD sebagai akhir dari aritmetika padahal justru awal dari teori ideal modern.</p>

  </details>

</details>
