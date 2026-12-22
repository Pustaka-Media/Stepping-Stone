<h1>Lemma Urysohn dan Teorema Tietze</h1>

<h2>Identitas dan Ruang Lingkup Buku</h2>
<p><strong>Identitas:</strong> Bidang <code>01. MATEMATIKA</code> &middot; Cabang <code>Topologi</code> &middot; Rumpun <code>04. Separasi, Keterbilangan, dan Metrisasi</code> &middot; Berkas <code>Blueprint Buku 16.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini memetakan pemisahan himpunan tertutup saling asing dengan fungsi kontinu melalui Lemma Urysohn, versi kuat pada himpunan tertutup G_δ, Teorema Perluasan Tietze (terbatas, interval terbuka, ℝ, ℝⁿ, dan kubus Hilbert), tafsiran eksplisit pada ruang metrik (rumus jarak dan McShane–Whitney), aplikasi pada pembenaman Urysohn, partisi kesatuan, konstruksi fungsi penanda halus, serta kajian kasus pemisahan dua kurva tertutup di ℝ². Hierarki T₀–T₄ dibahas di Buku 15, aksioma keterbilangan di Buku 17, dan Teorema Metrisasi Nagata–Smirnov di Buku 18.</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>Munkres, J. R. (2000). <em>Topology</em> (ed. ke-2). Prentice Hall. ISBN <code>0-13-181629-2</code> (978-0-13-181629-9).</li>
<li>Willard, S. (2004). <em>General Topology</em>. Dover Publications (reprint ed. asli Addison-Wesley, 1970). ISBN <code>0-486-43479-6</code> (978-0-486-43479-7).</li>
<li>Steen, L. A., &amp; Seebach, J. A., Jr. (1995). <em>Counterexamples in Topology</em>. Dover Publications (reprint ed. ke-2, 1978). ISBN <code>0-486-68735-X</code> (978-0-486-68735-3).</li>
<li>Engelking, R. (1989). <em>General Topology</em> (rev. and completed ed.). Heldermann Verlag. ISBN <code>3-88538-006-4</code> (978-3-88538-006-1).</li>
</ul>

<h2>Daftar Bab Buku 16</h2>
<ol>
<li>Bab 1: Gagasan memisahkan dengan fungsi kontinu (5 subbab)</li>
<li>Bab 2: Lemma Urysohn: pernyataan dan bukti lengkap (6 subbab)</li>
<li>Bab 3: Syarat dan ketajaman Lemma Urysohn (5 subbab)</li>
<li>Bab 4: Menerapkan Lemma Urysohn (5 subbab)</li>
<li>Bab 5: Teorema Perluasan Tietze: pernyataan dan bukti lengkap (5 subbab)</li>
<li>Bab 6: Syarat dan ketajaman Teorema Tietze (5 subbab)</li>
<li>Bab 7: Menerapkan Teorema Tietze (5 subbab)</li>
<li>Bab 8: Hubungan antara Lemma Urysohn dan Teorema Tietze (5 subbab)</li>
<li>Bab 9: Tafsiran Lemma Urysohn dan Teorema Tietze pada ruang metrik (5 subbab)</li>
<li>Bab 10: Peran Lemma Urysohn pada metrisasi dan pembenaman (5 subbab)</li>
<li>Bab 11: Tabel syarat, sifat, dan hasil utama (5 subbab)</li>
<li>Bab 12: Kesalahan umum dalam Lemma Urysohn dan Teorema Tietze (5 subbab)</li>
<li>Bab 13: Latihan terarah Lemma Urysohn (5 subbab)</li>
<li>Bab 14: Latihan terarah Teorema Perluasan Tietze (5 subbab)</li>
<li>Bab 15: Soal cerita: menyusun fungsi penanda halus (5 subbab)</li>
<li>Bab 16: Menaksir nilai dan kekakuan fungsi pemisah (5 subbab)</li>
<li>Bab 17: Lemma Urysohn dan partisi kesatuan (partition of unity) (5 subbab)</li>
<li>Bab 18: Kajian kasus: pemisahan dua kurva tertutup di bidang (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan memisahkan dengan fungsi kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun jembatan konseptual dari pemisahan himpunan dengan himpunan terbuka (Buku 15) menuju pemisahan dengan fungsi kontinu bernilai riil pada [0, 1]. Rujukan utama bab: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Keterbatasan pemisahan murni berbasis himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1A adalah Keterbatasan pemisahan murni berbasis himpunan terbuka dalam kerangka gagasan memisahkan dengan fungsi kontinu. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa aksioma separasi terbuka (T₂, T₃, T₄) belum langsung memberikan alat analitik tanpa konstruksi fungsi bernilai riil.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pemisahan topologis (U ∩ V = ∅) dengan pemisahan fungsional f(A) ⊆ {0} dan f(B) ⊆ {1}; pentingnya fungsi kontinu untuk analisis dan metrisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pemisah Urysohn f: X → [0, 1] adalah fungsi kontinu dengan f(x) = 0 untuk semua x ∈ A dan f(x) = 1 untuk semua x ∈ B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dua himpunan tertutup saling asing A, B ⊆ X. 2. Nyatakan target f ∈ C(X, [0, 1]) yang memetakan A ke 0 dan B ke 1. 3. Bandingkan kekuatan sifat ini dengan U ∩ V = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ dengan topologi biasa, f(x) = min(1, max(0, x)) memisahkan (−∞, 0] dan [1, ∞). Latihan: berikan fungsi kontinu g: ℝ → [0, 1] yang memisahkan {0} dan {x ∈ ℝ : |x| ≥ 2}.</p>
  <h4>Batas Cakupan</h4><p>Hanya memotivasi kebutuhan fungsi pemisah; konstruksi induktif penuh dikerjakan di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hierarki separasi Buku 15 menuju alat analitik inti Buku 16. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang T₄ memiliki fungsi pemisah yang langsung diberikan secara eksplisit tanpa konstruksi bertahap.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi ruang normal, T₄, dan keluarga C(X, [0, 1])</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1B adalah Konvensi ruang normal, T₄, dan keluarga C(X, [0, 1]) dalam kerangka gagasan memisahkan dengan fungsi kontinu. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan hipotesis normalitas dan himpunan fungsi kontinu terbatas dengan konsisten sepanjang buku.</p>
  <h4>Poin bahasan</h4><p>Konvensi Munkres: T₄ = normal ∧ T₁; ruang normal murni cukup untuk Lemma Urysohn dan Teorema Tietze; definisi aljabar fungsi C(X, ℝ) dan subhimpunan C(X, [0, 1]).</p>
  <h4>Definisi &amp; notasi</h4><p>C(X, Y) = {f: X → Y | f kontinu}; untuk A, B tertutup saling asing, f memisahkan A dan B jika f(A) ⊆ {0} dan f(B) ⊆ {1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi apakah A dan B sama-sama tertutup di X dan A ∩ B = ∅. 2. Catat apakah teorema membutuhkan T₁ (diperlukan hanya jika ingin singleton {x} otomatis tertutup).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruang indiskrit dua titik, tidak ada pasangan himpunan tertutup tak kosong yang saling asing, sehingga Lemma Urysohn berlaku secara hampa. Latihan: periksa apakah pernyataan pemisahan titik tunggal {x} dan tertutup B memerlukan T₁.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang Tychonoff T₃½ secara penuh; disinggung singkat di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memastikan konsistensi terminologi dengan Buku 15 dan Munkres §31–§35. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyangka Lemma Urysohn gagal tanpa syarat T₁ padahal normalitas murni sudah cukup untuk dua himpunan tertutup saling asing.</p>
  </details>
  <details>
  <summary><h3>C. Karakterisasi normalitas lewat penyusutan persekitaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1C adalah Karakterisasi normalitas lewat penyusutan persekitaran dalam kerangka gagasan memisahkan dengan fungsi kontinu. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bentuk ekuivalen normalitas: jika A tertutup dan U terbuka memuat A, maka ada V terbuka dengan A ⊆ V ⊆ cl(V) ⊆ U.</p>
  <h4>Poin bahasan</h4><p>Terjemahan A ∩ B = ∅ ke A ⊆ U dengan B = X \ U; konstruksi V dari pemisahan A dan X \ U; peran berulang sifat penyusutan dalam tangga diadik.</p>
  <h4>Definisi &amp; notasi</h4><p>X normal ⇔ (∀ A tertutup, ∀ U terbuka, A ⊆ U ⇒ ∃ V terbuka sehingga A ⊆ V ⊆ cl(V) ⊆ U).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan A tertutup dan A ⊆ U terbuka. 2. Tetapkan B = X \ U yang tertutup dan saling asing dengan A. 3. Ambil V, W terbuka saling asing dengan A ⊆ V, B ⊆ W. 4. Tunjukkan cl(V) ⊆ X \ W ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ, untuk A = [0, 1] dan U = (−1, 2), pilih V = (−1/2, 3/2) sehingga cl(V) = [−1/2, 3/2] ⊆ U. Latihan: buktikan arah sebaliknya dari karakterisasi penyusutan menuju definisi normal.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan karakterisasi satu langkah; iterasi tak hingga dikerjakan di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin utama konstruksi himpunan terbuka U_p pada Lemma Urysohn. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menulis V ⊆ U saja tanpa memastikan penutup cl(V) tetap termuat di dalam U.</p>
  </details>
  <details>
  <summary><h3>D. Bilangan rasional diadik dan pengurutan rapat di [0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1D adalah Bilangan rasional diadik dan pengurutan rapat di [0, 1] dalam kerangka gagasan memisahkan dengan fungsi kontinu. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun indeks diadik P = ℚ ∩ [0, 1] (atau pecahan diadik k/2ⁿ) dan memanfaatkan kepadatannya untuk mendefinisikan fungsi kontinu.</p>
  <h4>Poin bahasan</h4><p>Daftar terbilang P = {p₁, p₂, …}; sifat kerapatan P di ℝ; konstruksi keluarga {U_p}_{p ∈ P} monoton terhadap urutan ≤.</p>
  <h4>Definisi &amp; notasi</h4><p>D = {k / 2ⁿ : n ∈ ℕ₀, 0 ≤ k ≤ 2ⁿ}; setiap pasangan r kurang dari s di [0, 1] memuat elemen p ∈ D dengan r ≤ p ≤ s (dan ketat jika diinginkan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Enumerasi bilangan rasional P di [0, 1]. 2. Definisikan U₁ = X \ B dan U₀ lewat penyusutan A ⊆ U₀ ⊆ cl(U₀) ⊆ U₁. 3. Pada langkah n, selipkan U_{p_n} di antara tetangga terdekat p_i kurang dari p_n kurang dari p_j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: antara 0 dan 1 disisipkan 1/2; lalu antara 0 dan 1/2 disisipkan 1/4, dan antara 1/2 dan 1 disisipkan 3/4. Latihan: buktikan himpunan pecahan diadik D rapat di [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema kepadatan umum di ruang metrik; fokus pada [0, 1].</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai dalam konstruksi induktif Lemma Urysohn di Bab 2. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira indeks p harus berasal dari seluruh ℝ, bukan himpunan terbilang yang rapat.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi infimum dan kekontinuan dari keluarga terbuka bersarang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1E adalah Fungsi infimum dan kekontinuan dari keluarga terbuka bersarang dalam kerangka gagasan memisahkan dengan fungsi kontinu. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kekontinuan fungsi f(x) = inf{p ∈ P : x ∈ U_p} berdasarkan syarat cl(U_p) ⊆ U_q untuk p kurang dari q.</p>
  <h4>Poin bahasan</h4><p>Definisi f(x) dengan konvensi f(x) = 1 jika x ∉ U_p untuk semua p ∈ P; karakterisasi pra-citra {x : f(x) kurang dari b} dan {x : f(x) lebih dari a}; penggunaan basis interval terbuka [0, b) dan (a, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p, q ∈ P dengan p kurang dari q, syarat cl(U_p) ⊆ U_q menjamin f⁻¹([0, b)) = ⋃_{p kurang dari b} U_p terbuka dan f⁻¹((a, 1]) = ⋃_{p lebih dari a} (X \ cl(U_p)) terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang b ∈ (0, 1] dan tunjukkan f(x) kurang dari b ⇔ ∃ p ∈ P dengan p kurang dari b dan x ∈ U_p. 2. Ambil sembarang a ∈ [0, 1) dan tunjukkan f(x) lebih dari a ⇔ ∃ p ∈ P dengan p lebih dari a dan x ∉ cl(U_p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika x ∈ cl(U_p) maka x ∈ U_q untuk semua q lebih dari p sehingga f(x) ≤ p. Latihan: buktikan bahwa f⁻¹([0, b)) selalu terbuka bahkan tanpa syarat penutup, tetapi f⁻¹((a, 1]) gagal terbuka tanpa cl(U_p) ⊆ U_q.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan kriteria kekontinuan umum dari keluarga bersarang; verifikasi batas nilai f(A) dan f(B) di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti analitik dari pembuktian Lemma Urysohn dan variasi konstruksi fungsi semi-kontinu. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai penutup cl(U_p) saat memeriksa keterbukaan himpunan {x : f(x) lebih dari a}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Lemma Urysohn: pernyataan dan bukti lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pernyataan formal Lemma Urysohn, konstruksi induktif tangga rasional/diadik, serta verifikasi kekontinuan dan nilai batas. Rujukan utama bab: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Pernyataan formal Lemma Urysohn dan kasus ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2A adalah Pernyataan formal Lemma Urysohn dan kasus ekstrem dalam kerangka lemma urysohn: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan Lemma Urysohn secara presisi termasuk kasus ketika A atau B kosong.</p>
  <h4>Poin bahasan</h4><p>Hipotesis ruang normal X; A, B ⊆ X tertutup dan A ∩ B = ∅; eksistensi f: X → [a, b] kontinu untuk sembarang a ≤ b.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X normal dan A, B tertutup saling asing, maka ∃ f ∈ C(X, [0, 1]) dengan f(A) ⊆ {0} dan f(B) ⊆ {1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tangani kasus trivial A = ∅ (pilih f ≡ 1) dan B = ∅ (pilih f ≡ 0). 2. Untuk kasus tak kosong, jalankan konstruksi induk pada [0, 1]. 3. Skalakan dengan g(x) = a + (b − a)f(x) untuk selang [a, b].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ dengan A = {−1, 1} dan B = {0}, Lemma Urysohn menjamin f: ℝ → [2, 5] kontinu dengan f(±1) = 2 dan f(0) = 5. Latihan: tuliskan fungsi eksplisit untuk contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klaim f⁻¹({0}) = A atau f⁻¹({1}) = B (itu membutuhkan ruang normal sempurna T₆, dibahas di Bab 3).</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema fondasi bagi seluruh Bab 3–10. Sumber utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira Lemma Urysohn otomatis menjamin f(x) berada di (0, 1) untuk semua x ∉ A ∪ B.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi induktif keluarga {U_p} dengan enumerasi rasional</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2B adalah Konstruksi induktif keluarga {U_p} dengan enumerasi rasional dalam kerangka lemma urysohn: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun keluarga himpunan terbuka {U_p}_{p ∈ ℚ ∩ [0, 1]} secara induktif tanpa celah logika.</p>
  <h4>Poin bahasan</h4><p>Penetapan U₁ = X \ B dan U₀ lewat normalitas; urutan P = {p₁, p₂, …} dengan p₁ = 1, p₂ = 0; pemilihan elemen tetangga terdekat r dan s pada P_n.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada langkah ke-n, r = max{p ∈ P_{n−1} : p kurang dari p_n} dan s = min{p ∈ P_{n−1} : p lebih dari p_n}; karena cl(U_r) ⊆ U_s, normalitas memberi U_{p_n} terbuka dengan cl(U_r) ⊆ U_{p_n} ⊆ cl(U_{p_n}) ⊆ U_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan P_{n−1} memuat 0 dan 1 sehingga r dan s selalu ada dan terhingga. 2. Gunakan karakterisasi penyusutan Bab 1C pada pasangan (cl(U_r), U_s). 3. Verifikasi sifat monoton cl(U_p) ⊆ U_q tetap berlaku di P_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan p₁=1, p₂=0, p₃=1/2, p₄=1/3; pada n=4 diperoleh r=0, s=1/2 sehingga cl(U₀) ⊆ U_{1/3} ⊆ cl(U_{1/3}) ⊆ U_{1/2}. Latihan: tunjukkan perluasan indeks ke seluruh ℚ dengan U_p = ∅ untuk p kurang dari 0 dan U_p = X untuk p lebih dari 1.</p>
  <h4>Batas Cakupan</h4><p>Memakai enumerasi rasional umum ala Munkres; konstruksi alternatif pecahan diadik dibahas di subbab E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 1C dan 1D. Sumber utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sifat bahwa himpunan P_{n−1} berhingga sehingga elemen maksimum r dan minimum s pasti tercapai.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi nilai batas f(A) = {0} dan f(B) = {1}</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2C adalah Verifikasi nilai batas f(A) = {0} dan f(B) = {1} dalam kerangka lemma urysohn: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa fungsi infimum f yang dibangun benar-benar bernilai 0 pada A dan 1 pada B.</p>
  <h4>Poin bahasan</h4><p>Ketercakupan A ⊆ U₀ ⊆ U_p untuk semua p ≥ 0; keterpisahan B ∩ U_p = ∅ untuk semua p ≤ 1; batas bawah dan atas f(x) ∈ [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>x ∈ A ⇒ x ∈ U₀ ⇒ 0 ∈ {p ∈ ℚ : x ∈ U_p} dan x ∉ U_p (p kurang dari 0) ⇒ f(x) = 0; x ∈ B ⇒ x ∉ U_p (p ≤ 1) ⇒ f(x) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk x ∈ A, periksa semua p ≥ 0 memuat x dan tidak ada p kurang dari 0 yang memuat x. 2. Untuk x ∈ B, periksa semua p ≤ 1 tidak memuat x dan semua p lebih dari 1 memuat x. 3. Simpulkan f(x) ∈ [0, 1] untuk setiap x ∈ X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika x ∈ U_{1/2} \ U_{1/4}, maka 1/4 ≤ f(x) ≤ 1/2. Latihan: jelaskan mengapa mendefinisikan U_p = ∅ untuk p kurang dari 0 dan U_p = X untuk p lebih dari 1 menyederhanakan definisi f(x) = inf{p ∈ ℚ : x ∈ U_p}.</p>
  <h4>Batas Cakupan</h4><p>Tidak memeriksa kekontinuan di subbab ini; dikerjakan tersendiri di subbab D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi setengah pembuktian Teorema 33.1 Munkres. Sumber utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menunjukkan bahwa f(x) ≥ 0 untuk semua x ∈ X ketika mengambil infimum di atas seluruh ℚ.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi kekontinuan f melalui subbasis interval</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2D adalah Verifikasi kekontinuan f melalui subbasis interval dalam kerangka lemma urysohn: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa f: X → [0, 1] kontinu dengan memeriksa pra-citra setiap elemen subbasis [0, b) dan (a, 1].</p>
  <h4>Poin bahasan</h4><p>Subbasis topologi urutan pada [0, 1]: {[0, b), (a, 1]}; dua lemma kunci: f(x) ≤ q bila x ∈ cl(U_q) dan f(x) ≥ p bila x ∉ U_p; keterbukaan pra-citra.</p>
  <h4>Definisi &amp; notasi</h4><p>f⁻¹([0, b)) = ⋃_{p ∈ ℚ, p kurang dari b} U_p dan f⁻¹((a, 1]) = ⋃_{p ∈ ℚ, p lebih dari a} (X \ cl(U_p)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan implikasi x ∈ cl(U_p) ⇒ f(x) ≤ p memakai kerapatan ℚ. 2. Buktikan x ∉ U_p ⇒ f(x) ≥ p. 3. Tunjukkan kedua pra-citra subbasis adalah gabungan himpunan terbuka sehingga terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika x ∈ X dengan f(x) lebih dari a, pilih q, p ∈ ℚ sehingga a kurang dari p kurang dari q kurang dari f(x); maka x ∉ U_q sehingga x ∉ cl(U_p). Latihan: tuliskan bukti serupa untuk f(x) kurang dari b.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan metrik pada X; murni topologi urutan pada [0, 1].</p>
  <h4>Keterkaitan</h4><p>Menuntaskan bukti penuh Lemma Urysohn yang bersumber dari Munkres §33. Sumber utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan f⁻¹((a, 1]) = ⋃_{p lebih dari a} (X \ U_p) yang gagal karena X \ U_p tertutup, bukan terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Konstruksi alternatif dengan bilangan pecahan diadik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2E adalah Konstruksi alternatif dengan bilangan pecahan diadik dalam kerangka lemma urysohn: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tangga terbuka {V_{k/2ⁿ}} menggunakan induksi pada n tanpa perlu enumerasi tak hingga awal.</p>
  <h4>Poin bahasan</h4><p>Induksi tingkat demi tingkat n = 0, 1, 2, …; penyisipan serentak untuk indeks ganjil (2k+1)/2ⁿ; hubungan dengan Aksioma Pilihan Terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tingkat n, V_{(2k+1)/2ⁿ} dipilih sehingga cl(V_{k/2^{n−1}}) ⊆ V_{(2k+1)/2ⁿ} ⊆ cl(V_{(2k+1)/2ⁿ}) ⊆ V_{(k+1)/2^{n−1}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan V₁ = X \ B dan V₀ dengan A ⊆ V₀ ⊆ cl(V₀) ⊆ V₁. 2. Pada tahap n, terapkan normalitas pada setiap pasangan indeks berurutan dari tahap n−1. 3. Definisikan f(x) = inf{d ∈ D : x ∈ V_d}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tahap n=2, dibangun V_{1/4} dan V_{3/4} secara paralel. Latihan: bandingkan jumlah pemanggilan normalitas pada tahap n antara konstruksi diadik dan enumerasi rasional.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim kedua konstruksi menghasilkan fungsi f yang sama, melainkan sama-sama memenuhi kesimpulan lemma.</p>
  <h4>Keterkaitan</h4><p>Memberi landasan bagi konstruksi deret geometris pada bukti Teorema Tietze (Bab 5). Sumber utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira definisi fungsi f memerlukan keunikan pilihan himpunan terbuka pada setiap langkah.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan struktur pembuktian dan ketergantungan pada Aksioma Pilihan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2F adalah Ringkasan struktur pembuktian dan ketergantungan pada Aksioma Pilihan dalam kerangka lemma urysohn: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan ketergantungan konstruksi Urysohn pada Aksioma Pilihan Terhitung (CC) dan memastikan tidak ada penalaran melingkar dalam lima langkah bukti.</p>
  <h4>Poin bahasan</h4><p>Alur ketergantungan: normalitas → penyusutan bertahap → eksistensi keluarga {U_p} (memerlukan CC) → definisi infimum → verifikasi batas dan kekontinuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aksioma Pilihan Terhitung (CC) digunakan tepat saat memilih satu himpunan terbuka U_{p_n} dari kumpulan tak kosong pada setiap langkah n ∈ ℕ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar kelima tahap pembuktian Urysohn. 2. Tandai tahap mana yang memakai definisi normalitas, mana yang memakai kerapatan ℚ, dan mana yang memakai CC. 3. Pastikan tidak ada pernyataan yang mengandaikan keberadaan f sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruang metrik (Bab 9B), rumus d(x, A)/(d(x, A)+d(x, B)) konstruktif penuh tanpa CC. Latihan: jelaskan mengapa dalam ruang normal umum kita biasanya memilih enumerasi rasional atau diadik agar pilihan tetap terhitung.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengaudit struktur logika pembuktian; tidak membahas teori himpunan ZF tanpa CC secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup pembuktian Bab 2 sebelum menguji ketajaman syarat di Bab 3. Sumber utama: Munkres (2000), §33, Teorema 33.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.6, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira langkah memilih satu U_{p_n} secara induktif tidak menggunakan varian Aksioma Pilihan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Syarat dan ketajaman Lemma Urysohn</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji setiap hipotesis Lemma Urysohn: mengapa normalitas adalah syarat perlu dan cukup, apa yang terjadi tanpa ketertutupan atau tanpa saling asing, serta peran ruang normal sempurna. Rujukan utama bab: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <details>
  <summary><h3>A. Kebalikan Lemma Urysohn: fungsi pemisah menjamin normalitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3A adalah Kebalikan Lemma Urysohn: fungsi pemisah menjamin normalitas dalam kerangka syarat dan ketajaman lemma urysohn. Rujukan utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa keberadaan fungsi kontinu pemisah bagi setiap dua himpunan tertutup saling asing berimplikasi X normal.</p>
  <h4>Poin bahasan</h4><p>Pembuktian ekuivalensi dua arah; pemilihan U = f⁻¹([0, 1/2)) dan V = f⁻¹((1/2, 1]); sifat saling asing dari selang terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>(∀ A, B tertutup saling asing, ∃ f ∈ C(X, [0, 1]) dengan f(A) ⊆ {0}, f(B) ⊆ {1}) ⇔ X normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang A, B tertutup saling asing di X. 2. Gunakan fungsi pemisah f. 3. Tetapkan U = f⁻¹([0, 1/2)) dan V = f⁻¹((1/2, 1]). 4. Verifikasi U, V terbuka, A ⊆ U, B ⊆ V, dan U ∩ V = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan selang [0, 1/2) dan (1/2, 1], bahkan cl(U) ∩ cl(V) bisa beririsan di f⁻¹({1/2}), tetapi untuk 1/3 dan 2/3 diperoleh cl(U) ∩ cl(V) = ∅. Latihan: buktikan bahwa f⁻¹([0, 1/3)) dan f⁻¹((2/3, 1]) mempunyai penutup saling asing.</p>
  <h4>Batas Cakupan</h4><p>Ekuivalensi berlaku untuk ruang normal murni; untuk T₄ tambahkan syarat T₁.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa Lemma Urysohn adalah karakterisasi penuh normalitas. Sumber utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira U = f⁻¹([0, 1/2]) dan V = f⁻¹([1/2, 1]) valid sebagai himpunan terbuka saling asing.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan tanpa normalitas: contoh ruang T₃ non-normal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3B adalah Kegagalan tanpa normalitas: contoh ruang T₃ non-normal dalam kerangka syarat dan ketajaman lemma urysohn. Rujukan utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan contoh ruang regular (T₃) yang tidak normal sehingga Lemma Urysohn tidak berlaku untuk seluruh pasangan tertutup saling asing.</p>
  <h4>Poin bahasan</h4><p>Bidang Sorgenfrey ℝ_l × ℝ_l; himpunan tertutup A = {(x, −x) : x ∈ ℚ} dan B = {(x, −x) : x ∈ ℝ \ ℚ}; ketiadaan fungsi kontinu pemisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bidang Sorgenfrey, A dan B tertutup saling asing pada anti-diagonal, tetapi tidak terdapat f ∈ C(ℝ_l², [0, 1]) yang memisahkannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rujuk ketidaknormalan ℝ_l² dari Buku 15 (argumen kategori Baire atau kardinalitas). 2. Terapkan kebalikan Lemma Urysohn (subbab A) untuk menyimpulkan eksistensi pasangan tertutup tanpa fungsi pemisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: papan Tychonoff terhapus juga ruang T₃½ yang tidak normal. Latihan: tunjukkan mengapa argumen kardinalitas fungsional pada ℝ_l² membuktikan gagalnya normalitas.</p>
  <h4>Batas Cakupan</h4><p>Hanya memanfaatkan contoh tandingan standar dari Steen &amp; Seebach tanpa mengulang bukti panjang Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 15 dengan batas ketat Lemma Urysohn. Sumber utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat T₃ atau bahkan T₃½ (memisahkan titik dan himpunan tertutup dengan fungsi) sudah cukup memisahkan dua himpunan tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa A dan B wajib sama-sama tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3C adalah Mengapa A dan B wajib sama-sama tertutup dalam kerangka syarat dan ketajaman lemma urysohn. Rujukan utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menunjukkan contoh tandingan bila salah satu dari A atau B tidak tertutup.</p>
  <h4>Poin bahasan</h4><p>Kontinuitas f memaksa f⁻¹({0}) dan f⁻¹({1}) tertutup; konsekuensi cl(A) ∩ cl(B) = ∅ wajib sebagai syarat perlu.</p>
  <h4>Definisi &amp; notasi</h4><p>∃ f ∈ C(X, [0, 1]) dengan f(A) ⊆ {0}, f(B) ⊆ {1} ⇒ cl(A) ∩ cl(B) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil fungsi pemisah f. 2. Karena {0} dan {1} tertutup, f(A) ⊆ {0} ⇒ cl(A) ⊆ f⁻¹({0}). 3. Begitu pula cl(B) ⊆ f⁻¹({1}). 4. Karena {0} ∩ {1} = ∅, diperoleh cl(A) ∩ cl(B) = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ, A = (0, 1) dan B = (1, 2) saling asing tetapi cl(A) ∩ cl(B) = {1}, sehingga tidak mungkin dipisahkan oleh fungsi kontinu. Latihan: buktikan bahwa jika cl(A) ∩ cl(B) = ∅ di ruang normal, maka fungsi pemisah tetap ada.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan terukur Borel; khusus fungsi kontinu.</p>
  <h4>Keterkaitan</h4><p>Meluruskan salah tafsir umum antara A ∩ B = ∅ dan cl(A) ∩ cl(B) = ∅. Sumber utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menulis syarat Lemma Urysohn hanya sebagai 'dua himpunan saling asing' tanpa kata 'tertutup'.</p>
  </details>
  <details>
  <summary><h3>D. Lemma Urysohn kuat dan himpunan G_δ tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3D adalah Lemma Urysohn kuat dan himpunan G_δ tertutup dalam kerangka syarat dan ketajaman lemma urysohn. Rujukan utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan pemisahan lemah (f(A) ⊆ {0}) dari pemisahan tepat (f⁻¹({0}) = A) serta kaitannya dengan himpunan G_δ.</p>
  <h4>Poin bahasan</h4><p>Definisi himpunan G_δ (irisan terbilang himpunan terbuka); teorema: di ruang normal, A = f⁻¹({0}) untuk suatu f ∈ C(X, [0, 1]) ⇔ A tertutup sekaligus G_δ; konsep ruang normal sempurna (T₆).</p>
  <h4>Definisi &amp; notasi</h4><p>A tertutup dan A = ⋂_{n=1}^∞ U_n (U_n terbuka) ⇒ gunakan Lemma Urysohn untuk membangun f_n dengan f_n(A) ⊆ {0}, f_n(X \ U_n) ⊆ {1}, lalu f = ∑_{n=1}^∞ 2⁻ⁿ f_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan seri f = ∑ 2⁻ⁿ f_n konvergen seragam (uji-M Weierstrass) sehingga kontinu. 2. Verifikasi f(x) = 0 ⇔ ∀n, f_n(x) = 0 ⇒ x ∈ ⋂ U_n = A. 3. Arah sebaliknya: f⁻¹({0}) = ⋂ f⁻¹([0, 1/n)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di setiap ruang metrik, setiap himpunan tertutup adalah G_δ karena A = ⋂ B(A, 1/n). Latihan: berikan contoh himpunan tertutup {ω₁} di ruang ordinal [0, ω₁] yang bukan G_δ sehingga tidak bisa menjadi f⁻¹({0}).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas klasifikasi penuh ruang T₆; fokus pada karakterisasi nol-himpunan.</p>
  <h4>Keterkaitan</h4><p>Menjadi versi tajam dari Lemma Urysohn (Willard §15, Munkres §33 latihan). Sumber utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Lemma Urysohn standar selalu menjamin f(x) ≠ 0 untuk semua x di luar A.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan syarat perlu, syarat cukup, dan variasi kodomain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3E adalah Ringkasan syarat perlu, syarat cukup, dan variasi kodomain dalam kerangka syarat dan ketajaman lemma urysohn. Rujukan utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan semua implikasi logis antara kondisi topologis dan kekuatan fungsi pemisah.</p>
  <h4>Poin bahasan</h4><p>Perbandingan T₄ vs T₃½ vs T₆; kodomain [a, b], ℝ, atau ruang vektor bernorma untuk fungsi pemisah sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Normal ⇔ pemisahan lemah; T₆ (normal sempurna) ⇔ pemisahan tepat untuk setiap pasangan tertutup saling asing.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan jenis separasi yang dibutuhkan oleh bukti lanjutan. 2. Jika cukup f(A)={0}, f(B)={1}, pakai ruang normal. 3. Jika butuh f⁻¹({0})=A dan f⁻¹({1})=B, cek sifat G_δ tertutup atau metrisabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membangun fungsi penanda dengan pemisahan tepat antara A dan B, ambil f = g / (g + h) dengan g⁻¹({0})=A dan h⁻¹({0})=B. Latihan: buktikan f kontinu dan bernilai 0 tepat di A serta 1 tepat di B.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk fungsi skalar; perluasan ke ruang vektor dibahas di Bab 5–7.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis ketajaman Bab 3 sebelum masuk ke aplikasi Bab 4. Sumber utama: Munkres (2000), §33, Latihan, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan f = g / (g + h) bisa gagal terdefinisi bila lupa mensyaratkan A ∩ B = ∅.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menerapkan Lemma Urysohn</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara memakai Lemma Urysohn sebagai perkakas pembuktian: membangun fungsi penanda kontinu, memisahkan himpunan kompak dari tertutup di ruang Hausdorff lokal kompak, serta menyusun basis pemisah. Rujukan utama bab: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Fungsi penanda kontinu dan aproksimasi himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4A adalah Fungsi penanda kontinu dan aproksimasi himpunan terbuka dalam kerangka menerapkan lemma urysohn. Rujukan utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonstruksi fungsi penanda (bump function) bernilai 1 pada tertutup A dan bernilai 0 di luar persekitaran terbuka U.</p>
  <h4>Poin bahasan</h4><p>Identifikasi B = X \ U sebagai himpunan tertutup; dukungan tertutup supp(f) = cl({x : f(x) ≠ 0}); hubungan dengan analisis riil dan teori ukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>A tertutup, U terbuka, A ⊆ U di ruang normal ⇒ ∃ f ∈ C(X, [0, 1]) dengan f(A) ⊆ {1} dan f(X \ U) ⊆ {0}; jika disusutkan A ⊆ V ⊆ cl(V) ⊆ U, maka supp(f) ⊆ U.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih V terbuka sehingga A ⊆ V ⊆ cl(V) ⊆ U. 2. Terapkan Lemma Urysohn pada A dan X \ V. 3. Periksa {x : f(x) ≠ 0} ⊆ V sehingga supp(f) ⊆ cl(V) ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ, untuk A = [−1, 1] dan U = (−2, 2), pilih V = (−3/2, 3/2) sehingga supp(f) ⊆ [−3/2, 3/2] ⊆ U. Latihan: susun fungsi penanda di ℝ² dengan f = 1 pada cakram tertutup satuan dan supp(f) ⊆ B(0, 2).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi kontinu C⁰; fungsi mulus C^∞ memerlukan kalkulus diferensial di manifold (di luar buku ini).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada partisi kesatuan (Bab 17) dan kajian kasus (Bab 18). Sumber utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira f(X \ U) = {0} otomatis menjamin supp(f) ⊆ U tanpa langkah penyusutan V.</p>
  </details>
  <details>
  <summary><h3>B. Lemma Urysohn pada ruang Hausdorff kompak lokal (LCH)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4B adalah Lemma Urysohn pada ruang Hausdorff kompak lokal (LCH) dalam kerangka menerapkan lemma urysohn. Rujukan utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan Lemma Urysohn di ruang Hausdorff kompak lokal tanpa mengasumsikan X normal secara global.</p>
  <h4>Poin bahasan</h4><p>Kompaktifikasi satu titik X* = X ∪ {∞} yang kompak Hausdorff sehingga normal; penerapan lemma pada K dan X* \ U.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X kompak Hausdorff lokal, K ⊆ U dengan K kompak dan U terbuka, maka ∃ f ∈ C_c(X, [0, 1]) dengan f(K) ⊆ {1} dan supp(f) kompak termuat di U.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk kompaktifikasi satu titik X* (yang kompak Hausdorff, jadi T₄). 2. K kompak di X sehingga tertutup di X*. 3. Pilih V terbuka berpenutup kompak di X dengan K ⊆ V ⊆ cl(V) ⊆ U. 4. Terapkan Lemma Urysohn pada X* lalu batasi ke X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang ℝⁿ adalah LCH; setiap himpunan kompak K dalam terbuka U memiliki fungsi penanda berpenutup kompak. Latihan: jelaskan mengapa X* \ V tertutup di X* meskipun X sendiri belum tentu kompak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan ulang teorema kompaktifikasi satu titik secara rinci (rujuk Munkres §29).</p>
  <h4>Keterkaitan</h4><p>Sangat penting dalam analisis fungsional dan teorema representasi Riesz. Sumber utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang LCH bersifat normal sehingga Lemma Urysohn dapat langsung diterapkan pada dua tertutup tak kompak.</p>
  </details>
  <details>
  <summary><h3>C. Keluarga terbilang fungsi pemisah dan pemisahan titik dari himpunan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4C adalah Keluarga terbilang fungsi pemisah dan pemisahan titik dari himpunan tertutup dalam kerangka menerapkan lemma urysohn. Rujukan utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun keluarga fungsi kontinu yang memisahkan titik x dari setiap himpunan tertutup B yang tidak memuat x.</p>
  <h4>Poin bahasan</h4><p>Konsep keluarga fungsi memisahkan titik dan memisahkan titik dari himpunan tertutup; hubungan dengan ruang T₃½ (sepenuhnya regular).</p>
  <h4>Definisi &amp; notasi</h4><p>F ⊆ C(X, [0, 1]) memisahkan titik dari himpunan tertutup jika ∀ x ∉ B tertutup, ∃ f ∈ F dengan f(x) = 0 dan f(B) ⊆ {1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Di ruang T₄, setiap singleton {x} tertutup sehingga Lemma Urysohn langsung menghasilkan f_B. 2. Di ruang berbasis terbilang, cukup memisahkan titik dari komplemen elemen basis sehingga F dapat dipilih terbilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruang T₄ dengan basis terbilang B, pasangan (U, V) ∈ B × B dengan cl(U) ⊆ V hanya berjumlah terbilang dan menentukan keluarga {f_{U,V}}. Latihan: buktikan bahwa setiap himpunan terbuka W merupakan gabungan U dengan f_{U,V} = 1 di titik x ∈ W.</p>
  <h4>Batas Cakupan</h4><p>Persiapan langsung menuju konstruksi pembenaman ke ruang kubus Hilbert [0, 1]^ω (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju Teorema Metrisasi Urysohn dan teorema pembenaman. Sumber utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi syarat cl(U) ⊆ V sebelum memanggil Lemma Urysohn pada pasangan basis.</p>
  </details>
  <details>
  <summary><h3>D. Bukti normalitas menjamin T₃½ (sepenuhnya regular)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4D adalah Bukti normalitas menjamin T₃½ (sepenuhnya regular) dalam kerangka menerapkan lemma urysohn. Rujukan utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan implikasi T₄ ⇒ T₃½ sebagai akibat langsung Lemma Urysohn.</p>
  <h4>Poin bahasan</h4><p>Definisi ruang sepenuhnya regular (Tychonoff): T₁ + pemisahan titik dan tertutup dengan fungsi kontinu; perbandingan dengan T₃.</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₄ ⇒ ∀ x ∈ X, ∀ B tertutup dengan x ∉ B, {x} dan B tertutup saling asing ⇒ ∃ f ∈ C(X, [0, 1]) dengan f(x) = 0, f(B) ⊆ {1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan sifat T₁ untuk memastikan {x} tertutup. 2. Terapkan Lemma Urysohn pada A = {x} dan B. 3. Simpulkan X memenuhi syarat sepenuhnya regular dan T₁, yaitu T₃½.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: semua ruang metrik adalah T₄ sehingga otomatis T₃½. Latihan: tunjukkan bahwa ruang sepenuhnya regular selalu regular (T₃) dengan mengambil U = f⁻¹([0, 1/2)) dan V = f⁻¹((1/2, 1]).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahwa T₃½ tidak berimplikasi T₄; disinggung kembali di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menempatkan T₃½ secara tepat di antara T₃ dan T₄ dalam hierarki separasi. Sumber utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan T₄ ⇒ T₃½ berlaku untuk ruang normal murni tanpa syarat T₁.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi pada eksistensi peta kontinu tak konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4E adalah Aplikasi pada eksistensi peta kontinu tak konstan dalam kerangka menerapkan lemma urysohn. Rujukan utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan Lemma Urysohn untuk membuktikan bahwa ruang T₄ tak trivial selalu memiliki banyak fungsi kontinu tak konstan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan dua titik berbeda x ≠ y; ketidakhadiran sifat rigiditas ekstrem seperti pada ruang terkoneksi tanpa fungsi tak konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₄ dengan |X| ≥ 2 ⇒ ∃ f ∈ C(X, [0, 1]) surjektif atau sekurang-kurangnya tak konstan (jika X terhubung, f otomatis surjektif ke [0, 1]).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih dua titik berbeda x, y ∈ X. 2. Karena T₁, {x} dan {y} tertutup saling asing. 3. Terapkan Lemma Urysohn untuk memperoleh f(x) = 0 dan f(y) = 1. 4. Jika X terhubung, gunakan Teorema Nilai Antara untuk menyimpulkan f(X) = [0, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap ruang T₄ terhubung dengan minimal dua titik memiliki kardinalitas minimal sebesar |ℝ| = 𝔠. Latihan: buktikan bahwa ruang T₄ terhubung tak terhitung (jika lebih dari 1 titik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang terhubung yang hanya memiliki fungsi kontinu konstan (contoh ruang T₂ terhubung dengan C(X, ℝ) konstan).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsekuensi kardinalitas menarik dari Lemma Urysohn. Sumber utama: Munkres (2000), §33–§34, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §18, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira kesimpulan f(X) = [0, 1] berlaku tanpa syarat keterhubungan ruang X.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teorema Perluasan Tietze: pernyataan dan bukti lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan Teorema Perluasan Tietze langsung dari Lemma Urysohn menggunakan deret geometris konvergen seragam untuk kasus fungsi terbatas maupun tak terbatas. Rujukan utama bab: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Pernyataan formal Tietze: kasus terbatas [a, b] dan tak terbatas ℝ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5A adalah Pernyataan formal Tietze: kasus terbatas [a, b] dan tak terbatas ℝ dalam kerangka teorema perluasan tietze: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan kedua bentuk Teorema Perluasan Tietze beserta sifat penjagaan batas norma supremum.</p>
  <h4>Poin bahasan</h4><p>Himpunan tertutup A ⊆ X di ruang normal; fungsi kontinu f: A → [a, b] atau f: A → ℝ; perluasan g: X → [a, b] atau g: X → ℝ dengan g|_A = f.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X normal dan A tertutup, maka ∀ f ∈ C(A, [−r, r]), ∃ g ∈ C(X, [−r, r]) sehingga g|_A = f (dan analog untuk ℝ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi X normal dan A tertutup di X. 2. Reduksi [a, b] ke [−1, 1] melalui transformasi afin. 3. Konstruksikan g sebagai jumlah deret seragam fungsi Urysohn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika f: [0, 1] → [−2, 2] didefinisikan oleh f(0)=−2, f(1)=2, maka g(x) dapat diperluas ke seluruh ℝ dengan tetap di dalam [−2, 2]. Latihan: periksa mengapa syarat |g(x)| ≤ r tidak otomatis berlaku bila hanya dituntut g|_A = f.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perluasan ke selang setengah terbuka seperti [0, 1) secara langsung (dibahas di Bab 6).</p>
  <h4>Keterkaitan</h4><p>Merupakan puncak analitik dari sifat normalitas setelah Lemma Urysohn. Sumber utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa mensyaratkan bahwa domain asal A wajib tertutup di X.</p>
  </details>
  <details>
  <summary><h3>B. Langkah konstruksi tunggal (reduksi sisa 2/3)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5B adalah Langkah konstruksi tunggal (reduksi sisa 2/3) dalam kerangka teorema perluasan tietze: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan lemma aproksimasi satu langkah yang mengecilkan sisa f − g₁ menjadi paling besar 2/3 kali batas semula.</p>
  <h4>Poin bahasan</h4><p>Pembagian A menjadi B = {x ∈ A : f(x) ≤ −r/3} dan C = {x ∈ A : f(x) ≥ r/3}; penerapan Lemma Urysohn dengan kodomain [−r/3, r/3].</p>
  <h4>Definisi &amp; notasi</h4><p>B, C tertutup saling asing di X ⇒ ∃ g₁ ∈ C(X, [−r/3, r/3]) dengan g₁(B) = {−r/3}, g₁(C) = {r/3}, dan |f(x) − g₁(x)| ≤ (2/3)r untuk semua x ∈ A.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan B dan C tertutup di A, lalu tertutup di X karena A tertutup. 2. Terapkan Lemma Urysohn untuk memperoleh g₁ bernilai −r/3 di B dan r/3 di C. 3. Periksa tiga kasus: x ∈ B, x ∈ C, dan −r/3 kurang dari f(x) kurang dari r/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk r = 1, jika f(x) = 0,2 maka |g₁(x)| ≤ 1/3 sehingga |f(x) − g₁(x)| ≤ 0,533 ≤ 2/3. Latihan: verifikasi ketaksamaan untuk kasus f(x) = −0,8.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan satu tahap reduksi; iterasi penuh dikerjakan di subbab C.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok bangunan utama pembuktian Tietze di Munkres §35. Sumber utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Memakai B = {x ∈ A : f(x) kurang dari −r/3} yang tidak tertutup sehingga Lemma Urysohn gagal diterapkan.</p>
  </details>
  <details>
  <summary><h3>C. Iterasi geometris dan uji konvergensi seragam Weierstrass</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5C adalah Iterasi geometris dan uji konvergensi seragam Weierstrass dalam kerangka teorema perluasan tietze: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun barisan fungsi {g_n} dan membuktikan deret g = ∑ g_n konvergen seragam ke perluasan kontinu yang berada di [−1, 1].</p>
  <h4>Poin bahasan</h4><p>Sisa f_n = f − ∑_{k=1}^n g_k dengan |f_n(x)| ≤ (2/3)^n di A; batas |g_n(x)| ≤ (1/3)(2/3)^{n−1} di X; kekontinuan limit seragam dan batas |g(x)| ≤ ∑ (1/3)(2/3)^{n−1} = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>∑_{n=1}^∞ (1/3)(2/3)^{n−1} = (1/3) / (1 − 2/3) = 1; menurut uji-M Weierstrass, deret ∑ g_n konvergen seragam pada X.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konstruksikan g_{n+1} dari sisa f_n memakai subbab B dengan r_n = (2/3)^n. 2. Buktikan konvergensi seragam di X. 3. Simpulkan g kontinu di X. 4. Untuk x ∈ A, |f(x) − ∑_{k=1}^n g_k(x)| ≤ (2/3)^n → 0 sehingga g(x) = f(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah 5 suku, kesalahan di A paling besar (2/3)^5 ≈ 0,1317. Latihan: hitung berapa suku n minimum agar kesalahan di A di bawah 0,01.</p>
  <h4>Batas Cakupan</h4><p>Menangani kasus batas [−1, 1]; kasus tak terbatas ℝ diselesaikan di subbab D.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Lemma Urysohn (Bab 2) dengan teori konvergensi seragam. Sumber utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi titik demi titik sudah cukup untuk menjamin kekontinuan jumlah deret g.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan ke selang terbuka (−1, 1) dan seluruh garis riil ℝ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5D adalah Perluasan ke selang terbuka (−1, 1) dan seluruh garis riil ℝ dalam kerangka teorema perluasan tietze: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan kasus f: A → ℝ dari kasus (−1, 1) melalui homeomorfisme φ: ℝ → (−1, 1) dan penjinakan titik batas ±1.</p>
  <h4>Poin bahasan</h4><p>Homeomorfisme seperti φ(t) = t / (1 + |t|) atau (2/π) arctan(t); perluasan awal h: X → [−1, 1]; himpunan tertutup D = h⁻¹({−1, 1}) yang saling asing dengan A; faktor pengali ψ dari Lemma Urysohn.</p>
  <h4>Definisi &amp; notasi</h4><p>Tetapkan h̃(x) = ψ(x)·h(x) dengan ψ(A) = {1} dan ψ(D) = {0}; maka h̃(X) ⊆ (−1, 1) dan h̃|_A = h|_A, lalu g = φ⁻¹ ∘ h̃.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Komposisikan h₀ = φ ∘ f: A → (−1, 1) ⊆ [−1, 1]. 2. Perluas h₀ ke h: X → [−1, 1] via subbab C. 3. Definisikan D = h⁻¹({−1, 1}); periksa D tertutup dan A ∩ D = ∅. 4. Terapkan Lemma Urysohn untuk ψ: X → [0, 1] dengan ψ(A)={1}, ψ(D)={0}. 5. Bentuk g = φ⁻¹(ψ·h).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada A = {0} dan f(0) = 5, φ(t) = t/(1+|t|) memberi h₀(0) = 5/6; bahkan jika h mencapai nilai 1 di x₀, ψ(x₀) = 0 membuat h̃(x₀) = 0 ∈ (−1, 1). Latihan: periksa apakah rumus yang sama berlaku jika A = ∅.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke domain ruang vektor umum berdimensi tak hingga (rujuk Dugundji jika diperlukan).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Teorema 35.1 bagian (b) Munkres secara lengkap. Sumber utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung φ⁻¹ ∘ h tanpa menyingkirkan titik di mana h(x) = ±1.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan ke ruang Euklides ℝⁿ dan kubus Hilbert [0, 1]^J</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5E adalah Perluasan ke ruang Euklides ℝⁿ dan kubus Hilbert [0, 1]^J dalam kerangka teorema perluasan tietze: pernyataan dan bukti lengkap. Rujukan utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperluas fungsi kontinu bernilai vektor f: A → ℝⁿ atau f: A → [0, 1]^J secara komponen demi komponen.</p>
  <h4>Poin bahasan</h4><p>Sifat universal topologi hasil kali; perluasan masing-masing fungsi koordinat f_j = π_j ∘ f; penegasan batas kegagalan untuk bola/lingkaran Sⁿ⁻¹.</p>
  <h4>Definisi &amp; notasi</h4><p>f = (f_j)_{j ∈ J}: A → ∏_{j ∈ J} I_j kontinu ⇔ tiap f_j: A → I_j kontinu; perluasan g_j memberi g = (g_j)_{j ∈ J} kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Proyeksikan f ke tiap koordinat f_j = π_j ∘ f. 2. Perluas tiap f_j ke g_j pada X dengan Tietze skalar. 3. Rakit kembali g(x) = (g_j(x))_{j ∈ J} yang kontinu menurut sifat topologi hasil kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan kontinu f: S¹ → ℝ² dapat diperluas ke D² → ℝ², tetapi identitas id: S¹ → S¹ tidak dapat diperluas ke retraksi D² → S¹. Latihan: jelaskan mengapa topologi kotak (box topology) akan merusak bukti untuk J tak hingga.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kodomain hasil kali selang/garis; kodomain manifold lengkung membutuhkan teori homotopi/retraksi.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam teorema pembenaman ruang normal ke kubus Tychonoff. Sumber utama: Munkres (2000), §35, Teorema 35.1, ISBN 0-13-181629-2; Willard (2004), Teorema 15.8, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira Teorema Tietze berlaku untuk sembarang kodomain kompak seperti lingkaran S¹ atau bola Sⁿ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Syarat dan ketajaman Teorema Tietze</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji ketajaman setiap hipotesis Teorema Tietze: kebalikan ke normalitas, kegagalan jika A tidak tertutup, batas kodomain tak cembung, serta ketidakunikan perluasan. Rujukan utama bab: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Kebalikan Teorema Tietze: ekuivalensi penuh dengan normalitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6A adalah Kebalikan Teorema Tietze: ekuivalensi penuh dengan normalitas dalam kerangka syarat dan ketajaman teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa sifat perluasan Tietze berimplikasi langsung pada Lemma Urysohn dan karenanya X normal.</p>
  <h4>Poin bahasan</h4><p>Pemilihan A = F₁ ∪ F₂ untuk dua himpunan tertutup saling asing; fungsi indikator f = 0 di F₁ dan f = 1 di F₂; kekontinuan f lewat lemma penempelan (pasting lemma).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat perluasan Tietze ⇒ Lemma Urysohn ⇒ X normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil F₁, F₂ tertutup saling asing di X. 2. Tetapkan A = F₁ ∪ F₂ (tertutup). 3. Definisikan f(x) = 0 di F₁ dan f(x) = 1 di F₂; periksa kekontinuan dengan pasting lemma. 4. Perluas f ke g: X → [0, 1] memakai Tietze.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada F₁ = [0, 1] dan F₂ = [2, 3] di ℝ, g yang memperluas fungsi indikator langsung memisahkan keduanya. Latihan: buktikan bahwa sifat perluasan untuk f: A → ℝ saja sudah cukup untuk membuktikan X normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membedakan kasus T₁; berlaku untuk normalitas murni.</p>
  <h4>Keterkaitan</h4><p>Menggenapi lingkaran ekuivalensi: Normal ⇔ Urysohn ⇔ Tietze. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menjelaskan mengapa f: F₁ ∪ F₂ → [0, 1] bersifat kontinu sebelum memanggil Tietze.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan bila himpunan asal A tidak tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6B adalah Kegagalan bila himpunan asal A tidak tertutup dalam kerangka syarat dan ketajaman teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memberikan contoh fungsi kontinu terbatas pada himpunan tak tertutup di ℝ yang tidak memiliki perluasan kontinu ke ℝ.</p>
  <h4>Poin bahasan</h4><p>Osilasi sin(1/x) di (0, 1]; lompatan fungsi tangga pada (−∞, 0) ∪ (0, ∞); keterkaitan dengan kelengkapan Cauchy pada ruang metrik.</p>
  <h4>Definisi &amp; notasi</h4><p>A = (0, 1] ⊆ ℝ; f(x) = sin(1/x) terbatas di [−1, 1] dan kontinu di A, tetapi lim_{x→0⁺} f(x) tidak ada sehingga mustahil diperluas kontinu ke [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan A tidak tertutup (0 ∈ cl(A) \ A). 2. Bentuk dua barisan x_n, y_n ∈ A yang sama-sama menuju 0 tetapi f(x_n) = 1 dan f(y_n) = −1. 3. Simpulkan tidak ada g kontinu di ℝ yang memenuhi g|_A = f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = x / |x| pada ℝ \ {0} bernilai −1 dan 1 sehingga tidak dapat diperluas ke 0. Latihan: beri contoh fungsi kontinu di A = ℚ yang dapat dan tidak dapat diperluas ke ℝ.</p>
  <h4>Batas Cakupan</h4><p>Hanya memfokuskan syarat ketertutupan A; bukan masalah keterbatasan nilai f.</p>
  <h4>Keterkaitan</h4><p>Menegaskan mengapa kata 'tertutup' pada Teorema Tietze tidak bisa dihapus. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap fungsi kontinu seragam pada A tak tertutup otomatis bisa diperluas ke ℝ tanpa memperhatikan ruang kodomain.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan pada struktur kodomain dan kegagalan pada bola Sⁿ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6C adalah Ketergantungan pada struktur kodomain dan kegagalan pada bola Sⁿ dalam kerangka syarat dan ketajaman teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa kodomain harus seperti selang/ℝ (atau AR) dan mengapa Tietze gagal untuk kodomain S¹.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik retraksi tidak mungkin D² → S¹; catatan tentang Absolute Retract (AR) dan Absolute Neighborhood Retract (ANR).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f: S¹ → S¹ berupa identitas, tidak terdapat g: D² → S¹ kontinu dengan g|_{S¹} = id.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kodomain sebagai S¹ ⊂ ℝ². 2. Catat bahwa Tietze hanya menjamin perluasan g: D² → ℝ². 3. Jika g(x) = 0 di suatu titik dalam D², kita tidak dapat memproyeksikannya kembali ke S¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perluasan f: {−1, 1} → {−1, 1} (yakni S⁰) ke [−1, 1] juga gagal karena [−1, 1] terhubung sedangkan S⁰ tidak. Latihan: jelaskan kegagalan Tietze pada kodomain [0, 1) dengan contoh f(x) = 1 − 1/x pada [1, ∞).</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema titik tetap Brouwer secara penuh; cukup merujuk akibat grup fundamental π₁.</p>
  <h4>Keterkaitan</h4><p>Mencegah penyalahgunaan Tietze pada pemetaan ke ruang non-kontraktibel. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan Tietze berlaku untuk sembarang subhimpunan kompak dari ℝⁿ.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakunikan perluasan dan ruang perbedaan g₁ − g₂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6D adalah Ketidakunikan perluasan dan ruang perbedaan g₁ − g₂ dalam kerangka syarat dan ketajaman teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa perluasan Tietze umumnya tidak tunggal dan mengkarakterisasi selisih dua perluasan.</p>
  <h4>Poin bahasan</h4><p>Ideal I(A) = {h ∈ C(X, ℝ) : h(x) = 0 ∀ x ∈ A}; bila A tidak rapat, dua perluasan dapat berbeda di luar A.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika g₁ dan g₂ sama-sama memperluas f: A → ℝ, maka h = g₁ − g₂ ∈ I(A); sebaliknya, g₁ + h selalu menjadi perluasan lain bagi setiap h ∈ I(A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang perluasan g₁. 2. Pilih titik z ∈ X \ A (jika ada). 3. Pakai Lemma Urysohn untuk membangun h dengan h(A)={0} dan h(z)=1. 4. Bentuk g₂ = g₁ + c·h untuk sembarang skalar c ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {0, 1} dan f(0)=0, f(1)=1 pada [0, 1], baik g₁(x)=x maupun g₂(x)=x² adalah perluasan sah di [0, 1]. Latihan: kapan perluasan Tietze menjadi tunggal?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema perluasan linier (operator Dugundji) di sini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kebebasan memilih perluasan yang memenuhi kendala tambahan seperti batas norma. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira perluasan Tietze di [0, 1] harus unik seperti interpolasi polinomial berderajat minimal.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan ketajaman: batas norma supremum dan syarat kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6E adalah Perbandingan ketajaman: batas norma supremum dan syarat kontinu dalam kerangka syarat dan ketajaman teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan syarat Tietze untuk [a, b], (a, b), dan ℝ serta kondisi agar perluasan menjaga batas ketat (a, b).</p>
  <h4>Poin bahasan</h4><p>Klaim khusus: f: A → (a, b) dapat diperluas ke g: X → (a, b) tanpa menabrak titik batas a, b (bukti serupa subbab 5D).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X normal, A tertutup, dan f: A → (a, b) kontinu, maka ∃ g: X → (a, b) kontinu dengan g|_A = f.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perluas f ke h: X → [a, b]. 2. Misalkan c = (a+b)/2 dan D = h⁻¹({a, b}). 3. Terapkan Lemma Urysohn ψ dengan ψ(A)={1}, ψ(D)={0}. 4. Tetapkan g(x) = c + ψ(x)(h(x) − c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ dengan A = [0, 1] dan f(x) = 1/(1 + e^x) ∈ (0, 1), perluasan g juga bisa dipastikan selalu berada dalam (0, 1). Latihan: buktikan g(x) ∈ (a, b) untuk semua x ∈ X.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kodomain interval terbuka satu dimensi; ruang terbuka umum di ℝⁿ tidak selalu AR.</p>
  <h4>Keterkaitan</h4><p>Merangkum ketajaman seluruh varian Teorema Tietze sebelum aplikasi Bab 7. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa karena (a, b) tidak kompak, Tietze gagal memperluas fungsi ke dalam (a, b).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Menerapkan Teorema Tietze</h2></summary>
<p><strong>Catatan:</strong> Bab ini menampilkan penggunaan praktis Teorema Tietze dalam membuktikan teorema lain: perluasan fungsi dari subruang kompak, sifat retraksi kubus, dan perluasan fungsi pada ruang produk atau fungsi periodik. Rujukan utama bab: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <details>
  <summary><h3>A. Perluasan fungsi kontinu dari subhimpunan kompak ruang Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7A adalah Perluasan fungsi kontinu dari subhimpunan kompak ruang Hausdorff dalam kerangka menerapkan teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa pada ruang T₄ (bahkan LCH), setiap fungsi kontinu dari himpunan kompak K ke ℝ dapat diperluas kontinu ke seluruh ruang.</p>
  <h4>Poin bahasan</h4><p>Sifat K kompak di ruang Hausdorff ⇒ K tertutup; penerapan langsung Teorema Tietze pada X (bila T₄) atau kompaktifikasi satu titik X* (bila LCH).</p>
  <h4>Definisi &amp; notasi</h4><p>X LCH, K ⊆ X kompak, f ∈ C(K, ℝ) ⇒ ∃ g ∈ C_c(X, ℝ) dengan g|_K = f.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih U terbuka berpenutup kompak cl(U) memuat K. 2. Karena cl(U) kompak Hausdorff, maka cl(U) normal. 3. Perluas f ke h pada cl(U) via Tietze. 4. Kalikan dengan fungsi penanda Urysohn ψ (supp ψ ⊆ U) lalu definisikan g = 0 di luar U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi f(x, y) = x² + y² pada lingkaran S¹ ⊂ ℝ² diperluas menjadi fungsi berdukungan kompak di dalam cakram jari-jari 2. Latihan: tunjukkan mengapa perluasan g yang disambung nol di luar U bersifat kontinu di seluruh X.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teorema representasi Riesz penuh.</p>
  <h4>Keterkaitan</h4><p>Memadukan fungsi penanda Bab 4B dengan Teorema Tietze Bab 5D. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Tietze langsung pada LCH global tanpa menyempitkannya ke persekitaran kompak terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi ruang normal melalui perluasan fungsi C*(A) → C*(X)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7B adalah Karakterisasi ruang normal melalui perluasan fungsi C*(A) → C*(X) dalam kerangka menerapkan teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memformalkan sifat C*-embedded dan C-embedded serta membedakan keduanya pada ruang Tychonoff.</p>
  <h4>Poin bahasan</h4><p>Definisi A C-embedded (setiap f ∈ C(A, ℝ) dapat diperluas ke X) dan C*-embedded (setiap fungsi terbatas f ∈ C*(A, ℝ) dapat diperluas terbatas ke X).</p>
  <h4>Definisi &amp; notasi</h4><p>X normal ⇔ setiap himpunan tertutup A ⊆ X bersifat C*-embedded ⇔ setiap himpunan tertutup A ⊆ X bersifat C-embedded.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi definisi C*-embedded vs C-embedded. 2. Gunakan Tietze untuk membuktikan bahwa pada ruang normal kedua sifat tersebut identik untuk himpunan tertutup. 3. Catat bahwa untuk himpunan tidak tertutup (misal ℕ di βℕ), sifat ini penting dalam teori kompaktifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan bilangan asli ℕ bersifat C*-embedded di dalam kompaktifikasi Stone–Čech βℕ meskipun ℕ tidak tertutup di βℕ (ℕ bersifat terbuka dan rapat di βℕ). Latihan: berikan contoh subruang tak tertutup A di ℝ yang C*-embedded vs tidak C*-embedded.</p>
  <h4>Batas Cakupan</h4><p>Teori Stone–Čech penuh berada di luar lingkup inti; hanya sebagai konteks terminologi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Tietze dengan bahasa standar Willard dan Engelking. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan C*-embedded dengan C-embedded pada subruang sembarang tanpa memeriksa ketertutupan.</p>
  </details>
  <details>
  <summary><h3>C. Retraksi pada selang tertutup dan kubus n-dimensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7C adalah Retraksi pada selang tertutup dan kubus n-dimensi dalam kerangka menerapkan teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa setiap selang tertutup [a, b] dan kubus Iⁿ adalah retrak absolut (AR) bagi kategori ruang normal.</p>
  <h4>Poin bahasan</h4><p>Definisi retraksi r: X → A dengan r|_A = id_A; sifat bahwa jika A homeomorfik dengan [0, 1]ⁿ dan tertutup di ruang normal X, maka ada retraksi r: X → A.</p>
  <h4>Definisi &amp; notasi</h4><p>A tertutup di X normal dan h: A → [0, 1]ⁿ homeomorfisme ⇒ perluas h ke g: X → [0, 1]ⁿ, lalu r = h⁻¹ ∘ g: X → A adalah retraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk homeomorfisme h: A → [0, 1]ⁿ. 2. Perluas h komponen demi komponen memakai Tietze ke g: X → [0, 1]ⁿ. 3. Definisikan r = h⁻¹ ∘ g dan verifikasi r(a) = h⁻¹(h(a)) = a untuk semua a ∈ A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap busur tertutup yang tertanam di ℝ² merupakan retrak dari seluruh ℝ². Latihan: buktikan bahwa setiap himpunan tertutup yang homeomorfik dengan ℝⁿ merupakan retrak dari ruang normal yang memuatnya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada retraksi ruang normal; tidak masuk teori homotopi retrak.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 5E pada geometri topologi dasar. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap subruang kompak dari ℝ² (seperti lingkaran S¹) adalah retrak dari ℝ².</p>
  </details>
  <details>
  <summary><h3>D. Perluasan fungsi periodik dan pemotongan garis pada kuosien</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7D adalah Perluasan fungsi periodik dan pemotongan garis pada kuosien dalam kerangka menerapkan teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan Teorema Tietze untuk mengonstruksi fungsi kontinu periodik yang melewati nilai-nilai tertentu pada selang [0, 2π].</p>
  <h4>Poin bahasan</h4><p>Identifikasi S¹ dengan [0, 2π] / (0 ~ 2π); syarat tambahan f(0) = f(2π) agar perluasan di [0, 2π] turun ke fungsi kontinu di S¹.</p>
  <h4>Definisi &amp; notasi</h4><p>A ⊆ [0, 2π] tertutup memuat 0 dan 2π dengan f(0) = f(2π) ⇒ perluasan Tietze g ∈ C([0, 2π], [a, b]) menginduksi g̃ ∈ C(S¹, [a, b]).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan 0, 2π ∈ A dengan f(0) = f(2π) (atau tambahkan keduanya dengan nilai sama jika belum termuat). 2. Perluas f ke [0, 2π] dengan Tietze. 3. Terapkan sifat universal ruang kuosien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f(0)=f(2π)=0 dan f(π)=1 pada A = {0, π, 2π}, perluasan g(x) = (1 − cos x)/2 turun menjadi fungsi kontinu di lingkaran S¹. Latihan: buktikan jika A tidak memuat 0 dan 2π, kita dapat menambahkan syarat f(0)=f(2π)=0 sebelum memperluas.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk periodisitas satu dimensi; tidak membahas deret Fourier.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan interaksi Tietze dengan topologi kuosien (Buku 10–11). Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Memperluas fungsi dari A ke [0, 2π] lalu langsung menganggapnya periodik tanpa menyamakan nilai di 0 dan 2π.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan simultan dengan menjaga batas bawah dan batas atas kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7E adalah Perluasan simultan dengan menjaga batas bawah dan batas atas kontinu dalam kerangka menerapkan teorema tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan Tietze untuk memperluas fungsi f: A → ℝ yang terjepit di antara dua fungsi kontinu α ≤ β di seluruh ruang X.</p>
  <h4>Poin bahasan</h4><p>Teknik menjepit g(x) = max(α(x), min(β(x), g₀(x))) bila α(x) ≤ f(x) ≤ β(x) pada A.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika α, β ∈ C(X, ℝ) dengan α ≤ β di X dan α|_A ≤ f ≤ β|_A, maka g(x) = max(α(x), min(β(x), g₀(x))) kontinu di X, memperluas f, dan memenuhi α ≤ g ≤ β.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perluas f ke sembarang g₀ ∈ C(X, ℝ) memakai Tietze. 2. Terapkan operasi penjepitan (truncation) pointwise dengan α dan β. 3. Cek kekontinuan operasi max/min serta nilai g pada A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika f(x) berada di antara −e^{−x} dan e^{−x} pada [1, ∞) ∩ ℤ, maka g(x) dapat diperluas ke seluruh ℝ dengan tetap meluruh secara eksponensial. Latihan: buktikan bahwa jika α(x) kurang dari f(x) kurang dari β(x), maka g masih bisa dijaga ketat bila α kurang dari β.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema seleksi Michael untuk fungsi bernilai himpunan.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan fleksibilitas Teorema Tietze di luar batas konstan [a, b]. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Mengira operasi max(α, min(β, g₀)) membutuhkan α dan β berupa konstanta.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Hubungan antara Lemma Urysohn dan Teorema Tietze</h2></summary>
<p><strong>Catatan:</strong> Bab ini mensintesiskan keduanya dalam satu peta ekuivalensi penuh dengan normalitas, serta menjelaskan perbedaan konseptualnya dari ruang sepenuhnya regular (T₃½). Rujukan utama bab: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Lingkaran ekuivalensi: Normal ⇔ Urysohn ⇔ Tietze</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8A adalah Lingkaran ekuivalensi: Normal ⇔ Urysohn ⇔ Tietze dalam kerangka hubungan antara lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara ringkas seluruh siklus implikasi antara normalitas, Lemma Urysohn, dan Teorema Perluasan Tietze.</p>
  <h4>Poin bahasan</h4><p>Alur Normal ⇒ Urysohn (Bab 2) ⇒ Tietze terbatas (Bab 5C) ⇒ Tietze ℝ (Bab 5D) ⇒ Normal (Bab 6A).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang ruang topologi (X, τ), sifat Normal, sifat Urysohn, sifat perluasan [−1, 1], dan sifat perluasan ℝ adalah empat pernyataan yang saling ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan bagan siklus implikasi. 2. Tunjuk bab mana yang membuktikan setiap panah. 3. Gunakan ekuivalensi ini untuk memilih bentuk pernyataan termudah dalam membuktikan suatu ruang normal atau tidak normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membuktikan bahwa ruang X dengan sifat setiap fungsi kontinu pada tertutup A dapat diperluas ke [0, 1] selalu memenuhi Urysohn, cukup pilih fungsi indikator 0/1. Latihan: tambahkan sifat penyusutan persekitaran (Bab 1C) ke dalam lingkaran ekuivalensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan normalitas sempurna T₆ karena sifat tersebut jauh lebih kuat daripada normalitas biasa.</p>
  <h4>Keterkaitan</h4><p>Menjadi poros konseptual seluruh paruh pertama Buku 16. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Teorema Tietze adalah sifat yang secara logika lebih kuat daripada Lemma Urysohn.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan kekuatan: fungsi pemisah vs perluasan umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8B adalah Perbedaan kekuatan: fungsi pemisah vs perluasan umum dalam kerangka hubungan antara lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan fungsi pemisah biner (nilai 0 dan 1) dengan perluasan kontinu tak hingga (nilai seluruh selang).</p>
  <h4>Poin bahasan</h4><p>Pemisahan himpunan A, B hanya membutuhkan 1 fungsi yang konstan di A dan B; Tietze mengizinkan nilai f bervariasi terus-menerus di sepanjang A.</p>
  <h4>Definisi &amp; notasi</h4><p>Urysohn adalah kasus khusus Tietze untuk A = F₁ ∪ F₂ dan fungsi konstan sepotong-sepotong f|_{F₁} = 0, f|_{F₂} = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi masalah yang diberikan: hanya memisahkan dua tertutup atau memperluas data kontinu? 2. Bila memisahkan, langsung pakai Urysohn tanpa beban deret geometris. 3. Bila memperluas data pada A, pakai Tietze.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membangun fungsi penanda di Bab 4A, Urysohn sudah cukup; untuk memperluas suhu terukur di batas pelat logam, Tietze yang diperlukan. Latihan: klasifikasikan lima soal terapan menjadi kasus Urysohn atau Tietze.</p>
  <h4>Batas Cakupan</h4><p>Hanya perbedaan kegunaan operasional, bukan perbedaan kekuatan aksioma.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca memilih alat yang tepat pada Bab 13–18. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bukti deret Tietze yang panjang ketika pemanggilan Lemma Urysohn satu baris sudah memadai.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa T₃½ (Tychonoff) tidak menjamin Teorema Tietze</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8C adalah Mengapa T₃½ (Tychonoff) tidak menjamin Teorema Tietze dalam kerangka hubungan antara lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan aksioma sepenuhnya regular (T₃½) yang berbasis pemisahan titik-tertutup dari T₄ yang berbasis pemisahan tertutup-tertutup.</p>
  <h4>Poin bahasan</h4><p>Karakterisasi T₃½ sebagai subruang dari kubus Tychonoff [0, 1]^J; ketiadaan perluasan untuk himpunan tertutup umum pada ruang T₃½ yang tidak normal.</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₃½ ⇒ X terbenam dalam [0, 1]^J (yang kompak Hausdorff, jadi T₄), tetapi subruang X belum tentu tertutup di [0, 1]^J sehingga sifat T₄ tidak diwariskan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ingat bahwa sifat normal tidak selalu diwariskan ke subruang. 2. Gunakan papan Tychonoff (T₃½ tetapi tidak T₄) dari Buku 15. 3. Terapkan ekuivalensi Bab 8A untuk memastikan Tietze gagal di sana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan titik batas atas dan batas kanan pada papan Tychonoff terhapus tidak memiliki perluasan fungsi indikator 0/1 ke seluruh papan. Latihan: jelaskan mengapa setiap subruang kompak dari ruang T₃½ tetap memenuhi sifat Tietze.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan T₃½ dan T₄; tidak membahas kompaktifikasi Stone–Čech secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menegaskan mengapa T₄ tidak dapat diturunkan menjadi T₃½ pada Teorema Tietze. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena ruang T₃½ 'kaya akan fungsi kontinu', maka semua fungsi pada subruang tertutup dapat diperluas.</p>
  </details>
  <details>
  <summary><h3>D. Strategi memilih: Urysohn langsung vs Tietze langsung dalam pembuktian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8D adalah Strategi memilih: Urysohn langsung vs Tietze langsung dalam pembuktian dalam kerangka hubungan antara lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun keputusan cepat kapan memakai versi satu langkah Urysohn, versi kuat G_δ, atau perluasan Tietze.</p>
  <h4>Poin bahasan</h4><p>Pohon keputusan berdasarkan jenis himpunan (dua tertutup, satu tertutup + satu terbuka, data f: A → ℝ) dan apakah perlu syarat ketat f⁻¹({0}) = A.</p>
  <h4>Definisi &amp; notasi</h4><p>Input (A, B) → Urysohn; Input (A ⊆ U) → Urysohn penanda; Input (A tertutup G_δ) → Urysohn kuat; Input (A tertutup, f kontinu) → Tietze.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa hipotesis normalitas (atau metrik / kompak Hausdorff). 2. Cek apakah objek yang diberikan berupa himpunan saja atau fungsi f. 3. Cek apakah dibutuhkan nol-himpunan tepat (G_δ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pembuktian bahwa dua himpunan tertutup saling asing di ruang metrik memiliki persekitaran yang dipisahkan fungsi f = d(x,A)/(d(x,A)+d(x,B)), kita memakai versi kuat secara langsung. Latihan: rancang langkah bukti untuk memperluas f: A → [0, 1] yang bernilai 0 di batas ∂A.</p>
  <h4>Batas Cakupan</h4><p>Hanya panduan metodologis lintas bab; detail tiap kasus diuji di Bab 11–18.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan operasional sebelum masuk ke ruang metrik (Bab 9). Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemeriksaan syarat G_δ ketika butuh f⁻¹({0}) tepat sama dengan A.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan dengan Lemma Pemisahan Urysohn pada ruang fungsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8E adalah Hubungan dengan Lemma Pemisahan Urysohn pada ruang fungsi dalam kerangka hubungan antara lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan Teorema Tietze sebagai pernyataan surjektivitas operator pembatasan R_A: C(X, ℝ) → C(A, ℝ).</p>
  <h4>Poin bahasan</h4><p>Operator linier R_A(g) = g|_A; inti operator ker(R_A) = I(A); pernyataan Tietze ⇔ R_A surjektif untuk setiap tertutup A ⊆ X.</p>
  <h4>Definisi &amp; notasi</h4><p>X normal ⇔ ∀ A ⊆ X tertutup, operator pembatasan R_A: C(X, ℝ) → C(A, ℝ) surjektif (dan untuk C*, ||g||_∞ = ||f||_∞ dapat dipilih).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan R_A selalu linier dan kontinu dengan norma operator ≤ 1. 2. Terjemahkan eksistensi g dengan g|_A = f menjadi f ∈ im(R_A). 3. Terjemahkan batas |g| ≤ ||f||_∞ menjadi pengangkatan isometrik di ruang kuosien C*(X)/I*(A) ≅ C*(A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {0, 1} ⊂ [0, 1], C(A, ℝ) ≅ ℝ² dan R_A(g) = (g(0), g(1)) jelas surjektif. Latihan: tunjukkan bahwa bila A tidak tertutup, R_A gagal surjektif untuk A = (0, 1] ⊂ [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau aspek topologi/aljabar dasar tanpa masuk teori Banach penuh.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 16 dengan analisis fungsional. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira operator R_A bersifat injektif; padahal ker(R_A) = I(A) umumnya sangat besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tafsiran Lemma Urysohn dan Teorema Tietze pada ruang metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan bahwa pada ruang metrik (X, d), baik fungsi pemisah Urysohn maupun perluasan Tietze memiliki rumus eksplisit yang konstruktif tanpa memerlukan Aksioma Pilihan Terhitung. Rujukan utama bab: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Fungsi jarak ke himpunan d(x, A) dan sifat Lipschitz-1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9A adalah Fungsi jarak ke himpunan d(x, A) dan sifat Lipschitz-1 dalam kerangka tafsiran lemma urysohn dan teorema tietze pada ruang metrik. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa fungsi x ↦ d(x, A) bersifat kontinu seragam (Lipschitz-1) dan memiliki nol-himpunan tepat cl(A).</p>
  <h4>Poin bahasan</h4><p>Definisi d(x, A) = inf_{a ∈ A} d(x, a) untuk A ≠ ∅; ketaksamaan segitiga |d(x, A) − d(y, A)| ≤ d(x, y); sifat d(x, A) = 0 ⇔ x ∈ cl(A).</p>
  <h4>Definisi &amp; notasi</h4><p>∀ x, y ∈ X, |d(x, A) − d(y, A)| ≤ d(x, y); untuk A tertutup, d(x, A) = 0 ⇔ x ∈ A.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk setiap a ∈ A, d(x, A) ≤ d(x, a) ≤ d(x, y) + d(y, a). 2. Ambil infimum atas a ∈ A sehingga d(x, A) − d(y, A) ≤ d(x, y). 3. Tukar peran x dan y untuk memperoleh nilai mutlak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ dengan metrik biasa dan A = [0, 1], d(x, A) = max(0, −x, x − 1). Latihan: hitung d(x, A) pada ℝ² untuk cakram satuan tertutup.</p>
  <h4>Batas Cakupan</h4><p>Mensyaratkan A ≠ ∅ agar infimum terhingga.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus dasar bagi versi eksplisit Urysohn dan Tietze metrik. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan nilai mutlak atau lupa syarat A tak kosong saat menulis d(x, A).</p>
  </details>
  <details>
  <summary><h3>B. Rumus eksplisit Lemma Urysohn pada ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9B adalah Rumus eksplisit Lemma Urysohn pada ruang metrik dalam kerangka tafsiran lemma urysohn dan teorema tietze pada ruang metrik. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan dan memeriksa fungsi pemisah Urysohn eksplisit f(x) = d(x, A) / (d(x, A) + d(x, B)).</p>
  <h4>Poin bahasan</h4><p>Pembilang d(x, A) bernilai 0 tepat di A; penyebut d(x, A) + d(x, B) selalu lebih dari 0 karena A, B tertutup saling asing; pemisahan tepat f⁻¹({0})=A dan f⁻¹({1})=B.</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) = d(x, A) / (d(x, A) + d(x, B)) ∈ [0, 1]; f(x) = 0 ⇔ x ∈ A dan f(x) = 1 ⇔ x ∈ B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi A, B ≠ ∅, tertutup, dan A ∩ B = ∅. 2. Buktikan penyebut tak pernah nol: jika d(x, A) = 0 dan d(x, B) = 0, maka x ∈ cl(A) ∩ cl(B) = A ∩ B = ∅. 3. Periksa nilai di A dan B serta kekontinuan hasil bagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {0} dan B = {1} di ℝ, f(x) = |x| / (|x| + |x − 1|), yang bernilai x untuk x ∈ [0, 1], −x/(1 − 2x) untuk x < 0, dan x/(2x − 1) untuk x > 1. Latihan: buktikan bahwa 0 < f(x) < 1 untuk semua x ∈ ℝ \ {0, 1}.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini hanya berlaku bila metrik d tersedia; di ruang T₄ umum tidak ada d(x, A).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bukti satu baris bahwa setiap ruang metrik normal sempurna (T₆). Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap f(x) = |x| / (|x| + |x − 1|) bernilai 0 untuk semua x ≤ 0 (sebenarnya hanya di x = 0).</p>
  </details>
  <details>
  <summary><h3>C. Rumus perluasan Tietze eksplisit (formula Hausdorff/Tietze)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9C adalah Rumus perluasan Tietze eksplisit (formula Hausdorff/Tietze) dalam kerangka tafsiran lemma urysohn dan teorema tietze pada ruang metrik. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan dan memverifikasi rumus integral/infimum Hausdorff untuk memperluas fungsi f: A → [m, M] di ruang metrik.</p>
  <h4>Poin bahasan</h4><p>Formula perkalian Hausdorff g(x) = inf_{a ∈ A} (f(a) · d(x, a) / d(x, A)) untuk f: A → [m, M] (m &gt; 0) dan x ∉ A, varian aditif g(x) = inf_{a ∈ A} (f(a) + M · (d(x, a) / d(x, A) − 1)), serta perbandingan dengan rumus rata-rata terboboti f(a) / d(x, a) untuk x ∉ A (versi Brouwer–Urysohn).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f: A → [m, M] positif (m lebih dari 0), g(x) = inf_{a ∈ A} f(a) · d(x, a) / d(x, A) untuk x ∉ A dan g(x) = f(x) untuk x ∈ A (formula Hausdorff).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan f terbatas dengan batas bawah positif m &gt; 0. 2. Verifikasi g(x) ≥ m karena d(x, a) ≥ d(x, A), dan g(x) ≤ M karena f(a) ≤ M serta inf_{a ∈ A} d(x, a) / d(x, A) = 1. 3. Periksa kekontinuan di luar A memakai sifat batas dan kekontinuan fungsi jarak (d(x, a)/d(x, A) terbatas seragam pada persekitaran x). 4. Buktikan kekontinuan di titik x₀ ∈ A menggunakan ε-δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika A = {0, 1} dengan f(0) = 1, f(1) = 2 di ℝ, hitung g(1/2) = min(1·(1/2)/(1/2), 2·(1/2)/(1/2)) = 1. Latihan: uji kekontinuan formula tersebut saat x → 0 dan x → 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyoroti versi positif terbatas; kasus umum digeser dengan menambahkan konstanta.</p>
  <h4>Keterkaitan</h4><p>Membandingkan rumus eksplisit metrik dengan deret geometris Bab 5C. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser nilai f ke positif (m lebih dari 0) sebelum memakai rasio perkalian d(x, a)/d(x, A).</p>
  </details>
  <details>
  <summary><h3>D. Perluasan fungsi Lipschitz (Teorema McShane–Whitney)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9D adalah Perluasan fungsi Lipschitz (Teorema McShane–Whitney) dalam kerangka tafsiran lemma urysohn dan teorema tietze pada ruang metrik. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan formula McShane g(x) = inf_{a ∈ A} (f(a) + L·d(x, a)) untuk memperluas fungsi L-Lipschitz dengan konstanta sama.</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi L-Lipschitz: |f(a) − f(b)| ≤ L·d(a, b); perluasan McShane maupun Whitney (supremum); pelestarian konstanta Lipschitz.</p>
  <h4>Definisi &amp; notasi</h4><p>g(x) = inf_{a ∈ A} (f(a) + L·d(x, a)) memenuhi g|_A = f dan |g(x) − g(y)| ≤ L·d(x, y) untuk semua x, y ∈ X.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil b ∈ A; karena f(b) − f(a) ≤ L·d(b, a), maka f(b) ≤ f(a) + L·d(b, a) sehingga g(b) ≥ f(b); memilih a=b memberi g(b) ≤ f(b). 2. Buktikan L-Lipschitz memakai ketaksamaan segitiga. 3. Jika f terbatas di [m, M], potong dengan max(m, min(M, g(x))).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f(0)=0, f(2)=1 (L=1/2), formula McShane memberi g(x) = min(|x|/2, 1 + |x−2|/2). Latihan: bandingkan hasil McShane (inf) dengan Whitney (sup) untuk x = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan ketertutupan A karena fungsi Lipschitz otomatis kontinu seragam ke cl(A).</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar perluasan eksplisit metrik dengan alat standar analisis riil. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta lebih kecil daripada konstanta Lipschitz f pada A sehingga g gagal menyamakan f di A.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan: ruang T₄ umum vs ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9E adalah Ringkasan perbandingan: ruang T₄ umum vs ruang metrik dalam kerangka tafsiran lemma urysohn dan teorema tietze pada ruang metrik. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum perbedaan kualitatif antara konstruksi abstrak T₄ dan konstruksi eksplisit metrik.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pemisahan tepat vs lemah, kebutuhkan Aksioma Pilihan, pemeliharaan modulus kekontinuan, dan kestabilan numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang metrik: normal sempurna (T₆), rumus eksplisit tanpa enumerasi, pelestarian sifat Lipschitz; Ruang T₄ umum: tangga rasional/diadik, deret 2/3, hanya pemisahan lemah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika ruang diketahui metrisabel, selalu utamakan rumus metrik eksplisit untuk contoh dan latihan komputasi. 2. Gunakan bukti abstrak T₄ bila ruang hanya diketahui kompak Hausdorff atau normal umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, 1]^I dengan I tak terhitung (non-metrisabel), rumus d(x, A) tidak tersedia sehingga hanya tangga Urysohn/Tietze yang sah. Latihan: identifikasi tiga ruang topologi terkenal yang membutuhkan bukti abstrak non-metrik.</p>
  <h4>Batas Cakupan</h4><p>Menjadi penutup Bab 9 sebelum beralih ke aplikasi metrisasi di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung topik metrisasi pada Bab 10 dan Buku 18. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15 &amp; §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menulis d(x, A) dalam pembuktian yang hanya mengasumsikan X ruang normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peran Lemma Urysohn pada metrisasi dan pembenaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana keluarga terbilang fungsi Urysohn membenamkan ruang T₄ terbilang-kedua ke dalam kubus Hilbert [0, 1]^ω sehingga menghasilkan Teorema Metrisasi Urysohn. Rujukan utama bab: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Pembenaman topologis melalui keluarga fungsi pemisah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10A adalah Pembenaman topologis melalui keluarga fungsi pemisah dalam kerangka peran lemma urysohn pada metrisasi dan pembenaman. Rujukan utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan Teorema Pembenaman (Embedding Lemma): keluarga fungsi F yang memisahkan titik dan titik-dari-tertutup membenamkan X ke dalam ∏_{f ∈ F} [0, 1].</p>
  <h4>Poin bahasan</h4><p>Pemetaan evaluasi e: X → ∏_{f ∈ F} [0, 1], e(x) = (f(x))_{f ∈ F}; syarat injektif (pemisahan titik), kontinu (tiap f kontinu), dan peta terbuka ke citranya (pemisahan titik dari tertutup).</p>
  <h4>Definisi &amp; notasi</h4><p>e(x)_f = f(x); untuk setiap U terbuka dan x ∈ U, ada f ∈ F dengan f(x) lebih dari 0 dan f(X \ U) ⊆ {0}, sehingga e(U) = e(X) ∩ π_f⁻¹((0, 1]) terbuka relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan e kontinu menggunakan sifat universal topologi hasil kali. 2. Buktikan e injektif dari pemisahan dua titik berbeda. 3. Buktikan e(U) terbuka di e(X) memakai f yang bernilai positif di x dan nol di X \ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X = S¹, keluarga F = {cos, sin} membenamkan S¹ ke ℝ². Latihan: tunjukkan mengapa pemisahan titik saja (injektif + kontinu) belum menjamin e adalah pembenaman jika X tidak kompak.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk topologi hasil kali (product topology), bukan topologi kotak.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung bukti Teorema Metrisasi Urysohn dan pembenaman Tychonoff. Sumber utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menunjukkan bahwa e adalah homeomorfisme ke citranya, bukan sekadar injeksi kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi keluarga terbilang {f_n} pada ruang T₄ berbasis terbilang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10B adalah Konstruksi keluarga terbilang {f_n} pada ruang T₄ berbasis terbilang dalam kerangka peran lemma urysohn pada metrisasi dan pembenaman. Rujukan utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun himpunan terbilang fungsi kontinu {f_n: X → [0, 1]} yang memisahkan titik dari himpunan tertutup.</p>
  <h4>Poin bahasan</h4><p>Basis terbilang B = {B_1, B_2, …}; seleksi pasangan (B_n, B_m) dengan cl(B_n) ⊆ B_m; keterbilangan B × B; pemanggilan Lemma Urysohn pada tiap pasangan valid.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x ∈ U terbuka, pilih B_m dengan x ∈ B_m ⊆ U; lewat regularitas, pilih B_n dengan x ∈ B_n ⊆ cl(B_n) ⊆ B_m; lalu f_{n,m} memenuhi f_{n,m}(x) = 1 dan f_{n,m}(X \ U) ⊆ {0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan semua pasangan (n, m) ∈ ℕ × ℕ sehingga cl(B_n) ⊆ B_m. 2. Karena himpunan pasangan ini terbilang, indeks ulang sebagai {(n_k, m_k)}. 3. Terapkan Lemma Urysohn untuk membangun f_k bernilai 1 di cl(B_{n_k}) dan 0 di X \ B_{m_k}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ dengan basis interval terbuka berujung rasional, pasangan ((a, b), (c, d)) dengan c kurang dari a kurang dari b kurang dari d sudah terbilang. Latihan: buktikan bahwa setiap ruang regular berbasis terbilang otomatis normal (Ruang Lindelöf regular ⇒ normal, Munkres §32).</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan ulang teorema regular + berbasis terbilang ⇒ normal secara panjang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 15, Bab 4C, dan Buku 17 (keterbilangan). Sumber utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua pasangan (B_n, B_m) dapat dipakai tanpa syarat cl(B_n) ⊆ B_m.</p>
  </details>
  <details>
  <summary><h3>C. Pembenaman ke kubus Hilbert [0, 1]^ω dan metrik D</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10C adalah Pembenaman ke kubus Hilbert [0, 1]^ω dan metrik D dalam kerangka peran lemma urysohn pada metrisasi dan pembenaman. Rujukan utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaitkan fungsi f_k dengan metrik eksplisit D(x, y) = sup_k |f_k(x) − f_k(y)| / k atau ∑ 2⁻ᵏ |f_k(x) − f_k(y)|.</p>
  <h4>Poin bahasan</h4><p>Definisi kubus Hilbert [0, 1]^ω dengan topologi hasil kali; metrik terinduksi D pada [0, 1]^ω; kesesuaian topologi metrik D dengan topologi hasil kali.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x, y) = (∑_{k=1}^∞ (|f_k(x) − f_k(y)| / 2ᵏ)²)¹/² atau D(x, y) = ∑_{k=1}^∞ 2⁻ᵏ |f_k(x) − f_k(y)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa aksioma metrik untuk d(x, y) (non-negatif, identitas tak terbedakan dari pemisahan titik, simetri, ketaksamaan segitiga). 2. Buktikan bola terbuka d menginduksi topologi yang sama dengan topologi asal X melalui pembenaman e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila f_k(x) = f_k(y) untuk semua k, maka x = y karena X adalah T₁ dan keluarga {f_k} memisahkan titik. Latihan: buktikan bahwa deret ∑ 2⁻ᵏ |f_k(x) − f_k(y)| selalu konvergen untuk setiap x, y ∈ X.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi berbasis Lemma Urysohn; variasi lengkap metrisasi Nagata–Smirnov diserahkan ke Buku 18.</p>
  <h4>Keterkaitan</h4><p>Merupakan langkah penutup bukti Teorema Metrisasi Urysohn (Munkres §34). Sumber utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor 1/k pada deret ∑ |f_k(x)−f_k(y)|/k yang tidak konvergen seragam (harusnya 1/2ᵏ atau akar kuadrat dari 1/k²).</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Teorema Metrisasi Urysohn: syarat cukup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10D adalah Ringkasan Teorema Metrisasi Urysohn: syarat cukup dalam kerangka peran lemma urysohn pada metrisasi dan pembenaman. Rujukan utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan Teorema Metrisasi Urysohn dengan tepat beserta alasan mengapa kondisi berbasis terbilang bukan syarat perlu.</p>
  <h4>Poin bahasan</h4><p>Pernyataan: setiap ruang regular (T₃) dengan basis terbilang adalah metrisabel; contoh tandingan kebalikan: ruang diskrit tak terhitung (metrisabel tetapi tidak berbasis terbilang).</p>
  <h4>Definisi &amp; notasi</h4><p>T₃ ∧ second-countable ⇒ T₄ ∧ second-countable ⇒ metrisabel (terbenam di [0, 1]^ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi tiga syarat: T₁, regular, dan berbasis terbilang. 2. Gunakan fakta bahwa Lindelöf + regular ⇒ normal. 3. Jalankan konstruksi pembenaman subbab B–C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan ℝ dengan topologi biasa memenuhi T₃ dan berbasis terbilang; ruang diskrit ℝ adalah metrisabel namun gagal berbasis terbilang. Latihan: periksa apakah garis Sorgenfrey ℝ_l memenuhi hipotesis Teorema Metrisasi Urysohn.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan Teorema Nagata–Smirnov (syarat perlu dan cukup).</p>
  <h4>Keterkaitan</h4><p>Menyerahkan tongkat estafet teori metrisasi menuju Buku 18. Sumber utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan ruang metrisabel ⇔ T₃ ∧ berbasis terbilang.</p>
  </details>
  <details>
  <summary><h3>E. Pembenaman ruang Tychonoff ke [0, 1]^J</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10E adalah Pembenaman ruang Tychonoff ke [0, 1]^J dalam kerangka peran lemma urysohn pada metrisasi dan pembenaman. Rujukan utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperluas gagasan pembenaman dari keluarga terbilang ke keluarga C(X, [0, 1]) tak terhitung.</p>
  <h4>Poin bahasan</h4><p>Definisi ruang Tychonoff (T₃½); indeks J = C(X, [0, 1]); kaitan dengan kompaktifikasi Stone–Čech βX = cl(e(X)) di [0, 1]^J.</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₃½ ⇔ X homeomorfik dengan subruang suatu kubus Tychonoff [0, 1]^J.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil J = C(X, [0, 1]). 2. Definisikan pemetaan evaluasi e(x) = (f(x))_{f ∈ J}. 3. Terapkan Embedding Lemma subbab A untuk memperoleh homeomorfisme ke e(X).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila X diskrit tak terhitung, e(X) terbenam ke [0, 1]^J dan penutupnya adalah kompaktifikasi Stone–Čech βX. Latihan: buktikan arah sebaliknya bahwa setiap subruang [0, 1]^J adalah T₃½.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyoroti peran fungsi pemisah; sifat universal penuh βX berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konteks global dari subbab 8C. Sumber utama: Munkres (2000), §34, Teorema 34.1, ISBN 0-13-181629-2; Willard (2004), §23, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira penutup cl(e(X)) di [0, 1]^J masih berdimensi terbilang untuk ruang X tak berbasis terbilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel syarat, sifat, dan hasil utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan matriks sintesis perbandingan syarat, kekuatan kesimpulan, ketunggalan, dan konstruktivitas antara Lemma Urysohn, versi kuat G_δ, Tietze terbatas, Tietze tak terbatas, dan McShane–Whitney. Rujukan utama bab: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Matriks perbandingan hipotesis dan kesimpulan lima teorema inti</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11A adalah Matriks perbandingan hipotesis dan kesimpulan lima teorema inti dalam kerangka tabel syarat, sifat, dan hasil utama. Rujukan utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih teorema yang paling ringan hipotesisnya untuk menghasilkan kesimpulan yang diperlukan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kolom: Hipotesis Ruang, Hipotesis Himpunan, Kodomain, Sifat Nol-Himpunan, dan Ketunggalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Normal → Urysohn/Tietze; Normal + G_δ → Urysohn kuat; Metrik → d(x,A)/(d(x,A)+d(x,B)) dan McShane–Whitney.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun tabel lima baris (Urysohn, Urysohn kuat, Tietze [a,b], Tietze ℝ, McShane–Whitney). 2. Cocokkan kolom syarat dengan soal yang dihadapi. 3. Pastikan tak ada hipotesis tersembunyi yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika hanya diberi A, B tertutup di ruang kompak Hausdorff, pilih baris Urysohn karena kompak Hausdorff ⇒ T₄. Latihan: lengkapi baris tambahan untuk LCH (Urysohn lokal).</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum hasil Bab 1–10; tidak memperkenalkan teorema baru.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai lembar acuan cepat bagi Bab 13–18. Sumber utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan syarat ruang T₆ (normal sempurna) dengan T₄ biasa.</p>
  </details>
  <details>
  <summary><h3>B. Pohon keputusan pemeriksaan syarat sebelum memanggil teorema</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11B adalah Pohon keputusan pemeriksaan syarat sebelum memanggil teorema dalam kerangka tabel syarat, sifat, dan hasil utama. Rujukan utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengeksekusi daftar periksa empat langkah sebelum menuliskan kalimat 'menurut Lemma Urysohn' atau 'menurut Teorema Tietze'.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: verifikasi normalitas X (atau T₄/metrik/kompak T₂). Langkah 2: verifikasi A, B tertutup (dan A ∩ B = ∅). Langkah 3: verifikasi kodomain. Langkah 4: verifikasi apakah perlu pemisahan ketat atau batas norma.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist (Normal ∧ Tertutup ∧ Saling asing ∧ Kodomain valid) ⇒ aplikasi sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jawab empat pertanyaan ya/tidak secara berurutan. 2. Jika ada satu 'tidak', cari ruang tandingan atau teorema alternatif (misal LCH untuk kompak). 3. Dokumentasikan setiap langkah verifikasi di dalam bukti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = (0, 1) dan B = {2} di ℝ, langkah 2 gagal karena A tidak tertutup, namun cl(A) ∩ cl(B) = [0, 1] ∩ {2} = ∅ sehingga dapat diganti dengan cl(A). Latihan: uji daftar periksa pada 4 pernyataan soal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan bukti eksistensi ketika ruang tidak normal.</p>
  <h4>Keterkaitan</h4><p>Menurunkan tingkat kesalahan umum yang dipetakan di Bab 12. Sumber utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Langsung memanggil Tietze hanya karena soal menyebut kata 'fungsi kontinu'.</p>
  </details>
  <details>
  <summary><h3>C. Daftar ruang standar yang memenuhi dan menggagalkan normalitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11C adalah Daftar ruang standar yang memenuhi dan menggagalkan normalitas dalam kerangka tabel syarat, sifat, dan hasil utama. Rujukan utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan contoh ruang yang langsung lolos uji normalitas (metrik, kompak Hausdorff, terurut linear) vs gagal (Sorgenfrey², papan Tychonoff).</p>
  <h4>Poin bahasan</h4><p>Kelas positif: metrik, kompak Hausdorff, regular + Lindelöf, ruang terurut linear (LOTS). Kelas negatif: ℝ_l², papan Tychonoff terhapus, bidang Moore.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik ⇒ T₆ ⇒ T₄; Kompak Hausdorff ⇒ T₄; Regular ∧ Berbasis terbilang ⇒ T₄; ℝ_l² adalah T₃½ ∧ ¬T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan ruang X pada soal ke kelas positif atau negatif. 2. Untuk kelas positif, cantumkan alasan ringkas mengapa X normal. 3. Untuk kelas negatif, jangan memanggil Urysohn/Tietze global.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang C([0, 1]) dengan norma supremum adalah ruang metrik sehingga otomatis T₄. Latihan: periksa apakah garis Sorgenfrey ℝ_l (bukan kuadratnya) termasuk kelas positif.</p>
  <h4>Batas Cakupan</h4><p>Rujukan bukti normalitas ruang-ruang tersebut ada di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Mempercepat tahap verifikasi hipotesis pada Bab 13–18. Sumber utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil kali dua ruang normal (seperti ℝ_l × ℝ_l) selalu normal.</p>
  </details>
  <details>
  <summary><h3>D. Tabel konversi nilai batas dan transformasi kodomain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11D adalah Tabel konversi nilai batas dan transformasi kodomain dalam kerangka tabel syarat, sifat, dan hasil utama. Rujukan utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi teorema standar [0, 1] atau [−1, 1] ke sembarang selang [a, b], (a, b), atau ℝ⁺.</p>
  <h4>Poin bahasan</h4><p>Transformasi afin t ↦ a + (b − a)t; homeomorfisme arctan dan t/(1+|t|); eksponensial exp(t) dari ℝ ke (0, ∞).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk [a, b] dengan a kurang dari b: g(x) = a + (b − a)f(x); untuk ℝ → (0, 1): φ(t) = 1 / (1 + e^{−t}).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih peta biyeksi kontinu yang memetakan kodomain asli ke [0, 1] atau [−1, 1]. 2. Terapkan Urysohn/Tietze standar. 3. Petakan balik menggunakan invers (pastikan menghindari titik batas bila kodomain terbuka).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memperluas f: A → (0, ∞) kontinu ke g: X → (0, ∞), perluas ln(f): A → ℝ lalu ambil g = exp(h). Latihan: berikan perluasan positif dari f: {0, 1} → (0, ∞) dengan f(0)=1, f(1)=e².</p>
  <h4>Batas Cakupan</h4><p>Khusus kodomain satu dimensi dan produknya.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan penulisan solusi soal cerita dan kajian kasus (Bab 15–18). Sumber utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan g = exp(h) untuk kodomain [0, ∞) yang justru memuat 0 dan tidak tercapai oleh exp.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan notasi dan istilah lintas pustaka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11E adalah Ringkasan notasi dan istilah lintas pustaka dalam kerangka tabel syarat, sifat, dan hasil utama. Rujukan utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencocokkan notasi dan penamaan antara Munkres, Willard, Steen–Seebach, dan Engelking.</p>
  <h4>Poin bahasan</h4><p>Istilah: normal vs T₄; regular vs T₃; sepenuhnya regular vs T₃½ vs Tychonoff; zero-set / nol-himpunan; cozero-set; dukungan (support).</p>
  <h4>Definisi &amp; notasi</h4><p>supp(f) = cl({x ∈ X : f(x) ≠ 0}); Z(f) = f⁻¹({0}); T₄ (Munkres) = normal + T₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat membaca rujukan asing, terjemahkan label T_k ke definisi eksplisitnya. 2. Gunakan definisi supp(f) dengan penutup agar kompatibel dengan literatur analisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Steen &amp; Seebach memakai T₄ untuk normal murni (tanpa T₁), sedangkan Munkres menambahkan T₁. Latihan: cek definisi dukungan tertutup vs himpunan {x : f(x) ≠ 0} di Willard.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rujukan topologi umum standar.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi editorial seluruh seri Topologi. Sumber utama: Munkres (2000), §33–§35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyangka Z(f) = f⁻¹({0}) dan himpunan {x : f(x) ≠ 0} memiliki definisi sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum dalam Lemma Urysohn dan Teorema Tietze</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkatalogkan miskonsepsi teknis paling sering terjadi saat menggunakan Urysohn dan Tietze, beserta diagnosis dan contoh tandingan pembetulnya. Rujukan utama bab: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <details>
  <summary><h3>A. Salah menganggap A dan B cukup saling asing tanpa tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12A adalah Salah menganggap A dan B cukup saling asing tanpa tertutup dalam kerangka kesalahan umum dalam lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi dan memperbaiki bukti yang lupa memverifikasi ketertutupan A atau B.</p>
  <h4>Poin bahasan</h4><p>Syarat perlu cl(A) ∩ cl(B) = ∅; contoh A = (0, 1), B = [1, 2] di ℝ; koreksi dengan mengganti himpunan oleh penutupnya jika memungkinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>A ∩ B = ∅ tidak menjamin cl(A) ∩ cl(B) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek definisi himpunan A dan B di dalam soal. 2. Hitung atau periksa cl(A) dan cl(B). 3. Bila A tidak tertutup, periksa apakah cl(A) ∩ cl(B) = ∅; jika ya, terapkan Urysohn pada pasangan penutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ, f(x) = 0 di (0, 1) dan f(x) = 1 di [1, 2] kontradiktif dengan kekontinuan di x = 1. Latihan: perbaiki kesalahan bukti yang memisahkan ℚ dan ℝ \ ℚ dengan Lemma Urysohn.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fungsi kontinu; tidak membahas fungsi indikator terukur.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan paling fatal pada Bab 2–3. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua himpunan yang saling asing di ruang metrik selalu memiliki jarak positif d(A, B) lebih dari 0.</p>
  </details>
  <details>
  <summary><h3>B. Mengharapkan f⁻¹({0}) = A dari Lemma Urysohn standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12B adalah Mengharapkan f⁻¹({0}) = A dari Lemma Urysohn standar dalam kerangka kesalahan umum dalam lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi klaim tak berdasar bahwa fungsi Urysohn otomatis bernilai positif ketat di luar A.</p>
  <h4>Poin bahasan</h4><p>Perbedaan f(A) ⊆ {0} vs f⁻¹({0}) = A; contoh ruang [0, ω₁] dengan A = {ω₁} yang tertutup tetapi bukan G_δ.</p>
  <h4>Definisi &amp; notasi</h4><p>Normal saja ⇒ f(A) ⊆ {0}; T₆ (atau A tertutup G_δ) ⇒ f⁻¹({0}) = A.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika bukti lanjutan membagi dengan f(x) di luar A, berhenti dan periksa apakah A berupa G_δ tertutup. 2. Bila tidak, ganti argumen dengan himpunan terbuka V = f⁻¹([0, 1/2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, ω₁], setiap fungsi kontinu f: [0, ω₁] → ℝ konstan pada suatu ekor [α, ω₁], sehingga {ω₁} tidak mungkin menjadi f⁻¹({0}). Latihan: beri contoh pada ℝ di mana suatu fungsi pemisah antara {0} dan {2} juga bernilai 0 pada [−1, 1].</p>
  <h4>Batas Cakupan</h4><p>Merujuk Bab 3D untuk bukti versi kuat.</p>
  <h4>Keterkaitan</h4><p>Menghindari pembagian oleh nol terselubung pada konstruksi fungsi penanda. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'pilih f dengan f(x) = 0 hanya di A' tanpa membuktikan X normal sempurna.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan titik batas ±1 saat memperluas f: A → ℝ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12C adalah Mengabaikan titik batas ±1 saat memperluas f: A → ℝ dalam kerangka kesalahan umum dalam lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menemukan cacat dalam bukti Tietze ℝ yang langsung menerapkan φ⁻¹ ∘ h tanpa mengalikan dengan fungsi pemisah ψ.</p>
  <h4>Poin bahasan</h4><p>Potensi ledakan φ⁻¹(±1) = ±∞; fungsi tertutup D = h⁻¹({−1, 1}); cara meredam D menjadi 0 sambil mempertahankan A pada 1.</p>
  <h4>Definisi &amp; notasi</h4><p>h(X) ⊆ [−1, 1] tidak menjamin h(X) ⊆ (−1, 1); wajib g = φ⁻¹(ψ·h) dengan ψ(A)={1}, ψ(D)={0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah h hasil Tietze terbatas bisa menyentuh nilai ekstrem −1 atau +1. 2. Tunjukkan D tertutup dan A ∩ D = ∅. 3. Pastikan faktor peredam ψ menjaga ψ(x)·h(x) strictly di dalam (−1, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika f(0) = 0, perluasan h(x) = x pada [−1, 1] menyentuh ±1 sehingga tan((π/2)h(x)) tak terdefinisi di ±1. Latihan: tuliskan koreksi eksplisit menggunakan ψ(x) = 1 − |x|.</p>
  <h4>Batas Cakupan</h4><p>Khusus pembuktian Tietze kodomain terbuka (−1, 1) dan ℝ.</p>
  <h4>Keterkaitan</h4><p>Menguatkan penguasaan Bab 5D. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena f(A) ⊆ (−1, 1), maka perluasan Tietze h otomatis hanya mengambil nilai di (−1, 1).</p>
  </details>
  <details>
  <summary><h3>D. Salah menerapkan Tietze pada ruang atau kodomain yang tidak memenuhi syarat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12D adalah Salah menerapkan Tietze pada ruang atau kodomain yang tidak memenuhi syarat dalam kerangka kesalahan umum dalam lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi argumen yang memakai Tietze pada ruang T₃½ tak normal atau kodomain lingkaran S¹.</p>
  <h4>Poin bahasan</h4><p>Dua jenis pelanggaran: domain X gagal normal (misal papan Tychonoff), atau kodomain Y bukan selang/ℝⁿ (misal S¹, ℚ, atau himpunan diskrit {0, 1}).</p>
  <h4>Definisi &amp; notasi</h4><p>Gagal domain: X = ℝ_l²; Gagal kodomain: f = id: S¹ → S¹ ke D².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa selalu kedua sisi f: A → Y. 2. Pastikan X normal dan A tertutup. 3. Pastikan Y homeomorfik ke [a, b], (a, b), ℝ, atau produknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperluas f: {0, 1} → ℚ dengan f(0) = 0 dan f(1) = 1 secara kontinu ke ℝ → ℚ gagal karena ℝ terhubung sehingga citra kontinu di ℚ harus berupa satu titik tunggal. Latihan: jelaskan mengapa f(0)=0, f(1)=1 dari {0, 1} ke ℚ tidak dapat diperluas kontinu ke [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema perluasan Dugundji untuk ruang Banach.</p>
  <h4>Keterkaitan</h4><p>Merangkum jebakan domain dan kodomain dalam satu tempat. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperluas fungsi bernilai bilangan bulat atau rasional secara kontinu pada domain terhubung.</p>
  </details>
  <details>
  <summary><h3>E. Kekeliruan konvergensi titik demi titik vs konvergensi seragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12E adalah Kekeliruan konvergensi titik demi titik vs konvergensi seragam dalam kerangka kesalahan umum dalam lemma urysohn dan teorema tietze. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa deret ∑ g_n pada bukti Tietze wajib diverifikasi konvergen seragam (bukan sekadar konvergen di setiap titik).</p>
  <h4>Poin bahasan</h4><p>Limit titik demi titik fungsi kontinu dapat diskontinu (contoh g_n(x) = xⁿ pada [0, 1]); uji-M Weierstrass dengan M_n = (1/3)(2/3)^{n−1}.</p>
  <h4>Definisi &amp; notasi</h4><p>sup_{x ∈ X} |g_n(x)| ≤ (1/3)(2/3)^{n−1} dan ∑ M_n = 1 kurang dari ∞ ⇒ konvergensi seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung batas supremum |g_n(x)| di seluruh X (bukan hanya di A). 2. Bandingkan dengan deret geometri konvergen. 3. Simpulkan kekontinuan jumlah deret berdasarkan teorema limit seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, 1], barisan xⁿ konvergen pointwise ke fungsi tak kontinu yang bernilai 0 di [0, 1) dan 1 di x = 1. Latihan: tunjukkan bahwa bila batas M_n hanya berupa 1/n, uji-M gagal dan perlu pembuktian lain.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada aspek analisis riil dalam bukti Tietze Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Menegaskan disiplin pembuktian analisis di dalam topologi umum. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Membuktikan konvergensi deret ∑ g_n hanya untuk x ∈ A lalu mengklaim g kontinu di seluruh X.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan terarah Lemma Urysohn</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan rangkaian soal latihan berjenjang untuk menguji pemahaman konstruksi, variasi syarat, dan penerapan langsung Lemma Urysohn. Rujukan utama bab: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Latihan konstruksi eksplisit pada ℝ dan ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13A adalah Latihan konstruksi eksplisit pada ℝ dan ℝ² dalam kerangka latihan terarah lemma urysohn. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung fungsi pemisah eksplisit untuk pasangan himpunan tertutup konkret di ℝ dan ℝ².</p>
  <h4>Poin bahasan</h4><p>Pemisahan interval tertutup, titik vs lingkaran, parabola vs sumbu-x; pengecekan batas 0, 1, dan kekontinuan di titik sambung.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan rumus d(x, A)/(d(x, A) + d(x, B)) atau fungsi sepotong-sepotong linier/kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar atau deskripsikan kedua himpunan A dan B. 2. Pastikan tertutup dan saling asing. 3. Bangun rumus f(x) eksplisit. 4. Verifikasi nilai di A, B, dan kekontinuan pada batas sambung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pisahkan sumbu-x (y = 0) dan hiperbola xy = 1 di ℝ² menggunakan f(x, y) = min(1, |xy|), yang bernilai 0 di sumbu-x dan 1 di hiperbola. Latihan: pisahkan {(x, y) : x² + y² ≤ 1} dan {(x, y) : x ≥ 2} di ℝ².</p>
  <h4>Batas Cakupan</h4><p>Latihan difokuskan pada ruang Euklides untuk membangun intuisi geometris.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 1, 2, dan 9. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan f(x, y) = min(1, |xy|) lalu lupa bahwa di sumbu-y (x=0) nilai f=0 walau tidak berada di A.</p>
  </details>
  <details>
  <summary><h3>B. Latihan penelusuran tangga diadik langkah demi langkah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13B adalah Latihan penelusuran tangga diadik langkah demi langkah dalam kerangka latihan terarah lemma urysohn. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan himpunan terbuka U_p pada tahap n = 0, 1, 2, 3 untuk pasangan A, B sederhana di ℝ.</p>
  <h4>Poin bahasan</h4><p>Pemilihan eksplisit U₀, U₁, U_{1/2}, U_{1/4}, U_{3/4}; penggambaran interval bersarang dan pengecekan cl(U_p) ⊆ U_q.</p>
  <h4>Definisi &amp; notasi</h4><p>U_p berbentuk interval terbuka (−a_p, a_p) dengan a_p naik ketat seiring p.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan A = {0} dan B = {x : |x| ≥ 1}. 2. Pilih U₁ = (−1, 1) dan U₀ = (−1/8, 1/8). 3. Sisipkan U_{1/2}, U_{1/4}, U_{3/4} secara monoton. 4. Hitung taksiran f(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila a_p = (1 + p)/2, maka cl(U_p) = [−(1+p)/2, (1+p)/2] ⊆ U_q untuk p kurang dari q. Latihan: tentukan nilai eksak fungsi f(x) = inf{p : x ∈ U_p} untuk a_p = p.</p>
  <h4>Batas Cakupan</h4><p>Hanya sampai tahap n = 3 secara eksplisit; pola induksi mengikuti Bab 2E.</p>
  <h4>Keterkaitan</h4><p>Membuat konsep infimum diadik menjadi konkret dan mudah dicek. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Memilih a_p yang hanya lemah meningkat sehingga cl(U_p) ⊆ U_q gagal di titik batas.</p>
  </details>
  <details>
  <summary><h3>C. Latihan pembuktian sifat ruang normal sempurna (T₆)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13C adalah Latihan pembuktian sifat ruang normal sempurna (T₆) dalam kerangka latihan terarah lemma urysohn. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa pada ruang T₆ setiap himpunan tertutup merupakan zero-set suatu fungsi kontinu f ∈ C(X, [0, 1]).</p>
  <h4>Poin bahasan</h4><p>Kombinasi definisi T₆ (T₄ + setiap tertutup adalah G_δ) dengan deret seragam f = ∑ 2⁻ⁿ f_n dari Bab 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>A tertutup G_δ ⇒ A = ⋂_{n=1}^∞ U_n ⇒ f(x) = ∑_{n=1}^∞ 2⁻ⁿ f_n(x) memenuhi f⁻¹({0}) = A.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan A sebagai irisan terbilang himpunan terbuka U_n. 2. Gunakan Lemma Urysohn pada A dan X \ U_n untuk membangun f_n. 3. Buktikan kekontinuan jumlah deret dan cek f(x) = 0 ⇔ x ∈ A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ dengan topologi biasa, A = [0, 1] adalah irisan terbilang U_n = (−1/n, 1 + 1/n); dengan f_n(x) = min(1, n · d(x, [0, 1])) diperoleh f(x) = ∑_{n=1}^∞ 2⁻ⁿ f_n(x) yang memenuhi f⁻¹({0}) = [0, 1]. Latihan: tunjukkan bahwa bila A dan B tertutup saling asing di T₆, ada f: X → [0, 1] dengan f⁻¹({0})=A dan f⁻¹({1})=B.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan alat Bab 2–3 tanpa teorema metrisasi.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Lemma Urysohn kuat. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menunjukkan f(x) ∈ [0, 1] untuk semua x ketika membentuk jumlah deret tak hingga.</p>
  </details>
  <details>
  <summary><h3>D. Latihan pemisahan berhingga banyak himpunan tertutup saling asing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13D adalah Latihan pemisahan berhingga banyak himpunan tertutup saling asing dalam kerangka latihan terarah lemma urysohn. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperluas Lemma Urysohn untuk memetakan k himpunan tertutup saling asing F₁, …, F_k ke nilai berbeda c₁, …, c_k.</p>
  <h4>Poin bahasan</h4><p>Penerapan berulang Lemma Urysohn pada F_j dan ⋃_{i ≠ j} F_i, atau satu pemanggilan Teorema Tietze pada ⋃ F_j.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih f_j(F_j) = {1} dan f_j(⋃_{i ≠ j} F_i) = {0}; atau gunakan Tietze pada A = ⋃ F_j dengan f|_{F_j} = c_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi gabungan berhingga himpunan tertutup tetap tertutup. 2. Definisikan f di masing-masing F_j secara konstan c_j. 3. Tunjukkan f kontinu lewat pasting lemma berhingga. 4. Perluas ke X dengan Tietze (atau rakit ∑ c_j g_j).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pisahkan 3 interval [0,1], [2,3], [4,5] ke nilai 0, 1/2, dan 1. Latihan: apakah pernyataan ini tetap berlaku untuk keluarga tak hingga terbilang himpunan tertutup saling asing di ruang normal?</p>
  <h4>Batas Cakupan</h4><p>Hanya kasus berhingga; kasus tak hingga memerlukan kondisi lokal berhingga.</p>
  <h4>Keterkaitan</h4><p>Jembatan alami antara latihan Urysohn (Bab 13) dan latihan Tietze (Bab 14). Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan f = ∑ c_j f_j tanpa menyadari bahwa f_j(x) bisa sama-sama positif di luar ⋃ F_j sehingga nilai bisa melampaui max |c_j|.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pembuktian dua lemma akibat Lemma Urysohn</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13E adalah Latihan pembuktian dua lemma akibat Lemma Urysohn dalam kerangka latihan terarah lemma urysohn. Rujukan utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan Lemma Urysohn untuk membuktikan sifat sekunder: pemisahan kuat dua himpunan tertutup dengan cl(U) ∩ cl(V) = ∅ dan eksistensi fungsi pada ruang terhubung.</p>
  <h4>Poin bahasan</h4><p>U = f⁻¹([0, 1/3)), V = f⁻¹((2/3, 1]); kardinalitas ruang T₄ terhubung dengan |X| ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>X terhubung dan T₄ dengan minimal dua titik ⇒ |X| ≥ 𝔠 (kardinalitas kontinum).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk dua himpunan tertutup saling asing A dan B di ruang normal X, bangun fungsi Urysohn f: X → [0, 1] dengan f(A) = {0} dan f(B) = {1}. 2. Definisikan U = f⁻¹([0, 1/3)) dan V = f⁻¹((2/3, 1]) sebagai himpunan terbuka yang memuat A dan B. 3. Karena f kontinu, diperoleh cl(U) ⊆ f⁻¹([0, 1/3]) dan cl(V) ⊆ f⁻¹([2/3, 1]), sehingga cl(U) ∩ cl(V) = ∅. 4. Untuk pembuktian kardinalitas |X| ≥ 𝔠 pada ruang T₄ terhubung tak trivial, rujuk alur Bab 4E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap ruang metrik terhubung tak trivial wajib tak terhitung. Latihan: buktikan tidak ada ruang T₄ terhubung dengan tepat 5 titik.</p>
  <h4>Batas Cakupan</h4><p>Memanfaatkan hasil Bab 4E tanpa mengulang konstruksi inti Bab 2.</p>
  <h4>Keterkaitan</h4><p>Melatih penggunaan Lemma Urysohn sebagai kotak hitam dalam pembuktian. Sumber utama: Munkres (2000), §33, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai sifat T₁ sehingga singleton {x} dan {y} belum terjamin tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan terarah Teorema Perluasan Tietze</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terstruktur yang melatih perhitungan tahap deret 2/3, konstruksi perluasan di ruang metrik dan non-metrik, serta pembuktian akibat Tietze. Rujukan utama bab: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <details>
  <summary><h3>A. Latihan perhitungan iterasi deret 2/3 pada fungsi konkret</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14A adalah Latihan perhitungan iterasi deret 2/3 pada fungsi konkret dalam kerangka latihan terarah teorema perluasan tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan 2–3 iterasi pertama konstruksi Munkres §35 untuk fungsi f: A → [−1, 1] konkret.</p>
  <h4>Poin bahasan</h4><p>Penentuan himpunan B_n, C_n, fungsi g_n, dan sisa f_n = f − ∑ g_k; verifikasi batas |f_n| ≤ (2/3)^n di A.</p>
  <h4>Definisi &amp; notasi</h4><p>B_n = {x ∈ A : f_{n−1}(x) ≤ −(1/3)(2/3)^{n−1}}, C_n = {x ∈ A : f_{n−1}(x) ≥ (1/3)(2/3)^{n−1}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan A = [−1, 0] ∪ [1, 2] dengan f(x) = −1 di [−1, 0] dan f(x) = 1 di [1, 2]. 2. Hitung B₁, C₁ dan bangun g₁ linier di (0, 1). 3. Hitung sisa f₁ pada A dan lanjutkan ke g₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada langkah pertama, g₁ bernilai −1/3 di [−1, 0], 1/3 di [1, 2], dan linier (2/3)x − 1/3 di [0, 1]. Latihan: hitung g₂ dan g₃ serta tunjukkan bahwa di [−1, 0] jumlah parsial menuju −1 secara geometris.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada 3 suku pertama untuk memperjelas mekanisme reduksi sisa.</p>
  <h4>Keterkaitan</h4><p>Mengonkretkan bukti abstrak Bab 5B–5C. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas ±1/3 pada langkah kedua alih-alih ±(1/3)(2/3) = ±2/9.</p>
  </details>
  <details>
  <summary><h3>B. Latihan perluasan fungsi pada ruang hasil kali dan kubus [0, 1]²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14B adalah Latihan perluasan fungsi pada ruang hasil kali dan kubus [0, 1]² dalam kerangka latihan terarah teorema perluasan tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperluas fungsi kontinu dari batas persegi ∂([0, 1]²) atau garis diagonal ke seluruh persegi [0, 1]².</p>
  <h4>Poin bahasan</h4><p>Penggunaan koordinat atau rumus eksplisit; pengecekan kompatibilitas di empat sudut persegi; hubungan dengan retraksi.</p>
  <h4>Definisi &amp; notasi</h4><p>f: ∂([0, 1]²) → ℝ selalu dapat diperluas kontinu ke g: [0, 1]² → ℝ (bahkan harmonik dalam teori PDE).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa nilai f di empat sudut (0,0), (1,0), (0,1), (1,1). 2. Perluas secara bilinear untuk menangani sudut. 3. Gunakan formula jarak atau konstruksi interpolasi linier pada ruas sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f = 0 di tiga sisi dan f(x, 1) = sin(πx) di sisi atas, g(x, y) = y·sin(πx) adalah perluasan halus di [0, 1]². Latihan: perluas fungsi f(x, x) = x² dari diagonal Δ ⊆ [0, 1]² ke seluruh persegi dengan menjaga citra di [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solusi persamaan Laplace Dirichlet secara analitik.</p>
  <h4>Keterkaitan</h4><p>Melatih intuisi perluasan pada domain berdimensi dua. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Mengira perluasan bilinear selalu berhasil tanpa mencocokkan nilai di keempat sudut.</p>
  </details>
  <details>
  <summary><h3>C. Latihan pembuktian perluasan fungsi bernilai kompleks f: A → ℂ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14C adalah Latihan pembuktian perluasan fungsi bernilai kompleks f: A → ℂ dalam kerangka latihan terarah teorema perluasan tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan Teorema Tietze versi kompleks dengan menjaga atau tanpa menjaga modulus |g(x)| ≤ r.</p>
  <h4>Poin bahasan</h4><p>Pemisahan bagian riil dan imajiner u = Re(f), v = Im(f); efek pemotongan kotak vs proyeksi radial cakram tertutup {|z| ≤ r}.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f: A → ℂ dengan |f(x)| ≤ r, perluas u, v ke g₀ = ũ + i ṽ lalu g(x) = g₀(x) bila |g₀(x)| ≤ r dan g(x) = r · g₀(x)/|g₀(x)| bila |g₀(x)| lebih dari r.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perluas Re(f) dan Im(f) secara terpisah memakai Tietze riil. 2. Amati bahwa |g₀(x)| bisa mencapai √2·r di sudut kotak. 3. Proyeksi balik ke cakram tertutup {z ∈ ℂ : |z| ≤ r} yang kontinu dan tetap menjaga titik A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {0, 1} dengan f(0) = r dan f(1) = ir, perluasan komponen linear u(x) = r(1 − x), v(x) = rx memberi |g₀(1/2)| = r/√2 ≤ r; namun jika dipilih perluasan komponen kontinu lain yang memenuhi (u(1/2), v(1/2)) = (r, r), maka |g₀(1/2)| = √2·r > r sehingga keluar dari cakram |z| ≤ r dan memerlukan proyeksi radial. Latihan: buktikan bahwa pemetaan proyeksi radial ke cakram tertutup adalah kontinu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan holomorfik (yang umumnya mustahil).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh nyata mengapa menjaga batas ||g||_∞ memerlukan sedikit trik tambahan di ℂ. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperluas Re(f) dan Im(f) dengan batas [−r, r] otomatis menjamin |g(x)| ≤ r.</p>
  </details>
  <details>
  <summary><h3>D. Latihan identifikasi perluasan yang gagal dan perbaikannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14D adalah Latihan identifikasi perluasan yang gagal dan perbaikannya dalam kerangka latihan terarah teorema perluasan tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis contoh perluasan yang gagal karena syarat tertutup, kodomain, atau normalitas dilanggar.</p>
  <h4>Poin bahasan</h4><p>Analisis kasus: f(x) = 1/x di (0, 1]; f: S¹ → S¹ ke D²; f: A → (0, 1) dengan A tertutup dan nilai menuju batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa apakah perluasan mungkin ada untuk f: A → ℝ jika A = {1/n : n ∈ ℕ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah domain A tertutup di X. 2. Jika tidak, periksa apakah lim f ada di titik limit cl(A) \ A. 3. Jika batas ada dan konsisten, perluas dulu ke cl(A) lalu pakai Tietze.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ, A = {1/n : n ∈ ℕ} tidak tertutup karena 0 ∈ cl(A); f(1/n) = 1/n dapat diperluas ke 0 dengan nilai 0, lalu diperluas ke ℝ, sedangkan f(1/n) = (−1)ⁿ tidak dapat diperluas. Latihan: selesaikan kasus f(1/n) = sin(n).</p>
  <h4>Batas Cakupan</h4><p>Memanfaatkan kriteria batas kontinu untuk domain metrik.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6 dan Bab 12 dalam bentuk latihan. Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Menolak kemungkinan perluasan begitu melihat A tidak tertutup tanpa mengecek titik limitnya.</p>
  </details>
  <details>
  <summary><h3>E. Latihan penggunaan Tietze untuk membuktikan teorema lain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14E adalah Latihan penggunaan Tietze untuk membuktikan teorema lain dalam kerangka latihan terarah teorema perluasan tietze. Rujukan utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai Teorema Tietze sebagai langkah kunci untuk membuktikan eksistensi perluasan ke kubus dan sifat retraksi.</p>
  <h4>Poin bahasan</h4><p>Bukti retraksi bola tertutup Dⁿ; bukti setiap himpunan tertutup di ruang normal memiliki fungsi kontinu penentu (jika T₆).</p>
  <h4>Definisi &amp; notasi</h4><p>X normal, A tertutup, f: A → Dⁿ kontinu ⇒ ∃ g: X → Dⁿ kontinu dengan g|_A = f.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi Dⁿ homeomorfik dengan [0, 1]ⁿ (atau gunakan proyeksi radial seperti subbab C). 2. Perluas komponen demi komponen ke ℝⁿ. 3. Proyeksikan kembali ke Dⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perluas f: S¹ → D² dengan f(x, y) = (x/2, y/2) dari lingkaran satuan S¹ ke bidang ℝ² menggunakan Tietze per komponen, lalu terapkan proyeksi radial p(z) = z / max(1, |z|) sehingga citra perluasan tetap berada di cakram tertutup D². Latihan: buktikan bahwa ruang kompak Hausdorff X dengan subruang tertutup A memungkinkan perluasan C(A, ℂ) → C(X, ℂ).</p>
  <h4>Batas Cakupan</h4><p>Hanya memanfaatkan alat Bab 5–7.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian latihan inti Bab 13–14 sebelum masuk ke aplikasi cerita (Bab 15–18). Sumber utama: Munkres (2000), §35, ISBN 0-13-181629-2; Engelking (1989), §2.1, ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa perluasan f: A → Dⁿ tidak otomatis mempertahankan norma Euklides tanpa proyeksi radial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita: menyusun fungsi penanda halus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pemodelan masalah kontekstual menggunakan konstruksi fungsi penanda (bump function) dan pemisah halus secara operasional di ruang Euklides dan ruang normal. Rujukan utama bab: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Konteks pemodelan: zona transisi sinyal dan suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15A adalah Konteks pemodelan: zona transisi sinyal dan suhu dalam kerangka soal cerita: menyusun fungsi penanda halus. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan masalah zona aman dan zona larang dalam bidang teknik/fisika menjadi pasangan himpunan tertutup A, B.</p>
  <h4>Poin bahasan</h4><p>Pemodelan daerah inti A (nilai bobot 1), zona larang X \ U (nilai bobot 0), dan sabuk transisi kontinu U \ A.</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) = 1 pada zona inti A, f(x) = 0 di luar zona pengaruh U, dan 0 ≤ f(x) ≤ 1 pada sabuk transisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan batas zona inti A sebagai himpunan tertutup. 2. Pastikan zona luar B = X \ U tertutup dan saling asing dengan A. 3. Pilih lebar sabuk transisi δ = d(A, B) lebih dari 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengendali suhu pelat 2D, inti A adalah cakram jari-jari 1 cm dan zona larang B adalah daerah di luar jari-jari 2 cm; lebar sabuk transisi δ = 1 cm. Latihan: rancang zona A dan B untuk koridor persegi panjang selebar 4 m dengan margin keamanan 0,5 m.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi kontinu C⁰; kehalusan C^∞ disinggung sebagai catatan pengayaan di subbab E.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan fungsi penanda Bab 4A dalam skenario nyata. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan zona inti sebagai himpunan terbuka sehingga nilai 1 tidak tercapai pada batasnya.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi fungsi transisi linier dan kubik pada sabuk metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15B adalah Konstruksi fungsi transisi linier dan kubik pada sabuk metrik dalam kerangka soal cerita: menyusun fungsi penanda halus. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis rumus eksplisit fungsi penanda yang bernilai 1 di r ≤ r₁ dan 0 di r ≥ r₂.</p>
  <h4>Poin bahasan</h4><p>Fungsi ramp linier ψ_lin(r); fungsi kubik Hermite (smoothstep) 3t² − 2t³ untuk t ∈ [0, 1] yang memiliki turunan nol di kedua ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>t = clamp((r₂ − r) / (r₂ − r₁), 0, 1); ψ_lin = t; ψ_smooth = 3t² − 2t³.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak r = d(x, A) atau jarak radial ||x||. 2. Normalisasi ke parameter t ∈ [0, 1] dengan t = 1 di A dan t = 0 di B. 3. Terapkan fungsi interpolasi linier atau smoothstep.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk r₁ = 1, r₂ = 3, pada r = 2 diperoleh t = 1/2 sehingga ψ_lin = 0,5 dan ψ_smooth = 3(1/4) − 2(1/8) = 0,5 dengan kemiringan maksimal −0,75. Latihan: buktikan turunan ψ_smooth bernilai 0 pada t = 0 dan t = 1.</p>
  <h4>Batas Cakupan</h4><p>Memanfaatkan sifat ruang metrik ℝⁿ.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan transisi alami dari fungsi Urysohn kontinu ke fungsi halus C¹. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Salah menukar r₁ dan r₂ pada rumus t sehingga fungsi bernilai 0 di zona inti.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan beberapa zona penanda dengan operasi max/min</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15C adalah Menggabungkan beberapa zona penanda dengan operasi max/min dalam kerangka soal cerita: menyusun fungsi penanda halus. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang fungsi penanda gabungan untuk daerah berbentuk kompleks (misal huruf L atau dua pulau terpisah).</p>
  <h4>Poin bahasan</h4><p>Gabungan A = A₁ ∪ A₂ memakai f = max(f₁, f₂); irisan A = A₁ ∩ A₂ memakai f = min(f₁, f₂) atau f₁ · f₂.</p>
  <h4>Definisi &amp; notasi</h4><p>supp(f₁ · f₂) ⊆ supp(f₁) ∩ supp(f₂); supp(max(f₁, f₂)) = supp(f₁) ∪ supp(f₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pecah daerah target menjadi bentuk sederhana (cakram, persegi panjang). 2. Bangun fungsi penanda f_i untuk masing-masing bagian. 3. Gabungkan dengan max (untuk union) atau perkalian (untuk irisan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk dua pulau cakram terpisah dengan jari-jari 1 di (0,0) dan (5,0), f = max(f₁, f₂) tetap bernilai 1 di kedua pulau dan 0 di luar jari-jari 2 masing-masing. Latihan: susun fungsi penanda untuk daerah berbentuk cincin (annulus) 1 ≤ r ≤ 3.</p>
  <h4>Batas Cakupan</h4><p>Operasi max/min menjaga kekontinuan C⁰ (tidak selalu C¹ di tempat kurva bertemu).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sifat aljabar sederhana dari fungsi penanda Urysohn. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan f₁ + f₂ untuk dua zona yang beririsan sehingga nilai fungsi melampaui 1.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi dukungan tertutup dan sifat pembatasan nilai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15D adalah Verifikasi dukungan tertutup dan sifat pembatasan nilai dalam kerangka soal cerita: menyusun fungsi penanda halus. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara formal bahwa fungsi penanda hasil desain memiliki dukungan tertutup kompak dan bernilai di [0, 1].</p>
  <h4>Poin bahasan</h4><p>Pengecekan {x : f(x) ≠ 0} ⊆ U; pengambilan penutup untuk supp(f); verifikasi f(A) = {1} dan f(X \ U) = {0}.</p>
  <h4>Definisi &amp; notasi</h4><p>0 ≤ f(x) ≤ 1 ∀x; supp(f) = cl({x : f(x) ≠ 0}) ⊆ cl(V) ⊆ U.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek batas bawah dan atas pada setiap potongan rumus. 2. Pastikan transisi menyentuh 0 secara tepat sebelum batas luar U. 3. Nyatakan himpunan kompak yang memuat supp(f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi transisi Gaussian e^{−r²} bernilai positif di seluruh ℝⁿ sehingga dukungannya tidak kompak, berbeda dari fungsi penanda Urysohn. Latihan: modifikasi fungsi f(x) = max(0, 1 − |x|) agar bernilai 1 pada [−1, 1] dan supp(f) = [−2, 2].</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada ruang Hausdorff kompak lokal seperti ℝⁿ.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan fungsi peluruh (Gaussian) dari fungsi berdukungan kompak. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyebut fungsi Gaussian sebagai fungsi penanda berdukungan kompak padahal f(x) lebih dari 0 untuk semua x.</p>
  </details>
  <details>
  <summary><h3>E. Catatan pengayaan: fungsi penanda C^∞ (standar analisis)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15E adalah Catatan pengayaan: fungsi penanda C^∞ (standar analisis) dalam kerangka soal cerita: menyusun fungsi penanda halus. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenal rumus klasik fungsi mulus tak hingga ρ(t) = exp(−1/t) untuk t lebih dari 0 dan 0 untuk t ≤ 0 sebagai versi C^∞ dari fungsi penanda.</p>
  <h4>Poin bahasan</h4><p>Kontras fungsi Urysohn C⁰ vs fungsi bump C^∞; peran penting dalam teori distribusi dan manifold diferensial.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ(t) = e^{−1/t} (t lebih dari 0), ρ(t) = 0 (t ≤ 0); φ(x) = ρ(x − a) / (ρ(x − a) + ρ(b − x)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi bahwa ρ mulus (C^∞) dengan semua turunan di 0 bernilai 0. 2. Bentuk transisi φ pada [a, b] yang bernilai 0 untuk x ≤ a dan 1 untuk x ≥ b. 3. Simpulkan bahwa ruang ℝⁿ memiliki pemisah C^∞, bukan sekadar C⁰.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk a = 0, b = 1, pada x = 1/2 diperoleh φ(1/2) = 1/2 secara simetris. Latihan: susun fungsi bump C^∞ yang bernilai 1 di [−1, 1] dan 0 di luar (−2, 2) dari fungsi φ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan limit turunan ke-n dari e^{−1/t} secara penuh; dirujuk ke kalkulus lanjut/analisis riil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan jembatan menuju analisis diferensial. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua ruang normal abstrak memiliki versi C^∞ (padahal konsep turunan hanya ada di manifold diferensial).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir nilai dan kekakuan fungsi pemisah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji perilaku kuantitatif fungsi pemisah Urysohn dan perluasan Tietze: rentang nilai mungkin, ketaksamaan Lipschitz, serta kestabilan terhadap galat numerik. Rujukan utama bab: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Batas gradien minimum pada ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16A adalah Batas gradien minimum pada ruang metrik dalam kerangka menaksir nilai dan kekakuan fungsi pemisah. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung batas bawah konstanta Lipschitz bagi setiap fungsi pemisah antara A dan B dengan jarak d(A, B) = δ.</p>
  <h4>Poin bahasan</h4><p>Hubungan |f(a) − f(b)| = 1 ≤ L · d(a, b); pengambilan infimum atas a ∈ A, b ∈ B; optimalitas L_min = 1 / δ.</p>
  <h4>Definisi &amp; notasi</h4><p>f(A) ⊆ {0}, f(B) ⊆ {1}, dan f adalah L-Lipschitz ⇒ L ≥ 1 / d(A, B).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak d(A, B) = inf{d(a, b) : a ∈ A, b ∈ B}. 2. Dari ketaksamaan 1 = |f(a) − f(b)| ≤ L·d(a, b), peroleh L ≥ 1/d(a, b). 3. Ambil supremum di kanan untuk memperoleh L ≥ 1/d(A, B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = [0, 1] dan B = [3, 5], d(A, B) = 2 sehingga tak ada fungsi pemisah yang bisa lebih landai daripada L = 1/2. Latihan: tunjukkan bahwa fungsi f(x) = min(1, d(x, A)/δ) tepat mencapai konstanta Lipschitz optimal 1/δ.</p>
  <h4>Batas Cakupan</h4><p>Khusus pada ruang metrik dengan d(A, B) lebih dari 0.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan koneksi optimalitas antara jarak geometris dan kecuraman fungsi Urysohn. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi d(x, A)/(d(x, A)+d(x, B)) selalu memiliki konstanta Lipschitz minimal 1/δ.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir nilai f(x) dari posisi relatif terhadap keluarga terbuka U_p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16B adalah Menaksir nilai f(x) dari posisi relatif terhadap keluarga terbuka U_p dalam kerangka menaksir nilai dan kekakuan fungsi pemisah. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memberikan interval taksiran [p_bawah, p_atas] bagi f(x) berdasarkan keanggotaan x pada rantai diadik U_p.</p>
  <h4>Poin bahasan</h4><p>Jika x ∈ U_q \ cl(U_p) dengan p kurang dari q, maka p ≤ f(x) ≤ q; lebar taksiran menyusut sebagai 1/2ⁿ pada tahap ke-n.</p>
  <h4>Definisi &amp; notasi</h4><p>x ∈ U_q ⇒ f(x) ≤ q; x ∉ U_p ⇒ f(x) ≥ p; jadi x ∈ U_q \ U_p ⇒ p ≤ f(x) ≤ q.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari indeks diadik terbesar p dengan x ∉ U_p. 2. Cari indeks diadik terkecil q dengan x ∈ U_q. 3. Simpulkan f(x) ∈ [p, q] dengan lebar galat paling besar 2⁻ⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tahap n=3 (kelipatan 1/8), bila x ∈ U_{5/8} \ U_{4/8}, maka 0,5 ≤ f(x) ≤ 0,625. Latihan: berapa tahap n diperlukan agar nilai f(x) dapat ditaksir dengan ketelitian 10⁻³?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk konstruksi infimum tangga diadik Bab 2E.</p>
  <h4>Keterkaitan</h4><p>Memberi tafsiran algoritmik pada konstruksi abstrak Lemma Urysohn. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menulis ketaksamaan ketat p kurang dari f(x) kurang dari q padahal infimum bisa tercapai tepat di titik ujung.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir galat aproksimasi deret Tietze setelah n suku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16C adalah Menaksir galat aproksimasi deret Tietze setelah n suku dalam kerangka menaksir nilai dan kekakuan fungsi pemisah. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jumlah suku n minimum agar jumlah parsial S_n = ∑_{k=1}^n g_k mendekati f di A dengan toleransi ε.</p>
  <h4>Poin bahasan</h4><p>Batas galat seragam |f(x) − S_n(x)| ≤ r · (2/3)^n di A; penurunan rumus logaritmik untuk n.</p>
  <h4>Definisi &amp; notasi</h4><p>r · (2/3)^n kurang dari ε ⇔ n lebih dari ln(r/ε) / ln(3/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi batas awal r = sup_{x ∈ A} |f(x)| dan toleransi ε lebih dari 0. 2. Gunakan rumus galat geometris r·(2/3)^n. 3. Selesaikan untuk n memakai logaritma lalu bulatkan ke atas (ceiling).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk r = 10 dan ε = 0,01, diperoleh ln(1000)/ln(1,5) ≈ 6,9078/0,4055 ≈ 17,04, sehingga dibutuhkan minimal n = 18 suku. Latihan: hitung n minimum bila r = 1 dan ε = 10⁻⁶.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan rasio 2/3 standar Munkres; rasio lain dapat dianalisis serupa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5C dengan analisis numerik elementer. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembulatan ke bawah alih-alih ceiling sehingga galat sedikit melewati toleransi ε.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan nilai f(x) terhadap gangguan kecil pada A atau B</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16D adalah Perubahan nilai f(x) terhadap gangguan kecil pada A atau B dalam kerangka menaksir nilai dan kekakuan fungsi pemisah. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kepekaan fungsi jarak d(x, A) terhadap gangguan Hausdorff d_H(A, A') pada himpunan asal.</p>
  <h4>Poin bahasan</h4><p>Definisi jarak Hausdorff d_H(A, A') untuk himpunan kompak; ketaksamaan |d(x, A) − d(x, A')| ≤ d_H(A, A').</p>
  <h4>Definisi &amp; notasi</h4><p>∀ x ∈ X, |d(x, A) − d(x, A')| ≤ d_H(A, A').</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk setiap a ∈ A, terdapat a' ∈ A' dengan d(a, a') ≤ d_H(A, A'). 2. Terapkan ketaksamaan segitiga d(x, A') ≤ d(x, a) + d_H(A, A'). 3. Ambil infimum atas a ∈ A dan tukar peran A, A'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila cakram A digeser sejauh 0,01 satuan menjadi A', maka nilai d(x, A) berubah paling besar 0,01 di setiap titik x. Latihan: taksir perubahan fungsi pemisah d(x,A)/(d(x,A)+d(x,B)) bila kedua himpunan terpisah sejauh δ = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori stabilitas metrik Gromov–Hausdorff.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kestabilan kuantitatif rumus Urysohn metrik Bab 9B. Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jarak Hausdorff selalu terhingga untuk himpunan tak terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan laju konvergensi dan kompleksitas konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16E adalah Ringkasan perbandingan laju konvergensi dan kompleksitas konstruksi dalam kerangka menaksir nilai dan kekakuan fungsi pemisah. Rujukan utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum perbandingan praktis konstruksi diadik Urysohn (galat 1/2ⁿ), deret Tietze (galat (2/3)ⁿ), dan rumus eksplisit metrik (galat 0).</p>
  <h4>Poin bahasan</h4><p>Perbandingan basis logaritma: log₂ vs log_{3/2}; biaya evaluasi langsung d(x, A).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju Urysohn diadik: (1/2)ⁿ; Laju Tietze Munkres: (2/3)ⁿ; Eksplisit metrik: evaluasi satu langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan berapa tahap yang dibutuhkan untuk mencapai ketelitian 10⁻³: Urysohn ≈ 10 tahap, Tietze ≈ 18 tahap. 2. Jelaskan mengapa rasio 2/3 sedikit lebih lambat dari 1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan 20 iterasi, (1/2)²⁰ ≈ 9,5 × 10⁻⁷ sementara (2/3)²⁰ ≈ 3,0 × 10⁻⁴. Latihan: hitung perbandingan rasio tahap untuk ketelitian 10⁻⁶.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas atas teoretis yang diberikan pembuktian standar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi numerik sebelum masuk ke partisi kesatuan (Bab 17). Sumber utama: Munkres (2000), §33 &amp; §35, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah tahap yang sama selalu memberi galat sama antara Urysohn dan Tietze.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Lemma Urysohn dan partisi kesatuan (partition of unity)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana fungsi penanda Urysohn dirakit menjadi partisi kesatuan kontinu pada ruang kompak Hausdorff maupun ruang parakompak. Rujukan utama bab: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Definisi partisi kesatuan tersubordinasi pada liputan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17A adalah Definisi partisi kesatuan tersubordinasi pada liputan terbuka dalam kerangka lemma urysohn dan partisi kesatuan (partition of unity). Rujukan utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan tiga aksioma partisi kesatuan: non-negatif, jumlah titik demi titik sama dengan 1, dan dukungan termuat di elemen liputan.</p>
  <h4>Poin bahasan</h4><p>Liputan terbuka {U_α}; keluarga fungsi kontinu {φ_α: X → [0, 1]}; kondisi lokal berhingga pada dukungan supp(φ_α); syarat supp(φ_α) ⊆ U_α.</p>
  <h4>Definisi &amp; notasi</h4><p>∀ x ∈ X, ∑_α φ_α(x) = 1, 0 ≤ φ_α(x) ≤ 1, dan supp(φ_α) ⊆ U_α (terkadang hanya menuntut {x : φ_α(x) ≠ 0} ⊆ U_α).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek rentang nilai tiap φ_α di [0, 1]. 2. Verifikasi setiap titik memiliki persekitaran yang hanya memotong berhingga banyak dukungan (untuk menjamin jumlah terdefinisi dan kontinu). 3. Cek inklusi dukungan di dalam U_α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada S¹, dua busur terbuka saling tumpang tindih dengan φ₁(θ) = cos²(θ/2) dan φ₂(θ) = sin²(θ/2) membentuk partisi kesatuan berhingga. Latihan: periksa apakah {φ_n} dengan φ_n(x) = max(0, 1 − |x − n|) membentuk partisi kesatuan di ℝ.</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar liputan berhingga (kompak) dulu; liputan lokal berhingga dibahas di subbab D.</p>
  <h4>Keterkaitan</h4><p>Merupakan aplikasi besar pertama fungsi penanda Bab 4A. Sumber utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat lokal berhingga saat mendefinisikan ∑_α φ_α(x) untuk liputan tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Lemma penyusutan liputan terbuka berhingga di ruang normal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17B adalah Lemma penyusutan liputan terbuka berhingga di ruang normal dalam kerangka lemma urysohn dan partisi kesatuan (partition of unity). Rujukan utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan shrinking lemma untuk liputan terbuka berhingga {U₁, …, U_n} pada ruang normal.</p>
  <h4>Poin bahasan</h4><p>Penyusutan satu per satu dari U_k ke V_k dengan cl(V_k) ⊆ U_k sambil tetap meliput seluruh X; penerapan sifat penyusutan Bab 1C.</p>
  <h4>Definisi &amp; notasi</h4><p>X normal, X = ⋃_{k=1}^n U_k (U_k terbuka) ⇒ ∃ V₁, …, V_n terbuka dengan cl(V_k) ⊆ U_k dan X = ⋃_{k=1}^n V_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada langkah k, definisikan himpunan tertutup A_k = X \ (V₁ ∪ … ∪ V_{k−1} ∪ U_{k+1} ∪ … ∪ U_n). 2. Periksa A_k ⊆ U_k. 3. Terapkan karakterisasi normalitas Bab 1C untuk memilih V_k dengan A_k ⊆ V_k ⊆ cl(V_k) ⊆ U_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, 2] dengan U₁ = [0, 6/5) dan U₂ = (4/5, 2], pilih V₁ = [0, 11/10) dan V₂ = (9/10, 2]. Latihan: tunjukkan mengapa induksi sederhana ini gagal secara langsung jika liputan tak berhingga tanpa parakompaksi.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk liputan berhingga (Munkres §36).</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah awal wajib sebelum memanggil Lemma Urysohn pada partisi kesatuan. Sumber utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyusutkan tiap U_k secara terpisah tanpa memeriksa apakah gabungan V_k masih menutupi seluruh X.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi partisi kesatuan berhingga pada ruang normal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17C adalah Konstruksi partisi kesatuan berhingga pada ruang normal dalam kerangka lemma urysohn dan partisi kesatuan (partition of unity). Rujukan utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merakit fungsi penanda Urysohn menjadi partisi kesatuan berhingga menggunakan normalisasi pembagian dengan ∑ ψ_k.</p>
  <h4>Poin bahasan</h4><p>Penggunaan dua kali penyusutan cl(W_k) ⊆ V_k ⊆ cl(V_k) ⊆ U_k; fungsi ψ_k bernilai 1 di cl(W_k) dan 0 di X \ V_k; definisi φ_k = ψ_k / ∑ ψ_j.</p>
  <h4>Definisi &amp; notasi</h4><p>∑_{j=1}^n ψ_j(x) ≥ 1 untuk semua x ∈ X karena {W_k} meliput X; φ_k(x) = ψ_k(x) / ∑_{j=1}^n ψ_j(x) kontinu dan supp(φ_k) ⊆ cl(V_k) ⊆ U_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susutkan {U_k} menjadi {V_k} lalu susutkan lagi {V_k} menjadi {W_k}. 2. Bangun ψ_k via Lemma Urysohn pada cl(W_k) dan X \ V_k. 3. Verifikasi ∑ ψ_j ≥ 1 sehingga pembagian aman. 4. Cek ∑ φ_k = 1 dan supp(φ_k) ⊆ U_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, 2] dengan V₁ = [0, 1,1), V₂ = (0,9, 2], bangun ψ₁ dan ψ₂ linier sehingga jumlah ψ₁ + ψ₂ selalu di antara 1 dan 2. Latihan: tunjukkan bahwa bila salah satu langkah penyusutan dilewati, supp(φ_k) ⊆ U_k bisa gagal.</p>
  <h4>Batas Cakupan</h4><p>Versi Munkres Teorema 36.1 (khusus liputan berhingga).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 1C, 2, 4A, dan 17B dalam satu pembuktian lengkap. Sumber utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi ψ_k / ∑ ψ_j tanpa membuktikan terlebih dahulu bahwa penyebut ∑ ψ_j tidak pernah bernilai 0.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan ke ruang parakompak dan liputan lokal berhingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17D adalah Perluasan ke ruang parakompak dan liputan lokal berhingga dalam kerangka lemma urysohn dan partisi kesatuan (partition of unity). Rujukan utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami bagaimana konsep parakompaksi memperluas partisi kesatuan berhingga ke liputan tak hingga lokal berhingga.</p>
  <h4>Poin bahasan</h4><p>Definisi penghalusan lokal berhingga (locally finite refinement); kenyataan bahwa setiap ruang metrik parakompak (Teorema Stone); jaminan jumlah ∑_α φ_α(x) lokal berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang parakompak Hausdorff bersifat normal dan memiliki partisi kesatuan tersubordinasi pada sembarang liputan terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil liputan terbuka {U_α}. 2. Ganti dengan penghalusan lokal berhingga {V_β}. 3. Terapkan versi lokal berhingga lemma penyusutan untuk membangun ψ_β. 4. Normalisasi φ_β = ψ_β / ∑ ψ_γ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada garis riil ℝ, liputan terbuka {(n − 1, n + 1) : n ∈ ℤ} sudah lokal berhingga sehingga memungkinkan partisi kesatuan gigi gergaji φ_n(x) = max(0, 1 − |x − n|). Latihan: verifikasi bahwa pada setiap titik x ∈ ℝ paling banyak 2 suku φ_n(x) yang tak nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan Teorema Stone bahwa setiap ruang metrik parakompak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 16 dengan topologi manifold dan teori integral. Sumber utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penjumlahan tak hingga ∑ φ_α(x) membutuhkan deret konvergen Weierstrass padahal sebenarnya berupa jumlah berhingga lokal.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi partisi kesatuan: menempelkan fungsi dan metrik lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17E adalah Aplikasi partisi kesatuan: menempelkan fungsi dan metrik lokal dalam kerangka lemma urysohn dan partisi kesatuan (partition of unity). Rujukan utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai partisi kesatuan untuk menambal data lokal f_k: U_k → ℝ menjadi satu fungsi global f: X → ℝ.</p>
  <h4>Poin bahasan</h4><p>Formula rata-rata lokal f(x) = ∑_k φ_k(x) f_k(x) (dengan konvensi 0 bila x ∉ U_k); aplikasi pada pembenaman manifold kompak ke ℝ^N (Munkres §36).</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) = ∑_{k=1}^n φ_k(x) f_k(x) kontinu di seluruh X karena tiap suku φ_k · f_k kontinu dan nol di luar U_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan setiap f_k terdefinisi dan kontinu pada U_k. 2. Kalikan dengan φ_k yang dukungannya termuat di dalam U_k sehingga φ_k f_k terperluas kontinu ke 0 di luar U_k. 3. Jumlahkan seluruh suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah manifold kompak diliput oleh n bagan koordinat terbuka U_k ≅ ℝ^m, partisi kesatuan menghasilkan pembenaman mulus ke ℝ^{n(m+1)}. Latihan: jelaskan mengapa φ_k f_k tetap kontinu di titik batas ∂U_k.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggarisbawahi konstruksi topologis C⁰.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan puncak kegunaan praktis Lemma Urysohn di luar topologi murni. Sumber utama: Munkres (2000), §36, Teorema 36.1, ISBN 0-13-181629-2; Willard (2004), §20, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat supp(φ_k) ⊆ U_k sehingga produk φ_k f_k melompat di batas U_k.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus: pemisahan dua kurva tertutup di bidang</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh alat Buku 16 pada satu kajian kasus geometris nyata: memisahkan dua kurva tertutup saling asing di ℝ² menggunakan fungsi Urysohn, estimasi gradien, perluasan Tietze, dan verifikasi visual. Rujukan utama bab: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <details>
  <summary><h3>A. Pemodelan dua kurva tertutup saling asing Γ₁ dan Γ₂ di ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18A adalah Pemodelan dua kurva tertutup saling asing Γ₁ dan Γ₂ di ℝ² dalam kerangka kajian kasus: pemisahan dua kurva tertutup di bidang. Rujukan utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan dua kurva tertutup (misal lingkaran dalam dan elips luar, atau dua kurva Jordan saling asing) dan memeriksa seluruh syarat topologisnya.</p>
  <h4>Poin bahasan</h4><p>Definisi Γ₁ = {(x, y) : x² + y² = 1} dan Γ₂ = {(x, y) : x²/9 + y²/4 = 1}; bukti kompak, tertutup, dan Γ₁ ∩ Γ₂ = ∅; jarak minimum δ = d(Γ₁, Γ₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Γ₁, Γ₂ kompak di ℝ² ⇒ tertutup dan terbatas; karena Γ₁ ∩ Γ₂ = ∅, maka δ = d(Γ₁, Γ₂) lebih dari 0 tercapai di suatu pasangan (p₁, p₂) ∈ Γ₁ × Γ₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek tidak ada titik potong dengan substitusi x² = 1 − y² ke persamaan elips. 2. Hitung jarak minimum δ (di sumbu-y: 2 − 1 = 1). 3. Verifikasi kedua kurva saling asing dan tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari x²/9 + y²/4 = 1 diperoleh y²/4 = 1 − x²/9; pada lingkaran x² + y² = 1 berlaku x²/9 + y²/4 ≤ (x² + y²)/4 = 1/4 kurang dari 1, jadi tak berpotongan. Latihan: cari pasangan titik terdekat antara Γ₁ dan Γ₂ secara eksplisit.</p>
  <h4>Batas Cakupan</h4><p>Khusus pada bidang Euklides ℝ² dengan metrik standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka sintesis seluruh konsep Buku 16. Sumber utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua himpunan tertutup saling asing di ℝ² selalu mempunyai jarak minimum δ lebih dari 0 tanpa kekompakan (salah: hiperbola xy=1 dan sumbu-x punya δ = 0).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi fungsi pemisah eksplisit dengan rumus metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18B adalah Konstruksi fungsi pemisah eksplisit dengan rumus metrik dalam kerangka kajian kasus: pemisahan dua kurva tertutup di bidang. Rujukan utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun fungsi f(p) = d(p, Γ₁) / (d(p, Γ₁) + d(p, Γ₂)) dan mengevaluasi nilainya di beberapa titik uji bidang.</p>
  <h4>Poin bahasan</h4><p>Perhitungan d(p, Γ₁) = | ||p|| − 1 | untuk lingkaran satuan; aproksimasi d(p, Γ₂) untuk elips; evaluasi di titik dalam, antara, dan luar kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>f(p) = d(p, Γ₁) / (d(p, Γ₁) + d(p, Γ₂)); f(p) = 0 ⇔ p ∈ Γ₁ dan f(p) = 1 ⇔ p ∈ Γ₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi di pusat (0, 0): d(0, Γ₁) = 1, d(0, Γ₂) = 2, jadi f(0, 0) = 1/3. 2. Evaluasi di (0, 1,5): d = 0,5 dan 0,5, jadi f = 1/2. 3. Evaluasi di (2, 0): d = 1 dan 1, jadi f = 1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di sepanjang sumbu-y untuk y ∈ [1, 2], f(0, y) = (y − 1) / ((y − 1) + (2 − y)) = y − 1 yang linier sempurna. Latihan: hitung nilai f(0, 3) di luar elips dan interpretasikan maknanya.</p>
  <h4>Batas Cakupan</h4><p>Menampilkan rumus eksplisit tanpa bergantung pada enumerasi diadik.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 9B pada kasus geometri konkret. Sumber utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira kurva level f(p) = 1/2 pasti merupakan kurva tunggal tertutup tanpa mengecek titik di luar elips.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi fungsi pemisah alternatif berbasis koordinat tanpa d(p, Γ₂)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18C adalah Konstruksi fungsi pemisah alternatif berbasis koordinat tanpa d(p, Γ₂) dalam kerangka kajian kasus: pemisahan dua kurva tertutup di bidang. Rujukan utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun fungsi pemisah yang jauh lebih mudah dihitung secara analitik memakai persamaan implisit elips dan lingkaran.</p>
  <h4>Poin bahasan</h4><p>Definisi F₁(x, y) = x² + y² − 1 dan F₂(x, y) = 1 − (x²/9 + y²/4); penggabungan f = |F₁| / (|F₁| + |F₂|).</p>
  <h4>Definisi &amp; notasi</h4><p>F₁ = 0 ⇔ p ∈ Γ₁; F₂ = 0 ⇔ p ∈ Γ₂; karena Γ₁ ∩ Γ₂ = ∅, maka |F₁| + |F₂| lebih dari 0 di seluruh ℝ².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi kedua penanda implisit nol tepat di kurva masing-masing. 2. Buktikan |F₁| + |F₂| tak pernah nol di ℝ². 3. Periksa kehalusan/kekontinuan f dan rentang [0, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di titik asal (0,0), |F₁|=1 dan |F₂|=1 sehingga f(0,0) = 1/2. Di titik (0, 1,5), F₁ = 1,25 dan F₂ = 1 − 2,25/4 = 0,4375 sehingga f ≈ 0,7407. Latihan: bandingkan kemudahan diferensiasi fungsi ini dengan rumus jarak metrik.</p>
  <h4>Batas Cakupan</h4><p>Trik implisit aljabar khusus untuk himpunan nol fungsi kontinu.</p>
  <h4>Keterkaitan</h4><p>Menggambarkan versi kuat Lemma Urysohn (g/(g+h)) dari Bab 3E. Sumber utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Memakai F₁ dan F₂ tanpa nilai mutlak sehingga penyebut F₁ + F₂ bisa menjadi nol di antara kedua kurva.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan Tietze: menyusun medan nilai pada ℝ² dari data Γ₁ ∪ Γ₂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18D adalah Perluasan Tietze: menyusun medan nilai pada ℝ² dari data Γ₁ ∪ Γ₂ dalam kerangka kajian kasus: pemisahan dua kurva tertutup di bidang. Rujukan utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan masalah lanjutan di mana Γ₁ diberi suhu 20°C dan Γ₂ diberi profil suhu bervariasi 50 + 10 sin(θ) °C lalu memperluasnya ke seluruh ℝ².</p>
  <h4>Poin bahasan</h4><p>Gabungan tertutup A = Γ₁ ∪ Γ₂; verifikasi kekontinuan data batas lewat pasting lemma; penerapan Teorema Tietze terbatas [20, 60] menggunakan fungsi pemisah f.</p>
  <h4>Definisi &amp; notasi</h4><p>g(p) = (1 − f(p)) · 20 + f(p) · h(p) dengan h(x, y) = 50 + 10 · y / √(x² + y²) terdefinisi kontinu pada ℝ² \ {(0,0)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perluas data suhu Γ₂ secara langsung ke h di ℝ² \ {(0,0)} lalu potong dengan fungsi penanda agar halus di (0,0). 2. Campurkan dengan suhu Γ₁ memakai bobot (1 − f) dan f. 3. Pastikan g ∈ [20, 60] di seluruh bidang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Γ₁ (f=0), g(p) = 20°C; pada Γ₂ (f=1), g(p) = 50 + 10 sin(θ) °C; pada kurva level f = 1/2, g(p) adalah rata-rata aritmetik keduanya. Latihan: buktikan 20 ≤ g(p) ≤ 60 untuk semua p ∈ ℝ².</p>
  <h4>Batas Cakupan</h4><p>Bukan solusi keseimbangan termal PDE Laplace, melainkan perluasan kontinu Tietze yang menjaga batas.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan fungsi pemisah Urysohn dan gagasan perluasan Tietze dalam satu contoh terpadu. Sumber utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus g(p) = (1−f(p))·20 + f(p)·(50 + 10y/√(x²+y²)) tanpa menangani singularitas di titik asal (0, 0).</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi batas, ketajaman, dan jembatan menuju keterbilangan (Buku 17)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18E adalah Evaluasi batas, ketajaman, dan jembatan menuju keterbilangan (Buku 17) dalam kerangka kajian kasus: pemisahan dua kurva tertutup di bidang. Rujukan utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi sifat-sifat kajian kasus (nol-himpunan tepat, batas gradien L ≥ 1, kestabilan) dan menjelaskan posisi Buku 16 dalam rumpun 04.</p>
  <h4>Poin bahasan</h4><p>Audit daftar periksa Bab 11B; perbandingan hasil dengan kondisi tanpa metrik (misal jika Γ₁, Γ₂ adalah dua himpunan tertutup di ruang T₄ umum); transisi ke Buku 17.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua syarat terverifikasi: ℝ² adalah T₆ (metrik), Γ₁, Γ₂ kompak saling asing, δ = 1 ⇒ L_min = 1, f ∈ [0, 1] dengan Z(f) = Γ₁ dan Z(1 − f) = Γ₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan uji ulang keempat syarat pada kajian kasus. 2. Bandingkan mana langkah yang tetap berlaku di ruang T₄ abstrak dan mana yang khusus metrik. 3. Arahkan pembaca ke aksioma keterbilangan di Buku 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konstruksi C (F₁, F₂ implisit) dan D (interpolasi suhu 20–60°C) tetap berlaku di ruang normal abstrak bila f ada, tetapi perhitungan jarak δ = 1 khusus metrik. Latihan: rancang kajian kasus serupa pada permukaan torus T² untuk dua lingkaran meridian saling asing.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh cakupan Buku 16 tanpa masuk ke bukti metrisasi Nagata–Smirnov (Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Buku 15 (separasi) dan membuka pintu Buku 17 (keterbilangan) serta Buku 18 (metrisasi). Sumber utama: Munkres (2000), §33–§36, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus gradien L ≥ 1 masih masuk akal pada ruang topologi non-metrik yang tidak memiliki konsep jarak.</p>
  </details>
</details>

<h2>Referensi dan Keterlacakan Sumber</h2>
<ul>
<li><strong>Munkres (2000), ISBN 0-13-181629-2:</strong> §33 (Lemma Urysohn), §34 (Teorema Metrisasi Urysohn), §35 (Teorema Perluasan Tietze), dan §36 (Partisi Kesatuan dan Pembenaman Manifold).</li>
<li><strong>Willard (2004), ISBN 0-486-43479-6:</strong> §15 (Teorema 15.6 Urysohn, Teorema 15.8 Tietze), §18 (kompak lokal), §20 (parakompaksi), dan §23 (metrisasi).</li>
<li><strong>Steen &amp; Seebach (1995), ISBN 0-486-68735-X:</strong> contoh tandingan ruang T₃/T₃½ non-normal (bidang Sorgenfrey, papan Tychonoff terhapus) dan himpunan tertutup bukan G_δ pada [0, ω₁].</li>
<li><strong>Engelking (1989), ISBN 3-88538-006-4:</strong> §2.1 (perluasan fungsi kontinu dan ruang normal) serta terminologi C*-embedded dan C-embedded.</li>
</ul>
