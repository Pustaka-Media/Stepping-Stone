<h1>Teorema Tychonoff dan Kompaktifikasi</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Bidang:</strong> 01. Matematika | <strong>Cabang:</strong> 13. Topologi | <strong>Rumpun:</strong> 03. Keterhubungan dan Kekompakan</p>
<p><strong>Batas Cakupan:</strong> ruang produk sembarang dan topologi produk versus topologi kotak, sifat perpotongan berhingga (FIP), Teorema Subbasis Alexander, Lemma Tabung dan produk berhingga, Teorema Tychonoff (jalur FIP maksimal, Alexander, dan ultrafilter), jaring dan ultrafilter, peran Aksioma Pilihan serta Teorema Kelley dan BPI, pengantar kompaktifikasi Hausdorff dan poset 𝒦(X), kompaktifikasi satu-titik (Alexandroff), kompaktifikasi dua-titik dan proyeksi stereografik ℝ^n ↪ S^n, kompaktifikasi Wallman, ruang Tychonoff (T_3½), konstruksi dan sifat universal kompaktifikasi Stone-Čech (βX), studi mendalam βℕ dan βℝ, kasus ordinal [0, ω_1), struktur poset 𝒦(X), serta empat aplikasi lintas bidang (Alaoglu, logika proposisional, De Bruijn-Erdős, dan ℤ_p). Aksioma pilihan formal dibahas pada cabang Logika Matematika Buku 19-24; kekompakan dasar abstrak menjadi milik Buku 12; serta kekompakan-lokal mandiri, partisi kesatuan, dan pemetaan proper menjadi milik Buku 14.</p>
<p><strong>Rujukan Primer:</strong> Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall (Bab 2 §19, Bab 3 §26, §29, Bab 4 §33-34, Bab 5 §37-38); Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley (§8, §12, §14, §17, §19); Engelking, R. (1989). <em>General Topology</em> (Edisi revisi). Berlin: Heldermann Verlag (§2.3, §3.1-3.2, §3.5-3.6); Gillman, L., &amp; Jerison, M. (1960). <em>Rings of Continuous Functions</em>. Princeton, NJ: D. Van Nostrand (Bab 1 &amp; 6); Kelley, J. L. (1955). <em>General Topology</em>. Princeton, NJ: D. Van Nostrand (Bab 2 &amp; 5); Steen, L. A., &amp; Seebach, J. A. (1978). <em>Counterexamples in Topology</em> (Edisi ke-2). New York: Springer-Verlag; Folland, G. B. (1999). <em>Real Analysis: Modern Techniques and Their Applications</em> (Edisi ke-2). New York: John Wiley &amp; Sons (§4.5, §5.18).</p>

<details>
<summary><h2>Bab 1: Gagasan dasar ruang produk dan topologi produk</h2></summary>
<p><strong>Catatan:</strong> Membangun definisi ruang produk Kartesius sembarang dan topologi produk sebagai prasyarat utama perumusan Teorema Tychonoff.</p>
  <details>
  <summary><h3>A. Produk Kartesius terindeks sembarang</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan anggota produk Kartesius tak berhingga sebagai fungsi pemilihan dari himpunan indeks ke gabungan ruang faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan anggota produk Kartesius tak berhingga sebagai fungsi pemilihan dari himpunan indeks ke gabungan ruang faktor.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Π_{α∈J} X_α sebagai himpunan fungsi x: J → ⋃_{α∈J} X_α dengan x(α) ∈ X_α, serta perbedaan produk berhingga, terhitung, dan tak terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x ∈ Π_{α∈J} X_α ⇔ ∀α ∈ J, x(α) ∈ X_α; proyeksi ke-α didefinisikan oleh π_α(x) = x(α) (Munkres, 2000, §19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis syarat keanggotaan x ∈ Π_{α∈J} X_α, lalu verifikasi apakah fungsi konstan f(α) = p_α selalu berada dalam produk jika setiap X_α ≠ ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk J = {1, 2, 3} dan X_k = ℝ, identifikasi tupel (1, -2, 5) sebagai fungsi x(1)=1, x(2)=-2, x(3)=5. Latihan: tuliskan syarat agar Π_{α∈J} X_α tak kosong untuk J tak terhitung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma pilihan sebagai teori himpunan formal (Logika Matematika Buku 19-24).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan notasi bagi seluruh Bab 1-8 pada pembahasan Teorema Tychonoff.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produk tak terhitung hanya berupa barisan (x_1, x_2, ...), padahal indeks J bisa tidak terurut maupun tak terhitung.</p>
  </details>
  <details>
  <summary><h3>B. Subbasis dan basis topologi produk</h3></summary>
  <p><strong>Catatan:</strong> Mengonstruksi topologi produk sebagai topologi terkasar yang membuat seluruh proyeksi koordinat π_α kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi topologi produk sebagai topologi terkasar yang membuat seluruh proyeksi koordinat π_α kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Subbasis 𝒮 = {π_α^{-1}(U_α) : α ∈ J, U_α ∈ T_α}, basis ℬ berisi irisan berhingga anggota 𝒮, dan pembatasan hanya pada berhingga koordinat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U ∈ ℬ ⇔ U = Π_{α∈J} U_α dengan U_α ∈ T_α dan U_α = X_α untuk semua kecuali berhingga α ∈ J (Munkres, 2000, §19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun subbasis dari pra-peta π_α^{-1}(U_α), bentuk irisan berhingga untuk memperoleh basis ℬ, lalu periksa aksioma basis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ^ℕ, tunjukkan bahwa ∏_{n=1}^∞ (0, 1) bukan himpunan terbuka dalam topologi produk karena membatasi tak berhingga banyak koordinat. Latihan: nyatakan himpunan {x ∈ ℝ^J : x(α_1) &gt; 0 dan x(α_2) &lt; 1} sebagai irisan dua anggota subbasis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi kotak secara luas selain pembanding singkat pada subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Subbab C (perbandingan topologi kotak) dan Bab 2 (jaring/filter).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira produk sembarang himpunan terbuka selalu terbuka di topologi produk.</p>
  </details>
  <details>
  <summary><h3>C. Topologi produk versus topologi kotak</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kekasaran dan sifat kekontinuan antara topologi produk T_prod dan topologi kotak T_box pada produk tak berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kekasaran dan sifat kekontinuan antara topologi produk T_prod dan topologi kotak T_box pada produk tak berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi basis T_box (produk sembarang himpunan terbuka tanpa batas berhingga), inklusi T_prod ⊆ T_box, dan kegagalan kriteria kekontinuan per koordinat pada T_box.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_prod ⊆ T_box, dengan kesamaan jika dan hanya jika hanya berhingga faktor X_α yang tidak bertopologi indiskrit (Munkres, 2000, §19; Willard, 1970, §8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kekontinuan peta diagonal f: ℝ → ℝ^ℕ, f(t) = (t, t, t, ...) di kedua topologi untuk melihat perbedaan struktural.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil W = ∏_{n=1}^∞ (-1/n, 1/n) ∈ T_box; tunjukkan f^{-1}(W) = {0} yang tidak terbuka di ℝ. Latihan: buktikan T_prod = T_box pada ℝ^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyelidiki metrisabilitas l^∞ atau norma supremum secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa Teorema Tychonoff secara spesifik membutuhkan topologi produk, bukan topologi kotak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap topologi kotak lebih alami karena basisnya tampak seragam; justru sifat produknya gagal mempertahankan kekompakan.</p>
  </details>
  <details>
  <summary><h3>D. Sifat universal topologi produk</h3></summary>
  <p><strong>Catatan:</strong> Mengkarakterisasi kekontinuan fungsi menuju ruang produk semata melalui kekontinuan fungsi-fungsi koordinatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkarakterisasi kekontinuan fungsi menuju ruang produk semata melalui kekontinuan fungsi-fungsi koordinatnya.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema sifat universal: f: Z → Π_{α∈J} X_α kontinu ⇔ ∀α ∈ J, π_α ∘ f: Z → X_α kontinu; keunikan topologi produk hingga kesamaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f^{-1}(π_α^{-1}(U_α)) = (π_α ∘ f)^{-1}(U_α) ∈ T_Z untuk setiap α ∈ J dan U_α ∈ T_α (Willard, 1970, §8.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sifat universal dengan memeriksa pra-peta anggota subbasis 𝒮, lalu simpulkan keunikan topologi terkasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan sifat universal untuk membuktikan bahwa peta evaluasi e: X → [0,1]^{C(X,[0,1])} kontinu. Latihan: buktikan bahwa jika T adalah topologi lain pada Π X_α dengan sifat universal yang sama, maka T = T_prod.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke bahasa kategori/limit abstrak (dibahas di cabang Aljabar Lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan terus-menerus dalam pembuktian benam evaluasi Bab 14-15 untuk kompaktifikasi Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa sifat universal hanya berlaku untuk topologi produk dan gagal pada topologi kotak.</p>
  </details>
  <details>
  <summary><h3>E. Proyeksi sebagai peta terbuka dan tidak selalu tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keterbukaan seluruh proyeksi π_α serta membangun contoh tandingan bahwa proyeksi belum tentu tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keterbukaan seluruh proyeksi π_α serta membangun contoh tandingan bahwa proyeksi belum tentu tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbukaan π_α(U) untuk elemen basis U, peta koordinat terbuka dan surjektif (jika produk tak kosong), serta kegagalan sifat tertutup saat faktor tidak kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U = Π_{α∈J} U_α ∈ ℬ tak kosong, π_β(U) = U_β ∈ T_β (Munkres, 2000, §19; Engelking, 1989, §2.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil himpunan terbuka sembarang sebagai gabungan anggota basis, gunakan pelestarian gabungan oleh peta langsung, lalu uji hiperbola xy = 1 di ℝ^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ × ℝ, F = {(x, y) : xy = 1} tertutup tetapi π_1(F) = ℝ \ {0} tidak tertutup. Latihan: berikan contoh tertutup F ⊆ ℝ × (0, 1) dengan proyeksi ke faktor kedua tidak tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Kuratowski tentang kekompakan dan proyeksi tertutup dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani sifat dasar produk menuju karakterisasi kekompakan melalui proyeksi tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan karena π_α kontinu dan terbuka, maka π_α otomatis tertutup.</p>
  </details>
  <details>
  <summary><h3>F. Penutupan dan pewarisan sifat separasi pada produk</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rumus penutupan produk serta memverifikasi pewarisan T_0, T_1, T_2 (Hausdorff), dan reguler pada ruang produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rumus penutupan produk serta memverifikasi pewarisan T_0, T_1, T_2 (Hausdorff), dan reguler pada ruang produk.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas cl(Π A_α) = Π cl(A_α), pewarisan sifat T_0, T_1, T_2, dan reguler dari setiap faktor ke produk dan sebaliknya (jika produk tak kosong).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cl(∏_{α∈J} A_α) = ∏_{α∈J} cl(A_α) pada topologi produk (Munkres, 2000, §19; Willard, 1970, §8.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan kedua arah inklusi menggunakan anggota basis produk ℬ, lalu pisahkan dua titik berbeda x ≠ y di koordinat α_0 dengan membuka π_{α_0}^{-1}(U) dan π_{α_0}^{-1}(V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika setiap X_α Hausdorff dan x(α_0) ≠ y(α_0), pilih U, V terbuka lepas di X_{α_0}; maka π_{α_0}^{-1}(U) dan π_{α_0}^{-1}(V) memisahkan x dan y. Latihan: buktikan bahwa jika Π X_α tak kosong dan Hausdorff, maka setiap X_α Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Kegagalan pewarisan sifat normal pada produk tak terhitung (misal Sorgenfrey plane) hanya disinggung sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan sifat Hausdorff dan reguler lengkap (T_3½) untuk ruang Tychonoff pada Bab 13-16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sifat normal selalu diwariskan oleh produk, padahal bahkan produk dua garis Sorgenfrey saja gagal normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Penutup-terhingga, subbasis Alexander, dan sifat perpotongan berhingga</h2></summary>
<p><strong>Catatan:</strong> Mengembangkan alat bantu utama untuk membuktikan Teorema Tychonoff: sifat perpotongan berhingga (FIP) dan Teorema Subbasis Alexander.</p>
  <details>
  <summary><h3>A. Karakterisasi kekompakan melalui sifat perpotongan berhingga (FIP)</h3></summary>
  <p><strong>Catatan:</strong> Memformulasikan kekompakan secara dual menggunakan keluarga himpunan tertutup dengan sifat perpotongan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memformulasikan kekompakan secara dual menggunakan keluarga himpunan tertutup dengan sifat perpotongan berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi keluarga ℱ ⊆ 𝒫(X) memiliki FIP jika setiap subkeluarga berhingga tak kosong memiliki irisan tak kosong; ekuivalensi kekompakan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak ⇔ setiap keluarga ℱ himpunan tertutup dengan FIP memenuhi ⋂_{F∈ℱ} F ≠ ∅ (Munkres, 2000, §26; Willard, 1970, §17.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hukum De Morgan untuk menukar penutup terbuka 𝒞 dengan keluarga tertutup ℱ = {X \ U : U ∈ 𝒞} dan periksa syarat subpenutup berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (0, 1), keluarga F_n = (0, 1/n] tertutup relatif dan memiliki FIP tetapi ⋂ F_n = ∅, membuktikan (0, 1) tidak kompak. Latihan: buktikan FIP berlaku untuk { [n, ∞) : n ∈ ℕ } di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh bab kekompakan abstrak dasar (sudah dibahas tuntas di Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa utama dalam bukti Zorn/Tychonoff pada Bab 4 dan konstruksi Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mensyaratkan anggota ℱ harus himpunan tertutup; keluarga himpunan terbuka pada [0,1] bisa punya FIP dengan irisan kosong.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga himpunan dengan FIP maksimal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keberadaan keluarga maksimal dengan FIP menggunakan Lemma Zorn pada poset semua keluarga FIP yang memuat ℱ_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan keluarga maksimal dengan FIP menggunakan Lemma Zorn pada poset semua keluarga FIP yang memuat ℱ_0.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan parsial inklusi pada 𝔸 = {𝒢 : ℱ_0 ⊆ 𝒢 dan 𝒢 memiliki FIP}, verifikasi rantai memiliki batas atas berupa gabungan rantai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 𝒞 adalah rantai di 𝔸, maka ℋ = ⋃_{𝒢∈𝒞} 𝒢 memiliki FIP dan memuat setiap anggota 𝒞 (Munkres, 2000, §37).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tiga langkah: 𝔸 tak kosong, gabungan rantai menjaga FIP (karena irisan berhingga hanya melibatkan berhingga anggota rantai), lalu terapkan Lemma Zorn.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan jika 𝒟 adalah keluarga FIP maksimal dan A_1, ..., A_n ∈ 𝒟, maka A_1 ∩ ... ∩ A_n ∈ 𝒟. Latihan: buktikan jika setiap himpunan dari suatu koleksi memotong setiap anggota 𝒟, maka himpunan tersebut milik 𝒟.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kesetaraan Lemma Zorn dengan Aksioma Pilihan secara menyeluruh (dirujuk ke Logika Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan inti aljabar-himpunan dari bukti Munkres untuk Teorema Tychonoff pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap anggota keluarga FIP maksimal 𝒟 otomatis tertutup; yang harus diambil adalah penutupnya cl(D).</p>
  </details>
  <details>
  <summary><h3>C. Sifat penutup dari keluarga FIP maksimal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sifat kunci bahwa setiap himpunan yang beririsan dengan semua anggota keluarga FIP maksimal 𝒟 juga harus berada dalam 𝒟.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan sifat kunci bahwa setiap himpunan yang beririsan dengan semua anggota keluarga FIP maksimal 𝒟 juga harus berada dalam 𝒟.</p>
  <h4>Poin bahasan</h4>
  <p>Lemma 1 (penutupan terhadap irisan berhingga) dan Lemma 2 (penutupan terhadap superset dan kriteria keanggotaan) bagi keluarga FIP maksimal 𝒟.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 𝒟 FIP maksimal dan A ⊆ X memenuhi A ∩ D ≠ ∅ untuk semua D ∈ 𝒟, maka A ∈ 𝒟 (Munkres, 2000, §37).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertimbangkan 𝒟' = 𝒟 ∪ {A}; periksa irisan berhingga anggota 𝒟' menggunakan fakta bahwa irisan berhingga anggota 𝒟 sendiri masih berada di 𝒟.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa jika U terbuka memuat x ∈ ⋂_{D∈𝒟} cl(D), maka U ∩ D ≠ ∅ untuk setiap D ∈ 𝒟 sehingga U ∈ 𝒟. Latihan: buktikan sifat yang sama untuk superset B ⊇ D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memformalkan bahasa ultrafilter lengkap di sini (disediakan khusus pada Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Langkah penentu yang memungkinkan pembuktian ⋂_{D∈𝒟} cl(D) ≠ ∅ di ruang produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan x ∈ ⋂ cl(D) dengan x ∈ ⋂ D sebelum membuktikan kekompakan tiap faktor.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Subbasis Alexander: pernyataan dan makna</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan Teorema Subbasis Alexander dan menjelaskan efisiensi reduksinya terhadap pengujian kekompakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan Teorema Subbasis Alexander dan menjelaskan efisiensi reduksinya terhadap pengujian kekompakan.</p>
  <h4>Poin bahasan</h4>
  <p>Penutup subbasis 𝒞 ⊆ 𝒮 dari subbasis 𝒮 topologi T_X; pernyataan bahwa keberadaan subpenutup berhingga dari setiap penutup subbasis cukup menjamin kekompakan X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak ⇔ setiap penutup 𝒞 ⊆ 𝒮 memiliki subpenutup berhingga (Kelley, 1955, Bab 5; Willard, 1970, §17S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan usaha memverifikasi seluruh penutup terbuka versus hanya penutup yang anggotanya berasal dari subbasis 𝒮.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ℝ dengan subbasis sinar (-∞, a) dan (b, ∞), periksa mengapa [0, 1] jauh lebih cepat dibuktikan kompak memakai subbasis. Latihan: identifikasi penutup terbuka [a, b] yang tidak berasal dari subbasis sinar.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Teorema Subbasis Alexander dilakukan pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan jalur kedua pembuktian Teorema Tychonoff yang sangat ringkas pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cukup memeriksa penutup dari basis ℬ saja tanpa menyadari bahwa kekuatannya justru terletak pada subbasis 𝒮.</p>
  </details>
  <details>
  <summary><h3>E. Pembuktian Teorema Subbasis Alexander via Lemma Zorn</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pembuktian ketat Teorema Subbasis Alexander dengan mengambil penutup terbuka maksimal tanpa subpenutup berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun pembuktian ketat Teorema Subbasis Alexander dengan mengambil penutup terbuka maksimal tanpa subpenutup berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Andaian X tidak kompak, koleksi 𝒦 penutup terbuka tanpa subpenutup berhingga, anggota maksimal ℳ ∈ 𝒦, dan pembuktian ℳ ∩ 𝒮 menutupi X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika U_1 ∩ ... ∩ U_n ⊆ V dan V ∈ ℳ, maka setidaknya satu U_i ∈ ℳ karena jika tidak setiap U_i ∪ ℳ punya subpenutup berhingga (Willard, 1970, §17S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil x ∈ X dan V ∈ ℳ dengan x ∈ V; pilih elemen subbasis S_1, ..., S_n ∈ 𝒮 sehingga x ∈ ⋂ S_i ⊆ V; buktikan ada S_k ∈ ℳ sehingga ℳ ∩ 𝒮 menutupi X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lengkapi argumen kontradiksi: karena ℳ ∩ 𝒮 menutupi X dan hipotesis Alexander memberi subpenutup berhingga, subpenutup itu juga membatasi ℳ. Latihan: jelaskan di langkah mana tepatnya Lemma Zorn dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim bukti dapat berjalan tanpa prinsip pilihan.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk membuktikan Teorema Tychonoff pada Bab 4.C hanya dalam setengah halaman.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi bahwa gabungan rantai penutup tanpa subpenutup berhingga tetap tidak memiliki subpenutup berhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Hasil kali berhingga sebagai kasus khusus</h2></summary>
<p><strong>Catatan:</strong> Membuktikan kekompakan produk berhingga tanpa Aksioma Pilihan sebagai pijakan intuitif sebelum melompat ke produk tak berhingga.</p>
  <details>
  <summary><h3>A. Lemma Tabung (Tube Lemma)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Lemma Tabung untuk ruang produk X × Y ketika Y kompak dan menjelaskan perannya dalam mengisolasi irisan {x_0} × Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Lemma Tabung untuk ruang produk X × Y ketika Y kompak dan menjelaskan perannya dalam mengisolasi irisan {x_0} × Y.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian tabung N × Y yang memuat irisan {x_0} × Y; syarat Y kompak dan contoh tandingan jika Y tidak kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y kompak dan N terbuka di X × Y memuat {x_0} × Y, maka ∃W ∈ T_X dengan x_0 ∈ W dan W × Y ⊆ N (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup {x_0} × Y dengan kotak basis U_y × V_y ⊆ N, ekstrak subpenutup berhingga, lalu definisikan W = ⋂_{i=1}^n U_{y_i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk X = Y = ℝ dan N = {(x, y) : |xy| &lt; 1}, tidak ada W terbuka di sekitar 0 sehingga W × ℝ ⊆ N. Latihan: periksa syarat kompak Y pada {0} × [0, 1] ⊆ N.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk umum Lemma Tabung untuk produk dua himpunan kompak (dijadikan latihan/subbab B).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi mesin utama pembuktian kekompakan X × Y pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat kekompakan Y atau keliru mengambil gabungan U_{y_i} alih-alih irisan berhingga.</p>
  </details>
  <details>
  <summary><h3>B. Kekompakan hasil kali dua ruang kompak X × Y</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika X dan Y kompak, maka X × Y kompak melalui kombinasi penutup berhingga dan Lemma Tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika X dan Y kompak, maka X × Y kompak melalui kombinasi penutup berhingga dan Lemma Tabung.</p>
  <h4>Poin bahasan</h4>
  <p>Reduksi penutup terbuka 𝒞 dari X × Y menjadi penutup irisan {x} × Y, ekstraksi tabung W_x × Y, lalu ekstraksi subpenutup berhingga X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X, Y kompak ⇒ X × Y kompak tanpa memerlukan Aksioma Pilihan (Munkres, 2000, §26; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap x ∈ X, tutup {x} × Y dengan berhingga elemen 𝒞, bentuk N_x sebagai gabungannya, pakai Lemma Tabung untuk dapat W_x, lalu tutup X dengan berhingga W_{x_j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah maksimal elemen 𝒞 dalam subpenutup akhir sebagai ∑_{j=1}^m k_j. Latihan: buktikan Lemma Tabung yang diperumum untuk A × B ⊆ N dengan A, B kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan produk tak terhitung (milik Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan dasar induksi untuk produk berhingga pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa jumlah himpunan terbuka k_j dapat berbeda untuk setiap irisan x_j sehingga harus dijumlahkan, bukan diambil satu angka tetap.</p>
  </details>
  <details>
  <summary><h3>C. Induksi produk berhingga X_1 × ... × X_n</h3></summary>
  <p><strong>Catatan:</strong> Memperluas kekompakan dari dua faktor ke sembarang produk berhingga n faktor melalui induksi matematika dan homeomorfisme asosiatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas kekompakan dari dua faktor ke sembarang produk berhingga n faktor melalui induksi matematika dan homeomorfisme asosiatif.</p>
  <h4>Poin bahasan</h4>
  <p>Homeomorfisme (X_1 × ... × X_{n-1}) × X_n ≅ X_1 × ... × X_n, langkah basis n = 1, dan langkah induksi n - 1 ke n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X_1, ..., X_n kompak, maka ∏_{i=1}^n X_i kompak (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi asosiatifitas topologi produk sebagai homeomorfisme, lalu terapkan hasil Subbab B pada pasangan (∏_{i=1}^{n-1} X_i) × X_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa kubus [a, b]^n kompak di ℝ^n sebagai akibat langsung Heine-Borel di ℝ dan induksi ini. Latihan: jelaskan mengapa induksi biasa tidak pernah menjangkau indeks ℕ.</p>
  <h4>Batas Cakupan</h4>
  <p>Kekompakan kubus Hilbert [0, 1]^ℕ memerlukan argumen diagonal/Tychonoff (Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas metode induksi sehingga memotivasi metode baru pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kalimat 'terbukti untuk setiap n ∈ ℕ' otomatis berarti terbukti untuk n = ∞.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Kuratowski dan karakterisasi kekompakan via proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kekompakan X dengan sifat tertutup dari proyeksi π_Y: X × Y → Y untuk semua ruang topologi Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kekompakan X dengan sifat tertutup dari proyeksi π_Y: X × Y → Y untuk semua ruang topologi Y.</p>
  <h4>Poin bahasan</h4>
  <p>Pernyataan Teorema Kuratowski: X kompak ⇔ untuk setiap ruang topologi Y, proyeksi π_Y: X × Y → Y adalah peta tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_Y(F) tertutup di Y ∀F ⊆ X × Y tertutup ⇔ X kompak (Engelking, 1989, §3.1.16; Willard, 1970, §17.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇒): gunakan Lemma Tabung pada (X × Y) \ F untuk Y \ π_Y(F). Arah (⇐): konstruksi ruang Y khusus dari keluarga FIP pada X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa ℕ (dengan topologi diskret) tidak kompak dengan memilih F = {(n, 1/n) : n ∈ ℕ} tertutup di ℕ × ℝ sehingga proyeksi π_2(F) = {1/n : n ∈ ℕ} gagal tertutup di ℝ karena memiliki 0 sebagai titik limit yang tidak termuat di π_2(F). Latihan: periksa apakah cukup menguji Y = ℝ saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggeneralisasi ke pemetaan proper secara penuh (milik Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya sudut pandang fungsional atas kekompakan sebelum masuk ke produk sembarang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap cukup menguji proyeksi tertutup pada satu ruang Y tetap seperti Y = X.</p>
  </details>
  <details>
  <summary><h3>E. Contoh konkret kegagalan metode Lemma Tabung pada indeks tak terhitung</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hambatan teknis ketika seseorang mencoba memperluas argumen Lemma Tabung secara naif ke produk tak terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis hambatan teknis ketika seseorang mencoba memperluas argumen Lemma Tabung secara naif ke produk tak terhitung.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan mengiris tak terhingga banyak himpunan terbuka W_α yang hasilnya tidak lagi dijamin terbuka dalam topologi produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Irisan tak berhingga anggota T_X belum tentu anggota T_X, sehingga ⋂_{α∈J} U_α gagal terbuka (Munkres, 2000, §37).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba replikasi langkah tabung untuk ∏_{n=1}^∞ [0, 1] dan tunjukkan persis pada baris mana argumen kehilangan sifat terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan irisan tak berhingga ⋂_{n=1}^∞ π_n^{-1}((-1/n, 1/n)) di ℝ^ℕ (merujuk analisis keterbukaan pada Bab 1.C) yang gagal menjadi terbuka di topologi produk. Latihan: jelaskan mengapa hal ini memunculkan kebutuhan subbasis Alexander atau FIP maksimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke topologi kotak sebagai solusi (karena T_box malah merusak kekompakan).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup motivasi Bab 3 dan membuka Bab 4 (Teorema Tychonoff).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan [0, 1]^ℕ tidak kompak hanya karena bukti Lemma Tabung gagal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Teorema Tychonoff untuk produk sembarang</h2></summary>
<p><strong>Catatan:</strong> Menyajikan dan membandingkan dua pembuktian klasik Teorema Tychonoff: jalur FIP maksimal (Munkres) dan jalur Subbasis Alexander (Kelley).</p>
  <details>
  <summary><h3>A. Pernyataan formal Teorema Tychonoff</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan Teorema Tychonoff secara tepat untuk sembarang koleksi ruang kompak tak kosong dalam topologi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan Teorema Tychonoff secara tepat untuk sembarang koleksi ruang kompak tak kosong dalam topologi produk.</p>
  <h4>Poin bahasan</h4>
  <p>Pernyataan teorema untuk {X_α}_{α∈J} dengan setiap X_α kompak dan topologi produk; bentuk konvers ketika produk tak kosong.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Π_{α∈J} X_α kompak (dengan T_prod) ⇔ setiap X_α kompak (bila Π_{α∈J} X_α ≠ ∅) (Munkres, 2000, §37; Engelking, 1989, §3.2.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji arah konvers dengan kekontinuan dan surjektivitas proyeksi π_α: Π X_β → X_α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan apakah hasil kali tak kosong ∏_{r∈ℝ} {0, 1} kompak (ya, walau indeksnya tak terhitung). Latihan: bagaimana kasus bila terdapat satu α_0 dengan X_{α_0} = ∅?</p>
  <h4>Batas Cakupan</h4>
  <p>Ekuivalensi penuh dengan Aksioma Pilihan dibahas khusus pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan teorema pusat seluruh Buku 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan klausul bahwa topologi yang dipakai adalah topologi produk, bukan topologi kotak.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian jalur FIP maksimal (pendekatan Munkres)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun bukti langkah demi langkah Teorema Tychonoff dengan memperbesar keluarga FIP tertutup menjadi keluarga FIP maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti langkah demi langkah Teorema Tychonoff dengan memperbesar keluarga FIP tertutup menjadi keluarga FIP maksimal.</p>
  <h4>Poin bahasan</h4>
  <p>Perluasan ℱ ke 𝒟 maksimal (Zorn), proyeksi π_α(𝒟) ber-FIP di X_α, pemilihan x_α ∈ ⋂_{D∈𝒟} cl(π_α(D)), lalu bukti x = (x_α) ∈ ⋂_{D∈𝒟} cl(D).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika π_α^{-1}(U_α) memotong setiap D ∈ 𝒟, maka π_α^{-1}(U_α) ∈ 𝒟; oleh sifat irisan berhingga, tiap basis memuat x juga berada di 𝒟 (Munkres, 2000, §37).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai 5 tahap bukti: (1) FIP ℱ → 𝒟 maksimal, (2) proyeksi ke X_α, (3) eksistensi x_α memakai kekompakan X_α, (4) keanggotaan π_α^{-1}(U_α) ∈ 𝒟, (5) kesimpulan x ∈ ⋂_{F∈ℱ} F.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lacak mengapa langkah (4) memastikan irisan berhingga ⋂_{i=1}^k π_{α_i}^{-1}(U_{α_i}) ∈ 𝒟 sehingga memotong setiap D ∈ 𝒟. Latihan: sebutkan di baris mana tepatnya F tertutup diperlukan pada langkah (5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian Lemma Zorn (Bab 2.B).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan satu dari dua bukti standar dunia untuk Teorema Tychonoff.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira x_α harus dipilih dari ⋂ π_α(D), padahal π_α(D) belum tentu tertutup sehingga wajib mengambil cl(π_α(D)).</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian jalur Subbasis Alexander (pendekatan Kelley)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pembuktian alternatif Teorema Tychonoff yang jauh lebih singkat menggunakan Teorema Subbasis Alexander.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan pembuktian alternatif Teorema Tychonoff yang jauh lebih singkat menggunakan Teorema Subbasis Alexander.</p>
  <h4>Poin bahasan</h4>
  <p>Subbasis standar 𝒮 = {π_α^{-1}(U_α) : α ∈ J, U_α ∈ T_α}, ekstraksi subkeluarga 𝒞_α = {U ∈ T_α : π_α^{-1}(U) ∈ 𝒞}, dan argumen kontradiksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tidak ada 𝒞_α yang menutupi X_α, pilih x_α ∈ X_α \ ⋃ 𝒞_α; maka titik x = (x_α) tidak ditutupi 𝒞 (Kelley, 1955, Bab 5; Willard, 1970, §17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan penutup subbasis 𝒞 tidak punya subpenutup berhingga, buktikan tiap 𝒞_α gagal menutupi X_α, pilih titik x_α untuk membentuk titik terlewat x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa kontradiksi langsung: bila 𝒞_α menutupi X_α, maka kekompakan X_α memberi subpenutup berhingga U_1, ..., U_n sehingga π_α^{-1}(U_1), ..., π_α^{-1}(U_n) menutupi produk. Latihan: tunjukkan letak pemakaian Aksioma Pilihan pada pembentukan titik x = (x_α).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti Subbasis Alexander itu sendiri tidak diulang (lihat Bab 2.E).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan elegan antara Teorema Subbasis Alexander dan struktur produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti Alexander bebas dari Aksioma Pilihan; AC dipakai dua kali (dalam Alexander dan saat memilih x_α).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan tiga jalur bukti: FIP, Alexander, dan Ultrafilter</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan pedagogis, tempat munculnya Aksioma Pilihan, dan generalisasi masing-masing bukti Tychonoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan pedagogis, tempat munculnya Aksioma Pilihan, dan generalisasi masing-masing bukti Tychonoff.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel komparatif jalur FIP maksimal (Munkres), Subbasis Alexander (Kelley), dan Ultrafilter (Bourbaki/Willard).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga bukti ekuivalen di ZFC namun berbeda pada objek maksimal yang dipilih (𝒟 FIP, ℳ penutup terbuka, 𝒰 ultrafilter) (Willard, 1970, §17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks perbandingan: objek Zorn, alat kunci, jumlah pemakaian AC, dan keterkaitan ke teori jaring/filter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan jalur mana yang paling efisien untuk membuktikan kekompakan kubus Hilbert [0, 1]^ℕ. Latihan: uraikan perbedaan posisi sifat perpotongan berhingga di Munkres dan di Bourbaki.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi lengkap ultrafilter dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca memilih jalur bukti yang paling sesuai dengan latar belakangnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiga bukti berbeda secara kekuatan aksiomatik.</p>
  </details>
  <details>
  <summary><h3>E. Contoh aplikasi langsung: kubus Hilbert dan kubus Cantor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema Tychonoff untuk memastikan kekompakan kubus Hilbert [0, 1]^ℕ, ruang Cantor {0, 1}^ℕ, dan kubus Tychonoff [0, 1]^J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Teorema Tychonoff untuk memastikan kekompakan kubus Hilbert [0, 1]^ℕ, ruang Cantor {0, 1}^ℕ, dan kubus Tychonoff [0, 1]^J.</p>
  <h4>Poin bahasan</h4>
  <p>Kubus Hilbert I^ω, kubus Cantor D^ℕ (dan D^J), serta ruang fungsi f: J → [0, 1] dengan topologi konvergensi titik demi titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang himpunan indeks J, kubus Tychonoff [0, 1]^J adalah ruang kompak Hausdorff (Munkres, 2000, §37; Engelking, 1989, §3.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kekompakan faktor ([0, 1] kompak oleh Heine-Borel, {0, 1} kompak karena berhingga), terapkan Tychonoff, dan cek Hausdorff per koordinat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa himpunan semua fungsi dari ℝ ke [0, 1] kompak dalam topologi konvergensi titik demi titik. Latihan: apakah [0, 1]^ℝ metrisabel? (tidak, gagal pertama-terhitung).</p>
  <h4>Batas Cakupan</h4>
  <p>Benam ruang Tychonoff ke [0, 1]^J dibahas khusus pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting menuju konstruksi kompaktifikasi Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kubus kompak [0, 1]^J otomatis kompak berurutan untuk J tak terhitung.</p>
  </details>
  <details>
  <summary><h3>F. Mengapa [0, 1]^J gagal kompak berurutan untuk J tak terhitung</h3></summary>
  <p><strong>Catatan:</strong> Membangun contoh tandingan eksplisit barisan di [0, 1]^{[0,1]} yang tidak memiliki subbarisan konvergen walaupun ruangnya kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun contoh tandingan eksplisit barisan di [0, 1]^{[0,1]} yang tidak memiliki subbarisan konvergen walaupun ruangnya kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi barisan fungsi biner f_n(t) = digit biner ke-n dari t ∈ [0, 1] dan pembuktian tiadanya subbarisan konvergen titik demi titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang subbarisan (f_{n_k}), terdapat t_0 ∈ [0, 1] dengan f_{n_k}(t_0) bergantian 0 dan 1 (Willard, 1970, §17G; Steen &amp; Seebach, 1978, #105).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih t_0 dengan ekspansi biner bernilai 0 pada n_{2k} dan 1 pada n_{2k+1}, lalu simpulkan barisan nilai (f_{n_k}(t_0)) divergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk sembarang J dengan |J| ≥ |ℝ|, [0, 1]^J tidak kompak berurutan. Latihan: buktikan bahwa jika J terhitung, maka [0, 1]^J kompak berurutan (diagonal Cantor).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh klasifikasi kekompakan berurutan (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan fundamental antara kekompakan Tychonoff dan kekompakan berurutan di ruang tak metrisabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan intuisi Bolzano-Weierstrass pada produk tak terhitung yang tidak pertama-terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pendekatan filter, ultrafilter, dan jaring</h2></summary>
<p><strong>Catatan:</strong> Menghadirkan karakterisasi kekompakan melalui jaring dan ultrafilter serta bukti Tychonoff yang sangat konseptual melalui keduanya.</p>
  <details>
  <summary><h3>A. Filter dan ultrafilter pada suatu himpunan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan filter, basis filter, dan ultrafilter serta membuktikan keberadaan ultrafilter yang lebih halus dari sembarang filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan filter, basis filter, dan ultrafilter serta membuktikan keberadaan ultrafilter yang lebih halus dari sembarang filter.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga aksioma filter ℱ pada X, pengertian ultrafilter 𝒰 (maksimal), dan kriteria dikotomi A ∈ 𝒰 atau X \ A ∈ 𝒰.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter ℱ adalah ultrafilter ⇔ ∀A ⊆ X, A ∈ 𝒰 atau X \ A ∈ 𝒰 (Willard, 1970, §12.10; Engelking, 1989, §1.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Lemma Zorn pada himpunan semua filter yang memuat ℱ_0 untuk mendapatkan ultrafilter 𝒰, lalu buktikan dikotomi himpunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa bahwa untuk x ∈ X, filter utama 𝒰_x = {A ⊆ X : x ∈ A} selalu merupakan ultrafilter. Latihan: buktikan bahwa jika A ∪ B ∈ 𝒰 untuk ultrafilter 𝒰, maka A ∈ 𝒰 atau B ∈ 𝒰.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori model ultraproduk (Logika Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat pembentuk titik pada kompaktifikasi Stone-Čech versi Wallman/ultrafilter.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua ultrafilter pada ℕ berbentuk filter utama; ultrafilter bebas wajib membutuhkan Aksioma Pilihan.</p>
  </details>
  <details>
  <summary><h3>B. Konvergensi filter dan karakterisasi kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konvergensi filter terhadap lingkungan titik 𝒩_x dengan sifat kekompakan melalui ultrafilter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan konvergensi filter terhadap lingkungan titik 𝒩_x dengan sifat kekompakan melalui ultrafilter.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ℱ → x bila 𝒩_x ⊆ ℱ, titik klaster filter, dan teorema: X kompak ⇔ setiap ultrafilter pada X konvergen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak ⇔ ∀ ultrafilter 𝒰 di X, ∃x ∈ X sehingga 𝒰 → x; jika X Hausdorff maka limit x tunggal (Willard, 1970, §17.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan ultrafilter 𝒰 dengan keluarga tertutup FIP {cl(A) : A ∈ 𝒰} untuk membuktikan kedua arah ekuivalensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa di ruang Hausdorff, jika filter ℱ konvergen ke x dan y, maka x = y. Latihan: berikan contoh ruang tak Hausdorff di mana ultrafilter konvergen ke dua titik berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke struktur uniform lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan pembuktian Tychonoff menjadi tiga baris pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keberadaan titik klaster filter dengan konvergensi filter sebelum memperhalusnya menjadi ultrafilter.</p>
  </details>
  <details>
  <summary><h3>C. Jaring (nets), subjaring, dan karakterisasi kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jaring sebagai generalisasi barisan untuk ruang tak pertama-terhitung dan membuktikan kriteria kekompakan melalui subjaring konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum jaring sebagai generalisasi barisan untuk ruang tak pertama-terhitung dan membuktikan kriteria kekompakan melalui subjaring konvergen.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan berarah (D, ≤), jaring (x_d), subjaring kofinal, dan teorema: X kompak ⇔ setiap jaring memiliki subjaring konvergen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak ⇔ setiap jaring (x_d)_{d∈D} memiliki titik klaster (ekuivalen: memiliki subjaring konvergen) (Kelley, 1955, Bab 2; Willard, 1970, §11 &amp; §17.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ekuivalensi antara memiliki titik klaster dan memiliki subjaring konvergen dengan mengindeks ulang pasangan (d, U) dengan x_d ∈ U.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa pada [0, 1]^{[0,1]}, barisan dari Bab 4.F tidak punya subbarisan konvergen tetapi memiliki subjaring konvergen. Latihan: bedakan antara subnet dan subbarisan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperdalam aljabar terarah di luar kebutuhan topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan bahasa konvergensi alternatif bagi pembaca yang lebih nyaman dengan barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap subjaring dari suatu barisan harus berupa subbarisan.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Teorema Tychonoff menggunakan ultrafilter</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Teorema Tychonoff secara ringkas melalui citra ultrafilter oleh proyeksi π_α dan karakterisasi konvergensi koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Teorema Tychonoff secara ringkas melalui citra ultrafilter oleh proyeksi π_α dan karakterisasi konvergensi koordinat.</p>
  <h4>Poin bahasan</h4>
  <p>Fakta bahwa citra filter oleh peta surjektif π_α tetap merupakan ultrafilter π_α(𝒰) pada X_α, serta konvergensi produk koordinat demi koordinat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>𝒰 → x di Π X_α ⇔ ∀α ∈ J, π_α(𝒰) → π_α(x) di X_α (Willard, 1970, §17.8; Engelking, 1989, §3.2.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil ultrafilter sembarang 𝒰 di Π X_α; tiap π_α(𝒰) adalah ultrafilter di X_α kompak sehingga konvergen ke x_α; bentuk x = (x_α) dan simpulkan 𝒰 → x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi dengan cermat mengapa π_α(𝒰) memenuhi aksioma ultrafilter (gunakan dikotomi A dan X_α \ A dengan pra-peta π_α^{-1}). Latihan: bandingkan jumlah langkah bukti ini dengan bukti Munkres.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvergensi topologi kotak dengan ultrafilter.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti paling elegan dan ringkas dalam topologi umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa citra ultrafilter oleh peta surjektif adalah ultrafilter (bukan sekadar basis filter).</p>
  </details>
  <details>
  <summary><h3>E. Ultrafilter bebas pada ℕ dan kaitannya dengan βℕ</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ultrafilter non-utama pada himpunan diskret ℕ sebagai titik-titik tambahan di masa depan pada kompaktifikasi βℕ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan ultrafilter non-utama pada himpunan diskret ℕ sebagai titik-titik tambahan di masa depan pada kompaktifikasi βℕ.</p>
  <h4>Poin bahasan</h4>
  <p>Filter Fréchet (komplemen berhingga) pada ℕ, perluasannya menjadi ultrafilter bebas, dan pemisahan himpunan genap/ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>𝒰 bebas pada ℕ ⇔ 𝒰 memuat filter Fréchet ℱ_cof = {A ⊆ ℕ : ℕ \ A berhingga} (Gillman &amp; Jerison, 1960, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa tidak mungkin himpunan genap E dan ganjil O sama-sama ada di 𝒰 maupun sama-sama tidak ada di 𝒰.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa tidak ada titik n ∈ ℕ yang dapat memenuhi {n} ∈ 𝒰 untuk ultrafilter bebas 𝒰. Latihan: tunjukkan setiap ultrafilter yang memuat himpunan berhingga pasti utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi lengkap ruang Stone-Čech βℕ ditunda hingga Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan antisipasi konkret bagi Bab 16 (βℕ sebagai ruang semua ultrafilter pada ℕ).</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha menuliskan daftar eksplisit anggota satu ultrafilter bebas pada ℕ (mustahil tanpa AC).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peran Aksioma Pilihan dan varian lemah Teorema Tychonoff</h2></summary>
<p><strong>Catatan:</strong> Mengkaji hubungan ekuivalensi logis antara Teorema Tychonoff penuh, Aksioma Pilihan (AC), dan varian Hausdorff yang lebih lemah.</p>
  <details>
  <summary><h3>A. Aksioma Pilihan dan produk ruang tak kosong</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana keberadaan satu titik di dalam produk tak kosong Π_{α∈J} X_α sendiri merupakan bentuk setara Aksioma Pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana keberadaan satu titik di dalam produk tak kosong Π_{α∈J} X_α sendiri merupakan bentuk setara Aksioma Pilihan.</p>
  <h4>Poin bahasan</h4>
  <p>Formulasi produk Kartesius dari Aksioma Pilihan: ∀α ∈ J, X_α ≠ ∅ ⇒ Π_{α∈J} X_α ≠ ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di ZF, pernyataan (∀α, X_α ≠ ∅ ⇒ Π X_α ≠ ∅) ekuivalen dengan AC (Kelley, 1950; Willard, 1970, §17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil fungsi pilihan f(α) ∈ X_α untuk mengidentifikasi elemen tunggal f ∈ Π X_α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa untuk ruang kosong ∅ tidak ada masalah memilih elemen, tetapi untuk tak terhitung banyak pasangan sepatu/kaus kaki tak berlabel diperlukan AC. Latihan: nyatakan Lemma Zorn tanpa menggunakan istilah topologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh ekuivalensi ZF antara Zorn, Well-Ordering, dan AC dirujuk ke Logika Matematika Buku 19-24.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pembuktian Teorema Kelley pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira AC hanya dipakai untuk membangun produk; di Teorema Kelley ia muncul kembali dari kekompakan topologi khusus.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Kelley: Tychonoff ⇒ Aksioma Pilihan di ZF</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema terkenal John Kelley (1950) bahwa Teorema Tychonoff untuk ruang kompak umum (tidak harus Hausdorff) mengimplikasikan AC dalam teori himpunan ZF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema terkenal John Kelley (1950) bahwa Teorema Tychonoff untuk ruang kompak umum (tidak harus Hausdorff) mengimplikasikan AC dalam teori himpunan ZF.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi topologi khusus T_α pada Y_α = X_α ∪ {p_α} dengan himpunan terbuka ∅, {p_α}, dan Y_α; bukti kekompakan Y_α dan penerapan Tychonoff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan F_α = X_α tertutup di Y_α dan keluarga tertutup ber-FIP ℱ_α = {π_α^{-1}(X_α)}, kekompakan Π Y_α menghasilkan titik x ∈ ⋂ π_α^{-1}(X_α) = Π X_α (Kelley, 1950).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan Y_α = X_α ∪ {p_α}, verifikasi Y_α kompak (penutup terbuka wajib memuat Y_α), verifikasi FIP pada {π_α^{-1}(X_α)}, lalu simpulkan irisan tak kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa topologi T_α = {∅, {p_α}, Y_α} selalu tidak Hausdorff bila |X_α| ≥ 1. Latihan: cek apakah {π_α^{-1}(X_α)} punya FIP tanpa memakai AC!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim hasil ini berlaku jika X_α diwajibkan Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara persis batas antara Tychonoff umum (setara AC) dan Tychonoff Hausdorff (lebih lemah dari AC).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahartikan titik p_α sebagai titik tambahan tunggal untuk semua α sekaligus; setiap faktor wajib mendapat p_α tersendiri.</p>
  </details>
  <details>
  <summary><h3>C. Varian Hausdorff dan Teorema Ultrafilter Boolean (BPI)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa Teorema Tychonoff untuk ruang kompak Hausdorff ekuivalen dengan Boolean Prime Ideal Theorem (BPI), yang secara ketat lebih lemah daripada AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa Teorema Tychonoff untuk ruang kompak Hausdorff ekuivalen dengan Boolean Prime Ideal Theorem (BPI), yang secara ketat lebih lemah daripada AC.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi BPI (setiap filter proper pada aljabar Boolean dapat diperluas ke ultrafilter), ekuivalensi Tychonoff-Hausdorff ⇔ BPI (Łoś &amp; Ryll-Nardzewski).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di ZF: AC ⇒ BPI ⇔ (Tychonoff untuk ruang kompak Hausdorff) (Engelking, 1989, §3.2; Willard, 1970, §17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sifat bukti ultrafilter pada Subbab 5.D: bila setiap X_α Hausdorff, limit tunggal membuat kita tak perlu memilih satu limit dari banyak kandidat!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa di ruang kompak Hausdorff, titik limit π_α(𝒰) tunggal sehingga fungsi pemilihan untuk membangun x = (x_α) otomatis terdefinisi tanpa AC. Latihan: di mana BPI masih dipakai?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kemandirian BPI dari AC (hasil forcing/Halpern-Lévy dirujuk ke Teori Himpunan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan nuansa logis yang sering terlewat dalam buku pengantar topologi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Tychonoff untuk ruang kompak Hausdorff juga setara penuh dengan AC.</p>
  </details>
  <details>
  <summary><h3>D. Kasus produk terhitung dan Aksioma Pilihan Terhitung</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi peran AC terhitung (CC) dan pilihan dependen (DC) dalam produk terhitung ruang metrik kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi peran AC terhitung (CC) dan pilihan dependen (DC) dalam produk terhitung ruang metrik kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Produk terhitung [0, 1]^ℕ, pembuktian kekompakan berurutan menggunakan argumen diagonal Cantor, dan perbandingan kebutuhan aksioma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada produk terhitung ruang metrik kompak, kekompakan dapat dibuktikan di ZF tanpa AC penuh (Steen &amp; Seebach, 1978, Pendahuluan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen diagonal Cantor untuk mengekstrak subbarisan yang konvergen pada setiap koordinat n ∈ ℕ sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa kubus Hilbert [0, 1]^ℕ kompak berurutan dan metrisabel oleh metrik d(x, y) = ∑ 2^{-n} |x_n - y_n|. Latihan: periksa apakah argumen diagonal bekerja untuk indeks tak terhitung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori kelengkapan ruang metrik (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa analisis klasik lebih jarang bersentuhan dengan Teorema Kelley.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua produk tak berhingga otomatis membutuhkan Zorn atau BPI penuh.</p>
  </details>
  <details>
  <summary><h3>E. Tychonoff untuk ruang kompak berhingga (Teorema Čech-Tychonoff)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau kasus khusus produk tak berhingga ruang diskret berhingga (seperti {0, 1}^J) yang juga ekuivalen dengan BPI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau kasus khusus produk tak berhingga ruang diskret berhingga (seperti {0, 1}^J) yang juga ekuivalen dengan BPI.</p>
  <h4>Poin bahasan</h4>
  <p>Kekompakan kubus Cantor {0, 1}^J dan ruang produk diskret berhingga ∏_{α∈J} F_α beserta posisi aksiomatiknya terhadap BPI di ZF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan '{0, 1}^J kompak untuk setiap himpunan J' ekuivalen dengan BPI di ZF (Engelking, 1989, §3.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lemma filter prima Boolean untuk membangun ultrafilter yang memisahkan setiap penutup terbuka dasar pada {0, 1}^J dan tunjukkan arah balik dari kekompakan {0, 1}^J menuju BPI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk J = {1, 2, 3}, {0, 1}^3 kompak karena hanya memiliki 8 titik; pada J tak terhitung, sifat tak terhubung total dan berat {0, 1}^J tetap kompak melalui BPI. Latihan: buktikan bahwa setiap himpunan silinder dasar di {0, 1}^J sekaligus terbuka dan tertutup (clopen).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung kekompakan {0, 1}^J ke logika proposisional dan pewarnaan graf De Bruijn-Erdős ditunda ke Bab 19.B-C agar tidak tumpang tindih.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan aplikasi mengejutkan Tychonoff di luar topologi geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan {0, 1}^J sepele karena faktornya hanya dua titik.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan hierarki kekuatan aksiomatik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum relasi implikasi di ZF antara AC, BPI, Tychonoff umum, Tychonoff Hausdorff, dan kekompakan berhingga-produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum relasi implikasi di ZF antara AC, BPI, Tychonoff umum, Tychonoff Hausdorff, dan kekompakan berhingga-produk.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram hierarki ZF: AC ⇔ Tychonoff umum ⇒ BPI ⇔ Tychonoff Hausdorff ⇔ {0,1}^J kompak ⇒ AC terhitung (untuk himpunan terhitung berhingga).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap implikasi dalam hierarki diuji dengan bukti langsung atau rujukan hasil kemandirian klasik (Kelley, 1950; Willard, 1970, §17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan lima teorema kekompakan berdasarkan aksioma minimum yang diperlukan di dalam ZF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan apakah Teorema Alaoglu (kekompakan bola satuan dual lemah-*) memerlukan AC penuh atau cukup BPI (cukup BPI!). Latihan: susun daftar empat aplikasi Tychonoff beserta kekuatan aksiomanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyelidiki bukti kemandirian Cohen/forcing.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bagian I (Teorema Tychonoff) dan membuka Bagian II (Kompaktifikasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan versi teorema Tychonoff yang mewajibkan Hausdorff dan yang tidak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengantar teori kompaktifikasi</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan kompaktifikasi secara abstrak, membandingkan dua kompaktifikasi melalui orde parsial, dan membangun poset 𝒦(X).</p>
  <details>
  <summary><h3>A. Definisi formal kompaktifikasi Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kompaktifikasi Hausdorff sebagai pasangan (K, e) berupa ruang kompak Hausdorff K dan benam rapat e: X → K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kompaktifikasi Hausdorff sebagai pasangan (K, e) berupa ruang kompak Hausdorff K dan benam rapat e: X → K.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat kompaktifikasi: K kompak Hausdorff, e: X → K homeomorfisme ke citranya e(X), dan cl_K(e(X)) = K; istilah remainder K \ e(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(K, e) kompaktifikasi X ⇔ K kompak Hausdorff, e benam topologis, dan cl_K(e(X)) = K (Munkres, 2000, §38; Willard, 1970, §19.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga syarat tersebut pada inklusi (0, 1) ↪ [0, 1] dan proyeksi stereografik ℝ^n ↪ S^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa [0, 1] adalah kompaktifikasi bagi (0, 1) dengan remainder {0, 1}, dan S^1 juga kompaktifikasi bagi (0, 1) dengan remainder satu titik. Latihan: mengapa [0, 2] bukan kompaktifikasi bagi (0, 1)?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus utama adalah kompaktifikasi Hausdorff; kompaktifikasi tak Hausdorff hanya disinggung sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi definisi dasar untuk Bab 8-18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat rapat cl_K(e(X)) = K; tanpa kerapatan, X bisa dibenamkan ke ruang kompak raksasa yang tak relevan.</p>
  </details>
  <details>
  <summary><h3>B. Syarat perlu dan cukup agar X memiliki kompaktifikasi Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ruang X memiliki kompaktifikasi Hausdorff jika dan hanya jika X merupakan ruang Tychonoff (completely regular Hausdorff / T_3½).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa ruang X memiliki kompaktifikasi Hausdorff jika dan hanya jika X merupakan ruang Tychonoff (completely regular Hausdorff / T_3½).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ruang Tychonoff (T_1 dan fungsi kontinu f: X → [0, 1] memisahkan titik dari himpunan tertutup), sifat keturunan T_3½ dari ruang kompak Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X memiliki kompaktifikasi Hausdorff ⇔ X ruang Tychonoff (T_3½) (Munkres, 2000, §38; Engelking, 1989, §3.5.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇒): setiap ruang kompak Hausdorff normal sehingga T_3½, dan T_3½ bersifat turun ke subruang. Arah (⇐): benam evaluasi ke kubus [0, 1]^{C(X,[0,1])} (lihat Bab 14).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa ℝ, (0, 1), dan ℚ semuanya memiliki kompaktifikasi Hausdorff karena metrisabel (sehingga normal dan T_3½). Latihan: mengapa ruang T_1 yang bukan Hausdorff tidak pernah punya kompaktifikasi Hausdorff?</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh benam evaluasi dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kompaktifikasi langsung ke sifat separasi Tychonoff.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua ruang Hausdorff (T_2) selalu memiliki kompaktifikasi Hausdorff; terdapat ruang Hausdorff yang gagal T_3½.</p>
  </details>
  <details>
  <summary><h3>C. Kesetaraan dua kompaktifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kapan dua kompaktifikasi (K_1, e_1) dan (K_2, e_2) dianggap sama secara topologis melalui homeomorfisme yang memperbaiki X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan kapan dua kompaktifikasi (K_1, e_1) dan (K_2, e_2) dianggap sama secara topologis melalui homeomorfisme yang memperbaiki X.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kesetaraan K_1 ≅_X K_2: terdapat homeomorfisme h: K_1 → K_2 sehingga h ∘ e_1 = e_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(K_1, e_1) ~ (K_2, e_2) ⇔ ∃ homeomorfisme h: K_1 → K_2 dengan h(e_1(x)) = e_2(x) ∀x ∈ X (Willard, 1970, §19.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa relasi ~ bersifat refleksif, simetris, dan transitif sehingga membentuk kelas kesetaraan kompaktifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa kompaktifikasi (0, 1) oleh S^1 dan oleh lingkaran berjari-jari 2 setara, tetapi tidak setara dengan [0, 1]. Latihan: tunjukkan bahwa homeomorfisme h yang memenuhi h ∘ e_1 = e_2 bersifat tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasikan kelas himpunan kardinalitas penuh dari 𝒦(X).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membuktikan ketunggalan kompaktifikasi satu-titik dan Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cukup K_1 dan K_2 homeomorfik sebagai ruang abstrak tanpa syarat h ∘ e_1 = e_2.</p>
  </details>
  <details>
  <summary><h3>D. Orde parsial pada 𝒦(X): kompaktifikasi yang lebih besar</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan relasi pra-orde K_1 ≥ K_2 jika terdapat peta kontinu f: K_1 → K_2 yang mengekalkan X, dan membuktikan antisimetri modulo kesetaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan relasi pra-orde K_1 ≥ K_2 jika terdapat peta kontinu f: K_1 → K_2 yang mengekalkan X, dan membuktikan antisimetri modulo kesetaraan.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi K_1 ≥ K_2 (peta kontinu surjektif f: K_1 → K_2 dengan f ∘ e_1 = e_2), sifat f(K_1 \ e_1(X)) = K_2 \ e_2(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: K_1 → K_2 kontinu dengan f ∘ e_1 = e_2, maka f surjektif dan f(K_1 \ e_1(X)) = K_2 \ e_2(X) (Engelking, 1989, §3.5.4; Willard, 1970, §19.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti surjektivitas: f(K_1) kompak sehingga tertutup di K_2, dan memuat e_2(X) rapat sehingga f(K_1) = K_2. Bukti pemetaan remainder: pakai Hausdorff dan kepadatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan [0, 1] ≥ S^1 sebagai kompaktifikasi dari (0, 1) dengan peta kuosien yang merekatkan 0 dan 1. Latihan: buktikan bahwa jika K_1 ≥ K_2 dan K_2 ≥ K_1, maka K_1 ~ K_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur semilattice lengkap penuh dari 𝒦(X) hanya diringkas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Memposisikan kompaktifikasi satu-titik (elemen terkecil) dan Stone-Čech (elemen terbesar) dalam satu gambar.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa peta f: K_1 → K_2 yang memperbaiki X wajib mengirim remainder ke remainder (tidak pernah ke dalam X).</p>
  </details>
  <details>
  <summary><h3>E. Contoh beragam kompaktifikasi pada satu ruang yang sama</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis beberapa kompaktifikasi berbeda dari ruang terbuka (0, 1) dan bidang ℝ^2 untuk memperkaya intuisi geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis beberapa kompaktifikasi berbeda dari ruang terbuka (0, 1) dan bidang ℝ^2 untuk memperkaya intuisi geometris.</p>
  <h4>Poin bahasan</h4>
  <p>Kompaktifikasi (0, 1) ke [0, 1], ke S^1, ke kurva sinus topolog tertutup; kompaktifikasi ℝ^2 ke S^2 dan cakram tertutup D^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Remainder [0, 1]\(0,1) memiliki 2 titik, S^1\(0,1) 1 titik, dan cakram tertutup D^2\ℝ^2 homeomorfik dengan S^1 (Munkres, 2000, §38).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kardinalitas dan topologi remainder dari setiap kompaktifikasi yang diberikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan kompaktifikasi ℝ ke [-∞, +∞] (dua titik) dengan ℝ ke S^1 (satu titik) dan tunjukkan peta kontinu [-∞, +∞] → S^1. Latihan: berikan contoh kompaktifikasi (0, 1) dengan remainder homeomorfik dengan [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva sinus topolog tertutup hanya dianalisis dari sisi kerapatan dan remainder.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan contoh visual sebelum merumuskan kompaktifikasi satu-titik (Bab 8) dan Stone-Čech (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kompaktifikasi selalu menambah tepat satu atau dua titik saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Konstruksi kompaktifikasi satu-titik (Alexandroff)</h2></summary>
<p><strong>Catatan:</strong> Membangun kompaktifikasi satu-titik X* secara eksplisit dan mengkarakterisasi kapan X* bersifat kompak dan Hausdorff.</p>
  <details>
  <summary><h3>A. Definisi himpunan dan topologi X* = X ∪ {∞}</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan topologi Alexandroff pada X* dengan menambahkan satu titik ∞ di luar X dan menentukan dua jenis himpunan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan topologi Alexandroff pada X* dengan menambahkan satu titik ∞ di luar X dan menentukan dua jenis himpunan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan X* = X ∪ {∞} (∞ ∉ X), koleksi T* = T_X ∪ {X* \ C : C ⊆ X tertutup dan kompak di X}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U ∈ T* ⇔ (U ∈ T_X) atau (X* \ U tertutup dan kompak di X) (Munkres, 2000, §29; Willard, 1970, §19.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ketiga aksioma topologi pada T*: (1) ∅ dan X* ada di T*, (2) gabungan sembarang, (3) irisan berhingga dipecah menjadi empat kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa kasus irisan dua lingkungan ∞: (X* \ C_1) ∩ (X* \ C_2) = X* \ (C_1 ∪ C_2); karena gabungan dua kompak tetap kompak, hasilnya ada di T*. Latihan: periksa kasus U ∈ T_X diiris X* \ C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan X kompak lokal atau Hausdorff saat membuktikan T* adalah topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan konstruksi eksplisit paling mendasar dalam seluruh Bab 8-12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan syarat C tertutup (tidak hanya kompak) ketika X belum diasumsikan Hausdorff.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi kekompakan X* dan benam X ↪ X*</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa X* selalu kompak tanpa syarat apa pun pada X, dan inklusi X ↪ X* selalu berupa benam topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa X* selalu kompak tanpa syarat apa pun pada X, dan inklusi X ↪ X* selalu berupa benam topologis.</p>
  <h4>Poin bahasan</h4>
  <p>Penutup terbuka 𝒞 dari X* selalu memiliki U_0 yang memuat ∞ sehingga sisa X* \ U_0 = C kompak; topologi subruang dari T* pada X tepat sama dengan T_X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀𝒞 penutup terbuka X*, pilih U_0 ∈ 𝒞 dengan ∞ ∈ U_0; tutup C = X* \ U_0 dengan berhingga anggota 𝒞 (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan keterbukaan U ∩ X untuk setiap U ∈ T* (baik kasus U ∈ T_X maupun U = X* \ C), lalu buktikan kekompakan X*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa hasil X* bila X = [0, 1] (sudah kompak): himpunan {∞} terbuka sehingga ∞ menjadi titik terasing. Latihan: kapan {∞} bukan titik terasing (yaitu kapan X rapat di X*)?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian syarat Hausdorff X* dipisahkan khusus ke Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan sifat dasar X* sebelum menguji syarat Hausdorff.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira X selalu rapat di X*; faktanya X rapat di X* jika dan hanya jika X tidak kompak.</p>
  </details>
  <details>
  <summary><h3>C. Syarat perlu dan cukup agar X* Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa X* merupakan ruang kompak Hausdorff jika dan hanya jika X adalah ruang Hausdorff yang kompak lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa X* merupakan ruang kompak Hausdorff jika dan hanya jika X adalah ruang Hausdorff yang kompak lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria Hausdorff untuk pasangan (x, ∞): keberadaan lingkungan terbuka lepas U ∋ x dan X* \ C ∋ ∞ dengan C kompak tertutup memuat cl(U).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X* Hausdorff ⇔ X Hausdorff dan kompak lokal (Munkres, 2000, §29; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan arah (⇒) dengan memisahkan x ∈ X dari ∞ dan menunjukkan cl_X(U) tertutup di kompak C; buktikan arah (⇐) menggunakan lingkungan kompak relatif di sekitar x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan kriteria ini untuk melihat mengapa ℚ* tidak Hausdorff (ℚ tidak kompak lokal). Latihan: jika X diskret tak berhingga, tunjukkan X* adalah ruang kompak Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi mendalam kekompakan lokal menjadi milik Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan syarat standar yang membuat X* sah disebut kompaktifikasi Hausdorff.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap ruang tak kompak Hausdorff pasti punya kompaktifikasi satu-titik Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Syarat X rapat di X* (bila X tidak kompak)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dikotomi bahwa X rapat di X* tepat ketika X tidak kompak, serta perilaku titik terasing ∞ saat X kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dikotomi bahwa X rapat di X* tepat ketika X tidak kompak, serta perilaku titik terasing ∞ saat X kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Karakterisasi cl_{X*}(X) = X* ⇔ ∞ ∈ cl_{X*}(X) ⇔ X tidak kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∞ ∈ cl_{X*}(X) ⇔ ∀C ⊆ X kompak tertutup, (X* \ C) ∩ X ≠ ∅ ⇔ X ≠ C (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung dengan mengambil lingkungan dasar ∞ berbentuk X* \ C dan memeriksa kapan X \ C tak kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa kompaktifikasi satu-titik dari ruang berhingga F = {1, 2, 3}: X* = {1, 2, 3, ∞} diskret dan F tidak rapat di X*. Latihan: tunjukkan bahwa pada ℝ, ℝ* = ℝ ∪ {∞} memuat ℝ sebagai subruang rapat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konsep kerapatan abstrak (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tiga syarat lengkap kompaktifikasi Hausdorff (kompak, Hausdorff, benam rapat).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan X* selalu merupakan kompaktifikasi dari X bahkan saat X sendiri sudah kompak.</p>
  </details>
  <details>
  <summary><h3>E. Ketunggalan kompaktifikasi satu-titik hingga kesetaraan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika K adalah sembarang kompaktifikasi Hausdorff dari X dengan remainder satu titik K \ e(X) = {p}, maka K setara dengan X*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika K adalah sembarang kompaktifikasi Hausdorff dari X dengan remainder satu titik K \ e(X) = {p}, maka K setara dengan X*.</p>
  <h4>Poin bahasan</h4>
  <p>Bijeksi h: X* → K dengan h(x) = e(x) dan h(∞) = p; verifikasi kekontinuan dan sifat tertutup untuk menyimpulkan homeomorfisme.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika K kompaktifikasi Hausdorff dengan |K \ e(X)| = 1, maka K ~ X* (Willard, 1970, §19.3; Engelking, 1989, §3.5.11).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan h^{-1}(V) terbuka di X* untuk kedua kasus p ∉ V dan p ∈ V (di mana K \ V kompak di K dan terkandung di e(X)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan ketunggalan ini untuk menyimpulkan ℝ* ≅ S^1 tanpa membangun rumus homeomorfisme secara eksplisit pada langkah akhir. Latihan: buktikan pula bahwa (X*)* tidak diperlukan karena X* sudah kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompaktifikasi dua-titik seperti Freudenthal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar identifikasi cepat ℝ^n* ≅ S^n pada Bab 9-10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi bahwa K \ V tertutup sekaligus kompak sehingga e^{-1}(K \ V) benar-benar kompak di X.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sifat lanjutan kompaktifikasi satu-titik</h2></summary>
<p><strong>Catatan:</strong> Menganalisis posisi X* sebagai elemen terkecil di 𝒦(X), sifat metrisabilitasnya, dan perilaku perluasan peta kontinu menuju X*.</p>
  <details>
  <summary><h3>A. X* sebagai elemen terkecil pada poset 𝒦(X)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk ruang kompak lokal Hausdorff tak kompak X, X* adalah kompaktifikasi Hausdorff terkecil (minimal sekaligus minimum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk ruang kompak lokal Hausdorff tak kompak X, X* adalah kompaktifikasi Hausdorff terkecil (minimal sekaligus minimum).</p>
  <h4>Poin bahasan</h4>
  <p>Untuk setiap kompaktifikasi Hausdorff K dari X, peta f: K → X* yang mengekalkan X dan mengirim seluruh remainder K \ e(X) ke ∞ selalu kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀K ∈ 𝒦(X), K ≥ X* melalui peta ciut remainder f(k) = k (k ∈ X), f(k) = ∞ (k ∈ K \ X) (Engelking, 1989, §3.5.11; Willard, 1970, §19.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan kekontinuan f dengan mengambil pra-peta dua jenis terbuka di X*: (1) U ∈ T_X memberi f^{-1}(U) = U terbuka di K, (2) X* \ C memberi f^{-1}(X* \ C) = K \ C terbuka di K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada X = (0, 1) dan K = [0, 1]: peta f merekatkan 0 dan 1 menjadi ∞ sehingga [0, 1] ≥ S^1. Latihan: jelaskan mengapa peta f tidak pernah kontinu jika C hanya tertutup tetapi tidak kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Posisi elemen terbesar βX ditunda hingga Bab 14-15.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi struktur orde 𝒦(X) dari ujung bawah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peta ciut f: K → X* harus bersifat injektif.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan sifat X* dengan sifat X (keterbilangan dan separabilitas)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kondisi agar X* bersifat pertama-terhitung, kedua-terhitung, dan separabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kondisi agar X* bersifat pertama-terhitung, kedua-terhitung, dan separabel.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbilangan basis lingkungan ∞ melalui barisan pemadatan kompak K_1 ⊆ K_2 ⊆ ... (σ-kompak / exhaustion by compact sets).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X kompak lokal Hausdorff tak kompak: X* kedua-terhitung ⇔ X kedua-terhitung (Munkres, 2000, §29; Willard, 1970, §19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan basis terhitung lingkungan kompak relatif di X untuk membangun barisan kompak K_n yang menelan setiap kompak C ⊆ X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa ℝ* kedua-terhitung sedangkan untuk ruang diskret tak terhitung D, D* tidak pertama-terhitung di ∞. Latihan: buktikan bahwa jika X separabel, maka X* selalu separabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail lengkap teorema metrisasi Urysohn dibahas pada kelompok 04 Buku 15-18.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kapan X* dapat dimetrisasi pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang diskret tak terhitung D punya titik ∞ yang dapat didekati oleh barisan di D.</p>
  </details>
  <details>
  <summary><h3>C. Metrisabilitas kompaktifikasi satu-titik</h3></summary>
  <p><strong>Catatan:</strong> Mengkarakterisasi kapan X* dapat diberi metrik yang kompatibel dengan topologi Alexandroff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkarakterisasi kapan X* dapat diberi metrik yang kompatibel dengan topologi Alexandroff.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria: X* metrisabel ⇔ X kompak lokal, Hausdorff, dan kedua-terhitung (atau ekuivalen: X kompak lokal metrisabel dan separabel).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X* metrisabel ⇔ X kompak lokal Hausdorff dan kedua-terhitung (Engelking, 1989, §4.2; Willard, 1970, §23).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇒): X* kompak metrisabel sehingga kedua-terhitung dan turun ke X. Arah (⇐): pakai sifat kedua-terhitung + kompak Hausdorff (Teorema Metrisasi Urysohn).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa garis panjang (long line) yang kompak lokal Hausdorff tak kedua-terhitung tidak punya kompaktifikasi satu-titik metrisabel. Latihan: periksa metrisabilitas (ℤ)* sebagai barisan konvergen {1/n : n ≥ 1} ∪ {0}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Metrisasi Urysohn secara penuh (milik Buku 17-18).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan kriteria cepat menentukan apakah X* berperilaku seperti ruang metrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cukup X metrisabel dan kompak lokal agar X* metrisabel (melupakan keterbilangan kedua/separabilitas).</p>
  </details>
  <details>
  <summary><h3>D. Perluasan peta proper kontinu ke kompaktifikasi satu-titik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap peta kontinu proper f: X → Y antar ruang kompak lokal Hausdorff meluas secara kontinu ke f*: X* → Y* dengan f*(∞_X) = ∞_Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap peta kontinu proper f: X → Y antar ruang kompak lokal Hausdorff meluas secara kontinu ke f*: X* → Y* dengan f*(∞_X) = ∞_Y.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ringkas peta proper (pra-peta kompak selalu kompak) dan verifikasi kekontinuan f* pada ∞_X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f*: X* → Y* kontinu dengan f*(∞_X) = ∞_Y ⇔ f: X → Y kontinu dan proper (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pra-peta (f*)^{-1}(Y* \ K) = X* \ f^{-1}(K) untuk setiap kompak K ⊆ Y; ini terbuka di X* tepat bila f^{-1}(K) kompak di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa bahwa fungsi polinomial p(z) = z^k (k ≥ 1) di ℂ bersifat proper sehingga meluas kontinu ke p*: S^2 → S^2 dengan p*(∞) = ∞. Latihan: mengapa f(x) = sin(x) pada ℝ tidak meluas kontinu ke ℝ* → ℝ*?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menyeluruh pemetaan proper dan partisi kesatuan ada di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sifat fungtorial kompaktifikasi satu-titik untuk kategori peta proper.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap peta kontinu f: X → Y meluas kontinu ke X* → Y*.</p>
  </details>
  <details>
  <summary><h3>E. Contoh tandingan: ruang tanpa kompaktifikasi satu-titik Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa ℚ dan ruang l^2 berdimensi tak terhitung gagal memiliki kompaktifikasi satu-titik Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mengapa ℚ dan ruang l^2 berdimensi tak terhitung gagal memiliki kompaktifikasi satu-titik Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan kekompakan lokal di setiap titik pada ℚ dan pada bola satuan tertutup l^2 (Lemma Riesz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℚ, setiap lingkungan terbuka memuat barisan rasional yang konvergen ke bilangan irasional sehingga tidak punya penutup kompak (Steen &amp; Seebach, 1978, #28).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa jika C kompak di ℚ memuat selang terbuka (a, b) ∩ ℚ, maka C tertutup di ℝ dan kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℚ*, tunjukkan dua titik 0 dan ∞ tidak dapat dipisahkan oleh himpunan terbuka lepas. Latihan: tunjukkan pula ruang diskret tak terhitung tetap punya X* Hausdorff (karena kompak lokal!).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat lengkap ruang Banach tidak diulang (Analisis Fungsional).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas ruang penerapan Alexandroff dibanding kompaktifikasi Stone-Čech (yang selalu ada untuk semua ruang Tychonoff).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang metrisabel seperti ℚ otomatis cocok untuk kompaktifikasi satu-titik.</p>
  </details>
  <details>
  <summary><h3>F. Hubungan kompaktifikasi satu-titik dengan kekompakan relatif</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri-ciri barisan/jaring yang 'menuju ∞' di X* sebagai jaring yang akhirnya meninggalkan setiap himpunan kompak di X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum ciri-ciri barisan/jaring yang 'menuju ∞' di X* sebagai jaring yang akhirnya meninggalkan setiap himpunan kompak di X.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi x_d → ∞ ⇔ untuk setiap C ⊆ X kompak, ∃d_0 sehingga ∀d ≥ d_0, x_d ∉ C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x_d → ∞ di X* ⇔ ∀C kompak tertutup di X, x_d akhirnya berada di X \ C (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan definisi lingkungan dasar ∞ berbentuk X* \ C langsung ke bahasa jaring dan barisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa barisan x_n = (-1)^n n pada ℝ konvergen ke ∞ di ℝ* meski tidak punya limit di garis diperluas [-∞, +∞]. Latihan: periksa konvergensi z_n = n e^{in} pada ℂ* ≅ S^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang batas kalkulus satu variabel (Calculus Buku 01-02).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu transisi mulus ke contoh geometris Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan konvergensi ke ∞ di ℝ* dengan limit +∞ pada garis real diperluas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Contoh konkret kompaktifikasi garis, bidang, dan ruang Euclidean</h2></summary>
<p><strong>Catatan:</strong> Menerapkan teori kompaktifikasi satu-titik pada garis ℝ, bidang ℝ^2, ruang ℝ^n, dan ruang diskret melalui proyeksi stereografik.</p>
  <details>
  <summary><h3>A. Kompaktifikasi garis real ℝ ke lingkaran S^1</h3></summary>
  <p><strong>Catatan:</strong> Membangun homeomorfisme eksplisit antara ℝ* = ℝ ∪ {∞} dan lingkaran satuan S^1 melalui proyeksi stereografik dari kutub utara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun homeomorfisme eksplisit antara ℝ* = ℝ ∪ {∞} dan lingkaran satuan S^1 melalui proyeksi stereografik dari kutub utara.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus proyeksi stereografik p: S^1 \ {(0,1)} → ℝ dan inversnya, pemetaan kutub utara (0, 1) ke ∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(x, y) = x / (1 - y) dan p^{-1}(t) = (2t/(t^2+1), (t^2-1)/(t^2+1)) (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi p dan p^{-1} kontinu saling invers, perpanjang p(0, 1) = ∞, lalu gunakan ketunggalan kompaktifikasi satu-titik (Bab 8.E).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan citra himpunan {t ∈ ℝ : |t| &gt; 10} di S^1 dan lihat bahwa ia tepat lingkungan terbuka kutub utara (0, 1). Latihan: buktikan bahwa kedua ujung -∞ dan +∞ direkatkan pada titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dua-titik kompaktifikasi [-∞, +∞] selain sebagai pembanding (Subbab B).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi model geometris pertama untuk semua kompaktifikasi satu-titik ℝ^n.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi bahwa p^{-1}(ℝ) rapat di S^1 sebelum memakai ketunggalan.</p>
  </details>
  <details>
  <summary><h3>B. Garis real diperluas [-∞, +∞] (kompaktifikasi dua-titik)</h3></summary>
  <p><strong>Catatan:</strong> Mengonstruksi garis real diperluas dengan topologi urutan sebagai kompaktifikasi dua-titik dari ℝ dan membandingkannya dengan ℝ*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi garis real diperluas dengan topologi urutan sebagai kompaktifikasi dua-titik dari ℝ dan membandingkannya dengan ℝ*.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi urutan pada [-∞, +∞], homeomorfisme [-∞, +∞] ≅ [-1, 1] melalui arctan atau t/(1+|t|), dan peta kuosien [-∞, +∞] → S^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>[-∞, +∞] ≅ [-1, 1] melalui g(t) = (2/π) arctan(t), g(±∞) = ±1 (Willard, 1970, §19; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek g bijeksi mempertahankan urutan sehingga homeomorfisme urutan, lalu simpulkan [-∞, +∞] kompak Hausdorff dengan remainder {-∞, +∞}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa [-∞, +∞] ≥ ℝ* dalam poset 𝒦(ℝ). Latihan: jelaskan apakah ada kompaktifikasi Hausdorff dari ℝ dengan tepat tiga titik remainder.</p>
  <h4>Batas Cakupan</h4>
  <p>Aritmetika extended reals di teori ukuran dibahas pada cabang Analisis Real.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa satu ruang yang sama dapat memiliki banyak kompaktifikasi non-ekivalen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ujung +∞ dan -∞ selalu menyatu dalam setiap kompaktifikasi garis real.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi stereografik bidang ℝ^2 ke bola Riemann S^2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan homeomorfisme antara kompaktifikasi satu-titik bidang ℝ^2 (dan ℂ) dengan bola Riemann S^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan homeomorfisme antara kompaktifikasi satu-titik bidang ℝ^2 (dan ℂ) dengan bola Riemann S^2.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus stereografik p: S^2 \ {N} → ℝ^2, pemetaan lingkaran dan garis pada ℝ^2 menjadi lingkaran pada S^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(x, y, z) = (x/(1-z), y/(1-z)), p^{-1}(u, v) = (2u, 2v, u^2+v^2-1) / (u^2+v^2+1) (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi invers dan kekontinuan di seluruh titik, lalu periksa bahwa garis lurus di ℝ^2 berkorespondensi dengan lingkaran melalui kutub utara N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa |u^2 + v^2| → ∞ berkorespondensi dengan titik mendekati kutub utara (0, 0, 1). Latihan: periksa jarak sferis antara dua titik besar z_1, z_2 ∈ ℂ.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori transformasi Möbius dan holomorfik dibahas pada Analisis Kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Topologi Umum dengan Geometri Kompleks (bola Riemann).</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru menuliskan tanda pada komponen z (seharusnya u^2+v^2-1 bukan 1-u^2-v^2 bila N = (0,0,1)).</p>
  </details>
  <details>
  <summary><h3>D. Kompaktifikasi ℝ^n ke bola n-dimensi S^n</h3></summary>
  <p><strong>Catatan:</strong> Mengeneralisasi proyeksi stereografik ke dimensi sembarang n ≥ 1 sehingga ℝ^{n*} ≅ S^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengeneralisasi proyeksi stereografik ke dimensi sembarang n ≥ 1 sehingga ℝ^{n*} ≅ S^n.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus koordinat p: S^n \ {N} → ℝ^n dan invers p^{-1}, sifat homeomorfisme dan sifat satu-titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(x_1, ..., x_n, x_{n+1}) = (1 / (1 - x_{n+1})) (x_1, ..., x_n) (Willard, 1970, §19.3; Engelking, 1989, §3.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ||p^{-1}(u)||^2 = 1 dan p(p^{-1}(u)) = u untuk sembarang u ∈ ℝ^n, lalu simpulkan ℝ^{n*} ≅ S^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung p^{-1}(0, ..., 0) = (0, ..., 0, -1) (kutub selatan). Latihan: buktikan bahwa untuk n ≥ 2, remainder S^n \ ℝ^n masih tunggal sementara ℝ^n \ {0} punya dua ujung.</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi diferensial dari manifold S^n dibahas pada cabang Geometri/Topologi Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan model baku bagi ruang Euclidean terkompaktifikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ℝ^n dengan n ≥ 2 memiliki kompaktifikasi dua-titik seperti [-∞, +∞] (faktanya ℝ^n hanya punya satu ujung!).</p>
  </details>
  <details>
  <summary><h3>E. Kompaktifikasi satu-titik ruang diskret ℕ* dan ruang diskret tak terhitung</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk konkret ℕ* sebagai barisan konvergen {0} ∪ {1/n : n ≥ 1} serta ruang Fort D* untuk D tak terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bentuk konkret ℕ* sebagai barisan konvergen {0} ∪ {1/n : n ≥ 1} serta ruang Fort D* untuk D tak terhitung.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi ℕ* ≅ {0} ∪ {1/n : n ≥ 1}, struktur lingkungan ∞ pada D* (himpunan kofinit), dan perbedaan metrisabilitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang diskret D, kompak tertutup ⇔ berhingga; jadi U ∋ ∞ terbuka ⇔ D \ U berhingga (Steen &amp; Seebach, 1978, #23).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan himpunan terbuka di D* dengan definisi topologi titik tertentu/kofinit Fort pada titik ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa ℕ* metrisabel sedangkan ℝ_diskret* (ruang Fort tak terhitung) gagal pertama-terhitung di ∞. Latihan: buktikan setiap fungsi f: ℕ* → ℝ kontinu ⇔ lim_{n→∞} f(n) = f(∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat Stone-Čech βℕ (khusus Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan tolok ukur sederhana sebelum membandingkannya dengan βℕ pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang Fort tak terhitung sama dengan topologi kofinit (di Fort, semua titik selain ∞ terisolasi!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kompaktifikasi Wallman dan kompak tak Hausdorff</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan konstruksi kompaktifikasi Wallman menggunakan ultrafilter himpunan tertutup untuk ruang T_1 dan melihat hubungannya dengan Stone-Čech.</p>
  <details>
  <summary><h3>A. Filter himpunan tertutup dan ultrafilter tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan keluarga tertutup ber-FIP pada ruang T_1 dan memperluasnya menjadi ultrafilter tertutup (z-ultrafilter/closed ultrafilter).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan keluarga tertutup ber-FIP pada ruang T_1 dan memperluasnya menjadi ultrafilter tertutup (z-ultrafilter/closed ultrafilter).</p>
  <h4>Poin bahasan</h4>
  <p>Koleksi ℱ berisi himpunan tertutup tak kosong yang tertutup terhadap irisan berhingga dan superset tertutup; ultrafilter tertutup maksimal ω.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang T_1, setiap keluarga tertutup ber-FIP termuat dalam suatu ultrafilter tertutup maksimal (Willard, 1970, §19K; Engelking, 1989, §3.6.21).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan Lemma Zorn pada poset semua filter tertutup yang memuat ℱ_0, lalu verifikasi sifat bahwa jika F tertutup memotong semua anggota ω maka F ∈ ω.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk setiap x ∈ X di ruang T_1, koleksi ω_x = {F tertutup : x ∈ F} adalah ultrafilter tertutup. Latihan: mengapa aksioma T_1 dibutuhkan agar ω_x ≠ ω_y untuk x ≠ y?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori ultrafilter umum dari nol (lihat Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ruang titik ω(X) untuk konstruksi Wallman pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira filter tertutup menggunakan seluruh himpunan bagian X; hanya himpunan tertutup F ⊆ X yang dihitung.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Wallman pada ruang ω(X)</h3></summary>
  <p><strong>Catatan:</strong> Membangun topologi pada himpunan semua ultrafilter tertutup ω(X) melalui basis tertutup F* = {ω ∈ ω(X) : F ∈ ω}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun topologi pada himpunan semua ultrafilter tertutup ω(X) melalui basis tertutup F* = {ω ∈ ω(X) : F ∈ ω}.</p>
  <h4>Poin bahasan</h4>
  <p>Basis tertutup {F* : F tertutup di X}, sifat (F_1 ∪ F_2)* = F_1* ∪ F_2*, (F_1 ∩ F_2)* = F_1* ∩ F_2*, dan inklusi rapat e: X → ω(X), x ↦ ω_x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U ∈ T_ω ⇔ U = ω(X) \ F* = {ω ∈ ω(X) : F ∉ ω} membentuk basis himpunan terbuka pada ω(X) (Willard, 1970, §19K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan (F_1 ∪ F_2)* = F_1* ∪ F_2* dengan sifat maksimalitas ultrafilter tertutup, lalu cek ω(X) kompak melalui FIP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa e(X) rapat di ω(X) karena setiap basis terbuka yang tak kosong memuat ω_x untuk suatu x ∈ X. Latihan: buktikan bahwa ω(X) selalu berupa ruang T_1 kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke kompaktifikasi Samuel dari ruang uniform.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alternatif konstruksi kompaktifikasi murni topologis tanpa menggunakan fungsi kontinu ke [0, 1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa irisan sembarang F_α* sama dengan (⋂ F_α)* hanya pada kondisi tertentu; gunakan sifat basis tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Kapan kompaktifikasi Wallman Hausdorff?</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ω(X) merupakan ruang Hausdorff jika dan hanya jika X adalah ruang normal (T_4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa ω(X) merupakan ruang Hausdorff jika dan hanya jika X adalah ruang normal (T_4).</p>
  <h4>Poin bahasan</h4>
  <p>Syarat pemisahan dua ultrafilter tertutup berbeda ω_1 ≠ ω_2 melalui dua himpunan tertutup lepas F_1 ∈ ω_1, F_2 ∈ ω_2 dan lingkungan terbuka lepas dari normalitas X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang T_1: ω(X) Hausdorff ⇔ X normal (T_4) (Engelking, 1989, §3.6.22; Willard, 1970, §19K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan normalitas X untuk memisahkan F_1 dan F_2 oleh U_1, U_2 terbuka lepas, lalu pisahkan ω_1 dan ω_2 oleh basis terbuka dari X \ U_1 dan X \ U_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpulkan bahwa untuk setiap ruang normal T_4, kompaktifikasi Wallman ω(X) tepat setara dengan kompaktifikasi Stone-Čech βX! Latihan: mengapa ω(X) tidak Hausdorff untuk papan Tychonoff?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah Wallman-Frink secara panjang (hanya disinggung di Subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara tajam dua konstruksi klasik: Wallman (geometris-tertutup) dan Stone-Čech (analitik-fungsional).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ω(X) = βX berlaku untuk semua ruang Tychonoff tanpa syarat normalitas.</p>
  </details>
  <details>
  <summary><h3>D. Sifat perluasan fungsi tertutup ke ω(X)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana setiap fungsi kontinu dari ruang normal X ke ruang kompak Hausdorff K meluas secara kontinu ke ω(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana setiap fungsi kontinu dari ruang normal X ke ruang kompak Hausdorff K meluas secara kontinu ke ω(X).</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi perluasan f̃(ω) sebagai titik tunggal di ⋂_{F∈ω} cl_K(f(F)) dengan memakai FIP dan sifat Hausdorff K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: X → K kontinu, {cl_K(f(F)) : F ∈ ω} memiliki FIP di ruang kompak K sehingga irisannya tak kosong (Willard, 1970, §19K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan ketunggalan titik irisan menggunakan normalitas X dan pemisahan dua titik berbeda y_1 ≠ y_2 di ruang kompak Hausdorff K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: untuk X = ℕ normal dan f: ℕ → [0, 1] dengan f(n) = 1/n, setiap ultrafilter bebas ω memuat seluruh himpunan kofinit {n : n ≥ N}, sehingga cl(f({n ≥ N})) = {0} ∪ {1/n : n ≥ N} dan ⋂_{F∈ω} cl(f(F)) = {0}, memberi f̃(ω) = 0. Latihan: verifikasi di langkah mana normalitas X menjamin ketunggalan f̃(ω) untuk ruang normal umum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti perluasan pada βX via benam evaluasi (Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara konseptual mengapa ω(X) memenuhi sifat universal Stone-Čech ketika X normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan irisan ⋂ cl_K(f(F)) otomatis berisi tepat satu titik tanpa memakai sifat normal X.</p>
  </details>
  <details>
  <summary><h3>E. Contoh konkret dan perbedaan ω(X) vs βX</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ω(X) dengan kompaktifikasi satu-titik dan βX pada kasus ℕ, ℝ, dan ruang Tychonoff non-normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan ω(X) dengan kompaktifikasi satu-titik dan βX pada kasus ℕ, ℝ, dan ruang Tychonoff non-normal.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi ω(ℕ) ≅ βℕ (karena ℕ diskret sehingga normal), ω(ℝ) ≅ βℝ, dan peringatan kegagalan ω(X) = βX pada ruang non-normal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X normal (seperti ℕ dan ℝ), ω(X) ~ βX; untuk X T_3½ tak normal, ω(X) gagal Hausdorff (Steen &amp; Seebach, 1978, #82).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga ruang: ruang X kompak lokal tak normal, ω(X) (kompak T_1 bukan T_2), dan βX (kompak T_2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa ω(ℕ) tepat menjadi ruang semua ultrafilter pada ℕ (karena di ℕ semua himpunan tertutup). Latihan: sebutkan satu ruang Tychonoff tak normal klasik.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penuh ruang Tychonoff non-normal (papan Tychonoff) dibahas singkat di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup gambaran teori kompaktifikasi murni himpunan sebelum masuk ke ruang fungsi dan Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kompaktifikasi bertipe Wallman selalu berujung pada ruang Hausdorff.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perbandingan dan klasifikasi awal kompaktifikasi</h2></summary>
<p><strong>Catatan:</strong> Mengembangkan kerangka analitis untuk membandingkan kompaktifikasi satu-titik, dua-titik, dan multi-titik dari sudut pandang remainder.</p>
  <details>
  <summary><h3>A. Kompaktifikasi Freudenthal (teori ujung ruang)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep ujung (ends) ruang kompak lokal terhubung dan kompaktifikasi Freudenthal sebagai perluasan dengan remainder tak terhubung total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep ujung (ends) ruang kompak lokal terhubung dan kompaktifikasi Freudenthal sebagai perluasan dengan remainder tak terhubung total.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian ujung melalui barisan komponen tak terbatas dari X \ K_n (untuk exhaustion kompak K_n), serta kompaktifikasi dua-titik ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang ℝ memiliki 2 ujung, ℝ^n (n ≥ 2) memiliki 1 ujung, dan pohon biner tak berhingga memiliki 2^{ℵ_0} ujung (cantor set) (Engelking, 1989, §3.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah komponen tak terbatas dari X \ K_n saat kompak K_n membesar; ambil limit inversnya sebagai himpunan ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan jumlah ujung dari tabung silinder S^1 × ℝ (2 ujung) dan bidang berlubang ℝ^2 \ {0} (2 ujung: 0 dan ∞). Latihan: berapa ujung dari garis bercabang-Y?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori ujung grup geometris secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi jembatan intuitif antara kompaktifikasi satu-titik (semua ujung disatukan) dan kompaktifikasi yang lebih besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah ujung ruang bergantung pada pemilihan barisan kompak K_n.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Remainder pada ruang kompak lokal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika X adalah ruang kompak lokal Hausdorff, maka untuk setiap kompaktifikasi Hausdorff K dari X, remainder K \ e(X) selalu tertutup di K (sehingga kompak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika X adalah ruang kompak lokal Hausdorff, maka untuk setiap kompaktifikasi Hausdorff K dari X, remainder K \ e(X) selalu tertutup di K (sehingga kompak).</p>
  <h4>Poin bahasan</h4>
  <p>Fakta: X terbuka dalam setiap kompaktifikasi Hausdorff K ⇔ X kompak lokal (dan Hausdorff).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X T_3½: X kompak lokal ⇔ ∀K ∈ 𝒦(X), e(X) terbuka di K ⇔ K \ e(X) kompak (Munkres, 2000, §38; Willard, 1970, §19.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇒): untuk x ∈ e(X), pilih lingkungan kompak C di X; C tertutup di K sehingga U ⊆ C ⊆ e(X). Arah (⇐): setiap titik di himpunan terbuka dalam ruang kompak Hausdorff adalah kompak lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan teorema ini untuk melihat mengapa remainder βℝ \ ℝ kompak di βℝ, sedangkan βℚ \ ℚ tidak tertutup di βℚ (ℚ bukan kompak lokal). Latihan: apakah remainder dari (0, 1) di [0, 1] kompak?</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat mendalam kekompakan lokal menjadi milik Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menerangkan secara langsung mengapa remainder βℕ \ ℕ adalah ruang kompak Hausdorff.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kompaktifikasi selalu memuat X sebagai himpunan terbuka (gagal untuk ℚ ↪ ℝ* atau ℚ ↪ βℚ).</p>
  </details>
  <details>
  <summary><h3>C. Tabel perbandingan kompaktifikasi klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan sistematis antara kompaktifikasi satu-titik X*, dua-titik, Wallman ω(X), dan Stone-Čech βX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun perbandingan sistematis antara kompaktifikasi satu-titik X*, dua-titik, Wallman ω(X), dan Stone-Čech βX.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria pembanding: syarat pada X, ukuran/topologi remainder, posisi di 𝒦(X), metrisabilitas, dan sifat perluasan fungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X* minimum (bila X kompak lokal Hausdorff), βX maksimum (bila X T_3½), dan ω(X) ~ βX bila X normal (Engelking, 1989, §3.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan keempat jenis kompaktifikasi pada tiga ruang uji konkret: ℝ, ℕ, dan ℚ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Isi sel perbandingan untuk X = ℝ: ℝ* = S^1 (remainder 1 titik, metrisabel), [-∞, +∞] (remainder 2 titik, metrisabel), βℝ (remainder tak metrisabel berukuran 2^{2^{ℵ_0}}). Latihan: ruang uji mana dari ketiga itu yang tidak punya X* Hausdorff?</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti kardinalitas βℕ dan βℝ dipisahkan ke Bab 16-17.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan peta panduan visual sebelum mendalami βX pada Bab 14-18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kompaktifikasi satu-titik untuk memperluas fungsi terbatas tak berujung seperti sin(x) (tidak mungkin!).</p>
  </details>
  <details>
  <summary><h3>D. Kompaktifikasi melalui subaljabar C_b(X)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ide bahwa setiap kompaktifikasi Hausdorff K dari X berkorespondensi dengan suatu subaljabar tertutup pemisah titik dari C_b(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan ide bahwa setiap kompaktifikasi Hausdorff K dari X berkorespondensi dengan suatu subaljabar tertutup pemisah titik dari C_b(X).</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan antara fungsi f ∈ C(K, ℝ) dan pembatasannya f|_X ∈ C_b(X), serta pemisahan titik oleh subaljabar 𝒜 ⊆ C_b(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta K ↦ {f|_X : f ∈ C(K, ℝ)} memberi bijeksi antara kelas kesetaraan 𝒦(X) dan subaljabar tertutup yang memisahkan titik dan himpunan tertutup di C_b(X) (Gillman &amp; Jerison, 1960, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa untuk X*, subaljabar yang sesuai adalah fungsi yang memiliki limit tunggal saat x → ∞ (fungsi konvergen di tak hingga, C_0(X) + ℝ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan subaljabar untuk [-∞, +∞]: semua f ∈ C_b(ℝ) yang memiliki limit hingga di +∞ dan di -∞. Latihan: subaljabar mana yang sesuai dengan βX? (seluruh C_b(X)!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori ruang Banach/aljabar C* Gelfand-Naimark secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri kompaktifikasi dengan analisis fungsional dan teori Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira subaljabar apa pun di C_b(X) cukup; harus mengandung konstanta dan memisahkan titik dari himpunan tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Mencegah kekeliruan umum dalam membaca kompaktifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi dan mengoreksi kesalahan interpretasi paling sering mengenai remainder, benam rapat, dan urutan poset 𝒦(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan mengoreksi kesalahan interpretasi paling sering mengenai remainder, benam rapat, dan urutan poset 𝒦(X).</p>
  <h4>Poin bahasan</h4>
  <p>Tiga jebakan utama: (1) mengabaikan kerapatan e(X), (2) menyamakan homeomorfisme K_1 ≅ K_2 dengan kesetaraan kompaktifikasi, (3) mengira semua remainder terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompaktifikasi minimal X* menyusutkan remainder ke 1 titik; βX memaksimumkan remainder hingga memutus semua rantai konvergensi yang tidak perlu (Willard, 1970, §19.1-19.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri contoh tandingan eksplisit untuk masing-masing dari ketiga jebakan tersebut dan perbaiki pernyataannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji klaim: 'Jika X metrisabel dan kompak lokal, semua kompaktifikasi Hausdorff X metrisabel' → salah (βℕ dan βℝ tak metrisabel!). Latihan: periksa klaim 'K_1 ≥ K_2 berarti |K_1| ≥ |K_2|'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke contoh patologis di luar ruang T_3½.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian sebelum memasuki bagian terberat: ruang Tychonoff dan Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap βX hanyalah penambahan beberapa titik batas seperti pada [0, 1] atau S^1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Ruang Tychonoff (T_3½) dan fungsi pemisah</h2></summary>
<p><strong>Catatan:</strong> Membangun teori ruang reguler lengkap (Tychonoff / T_3½) yang menjadi domain tepat bagi teorema benam ke kubus dan kompaktifikasi Stone-Čech.</p>
  <details>
  <summary><h3>A. Definisi ruang reguler lengkap dan ruang Tychonoff</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aksioma reguler lengkap dan membedakannya dari ruang reguler (T_3) maupun ruang normal (T_4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan aksioma reguler lengkap dan membedakannya dari ruang reguler (T_3) maupun ruang normal (T_4).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi fungsi kontinu f: X → [0, 1] dengan f(x) = 0 dan f(F) = {1} untuk setiap x ∉ F tertutup; penambahan syarat T_1 mendefinisikan T_3½.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X Tychonoff (T_3½) ⇔ X T_1 dan ∀F tertutup, ∀x ∉ F, ∃f ∈ C(X, [0, 1]) dengan f(x) = 0 dan f(F) = {1} (Munkres, 2000, §33; Willard, 1970, §14.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan segera bahwa T_3½ ⇒ T_3 (ambil U = f^{-1}([0, 1/2)) dan V = f^{-1}((1/2, 1])) dan T_4 ⇒ T_3½ melalui Lemma Urysohn.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa bahwa setiap ruang metrisabel adalah T_3½ dengan mengambil f(y) = d(y, x) / (d(y, x) + d(y, F)). Latihan: tunjukkan mengapa f tersebut terdefinisi baik untuk F tertutup dan x ∉ F.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh Lemma Urysohn dan Teorema Tietze ada pada Buku 15-16 (Kelompok 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan prasyarat langsung bagi benam evaluasi ke kubus [0, 1]^{C(X, [0,1])} pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ruang reguler (T_3) dengan ruang reguler lengkap (T_3½); terdapat ruang T_3 yang setiap fungsi kontinu realnya konstan!</p>
  </details>
  <details>
  <summary><h3>B. Pewarisan sifat Tychonoff pada subruang dan produk</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa sifat T_3½ bersifat turun ke sembarang subruang dan stabil di bawah produk Kartesius sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sifat T_3½ bersifat turun ke sembarang subruang dan stabil di bawah produk Kartesius sembarang.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatasan fungsi pemisah f|_A pada subruang A ⊆ X; komposisi dengan proyeksi f ∘ π_{α_0} pada ruang produk Π X_α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap X_α adalah ruang T_3½, maka Π_{α∈J} X_α adalah ruang T_3½ (Munkres, 2000, §33; Engelking, 1989, §2.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x ∉ F tertutup di Π X_α, pilih elemen basis ⋂_{i=1}^n π_{α_i}^{-1}(U_i) lepas dari F, buat fungsi pemisah f_i di tiap faktor, lalu bentuk f = max_i (f_i ∘ π_{α_i}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan sifat keturunan untuk langsung menyimpulkan setiap subruang dari kubus kompak Hausdorff [0, 1]^J adalah Tychonoff. Latihan: periksa apakah f = min_i atau max_i yang benar ketika f_i(x_i) = 0 dan f_i(X_{α_i} \ U_i) = {1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pewarisan sifat normal (yang gagal di produk).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan satu arah dari Teorema Karakterisasi Tychonoff (Bab 14.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara fungsi min dan max saat menggabungkan fungsi pemisah koordinat.</p>
  </details>
  <details>
  <summary><h3>C. Himpunan-nol (zero-sets) dan himpunan-ko-nol</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan zero-set Z(f) = f^{-1}(0) dan cozero-set sebagai basis alami bagi topologi ruang Tychonoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan zero-set Z(f) = f^{-1}(0) dan cozero-set sebagai basis alami bagi topologi ruang Tychonoff.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Z(f) = {x ∈ X : f(x) = 0} dan coz(f) = {x ∈ X : f(x) ≠ 0} untuk f ∈ C(X, ℝ); sifat penutupan terhadap irisan/gabungan berhingga dan terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X T_3½ ⇔ X T_1 dan koleksi seluruh cozero-set membentuk basis bagi topologi T_X (Gillman &amp; Jerison, 1960, §1.10-1.15).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan Z(f) ∪ Z(g) = Z(fg) dan Z(f) ∩ Z(g) = Z(f^2 + g^2), lalu verifikasi basis cozero-set dari definisi pemisahan titik-himpunan tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang metrik, tunjukkan bahwa setiap himpunan tertutup adalah zero-set melalui f(x) = d(x, F). Latihan: berikan contoh himpunan tertutup di ruang kompak Hausdorff non-metrisabel yang bukan zero-set.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh z-ultrafilter dibahas singkat sebagai pengayaan pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan bahasa yang elegan untuk menggambarkan sifat fungsi kontinu dan remainder Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap himpunan tertutup di ruang Tychonoff selalu berupa zero-set (hanya berlaku bila ruangnya perfectly normal).</p>
  </details>
  <details>
  <summary><h3>D. Keluarga fungsi pemisah titik dan pemisah titik-tertutup</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan Lemma Benam (Embedding Lemma) yang menjadi mesin langsung pembangunan benam topologis ke ruang produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan Lemma Benam (Embedding Lemma) yang menjadi mesin langsung pembangunan benam topologis ke ruang produk.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi keluarga ℱ ⊆ C(X, Y_α) memisahkan titik dan memisahkan titik dari himpunan tertutup; Teorema Benam Evaluasi e_ℱ: X → Π Y_α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ℱ memisahkan titik dan memisahkan titik dari himpunan tertutup, maka peta evaluasi e_ℱ(x) = (f(x))_{f∈ℱ} adalah benam topologis (Willard, 1970, §8.12; Munkres, 2000, §34).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa empat syarat benam: (1) terdefinisi baik dan kontinu (sifat universal produk), (2) injektif (memisahkan titik), (3) peta terbuka ke citranya e_ℱ(X) (memisahkan titik dari tertutup).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa pada ℝ dengan keluarga tunggal {x ↦ sin(x), x ↦ cos(x)} gagal injektif, sedangkan ditambah {x ↦ x} menjadi benam ke ℝ^3. Latihan: periksa syarat terbuka ke citra menggunakan himpunan V = π_{f_0}^{-1}(Y_{f_0} \ cl(f_0(X \ U))).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang sifat universal topologi produk (Bab 1.D).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai secara harfiah pada Bab 14 untuk membangun kompaktifikasi Stone-Čech βX.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan titik dari himpunan tertutup; hanya memisahkan titik saja hanya menjamin bijeksi kontinu, bukan homeomorfisme!</p>
  </details>
  <details>
  <summary><h3>E. Contoh ruang Tychonoff dan ruang T_3 yang bukan Tychonoff</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan spektrum contoh ruang T_3½ (kompak lokal Hausdorff, grup topologis, garis Sorgenfrey) serta menyebut eksistensi ruang T_3 non-Tychonoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menampilkan spektrum contoh ruang T_3½ (kompak lokal Hausdorff, grup topologis, garis Sorgenfrey) serta menyebut eksistensi ruang T_3 non-Tychonoff.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan mengapa setiap ruang kompak lokal Hausdorff adalah T_3½ (subruang dari X* yang kompak Hausdorff/normal); contoh papan Tychonoff sebagai ruang T_3½ non-normal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak lokal Hausdorff ⇒ X* kompak Hausdorff (sehingga normal &amp; T_3½) ⇒ X ⊆ X* adalah T_3½ (Munkres, 2000, §33; Steen &amp; Seebach, 1978, #82).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai implikasi untuk membuktikan papan Tychonoff bersifat T_3½ namun gagal memisahkan dua sisi tertutupnya secara normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa garis Sorgenfrey ℝ_l adalah T_3½ dengan fungsi indikator χ_{[a, b)} yang kontinu di ℝ_l! Latihan: periksa mengapa selang [a, b) bersifat clopen di garis Sorgenfrey.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh ruang T_3 tak-Tychonoff (seperti ruang Mysior) hanya dicatat sebagai referensi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan luasnya jangkauan ruang yang dapat dikompaktifikasi secara Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang Tychonoff harus normal (papan Tychonoff adalah contoh tandingan paling terkenal).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konstruksi kompaktifikasi Stone-Čech (βX)</h2></summary>
<p><strong>Catatan:</strong> Membangun kompaktifikasi Stone-Čech βX melalui benam evaluasi ke kubus Tychonoff [0, 1]^J dan membuktikan sifat universal perluasan petanya.</p>
  <details>
  <summary><h3>A. Benam evaluasi ke kubus Tychonoff [0, 1]^{C(X, [0,1])}</h3></summary>
  <p><strong>Catatan:</strong> Mengonstruksi βX secara eksplisit sebagai penutup citra benam evaluasi e(X) di dalam kubus kompak Hausdorff [0, 1]^J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi βX secara eksplisit sebagai penutup citra benam evaluasi e(X) di dalam kubus kompak Hausdorff [0, 1]^J.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan indeks J = C(X, [0, 1]), peta evaluasi e: X → [0, 1]^J dengan (e(x))_f = f(x), dan definisi βX := cl_{[0,1]^J}(e(X)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>βX = cl(e(X)) ⊆ [0, 1]^{C(X, [0,1])} adalah ruang kompak Hausdorff yang memuat e(X) sebagai subruang rapat (Munkres, 2000, §38; Willard, 1970, §19.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan Teorema Tychonoff ([0, 1]^J kompak Hausdorff), Lemma Benam (Bab 13.D), dan sifat subruang tertutup dari ruang kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi mengapa J = C(X, [0, 1]) tak kosong dan selalu merupakan himpunan (subhimpunan dari [0, 1]^X). Latihan: jika X = {p} satu titik, identifikasi βX.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian Teorema Tychonoff (Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan puncak penggabungan Teorema Tychonoff (Bagian I) dan Kompaktifikasi (Bagian II).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa e(X) harus diambil penutupnya di dalam [0, 1]^J; e(X) sendiri belum kompak.</p>
  </details>
  <details>
  <summary><h3>B. Teorema perluasan universal Stone-Čech</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap peta kontinu f: X → K menuju ruang kompak Hausdorff K meluas secara tunggal menjadi peta kontinu βf: βX → K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap peta kontinu f: X → K menuju ruang kompak Hausdorff K meluas secara tunggal menjadi peta kontinu βf: βX → K.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat universal: ∀K kompak Hausdorff, ∀f ∈ C(X, K), ∃! f̃ ∈ C(βX, K) sehingga f̃ ∘ e = f.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika K kompak Hausdorff, benam K ↪ [0, 1]^{C(K,[0,1])} lalu bangun proyeksi Φ: [0, 1]^{C(X,[0,1])} → [0, 1]^{C(K,[0,1])} lewat (Φ(y))_g = y_{g∘f} (Munkres, 2000, §38; Engelking, 1989, §3.6.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi Φ kontinu (sifat universal produk), Φ(e_X(x)) = e_K(f(x)), lalu Φ(βX) ⊆ cl(e_K(K)) = e_K(K) karena K kompak tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan ketunggalan perluasan f̃ menggunakan kerapatan e(X) di βX dan sifat Hausdorff pada K. Latihan: tunjukkan mengapa perluasan f̃ tidak selalu ada jika K tidak kompak (misal f: ℕ → ℝ tak terbatas).</p>
  <h4>Batas Cakupan</h4>
  <p>Perluasan untuk fungsi bernilai tak terbatas (ke ℝ*) hanya disinggung singkat di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sifat penciri tunggal βX yang dipakai di seluruh Bab 15-18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat K Hausdorff saat membuktikan ketunggalan perluasan f̃.</p>
  </details>
  <details>
  <summary><h3>C. Kasus khusus perluasan fungsi kontinu terbatas f: X → ℝ</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat universal pada K = [a, b] untuk membuktikan bahwa setiap fungsi f ∈ C_b(X) meluas tunggal ke βf ∈ C(βX, ℝ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan sifat universal pada K = [a, b] untuk membuktikan bahwa setiap fungsi f ∈ C_b(X) meluas tunggal ke βf ∈ C(βX, ℝ).</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan C_b(X) ≅ C(βX, ℝ) secara isometri aljabar Banach (sup-norma terpelihara karena e(X) rapat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>||βf||_∞ = ||f||_∞ dan β(f + g) = βf + βg, β(fg) = (βf)(βg) untuk semua f, g ∈ C_b(X) (Gillman &amp; Jerison, 1960, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih m = inf f dan M = sup f sehingga f(X) ⊆ [m, M] kompak Hausdorff, terapkan sifat universal, lalu periksa pelestarian norma supremum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan fungsi f(x) = sin(x) pada ℝ: karena f terbatas di [-1, 1], f meluas kontinu ke βℝ meskipun limit di +∞ tidak ada! Latihan: mengapa f(x) = x tidak punya perluasan kontinu βℝ → ℝ?</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Gelfand-Naimark dibahas pada Analisis Fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara intuitif mengapa βℝ harus 'memecah' ujung tak hingga menjadi sangat banyak titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sin(x) juga meluas kontinu ke kompaktifikasi satu-titik ℝ* = S^1.</p>
  </details>
  <details>
  <summary><h3>D. Ketunggalan βX dan posisinya sebagai elemen terbesar di 𝒦(X)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa βX tunggal hingga kesetaraan kompaktifikasi dan mendominasi setiap kompaktifikasi Hausdorff K dari X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa βX tunggal hingga kesetaraan kompaktifikasi dan mendominasi setiap kompaktifikasi Hausdorff K dari X.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti βX ≥ K untuk semua K ∈ 𝒦(X) dari sifat universal (ambil f = e_K: X → K), dan bukti ketunggalan K_1 ~ K_2 jika keduanya punya sifat universal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (K, i) kompaktifikasi Hausdorff X dengan sifat perluasan universal, maka terdapat homeomorfisme tunggal h: βX → K dengan h ∘ e = i (Willard, 1970, §19.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk dua perluasan h_1: βX → K dan h_2: K → βX; komposisi h_2 ∘ h_1 memperbaiki e(X) yang rapat sehingga wajib sama dengan id_{βX}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa pada X = (0, 1), berlaku β(0, 1) ≥ [0, 1] ≥ S^1. Latihan: apakah β(0, 1) setara dengan [0, 1]? (tidak; sin(1/x) terbatas tapi tak punya limit di 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke sifat kategori adjungsi penuh (Teori Kategori).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pasangan ekstrem di 𝒦(X): X* (terkecil) dan βX (terbesar).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua kompaktifikasi dengan sifat universal hanya homeomorfik saja tanpa menuntut h ∘ e = i.</p>
  </details>
  <details>
  <summary><h3>E. Contoh sederhana: βX saat X sendiri sudah kompak</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi sifat reflektivitas dasar: jika X kompak Hausdorff maka βX ~ X, serta β([0, 1]) = [0, 1] dan β(βX) ~ βX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat reflektivitas dasar: jika X kompak Hausdorff maka βX ~ X, serta β([0, 1]) = [0, 1] dan β(βX) ~ βX.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti identitas id_X: X → X menjadi kompaktifikasi yang memenuhi sifat universal bila X kompak Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak Hausdorff ⇒ βX ~ X; bagi sembarang X T_3½ berlaku β(βX) ~ βX (Munkres, 2000, §38).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga syarat kompaktifikasi pada (X, id_X) dan sifat perluasan trivial f̃ = f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa bagi ordinal terbuka [0, ω_1), berlaku β([0, ω_1)) = [0, ω_1] (setiap fungsi kontinu real pada [0, ω_1) akhirnya konstan!). Latihan: mengapa β(S^n) = S^n?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian bahwa setiap fungsi kontinu pada [0, ω_1) akhirnya konstan diringkas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan contoh ekstrem paling jernih bahwa βX tidak selalu menambah titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap βX selalu strictly lebih besar dari X untuk setiap ruang tak berhingga.</p>
  </details>
  <details>
  <summary><h3>F. Mengapa sifat universal tidak berlaku di luar ruang Tychonoff</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlunya asumsi T_3½ agar X terbenam ke βX, serta menyebut sekilas refleksi Čech untuk ruang umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perlunya asumsi T_3½ agar X terbenam ke βX, serta menyebut sekilas refleksi Čech untuk ruang umum.</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan injektivitas atau keterbukaan peta evaluasi e: X → [0, 1]^{C(X, [0,1])} bila X hanya T_2 (atau T_3) bukan T_3½.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X tidak T_3½, peta universal e: X → [0, 1]^J tetap ada tetapi bukan benam topologis (Engelking, 1989, §3.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa bila f_1, f_2 tak bisa memisahkan titik x ≠ y, maka e(x) = e(y) sehingga kedua titik runtuh menjadi satu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji ruang dua titik dengan topologi indiskrit X = {a, b}: C(X, [0, 1]) hanya berisi fungsi konstan, sehingga e(a) = e(b) dan cl(e(X)) hanya satu titik. Latihan: uji pula topologi kofinit pada ℕ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkonstruksi modifikasi Tychonoff secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus pembuktian kesetaraan Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konstruksi benam evaluasi otomatis menghasilkan benam bagi setiap ruang Hausdorff.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sifat struktural dan konstruksi alternatif Stone-Čech</h2></summary>
<p><strong>Catatan:</strong> Mengkaji sifat-sifat penting βX seperti C*-embedding, sifat fungtorial, konstruksi via z-ultrafilter, dan perilaku terhadap subruang.</p>
  <details>
  <summary><h3>A. Karakterisasi intrinsik βX via pemisahan closure (Gillman-Jerison)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan teorema penciri βX tanpa menyebut perluasan peta langsung: dua zero-set lepas di X memiliki penutup lepas di βX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan teorema penciri βX tanpa menyebut perluasan peta langsung: dua zero-set lepas di X memiliki penutup lepas di βX.</p>
  <h4>Poin bahasan</h4>
  <p>Pernyataan ekuivalensi: (1) sifat universal, (2) setiap f ∈ C_b(X) meluas ke βX, (3) dua himpunan yang dipisahkan secara fungsional di X punya penutup lepas di βX.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>K ~ βX ⇔ ∀Z_1, Z_2 zero-set lepas di X, cl_K(Z_1) ∩ cl_K(Z_2) = ∅ (Gillman &amp; Jerison, 1960, Teorema 6.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan (1) ⇒ (3) dengan memisahkan Z_1 dan Z_2 via f ∈ C(X, [0, 1]) bernilai 0 dan 1 lalu meluaskannya ke K; buktikan arah balik via pemisahan di himpunan kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℕ diskret, setiap dua himpunan bagian lepas A, B ⊆ ℕ adalah zero-set lepas, sehingga cl_{βℕ}(A) ∩ cl_{βℕ}(B) = ∅! Latihan: periksa apakah pernyataan ini juga benar untuk dua himpunan genap E dan ganjil O di ℕ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas z-filter non-maksimal secara luas.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada Bab 16 untuk membuktikan sifat keterpisahan total dan kardinalitas βℕ.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira untuk sembarang ruang X cukup dua himpunan tertutup lepas; syaratnya harus dipisahkan secara fungsional (zero-set) bila X tidak normal.</p>
  </details>
  <details>
  <summary><h3>B. Sifat fungtorial Stone-Čech</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa penugasan X ↦ βX dan f ↦ βf bersifat fungtorial (memelihara identitas dan komposisi peta kontinu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa penugasan X ↦ βX dan f ↦ βf bersifat fungtorial (memelihara identitas dan komposisi peta kontinu).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi perluasan βf: βX → βY dari peta kontinu f: X → Y via sifat universal pada komposisi e_Y ∘ f: X → βY.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>β(id_X) = id_{βX} dan β(g ∘ f) = βg ∘ βf untuk semua peta kontinu f: X → Y, g: Y → Z (Engelking, 1989, §3.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kesamaan kedua peta kontinu β(g ∘ f) dan βg ∘ βf pada subruang rapat e_X(X) lalu simpulkan kesamaan global menggunakan sifat Hausdorff βZ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa jika X ≅ Y homeomorfik, maka βX ≅ βY homeomorfik. Latihan: apakah jika βX ≅ βY maka X ≅ Y selalu benar? (tidak; coba X = [0, ω_1) dan Y = [0, ω_1]).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai istilah adjungsi kiri kecuali sebagai catatan konteks aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keteraturan konstruksi βX di seluruh keluarga ruang Tychonoff.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dari βX ≅ βY bahwa X harus homeomorfik dengan Y.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi βX menggunakan z-ultrafilter</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pembangunan alternatif βX sebagai ruang semua z-ultrafilter (ultrafilter himpunan nol) pada X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum pembangunan alternatif βX sebagai ruang semua z-ultrafilter (ultrafilter himpunan nol) pada X.</p>
  <h4>Poin bahasan</h4>
  <p>Kesepadanan dengan konstruksi Wallman Bab 11: ganti seluruh himpunan tertutup dengan zero-set sehingga tetap bekerja untuk semua ruang Tychonoff tanpa butuh normalitas!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik βX adalah z-ultrafilter pada X dengan basis tertutup Z* = {𝒜 : Z ∈ 𝒜} (Gillman &amp; Jerison, 1960, Bab 6; Willard, 1970, §19.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan bagaimana sifat pemisahan fungsional otomatis menggantikan normalitas saat memisahkan dua z-ultrafilter berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang diskret X, setiap himpunan bagian adalah zero-set sehingga z-ultrafilter tepat sama dengan ultrafilter biasa di 𝒫(X). Latihan: sebutkan perbedaan utama antara ω(X) dan βX versi z-ultrafilter.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti Zorn penuh dari Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke deskripsi eksplisit βℕ pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira z-ultrafilter harus selalu berupa filter tertutup maksimal; pada ruang tak normal keduanya dapat berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Penutup subruang di βX dan kasus subruang C*-embedded</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan penutup cl_{βX}(A) dari subruang A ⊆ X tepat setara dengan kompaktifikasi Stone-Čech βA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan penutup cl_{βX}(A) dari subruang A ⊆ X tepat setara dengan kompaktifikasi Stone-Čech βA.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi A C*-embedded di X (setiap f ∈ C_b(A) meluas kontinu ke X) dan teorema: cl_{βX}(A) ~ βA ⇔ A C*-embedded di X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika A tertutup di ruang normal X, maka oleh Teorema Tietze A adalah C*-embedded di X sehingga cl_{βX}(A) ~ βA (Gillman &amp; Jerison, 1960, §6.9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji inklusi A ↪ cl_{βX}(A) sebagai kompaktifikasi Hausdorff bagi A dan periksa sifat perluasan universalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, ℕ adalah subruang tertutup di ruang normal sehingga cl_{βℝ}(ℕ) ~ βℕ! Latihan: apakah cl_{βℝ}((0, 1)) ~ β(0, 1)? (tidak, karena (0, 1) tidak C*-embedded di ℝ: coba sin(1/x)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ulang Teorema Tietze (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cara tercepat membenamkan βℕ ke dalam βℝ pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap subruang A ⊆ X memenuhi cl_{βX}(A) ~ βA.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakstabilan β(X × Y) terhadap produk (Teorema Glicksberg)</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan bahwa kompaktifikasi Stone-Čech secara umum tidak komutatif dengan produk: β(X × Y) ≠ βX × βY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperingatkan bahwa kompaktifikasi Stone-Čech secara umum tidak komutatif dengan produk: β(X × Y) ≠ βX × βY.</p>
  <h4>Poin bahasan</h4>
  <p>Peta kontinu alami β(X × Y) → βX × βY dan contoh tandingan klasik ℕ × ℕ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>β(X × Y) ~ βX × βY (untuk X, Y tak berhingga) ⇔ X × Y pseudokompak (Teorema Glicksberg, 1959; Engelking, 1989, §3.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan kegagalan pada ℕ × ℕ dengan memisahkan himpunan clopen saling lepas A = {(m, n) ∈ ℕ × ℕ : m &lt; n} dan B = {(m, n) ∈ ℕ × ℕ : m &gt; n} oleh fungsi indikator biner f ∈ C_b(ℕ × ℕ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa di βℕ × βℕ, setiap lingkungan dasar Û × Û dari (p, p) (dengan p ∈ βℕ \ ℕ dan U ∈ p tak berhingga) memuat pasangan (m, n) ∈ A dan (n, m) ∈ B, sehingga (p, p) ∈ cl_{βℕ×βℕ}(A) ∩ cl_{βℕ×βℕ}(B), padahal di β(ℕ × ℕ) keduanya lepas! Latihan: cek bahwa untuk X = {1, 2} berhingga, β(X × Y) ~ X × βY.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap arah balik Teorema Glicksberg berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas fungtorialitas βX ketika berinteraksi dengan konstruksi produk Bab 1-4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan β(ℝ × ℝ) sama dengan βℝ × βℝ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi mendalam Stone-Čech bilangan asli βℕ</h2></summary>
<p><strong>Catatan:</strong> Membahas salah satu objek paling kaya dalam topologi umum: ruang βℕ sebagai ruang semua ultrafilter pada ℕ beserta sifat ekstremnya.</p>
  <details>
  <summary><h3>A. Deskripsi eksplisit βℕ sebagai ruang semua ultrafilter pada ℕ</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi titik βℕ dengan himpunan semua ultrafilter pada ℕ dan menentukan basis himpunan clopen untuk topologinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik βℕ dengan himpunan semua ultrafilter pada ℕ dan menentukan basis himpunan clopen untuk topologinya.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan βℕ = {p : p ultrafilter pada ℕ}, basis terbuka Â = {p ∈ βℕ : A ∈ p} untuk setiap A ⊆ ℕ, identifikasi n ∈ ℕ dengan ultrafilter utama p_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Â ∩ B̂ = cl_{βℕ}(A ∩ B), Â ∪ B̂ = cl_{βℕ}(A ∪ B), dan βℕ \ Â = cl_{βℕ}(ℕ \ A), dengan Â = cl_{βℕ}(A) (Gillman &amp; Jerison, 1960, Bab 6; Willard, 1970, §19.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan ketiga identitas aljabar Boolean pada Â, verifikasi Â sekaligus terbuka dan tertutup (clopen), lalu cek kerapatan ℕ di βℕ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk p ∈ βℕ \ ℕ, setiap lingkungan dasar Â memuat tak berhingga banyak bilangan asli. Latihan: periksa apakah {p_n} terbuka di βℕ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas dinamika topologi semigrup (βℕ, +) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi model konkret pertama untuk memahami 'besarnya' suatu kompaktifikasi Stone-Čech.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik di βℕ \ ℕ dapat dituliskan sebagai limit barisan bilangan asli di dalam βℕ.</p>
  </details>
  <details>
  <summary><h3>B. Sifat ekstrem: tidak ada barisan tak trivial yang konvergen di βℕ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema mencengangkan bahwa setiap barisan konvergen di βℕ akhirnya konstan, sehingga βℕ tidak memuat salinan ℕ*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema mencengangkan bahwa setiap barisan konvergen di βℕ akhirnya konstan, sehingga βℕ tidak memuat salinan ℕ*.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiadaan barisan titik berbeda (x_n) yang konvergen di βℕ; pemisahan dua subbarisan lepas oleh dua himpunan clopen lepas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada barisan satu-satu di βℕ yang konvergen; akibatnya βℕ \ ℕ tidak memiliki titik dengan basis lingkungan terhitung (Engelking, 1989, §3.6.14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk barisan titik berbeda (n_k) di ℕ, pecah menjadi indeks genap A = {n_{2k}} dan ganjil B = {n_{2k+1}}; karena Â ∩ B̂ = ∅, barisan tak bisa konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpulkan segera bahwa βℕ tidak pertama-terhitung, tidak metrisabel, dan tidak kompak berurutan! Latihan: mengapa βℕ tetap kompak walaupun tak ada barisan konvergen?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian versi barisan umum di βℕ \ ℕ diringkas memakai pemisahan titik terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan jurang ekstrem antara kekompakan Tychonoff dan kekompakan barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan karena βℕ kompak dan separabel maka βℕ pasti kompak berurutan (salah besar!).</p>
  </details>
  <details>
  <summary><h3>C. Kardinalitas βℕ: sebanyak 2^{2^{ℵ_0}} titik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas atas dan bawah kardinalitas βℕ sehingga diperoleh |βℕ| = |𝒫(𝒫(ℕ))| = 2^{c}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan batas atas dan bawah kardinalitas βℕ sehingga diperoleh |βℕ| = |𝒫(𝒫(ℕ))| = 2^{c}.</p>
  <h4>Poin bahasan</h4>
  <p>Batas atas dari banyaknya koleksi keluarga himpunan bagian ℕ (2^{2^{ℵ_0}}); batas bawah dari keluarga independen himpunan bagian ℕ (Teorema Fichtenholz-Kantorovich-Hausdorff).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|βℕ| = |βℕ \ ℕ| = 2^{2^{ℵ_0}} = 2^c (Engelking, 1989, §3.6.11; Willard, 1970, §19.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas atas: setiap ultrafilter adalah elemen 𝒫(𝒫(ℕ)). Untuk batas bawah: gunakan fungsi kontinu dari βℕ ke kubus Cantor {0, 1}^{ℝ} yang surjektif!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konstruksi peta surjektif βℕ → {0, 1}^{I} (di mana |I| = c = |ℝ|): karena ℕ terhitung dan {0, 1}^c separabel (Teorema Hewitt-Marczewski-Pondiczery), ada surjeksi f: ℕ → D_rapat lalu perluas ke βf: βℕ → {0, 1}^c. Latihan: hitung |{0, 1}^c|.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Teorema Hewitt-Marczewski-Pondiczery dirujuk ke literatur primer (Engelking §2.3.15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif betapa masifnya βℕ dibandingkan ℕ* (yang hanya berukuran ℵ_0).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kardinalitas βℕ hanya sebatas kontinuum c = 2^{ℵ_0}.</p>
  </details>
  <details>
  <summary><h3>D. Sifat keterputus-sambungan ekstrem (extremally disconnected)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa penutup setiap himpunan terbuka di βℕ kembali terbuka, sehingga βℕ sangat terputus total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa penutup setiap himpunan terbuka di βℕ kembali terbuka, sehingga βℕ sangat terputus total.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ruang extremally disconnected (cl(U) terbuka ∀U terbuka) dan pembuktian langsung pada βℕ melalui sifat C*-embedding.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di βℕ, untuk setiap U terbuka, U ∩ ℕ menghasilkan Â = cl_{βℕ}(U ∩ ℕ) = cl_{βℕ}(U) yang terbuka (Gillman &amp; Jerison, 1960, §6M; Steen &amp; Seebach, 1978, #111).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta ℕ rapat di βℕ sehingga cl(U) = cl(U ∩ ℕ), lalu pakai fakta cl(A) = Â selalu terbuka di βℕ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa di ruang extremally disconnected, tidak mungkin dua himpunan terbuka lepas memiliki titik batas bersama. Latihan: buktikan bahwa setiap himpunan terbuka dan tertutup pada βℕ menghasilkan dekomposisi diskret.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan dengan aljabar Boolean lengkap Stone (Teorema Representasi Stone) hanya disinggung sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan sifat topologis murni yang membedakan βℕ dari ruang Cantor {0, 1}^ℕ.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan βℕ dengan ruang Cantor karena keduanya kompak Hausdorff tak terhubung total (ruang Cantor metrisabel dan tidak extremally disconnected).</p>
  </details>
  <details>
  <summary><h3>E. Sifat remainder βℕ \ ℕ (ruang ℕ*)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau sifat topologis dasar dari remainder βℕ \ ℕ sebagai ruang kompak Hausdorff tanpa titik terasing yang sangat kaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau sifat topologis dasar dari remainder βℕ \ ℕ sebagai ruang kompak Hausdorff tanpa titik terasing yang sangat kaya.</p>
  <h4>Poin bahasan</h4>
  <p>Kekompakan remainder (dari Bab 12.B), ketiadaan titik terasing (karena setiap Â tak berhingga mengandung 2^{2^{ℵ_0}} ultrafilter bebas), dan kardinalitas 2^c.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>βℕ \ ℕ kompak Hausdorff, tak terhubung total, tanpa titik terasing, dan setiap himpunan G_δ tak kosong di dalamnya memiliki interior tak kosong (Gillman &amp; Jerison, 1960, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa untuk sembarang p ∈ βℕ \ ℕ dan lingkungan Â, himpunan A harus tak berhingga sehingga dapat dipecah menjadi dua tak berhingga lepas A_1, A_2 yang masing-masing mengandung ultrafilter bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa bahwa untuk himpunan berhingga F ⊆ ℕ, berlaku cl_{βℕ}(ℕ \ F) \ ℕ = βℕ \ ℕ. Latihan: apakah βℕ \ ℕ separabel? (tidak; tidak ada subhimpunan terhitung rapat).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat P-point dan masalah kemandirian di ZFC tidak diulas penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus βℕ dan membuka perbandingan dengan βℝ pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira remainder βℕ \ ℕ memiliki titik-titik terasing seperti ℕ*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kompaktifikasi Stone-Čech pada garis real βℝ dan ruang lain</h2></summary>
<p><strong>Catatan:</strong> Memperluas wawasan dari βℕ ke βℝ, β(0, 1), dan ruang ordinal [0, ω_1) untuk melihat keberagaman perilaku Stone-Čech.</p>
  <details>
  <summary><h3>A. Benam βℕ ke βℝ dan kardinalitas βℝ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa βℕ terbenam tertutup di dalam βℝ sehingga kardinalitas βℝ paling sedikit (dan tepat sama dengan) 2^{2^{ℵ_0}}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa βℕ terbenam tertutup di dalam βℝ sehingga kardinalitas βℝ paling sedikit (dan tepat sama dengan) 2^{2^{ℵ_0}}.</p>
  <h4>Poin bahasan</h4>
  <p>Fakta ℕ tertutup di ruang normal ℝ sehingga C*-embedded (Bab 15.D), batas bawah dari |βℕ| ≤ |βℝ|, dan batas atas dari separabilitas ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|βℝ| = 2^{2^{ℵ_0}} = 2^c (Gillman &amp; Jerison, 1960, §6.9; Engelking, 1989, §3.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan batas atas |βℝ| ≤ 2^{2^{ℵ_0}} dengan memetakan setiap titik x ∈ βℝ ke filter lingkungannya yang diiris dengan himpunan rasional ℚ yang rapat!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa mengapa peta x ↦ {U ∩ ℚ : U terbuka memuat x} injektif pada ruang Hausdorff βℝ (bila x ≠ y, ada U, V terbuka lepas sehingga U ∩ ℚ dan V ∩ ℚ lepas). Latihan: simpulkan batas atas |βX| ≤ 2^{2^{d(X)}} untuk setiap ruang Tychonoff X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi detail βℕ (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan teknik batas atas kardinalitas yang berlaku untuk semua ruang kompak Hausdorff separabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira |βℝ| jauh lebih besar dari |βℕ| hanya karena |ℝ| &gt; |ℕ|.</p>
  </details>
  <details>
  <summary><h3>B. Keterhubungan βℝ dan remainder βℝ \ ℝ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa βℝ terhubung, serta memisahkan βℝ \ ℝ menjadi dua komponen kompak lepas: ujung positif ℝ_+* dan ujung negatif ℝ_-*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa βℝ terhubung, serta memisahkan βℝ \ ℝ menjadi dua komponen kompak lepas: ujung positif ℝ_+* dan ujung negatif ℝ_-*.</p>
  <h4>Poin bahasan</h4>
  <p>Keterhubungan penutup himpunan terhubung (ℝ terhubung ⇒ βℝ terhubung), dekomposisi βℝ \ ℝ = cl_{βℝ}([0, ∞)) \ [0, ∞) ∪ cl_{βℝ}((-∞, 0]) \ (-∞, 0].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>βℝ \ ℝ terbagi menjadi dua ruang kompak Hausdorff lepas yang saling homeomorfik melalui peta refleksi β(x ↦ -x) (Gillman &amp; Jerison, 1960, §6.10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungsi f ∈ C_b(ℝ) dengan f(x) = 0 untuk x ≤ -1 dan f(x) = 1 untuk x ≥ 1; perluasannya βf memisahkan ujung -∞ dan +∞ di βℝ \ ℝ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa cl_{βℝ}((0, ∞)) dan cl_{βℝ}((-∞, 0)) hanya beririsan di titik 0 ∈ ℝ. Latihan: mengapa βℝ tetap terhubung sementara βℝ \ ℝ tidak terhubung?</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema lanjutan tentang ketakterkomposisian (indecomposability) komponen βℝ_+ \ ℝ_+ dirujuk ke literatur riset.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan struktur ujung βℝ dengan [-∞, +∞] dan ℝ*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira remainder βℝ \ ℝ berupa satu ruang terhubung tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku βℝ terhadap barisan divergen dan fungsi terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana βℝ menangani fungsi seperti sin(x) dan barisan divergen x_n = 2nπ + π/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana βℝ menangani fungsi seperti sin(x) dan barisan divergen x_n = 2nπ + π/2.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan titik limit pada βf(p) untuk fungsi periodik terbatas f(x) = sin(x) di sepanjang ultrafilter berbeda p ∈ βℕ \ ℕ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika A_1 = {2nπ + π/2} dan A_2 = {2nπ - π/2}, maka cl_{βℝ}(A_1) dan cl_{βℝ}(A_2) lepas di βℝ karena sin(x) bernilai +1 dan -1 (Gillman &amp; Jerison, 1960, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua himpunan tertutup lepas di ℝ yang membedakan nilai f, perluas f ke βℝ, dan simpulkan pemisahan penutupnya di remainder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa βℝ \ ℝ memuat tak terhingga banyak salinan dari βℕ \ ℕ (bahkan untuk setiap barisan diskret tertutup yang menuju +∞). Latihan: berikan contoh dua barisan divergen ke +∞ di ℝ yang penutupnya beririsan di βℝ (tidak mudah - cari yang jaraknya → 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori hampir-periodik Bohr.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara konkret mengapa βℝ memiliki ukuran masif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua barisan diskret yang sama-sama menuju +∞ selalu bertemu di titik yang sama di βℝ.</p>
  </details>
  <details>
  <summary><h3>D. Kasus mengejutkan: ruang ordinal [0, ω_1) dan β([0, ω_1)) = [0, ω_1]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa kompaktifikasi Stone-Čech dari ruang ordinal tak terhitung pertama [0, ω_1) hanyalah kompaktifikasi satu-titik [0, ω_1]!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa kompaktifikasi Stone-Čech dari ruang ordinal tak terhitung pertama [0, ω_1) hanyalah kompaktifikasi satu-titik [0, ω_1]!</p>
  <h4>Poin bahasan</h4>
  <p>Sifat ketiadaan barisan kofinal di [0, ω_1), bukti bahwa setiap fungsi kontinu f: [0, ω_1) → ℝ akhirnya konstan, dan kesimpulan β([0, ω_1)) = [0, ω_1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap fungsi kontinu f: [0, ω_1) → ℝ, terdapat ordinal terhitung α_0 sehingga f(α) = f(α_0) untuk semua α ≥ α_0; akibatnya β([0, ω_1)) ~ [0, ω_1] (Munkres, 2000, §38; Steen &amp; Seebach, 1978, #42).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa tidak mungkin ada α_n &lt; β_n menanjak dengan |f(α_n) - f(β_n)| ≥ 1/k (ambil supremum σ &lt; ω_1), lalu terapkan ketunggalan kompaktifikasi satu-titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpulkan bahwa untuk [0, ω_1), seluruh poset 𝒦([0, ω_1)) hanya memuat tepat satu kompaktifikasi Hausdorff (hingga kesetaraan)! Latihan: mengapa argumen ini gagal pada [0, ω_0) = ℕ?</p>
  <h4>Batas Cakupan</h4>
  <p>Teori aritmetika ordinal mendalam dirujuk ke Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras tajam antara ruang βℕ yang masif dan β([0, ω_1)) yang cuma menambah satu titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kompaktifikasi Stone-Čech selalu lebih besar daripada kompaktifikasi satu-titik.</p>
  </details>
  <details>
  <summary><h3>E. Contoh β(0, 1) dan pembanding dengan kompaktifikasi lain</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perilaku ujung terbuka pada selang (0, 1) di bawah β(0, 1), termasuk fungsi osilasi sin(1/x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa perilaku ujung terbuka pada selang (0, 1) di bawah β(0, 1), termasuk fungsi osilasi sin(1/x).</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi remainder β(0, 1) \ (0, 1) menjadi dua ujung lepas (ujung 0 dan ujung 1) yang masing-masing homeomorfik dengan ujung βℝ_+*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homeomorfisme (0, 1) ≅ ℝ memberi β(0, 1) ≅ βℝ; sehingga β(0, 1) \ (0, 1) ≅ βℝ \ ℝ (Willard, 1970, §19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungtorialitas β (Bab 15.B) pada homeomorfisme h(x) = tan(π(x - 1/2)) dari (0, 1) ke ℝ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan bagaimana fungsi f(x) = sin(1/x) meluas kontinu ke β(0, 1) tanpa pernah mendekati satu nilai tunggal saat x → 0^+. Latihan: mengapa peta ciut β(0, 1) → [0, 1] memetakan seluruh ujung 0 ke titik 0?</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat topologi aljabar kurva sinus topolog tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian studi kasus spesifik βX dengan ruang yang paling akrab bagi pembaca kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap β(0, 1) jauh lebih sederhana daripada βℝ hanya karena (0, 1) terbatas di ℝ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus menyeluruh: selang terbuka dan struktur poset 𝒦(X)</h2></summary>
<p><strong>Catatan:</strong> Mensintesis seluruh teori kompaktifikasi dengan mempelajari secara terpadu semua kompaktifikasi Hausdorff dari selang terbuka (0, 1) dan struktur umum 𝒦(X).</p>
  <details>
  <summary><h3>A. Peta lengkap kompaktifikasi selang terbuka (0, 1)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rantai perbandingan K_1 ≥ K_2 ≥ ... ≥ K_min untuk kompaktifikasi selang terbuka (0, 1) yang semakin 'meringkas' ujungnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rantai perbandingan K_1 ≥ K_2 ≥ ... ≥ K_min untuk kompaktifikasi selang terbuka (0, 1) yang semakin 'meringkas' ujungnya.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai: β(0, 1) ≥ kompaktifikasi kurva sinus topolog tertutup ≥ [0, 1] ≥ S^1 = (0, 1)*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua anggota rantai adalah ruang kompak Hausdorff yang memuat (0, 1) sebagai subruang rapat dengan remainder mengecil (Munkres, 2000, §38; Willard, 1970, §19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun peta kontinu surjektif berurutan yang mengekalkan (0, 1): β(0,1) → S_bar → [0,1] → S^1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan secara geometris bagaimana setiap peta meruntuhkan himpunan remainder: ujung 0 diruntuhkan ke segmen [-1, 1] di kurva sinus, lalu ke titik 0 di [0, 1], lalu 0 dan 1 direkatkan ke ∞ di S^1. Latihan: cek apakah S_bar ≥ [0, 1] selalu berlaku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian ketunggalan βX atau X*.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 7, 8, 10, 14, dan 17 dalam satu diagram kasus yang utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kompaktifikasi (0, 1) berbentuk linier dalam satu rantai (banyak yang tak sebanding!).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Remainder Kontinuum (kapan suatu ruang menjadi remainder)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan Teorema Magill/Parovičenko sekilas tentang ruang-ruang apa saja yang dapat muncul sebagai remainder kompaktifikasi dari ℝ atau (0, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan Teorema Magill/Parovičenko sekilas tentang ruang-ruang apa saja yang dapat muncul sebagai remainder kompaktifikasi dari ℝ atau (0, 1).</p>
  <h4>Poin bahasan</h4>
  <p>Fakta: setiap kontinum metrik (kompak terhubung metrisabel) dapat menjadi remainder dari kompaktifikasi (0, ∞) (dan gabungan dua kontinum untuk (0, 1)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap kontinum metrik K, terdapat kompaktifikasi Hausdorff dari [0, ∞) dengan remainder homeomorfik dengan K (Engelking, 1989, §3.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun sketsa geometris untuk [0, 1]: biarkan kurva dari [0, ∞) mendekati seluruh titik pada segmen [0, 1] secara rapat (seperti kurva sinus topolog).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bagaimana menggunakan garis spiral di bidang untuk membangun kompaktifikasi (0, ∞) dengan remainder lingkaran S^1! Latihan: berapa banyak titik remainder yang didapat jika spiral mendekati figura-8?</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Teorema Parovičenko untuk βℕ \ ℕ (memakai CH) hanya dicatat sebagai pengayaan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas intuisi bahwa remainder dapat jauh lebih rumit daripada sekadar 1 atau 2 titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira remainder dari ruang 1-dimensi (0, 1) harus selalu berdimensi 0.</p>
  </details>
  <details>
  <summary><h3>C. Struktur semilattice atas lengkap pada 𝒦(X)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap keluarga tak kosong {K_α} di 𝒦(X) memiliki batas atas terkecil (supremum) melalui benam diagonal ke produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap keluarga tak kosong {K_α} di 𝒦(X) memiliki batas atas terkecil (supremum) melalui benam diagonal ke produk.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi supremum ⋁ K_α sebagai penutup citra benam diagonal e: X → Π K_α, e(x) = (e_α(x))_{α}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Supremum ⋁ K_α = cl_{Π K_α}(e(X)) adalah kompaktifikasi Hausdorff yang mendominasi setiap K_α via proyeksi π_α (Willard, 1970, §19.5; Engelking, 1989, §3.5.9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa benam diagonal injektif, kontinu, dan terbuka ke citranya; terapkan Teorema Tychonoff pada Π K_α; lalu buktikan sifat batas atas terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan supremum untuk membangun kompaktifikasi dua-titik dari dua kompaktifikasi satu-ujung. Latihan: tunjukkan bahwa βX tepat sama dengan supremum seluruh anggota 𝒦(X)!</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat agar infimum dua kompaktifikasi ada di 𝒦(X) dibahas singkat pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kembali kekuatan Teorema Tychonoff dalam menyusun poset kompaktifikasi itu sendiri.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa gabungan langsung atau produk tak terhubung tidak otomatis menjadi supremum tanpa mengambil penutup citra diagonal.</p>
  </details>
  <details>
  <summary><h3>D. Kapan 𝒦(X) merupakan lattice lengkap?</h3></summary>
  <p><strong>Catatan:</strong> Merangkum Teorema Lubben/Magill bahwa poset 𝒦(X) selalu memiliki supremum tetapi memiliki infimum untuk setiap keluarga tak kosong tepat ketika X kompak lokal!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum Teorema Lubben/Magill bahwa poset 𝒦(X) selalu memiliki supremum tetapi memiliki infimum untuk setiap keluarga tak kosong tepat ketika X kompak lokal!</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria: 𝒦(X) memiliki elemen terkecil ⇔ X kompak lokal Hausdorff ⇔ 𝒦(X) adalah lattice lengkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X T_3½: X kompak lokal ⇔ 𝒦(X) merupakan lattice lengkap (Engelking, 1989, §3.5; Willard, 1970, §19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan peran X* sebagai infimum himpunan kosong/seluruh ruang dan bagaimana himpunan semua batas bawah dari suatu keluarga punya supremum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada ℚ (tak kompak lokal): tidak ada kompaktifikasi terkecil sehingga 𝒦(ℚ) bukan lattice lengkap. Latihan: uji pada ℝ (kompak lokal): ℝ* = S^1 menjamin 𝒦(ℝ) lattice lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang definisi abstrak teori lattice (Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan secara elegan hubungan timbal balik antara X* (bawah) dan βX (atas).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena βX selalu ada untuk ruang Tychonoff maka X* juga selalu ada.</p>
  </details>
  <details>
  <summary><h3>E. Latihan integratif: klasifikasi kompaktifikasi dari contoh ruang nyata</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca memilih kompaktifikasi yang tepat bagi masalah analisis, geometri, dan kombinatorika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kemampuan pembaca memilih kompaktifikasi yang tepat bagi masalah analisis, geometri, dan kombinatorika.</p>
  <h4>Poin bahasan</h4>
  <p>Studi kasus pemilihan antara X*, [-∞, +∞], dan βX untuk empat konteks berbeda (transformasi Möbius, batas kalkulus, perluasan fungsi periodik terbatas, pewarnaan graf).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan dipandu oleh syarat ruang X, perilaku peta yang ingin diperluas, dan sifat metrisabilitas yang diinginkan (Munkres, 2000, §38; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap konteks, nyatakan ruang asal X, cek apakah kompak lokal atau T_3½, lalu pilih kompaktifikasi optimal beserta alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh 1: perluasan fungsi rasional di ℂ → pilih S^2 = ℂ*. Contoh 2: perluasan f(x) = cos(x) di ℝ → wajib pilih βℝ. Latihan: tentukan kompaktifikasi terbaik untuk memodelkan garis bilangan nyata dengan limit ±∞ terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke aplikasi manifold diferensial Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan evaluasi sintesis sebelum bab aplikasi dan penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih βX secara membabi buta ketika X* sebenarnya sudah cukup dan jauh lebih mudah dihitung (metrisabel).</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Aplikasi Teorema Tychonoff di luar topologi dasar</h2></summary>
<p><strong>Catatan:</strong> Menampilkan empat penerapan klasik Teorema Tychonoff di bidang analisis fungsional, kombinatorika, logika, dan teori grup topologis.</p>
  <details>
  <summary><h3>A. Teorema Alaoglu (kekompakan bola satuan dual lemah-*)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sketsa ketat Teorema Banach-Alaoglu dari kekompakan produk tertutup cakram di ℂ/ℝ oleh Teorema Tychonoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan sketsa ketat Teorema Banach-Alaoglu dari kekompakan produk tertutup cakram di ℂ/ℝ oleh Teorema Tychonoff.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi lemah-* pada ruang dual X*, benam bola satuan tertutup B_{X*} ke produk cakram tertutup ∏_{x∈X} {λ ∈ ℂ : |λ| ≤ ||x||}, dan sifat ketertutupan citra.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_{X*} tertutup dalam produk kompak ∏_{x∈X} D_{||x||} karena kendala linearitas φ(ax + by) = aφ(x) + bφ(y) tertutup (Folland, 1999, Teorema 5.18).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tiga langkah: (1) tiap D_{||x||} kompak oleh Heine-Borel, (2) produknya kompak oleh Tychonoff, (3) citra B_{X*} adalah irisan himpunan tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa syarat ketertutupan φ(x+y) = φ(x) + φ(y) dapat ditulis sebagai pra-peta {0} oleh peta kontinu ψ(p) = p(x+y) - p(x) - p(y). Latihan: periksa apakah ||φ|| ≤ 1 terpelihara saat mengambil batas lemah-*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang dasar ruang Banach atau Hahn-Banach (Analisis Fungsional).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa Tychonoff adalah salah satu teorema yang paling sering dikutip di analisis modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira B_{X*} kompak dalam topologi norma (hanya benar bila dimensi X berhingga!).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Kekompakan logika proposisional</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa himpunan rumus proposisional satisfiable jika dan hanya jika setiap subhimpunan berhingganya satisfiable melalui kekompakan {0, 1}^V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa himpunan rumus proposisional satisfiable jika dan hanya jika setiap subhimpunan berhingganya satisfiable melalui kekompakan {0, 1}^V.</p>
  <h4>Poin bahasan</h4>
  <p>Interpretasi valuasi kebenaran sebagai titik {0, 1}^V dengan topologi produk diskret; setiap rumus φ menentukan himpunan tertutup C_φ = {v : v(φ) = 1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga {C_φ : φ ∈ Γ} ber-FIP di ruang kompak {0, 1}^V ⇔ ⋂_{φ∈Γ} C_φ ≠ ∅ (Willard, 1970, §17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan setiap C_φ bersifat clopen karena φ hanya memuat berhingga banyak variabel proposisional, lalu terapkan sifat FIP pada ruang kompak {0, 1}^V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada variabel P_1, P_2, ... dengan kendala P_n → P_{n+1} dan P_1. Latihan: tuliskan himpunan silinder untuk rumus (P_1 ∨ ¬P_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Kekompakan logika predikat orde pertama dirujuk ke Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kembali hubungan erat antara BPI, {0, 1}^J, dan fondasi logika.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa suatu rumus φ hanya bergantung pada berhingga variabel sehingga C_φ tertutup sekaligus terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Teorema De Bruijn-Erdős (pewarnaan graf tak berhingga)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa graf tak berhingga G = (V, E) dapat diwarnai-k jika dan hanya jika setiap subgraf berhingganya dapat diwarnai-k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa graf tak berhingga G = (V, E) dapat diwarnai-k jika dan hanya jika setiap subgraf berhingganya dapat diwarnai-k.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang konfigurasi warna {1, ..., k}^V dengan topologi produk diskret, himpunan tutup kendala sisi F_{uv} = {c : c(u) ≠ c(v)}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap subgraf berhingga terwarnai-k ⇒ {F_{uv} : {u,v} ∈ E} punya FIP di ruang kompak {1, ..., k}^V ⇒ ⋂ F_{uv} ≠ ∅ (Engelking, 1989, §3.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi F_{uv} tertutup karena hanya bergantung pada dua koordinat u dan v, cek FIP dari hipotesis subgraf berhingga, lalu terapkan kekompakan produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa syarat bahwa {1, ..., k} berhingga mutlak diperlukan (jika warna tak berhingga, {1, 2, ...} tak kompak). Latihan: tuliskan F_{uv} untuk k = 3 sebagai gabungan 6 himpunan basis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke bilangan kromatik graf lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan pemakaian sifat FIP Tychonoff di dalam kombinatorika tak berhingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cukup memeriksa subgraf yang memiliki simpul berderajat berhingga saja.</p>
  </details>
  <details>
  <summary><h3>D. Kekompakan ruang grup profinit dan bilangan p-adik ℤ_p</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bilangan bulat p-adik ℤ_p sebagai subruang tertutup dari produk kompak ∏_{n≥1} ℤ/p^nℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan bilangan bulat p-adik ℤ_p sebagai subruang tertutup dari produk kompak ∏_{n≥1} ℤ/p^nℤ.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi limit invers ℤ_p = {(x_n) ∈ ∏ ℤ/p^nℤ : x_{n+1} ≡ x_n (mod p^n)}, sifat tertutup, dan kekompakan via Tychonoff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ℤ_p tertutup di dalam ruang kompak Hausdorff ∏_{n≥1} ℤ/p^nℤ sehingga kompak Hausdorff (Engelking, 1989, §2.5 &amp; §3.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan kendala kompatibilitas proyeksi φ_n(x_{n+1}) = x_n mendefinisikan himpunan tertutup, lalu simpulkan ℤ_p kompak, tak terhubung total, dan metrisabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan -1 pada limit invers ℤ_5 sebagai barisan x_n = 5^n - 1 (mod 5^n), yaitu (4, 24, 124, 624, ...), yang berbeda dari notasi digit ekspansi 5-adik ...444_5 = ∑_{k≥0} 4·5^k. Latihan: verifikasi x_{n+1} ≡ x_n (mod 5^n) untuk semua n ≥ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori medan bilangan p-adik lengkap dibahas pada Teori Bilangan / Aljabar Lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Teorema Tychonoff ke teori bilangan modern dan grup topologis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ℤ_p tidak kompak karena memuat ℤ yang tak terbatas secara Euclidean.</p>
  </details>
  <details>
  <summary><h3>E. Latihan rangkuman empat aplikasi lintas bidang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan struktur pembuktian serupa di balik Alaoglu, Kekompakan Logika, De Bruijn-Erdős, dan ℤ_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan struktur pembuktian serupa di balik Alaoglu, Kekompakan Logika, De Bruijn-Erdős, dan ℤ_p.</p>
  <h4>Poin bahasan</h4>
  <p>Pola tunggal 3-langkah: (1) benamkan objek ke produk ruang kompak Π K_α, (2) nyatakan syarat sebagai irisan himpunan tertutup, (3) terapkan FIP / kekompakan Tychonoff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat aplikasi sama-sama memakai kekompakan produk ruang Hausdorff sehingga cukup didukung oleh BPI di ZF (Kelley, 1950; Willard, 1970, §17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi faktor K_α, himpunan indeks J, dan bentuk kendala tertutup F_γ pada keempat teorema sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun kerangka bukti yang sama untuk Teorema Perluasan Tychonoff pada urutan parsial (Szpilrajn: setiap poset bisa diperluas menjadi urutan total). Latihan: tentukan ruang faktor K_α untuk pasangan elemen (a, b) ∈ X × X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut pembuktian penuh Teorema Szpilrajn jika tidak diminta.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum keutuhan metode Tychonoff dalam pemecahan masalah matematika.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan objek tertutup dalam topologi produk dengan objek tertutup dalam topologi norma atau kotak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Rangkuman terpadu, peta implikasi, dan jembatan ke kekompakan lokal</h2></summary>
<p><strong>Catatan:</strong> Mensintesis seluruh isi 20 bab Buku 13 dalam peta konsep utuh sekaligus menyiapkan peralihan bersih ke Buku 14.</p>
  <details>
  <summary><h3>A. Peta hubungan Teorema Tychonoff, BPI, dan AC</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh hasil Bagian I (Bab 1-6) dalam satu ringkasan alur implikasi yang ringkas dan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh hasil Bagian I (Bab 1-6) dalam satu ringkasan alur implikasi yang ringkas dan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Benang merah: topologi produk → sifat universal → produk berhingga (Lemma Tabung) → Tychonoff umum (FIP/Alexander/Ultrafilter) ⇔ AC vs Tychonoff Hausdorff ⇔ BPI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan ekuivalensi: AC ⇔ Tychonoff umum ⇒ BPI ⇔ Tychonoff Hausdorff (Kelley, 1950; Willard, 1970, §17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar alur logika (secara tekstual) dari definisi subbasis produk menuju kedua teorema utama beserta tiga jalur buktinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terisi: [0, 1]^ℕ gagal kompak di topologi kotak (peta diagonal ke garis real atau penutup terbuka tak berpenyempurnaan berhingga); [0, 1]^{[0,1]} kompak di topologi produk tetapi gagal kompak berurutan (barisan koordinat biner); dan {0, 1}^J kompak di bawah BPI tanpa AC penuh. Latihan: tuliskan kembali jalur implikasi AC ⇔ Tychonoff umum ⇒ BPI ⇔ Tychonoff Hausdorff beserta rujukannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan materi baru tentang topologi uniform atau fungsi multivariabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup secara utuh bagian pertama Buku 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara kekompakan umum dan kekompakan berurutan pada produk tak terhitung.</p>
  </details>
  <details>
  <summary><h3>B. Peta perbandingan menyeluruh kompaktifikasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat keberadaan, posisi pada poset 𝒦(X), sifat perluasan, dan contoh baku bagi X*, [-∞, +∞], ω(X), dan βX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum syarat keberadaan, posisi pada poset 𝒦(X), sifat perluasan, dan contoh baku bagi X*, [-∞, +∞], ω(X), dan βX.</p>
  <h4>Poin bahasan</h4>
  <p>Sintesis Bagian II (Bab 7-18): syarat Hausdorff (kompak lokal untuk X*, normal untuk ω(X), Tychonoff untuk βX).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di poset 𝒦(X): X* ≤ K ≤ βX untuk setiap kompaktifikasi Hausdorff K dari ruang kompak lokal Hausdorff tak kompak X (Engelking, 1989, §3.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji empat syarat utama untuk setiap jenis kompaktifikasi pada daftar ruang baku: (0, 1), ℝ, ℝ^n, ℕ, ℚ, dan [0, ω_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris terisi untuk X = ℝ: Ada X*? Ya (ℝ* ≅ S^1); Ada βX*? Ya (βℝ); |βℝ| = 2^{2^{ℵ_0}}; Apakah βℝ = ℝ*? Tidak (karena ℝ mempunyai remainder satu-titik S^1 sedangkan βℝ jauh lebih besar dan tidak metrisabel). Latihan: lengkapi lima baris tersisa untuk (0, 1), ℝ^n (n ≥ 2), ℕ, ℚ, dan [0, ω_1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompaktifikasi yang tidak memuat salinan X sebagai subruang rapat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan cepat pembaca setelah menuntaskan buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan syarat kompak lokal (untuk X*) dengan syarat Tychonoff (untuk βX).</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa kesalahan klasik dalam Tychonoff dan kompaktifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan checklist verifikasi cepat untuk menghindarkan pembaca dari kesalahan pembuktian yang paling sering muncul di buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan checklist verifikasi cepat untuk menghindarkan pembaca dari kesalahan pembuktian yang paling sering muncul di buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Delapan kesalahan utama: topologi kotak vs produk, AC vs BPI, cl(π_α(D)) vs π_α(D), kerapatan e(X), keunikan h ∘ e_1 = e_2, sin(x) di ℝ*, β(X × Y) vs βX × βY, dan barisan di βℕ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh delapan butir dicek ulang terhadap teorema dan contoh tandingan resmi (Munkres, 2000; Steen &amp; Seebach, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap kesalahan, tuliskan klaim yang salah, contoh tandingan singkat, dan perbaikan kalimat yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji klaim: 'Jika X ruang kompak lokal dan K kompaktifikasi Hausdorff X, maka X tertutup di K' (salah, X terbuka di K, remainder-nya yang tertutup!). Latihan: buat perbaikan serupa untuk klaim tentang barisan konvergen di βℕ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambah topik di luar cakupan Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan alat evaluasi diri sebelum melanjutkan ke Buku 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghafal bunyi teorema tanpa memverifikasi contoh tandingan di balik setiap hipotesisnya.</p>
  </details>
  <details>
  <summary><h3>D. Soal sintesis dan latihan proyek kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan rangkaian soal menyeluruh lintas bab yang memadukan Tychonoff, ultrafilter, X*, dan βX dalam satu alur penyelesaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan rangkaian soal menyeluruh lintas bab yang memadukan Tychonoff, ultrafilter, X*, dan βX dalam satu alur penyelesaian.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga soal tingkat menengah-lanjut: (1) bukti kekompakan {0, 1}^J memakai subbasis Alexander, (2) pembuktian sifat universal βX dari sifat pemisahan zero-set, (3) karakterisasi peta proper lewat X* → Y*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh soal berakar pada teorema terverifikasi di Bab 2, 4, 9, dan 15 (Willard, 1970, §17-19; Munkres, 2000, §37-38).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan petunjuk bertahap untuk tiap soal agar pembaca dapat memverifikasi sendiri tiap langkah pembuktiannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal bonus: buktikan bahwa jika X ruang diskret tak berhingga dengan kardinalitas κ, maka |βX| = 2^{2^κ}. Latihan: cek kecocokan rumus ini untuk κ = ℵ_0 (menghasilkan 2^c).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan materi kekompakan lokal lanjut atau partisi kesatuan (Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan konsep sebelum transisi antar buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke solusi tanpa memeriksa di mana tepat hipotesis kompak atau Hausdorff bekerja.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan menuju Buku 14: Kekompakan-Lokal, Partisi Kesatuan, dan Pemetaan Proper</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh gagasan penutup Buku 13 dengan pembukaan Buku 14 tanpa melanggar batas cakupan antar buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan seluruh gagasan penutup Buku 13 dengan pembukaan Buku 14 tanpa melanggar batas cakupan antar buku.</p>
  <h4>Poin bahasan</h4>
  <p>Rekap peran kekompakan lokal yang muncul di Buku 13 (syarat Hausdorff X* dan keterbukaan X di βX), pengenalan singkat pertanyaan yang dijawab Buku 14 (partisi kesatuan dan pemetaan proper).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas tegas: kekompakan lokal sebagai sifat mandiri, partisi kesatuan, dan pemetaan proper menjadi milik Buku 14; separasi penuh &amp; metrisasi menjadi milik Buku 15-18 (Munkres, 2000, §29, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan tiga pertanyaan terbuka alami dari Buku 13 yang langsung diselesaikan pada bab-bab awal Buku 14.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pertanyaan 1: sifat pewarisan apa saja yang dimiliki kekompakan lokal? Pertanyaan 2: bagaimana menempelkan fungsi kontinu lokal menjadi global (partisi kesatuan)? Latihan: petakan posisi Buku 13 di antara Buku 12 dan Buku 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai mendefinisikan atau membuktikan teorema partisi kesatuan di dalam Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 20 bab Buku 13 secara rapi menuju Buku 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pembahasan partisi kesatuan atau parakompak sehingga melanggar batas cakupan antar buku.</p>
  </details>
</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Engelking, R. (1989). <em>General Topology</em> (Edisi revisi). Berlin: Heldermann Verlag.</li>
  <li>Folland, G. B. (1999). <em>Real Analysis: Modern Techniques and Their Applications</em> (Edisi ke-2). New York: John Wiley &amp; Sons.</li>
  <li>Gillman, L., &amp; Jerison, M. (1960). <em>Rings of Continuous Functions</em>. Princeton, NJ: D. Van Nostrand.</li>
  <li>Kelley, J. L. (1950). The Tychonoff product theorem implies the axiom of choice. <em>Fundamenta Mathematicae</em>, 37, 75-76.</li>
  <li>Kelley, J. L. (1955). <em>General Topology</em>. Princeton, NJ: D. Van Nostrand.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall.</li>
  <li>Steen, L. A., &amp; Seebach, J. A. (1978). <em>Counterexamples in Topology</em> (Edisi ke-2). New York: Springer-Verlag (cetak ulang Dover, 1995).</li>
  <li>Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley.</li>
</ul>
