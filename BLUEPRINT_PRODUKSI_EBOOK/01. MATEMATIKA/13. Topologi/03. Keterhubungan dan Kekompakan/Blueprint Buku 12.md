<h1>Kekompakan: Heine-Borel, Penutup-Terhingga, dan Pewarisan</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Bidang:</strong> 01. Matematika | <strong>Cabang:</strong> 13. Topologi | <strong>Rumpun:</strong> 03. Keterhubungan dan Kekompakan</p>
<p><strong>Batas Cakupan:</strong> kekompakan abstrak (penutup terbuka, sifat perpotongan berhingga, pewarisan pada subruang tertutup dan hasil kali berhingga), ketertutupan subruang kompak di ruang Hausdorff, pelestarian oleh peta kontinu, teorema pemetaan tertutup dan kriteria homeomorfisme, teorema Heine-Borel pada garis real dan ruang Euclidean, kekompakan titik limit dan berurutan, keterbatasan total serta kelengkapan pada ruang metrik, bilangan Lebesgue, kekontinuan seragam, Teorema Nilai Ekstrem topologis, dan contoh tandingan klasik. Sifat keterhubungan dan komponen dibahas pada Buku 11; aplikasi kalkulus nilai ekstrem dan kekontinuan seragam pada selang kompak dibahas pada cabang Calculus Buku 03; teorema Tychonoff, kompaktifikasi satu-titik, dan Stone-Čech menjadi milik Buku 13; serta kekompakan lokal menjadi milik Buku 14.</p>
<p><strong>Rujukan Primer:</strong> Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall (Bab 3 §26–28, Bab 7 §45); Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley (Bab 6 §17, Bab 7 §22); Steen, L. A., &amp; Seebach, J. A. (1978). <em>Counterexamples in Topology</em> (Edisi ke-2). New York: Springer-Verlag; Engelking, R. (1989). <em>General Topology</em> (Edisi revisi). Berlin: Heldermann Verlag (Bab 3 §3.1–3.2, §3.10); Folland, G. B. (1999). <em>Real Analysis: Modern Techniques and Their Applications</em> (Edisi ke-2). New York: John Wiley &amp; Sons (Bab 4 §4.5).</p>

<details>
<summary><h2>Bab 1: Gagasan penutup terbuka dan kekompakan</h2></summary>
<p><strong>Catatan:</strong> Membangun definisi topologis kekompakan murni melalui koleksi himpunan terbuka tanpa mengandalkan jarak metrik maupun keterbatasan geometri.</p>
  <details>
  <summary><h3>A. Penutup (cover) dan penutup terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membedakan koleksi sembarang yang menutupi suatu ruang dari penutup yang seluruh anggotanya terbuka dalam topologi yang diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi penutup terbuka dan memverifikasi kapan suatu koleksi himpunan terbuka menutupi himpunan sasaran.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian penutup 𝒞 terhadap X, syarat keanggotaan setiap U ∈ 𝒞 dalam topologi T_X, serta perbedaan penutup terbuka di ruang induk Y versus di subruang X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koleksi 𝒞 ⊆ 𝒫(X) adalah penutup jika X = ⋃_{U ∈ 𝒞} U; disebut penutup terbuka bila ∀U ∈ 𝒞 berlaku U ∈ T_X (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) periksa setiap U ∈ 𝒞 terbuka di topologi target; (2) ambil sembarang x ∈ X lalu tunjukkan terdapat U_x ∈ 𝒞 dengan x ∈ U_x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 𝒞 = {(−n, n) : n ∈ ℕ} menutupi ℝ karena setiap x ∈ ℝ memenuhi x ∈ (−⌈|x|⌉−1, ⌈|x|⌉+1). Latihan: tentukan apakah {(a, b) : a, b ∈ ℚ, a &lt; b} adalah penutup terbuka bagi ℝ \ ℚ dengan topologi subruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menuntut eksistensi subpenutup berhingga dan tidak membahas penutup tertutup atau terhitung secara lokal (dibahas di luar cakupan Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi definisi subpenutup berhingga pada Subbab 1.B serta uji kekompakan di seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap anggota penutup terbuka harus saling lepas atau berupa bola metrik, padahal topologi umum tidak memuat jarak.</p>
  </details>
  <details>
  <summary><h3>B. Subpenutup dan subpenutup berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan sebagian kecil anggota penutup terbuka tetap sanggup menutupi seluruh ruang sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonstruksi subpenutup berhingga eksplisit dari suatu penutup terbuka yang diberikan atau menyatakan ketiadaannya.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan inklusi 𝒞' ⊆ 𝒞, syarat 𝒞' tetap menutupi X, kardinalitas berhingga |𝒞'| &lt; ∞, dan perbedaannya dengan sekadar menghaluskan penutup (refinement).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>𝒞' adalah subpenutup berhingga dari 𝒞 jika 𝒞' ⊆ 𝒞, |𝒞'| = n ∈ ℕ₀, dan X = ⋃_{i=1}^n U_i (Willard, 1970, §17.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan: identifikasi titik ekstrem atau wilayah kritis, pilih anggota U_i ∈ 𝒞 yang menutupnya, lalu buktikan sisa titik tertutup oleh sejumlah berhingga anggota lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1], dari penutup { [0, 1/2), (1/4, 3/4), (1/2, 1], (0, 1) }, cukup pilih {(0, 1)} bersama [0, 1/2) dan (1/2, 1] sebagai subpenutup 3 anggota. Latihan: cari subpenutup berhingga terkecil dari penutup {[0, 1/n) : n ≥ 2} ∪ {(1/4, 1]} pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penghalusan lokal berhingga atau sifat parakompak; fokus hanya pada subset langsung dari penutup semula.</p>
  <h4>Keterkaitan</h4>
  <p>Bergantung pada Subbab 1.A dan menjadi syarat langsung dalam definisi ruang kompak pada Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti anggota penutup asli dengan himpunan terbuka baru yang lebih besar lalu mengklaimnya sebagai subpenutup.</p>
  </details>
  <details>
  <summary><h3>C. Definisi ruang kompak</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat kekompakan secara kuantor logika penuh agar berlaku di ruang topologi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan kuantor formal kekompakan beserta negasinya secara akurat untuk merancang pembuktian dan contoh tandingan.</p>
  <h4>Poin bahasan</h4>
  <p>Kuantor ∀𝒞 (penutup terbuka) ∃𝒞' ⊆ 𝒞 (berhingga), peran ruang kosong ∅ yang kompak secara hampa, serta sifat topologis yang invarian terhadap homeomorfisme.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang (X, T) kompak ⇔ setiap penutup terbuka 𝒞 dari X memuat subpenutup berhingga {U_1, …, U_n} ⊆ 𝒞 sehingga X = ⋃_{i=1}^n U_i (Munkres, 2000, §26, hlm. 164).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan kompak: mulai dari penutup terbuka sembarang 𝒞 dan hasilkan n berhingga. Untuk membantah kompak: cukup bangun satu penutup terbuka khusus tanpa subpenutup berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang berhingga {a, b, c} dengan topologi apa pun selalu kompak karena |T| ≤ 2^3 = 8 sehingga setiap penutup terbuka pasti berhingga. Latihan: buktikan bahwa ∅ kompak dengan penutup berhingga kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyamakan kekompakan dengan sifat tertutup dan terbatas pada ruang tak berdimensi atau non-Euclidean (dibahas khusus di Bab 4 dan Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Berakar pada Subbab 1.A–1.B; menjadi poros utama bagi seluruh kriteria ekuivalen di Bab 2, 5, 6, dan 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan kuantor menjadi 'terdapat satu penutup terbuka yang punya subpenutup berhingga', padahal setiap ruang memiliki penutup trivial {X}.</p>
  </details>
  <details>
  <summary><h3>D. Kekompakan subruang melalui penutup terbuka induk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kekompakan himpunan bagian A ⊆ X tidak bergantung pada apakah kita memakai himpunan terbuka di A atau himpunan terbuka di X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesetaraan antara kekompakan A dalam topologi subruang dan kemampuan menutup A dengan berhingga banyak himpunan terbuka dari X.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi subruang T_A = {U ∩ A : U ∈ T_X}, pengangkatan (lifting) penutup terbuka dari A ke X, dan pengirisan kembali ke A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ X kompak ⇔ untuk setiap koleksi {U_α} ⊆ T_X dengan A ⊆ ⋃_α U_α terdapat subkoleksi berhingga {U_{α_1}, …, U_{α_n}} dengan A ⊆ ⋃_{i=1}^n U_{α_i} (Munkres, 2000, Lemma 26.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇒): iris tiap U_α dengan A menjadi penutup terbuka di T_A, ambil subpenutup berhingga, lalu kembalikan ke U_α induk. Arah (⇐): tiap V_α ∈ T_A ditulis V_α = U_α ∩ A untuk suatu U_α ∈ T_X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = {0} ∪ {1/n : n ∈ ℕ} ⊆ ℝ kompak karena setiap himpunan terbuka U_0 ⊆ ℝ yang memuat 0 otomatis memuat (−ε, ε) sehingga menutupi seluruh 1/n dengan n &gt; 1/ε; sisa titik yang berhingga cukup ditutup masing-masing oleh satu U_k. Latihan: terapkan metode yang sama pada {1 − 1/n : n ∈ ℕ} ∪ {1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji apakah A harus tertutup di X (baru dibuktikan dengan syarat Hausdorff di Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan definisi ruang kompak Subbab 1.C dan langsung dipakai untuk membuktikan pewarisan pada subruang tertutup di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut penutup dari X harus menutupi seluruh X, padahal hanya inklusi A ⊆ ⋃ U_α yang diperlukan.</p>
  </details>
  <details>
  <summary><h3>E. Penutup basis sebagai kriteria cukup</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan pembuktian kekompakan dengan membatasi penutup terbuka hanya pada anggota basis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika setiap penutup oleh anggota basis memiliki subpenutup berhingga, maka ruang tersebut kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Basis ℬ bagi topologi T, representasi setiap U ∈ 𝒞 sebagai gabungan anggota basis, dan pengangkatan subpenutup basis ke anggota asli 𝒞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ℬ adalah basis bagi (X, T), maka X kompak ⇔ setiap penutup 𝒞_ℬ ⊆ ℬ memiliki subpenutup berhingga (Willard, 1970, Teorema 17.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) diberikan penutup terbuka sembarang 𝒞, bentuk ℬ_𝒞 = {B ∈ ℬ : ∃U ∈ 𝒞, B ⊆ U}; (2) tunjukkan ℬ_𝒞 menutupi X; (3) ambil subpenutup berhingga B_1, …, B_n; (4) pilih satu U_i ∈ 𝒞 yang memuat tiap B_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ℝ dengan topologi biasa, cukup periksa penutup oleh selang terbuka rasional (a, b) dengan a, b ∈ ℚ. Latihan: terapkan kriteria basis ini untuk membuktikan bahwa ruang dengan topologi partisi berhingga selalu kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan kriteria berbasis basis, bukan Teorema Subbasis Alexander yang membutuhkan Lemma Zorn (diserahkan ke Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 1.C dan memudahkan pembuktian kompak pada hasil kali berhingga (Bab 9) serta ruang berskala lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira subbasis biasa secara otomatis dapat menggantikan basis tanpa argumen Alexander.</p>
  </details>
  <details>
  <summary><h3>F. Kekompakan sebagai sifat intrinsik topologis</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa status kompak atau tidaknya suatu ruang tidak berubah ketika ruang ditanamkan ke dalam ruang induk yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kekompakan intrinsik dari sifat yang bergantung pada ruang induk seperti tertutup atau terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Invariansi terhadap homeomorfisme, perbandingan antara ruang induk yang sama-sama memuat salinan homeomorfik A, serta keterlepasan dari metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila A ⊆ X dan A ⊆ Y dengan topologi subruang yang identik, maka A kompak di X ⇔ A kompak di Y (Engelking, 1989, §3.1.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) periksa apakah topologi subruang T_A yang diinduksi X dan Y identik; (2) bila ya, gunakan Lemma 26.1 Subbab 1.D untuk menyimpulkan kekompakan sama di kedua induk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (0, 1) tak kompak baik dipandang sebagai subruang ℝ maupun sebagai ruang tersendiri, sementara [0, 1] kompak baik sebagai subruang ℝ maupun sebagai subruang ℝ^2 (sebagai [0, 1] × {0}). Latihan: bandingkan kekompakan {0} ∪ {1/n} di ℝ dan di (0, 2) ∪ {0} dengan topologi subruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompaktifikasi yang menyematkan ruang tak kompak ke ruang kompak lebih besar (milik Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum gagasan inti Bab 1 dan mengantarkan pembaca ke dualitas penutup tertutup pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suatu himpunan bisa kompak di ℝ^2 tetapi tidak kompak di ℝ padahal topologi subruangnya sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kriteria sifat perpotongan berhingga (FIP)</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan kekompakan ke dalam bahasa himpunan tertutup melalui hukum De Morgan agar argumen eksistensi titik bersama menjadi lebih ringkas.</p>
  <details>
  <summary><h3>A. Pengertian koleksi dengan sifat perpotongan berhingga</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan sifat perpotongan berhingga (Finite Intersection Property / FIP) secara eksak bagi keluarga himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah suatu koleksi himpunan tertutup memenuhi FIP atau melanggarnya pada suatu subkoleksi berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Keluarga ℱ = {F_α}_{α ∈ I}, irisan berhingga ⋂_{i=1}^n F_{α_i} ≠ ∅, dan perbedaannya dengan irisan seluruh koleksi ⋂_{α ∈ I} F_α ≠ ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ℱ memiliki FIP ⇔ ∀n ∈ ℕ, ∀α_1, …, α_n ∈ I berlaku F_{α_1} ∩ … ∩ F_{α_n} ≠ ∅ (Munkres, 2000, §26, hlm. 169).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: (1) untuk koleksi terurut menurun F_1 ⊇ F_2 ⊇ …, cukup buktikan setiap F_k ≠ ∅; (2) untuk koleksi umum, identifikasi irisan n anggota sembarang dan tunjukkan memuat minimal satu titik saksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ℝ, ℱ = {[n, ∞) : n ∈ ℕ} memiliki FIP karena ⋂_{i=1}^k [n_i, ∞) = [max n_i, ∞) ≠ ∅, tetapi irisan totalnya kosong. Latihan: uji FIP pada keluarga {(0, 1/n) : n ∈ ℕ} dan keluarga {[−1, 0], [0, 1], [2, 3]}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ultrafilter atau konstruksi filter kompak maksimal (diserahkan ke Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan dual langsung dari penutup terbuka pada Subbab 1.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira FIP otomatis berarti irisan seluruh anggota keluarga tak kosong pada ruang sembarang.</p>
  </details>
  <details>
  <summary><h3>B. Dualitas De Morgan penutup terbuka dan FIP</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan karakterisasi kekompakan melalui koleksi himpunan tertutup ber-FIP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi bukti berbasis penutup terbuka menjadi bukti berbasis FIP dan sebaliknya secara mulus.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen U_α = X \ F_α, hukum De Morgan X \ ⋂ F_α = ⋃ (X \ F_α), dan kontraposisi implikasi berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak ⇔ setiap koleksi himpunan tertutup ℱ dengan FIP memenuhi ⋂_{F ∈ ℱ} F ≠ ∅ (Munkres, 2000, Teorema 26.9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti dua arah: andaikan ⋂ F_α = ∅, bentuk penutup terbuka 𝒞 = {X \ F_α}. Subpenutup berhingga dari 𝒞 ekuivalen dengan ditemukannya irisan berhingga kosong pada ℱ, yang membantah FIP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena [0, 1] kompak dan ℱ = {[0, 1/n] : n ∈ ℕ} tertutup dengan FIP, pasti ⋂ [0, 1/n] = {0} ≠ ∅. Latihan: tunjukkan bagaimana penutup terbuka {(−∞, n) : n ∈ ℕ} dari ℝ berdualitas dengan FIP pada {[n, ∞)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk koleksi himpunan tertutup; tidak berlaku untuk himpunan terbuka sembarang seperti (0, 1/n).</p>
  <h4>Keterkaitan</h4>
  <p>Berakar pada Subbab 1.C dan 2.A; menjadi dasar Teorema Irisan Cantor di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema 26.9 pada koleksi himpunan tak tertutup seperti ℱ = {(0, 1/n)} di [0, 1] yang irisannya kosong.</p>
  </details>
  <details>
  <summary><h3>C. Teorema irisan bersarang Cantor versi topologis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan prinsip irisan bersarang untuk barisan menurun himpunan tertutup kompak tak kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa irisan barisan menurun F_1 ⊇ F_2 ⊇ … himpunan tertutup tak kosong di ruang kompak selalu tak kosong.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai menurun F_1 ⊇ F_2 ⊇ …, syarat kompak pada F_1, dan kasus khusus saat diam(F_n) → 0 di ruang metrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika {F_n}_{n=1}^∞ barisan menurun himpunan tertutup tak kosong di ruang kompak X, maka ⋂_{n=1}^∞ F_n ≠ ∅ (Willard, 1970, §17.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) setiap irisan berhingga F_{n_1} ∩ … ∩ F_{n_k} = F_M dengan M = max n_i ≠ ∅; (2) maka {F_n} ber-FIP; (3) gunakan Teorema 26.9 Subbab 2.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan selang bersarang F_n = [1 − 1/n, 1 + 1/n] di [0, 2] beririsan di {1}. Sebaliknya di (0, 1), F_n = (0, 1/n] tidak tertutup atau tidak di ruang kompak sehingga irisannya kosong. Latihan: buktikan jika setiap F_n kompak dan tak kosong di ruang Hausdorff maka ⋂ F_n ≠ ∅ tanpa menuntut ruang induk X kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut irisan berupa titik tunggal; ketunggalan hanya dijamin jika diameter menuju nol pada ruang metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan aplikasi langsung Subbab 2.B dan menjadi jembatan menuju sifat kelengkapan metrik di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa minimal salah satu F_n (biasanya F_1) kompak atau seluruhnya berada dalam satu ruang kompak.</p>
  </details>
  <details>
  <summary><h3>D. FIP pada koleksi terhitung dan perbandingan ruang</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi situasi ketika kita hanya perlu memeriksa FIP untuk koleksi terhitung himpunan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan antara kekompakan terhitung (countable compactness) dan FIP terhitung tanpa menyamakannya dengan kekompakan penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Koleksi terhitung {F_n}_{n=1}^∞, implikasi kompak ⇒ kompak terhitung, dan contoh ruang yang kompak terhitung namun tak kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak terhitung ⇔ setiap penutup terbuka terhitung memiliki subpenutup berhingga ⇔ setiap keluarga tertutup terhitung ber-FIP beririsan tak kosong (Engelking, 1989, §3.10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: ubah penutup terbuka terhitung {U_n} menjadi keluarga tertutup {X \ U_n}, lalu uji irisan parsial ⋂_{k=1}^N (X \ U_k) ≠ ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruang ordinal pertama yang tak terhitung [0, ω_1) dengan topologi urutan, setiap barisan menurun himpunan tertutup tak kosong memiliki irisan tak kosong (karena supremum barisan terhitung masih &lt; ω_1), tetapi ruang itu tak kompak penuh. Latihan: buktikan bahwa jika X Lindelöf dan kompak terhitung maka X kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Eksistensi penuh sifat ruang ordinal [0, ω_1) hanya digunakan sebagai contoh tandingan ringkas; pendalaman ordinal diserahkan ke Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 2.B–2.C dan mempersiapkan perbandingan tiga kekompakan di Bab 11–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu ruang kompak hanya karena semua barisan menurun himpunan tertutupnya beririsan tak kosong.</p>
  </details>
  <details>
  <summary><h3>E. Strategi memilih antara penutup terbuka dan FIP</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria praktis dalam memilih pendekatan bukti yang paling singkat dan paling jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan secara cepat apakah sebuah teorema atau soal lebih alami dibuktikan dengan penutup terbuka atau dengan FIP.</p>
  <h4>Poin bahasan</h4>
  <p>Kompleksitas notasi, struktur masalah (mencari titik bersama vs menutupi ruang), serta teknik kontradiksi dua arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan: target ∃x ∈ ⋂ F_α ⇒ gunakan FIP; target ⋃ U_i = X atau eksistensi konstanta menutupi ⇒ gunakan penutup terbuka (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pemilihan: (1) identifikasi apakah hipotesis berbentuk koleksi himpunan tertutup atau terbuka; (2) periksa apakah kesimpulan menuntut eksistensi satu titik di banyak kondisi; (3) terjemahkan via De Morgan jika perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema 'irisan himpunan kompak bersarang tak kosong' lebih pendek 3 baris memakai FIP, sedangkan 'citra kontinu himpunan kompak itu kompak' jauh lebih alami memakai penutup terbuka. Latihan: tuliskan dua bukti berbeda (penutup terbuka dan FIP) untuk menyatakan bahwa himpunan bagian tertutup dari ruang kompak adalah kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan panduan strategis pembuktian dalam konteks Buku 12, bukan teorema baru tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka jalan menuju katalog contoh konkret pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu metode tunggal sehingga pembuktian menjadi berbelit dan rawan salah kuantor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Contoh dasar ruang kompak dan topologi khusus</h2></summary>
<p><strong>Catatan:</strong> Mengoleksi keluarga ruang kompak paling sederhana beserta contoh topologi non-metrik agar intuisi tidak terpaku pada ruang Euclidean.</p>
  <details>
  <summary><h3>A. Ruang berhingga dengan topologi sembarang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa keterhinggaan himpunan dasar selalu memaksa kekompakan terlepas dari bentuk topologinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang topologi berhingga pasti kompak dan menentukan ukuran minimum subpenutupnya.</p>
  <h4>Poin bahasan</h4>
  <p>Kardinalitas |X| = m &lt; ∞, batas jumlah himpunan terbuka |T| ≤ 2^m, serta pemilihan satu himpunan terbuka per titik x_i.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika |X| = m &lt; ∞, setiap penutup terbuka 𝒞 memiliki subpenutup berhingga dengan paling banyak m anggota (Sumber: Munkres, 2000, Bab 3 §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti: untuk setiap x_i ∈ X (i = 1, …, m), pilih satu U_i ∈ 𝒞 sedemikian sehingga x_i ∈ U_i. Maka {U_1, …, U_m} ⊆ 𝒞 adalah subpenutup berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang Sierpiński S = {0, 1} dengan T = {∅, {1}, {0, 1}} kompak meskipun tidak T_1 dan tidak Hausdorff. Latihan: hitung batas atas jumlah subpenutup berbeda untuk penutup terbuka pada himpunan 4 titik dengan topologi diskrit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyimpulkan bahwa setiap ruang kompak harus berhingga atau Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung definisi Subbab 1.C dan kontras terhadap ruang tak berhingga diskrit di Bab 4. Sumber: Munkres (2000), Bab 3 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira topologi non-Hausdorff seperti Sierpiński tidak bisa kompak.</p>
  </details>
  <details>
  <summary><h3>B. Topologi trivial (indiskrit) pada himpunan sembarang</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ruang berapapun besarnya tetap kompak bila diberi topologi paling kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ruang indiskrit tak terhitung sekalipun selalu kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi indiskrit T_ind = {∅, X}, hanya ada satu himpunan terbuka tak kosong yakni X sendiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap himpunan X ≠ ∅, ruang (X, {∅, X}) selalu kompak karena setiap penutup terbuka wajib memuat X (Willard, 1970, §17.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: ambil penutup terbuka 𝒞 dari X ≠ ∅. Karena X tak kosong dan ∅ tidak memuat titik, pasti X ∈ 𝒞; maka {X} adalah subpenutup berhingga berukuran 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (ℝ, {∅, ℝ}) kompak padahal himpunan titiknya tak terhitung dan tak terbatas dalam arti biasa. Latihan: tunjukkan apakah setiap subruang tak kosong A ⊆ (X, T_ind) juga kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menampilkan kasus ekstrem topologi kasar; tidak membahas keterpisahan (dibahas di Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum kekompakan non-metrik bersama Subbab 3.C (topologi kofinit).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kekompakan dengan keterbatasan ukuran atau kardinalitas himpunan.</p>
  </details>
  <details>
  <summary><h3>C. Topologi kofinit (komplemen berhingga)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap ruang dengan topologi kofinit selalu kompak meskipun tidak Hausdorff bila tak berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonstruksi subpenutup berhingga secara eksplisit pada ruang kofinit berapapun kardinalitasnya.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi kofinit T_cof = {∅} ∪ {U ⊆ X : X \ U berhingga}, sifat T_1 namun gagal T_2 untuk |X| = ∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang himpunan X, (X, T_cof) selalu kompak dan bahkan setiap subruangnya kompak (Steen &amp; Seebach, 1978, Contoh #18–19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: ambil penutup terbuka tak kosong 𝒞. Pilih satu U_0 ∈ 𝒞 yang tak kosong. Maka X \ U_0 = {x_1, …, x_k} berhingga. Untuk tiap x_j, pilih U_j ∈ 𝒞 dengan x_j ∈ U_j. Maka {U_0, U_1, …, U_k} menutup seluruh X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (ℝ, T_cof), setiap himpunan bagian tak hingga seperti ℚ atau (0, 1) juga kompak. Latihan: buktikan bahwa pada (ℕ, T_cof), barisan x_n = n konvergen ke setiap titik k ∈ ℕ secara bersamaan, dan periksa apakah (ℝ, T_cof) memiliki subruang tak kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat separasi lanjutan (T_1 vs T_2) secara mendalam selain relevansinya pada sifat subruang kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh tandingan penting terhadap klaim 'subruang kompak pasti tertutup' di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan titik {1, 2, …, n} hanya bisa ditutup dengan pola interval biasa.</p>
  </details>
  <details>
  <summary><h3>D. Barisan konvergen beserta titik limitnya</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan himpunan K = {0} ∪ {1/n : n ∈ ℕ} sebagai contoh kompak non-trivial paling berguna di analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kekompakan himpunan {x_n : n ∈ ℕ} ∪ {x*} di ruang topologi sembarang tanpa memakai teorema Heine-Borel.</p>
  <h4>Poin bahasan</h4>
  <p>Konvergensi barisan x_n → x* dalam topologi (setiap U terbuka memuat x* juga memuat x_n untuk n ≥ N), himpunan K = {x*} ∪ {x_n : n ≥ 1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika x_n → x* di ruang topologi X, maka K = {x*} ∪ {x_n : n ∈ ℕ} selalu kompak (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: diberikan penutup terbuka 𝒞 dari K, pilih U_0 ∈ 𝒞 yang memuat x*. Karena x_n → x*, ada N sehingga x_n ∈ U_0 untuk semua n ≥ N. Pilih U_1, …, U_{N−1} ∈ 𝒞 untuk menutup x_1, …, x_{N−1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ℝ dengan topologi biasa, K = {0} ∪ {1/n} kompak. Di (ℝ, T_cof), barisan x_n = n konvergen ke 0, maka {0} ∪ ℕ kompak (dan bahkan seluruh subsetnya). Latihan: apakah K = {x*} ∪ {x_n} tetap kompak bila titik x* dihapus (sehingga menjadi {1/n : n ∈ ℕ})?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian murni menggunakan definisi konvergensi dan penutup terbuka; tidak memerlukan ruang X Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan berulang kali sebagai uji batas di Bab 4, 6, 11, dan 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa titik limit x* wajib disertakan agar U_0 tersedia dalam penutup.</p>
  </details>
  <details>
  <summary><h3>E. Gabungan berhingga ruang kompak</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa menempelkan sejumlah berhingga himpunan kompak dalam satu ruang tetap menghasilkan himpunan kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun subpenutup berhingga bagi gabungan A_1 ∪ … ∪ A_m dari subpenutup masing-masing A_i.</p>
  <h4>Poin bahasan</h4>
  <p>Operasi gabungan berhingga ⋃_{i=1}^m A_i, sifat stabilitas kekompakan, dan kegagalan pada gabungan tak berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika A_1, …, A_m ⊆ X masing-masing kompak, maka ⋃_{i=1}^m A_i kompak (Willard, 1970, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: penutup terbuka 𝒞 bagi gabungan juga menutupi tiap A_i. Tiap A_i memiliki subpenutup berhingga 𝒞_i ⊆ 𝒞. Maka ⋃_{i=1}^m 𝒞_i adalah subpenutup berhingga bagi gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [0, 1] ∪ [2, 3] ∪ {5} kompak di ℝ, sedangkan ⋃_{n=1}^∞ [2n, 2n+1] tak kompak. Latihan: buktikan bahwa jika A dan B kompak di ruang Hausdorff, maka A ∩ B juga kompak (bagaimana jika X tidak Hausdorff?).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat irisan di ruang tak Hausdorff secara penuh di sini (dibahas dalam contoh tandingan Bab 6 dan 17).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan pewarisan tertutup (Bab 5) dan hasil kali berhingga (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gabungan tak berhingga terhitung dari himpunan kompak selalu kompak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ruang tak kompak dan kegagalan subpenutup berhingga</h2></summary>
<p><strong>Catatan:</strong> Melatih keterampilan membangun satu penutup terbuka saksi (witness cover) yang tegas-tegas menghalangi eksistensi subpenutup berhingga.</p>
  <details>
  <summary><h3>A. Ruang diskrit tak berhingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ruang diskrit berukuran tak berhingga tidak pernah kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun penutup singleton sebagai bukti kegagalan kekompakan tercepat.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi diskrit T_disk = 𝒫(X), himpunan singleton {x} terbuka, tidak ada dua singleton yang saling tumpang tindih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang diskrit (X, 𝒫(X)) kompak ⇔ |X| &lt; ∞ (Sumber: Munkres, 2000, Bab 3 §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sangkalan: bentuk 𝒞 = {{x} : x ∈ X}. Karena {x} saling lepas dan setiap titik hanya masuk di tepat satu anggota 𝒞, membuang satu anggota saja membuat 𝒞 gagal menutupi X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (ℕ, 𝒫(ℕ)) dan (ℝ, 𝒫(ℝ)) sama-sama tak kompak, meski pada (ℝ, 𝒫(ℝ)) seluruh himpunan terbatas secara metrik jika diberi metrik diskrit d(x, y) = 1 (x ≠ y). Latihan: buktikan bahwa subruang kompak dari ruang diskrit wajib berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai definisi penutup terbuka; hubungan keterbatasan metrik diskrit dibahas kembali pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur kebalikan dari Subbab 3.A dan contoh utama kegagalan 'tertutup dan terbatas' di ruang metrik umum. Sumber: Munkres (2000), Bab 3 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka bola satuan tertutup B̄(0, 1) pada metrik diskrit selalu kompak.</p>
  </details>
  <details>
  <summary><h3>B. Selang setengah terbuka dan selang terbuka pada ℝ</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu titik ujung yang hilang menghancurkan kekompakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun penutup terbuka naik yang menuju titik ujung hilang dan membuktikan tidak ada subpenutup berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Selang (0, 1), [0, 1), rantai penutup naik U_n = (1/n, 1) atau U_n = [0, 1 − 1/n), dan argumen maksimum indeks N.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 𝒞 = {U_n : n ≥ 1} dengan U_1 ⊆ U_2 ⊆ … dan U_n ≠ X untuk setiap n, maka 𝒞 tidak punya subpenutup berhingga (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti: andaikan {U_{n_1}, …, U_{n_k}} menutup X. Tetapkan M = max{n_1, …, n_k}. Karena rantai naik, gabungan mereka tepat sama dengan U_M ≠ X, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (0, 1), penutup U_n = (1/n, 1) (n ≥ 2) tidak punya subpenutup berhingga karena titik 1/(2M) ∈ (0, 1) tidak termasuk U_M. Latihan: bangun penutup terbuka serupa tanpa subpenutup berhingga untuk (2, 5].</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup U_n dapat langsung diperiksa tanpa perlu memakai sifat penuh Heine-Borel.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 10 tentang mengapa kelengkapan dan keterbatasan sama-sama krusial di ℝ.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih penutup {(0, 1)} yang kebetulan memiliki subpenutup berhingga lalu menyimpulkan (0, 1) kompak.</p>
  </details>
  <details>
  <summary><h3>C. Garis bilangan real ℝ dan ruang Euclidean tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ketidakkompakan ruang yang tak terbatas menggunakan keluarga bola terbuka konsentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan penutup terbuka standar untuk membantah kekompakan ℝ, ℝ^n, dan ℂ.</p>
  <h4>Poin bahasan</h4>
  <p>Bola terbuka konsentris B(0, n) untuk n ∈ ℕ, sifat rantai naik B(0, 1) ⊆ B(0, 2) ⊆ …</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k ≥ 1, ℝ^k tidak kompak karena 𝒞 = {B(0, n) : n ∈ ℕ} tidak memiliki subpenutup berhingga (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sangkalan: andaikan {B(0, n_1), …, B(0, n_m)} menutupi ℝ^k. Pilih M = max n_i; maka titik (M, 0, …, 0) ∈ ℝ^k berada di luar B(0, M).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada garis bilangan ℝ, {(−n, n) : n ∈ ℕ} menghalangi kekompakan karena titik M ∉ (−M, M). Latihan: modifikasi penutup tersebut untuk menunjukkan bahwa sinar tertutup [0, ∞) juga tak kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompaktifikasi satu-titik ℝ ∪ {∞} ≅ S^1 (milik Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi ilustrasi geometris paling langsung bagi sifat ketidakterbatasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat tertutup sudah cukup untuk menjamin kekompakan di ℝ^k.</p>
  </details>
  <details>
  <summary><h3>D. Bilangan rasional ℚ dan ketiadaan titik limit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa himpunan terbatas yang tidak tertutup gagal kompak walaupun padat di [0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun penutup terbuka eksplisit bagi ℚ ∩ [0, 1] yang memanfaatkan satu bilangan irasional yang hilang.</p>
  <h4>Poin bahasan</h4>
  <p>Titik irasional α ∈ (0, 1) \ ℚ (misalnya α = √2/2), himpunan terbuka relatif U_n = (ℚ ∩ [0, 1]) \ [α − 1/n, α + 1/n].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan ℚ ∩ [0, 1] tidak kompak meskipun terbatas dan padat di [0, 1] (Willard, 1970, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) setiap U_n terbuka relatif di ℚ ∩ [0, 1]; (2) karena α ∉ ℚ, setiap q ∈ ℚ ∩ [0, 1] memenuhi |q − α| &gt; 0 sehingga masuk suatu U_n; (3) subpenutup berhingga akan menyisakan lubang [α − 1/M, α + 1/M] yang pasti memuat rasional karena kepadatan ℚ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pilih α = 1/√2 ≈ 0,7071; pada M = 100, bilangan rasional 0,707 ∈ [α − 0,01, α + 0,01] tidak tertutup U_100. Latihan: bangun penutup serupa memakai α = √3 − 1 pada ℚ ∩ [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan ketidakkompakan ℚ ∩ [0, 1]; pembahasan lengkap kekompakan ruang Hausdorff di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa sifat 'terbatas' saja tanpa 'tertutup' tidak cukup bahkan di dalam ℝ.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sebuah lubang titik tunggal (α irasional) tidak mengganggu penutupan berhingga karena ukurannya nol.</p>
  </details>
  <details>
  <summary><h3>E. Garis batas bawah (Sorgenfrey) pada [0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa memperhalus topologi dapat merusak kekompakan himpunan yang semula kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketidakkompakan [0, 1] pada topologi Sorgenfrey ℝ_ℓ dengan penutup terbuka eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>Basis ℝ_ℓ berbentuk [a, b), sifat himpunan klopen [a, b), dan perhalusan topologi T_biasa ⊆ T_ℓ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada garis Sorgenfrey ℝ_ℓ, selang [0, 1] tidak kompak (Steen &amp; Seebach, 1978, Contoh #51).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: bentuk penutup 𝒞 = {[0, 1 − 1/n) : n ≥ 2} ∪ {[1, 2)}. Setiap anggota terbuka di ℝ_ℓ. Untuk sembarang subpenutup berhingga dengan indeks maksimum M, titik 1 − 1/(2M) tidak tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik 1 harus ditutup oleh [1, 2) karena tidak satu pun [0, 1 − 1/n) memuat 1; akibatnya sisa [0, 1) tidak pernah habis ditutup oleh berhingga banyak [0, 1 − 1/n). Latihan: tentukan apakah himpunan K = {0} ∪ {1/n : n ∈ ℕ} kompak pada ℝ_ℓ (periksa arah konvergensi 1/n → 0 dari kanan!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh Sorgenfrey plane ℝ_ℓ × ℝ_ℓ sebagai ruang normal-tidak-normal diserahkan ke Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa kekompakan bergantung erat pada pilihan topologi, bukan sekadar bentuk himpunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira [0, 1] selalu kompak di topologi apa pun pada ℝ karena tertutup dan terbatas menurut metrik biasa.</p>
  </details>
  <details>
  <summary><h3>F. Himpunan berurutan dan bola satuan di ruang berdimensi tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Memberi pengantar tajam tentang mengapa intuisi Heine-Borel runtuh pada ruang fungsi dan barisan berdimensi tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara langsung bahwa bola satuan tertutup di ℓ^2 tidak kompak menggunakan barisan vektor basis ortonormal.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang barisan kuadrat-terjumlahkan ℓ^2, vektor basis e_n, jarak ‖e_n − e_m‖_2 = √2 untuk n ≠ m, bola terbuka B(e_n, 1/2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang metrik ℓ^2, bola satuan tertutup B̄(0, 1) tertutup dan terbatas namun tidak kompak (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sangkalan: karena ‖e_n − e_m‖_2 = √2 &gt; 1, tidak ada dua vektor e_n berbeda yang jatuh dalam bola terbuka berjari-jari 1/2 yang sama. Maka penutup B̄(0, 1) oleh {B(x, 1/2) : x ∈ B̄(0, 1)} tidak dapat memiliki subpenutup berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa ‖e_1 − e_2‖_2 = √(1^2 + (−1)^2) = √2 ≈ 1,414 &gt; 1. Jadi B(e_1, 1/2) dan B(e_2, 1/2) saling lepas. Latihan: adaptasi argumen ini untuk menunjukkan bola satuan tertutup di c_0 (barisan konvergen ke 0 dengan norma sup) juga tidak kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Riesz secara penuh untuk semua ruang Banach berdimensi tak hingga; cukup contoh eksplisit ℓ^2 dan c_0.</p>
  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai motivasi kuat bagi konsep keterbatasan total (totally bounded) di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi teorema Heine-Borel dari ℝ^n ke ruang metrik berdimensi tak hingga tanpa memeriksa keterbatasan total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Subruang tertutup di dalam ruang kompak</h2></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa sifat kompak selalu diwariskan ke bawah oleh setiap himpunan bagian yang tertutup, tanpa memerlukan asumsi Hausdorff.</p>
  <details>
  <summary><h3>A. Teorema pewarisan ke subruang tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan satu dari dua teorema pewarisan paling dasar dalam topologi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan kekompakan himpunan tertutup F ⊆ X langsung dari kekompakan ruang induk X.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan tertutup F ⊆ X, komplemen terbuka X \ F, penambahan satu anggota penutup untuk menutup X \ F.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X kompak dan F ⊆ X tertutup, maka F kompak (Munkres, 2000, Teorema 26.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) ambil koleksi terbuka {U_α} di X yang menutupi F; (2) tambahkan X \ F sehingga menjadi penutup terbuka seluruh X; (3) ambil subpenutup berhingga; (4) buang X \ F bila muncul untuk menyisakan subpenutup berhingga bagi F.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^1 yang kompak, busur tertutup {e^{iθ} : 0 ≤ θ ≤ π/3} otomatis kompak karena tertutup. Latihan: buktikan Teorema 26.2 kembali menggunakan karakterisasi FIP (Subbab 2.B) dalam 3 kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim arah sebaliknya (F kompak ⇒ F tertutup), karena arah balik membutuhkan syarat Hausdorff (Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Berakar pada Lemma 26.1 (Subbab 1.D) dan menjadi langkah penting bagi bukti Heine-Borel di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan syarat 'X harus Hausdorff' saat membuktikan F tertutup ⇒ F kompak, padahal tidak diperlukan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus khusus himpunan penutup (closure) yang termuat dalam kompak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kegunaan praktis pewarisan tertutup ketika suatu himpunan A ⊆ K berada di dalam ruang kompak K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kekompakan A dengan cukup menunjukkan bahwa A tertutup dalam topologi subruang K.</p>
  <h4>Poin bahasan</h4>
  <p>Penutup relatif cl_K(A) = cl_X(A) ∩ K, serta hubungan A tertutup di X ⇒ A tertutup di K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika A ⊆ K dengan K kompak dan A tertutup di X (atau cukup di K), maka A kompak (Willard, 1970, Teorema 17.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: gunakan sifat topologi subruang bahwa F tertutup di K ⇔ F = E ∩ K untuk suatu E tertutup di X. Bila A = E ∩ K, terapkan Teorema 26.2 pada subruang kompak K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = {(x, y) ∈ [0, 1]^2 : x^2 + y^2 ≤ 1} adalah irisan bola tertutup dengan [0, 1]^2 yang kompak, maka A kompak tanpa membangun penutup dari awal. Latihan: buktikan himpunan nol f^{−1}({0}) dari fungsi kontinu f : [0, 1] → ℝ selalu kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan A itu sendiri adalah ruang induk keseluruhan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat cepat bagi bukti kekompakan himpunan level fungsi kontinu pada Bab 7 dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira A harus terbuka di K agar mewarisi kekompakan.</p>
  </details>
  <details>
  <summary><h3>C. Irisan sembarang himpunan tertutup di dalam ruang kompak</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kestabilan kekompakan terhadap operasi irisan keluarga sembarang (termasuk tak terhitung).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa irisan tak hingga himpunan tertutup dalam ruang kompak selalu kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Keluarga tertutup {F_α}_{α ∈ I} di ruang kompak X, fakta bahwa ⋂_{α ∈ I} F_α selalu tertutup di X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X kompak dan setiap F_α tertutup di X, maka ⋂_{α ∈ I} F_α kompak (Engelking, 1989, §3.1.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) gunakan aksioma topologi bahwa irisan sembarang himpunan tertutup tetap tertutup; (2) terapkan Teorema 26.2 Subbab 5.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan Cantor C = ⋂_{n=0}^∞ C_n adalah irisan menurun dari gabungan berhingga selang tertutup di [0, 1], maka C langsung terbukti kompak. Latihan: buktikan himpunan titik tetap {x ∈ [0, 1] : f(x) = x} dari fungsi kontinu f : [0, 1] → [0, 1] pasti kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ketidakkosongan irisan (yang memerlukan FIP di Subbab 2.B–2.C).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi gabungan berhingga Subbab 3.E dan menjadi alasan kekompakan himpunan Cantor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahartikan 'irisan kompak' sebagai berlaku untuk gabungan tak berhingga himpunan tertutup juga.</p>
  </details>
  <details>
  <summary><h3>D. Himpunan bagian klopen (tertutup sekaligus terbuka)</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi hubungan antara pewarisan kompak dan komponen terhubung ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap himpunan klopen dan setiap komponen terhubung dalam ruang kompak bersifat kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan klopen (tertutup sekaligus terbuka), komponen terhubung C(x) yang selalu tertutup (merujuk Buku 11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang kompak X, setiap himpunan klopen dan setiap komponen terhubung C(x) adalah kompak (Munkres, 2000, §25–26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: gunakan fakta dari Buku 11 bahwa penutup cl(C(x)) tetap terhubung sehingga C(x) = cl(C(x)) selalu tertutup di X; kemudian terapkan Teorema 26.2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada himpunan Cantor C, setiap irisan C ∩ [a, b] dengan a, b ∉ C bersifat klopen dan kompak. Latihan: buktikan bahwa jika X kompak dan setiap komponennya terbuka, maka X hanya memiliki berhingga banyak komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat keterhubungan dan definisi komponen dirujuk penuh ke Buku 11 tanpa diturunkan ulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung materi Buku 11 (Keterhubungan) dengan pewarisan kompak di Buku 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen jalur (path component) selalu tertutup sehingga otomatis kompak.</p>
  </details>
  <details>
  <summary><h3>E. Subruang kompak versus subruang terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas batas mengapa pewarisan kekompakan pada umumnya gagal untuk himpunan bagian terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh ruang kompak yang memiliki subruang terbuka tak kompak dan syarat ketika subruang terbuka kebetulan kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang terbuka U ⊆ X, pengecualian ketika U juga tertutup (klopen) atau X memiliki topologi kofinit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum U terbuka dan X kompak tidak menjamin U kompak (contoh: (0, 1) ⊆ [0, 1]) (Steen &amp; Seebach, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: periksa apakah batas ∂U = cl(U) \ U kosong atau apakah semua penutup terbuka dari U tetap terhenti dalam berhingga langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di S^1 yang kompak, U = S^1 \ {p} homeomorfik dengan ℝ sehingga tidak kompak. Sebaliknya, pada (ℝ, T_cof) setiap himpunan terbuka tetap kompak. Latihan: buktikan bahwa jika ruang Hausdorff kompak X memiliki subruang terbuka U yang kompak, maka U wajib klopen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kekompakan lokal (milik Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan kebutuhan syarat Hausdorff pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap subruang terbuka dalam ruang kompak selalu kompak karena 'berukuran lebih kecil'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Subruang kompak di dalam ruang Hausdorff</h2></summary>
<p><strong>Catatan:</strong> Membalik arah pewarisan Bab 5 dengan memasukkan aksioma Hausdorff (T_2) sebagai syarat pengunci agar himpunan kompak otomatis tertutup.</p>
  <details>
  <summary><h3>A. Memisahkan satu titik dari himpunan kompak</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lemma pemisahan kuat yang memungkinkan pemakaian teknik penutup terbuka pada aksioma Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonstruksi dua himpunan terbuka saling lepas U dan V yang memisahkan titik y ∉ K dari himpunan kompak K.</p>
  <h4>Poin bahasan</h4>
  <p>Aksioma T_2 (Hausdorff), pasangan terbuka (U_x, V_x) untuk tiap x ∈ K dengan x ∈ V_x dan y ∈ U_x, irisan berhingga U = ⋂_{i=1}^n U_{x_i}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X Hausdorff, K ⊆ X kompak, dan y ∉ K, maka ∃U, V ∈ T_X dengan y ∈ U, K ⊆ V, dan U ∩ V = ∅ (Munkres, 2000, Lemma 26.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) untuk tiap x ∈ K, pisahkan x dari y oleh V_x dan U_x saling lepas; (2) tutup K dengan {V_x}; (3) ambil subpenutup berhingga V_{x_1}, …, V_{x_n}; (4) tetapkan V = ⋃ V_{x_i} dan U = ⋂ U_{x_i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ℝ, pisahkan y = 2 dari K = [0, 1] dengan V = (−1, 3/2) dan U = (7/4, 3). Latihan: lakukan konstruksi eksplisit pemisahan U dan V bagi titik y = −1 dari K = {0} ∪ {1/n : n ∈ ℕ}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memisahkan satu titik dari himpunan kompak; pemisahan dua himpunan kompak saling lepas dibahas di Subbab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan utama bagi pembuktian K tertutup (Subbab 6.B) dan sifat normalitas ruang kompak Hausdorff (Subbab 6.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil U = ⋂_{x ∈ K} U_x tanpa mengurangi ke subkoleksi berhingga, padahal irisan tak berhingga himpunan terbuka belum tentu terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Teorema himpunan kompak dalam ruang Hausdorff selalu tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hasil fundamental bahwa kekompakan memaksa ketertutupan di setiap ruang T_2 (termasuk semua ruang metrik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan ketertutupan K secara langsung dari Lemma 26.4 dengan membuktikan komplemennya terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen X \ K, lingkungan terbuka U_y ⊆ X \ K untuk setiap y ∈ X \ K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X Hausdorff dan K ⊆ X kompak, maka K tertutup di X (Munkres, 2000, Teorema 26.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: ambil sembarang y ∈ X \ K. Menurut Lemma 26.4, terdapat himpunan terbuka U_y dan V_y saling lepas dengan y ∈ U_y dan K ⊆ V_y. Akibatnya y ∈ U_y ⊆ X \ K, sehingga X \ K terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap subruang kompak dari ℝ^n pasti tertutup (misalnya citra kontinu dari [0, 1] di ℝ^2). Latihan: jelaskan mengapa dalam ruang metrik, kita tidak mungkin memiliki barisan di himpunan kompak K yang konvergen ke titik di luar K.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat ketertutupan gagal tanpa syarat Hausdorff (lihat Subbab 6.C).</p>
  <h4>Keterkaitan</h4>
  <p>Berakar pada Subbab 6.A; menjadi separuh kunci bagi pembuktian kriteria homeomorfisme di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa hipotesis Hausdorff lalu mengklaim himpunan kompak selalu tertutup di semua ruang topologi.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa syarat Hausdorff tidak boleh dibuang</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketajaman Teorema 26.3 lewat contoh eksplisit ruang T_1 (kofinit) dan ruang non-T_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan himpunan kompak yang gagal tertutup pada ruang non-Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang kofinit (ℝ, T_cof), himpunan K = ℕ yang kompak namun tak tertutup (karena komplemennya tak berhingga).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang non-Hausdorff X, himpunan kompak K dapat gagal tertutup bahkan ketika X memenuhi T_1 (Willard, 1970, §17.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) pastikan K kompak di X; (2) periksa X \ K apakah terbuka menurut topologi T_X; (3) bila tidak, K adalah contoh tandingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (ℝ, T_cof), himpunan K = [0, 1] kompak (setiap subruang kofinit kompak), tetapi ℝ \ [0, 1] tak berhingga sehingga [0, 1] tidak tertutup; penutupnya adalah seluruh ℝ. Latihan: berikan contoh himpunan kompak yang tidak tertutup pada garis dengan dua titik asal (line with two origins).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci klasifikasi ruang separasi T_0 sampai T_4 menjadi milik Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan Subbab 6.B dan mempersiapkan Bab 17 (contoh tandingan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka syarat T_1 (singleton tertutup) sudah cukup agar himpunan kompak pasti tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Memisahkan dua himpunan kompak saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Memperluas Lemma 26.4 dari titik versus kompak menjadi dua himpunan kompak saling lepas di ruang Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap dua himpunan kompak saling lepas A, B ⊆ X (Hausdorff) memiliki lingkungan terbuka saling lepas.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan kompak A, B dengan A ∩ B = ∅, keluarga pasangan terbuka (U_y, V_y) memisahkan tiap y ∈ B dari A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X Hausdorff dan A, B ⊆ X kompak dengan A ∩ B = ∅, maka ∃U, V ∈ T_X dengan A ⊆ U, B ⊆ V, dan U ∩ V = ∅ (Munkres, 2000, Latihan 26.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: untuk tiap y ∈ B, pakai Lemma 26.4 untuk mendapatkan U_y ⊇ A dan V_y ∋ y saling lepas. Tutup B dengan {V_y}, ambil subpenutup berhingga V_{y_1}, …, V_{y_m}, lalu set V = ⋃ V_{y_j} dan U = ⋂ U_{y_j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ℝ^2, pisahkan lingkaran S^1 dari sumbu-x yang terpotong [−1/2, 1/2] × {0} memakai annulus dan selang terbuka. Latihan: buktikan bahwa jika A dan B kompak saling lepas di ruang metrik, maka dist(A, B) = inf{d(a, b) : a ∈ A, b ∈ B} &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Jarak metrik eksplisit akan dipakai kembali di Bab 16; di sini fokus murni pada pemisahan topologis.</p>
  <h4>Keterkaitan</h4>
  <p>Secara langsung melahirkan bukti bahwa setiap ruang Hausdorff kompak bersifat normal (Subbab 6.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Berpikir bahwa dua himpunan tertutup saling lepas saja selalu punya jarak positif di ruang metrik umum.</p>
  </details>
  <details>
  <summary><h3>E. Setiap ruang Hausdorff kompak bersifat normal (T_4)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana gabungan Subbab 5.A dan 6.D mengangkat sifat separasi ruang dari T_2 langsung menjadi T_4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang Hausdorff kompak memenuhi aksioma regularitas (T_3) dan normalitas (T_4).</p>
  <h4>Poin bahasan</h4>
  <p>Aksioma normalitas (setiap dua himpunan tertutup saling lepas dapat dipisahkan oleh dua himpunan terbuka saling lepas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X kompak dan Hausdorff, maka X normal (T_4) dan reguler (T_3) (Munkres, 2000, Teorema 32.3; Willard, 1970, Teorema 17.10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: ambil A, B tertutup saling lepas di X. Karena X kompak, Teorema 26.2 membuat A dan B kompak. Karena X Hausdorff dan A ∩ B = ∅, Subbab 6.D langsung menghasilkan lingkungan terbuka saling lepas U ⊇ A dan V ⊇ B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang tertutup [0, 1], bola tertutup B̄^n, dan torus T^2 = S^1 × S^1 seluruhnya normal tanpa perlu mendefinisikan metrik terlebih dulu. Latihan: buktikan bahwa dari sifat normalitas ini, dua titik berbeda dapat dipisahkan oleh lingkungan tertutup saling lepas.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Urysohn dan Tietze sebagai konsekuensi lanjut normalitas menjadi milik cabang Separasi (Buku 15–16).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan jembatan penting ke teori separasi dan teorema metrisasi Urysohn.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa normalitas tidak otomatis dimiliki oleh ruang Hausdorff tak kompak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Citra kontinu dan pelestarian kekompakan</h2></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa kekompakan adalah sifat topologis kuat yang terpelihara di bawah setiap pemetaan kontinu, bukan hanya homeomorfisme.</p>
  <details>
  <summary><h3>A. Teorema citra kontinu ruang kompak adalah kompak</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema inti pelestarian kekompakan oleh fungsi kontinu f : X → Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis ulang penutup terbuka di Y melalui prapeta (preimage) kontinu ke X untuk menghasilkan subpenutup berhingga di Y.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan kontinu f : X → Y, prapeta f^{−1}(U) yang terbuka di X, hubungan f(f^{−1}(U)) ⊆ U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f : X → Y kontinu dan X kompak, maka f(X) kompak di Y (Munkres, 2000, Teorema 26.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) ambil penutup terbuka {U_α} bagi f(X) di Y; (2) koleksi {f^{−1}(U_α)} adalah penutup terbuka bagi X karena f kontinu; (3) ambil subpenutup berhingga f^{−1}(U_1), …, f^{−1}(U_n); (4) maka U_1, …, U_n menutupi f(X).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta γ(t) = (cos t, sin t) dari [0, 2π] ke ℝ^2 membuktikan lingkaran S^1 kompak tanpa membangun penutup pada S^1 langsung. Latihan: buktikan bahwa jika A ⊆ X kompak dan f : X → Y kontinu, maka f(A) kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim prapeta kontinu f^{−1}(K) dari himpunan kompak K selalu kompak (lihat Subbab 7.E).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar Teorema Pemetaan Tertutup (Bab 8) dan Teorema Nilai Ekstrem (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap f(U) terbuka (pemetaan terbuka) alih-alih memakai prapeta f^{−1}(U) yang benar-benar dijamin terbuka oleh kekontinuan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus f kontinu ke ℝ: keterbatasan citra</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Subbab 7.A ke kodomain ℝ untuk segera menjamin bahwa f(X) tertutup dan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa fungsi kontinu bernilai real pada ruang kompak tidak mungkin melampaui nilai batas tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Kodomain Hausdorff ℝ, keterbatasan himpunan kompak di ℝ (ditutup oleh (−n, n)), eksistensi supremum dan infimum terhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X kompak dan f : X → ℝ kontinu, maka f(X) kompak, tertutup, dan terbatas di ℝ (Willard, 1970, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: f(X) kompak (Subbab 7.A). Tutup f(X) dengan {(−n, n) : n ∈ ℕ}; subpenutup berhingga memberi M = max n_i sehingga |f(x)| &lt; M untuk semua x ∈ X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 1/(x^2 + y^2 + 1) pada bola tertutup B̄(0, 5) terbatas; sebaliknya f(x) = 1/x pada (0, 1) tidak terbatas karena domain (0, 1) tak kompak. Latihan: tunjukkan apakah g(x) = tan(x) kontinu pada (−π/2, π/2) memungkiri sifat ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan pencapaian nilai maksimum/minimum di sini secara penuh (dibahas khusus di Bab 16; versi kalkulus pada [a, b] di Calculus Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 7.A dengan sifat garis real yang dikembangkan pada Bab 10 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kekontinuan f pada titik batas domain sebelum menyimpulkan citranya terbatas.</p>
  </details>
  <details>
  <summary><h3>C. Kestabilan kekompakan terhadap homeomorfisme dan hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kekompakan turun otomatis ke setiap ruang kuosien (quotient space) dan terpelihara oleh homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika X kompak dan π : X → X/∼ adalah peta kuosien kontinu surjektif, maka X/∼ kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Peta kuosien surjektif π : X → Y, homeomorfisme f : X → Y, identifikasi tepi seperti [0, 1]/∼ ≅ S^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap citra kuosien kontinu dari ruang kompak selalu kompak (Munkres, 2000, §22 &amp; §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: peta kuosien π bersifat kontinu dan surjektif menurut definisi topologi kuosien; terapkan Teorema 26.5 sehingga π(X) = X/∼ kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi [0, 1]^2 kompak, sehingga torus T^2, pita Möbius, dan bidang proyektif nyata ℝP^2 (sebagai kuosien S^2 dengan identifikasi antipodal) semuanya otomatis kompak. Latihan: buktikan bahwa jika X dan Y homeomorfik dan X kompak, maka Y pasti kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail konstruksi topologi kuosien dan aksioma identifikasi dirujuk ke Buku 09–10 cabang Topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kegunaan Teorema 26.5 pada geometri permukaan dan manifold topologis di cabang berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka ruang kuosien dari ruang kompak Hausdorff otomatis tetap Hausdorff (faktanya perlu syarat tambahan!).</p>
  </details>
  <details>
  <summary><h3>D. Peta fungsi dari ruang kompak ke ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi keterbatasan dramatis citra kontinu ketika kodomain tidak terhubung dan bersifat diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap fungsi kontinu dari ruang kompak X ke ruang diskrit D hanya mengambil berhingga banyak nilai.</p>
  <h4>Poin bahasan</h4>
  <p>Kodomain diskrit D, penutup terbuka singleton {{d} : d ∈ D}, ketidakterbatasan citra yang dilarang oleh kekompakan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X kompak, D diskrit, dan f : X → D kontinu, maka f(X) berhingga (Engelking, 1989, §3.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: menurut Subbab 7.A, f(X) kompak di D. Menurut Subbab 4.A, satu-satunya himpunan kompak di ruang diskrit adalah himpunan berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah fungsi kontinu bernilai bilangan bulat f : [0, 1] ∪ [2, 3] → ℤ hanya memiliki maksimal 2 nilai berbeda (karena tiap selang terhubung konstan). Pada ruang Cantor C, fungsi kontinu f : C → ℤ selalu bernilai berhingga. Latihan: buktikan fungsi kontinu f : S^1 → ℕ mustahil surjektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji keterhubungan domain (jika X terhubung, citranya malah tepat 1 titik sesuai Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Subbab 4.A dan Subbab 7.A sebagai contoh cepat uji ketidakmungkinan fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahgunakan hasil ini pada kodomain ℚ yang bukan ruang diskrit (misalnya identitas pada himpunan tertentu).</p>
  </details>
  <details>
  <summary><h3>E. Prapeta himpunan kompak tidak selalu kompak</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kekeliruan umum dengan membedakan sifat pelestarian citra versus prapeta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberi contoh fungsi kontinu f yang memiliki prapeta kompak yang tak kompak, serta mengenalkan istilah peta proper (sejati).</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta f^{−1}(K), definisi peta proper (f^{−1}(K) kompak untuk setiap K kompak), contoh peta konstan pada ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum f kontinu dan K ⊆ Y kompak tidak menjamin f^{−1}(K) kompak (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji counterexample: pilih f : ℝ → {0} (fungsi konstan) dan K = {0} kompak; maka f^{−1}({0}) = ℝ tak kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = sin(x) dari ℝ ke ℝ memetakan prapeta f^{−1}({0}) = πℤ yang tak kompak. Sebaliknya, peta inklusi tertutup dan polinomial non-konstan p : ℂ → ℂ bersifat proper. Latihan: buktikan bahwa jika domain X sendiri kompak dan Y Hausdorff, maka setiap fungsi kontinu f : X → Y otomatis proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori lengkap peta proper pada ruang kompak lokal diserahkan ke Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan pelestarian kekompakan maju (Bab 7) dari sifat tertutup dan proper (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena f^{−1}(U) terbuka untuk U terbuka, maka f^{−1}(K) juga pasti kompak untuk K kompak.</p>
  </details>
  <details>
  <summary><h3>F. Contoh penyangkalan: ketiadaan kekontinuan merusak kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan ketajaman hipotesis kekontinuan dalam Teorema 26.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan fungsi tak kontinu dari [0, 1] ke ℝ yang citranya tidak kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Diskontinuitas loncatan atau asimtot vertikal, fungsi f(x) = 1/x untuk x &gt; 0 dan f(0) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f : X → Y gagal kontinu walau hanya di satu titik, f(X) bisa gagal kompak (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: bangun f pada [0, 1] yang meledak di dekat 0 atau membuang satu titik ujung dari citra.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 1/x untuk x ∈ (0, 1] dan f(0) = 0 memetakan [0, 1] kompak ke {0} ∪ [1, ∞) yang tak terbatas dan tak kompak. Contoh terbatas: g(x) = x untuk x ∈ (0, 1) dan g(0) = g(1) = 1/2 memetakan [0, 1] ke (0, 1) yang tak tertutup. Latihan: rancang bijeksi tak kontinu dari [0, 1] ke (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi semicontinuous secara luas (disinggung singkat pada Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan melengkapi ketiga hipotesis Teorema 26.5 dan membuka jalan ke Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecek kekontinuan hanya di interior (0, 1) lalu mengabaikan titik ujung 0 atau 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Teorema pemetaan tertutup dan kriteria homeomorfisme</h2></summary>
<p><strong>Catatan:</strong> Menyatukan hasil Bab 5, 6, dan 7 untuk mendapatkan salah satu teorema kerja paling sering dipakai: bijeksi kontinu dari kompak ke Hausdorff pasti homeomorfisme.</p>
  <details>
  <summary><h3>A. Peta kontinu dari kompak ke Hausdorff adalah peta tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa citra setiap himpunan tertutup di bawah f : X → Y (kompak → Hausdorff) selalu tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah sebuah peta kontinu bersifat tertutup menggunakan kombinasi tiga teorema sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi peta tertutup (F tertutup di X ⇒ f(F) tertutup di Y), rantai implikasi: F tertutup ⇒ F kompak ⇒ f(F) kompak ⇒ f(F) tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X kompak, Y Hausdorff, dan f : X → Y kontinu, maka f adalah peta tertutup (Munkres, 2000, Teorema 26.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti 3 baris: (1) F ⊆ X tertutup ⇒ F kompak (Teorema 26.2); (2) f kontinu ⇒ f(F) kompak di Y (Teorema 26.5); (3) Y Hausdorff ⇒ f(F) tertutup di Y (Teorema 26.3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta proyeksi π_1 : X × Y → X selalu merupakan peta tertutup bila Y kompak dan X Hausdorff (akan diperkuat dengan Lemma Tube di Bab 9). Latihan: berikan contoh peta kontinu dari [0, 1] ke ruang tak Hausdorff yang gagal menjadi peta tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut f bijektif maupun terbuka; sifat terbuka tidak otomatis berlaku (misalnya f(x) = x^2 pada [−1, 1] ke [0, 1]).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkai Subbab 5.A, 6.B, dan 7.A secara langsung menjadi batu penjuru Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap f kontinu dari kompak ke Hausdorff otomatis merupakan peta terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Bijeksi kontinu kompak → Hausdorff adalah homeomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema emas homeomorfisme yang menghapus kebutuhan memeriksa kekontinuan invers secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi homeomorfisme antara dua ruang cukup dengan memeriksa kekontinuan, bijektivitas, kompak, dan Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi invers f^{−1} : Y → X, ekuivalensi kekontinuan f^{−1} dengan sifat tertutup f untuk fungsi bijektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f : X → Y bijektif kontinu dengan X kompak dan Y Hausdorff, maka f adalah homeomorfisme (Munkres, 2000, Teorema 26.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: untuk membuktikan f^{−1} kontinu, cukup tunjukkan (f^{−1})^{−1}(F) = f(F) tertutup di Y untuk setiap F tertutup di X. Ini persis isi Subbab 8.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta f : [0, 2π) → S^1 tidak memenuhi syarat kompak sehingga gagal homeomorfisme; tetapi peta kuosien g : [0, 1]/{0∼1} → S^1 bijektif kontinu dari ruang kompak ke Hausdorff sehingga otomatis homeomorfisme. Latihan: buktikan bahwa f : [0, 1] → f([0, 1]) ⊆ ℝ^3 berupa kurva injektif kontinu selalu merupakan homeomorfisme ke citranya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyatakan syarat Y Hausdorff mutlak perlu (contoh tandingan di Subbab 8.C).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat pembuktian utama bagi homeomorfisme ruang kuosien dan embedding topologis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Teorema 26.6 pada domain tak kompak seperti ℝ atau [0, 2π).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa masing-masing hipotesis tidak boleh dilepas</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketajaman Teorema 26.6 dengan melepaskan tepat satu syarat setiap kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun contoh tandingan eksplisit bagi setiap hipotesis yang dilepas (kompak, Hausdorff, bijektif, kontinu).</p>
  <h4>Poin bahasan</h4>
  <p>Tiga contoh tandingan standar: f : [0, 2π) → S^1 (gagal kompak), identitas (X, T_disk) → (X, T_ind) (gagal Hausdorff), peta konstan (gagal bijektif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Melepaskan salah satu dari (i) X kompak, (ii) Y Hausdorff, (iii) f kontinu, atau (iv) f bijektif menggugurkan jaminan homeomorfisme (Willard, 1970, Teorema 17.14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pelepasan: (1) lepas kompak: f(t) = (cos t, sin t) pada [0, 2π) → S^1; (2) lepas Hausdorff: id : [0, 1] → ([0, 1], T_cof); (3) lepas kontinu: tukar posisi satu titik pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada id : [0, 1] → ([0, 1], T_cof), domain kompak, fungsi bijektif kontinu, tetapi kodomain tak Hausdorff; himpunan [0, 1/2] tertutup di domain namun tidak tertutup di T_cof sehingga inversnya tak kontinu. Latihan: temukan contoh bijeksi kontinu dari ruang tak kompak ke ruang kompak Hausdorff yang bukan homeomorfisme.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang k-space atau peta kuosien umum yang lebih lemah.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas batas Subbab 8.B dan memperkaya daftar contoh tandingan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka cukup X dan Y sama-sama kompak saja tanpa memeriksa apakah Y Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Ketunggalan topologi Hausdorff kompak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat kekakuan ekstrem topologi yang sekaligus kompak dan Hausdorff pada suatu himpunan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dua topologi Hausdorff kompak pada himpunan yang sama tidak mungkin saling bertingkat ketat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan inklusi topologi T_1 ⊆ T_2, peta identitas id : (X, T_2) → (X, T_1) yang selalu kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika T_1 ⊆ T_2 keduanya adalah topologi pada X sedemikian sehingga (X, T_2) kompak dan (X, T_1) Hausdorff, maka T_1 = T_2 (Engelking, 1989, §3.1.14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: peta id : (X, T_2) → (X, T_1) bijektif dan kontinu (karena T_1 ⊆ T_2). Menurut Teorema 26.6, id adalah homeomorfisme sehingga T_1 = T_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kita tidak bisa memperhalus topologi biasa pada [0, 1] dengan tetap menjaga kekompakannya (seperti kasus Sorgenfrey Subbab 4.E yang menghancurkan kekompakan), dan tidak bisa memperkasarnya dengan tetap menjaga sifat Hausdorff. Latihan: gunakan hasil ini untuk menjelaskan mengapa setiap topologi Hausdorff yang lebih kasar dari T_biasa pada S^1 pasti sama dengan T_biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk perbandingan inklusi T_1 ⊆ T_2; dua topologi Hausdorff kompak yang tak sebanding bisa tetap ada pada himpunan sama.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan akibat langsung dan elegan dari Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap himpunan hanya memiliki tepat satu topologi Hausdorff kompak (padahal ada banyak yang tidak saling memuat).</p>
  </details>
  <details>
  <summary><h3>E. Embedding (penyematan) topologis ruang kompak</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema 26.6 untuk membenamkan ruang kompak ke dalam ruang Hausdorff tanpa memeriksa invers pada citra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap fungsi injektif kontinu f : X → Y dari ruang kompak X ke ruang Hausdorff Y adalah embedding.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi embedding topologis (homeomorfisme ke subruang f(X) ⊆ Y), sifat Hausdorff yang otomatis turun ke subruang f(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi injektif kontinu f : X → Y dengan X kompak dan Y Hausdorff adalah embedding topologis (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: batasi kodomain ke f(X) dengan topologi subruang. Karena subruang ruang Hausdorff tetap Hausdorff, f : X → f(X) bijektif kontinu dari kompak ke Hausdorff, maka homeomorfisme.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta f(t) = (cos t, sin t, sin 2t) dari S^1 ke ℝ^3 (kurva simpul sederhana) injektif kontinu dari kompak ke Hausdorff sehingga otomatis embedding. Latihan: tunjukkan mengapa syarat injektif pada peta kontinu g : S^2 → ℝ^3 cukup untuk menjamin ia memetakan bola secara homeomorfik ke citranya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas embedding halus/diferensial (memerlukan syarat imersi di cabang Manifold).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mempersiapkan argumen produk pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim embedding kurva kontinu pada domain terbuka (0, 1) selalu otomatis tanpa memeriksa batasnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kekompakan hasil kali berhingga dan Lemma Tube</h2></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa hasil kali dua ruang kompak (dan karenanya berhingga banyak) tetap kompak melalui Lemma Tube.</p>
  <details>
  <summary><h3>A. Lemma Tube (tabung)</h3></summary>
  <p><strong>Catatan:</strong> Membangun alat geometris dan topologis untuk mengapit irisan {x_0} × Y dengan satu strip terbuka W × Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Lemma Tube dan menggunakannya untuk menurunkan sifat tertutup peta proyeksi π_1.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi produk pada X × Y, strip (tabung) W × Y dengan W terbuka memuat x_0, kondisi Y kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y kompak dan N ⊆ X × Y himpunan terbuka memuat irisan {x_0} × Y, maka ∃W ∈ T_X dengan x_0 ∈ W dan W × Y ⊆ N (Munkres, 2000, Lemma 26.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) tiap (x_0, y) ∈ N punya kotak basis U_y × V_y ⊆ N; (2) koleksi {V_y} menutupi ruang kompak Y, pilih subpenutup berhingga V_1, …, V_n; (3) set W = ⋂_{i=1}^n U_i yang terbuka dan memuat x_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ℝ × [0, 1], himpunan terbuka N = {(x, y) : |x| &lt; 1/(y+1)} memuat {0} × [0, 1]; tabung (−1/3, 1/3) × [0, 1] termuat di N. Latihan: buktikan Lemma Tube gagal untuk N = {(x, y) : |x| &lt; 1/(y+1)} pada ℝ × [0, ∞) (ketika Y = [0, ∞) tak kompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membutuhkan kekompakan Y, tidak menuntut X kompak maupun Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan mesin utama pembuktian kekompakan X × Y di Subbab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil W = ⋂_{y ∈ Y} U_y tanpa mereduksi ke subpenutup berhingga bagi Y.</p>
  </details>
  <details>
  <summary><h3>B. Kekompakan hasil kali dua ruang kompak X × Y</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa produk Cartesius dua ruang kompak selalu kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun subpenutup berhingga bagi X × Y menggunakan Lemma Tube dan kekompakan X.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi produk X × Y, himpunan terbuka N_x berupa gabungan berhingga anggota penutup 𝒞 yang menutupi {x} × Y, tabung W_x × Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X dan Y kompak, maka X × Y kompak (Munkres, 2000, Teorema 26.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) ambil penutup terbuka 𝒞 dari X × Y; (2) untuk tiap x ∈ X, irisan {x} × Y ≅ Y kompak sehingga tertutup berhingga anggota 𝒞 dengan gabungan N_x; (3) pakai Lemma Tube untuk memperoleh W_x × Y ⊆ N_x; (4) tutup X dengan {W_x}, ambil subpenutup berhingga W_{x_1}, …, W_{x_m}; (5) gabungkan semua anggota 𝒞 pembentuk N_{x_1}, …, N_{x_m}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak tertutup [a, b] × [c, d], silinder S^1 × [0, 1], dan torus T^2 = S^1 × S^1 seluruhnya kompak. Latihan: gunakan argumen Lemma Tube untuk menunjukkan bahwa proyeksi π_1 : X × Y → X adalah peta tertutup saat Y kompak (tanpa syarat X kompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hasil kali tak berhingga (Teorema Tychonoff adalah milik Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Berakar pada Subbab 9.A dan diinduksikan ke produk berhingga pada Subbab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim subpenutup berhingga X × Y dapat langsung diambil sebagai U_i × V_j padahal penutup 𝒞 bisa bukan kotak basis.</p>
  </details>
  <details>
  <summary><h3>C. Induksi ke hasil kali berhingga X_1 × … × X_n</h3></summary>
  <p><strong>Catatan:</strong> Memperluas kekompakan produk dua ruang ke sebarang bilangan asli n ≥ 1 ruang kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kekompakan kubus [0, 1]^n, torus n-dimensi T^n, dan ruang balok di ℝ^n.</p>
  <h4>Poin bahasan</h4>
  <p>Asosiatif topologi produk (X_1 × … × X_{n−1}) × X_n ≅ X_1 × … × X_n, induksi matematika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X_1, …, X_n masing-masing kompak, maka ∏_{i=1}^n X_i kompak (Willard, 1970, Teorema 17.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: basis n = 1 jelas, n = 2 oleh Subbab 9.B; langkah induksi memanfaatkan homeomorfisme (∏_{i=1}^{n−1} X_i) × X_n ≅ ∏_{i=1}^n X_i dan Subbab 7.C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak tertutup ∏_{i=1}^n [a_i, b_i] di ℝ^n kompak; hasil ini menjadi tulang punggung pembuktian Teorema Heine-Borel di ℝ^n (Bab 10). Latihan: buktikan bahwa jika hasil kali tak kosong ∏_{i=1}^n X_i kompak, maka setiap faktor X_i wajib kompak (pakai proyeksi kontinu π_i).</p>
  <h4>Batas Cakupan</h4>
  <p>Berhenti pada produk berhingga; produk terhitung maupun tak terhitung memakai topologi produk umum di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bukti langsung Heine-Borel untuk ℝ^n pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan induksi membuktikan produk tak terhitung juga kompak (induksi hanya berlaku untuk n berhingga!).</p>
  </details>
  <details>
  <summary><h3>D. Konvers: proyeksi dan kekompakan faktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kekompakan hasil kali hanya mungkin terjadi jika seluruh ruang faktor tak kosong bersifat kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan arah balik Teorema 26.7 memakai peta proyeksi kontinu surjektif.</p>
  <h4>Poin bahasan</h4>
  <p>Peta proyeksi π_i : ∏ X_j → X_i, fakta π_i kontinu dan surjektif bila semua X_j ≠ ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk faktor tak kosong, ∏_{i=1}^n X_i kompak ⇔ setiap X_i kompak (Engelking, 1989, §3.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti arah (⇒): tiap π_i adalah fungsi kontinu surjektif ke X_i; gunakan Teorema 26.5 Subbab 7.A sehingga X_i = π_i(∏ X_j) kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder S^1 × ℝ tidak kompak karena π_2(S^1 × ℝ) = ℝ tidak kompak. Latihan: periksa apakah pernyataan tetap benar jika salah satu faktor X_k = ∅ (perhatikan bahwa produk yang memuat faktor kosong sama dengan ∅).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan syarat semua faktor tak kosong untuk memastikan proyeksi surjektif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup ekivalensi penuh kekompakan hasil kali berhingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pengecualian ketika salah satu faktor kosong.</p>
  </details>
  <details>
  <summary><h3>E. Teorema grafik tertutup untuk kodomain kompak Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Lemma Tube dan sifat kompak Hausdorff untuk menguji kekontinuan fungsi f : X → Y melalui grafiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika Y kompak Hausdorff, maka f : X → Y kontinu ⇔ grafik Γ(f) tertutup di X × Y.</p>
  <h4>Poin bahasan</h4>
  <p>Grafik fungsi Γ(f) = {(x, f(x)) : x ∈ X} ⊆ X × Y, proyeksi π_1 : X × Y → X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y kompak Hausdorff, maka f : X → Y kontinu ⇔ Γ(f) tertutup di X × Y (Munkres, 2000, Latihan 26.8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti arah (⇐): ambil himpunan tertutup B ⊆ Y. Maka Γ(f) ∩ (X × B) tertutup di X × Y. Karena Y kompak, proyeksi π_1 bersifat peta tertutup (Subbab 9.A), sehingga f^{−1}(B) = π_1(Γ(f) ∩ (X × B)) tertutup di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji fungsi f : [0, 1] → [0, 1] yang grafiknya diketahui tertutup di [0, 1]^2; maka f pasti kontinu. Sebaliknya, pada Y = ℝ tak kompak, g(x) = 1/x (x ≠ 0) dan g(0) = 0 memiliki grafik tertutup tetapi tidak kontinu. Latihan: buktikan arah (⇒) memakai sifat Hausdorff pada Y.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan versi topologis untuk Y kompak Hausdorff; Teorema Grafik Tertutup analisis fungsional berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Lemma Tube (Subbab 9.A) dengan uji kekontinuan praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat kekompakan kodomain Y lalu mengklaim grafik tertutup di ℝ^2 selalu berarti fungsi kontinu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kekompakan pada garis real ℝ dan teorema Heine-Borel</h2></summary>
<p><strong>Catatan:</strong> Membuktikan kekompakan selang tertutup [a, b] murni dari sifat kelengkapan supremum garis real dan menurunkannya ke ℝ^n.</p>
  <details>
  <summary><h3>A. Aksioma kelengkapan (least upper bound) bagi [a, b]</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kekompakan [a, b] secara langsung dengan aksioma supremum sistem bilangan real ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan himpunan S = {x ∈ [a, b] : [a, x] dapat ditutup berhingga anggota 𝒞} dan membuktikan sup S = b.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan S ⊆ [a, b], batas atas b, eksistensi c = sup S, lingkungan (c − ε, c + ε) ⊆ U_c ∈ 𝒞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang tertutup dan terbatas [a, b] ⊆ ℝ selalu kompak dalam topologi biasa (Munkres, 2000, Teorema 27.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) a ∈ S maka S ≠ ∅; (2) S terbatas atas oleh b, maka c = sup S ∈ [a, b]; (3) pilih U_c ∈ 𝒞 memuat c, ada ε &gt; 0 sehingga (c − ε, c + ε) ⊆ U_c; (4) pilih y ∈ S dengan c − ε &lt; y ≤ c; (5) tutup [a, y] dengan berhingga anggota 𝒞 lalu tambahkan U_c sehingga c ∈ S; (6) andaikan c &lt; b, maka titik z = min(b, c + ε/2) ∈ S, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1], jika penutup 𝒞 mengandung (0, 0,6), [0, 0,2), dan (0,5, 1], himpunan S berkembang bertahap hingga sup S = 1. Latihan: tuliskan bagian mana dari bukti ini yang gagal bila kita mengganti ℝ dengan ℚ.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan kekompakan [a, b] di ℝ; kekompakan ekstremum untuk aplikasi kalkulus menjadi milik Calculus Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batu penjuru pembuktian Teorema Heine-Borel di ℝ^n (Subbab 10.B–10.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'c ∈ S' otomatis mengikuti dari c = sup S tanpa menambahkan U_c terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Heine-Borel pada ℝ</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hasil Subbab 5.A, 6.B, dan 10.A menjadi karakterisasi eksak 'kompak ⇔ tertutup dan terbatas' di ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kekompakan himpunan bagian sembarang A ⊆ ℝ secara cepat dan ketat.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi terbatas di ℝ (∃M &gt; 0 sehingga A ⊆ [−M, M]), tertutup di ℝ, ekuivalensi penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ ℝ kompak ⇔ A tertutup dan terbatas di ℝ (Munkres, 2000, Teorema 27.3; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇒): kompak di Hausdorff ℝ ⇒ tertutup (Subbab 6.B); tutup A dengan {(−n, n)} ⇒ terbatas. Arah (⇐): terbatas ⇒ A ⊆ [−M, M] yang kompak (Subbab 10.A); tertutup ⇒ A kompak (Subbab 5.A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan Cantor C ⊆ [0, 1] tertutup dan terbatas ⇒ kompak; {n + 1/n : n ∈ ℕ} tertutup namun tak terbatas ⇒ tak kompak. Latihan: tentukan kekompakan A = {sin(1/x) : x ∈ (0, 1)} di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku spesifik untuk ℝ dengan topologi biasa, bukan topologi Sorgenfrey maupun topologi diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Berakar pada Subbab 5.A, 6.B, dan 10.A; diperluas ke ℝ^n pada Subbab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai 'tertutup dan terbatas' sebagai definisi kekompakan untuk ruang topologi umum.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Heine-Borel pada ℝ^n</h3></summary>
  <p><strong>Catatan:</strong> Memperluas karakterisasi Heine-Borel ke ruang Euclidean berdimensi berhingga n ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa himpunan A ⊆ ℝ^n kompak ⇔ tertutup dan terbatas dalam norma Euclidean maupun norma-p.</p>
  <h4>Poin bahasan</h4>
  <p>Bola tertutup dan kubus tertutup [−M, M]^n, kekompakan produk (Subbab 9.C), kesetaraan norma pada ℝ^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap n ∈ ℕ, A ⊆ ℝ^n kompak ⇔ A tertutup dan terbatas (Munkres, 2000, Teorema 27.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: A terbatas ⇒ ∃M &gt; 0 dengan A ⊆ [−M, M]^n. Menurut Subbab 9.C dan 10.A, [−M, M]^n kompak. Karena A tertutup, Subbab 5.A langsung menyimpulkan A kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola satuan S^{n−1} = {x ∈ ℝ^n : ‖x‖_2 = 1} tertutup (prapeta {1} fungsi norma kontinu) dan terbatas (‖x‖_2 ≤ 1) ⇒ kompak. Latihan: buktikan bahwa grup matriks ortogonal O(n) = {A ∈ ℝ^{n×n} : A^T A = I} kompak di ℝ^{n^2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku di ruang berdimensi tak hingga seperti ℓ^2 (dibandingkan di Subbab 4.F dan 13.E).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 9.C dan 10.B sebagai salah satu teorema paling terkenal di matematika.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengulangi argumen sup S satu-dimensi langsung pada ℝ^n tanpa memanfaatkan kubus produk [−M, M]^n.</p>
  </details>
  <details>
  <summary><h3>D. Pembuktian alternatif [a, b] melalui pembelahan dua (bisection)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bukti kontradiksi klasik Heine-Borel memakai selang bersarang agar pembaca menguasai kedua metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonstruksi barisan selang bersarang I_0 ⊇ I_1 ⊇ I_2 ⊇ … yang masing-masing gagal ditutup berhingga anggota.</p>
  <h4>Poin bahasan</h4>
  <p>Panjang |I_k| = (b − a)/2^k → 0, titik irisan tunggal c ∈ ⋂ I_k, penangkapan I_k ⊆ U_c untuk k cukup besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembelahan dua berturut-turut pada [a, b] menjamin satu titik akumulasi c sehingga ∀ε &gt; 0, ∃k dengan I_k ⊆ (c − ε, c + ε) (Willard, 1970, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: andaikan 𝒞 tidak punya subpenutup berhingga untuk I_0 = [a, b]. Bagi dua; minimal satu separuh I_1 juga gagal ditutup berhingga. Ulangi hingga mendapat titik c ∈ ⋂ I_k. Pilih U_c ∈ 𝒞 memuat c dan ε &gt; 0 dengan (c − ε, c + ε) ⊆ U_c. Untuk (b − a)/2^k &lt; ε, I_k ⊆ U_c (ditutup 1 anggota!), kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1] dengan ε = 0,05, setelah k = 5 pembelahan diperoleh panjang 1/32 = 0,03125 &lt; 0,05 sehingga I_5 termuat penuh di dalam satu U_c. Latihan: adaptasi metode bisection menjadi pembelahan empat (kuadran) langsung pada persegi [0, 1]^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Membuktikan fakta yang sama dengan Subbab 10.A menggunakan teknik bersarang yang juga berguna di analisis kompleks (Teorema Cauchy-Goursat).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 10.A dan memberi pengantar intuitif terhadap sifat keterbatasan total di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik c bisa saja berada di luar U_c padahal c ∈ [a, b] sehingga pasti ditutupi penutup 𝒞.</p>
  </details>
  <details>
  <summary><h3>E. Subruang kompak terhubung pada garis real ℝ</h3></summary>
  <p><strong>Catatan:</strong> Memadukan kekompakan dan keterhubungan (Buku 11) untuk mengklasifikasi seluruh himpunan kompak terhubung di ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa satu-satunya himpunan kompak terhubung tak kosong di ℝ adalah titik tunggal atau selang tertutup [a, b].</p>
  <h4>Poin bahasan</h4>
  <p>Sifat selang (konveksitas orde), a = inf A dan b = sup A, keterhubungan (merujuk Buku 11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ ℝ (tak kosong) kompak dan terhubung ⇔ A = [a, b] untuk suatu −∞ &lt; a ≤ b &lt; ∞ (Sumber: Munkres, 2000, Bab 3 §24 dan §27).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: karena A kompak tak kosong, a = inf A dan b = sup A terhingga dan berada di A (karena A tertutup). Karena A terhubung, semua titik di antara a dan b wajib berada di A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika f : S^1 → ℝ kontinu, maka f(S^1) harus berupa [m, M] karena S^1 kompak sekaligus terhubung. Latihan: berikan contoh himpunan kompak di ℝ yang tidak terhubung tetapi tidak memiliki titik terisolasi (himpunan Cantor C).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti klasifikasi himpunan terhubung umum di ℝ tetap menjadi milik Buku 11 dan Calculus Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung harmonis antara Buku 11 dan Bab 16 Buku 12. Sumber: Munkres (2000), Bab 3 §24 dan §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kemungkinan kasus degenerat a = b (singleton {a}) sebagai selang tertutup [a, a].</p>
  </details>
  <details>
  <summary><h3>F. Kegagalan Heine-Borel pada subruang ℝ dan metrik tak baku</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tajam mengapa pernyataan 'tertutup dan terbatas' hancur bila metrik pada ℝ diganti dengan metrik terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat 'terbatas' yang bergantung metrik dari sifat 'kompak' yang bersifat topologis.</p>
  <h4>Poin bahasan</h4>
  <p>Metrik terbatas d'(x, y) = min(|x − y|, 1) pada ℝ yang menghasilkan topologi yang sama dengan topologi biasa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang metrik (ℝ, d') dengan d'(x, y) = min(|x − y|, 1), seluruh ℝ tertutup dan terbatas namun tidak kompak (Munkres, 2000, §27).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: verifikasi apakah d' menginduksi topologi yang sama dengan metrik Euclidean standar; jika ya, sifat kompak tetap sama walau semua himpunan berdiameter ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (ℝ, d'), himpunan ℝ berada dalam bola tertutup B̄_{d'}(0, 1) dan tertutup di dirinya sendiri, tetapi penutup {(−n, n)} tetap tidak memiliki subpenutup berhingga. Latihan: periksa apakah selang (0, 1) dengan metrik biasa merupakan ruang yang tertutup dan terbatas relatif di dirinya sendiri namun tak kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh metrik setara dan sifat lengkap diselesaikan di Bab 13–14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan peringatan tajam sebelum memasuki kekompakan titik limit dan berurutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka 'tertutup dan terbatas' selalu mengimplikasikan kekompakan di setiap ruang metrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kekompakan titik limit (Bolzano-Weierstrass)</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan bentuk alternatif kekompakan yang mengandalkan eksistensi titik limit bagi setiap himpunan bagian tak hingga.</p>
  <details>
  <summary><h3>A. Definisi titik limit dan kekompakan titik limit</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kekompakan titik limit (limit point compactness) secara bebas metrik dan membedakannya dari konvergensi barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan syarat bahwa setiap himpunan bagian tak hingga A ⊆ X memiliki minimal satu titik limit di X.</p>
  <h4>Poin bahasan</h4>
  <p>Titik limit x ∈ A' (setiap U terbuka memuat x memenuhi (U \ {x}) ∩ A ≠ ∅), sifat Weierstrass.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X kompak titik limit ⇔ setiap himpunan bagian tak hingga A ⊆ X memiliki minimal satu titik limit di X (Munkres, 2000, §28, hlm. 178).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: ambil himpunan tak hingga A ⊆ X; bila X kompak titik limit, selalu ada x ∈ X sedemikian sehingga tiap lingkungan terbuka U ∋ x memuat titik dari A selain x sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1], himpunan tak hingga {1/n : n ∈ ℕ} memiliki titik limit 0 ∈ [0, 1]; pada (0, 1) titik limit 0 hilang sehingga (0, 1) gagal kompak titik limit. Latihan: tentukan apakah (ℕ, T_ind) kompak titik limit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut titik limit berada di dalam himpunan A itu sendiri, melainkan cukup di dalam ruang X.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batu penjuru perbandingan ketiga jenis kekompakan pada Bab 11–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan titik limit suatu himpunan A dengan titik lekat (adherent point) padahal titik terisolasi x ∈ A bukan titik limit.</p>
  </details>
  <details>
  <summary><h3>B. Setiap ruang kompak adalah kompak titik limit</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan implikasi satu arah universal yang berlaku pada semua ruang topologi tanpa asumsi T_1 maupun metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan eksistensi titik limit bagi himpunan tak hingga A dari ketiadaan subpenutup berhingga melalui kontraposisi.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan tertutup A (jika tidak punya titik limit), penutup terbuka {X \ A} ∪ {U_a : a ∈ A} dengan U_a ∩ A = {a}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X kompak, maka X kompak titik limit (Munkres, 2000, Teorema 28.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: andaikan A ⊆ X tak hingga tidak punya titik limit di X. Maka A tertutup (memuat semua titik limitnya secara hampa), dan tiap a ∈ A punya U_a terbuka dengan U_a ∩ A = {a}. Penutup terbuka {X \ A} ∪ {U_a : a ∈ A} tak mungkin punya subpenutup berhingga karena tiap U_a hanya menutup satu titik A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruang kofinit (ℝ, T_cof) yang kompak, setiap himpunan tak hingga A memiliki seluruh ℝ sebagai himpunan titik limitnya. Latihan: buktikan bahwa jika A tak hingga di ruang kompak dan tidak memiliki titik limit di dalam A, tetap wajib ada titik limit di X \ A.</p>
  <h4>Batas Cakupan</h4>
  <p>Implikasi balik (kompak titik limit ⇒ kompak) gagal secara umum (lihat Subbab 11.D–11.E dan Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 1 (kompak) dengan konsep titik limit dan membuka jalan ke ruang T_1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan U_a ∩ A = {a} berarti {a} sendiri terbuka di X (salah bila X bukan ruang T_1!).</p>
  </details>
  <details>
  <summary><h3>C. Hubungan dengan himpunan bagian tertutup diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kekompakan titik limit ke bahasa larangan adanya subruang tertutup diskrit tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ekuivalensi 'X kompak titik limit ⇔ setiap subruang tertutup diskrit di X berhingga' pada ruang T_1.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang tertutup diskrit D ⊆ X (D tertutup di X dan topologi subruangnya diskrit), aksioma T_1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang T_1, X kompak titik limit ⇔ setiap himpunan tertutup diskrit di X berhingga (Willard, 1970, §17.F).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (⇒) himpunan D tertutup diskrit tak hingga tidak punya titik limit di D maupun di X \ D (karena D tertutup), kontradiksi. (⇐) himpunan tak hingga A tanpa titik limit pasti tertutup dan diskrit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ℤ ⊆ ℝ adalah subruang tertutup diskrit tak hingga, sehingga ℝ langsung terbukti gagal kompak titik limit. Latihan: cari subruang tertutup diskrit tak hingga di ruang ℓ^2 (gunakan vektor basis ortonormal e_n).</p>
  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan T_1 agar himpunan tak bertitik limit pasti bertopologi diskrit pada dirinya sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas geometri dari kegagalan Bolzano-Weierstrass dan menyiapkan perbandingan dengan kekompakan terhitung.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat 'tertutup' pada subruang diskrit (contohnya {1/n : n ∈ ℕ} di [0, 1] diskrit tak hingga namun tidak tertutup).</p>
  </details>
  <details>
  <summary><h3>D. Ruang X = ℕ × {0, 1} dan kegagalan arah balik</h3></summary>
  <p><strong>Catatan:</strong> Membangun contoh tandingan paling sederhana bahwa kompak titik limit tidak menjamin kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa produk ruang diskrit tak hingga ℕ dengan ruang indiskrit dua titik bersifat kompak titik limit tetapi tak kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi produk pada X = ℕ × {0, 1} dengan ℕ diskrit dan {0, 1} indiskrit; himpunan terbuka terkecil {n} × {0, 1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X = ℕ × {0, 1} (dengan {0, 1} indiskrit) kompak titik limit tetapi tidak kompak (Munkres, 2000, §28, hlm. 179).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) kompak titik limit: untuk sembarang A tak hingga, ambil satu titik (n, i) ∈ A; maka (n, 1 − i) adalah titik limit A karena setiap lingkungan terbukanya memuat {n} × {0, 1}; (2) tak kompak: penutup {{n} × {0, 1} : n ∈ ℕ} saling lepas tanpa subpenutup berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila A = {(2, 0), (4, 0), (6, 0), …}, titik (2, 1) menjadi titik limitnya meskipun A melarikan diri ke tak hingga. Latihan: periksa apakah ruang X ini memenuhi aksioma T_0 atau T_1.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang ini sengaja bukan T_1 untuk memperlihatkan betapa ringannya syarat kompak titik limit tanpa separasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan mengapa implikasi balik Teorema 28.1 gagal di topologi umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira contoh tandingan arah balik wajib serumit ruang ordinal tak terhitung [0, ω_1).</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan pada ruang T_1 dan T_2: menuju ω_1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa bahkan pada ruang Hausdorff T_2, kompak titik limit belum cukup menjamin kekompakan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat kompak titik limit dan kompak penuh pada ruang ordinal pertama yang tak terhitung [0, ω_1).</p>
  <h4>Poin bahasan</h4>
  <p>Topologi urutan pada [0, ω_1), sifat setiap subset tak hingga mempunyai titik limit (karena barisan terhitung memiliki batas atas &lt; ω_1), ketiadaan subpenutup berhingga bagi {[0, α) : α &lt; ω_1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang T_1, kompak titik limit ⇔ kompak terhitung; keduanya tetap lebih lemah dari kompak penuh (contoh: [0, ω_1)) (Steen &amp; Seebach, 1978, Contoh #42).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) dari subset tak hingga A ⊆ [0, ω_1), ambil barisan elemen berbeda a_1 &lt; a_2 &lt; …; (2) supremum α = sup a_n masih &lt; ω_1 dan menjadi titik limit A; (3) penutup {[0, α) : α &lt; ω_1} tidak punya subpenutup berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap barisan terhitung di [0, ω_1) memiliki subbarisan konvergen, tetapi seluruh ruang tak dapat ditutup berhingga segmen awal. Latihan: tunjukkan mengapa penutup terbuka {[0, n) : n ∈ ℕ} untuk ω_0 justru gagal menunjukkan ω_0 kompak titik limit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan konstruksi teori himpunan bilangan ordinal secara formal (milik Logika Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membuka pembahasan kekompakan berurutan di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka menambahkan aksioma Hausdorff saja sudah cukup membuat kompak titik limit setara dengan kompak penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kekompakan berurutan dan keterbilangan</h2></summary>
<p><strong>Catatan:</strong> Membahas versi kekompakan yang paling dikenal dalam analisis real: setiap barisan memuat subbarisan konvergen.</p>
  <details>
  <summary><h3>A. Definisi ruang kompak berurutan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kekompakan berurutan melalui eksistensi subbarisan konvergen bagi setiap barisan titik di X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kapan suatu barisan (x_n) memiliki subbarisan (x_{n_k}) yang konvergen ke suatu titik x* ∈ X.</p>
  <h4>Poin bahasan</h4>
  <p>Barisan (x_n)_{n=1}^∞, subbarisan (x_{n_k}) dengan indeks naik ketat n_1 &lt; n_2 &lt; …, konvergensi topologis x_{n_k} → x*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X kompak berurutan ⇔ setiap barisan (x_n) di X memiliki subbarisan (x_{n_k}) yang konvergen ke suatu titik di X (Munkres, 2000, §28, hlm. 179).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) periksa apakah nilai barisan hanya berhingga (bila ya, pakai prinsip sarang merpati untuk dapat subbarisan konstan!); (2) bila tak hingga, cari titik klaster dan bangun indeks n_1 &lt; n_2 &lt; … menuju titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan x_n = (−1)^n + 1/n di [−2, 2] memiliki subbarisan genap x_{2k} → 1 dan subbarisan ganjil x_{2k−1} → −1. Latihan: buktikan barisan x_n = sin(n) di [−1, 1] pasti punya subbarisan konvergen tanpa menghitung nilai limitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada barisan biasa (berindeks ℕ), bukan net (jaring) atau filter umum (dibahas di Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Subbab 11.A dan menjadi penghubung utama ke teorema ruang metrik di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'barisan punya subbarisan konvergen' berarti barisan asli (x_n) itu sendiri harus konvergen.</p>
  </details>
  <details>
  <summary><h3>B. Kompak berurutan ⇒ kompak titik limit</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa sifat kekompakan berurutan selalu lebih kuat daripada kekompakan titik limit di semua ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan eksistensi titik limit bagi himpunan tak hingga A dari subbarisan konvergen barisan titik-titik berbeda di A.</p>
  <h4>Poin bahasan</h4>
  <p>Barisan injektif (a_n) dengan a_n ∈ A dan a_i ≠ a_j untuk i ≠ j, subbarisan a_{n_k} → x*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang kompak berurutan selalu kompak titik limit (Willard, 1970, §22).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: ambil himpunan tak hingga A ⊆ X. Pilih barisan tak berulang (a_n) dari A. Karena X kompak berurutan, ada subbarisan a_{n_k} → x* ∈ X. Setiap lingkungan terbuka U ∋ x* memuat a_{n_k} untuk semua k ≥ K, dan karena semua a_{n_k} berbeda, minimal satu a_{n_k} ≠ x* sehingga x* adalah titik limit A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1] yang kompak berurutan, himpunan tak hingga {cos(1/n) : n ∈ ℕ} menghasilkan titik limit 1. Latihan: di mana langkah bukti ini gagal jika (a_n) diizinkan berulang terus-menerus (misalnya barisan konstan)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan X bersifat T_1 atau metrisabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan posisi kekompakan berurutan dalam diagram implikasi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memilih elemen a_n yang saling berbeda sehingga x* berisiko bukan titik limit melainkan sekadar titik tetap barisan konstan.</p>
  </details>
  <details>
  <summary><h3>C. Implikasi pada ruang terhitung pertama (first-countable)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran aksioma keterhitungan lingkungan lokal (basis lingkungan terhitung di tiap titik) dalam menyamakan titik limit dan barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika X terhitung pertama dan kompak titik limit, maka X pasti kompak berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Basis lingkungan lokal terhitung {B_k}_{k=1}^∞ di x* (dapat dibuat bersarang B_1 ⊇ B_2 ⊇ …), sifat tiap B_k memuat titik barisan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X terhitung pertama (khususnya ruang metrik), maka kompak titik limit ⇒ kompak berurutan (Munkres, 2000, Teorema 28.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: diberikan (x_n). Jika himpunan nilai {x_n} berhingga, ambil subbarisan konstan. Jika tak hingga, pakai kompak titik limit untuk mendapat titik limit x*. Ambil basis lingkungan bersarang {B_k} di x*; pilih n_1 dengan x_{n_1} ∈ B_1, lalu secara induktif pilih n_{k+1} &gt; n_k dengan x_{n_{k+1}} ∈ B_{k+1} (dimungkinkan karena tiap lingkungan memuat tak hingga banyak titik himpunan nilai!). Maka x_{n_k} → x*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: semua ruang metrik adalah terhitung pertama dengan basis lingkungan bola B(x, 1/k), sehingga pada ruang metrik selalu berlaku: kompak ⇒ kompak titik limit ⇒ kompak berurutan. Latihan: buktikan bahwa pada ruang terhitung pertama, jika x* titik limit A maka ada barisan di A \ {x*} yang konvergen ke x*.</p>
  <h4>Batas Cakupan</h4>
  <p>Aksioma first-countable saja belum membuat ketiga sifat setara dengan kompak penuh (perhatikan [0, ω_1) yang first-countable namun tak kompak!).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi setengah kunci pembuktian kesetaraan tiga kekompakan pada ruang metrik (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pemilihan n_{k+1} ∈ B_{k+1} tanpa menjamin indeks meningkat ketat n_{k+1} &gt; n_k.</p>
  </details>
  <details>
  <summary><h3>D. Contoh ruang kompak namun tidak kompak berurutan</h3></summary>
  <p><strong>Catatan:</strong> Mematahkan mitos bahwa kekompakan penuh selalu mengimplikasikan kekompakan berurutan pada topologi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan pada produk tak terhitung [0, 1]^{[0, 1]} (secara konseptual) atau {0, 1}^ℝ bahwa terdapat barisan tanpa subbarisan konvergen.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang {0, 1}^ℝ dengan topologi produk (kompak menurut Tychonoff), barisan fungsi f_n(x) = digit biner ke-n dari x ∈ [0, 1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat ruang Hausdorff kompak yang tidak kompak berurutan (contoh: {0, 1}^{[0, 1]} atau [0, 1]^ℝ) (Steen &amp; Seebach, 1978, Contoh #105; Willard, 1970, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gagasan bukti: untuk sembarang subbarisan (f_{n_k}), konstruksikan satu titik real x* ∈ [0, 1] yang digit biner pada posisi n_k bergantian 0, 1, 0, 1, …. Maka barisan bilangan (f_{n_k}(x*)) tidak konvergen di {0, 1}, sehingga (f_{n_k}) tidak konvergen titik demi titik (dalam topologi produk).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada subbarisan posisi genap n_k = 2k, pilih x* dengan digit posisi ke-(4k − 2) bernilai 0 dan digit posisi ke-4k bernilai 1; maka barisan f_{2k}(x*) berosilasi 0, 1, 0, 1, ... tanpa konvergen. Latihan: verifikasi mengapa konvergensi dalam topologi produk setara dengan konvergensi di setiap koordinat x.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai fakta Tychonoff secara kutipan sebagai batas cakupan; pembuktian penuh Teorema Tychonoff adalah milik Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan tabel perbandingan kompak vs kompak berurutan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kekompakan selalu lebih kuat dari kekompakan berurutan pada semua ruang Hausdorff.</p>
  </details>
  <details>
  <summary><h3>E. Hasil kali berhingga ruang kompak berurutan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara langsung menggunakan argumen subbarisan bertingkat bahwa produk berhingga ruang kompak berurutan tetap kompak berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan trik 'ambil subbarisan dulu di koordinat 1, lalu subbarisan lagi di koordinat 2' pada X_1 × … × X_n.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan berurutan (x_n, y_n), subbarisan berjenjang (x_{n_k}, y_{n_k}) lalu (x_{n_{k_j}}, y_{n_{k_j}}).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X dan Y kompak berurutan, maka X × Y kompak berurutan (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: dari (x_n, y_n), ekstrak subbarisan (n_k) sehingga x_{n_k} → x* ∈ X. Lalu dari (y_{n_k}), ekstrak subbarisan lebih lanjut (n_{k_j}) sehingga y_{n_{k_j}} → y* ∈ Y. Karena subbarisan dari barisan konvergen tetap konvergen, (x_{n_{k_j}}, y_{n_{k_j}}) → (x*, y*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari barisan ((−1)^n, sin(nπ/2)) di [−1, 1]^2, ambil subbarisan n_k = 2k agar koordinat 1 konstan 1, lalu subbarisan n_{k_j} = 4j agar koordinat 2 konstan 0, menghasilkan titik limit (1, 0). Latihan: perluas metode ini dengan diagonalisasi Cantor untuk membuktikan bahwa produk terhitung ∏_{m=1}^∞ X_m ruang kompak berurutan juga kompak berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi jembatan penting ke bukti Bolzano-Weierstrass di ℝ^n tanpa perlu Lemma Tube.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9 dari sudut pandang barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil subbarisan indeks berbeda untuk koordinat pertama (n_k) dan koordinat kedua (m_k) lalu menggabungkannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Keterbatasan total dan kelengkapan pada ruang metrik</h2></summary>
<p><strong>Catatan:</strong> Mengganti syarat 'terbatas' yang terlalu lemah pada ruang metrik umum dengan syarat 'terbatas total' agar Heine-Borel dapat digeneralisasi secara eksak.</p>
  <details>
  <summary><h3>A. Definisi ε-net dan ruang metrik terbatas total</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat keterbatasan total (total boundedness) menggunakan penutup berhingga oleh bola terbuka berjari-jari ε.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah suatu ruang metrik (X, d) memiliki ε-net berhingga untuk setiap ε &gt; 0.</p>
  <h4>Poin bahasan</h4>
  <p>Jari-jari ε &gt; 0, himpunan berhingga {x_1, …, x_n} ⊆ X sehingga X = ⋃_{i=1}^n B(x_i, ε).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik (X, d) terbatas total ⇔ ∀ε &gt; 0 terdapat berhingga titik x_1, …, x_n ∈ X dengan X = ⋃_{i=1}^n B(x_i, ε) (Munkres, 2000, §45).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) untuk membuktikan terbatas total, berikan rumus eksplisit n(ε) dan posisi jaring {x_i} bagi ε sembarang; (2) untuk membantah, temukan satu ε_0 &gt; 0 dan barisan tak hingga titik berjarak saling ≥ ε_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang (0, 1) terbatas total (untuk ε ≥ 1, cukup pilih satu titik {1/2}; untuk 0 &lt; ε &lt; 1, pilih titik k·ε dengan 1 ≤ k ≤ ⌈1/ε⌉ - 1 sehingga semua pusat berada di (0, 1) dan B((⌈1/ε⌉ - 1)ε, ε) tetap menjangkau hingga 1), sedangkan ℓ^2 dengan bola satuan tertutup tidak terbatas total karena ‖e_n − e_m‖_2 = √2. Latihan: buktikan bahwa setiap himpunan terbatas total pasti terbatas (bounded), tetapi tidak sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan ruang metrik sudah lengkap (contohnya (0, 1) terbatas total namun tidak lengkap).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan separuh kunci karakterisasi kekompakan ruang metrik pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap (0, 1) gagal terbatas total karena tidak memuat titik ujung 0 dan 1 (pusat bola ε-net boleh berada di dalam (0, 1)!).</p>
  </details>
  <details>
  <summary><h3>B. Kelengkapan metrik dan barisan Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Meninjau ulang sifat barisan Cauchy dan ruang metrik lengkap sebagai komponen kedua karakterisasi kekompakan metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang metrik kompak berurutan bersifat lengkap.</p>
  <h4>Poin bahasan</h4>
  <p>Barisan Cauchy (∀ε &gt; 0, ∃N, ∀m, n ≥ N ⇒ d(x_m, x_n) &lt; ε), ruang metrik lengkap (setiap barisan Cauchy konvergen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ruang metrik (X, d) kompak berurutan, maka (X, d) lengkap (Munkres, 2000, §45).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: ambil barisan Cauchy (x_n) di X. Karena kompak berurutan, terdapat subbarisan x_{n_k} → x* ∈ X. Karena (x_n) Cauchy dan memiliki subbarisan yang konvergen ke x*, seluruh barisan (x_n) konvergen ke x* (menggunakan ketaksamaan segitiga d(x_n, x*) ≤ d(x_n, x_{n_k}) + d(x_{n_k}, x*)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ℚ ∩ [0, 1] terbatas total tetapi tidak lengkap (barisan pendekatan √2/2 adalah Cauchy tanpa limit di ℚ). Latihan: buktikan bahwa jika (x_n) Cauchy dan x_{n_k} → x*, maka x_n → x* secara eksak dengan argumen ε/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori pelengkapan ruang metrik umum (completion) dirujuk ke cabang Ruang Metrik (Buku 01–04).</p>
  <h4>Keterkaitan</h4>
  <p>Dipadukan dengan Subbab 13.A untuk menghasilkan Teorema Kompak ⇔ Lengkap dan Terbatas Total di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap barisan konvergen hanya perlu subbarisan Cauchy (sebaliknya, barisan asli harus Cauchy).</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan total ⇒ setiap barisan memuat subbarisan Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lemma jembatan terpenting yang menghubungkan penutup ε-net dengan ekstraksi subbarisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip sarang merpati berulang beserta diagonalisasi Cantor untuk mengekstrak subbarisan Cauchy.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan jari-jari ε_k = 1/k, subhimpunan indeks bersarang J_1 ⊇ J_2 ⊇ … masing-masing tak hingga, pemilihan diagonal n_k ∈ J_k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang metrik terbatas total (X, d), setiap barisan (x_n) memiliki subbarisan Cauchy (Willard, 1970, §24; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: tutup X dengan berhingga bola berjari-jari 1; minimal satu bola B_1 memuat x_n untuk tak hingga indeks J_1. Dari J_1, tutup X dengan berhingga bola berjari-jari 1/2; pilih J_2 ⊆ J_1 tak hingga di satu bola B_2. Ulangi untuk tiap 1/k. Pilih diagonal n_1 &lt; n_2 &lt; … dengan n_k ∈ J_k. Untuk m, n ≥ k, d(x_{n_m}, x_{n_n}) &lt; 2/k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (0, 1), barisan x_n = 1/n memiliki indeks yang menumpuk di bola (0, 1/k) sehingga subbarisan Cauchy otomatis muncul (meski limitnya 0 di luar (0, 1)). Latihan: tunjukkan mengapa diagonalisasi gagal jika bola ε-net berjumlah tak hingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menghasilkan subbarisan Cauchy; agar subbarisan itu konvergen, diperlukan kelengkapan (Subbab 13.B).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti bukti (lengkap + terbatas total) ⇒ kompak berurutan di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 dari ketaksamaan segitiga ketika mengestimasi diameter bola berjari-jari 1/k.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan total pada ruang metrik kompak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan betapa singkatnya membuktikan keterbatasan total langsung dari definisi penutup terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup X kompak dengan koleksi semua bola terbuka berjari-jari ε dan mengambil subpenutup berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Penutup {B(x, ε) : x ∈ X} untuk ε &gt; 0 tetap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang metrik kompak bersifat terbatas total (Munkres, 2000, Teorema 45.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: tetapkan ε &gt; 0 sembarang. Koleksi {B(x, ε) : x ∈ X} adalah penutup terbuka bagi X. Karena X kompak, terdapat berhingga x_1, …, x_n sehingga X = ⋃_{i=1}^n B(x_i, ε).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada himpunan Cantor C ⊆ [0, 1], kita tahu C kompak sehingga untuk setiap ε &gt; 0 ada jaring ε-net berhingga, secara konkret cukup ambil titik-titik ujung dari iterasi konstruksi C_k saat 3^{−k} &lt; ε. Latihan: hitung ukuran minimum ε-net bagi [0, 1] dengan ε = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai definisi penutup terbuka, tanpa perlu membuktikan ekuivalensi penuh terlebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi segitiga implikasi penuh pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jari-jari ε yang berbeda-beda untuk tiap x alih-alih satu ε seragam.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan total versus keterbatasan biasa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara tajam kedua sifat pada ruang metrik berdimensi berhingga dan tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa di ℝ^n terbatas ⇔ terbatas total, sedangkan di ℓ^2 dan metrik diskrit keduanya berpisah jauh.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang ℝ^n dengan norma Euclidean, metrik diskrit pada ℕ, bola satuan tertutup di ℓ^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terbatas total ⇒ terbatas pada semua ruang metrik; konvers berlaku di ℝ^n tetapi gagal di ruang metrik umum (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji perbandingan: (1) periksa apakah diam(X) &lt; ∞; (2) periksa apakah ada barisan (x_n) dengan inf_{m ≠ n} d(x_m, x_n) ≥ δ &gt; 0. Jika ada, X gagal terbatas total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ℕ dengan metrik diskrit d(m, n) = 1 (m ≠ n), diameter = 1 (terbatas!), tetapi ε = 1/2 tidak punya ε-net berhingga. Di ℝ^2, setiap himpunan terbatas termuat di [−M, M]^2 yang mudah ditutup oleh jaring bujur sangkar berhingga. Latihan: hitung jumlah bola terbuka berjari-jari 1/4 yang cukup untuk menutup kubus [0, 1]^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bilangan penutup (covering number) dan entropi metrik secara mendalam (di luar cakupan Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan tuntas mengapa syarat 'terbatas' pada Heine-Borel hanya berlaku di dimensi berhingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap diameter berhingga otomatis menjamin sifat terbatas total.</p>
  </details>
  <details>
  <summary><h3>F. Sifat pewarisan keterbatasan total dan kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bagaimana kedua sifat metrik berperilaku terhadap subruang dan operasi penutup (closure).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa terbatas total diwariskan ke semua subruang dan ke closure, sedangkan lengkap diwariskan ke subruang tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang A ⊆ X, penutup cl(A), pusat bola ε/2 yang digeser masuk ke A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A terbatas total ⇒ setiap B ⊆ A dan cl(A) terbatas total; X lengkap ⇒ setiap F tertutup lengkap (Munkres, 2000, §43 &amp; §45).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti pergeseran pusat: bila B ⊆ A tertutup bola B(x_i, ε/2) dengan x_i ∈ A, buang bola yang tak memotong B lalu pilih satu y_i ∈ B ∩ B(x_i, ε/2) untuk tiap bola tersisa; maka B ⊆ ⋃ B(y_i, ε).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena (0, 1) terbatas total, penutupnya [0, 1] otomatis terbatas total dan lengkap sehingga kompak. Latihan: buktikan bahwa jika A terbatas total di ruang metrik lengkap X, maka cl(A) kompak (kriteria pra-kompak / relatif kompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kegunaan kriteria pra-kompak bagi ruang metrik umum; Teorema Arzelà-Ascoli di C([a, b]) menjadi milik cabang Ruang Fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka sintesis utama di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memindahkan pusat bola ε-net x_i ∈ A ke dalam titik y_i ∈ B saat membuktikan pewarisan subruang (dengan menggandakan jari-jari menjadi ε).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesetaraan konsep kekompakan pada ruang metrik</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh rangkaian Bab 1, 11, 12, dan 13 menjadi satu teorema mahkota bahwa keempat definisi kekompakan identik di ruang metrik.</p>
  <details>
  <summary><h3>A. Peta besar empat kondisi ekuivalen di ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan secara menyeluruh empat sifat yang menjadi satu di setiap ruang metrik (X, d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan keempat pernyataan ekuivalen beserta alur siklik pembuktian paling pendek.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Kompak (penutup terbuka), (2) Kompak titik limit, (3) Kompak berurutan, (4) Lengkap dan terbatas total.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang metrik (X, d): kompak ⇔ kompak titik limit ⇔ kompak berurutan ⇔ lengkap dan terbatas total (Munkres, 2000, Teorema 28.2 &amp; Teorema 45.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bukti siklik: (1) ⇒ (2) (Teorema 28.1); (2) ⇒ (3) (ruang metrik first-countable, Subbab 12.C); (3) ⇒ (4) (Subbab 13.B + argumen ε-net kontradiksi); (4) ⇒ (3) (Subbab 13.C); (3) ⇒ (1) (Lemma bilangan Lebesgue + terbatas total, Subbab 14.B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada {0} ∪ {1/n}, membuktikan kompak berurutan sangat mudah; pada S^n, membuktikan lengkap dan terbatas total lebih mudah daripada membangun penutup terbuka langsung. Latihan: susun satu bagan panah implikasi yang tetap berlaku di ruang topologi umum (tanpa metrik).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku penuh pada ruang metrik; beberapa panah patah di topologi umum (lihat Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 11–13 dan menggunakan bilangan Lebesgue dari Subbab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap (1) ⇔ (2) ⇔ (3) berlaku pula di semua ruang Hausdorff non-metrik.</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan kompak berurutan ⇒ kompak pada ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan panah tersulit dalam pembuktian ekuivalensi dengan dua tahap bersih: bilangan Lebesgue dan jaring ε-net.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika ruang metrik kompak berurutan, maka setiap penutup terbuka memiliki bilangan Lebesgue δ &gt; 0 dan subpenutup berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan Lebesgue δ &gt; 0 (tiap bola B(x, δ) termuat di satu U ∈ 𝒞), penutup terbatas total oleh {B(x_i, δ)}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang metrik kompak berurutan bersifat kompak (Munkres, 2000, Teorema 28.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) andaikan penutup terbuka 𝒞 tak punya bilangan Lebesgue; untuk tiap n ∈ ℕ ada titik x_n sehingga B(x_n, 1/n) tidak termuat di anggota 𝒞 mana pun; (2) ekstrak subbarisan x_{n_k} → x*; (3) pilih U ∈ 𝒞 memuat x* dan ε &gt; 0 dengan B(x*, ε) ⊆ U; (4) untuk k besar, d(x_{n_k}, x*) &lt; ε/2 dan 1/n_k &lt; ε/2 ⇒ B(x_{n_k}, 1/n_k) ⊆ B(x*, ε) ⊆ U, kontradiksi! (5) gunakan terbatas total dengan jari-jari δ untuk menghasilkan subpenutup berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1] dengan 𝒞 = {[0, 2/3), (1/3, 1]}, bilangan Lebesgue versi jari-jari bola maksimumnya adalah δ_r = 1/6 (karena bola berjari-jari 1/6 berpusat di 1/2 termuat penuh di (1/3, 1)); versi diameter pada Bab 15.A setara hingga faktor dua (δ = 2·δ_r = 1/3). Latihan: tunjukkan mengapa langkah (5) wajib ada setelah bilangan Lebesgue δ ditemukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh aplikasi seragam bilangan Lebesgue diuraikan pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran penuh bukti Teorema 28.2 dan 45.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Berpikir eksistensi bilangan Lebesgue δ &gt; 0 saja sudah langsung memberi subpenutup berhingga tanpa memakai keterbatasan total.</p>
  </details>
  <details>
  <summary><h3>C. Bukti alternatif kompak berurutan ⇒ terbatas total</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi celah logis dari Subbab 13.B agar implikasi (3) ⇒ (4) berdiri penuh tanpa memutar lewat (1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara kontradiksi bahwa ruang metrik kompak berurutan selalu terbatas total.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi induktif barisan (x_n) dengan d(x_n, x_m) ≥ ε_0 untuk semua m ≠ n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ruang metrik (X, d) kompak berurutan, maka X terbatas total (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: andaikan ada ε_0 &gt; 0 tanpa ε_0-net berhingga. Pilih x_1 ∈ X. Karena B(x_1, ε_0) ≠ X, pilih x_2 ∉ B(x_1, ε_0). Secara induktif, karena ⋃_{i=1}^k B(x_i, ε_0) ≠ X, pilih x_{k+1} berjarak ≥ ε_0 dari semua x_1, …, x_k. Barisan (x_n) tidak mungkin punya subbarisan Cauchy (sehingga tak punya subbarisan konvergen), kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ℓ^2, konstruksi persis ini menghasilkan e_1, e_2, e_3, … dengan jarak √2 ≥ ε_0 = 1. Latihan: adaptasi bukti ini untuk menunjukkan bahwa (0, ∞) gagal kompak berurutan dengan memilih ε_0 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membutuhkan aksioma kelengkapan karena kontradiksi langsung pada sifat Cauchy subbarisan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadikan rantai bukti (1) ⇒ (2) ⇒ (3) ⇒ (4) ⇒ (3) ⇒ (1) benar-benar tertutup rapat.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa x_{k+1} harus berjarak ≥ ε_0 dari SEMUA x_1, …, x_k, bukan hanya dari x_k.</p>
  </details>
  <details>
  <summary><h3>D. Himpunan kompak di ruang metrik dan karakterisasi subruang</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan Teorema 45.1 untuk menguji kekompakan himpunan bagian K ⊆ (X, d) di ruang metrik lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan bahwa di ruang metrik lengkap X, himpunan K kompak ⇔ K tertutup dan terbatas total.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang metrik lengkap X, sifat K tertutup di X ⇔ K lengkap dalam metrik terinduksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang metrik lengkap X, K ⊆ X kompak ⇔ K tertutup dan terbatas total (Engelking, 1989, §4.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji praktis: (1) pastikan X lengkap; (2) periksa apakah K tertutup (memuat limit semua barisan konvergennya); (3) periksa apakah K terbatas total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ℝ^n (lengkap!), terbatas total sama dengan terbatas sehingga kembali ke Teorema Heine-Borel. Di ℓ^2 (lengkap!), kubus Hilbert H = {x ∈ ℓ^2 : |x_n| ≤ 1/n} tertutup dan terbatas total ⇒ kompak! Latihan: buktikan bahwa kubus Hilbert H memang terbatas total dengan memotong ekor ∑_{n&gt;N} 1/n^2 &lt; ε^2/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat lengkap pada ruang induk X mutlak perlu; contohnya [0, 1] ∩ ℚ tertutup dan terbatas total di ℚ tetapi tidak kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan generalisasi langsung dan sejati dari Teorema Heine-Borel (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'tertutup dan terbatas total' berarti kompak di ruang metrik tak lengkap seperti ℚ.</p>
  </details>
  <details>
  <summary><h3>E. Keterpisahan (separability) ruang metrik kompak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konsekuensi mengejutkan bahwa setiap ruang metrik kompak wajib memuat himpunan padat terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonstruksi himpunan padat terhitung D ⊆ X dengan menggabungkan ε-net untuk ε = 1/k (k ∈ ℕ).</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan F_k (1/k-net berhingga), gabungan terhitung D = ⋃_{k=1}^∞ F_k, sifat cl(D) = X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang metrik kompak bersifat terpisah (separable) dan terhitung kedua (second-countable) (Munkres, 2000, §30 &amp; §45).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: untuk setiap k ∈ ℕ, gunakan terbatas total untuk mendapat himpunan berhingga F_k sehingga X = ⋃_{x ∈ F_k} B(x, 1/k). Tetapkan D = ⋃_{k=1}^∞ F_k (terhitung!). Untuk tiap y ∈ X dan ε &gt; 0, pilih k dengan 1/k &lt; ε; maka ada x ∈ F_k ⊆ D dengan d(x, y) &lt; 1/k &lt; ε. Jadi D padat di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1], F_k = {j/k : 0 ≤ j ≤ k} menghasilkan D = ℚ ∩ [0, 1] yang padat terhitung. Latihan: buktikan bahwa koleksi {B(x, q) : x ∈ D, q ∈ ℚ_+} merupakan basis terhitung bagi topologi (X, d).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat terpisah ini tidak otomatis berlaku bagi ruang Hausdorff kompak non-metrik (contohnya [0, 1]^{[0, 1]} atau ruang ekstrem tertentu).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan sifat keterbilangan yang membuka pintu ke teorema metrisasi (Buku 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan tak terhitung dari jaring ε-net masih terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Bilangan Lebesgue dan sifat seragam pada ruang metrik kompak</h2></summary>
<p><strong>Catatan:</strong> Mengupas dua aplikasi terkuat kekompakan metrik: Lemma Bilangan Lebesgue dan Teorema Heine-Cantor mengenai kekontinuan seragam.</p>
  <details>
  <summary><h3>A. Pengertian bilangan Lebesgue suatu penutup terbuka</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bilangan Lebesgue δ &gt; 0 secara eksak dan geometris untuk penutup terbuka ruang metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan atau menaksir bilangan Lebesgue bagi sebuah penutup terbuka konkret pada [a, b] atau S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Diameter himpunan diam(A) = sup{d(x, y) : x, y ∈ A}, syarat ∀A ⊆ X (diam(A) &lt; δ ⇒ ∃U ∈ 𝒞, A ⊆ U).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan δ &gt; 0 disebut bilangan Lebesgue bagi penutup terbuka 𝒞 dari (X, d) bila setiap subset A ⊆ X dengan diam(A) &lt; δ termuat penuh di dalam satu anggota U ∈ 𝒞 (Sumber: Munkres, 2000, Lemma 27.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penaksiran: untuk penutup dua selang bertumpang tindih [a, c) dan (b, d] pada [a, d] (b &lt; c), lebar tumpang tindih adalah c − b, maka bilangan Lebesgue optimalnya adalah δ = c − b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1] dengan penutup 𝒞 = {[0, 2/3), (1/3, 1]}, lebar irisan adalah 2/3 − 1/3 = 1/3, sehingga setiap A dengan diam(A) &lt; 1/3 pasti termuat penuh di salah satu anggota 𝒞 (setara dengan versi jari-jari bola δ_r = δ/2 = 1/6 pada Bab 14.B). Latihan: hitung bilangan Lebesgue terbesar untuk penutup {(0, 2/3), (1/4, 3/4), (1/2, 1)} pada (0, 1), apakah tetap ada?</p>
  <h4>Batas Cakupan</h4>
  <p>Bilangan Lebesgue bersifat metrik (bergantung pada d) dan tidak otomatis ada pada ruang tak kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Lemma yang sempat dipakai di Subbab 14.B dan menjadi fondasi Teorema Heine-Cantor (Subbab 15.C). Sumber: Munkres (2000), Lemma 27.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bilangan Lebesgue selalu unik (bila δ berhasil, maka setiap 0 &lt; δ' &lt; δ juga merupakan bilangan Lebesgue!).</p>
  </details>
  <details>
  <summary><h3>B. Bukti Lemma Bilangan Lebesgue dari penutup terbuka langsung</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bukti alternatif Lemma Bilangan Lebesgue tanpa melalui barisan, memakai fungsi jarak kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun fungsi kontinu f(x) = (1/n) ∑_{i=1}^n d(x, X \ U_i) pada ruang kompak dan membuktikan nilai minimumnya positif.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen tertutup C_i = X \ U_i (i = 1, …, n), fungsi jarak d(x, C_i) = inf{d(x, c) : c ∈ C_i}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (X, d) kompak dan 𝒞 penutup terbuka dari X, maka 𝒞 memiliki bilangan Lebesgue δ &gt; 0 (Munkres, 2000, Lemma 27.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) jika ada U_i = X, setiap δ &gt; 0 berhasil; (2) bila tidak, ambil subpenutup berhingga U_1, …, U_n dan set C_i = X \ U_i ≠ ∅; (3) definisikan f(x) = (1/n) ∑_{i=1}^n d(x, C_i) yang kontinu dan positif ketat di setiap x (karena tiap x berada di minimal satu U_j sehingga d(x, C_j) &gt; 0); (4) oleh EVT (Bab 16), δ = min_{x ∈ X} f(x) &gt; 0; (5) untuk tiap A dengan diam(A) &lt; δ dan a ∈ A, ada indeks m dengan d(a, C_m) ≥ f(a) ≥ δ, sehingga A ⊆ B(a, δ) ⊆ U_m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1] dengan U_1 = [0, 2/3) dan U_2 = (1/3, 1], kita punya C_1 = [2/3, 1] dan C_2 = [0, 1/3]; fungsi f(x) = ½(d(x, C_1) + d(x, C_2)) bernilai konstan 1/6 di tengah [1/3, 2/3] sehingga menghasilkan δ = 1/6 &gt; 0. Latihan: periksa apakah δ = max_i d(x, C_i) juga menghasilkan bukti valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan ketidakkosongan C_i untuk memastikan d(x, C_i) terdefinisi sebagai bilangan real terhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi versi barisan pada Subbab 14.B dan memberi intuisi kuat tentang rata-rata jarak ke batas penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menangani kasus trivial ketika salah satu anggota penutup sudah sama dengan seluruh ruang X (sehingga C_i = ∅).</p>
  </details>
  <details>
  <summary><h3>C. Teorema kekontinuan seragam (Heine-Cantor)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kekompakan domain mengangkat kekontinuan titik demi titik menjadi kekontinuan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan δ seragam bagi f : X → Y kontinu dengan menerapkan Lemma Bilangan Lebesgue pada prapeta bola terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Kekontinuan seragam: ∀ε &gt; 0, ∃δ &gt; 0, ∀x_1, x_2 ∈ X (d_X(x_1, x_2) &lt; δ ⇒ d_Y(f(x_1), f(x_2)) &lt; ε).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (X, d_X) kompak dan f : (X, d_X) → (Y, d_Y) kontinu, maka f kontinu seragam (Munkres, 2000, Teorema 27.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: tetapkan ε &gt; 0. Bentuk penutup terbuka 𝒞 = {f^{−1}(B_Y(y, ε/2)) : y ∈ Y} pada X. Karena X kompak, 𝒞 punya bilangan Lebesgue δ &gt; 0. Bila d_X(x_1, x_2) &lt; δ, himpunan {x_1, x_2} berdiameter &lt; δ sehingga keduanya jatuh dalam satu f^{−1}(B_Y(y, ε/2)); ketaksamaan segitiga memberi d_Y(f(x_1), f(x_2)) &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = √x kontinu seragam pada [0, 1] meskipun turunannya tak terbatas di dekat 0. Sebaliknya g(x) = 1/x kontinu tetapi gagal kontinu seragam pada (0, 1). Latihan: buktikan bahwa f(x) = x^2 kontinu seragam pada [−10, 10] tetapi gagal kontinu seragam pada ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Versi kalkulus satu peubah untuk integrabilitas Riemann pada [a, b] dibahas khusus di cabang Calculus Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu konsekuensi terpenting kekompakan metrik untuk seluruh analisis real.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ε penuh pada B_Y(y, ε) alih-alih ε/2 sehingga hasil akhir ketaksamaan segitiga menjadi 2ε.</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan kekontinuan seragam pada domain tak kompak</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dua mekanisme utama kegagalan kekontinuan seragam: ledakan asimtotik dan osilasi cepat menuju batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun dua barisan (x_n) dan (y_n) dengan d(x_n, y_n) → 0 tetapi d(f(x_n), f(y_n)) ≥ ε_0 &gt; 0.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria sekuensial gagal seragam: ∃ε_0 &gt; 0, ∀n ∈ ℕ, ∃x_n, y_n ∈ X dengan d_X(x_n, y_n) &lt; 1/n dan d_Y(f(x_n), f(y_n)) ≥ ε_0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan kekompakan domain memungkinkan fungsi kontinu gagal seragam (contoh: 1/x pada (0, 1), sin(1/x) pada (0, 1), x^2 pada ℝ) (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sangkalan: pilih dua barisan titik yang makin rapat di dekat titik batas hilang atau menuju tak hingga, lalu tunjukkan selisih nilai fungsinya tetap terpisah jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = sin(1/x) di (0, 1), pilih x_n = 1/(2nπ) dan y_n = 1/(2nπ + π/2). Maka |x_n − y_n| → 0, tetapi |f(x_n) − f(y_n)| = |0 − 1| = 1. Latihan: cari pasangan barisan (x_n, y_n) untuk membuktikan f(x) = x^2 gagal kontinu seragam pada ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat metrik umum; perbandingan dengan kekontinuan Lipschitz berada di luar cakupan Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ketajaman hipotesis kompak pada Subbab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi terbatas pada (0, 1) seperti sin(1/x) otomatis kontinu seragam.</p>
  </details>
  <details>
  <summary><h3>E. Peta isometri surjektif pada ruang metrik kompak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan aplikasi geometris menawan dari kekompakan metrik: setiap isometri ke dalam diri sendiri wajib surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika (X, d) kompak dan f : X → X memenuhi d(f(x), f(y)) = d(x, y), maka f(X) = X.</p>
  <h4>Poin bahasan</h4>
  <p>Isometri f : X → X, barisan iterasi x_n = f^n(x_0), subbarisan konvergen / Cauchy.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pemetaan isometri f : X → X pada ruang metrik kompak (X, d) bersifat surjektif (dan karenanya homeomorfisme isometrik) (Engelking, 1989, §4.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: andaikan ada x_0 ∈ X \ f(X). Karena f(X) kompak maka tertutup (Subbab 6.B), sehingga ε = d(x_0, f(X)) &gt; 0. Bentuk x_n = f^n(x_0). Untuk setiap m &gt; n ≥ 0, d(x_m, x_n) = d(f^{m−n}(x_0), x_0) ≥ ε karena f^{m−n}(x_0) ∈ f(X). Jadi (x_n) tidak punya subbarisan Cauchy, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rotasi dan refleksi bola S^2 atau torus T^2 ke dalam dirinya sendiri tidak mungkin 'menciutkan' ruang menjadi himpunan bagian sejati. Sebaliknya pada [0, ∞) yang tak kompak, geseran f(x) = x + 1 isometrik tetapi tidak surjektif. Latihan: buktikan fakta yang lebih kuat bahwa setiap peta non-ekspansif (d(f(x), f(y)) ≥ d(x, y)) pada ruang metrik kompak juga wajib surjektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan hasil topologis-metrik pada ruang kompak; tidak membahas grup Lie isometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan bukti lima baris elegan yang merangkai kompak, tertutup, dan Cauchy.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap isometri pada ruang tak kompak seperti ℝ atau [0, ∞) juga otomatis surjektif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Teorema Nilai Ekstrem topologis dan jarak antarhimpunan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan kekompakan ke masalah optimisasi eksistensi minimum/maksimum pada ruang topologi sembarang dan kalkulasi jarak antarkompunan.</p>
  <details>
  <summary><h3>A. Teorema Nilai Ekstrem (EVT) untuk domain kompak umum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa fungsi kontinu f : X → ℝ pada ruang kompak tak kosong (termasuk non-metrik) selalu mencapai maksimum dan minimum global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan eksistensi x_min, x_max ∈ X langsung dari sifat tertutup dan terbatas citra f(X) ⊆ ℝ.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang kompak X ≠ ∅, citra f(X) kompak di ℝ, m = inf f(X), M = sup f(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ≠ ∅ kompak dan f : X → ℝ kontinu, maka ∃c, d ∈ X dengan f(c) ≤ f(x) ≤ f(d) untuk semua x ∈ X (Munkres, 2000, Teorema 27.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) f(X) kompak di ℝ (Subbab 7.A), maka f(X) tertutup dan terbatas (Heine-Borel Subbab 10.B); (2) karena X ≠ ∅, M = sup f(X) dan m = inf f(X) terhingga; (3) karena f(X) tertutup, M, m ∈ f(X) sehingga ada c, d ∈ X dengan f(c) = m dan f(d) = M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu T(p) yang kontinu pada permukaan bumi (dimodelkan sebagai S^2 yang kompak) selalu mencapai suhu tertinggi dan terendah mutlak. Latihan: tunjukkan mengapa f(x) = x pada (0, 1) gagal mencapai maksimum dan minimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode turunan/Lagrange untuk mencari nilai ekstrem pada [a, b] (milik Calculus Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan puncak aplikasi langsung dari Subbab 7.A dan 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat X ≠ ∅ (pada domain kosong sup/inf tidak berada di f(∅) = ∅).</p>
  </details>
  <details>
  <summary><h3>B. Jarak positif antara titik dan himpunan kompak</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jarak seorang titik y ∉ K ke himpunan kompak K dalam ruang metrik selalu dicapai dan bernilai positif ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan EVT pada fungsi jarak g(x) = d(y, x) yang kontinu di atas domain kompak K.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi jarak d(y, ·) : K → ℝ, sifat kontinu (|d(y, x_1) − d(y, x_2)| ≤ d(x_1, x_2)), nilai dist(y, K) = inf_{x ∈ K} d(y, x).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang metrik (X, d), bila K ≠ ∅ kompak dan y ∉ K, maka ∃x_0 ∈ K dengan d(y, x_0) = dist(y, K) &gt; 0 (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: fungsi g(x) = d(y, x) kontinu pada K kompak tak kosong; oleh EVT (Subbab 16.A), g mencapai minimum di suatu x_0 ∈ K. Karena y ∉ K, maka x_0 ≠ y sehingga d(y, x_0) &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ℝ^2, jarak titik (0, 0) ke lingkaran kompak {(x, y) : (x − 3)^2 + y^2 = 1} dicapai di (2, 0) dengan nilai 2 &gt; 0. Latihan: tunjukkan contoh titik y di luar himpunan tertutup F di ruang metrik tak lengkap (misalnya ℚ) yang jaraknya dicapai tidak di F.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk himpunan tertutup tak kompak di ℝ^n, jarak tetap positif meski titik pencapai mungkin tak ada di ruang metrik umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 6.A secara kuantitatif dan menjadi prasyarat bagi Subbab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jarak titik ke himpunan terbuka selalu positif (contoh: dist(0, (0, 1)) = 0).</p>
  </details>
  <details>
  <summary><h3>C. Jarak antar dua himpunan kompak saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Memperluas EVT ke domain produk K_1 × K_2 untuk membuktikan jarak positif antara dua himpunan kompak saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan memvalidasi bahwa dist(K_1, K_2) &gt; 0 dicapai oleh pasangan titik (a_0, b_0) ∈ K_1 × K_2.</p>
  <h4>Poin bahasan</h4>
  <p>Domain produk kompak K_1 × K_2 (Subbab 9.B), fungsi kontinu D(a, b) = d(a, b) pada K_1 × K_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika K_1, K_2 ≠ ∅ kompak di (X, d) dan K_1 ∩ K_2 = ∅, maka ∃a_0 ∈ K_1, b_0 ∈ K_2 dengan d(a_0, b_0) = dist(K_1, K_2) &gt; 0 (Munkres, 2000, §27).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: menurut Subbab 9.B, K_1 × K_2 kompak. Fungsi D(a, b) = d(a, b) kontinu pada K_1 × K_2 (karena |d(a, b) − d(a', b')| ≤ d(a, a') + d(b, b')). Oleh EVT, D mencapai minimum di (a_0, b_0). Karena K_1 ∩ K_2 = ∅, a_0 ≠ b_0 sehingga d(a_0, b_0) &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ℝ^2, dua himpunan tertutup tak kompak A = {(x, 0) : x ≥ 1} dan B = {(x, 1/x) : x ≥ 1} saling lepas tetapi dist(A, B) = 0; bandingkan jika keduanya dipotong pada 1 ≤ x ≤ 10 sehingga kompak (dist = 1/10 &gt; 0). Latihan: buktikan bahwa jika A tertutup dan B kompak saling lepas di ruang metrik (hanya satu yang kompak!), tetap berlaku dist(A, B) &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus satu kompak dan satu tertutup membutuhkan argumen langsung lewat fungsi d(b, A) pada B kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan versi metrik langsung dari pemisahan dua kompak Subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua himpunan tertutup saling lepas selalu punya jarak positif tanpa minimal satu di antaranya kompak.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi semi-kontinu bawah pada ruang kompak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan perluasan minimal EVT yang hanya menuntut setengah kekontinuan untuk mencapai nilai minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa fungsi semi-kontinu bawah (lower semicontinuous) pada ruang kompak tak kosong selalu mencapai nilai minimumnya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi l.s.c.: untuk tiap c ∈ ℝ, himpunan {x ∈ X : f(x) &gt; c} terbuka (ekuivalen: {x : f(x) ≤ c} tertutup).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ≠ ∅ kompak dan f : X → ℝ semi-kontinu bawah, maka f mencapai nilai minimum global pada X (Willard, 1970, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: bentuk penutup terbuka 𝒞 = {{x ∈ X : f(x) &gt; −n} : n ∈ ℕ}; subpenutup berhingga membuktikan f terbatas bawah sehingga m = inf f(X) &gt; −∞. Lalu keluarga tertutup F_k = {x ∈ X : f(x) ≤ m + 1/k} tak kosong dan menurun (FIP); oleh Teorema 26.9, ⋂ F_k ≠ ∅ sehingga ada x* dengan f(x*) = m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi tangga f(x) = 0 untuk x ≤ 0 dan f(x) = 1 untuk x &gt; 0 pada [−1, 1] bersifat l.s.c. (nilai di lompatan adalah yang lebih kecil, 0) dan mencapai minimum 0 di [−1, 0]. Latihan: tunjukkan bahwa fungsi l.s.c. yang sama tidak harus mencapai nilai maksimum (misal g(x) = 1 − x untuk x &gt; 0 dan g(0) = 0 pada [0, 1]).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dibahas sebagai pengayaan aplikasi FIP (Bab 2); kalkulus variasi penuh di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan betapa langsungnya teknik FIP dipakai pada masalah optimisasi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda ketaksamaan menjadi {x : f(x) &lt; c} terbuka lalu tetap menyimpulkan minimum tercapai.</p>
  </details>
  <details>
  <summary><h3>E. Penampungan ruang jarak dan aplikasi penebalan ε</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana jarak positif Subbab 16.B memungkinkan kita 'menebalkan' himpunan kompak dengan bola terbuka berjari-jari ε di dalam lingkungan terbuka U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan eksistensi ε &gt; 0 sehingga lingkungan-ε N_ε(K) = ⋃_{x ∈ K} B(x, ε) termuat penuh di dalam himpunan terbuka U ⊇ K.</p>
  <h4>Poin bahasan</h4>
  <p>Lingkungan-ε: N_ε(K) = {y ∈ X : dist(y, K) &lt; ε}, komplemen tertutup C = X \ U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika K ⊆ U terbuka di ruang metrik (X, d) dengan K kompak tak kosong, maka ∃ε &gt; 0 sehingga N_ε(K) ⊆ U (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: bila U = X, setiap ε &gt; 0 berlaku. Jika C = X \ U ≠ ∅, maka C tertutup dan lepas dari K kompak. Maka fungsi g(x) = d(x, C) kontinu dan positif ketat pada K; oleh EVT, ε = min_{x ∈ K} d(x, C) &gt; 0 menjamin N_ε(K) ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran satuan K = S^1 berada di dalam annulus terbuka U = {z ∈ ℂ : 1/2 &lt; |z| &lt; 2}; maka penebalan ε = 1/2 menjaga N_{1/2}(S^1) ⊆ U. Latihan: berikan contoh himpunan tertutup tak kompak K di dalam U terbuka pada ℝ^2 di mana tidak ada ε &gt; 0 seragam yang memenuhi N_ε(K) ⊆ U.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik Hausdorff antar himpunan kompak (di luar cakupan Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 16.B dan sangat sering dipakai dalam analisis kompleks serta teori ukuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ε = 1/2 selalu berlaku untuk titik batas luar padahal jarak ke tepi dalam dan luar harus sama-sama diukur (ambil minimum!).</p>
  </details>
  <details>
  <summary><h3>F. Masalah titik tetap dan peta kontraksi pada kompak</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metode optimisasi EVT pada fungsi perpindahan g(x) = d(x, f(x)) untuk memperoleh titik tetap peta pemendekan ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap peta kontraksi lemah d(f(x), f(y)) &lt; d(x, y) (x ≠ y) pada ruang metrik kompak memiliki titik tetap unik.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat kontraksi lemah d(f(x), f(y)) &lt; d(x, y) untuk semua x ≠ y (tanpa konstanta q &lt; 1!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (X, d) kompak tak kosong dan f : X → X memenuhi d(f(x), f(y)) &lt; d(x, y) (∀x ≠ y), maka f memiliki tepat satu titik tetap x* ∈ X (Sumber: Engelking, 1989, Bab 4 §4.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: fungsi g(x) = d(x, f(x)) kontinu (karena f 1-Lipschitz). Oleh EVT, g mencapai minimum di x* ∈ X. Andaikan f(x*) ≠ x*, maka g(f(x*)) = d(f(x*), f(f(x*))) &lt; d(x*, f(x*)) = g(x*), kontradiksi minimitas! Jadi f(x*) = x*. Keunikan: dua titik tetap berbeda x ≠ y memberi d(x, y) = d(f(x), f(y)) &lt; d(x, y), kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi f(x) = x − x^2/4 pada [0, 1] memenuhi |f'(x)| = |1 − x/2| ≤ 1 dan &lt; 1 di (0, 1] sehingga merupakan kontraksi lemah dengan titik tetap unik x* = 0; pada [1, ∞) fungsi f(x) = x + 1/x gagal memiliki titik tetap meski 0 &lt; f'(x) &lt; 1. Latihan: bandingkan teorema ini dengan Prinsip Pemetaan Kontraksi Banach yang menuntut q &lt; 1 seragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan laju konvergensi geometris iterasi Picard (itu milik Teorema Banach di cabang Ruang Metrik).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebagai peragaan indah kekuatan EVT topologis. Sumber: Engelking (1989), Bab 4 §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa fungsi d(x, f(x)) harus kontinu dan memakai domain tak kompak seperti [1, ∞).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Contoh tandingan klasik dan kekompakan tak sebanding</h2></summary>
<p><strong>Catatan:</strong> Menguji seluruh batas logis dari teorema-teorema kekompakan melalui katalog contoh tandingan paling penting di topologi umum.</p>
  <details>
  <summary><h3>A. Peta implikasi empat jenis kekompakan pada topologi umum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mana panah implikasi yang selalu benar di topologi umum dan mana yang gagal tanpa syarat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi kompak, kompak terhitung, kompak titik limit, dan kompak berurutan dalam satu diagram logika ketat.</p>
  <h4>Poin bahasan</h4>
  <p>Empat properti: K (kompak), KC (kompak terhitung), LPC (kompak titik limit), SC (kompak berurutan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi universal: K ⇒ KC ⇒ LPC dan SC ⇒ KC ⇒ LPC; tidak ada implikasi langsung antara K dan SC pada topologi umum (Steen &amp; Seebach, 1978; Willard, 1970, §22).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat saat mengerjakan soal: (1) jika ruang metrik, semua identik; (2) jika hanya T_1, KC ⇔ LPC; (3) jika first-countable, LPC ⇒ SC; (4) jika Lindelöf, KC ⇒ K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan kompak metrik [0, 1] memenuhi keempatnya; ruang (ℕ, 𝒫(ℕ)) menggagalkan keempatnya. Latihan: berikan syarat tambahan paling ringan (dalam tabel ini) agar KC ⇒ K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pseudokompakan atau kekompakan-σ secara penuh (ditempatkan di topik lanjutan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta navigasi seluruh Subbab 17.B–17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar panah K ⇒ SC atau SC ⇒ K pada ruang Hausdorff umum tanpa syarat metrisabel.</p>
  </details>
  <details>
  <summary><h3>B. Garis Sorgenfrey dan kegagalan produk Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa selain merusak kekompakan [0, 1], produk dua ruang yang tampak 'hampir kompak' bisa kehilangan sifat terhitungnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa garis Sorgenfrey ℝ_ℓ gagal kompak dan memperlihatkan subruang diskrit tertutup pada ℝ_ℓ × ℝ_ℓ.</p>
  <h4>Poin bahasan</h4>
  <p>Diagonal anti-utama Δ' = {(x, −x) : x ∈ ℝ} pada bidang Sorgenfrey ℝ_ℓ × ℝ_ℓ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ℝ_ℓ tidak kompak (Subbab 4.E); bidang Sorgenfrey ℝ_ℓ × ℝ_ℓ memuat himpunan tertutup diskrit tak terhitung Δ' (Steen &amp; Seebach, 1978, Contoh #84).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti Δ' tertutup diskrit: untuk tiap (x, −x) ∈ Δ', kotak terbuka [x, x+1) × [−x, −x+1) memotong Δ' hanya pada satu titik (x, −x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak terbuka [0, 1) × [0, 1) hanya menyentuh titik asal (0, 0) dari garis y = −x. Latihan: buktikan secara singkat bahwa [0, 1] dalam ℝ_ℓ tidak kompak berurutan dengan mengambil barisan x_n = 1 − 1/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kegagalan normalitas bidang Sorgenfrey (milik Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 4.E dan membandingkan perilaku produk ruang tak kompak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil kali dua ruang terhitung pertama dan Lindelöf pasti tetap Lindelöf atau kompak terhitung.</p>
  </details>
  <details>
  <summary><h3>C. Garis dengan dua titik asal: kompak tanpa Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Membangun ruang yang lokal Euclidean namun gagal Hausdorff sehingga memuat dua himpunan kompak yang irisannya tidak kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa irisan dua subruang kompak pada garis dengan dua titik asal bisa gagal kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Garis dengan dua titik asal X = (ℝ \ {0}) ∪ {0_a, 0_b}, himpunan kompak K_a = [−1, 0) ∪ {0_a} ∪ (0, 1] dan K_b = [−1, 0) ∪ {0_b} ∪ (0, 1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang non-Hausdorff, irisan dua himpunan kompak K_a ∩ K_b tidak selalu kompak (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) tiap K_a homeomorfik dengan [−1, 1] maka kompak; (2) demikian pula K_b; (3) tetapi K_a ∩ K_b = [−1, 0) ∪ (0, 1] kehilangan titik asal sehingga tidak kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penutup terbuka {(−1, −1/n) ∪ (1/n, 1) : n ≥ 2} bagi irisan K_a ∩ K_b tidak punya subpenutup berhingga. Latihan: jelaskan mengapa garis dengan dua titik asal juga memberi contoh tandingan terhadap sifat 'kompak ⇒ tertutup' (periksa penutup dari K_a).</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi kuosien formal (ℝ × {0, 1})/∼ dirujuk ke bab ruang kuosien (Buku 09–10).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan Subbab 3.E (gabungan) dan Subbab 6.B (ketertutupan).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena setiap titik punya lingkungan homeomorfik ℝ, maka ruang tersebut otomatis Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Ruang ordinal [0, ω_1): kompak berurutan tetapi tak kompak</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mengapa ruang ordinal pertama yang tak terhitung menjadi contoh tandingan abadi dalam teori kekompakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat kompak berurutan sekaligus ketidakkompakan [0, ω_1) melalui konsep kofinalitas terhitung.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang [0, ω_1) dengan topologi urutan, sifat setiap barisan terhitung memiliki batas atas γ &lt; ω_1, penutup awal {[0, α) : α &lt; ω_1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang [0, ω_1) adalah ruang Hausdorff, first-countable, kompak berurutan, kompak titik limit, namun tidak kompak (Steen &amp; Seebach, 1978, Contoh #42).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) tiap barisan (α_n) di [0, ω_1) memiliki batas atas γ = sup α_n &lt; ω_1 sehingga seluruh barisan berada di segmen [0, γ] yang kompak (dan metrisabel/terhitung pertama); maka ada subbarisan konvergen; (2) penutup terbuka {[0, α) : α &lt; ω_1} tidak punya subpenutup berhingga karena gabungan berhingga segmen awal berhenti pada α_max &lt; ω_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan angka asli 1, 2, 3, … konvergen ke ω_0 ∈ [0, ω_1). Latihan: bandingkan ruang ini dengan [0, ω_1] (menyertakan titik puncak ω_1) yang justru kompak penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat teknis well-ordering penuh pada ω_1 diperlakukan sebagai fakta dasar teori himpunan tanpa bukti ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab mengapa syarat keterbatasan total atau sifat Lindelöf tidak dapat dibuang dari Subbab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka ruang [0, ω_1] (tertutup di kanan) juga gagal kompak.</p>
  </details>
  <details>
  <summary><h3>E. Produk tak terhitung dan batas kekompakan berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan ruang kompak tak berurutan {0, 1}^ℝ sebagai jembatan alamiah menuju Buku 13 (Tychonoff).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif dan melalui uji koordinat mengapa ruang fungsi biner di atas ℝ kompak namun tidak kompak berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Kardinalitas tak terhitung |ℝ| = 𝔠, proyeksi koordinat π_x, ketiadaan basis lingkungan terhitung di setiap titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang {0, 1}^ℝ (dengan topologi produk) kompak Hausdorff tetapi tidak kompak berurutan dan tidak first-countable (Steen &amp; Seebach, 1978, Contoh #105).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) kekompakan dijamin oleh Teorema Tychonoff (Buku 13); (2) ketidakkompakan berurutan ditunjukkan melalui barisan fungsi digit biner (Subbab 12.D) atau diagonalisasi atas subbarisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak mungkin memilih satu barisan (f_{n_k}) yang konvergen serempak pada seluruh 𝔠 = 2^{ℵ_0} koordinat real bila ia berganti nilai pada indeks tak terhingga. Latihan: bandingkan dengan ruang {0, 1}^ℕ (ruang Cantor!) yang justru metrisabel sehingga kompak sekaligus kompak berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian Teorema Tychonoff itu sendiri bukan cakupan Buku 12 melainkan poros utama Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan mengarahkan pandangan pembaca ke Teorema Tychonoff.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua hasil kali kompak {0, 1}^I metrisabel (hanya metrisabel jika indeks I terhitung!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kesalahan umum pembuktian kekompakan dan cara mengoreksinya</h2></summary>
<p><strong>Catatan:</strong> Mengaudit kekeliruan logika, kuantor, dan pemakaian hipotesis yang paling sering terjadi saat mahasiswa membuktikan kekompakan.</p>
  <details>
  <summary><h3>A. Membalik kuantor 'setiap' menjadi 'terdapat satu' penutup</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kekeliruan paling fatal dalam definisi kekompakan dan menunjukkan bagaimana satu kalimat salah meruntuhkan seluruh bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki bukti yang keliru dengan memulai dari penutup terbuka sembarang 𝒞 alih-alih penutup pilihan sendiri.</p>
  <h4>Poin bahasan</h4>
  <p>Kuantor benar: ∀𝒞 ∃𝒞' berhingga; kuantor salah: ∃𝒞 ∃𝒞' berhingga (selalu benar via 𝒞 = {X}!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengambil satu penutup terbuka khusus {X} atau {(−n, n)} yang mudah tidak pernah membuktikan kekompakan (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur koreksi: tandai baris pertama bukti. Jika berbunyi 'pilih penutup terbuka…', ganti menjadi 'misalkan 𝒞 adalah sembarang penutup terbuka dari X…' lalu turunkan subpenutup berhingga dari sifat ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: '(0, 1) kompak karena penutup {(0, 1)} punya subpenutup berhingga.' Koreksi: untuk membuktikan tak kompak cukup satu penutup gagal (seperti {(1/n, 1)}), tetapi untuk membuktikan kompak wajib semua penutup diuji. Latihan: periksa sebuah draf bukti salah mengenai kekompakan ℝ lalu tandai kuantor yang tertukar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur logika bukti kekompakan; teori logika predikat umum dirujuk ke cabang Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali Bab 1.C dan Bab 4 sebagai pasangan verifikasi dua arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu contoh penutup terbuka tanpa subpenutup berhingga tidak cukup untuk membantah kekompakan.</p>
  </details>
  <details>
  <summary><h3>B. Mengambil himpunan terbuka di luar topologi target</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan halus saat bekerja dengan topologi subruang, topologi produk, atau topologi Sorgenfrey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah anggota penutup saksi benar-benar merupakan himpunan terbuka pada topologi yang diminta soal.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi U ∈ T_A (bukan sembarang subset ℝ), contoh penutup {[n, n+1)} pada ℝ dengan topologi biasa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah koleksi 𝒞 baru menjadi bukti sangkalan ketidakkompakan bila setiap U ∈ 𝒞 terbukti terbuka di topologi soal (Willard, 1970, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit: (1) tulis ulang basis topologi yang dipakai; (2) periksa untuk tiap U_α ∈ 𝒞 apakah setiap titik u ∈ U_α punya anggota basis B ⊆ U_α; (3) pastikan gabungan ⋃ U_α memang memuat seluruh A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: membantah kekompakan [0, 1] di ℝ biasa dengan penutup {[0, 1 − 1/n)} ∪ {{1}} (gagal karena {1} tidak terbuka di ℝ biasa!). Koreksi: penutup tersebut sah justru di ℝ_ℓ jika {1} diganti [1, 2). Latihan: uji keabsahan penutup {(−∞, q) : q ∈ ℚ} pada himpunan irasional ℝ \ ℚ.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengevaluasi keabsahan anggota penutup terhadap definisi topologi target.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.A, 1.D, dan 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai {x} sebagai anggota penutup terbuka di ruang yang tidak diskrit.</p>
  </details>
  <details>
  <summary><h3>C. Menganggap 'tertutup dan terbatas' berlaku universal</h3></summary>
  <p><strong>Catatan:</strong> Membongkar jebakan Heine-Borel ketika siswa pindah dari ℝ^n ke ruang metrik umum, ruang fungsi, atau topologi non-standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa dua syarat untuk memutuskan apakah kriteria Heine-Borel boleh dipakai pada sebuah soal.</p>
  <h4>Poin bahasan</h4>
  <p>Uji lingkungan: apakah ruang berupa ℝ^n dengan metrik standar? Jika tidak, wajib gunakan 'lengkap dan terbatas total' atau penutup terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Heine-Borel ('kompak ⇔ tertutup dan terbatas') hanya sah di ℝ^n (atau ruang bernorma berdimensi berhingga) dengan topologi biasa (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi: (1) identifikasi ruang induk; (2) bila bukan ℝ^n, tolak argumen 'tertutup dan terbatas'; (3) ganti dengan pemeriksaan terbatas total (Bab 13) atau eksistensi subbarisan konvergen (Bab 12).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: 'Bola satuan tertutup di C([0, 1]) kompak karena tertutup dan terbatas.' Koreksi: barisan f_n(x) = x^n di B̄(0, 1) tidak punya subbarisan konvergen seragam (limit titik demi titiknya diskontinu!). Latihan: identifikasi alasan mengapa bola satuan tertutup pada (ℕ, d_diskrit) bukan bukti kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Montel atau ruang nuklir yang kebetulan memiliki sifat Heine-Borel.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 4.F, 10.C, dan 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nama 'Heine-Borel' untuk membenarkan kekompakan himpunan terbatas pada topologi kofinit atau Sorgenfrey.</p>
  </details>
  <details>
  <summary><h3>D. Memakai subpenutup berhingga untuk koleksi tak terbuka</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan ketika himpunan penutup ternyata berisi himpunan tertutup atau batas-batas yang hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan argumen penutup terbuka (harus terbuka) dari argumen FIP (harus tertutup).</p>
  <h4>Poin bahasan</h4>
  <p>Koleksi tertutup ber-FIP vs penutup tertutup berhingga; contoh penutup tertutup {[x, x] : x ∈ [0, 1]}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat 'terbuka' pada penutup dan syarat 'tertutup' pada FIP tidak boleh ditukar atau diabaikan (Munkres, 2000, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: pada setiap baris yang memanggil 'karena X kompak, ambil subpenutup berhingga', cek ulang bahwa setiap anggota koleksi telah dibuktikan terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: menutup [0, 1] dengan koleksi singleton tertutup {{x} : x ∈ [0, 1]} dan mengklaim [0, 1] tak kompak karena tak ada subpenutup berhingga. Koreksi: {x} tidak terbuka di [0, 1]. Latihan: periksa klaim salah 'karena ⋂ (0, 1/n) = ∅ pada [0, 1], maka [0, 1] tak kompak'.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan teknis dasar; tidak membahas penutup tertutup lokal berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan Bab 1.C dan Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Irisan Cantor pada barisan menurun himpunan terbuka seperti (0, 1/n).</p>
  </details>
  <details>
  <summary><h3>E. Irisan tak berhingga himpunan terbuka saat membuktikan T_2 ⇒ tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan celah klasik saat siswa mengonstruksi lingkungan U di luar K dalam ruang Hausdorff tetapi lupa memperkecil ke indeks berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki bukti Lemma 26.4 dengan mengganti ⋂_{x ∈ K} U_x menjadi ⋂_{i=1}^n U_{x_i}.</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan irisan tak berhingga himpunan terbuka: misalnya ⋂_{n=1}^∞ (−1/n, 1/n) = {0} tidak terbuka di ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya irisan berhingga himpunan terbuka yang dijamin terbuka dalam aksioma topologi (Munkres, 2000, Lemma 26.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi: pastikan setiap kali menulis 'tetapkan U = ⋂ U_α', himpunan indeksnya telah dikunci menjadi berhingga melalui subpenutup berhingga dari {V_α}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: 'Pisahkan y = 2 dari K = (0, 1) dengan U = ⋂_{x ∈ (0, 1)} (2 − (2−x)/2, 3).' Irisan ini bernilai [3/2, 3) yang tidak terbuka (adapun pada K = [0, 1], tanpa reduksi ke subpenutup berhingga tidak ada jaminan umum irisan tak berhingga himpunan terbuka tetap terbuka, misalnya ⋂_{n=1}^∞ (2 − 1/n, 3) = [2, 3))! Koreksi: ambil subpenutup berhingga sehingga U tetap terbuka. Latihan: perbaiki bukti Subbab 6.D (dua kompak saling lepas) bila terdapat kesalahan irisan ganda tak berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengecek validitas aksioma topologi pada pembuktian di Bab 6 dan Bab 9 (Lemma Tube).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kembali Bab 6.A, 6.D, dan 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa ketertutupan terhadap irisan berhingga pada aksioma ruang topologi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Peta rangkuman, matriks diagnostik, dan jembatan menuju Tychonoff</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh 18 bab sebelumnya ke dalam satu kerangka uji siap pakai serta membuka jalan menuju Teorema Tychonoff di Buku 13.</p>
  <details>
  <summary><h3>A. Bagan keputusan cepat menguji kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja terurut untuk memilih metode bukti atau sangkalan kekompakan tercepat pada berbagai jenis ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan algoritma keputusan 5 langkah untuk menentukan kekompakan himpunan yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Lima langkah uji: (1) apakah himpunan/topologi trivial (berhingga, indiskrit, kofinit); (2) apakah subset ℝ^n (Heine-Borel); (3) apakah citra kontinu atau produk berhingga dari kompak diketahui; (4) apakah ruang metrik (lengkap + terbatas total / barisan); (5) bangun penutup saksi atau subbarisan tanpa limit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan alat uji sesuai kelas ruang memangkas risiko kesalahan pembuktian (Willard, 1970, §17; Munkres, 2000, §26–28).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan langkah 1 sampai 5 secara berurutan dan berhenti segera setelah satu kriteria cukup terbukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menguji A = {(cos t, sin t, cos 2t) : t ∈ [0, 2π]} di ℝ^3, langkah 3 langsung menang (citra kontinu [0, 2π] kompak). Untuk menguji ℚ ∩ [0, 1], langkah 4 langsung membantah (tidak lengkap). Latihan: klasifikasikan langkah tercepat untuk menguji (a) torus T^3, (b) bola satuan tertutup di ℓ^∞, dan (c) {0} ∪ {1/n} di ℝ_ℓ.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum metode Buku 12; tidak memasukkan Teorema Tychonoff atau kompak lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh hasil Bab 1 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencoba membangun penutup terbuka dari nol ketika himpunan sebenarnya citra kontinu dari [0, 1].</p>
  </details>
  <details>
  <summary><h3>B. Tabel ringkas ruang-ruang baku dan sifat kekompakannya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan katalog pembanding cepat lintas ruang metrik maupun non-metrik dengan status empat properti kekompakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan secara tepat status K, KC/LPC, SC, T_2, dan keterbatasan total bagi 10 ruang klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang: [0, 1], (0, 1), ℚ ∩ [0, 1], {0} ∪ {1/n}, (ℕ, T_cof), (ℕ, T_disk), ℝ_ℓ, B̄_{ℓ^2}(0, 1), [0, ω_1), {0, 1}^ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan silang berdasarkan contoh-contoh pada Munkres (2000, §26–28) dan Steen &amp; Seebach (1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara pakai: untuk setiap ruang, periksa kolom K (kompak), SC (kompak berurutan), T_2 (Hausdorff), dan alasan kunci satu kalimat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris referensi: (ℕ, T_cof) ⇒ K: Ya, SC: Ya, T_2: Tidak (karena tak Hausdorff, subruang kompak tak wajib tertutup). [0, ω_1) ⇒ K: Tidak, SC: Ya, T_2: Ya. Latihan: tambahkan dua baris baru untuk ruang Sierpiński dan kubus Hilbert H ⊆ ℓ^2 lengkap dengan status keempat propertinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel disajikan sebagai panduan rangkuman; pembuktian setiap entri tetap berada di bab asalnya.</p>
  <h4>Keterkaitan</h4>
  <p>Memadatkan isi Bab 3, 4, 10, 11, 12, 13, dan 17 ke dalam satu lembar acuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan hasil pada topologi biasa dan topologi Sorgenfrey untuk himpunan [0, 1].</p>
  </details>
  <details>
  <summary><h3>C. Kaitan kekompakan dengan keterhubungan (Buku 11 → 12)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan sinergi dua pilar rumpun 03: keterhubungan (Buku 11) dan kekompakan (Buku 12).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak gabungan kedua sifat terhadap citra kontinu di ℝ, jumlah komponen, dan klasifikasi subruang.</p>
  <h4>Poin bahasan</h4>
  <p>Gabungan sifat kontinu + kompak + terhubung ⇒ citra kontinu di ℝ berupa [m, M] (Teorema Nilai Antara sekaligus EVT).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ≠ ∅ kompak dan terhubung serta f : X → ℝ kontinu, maka f(X) = [m, M] untuk suatu −∞ &lt; m ≤ M &lt; ∞ (Sumber: Munkres, 2000, Bab 3 §24 dan §27).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: gunakan Buku 11 untuk menjamin f(X) terhubung (berbentuk selang), gunakan Buku 12 (Bab 7 &amp; 16) untuk menjamin f(X) kompak (tertutup dan terbatas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada fungsi kontinu f : S^2 → ℝ, karena S^2 kompak dan terhubung, himpunan nilai suhu bumi selalu membentuk satu selang tertutup penuh [T_min, T_max] tanpa celah. Latihan: tunjukkan apa yang hilang dari [T_min, T_max] jika domain diganti menjadi S^0 = {−1, 1} (kompak tak terhubung) atau ℝ (terhubung tak kompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas klasifikasi permukaan kompak terhubung (milik cabang Permukaan, Buku 29–33).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup harmonis antara Buku 11 dan Buku 12 dalam rumpun 03. Sumber: Munkres (2000), Bab 3 §24 dan §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kekompakan saja sudah memaksa citra kontinu menjadi satu selang tanpa celah.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa hasil kali tak berhingga membutuhkan alat baru</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan batas metode Lemma Tube (Bab 9) saat indeks hasil kali naik dari berhingga menjadi tak berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara konkret kegagalan induksi biasa pada ∏_{i=1}^∞ X_i dan pentingnya topologi kotak versus topologi produk.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi produk (hanya berhingga faktor tak sama dengan X_i) versus topologi kotak (sembarang himpunan terbuka di tiap faktor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada topologi kotak, produk tak berhingga {0, 1}^ℕ tidak kompak; pada topologi produk, seluruh produk ruang kompak tetap kompak melalui Teorema Tychonoff (Munkres, 2000, §37).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sangkalan topologi kotak: setiap titik di ({0, 1}^ℕ, T_kotak) bersifat terbuka ({f} = ∏ {f(n)}), sehingga ruang menjadi diskrit tak terhitung dan langsung gagal kompak oleh Subbab 4.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan untuk dua nilai {0, 1}, produk terhitung {0, 1}^ℕ pada topologi kotak memuat 2^{ℵ_0} titik terisolasi; pada topologi produk ia menjadi ruang Cantor yang kompak. Latihan: jelaskan mengapa bukti Lemma Tube Bab 9.A tidak bisa dipakai untuk memperlihatkan ∏_{n=1}^∞ [0, 1] kompak tanpa bantuan Lemma Zorn atau Teorema Subbasis Alexander.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan motivasi batas Buku 12; pembuktian Teorema Subbasis Alexander dan Tychonoff diserahkan penuh ke Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Membentuk jembatan logis langsung menuju Buku 13 (Teorema Tychonoff dan Kompaktifikasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produk tak berhingga ruang kompak kompak di topologi kotak maupun topologi produk.</p>
  </details>
  <details>
  <summary><h3>E. Pratinjau Buku 13: Tychonoff, kompaktifikasi, dan ruang kompak lokal</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 12 dengan memetakan secara tegas apa yang telah tuntas dan apa yang diserahkan kepada Buku 13 dan 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan tiga pertanyaan lanjutan yang melampaui cakupan Buku 12.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga agenda lanjut: (1) Teorema Tychonoff (Buku 13), (2) Kompaktifikasi satu-titik Alexandroff dan Stone-Čech (Buku 13), (3) Kekompakan lokal dan ruang kompak-σ (Buku 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta estafet rumpun 03 cabang Topologi mengikuti batasan kurikulum Seri Matematika (Munkres, 2000, §29, §37–38).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa penguasaan Buku 12: mampu membuktikan sifat kompak dari penutup terbuka, FIP, pewarisan tertutup, Hausdorff, citra kontinu, produk berhingga, Heine-Borel, serta ekuivalensi metrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh transisi ke Buku 13: garis real ℝ tak kompak dapat 'ditutup' dengan menambahkan satu titik ∞ untuk memperoleh kompaktifikasi satu-titik ℝ ∪ {∞} ≅ S^1. Latihan reflektif: tuliskan dari memori empat implikasi berbeda pada diagram Bab 17.A beserta satu contoh tandingan untuk setiap panah yang gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membuktikan Teorema Tychonoff atau sifat ruang Stone-Čech (milik Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 19 bab Buku 12 menuju Buku 13 (Teorema Tychonoff dan Kompaktifikasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan pembahasan kompaktifikasi ke dalam Buku 12 hingga melanggar batas cakupan antar buku.</p>
  </details>
</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Engelking, R. (1989). <em>General Topology</em> (Edisi revisi). Berlin: Heldermann Verlag.</li>
  <li>Folland, G. B. (1999). <em>Real Analysis: Modern Techniques and Their Applications</em> (Edisi ke-2). New York: John Wiley &amp; Sons.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall.</li>
  <li>Steen, L. A., &amp; Seebach, J. A. (1978). <em>Counterexamples in Topology</em> (Edisi ke-2). New York: Springer-Verlag (cetak ulang Dover, 1995).</li>
  <li>Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley.</li>
</ul>
