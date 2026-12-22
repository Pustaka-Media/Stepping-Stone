<h1>Aksioma Separasi: Hausdorff, Regular, dan Normal</h1>

<h2>Identitas dan Ruang Lingkup Buku</h2>
<p><strong>Identitas:</strong> Bidang <code>01. MATEMATIKA</code> &middot; Cabang <code>Topologi</code> &middot; Rumpun <code>04. Separasi, Keterbilangan, dan Metrisasi</code> &middot; Berkas <code>Blueprint Buku 15.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini memetakan seluruh hierarki aksioma separasi T₀, T₁, T₂ (Hausdorff), regular dan T₃, serta normal dan T₄ (konvensi Munkres: T₃ = regular ∧ T₁ dan T₄ = normal ∧ T₁), sifat-sifat strukturalnya, contoh tandingan standar, pewarisan pada subruang/hasil kali/kuosien/jumlah terlepas, protokol penaksiran tingkat separasi, dan empat kajian kasus lanjutan. Pembuktian penuh Lema Urysohn, Teorema Perluasan Tietze, dan ruang Tychonoff T₃½ diserahkan ke Buku 16; aksioma keterbilangan diserahkan ke Buku 17; serta Teorema Metrisasi Urysohn dan Nagata–Smirnov diserahkan ke Buku 18.</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>Munkres, J. R. (2000). <em>Topology</em> (ed. ke-2). Prentice Hall. ISBN <code>0-13-181629-2</code> (978-0-13-181629-9).</li>
<li>Willard, S. (2004). <em>General Topology</em>. Dover Publications (reprint ed. asli Addison-Wesley, 1970). ISBN <code>0-486-43479-6</code> (978-0-486-43479-7).</li>
<li>Steen, L. A., &amp; Seebach, J. A., Jr. (1995). <em>Counterexamples in Topology</em>. Dover Publications (reprint ed. ke-2, 1978). ISBN <code>0-486-68735-X</code> (978-0-486-68735-3).</li>
<li>Engelking, R. (1989). <em>General Topology</em> (rev. and completed ed.). Heldermann Verlag. ISBN <code>3-88538-006-4</code> (978-3-88538-006-1).</li>
</ul>

<h2>Daftar Bab Buku 15</h2>
<ol>
<li>Bab 1: Gagasan aksioma separasi (5 subbab)</li>
<li>Bab 2: Ruang T₀ (Kolmogorov) (5 subbab)</li>
<li>Bab 3: Ruang T₁ (Fréchet) (5 subbab)</li>
<li>Bab 4: Ruang Hausdorff (T₂) (6 subbab)</li>
<li>Bab 5: Sifat ruang Hausdorff (6 subbab)</li>
<li>Bab 6: Ruang regular dan T₃ (6 subbab)</li>
<li>Bab 7: Ruang normal dan T₄ (6 subbab)</li>
<li>Bab 8: Contoh ruang tidak Hausdorff (5 subbab)</li>
<li>Bab 9: Pewarisan aksioma pada subruang (5 subbab)</li>
<li>Bab 10: Pewarisan pada hasil kali dan kuosien (5 subbab)</li>
<li>Bab 11: Tabel hierarki separasi (5 subbab)</li>
<li>Bab 12: Kesalahan umum separasi (5 subbab)</li>
<li>Bab 13: Latihan terpandu Hausdorff (5 subbab)</li>
<li>Bab 14: Latihan terpandu regular dan normal (5 subbab)</li>
<li>Bab 15: Soal cerita memisahkan dua daerah (5 subbab)</li>
<li>Bab 16: Menaksir tingkat separasi (5 subbab)</li>
<li>Bab 17: Separasi dan sifat ruang (5 subbab)</li>
<li>Bab 18: Kajian kasus aksioma pada topologi khusus (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan aksioma separasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan motivasi, konvensi penamaan, dan prasyarat topologis untuk seluruh hierarki aksioma separasi T₀–T₄ tanpa masuk ke bukti rinci masing-masing tingkat. Rujukan utama bab: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Motivasi pemisahan titik dan himpunan dalam topologi umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1A adalah Motivasi pemisahan titik dan himpunan dalam topologi umum dalam kerangka gagasan aksioma separasi. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa aksioma topologi dasar belum cukup untuk membedakan titik atau menjamin ketunggalan limit seperti pada ruang Euklides.</p>
  <h4>Poin bahasan</h4><p>Kegagalan topologi indiskrit membedakan titik; kebutuhan akan persekitaran terbuka saling asing; analogi jarak positif pada ruang metrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada (X, τ), sifat separasi meminta keberadaan U, V ∈ τ dengan syarat keanggotaan dan keterpisahan U ∩ V = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi objek yang ingin dipisahkan (dua titik, titik dan himpunan tertutup, atau dua himpunan tertutup). 2. Periksa apakah τ cukup kaya untuk menyediakan himpunan terbuka saling asing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada topologi indiskrit τ = {∅, X} dengan |X| ≥ 2, setiap barisan konvergen ke semua titik sekaligus. Latihan: berikan contoh dua titik x ≠ y pada X = {a, b, c} yang tidak terpisahkan oleh topologi τ = {∅, {a}, {a, b, c}}.</p>
  <h4>Batas Cakupan</h4><p>Hanya memotivasi kebutuhan separasi; definisi formal tiap tingkat diberikan di Bab 2–7.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual seluruh buku setelah Buku 11–14 pada cabang Topologi. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua ruang topologi otomatis memiliki sifat separasi seperti ℝⁿ.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi penamaan T₀–T₄: Munkres vs Steen–Seebach</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1B adalah Konvensi penamaan T₀–T₄: Munkres vs Steen–Seebach dalam kerangka gagasan aksioma separasi. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan konvensi literatur mengenai apakah syarat T₁ dimasukkan ke dalam definisi T₃ (regular) dan T₄ (normal).</p>
  <h4>Poin bahasan</h4><p>Perbedaan istilah regular vs T₃ dan normal vs T₄; alasan Munkres dan Willard menyertakan T₁; cara membaca pustaka Steen &amp; Seebach.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi buku ini (mengikuti Munkres): T₃ = regular ∧ T₁; T₄ = normal ∧ T₁; T₂ = Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat mengutip teorema dari buku rujukan, cek apakah penulis mengartikan T₃ sebagai regular murni atau regular + T₁. 2. Konversikan pernyataan secara eksplisit agar tidak terjadi salah implikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang indiskrit dua titik memenuhi syarat regular murni dan normal murni (karena himpunan tertutup tak kosong hanyalah X sendiri), tetapi gagal T₁ sehingga bukan T₃ maupun T₄ dalam konvensi Munkres. Latihan: periksa apakah ruang X = {a, b} dengan τ = {∅, {a}, {a, b}} normal murni dan apakah T₄.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas T₅ atau T₆ secara mendalam di bab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Dipakai konsisten pada Bab 6, 7, 11, dan seluruh matriks contoh tandingan. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyalin pernyataan T₄ ⇒ T₂ dari Steen &amp; Seebach tanpa menyadari bahwa T₄ tanpa T₁ tidak menjamin T₂.</p>
  </details>
  <details>
  <summary><h3>C. Sifat topologis dan invarian homeomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1C adalah Sifat topologis dan invarian homeomorfisme dalam kerangka gagasan aksioma separasi. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa setiap aksioma separasi T₀–T₄ bersifat invarian terhadap homeomorfisme.</p>
  <h4>Poin bahasan</h4><p>Pemetaan bijektif bikontinu f: X → Y; pengawetan keterbukaan, ketertutupan, dan irisan kosong; penggunaan separasi untuk membedakan dua ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>f: X → Y homeomorfisme ⇒ (X memenuhi T_k ⇔ Y memenuhi T_k) untuk k ∈ {0, 1, 2, 3, 4}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil pasangan objek (titik/tertutup) di Y. 2. Tarik kembali melalui f⁻¹ ke X. 3. Pisahkan dengan U, V terbuka di X. 4. Dorong kembali f(U), f(V) yang tetap terbuka dan saling asing di Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ℝ dengan topologi biasa (T₂) tidak mungkin homeomorfik dengan ℝ bertopologi kofinit (non-T₂). Latihan: gunakan sifat T₁ untuk membuktikan bahwa {0, 1} bertopologi Sierpiński tidak homeomorfik dengan ruang diskrit dua titik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas invarian separasi terhadap pemetaan kontinu umum (lihat Bab 10 untuk kuosien).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep homeomorfisme (Buku 08) dengan klasifikasi ruang separasi. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemetaan kontinu bijektif saja cukup untuk mentransfer sifat T₂ dari domain ke kodomain.</p>
  </details>
  <details>
  <summary><h3>D. Prasyarat himpunan buka, tutup, dan penutup titik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1D adalah Prasyarat himpunan buka, tutup, dan penutup titik dalam kerangka gagasan aksioma separasi. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan ulang keterpisahan dengan bahasa komplemen dan operator penutup cl(A).</p>
  <h4>Poin bahasan</h4><p>Definisi persekitaran terbuka; hubungan x ∈ cl(A) dengan irisan persekitaran terbuka; ekuivalensi A ⊆ U dengan Uᶜ ⊆ Aᶜ.</p>
  <h4>Definisi &amp; notasi</h4><p>x ∉ cl(A) ⇔ ∃U ∈ τ dengan x ∈ U dan U ∩ A = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis ulang syarat keterpisahan dalam bentuk irisan kosong. 2. Bila diperlukan, gunakan penutup cl(U) untuk memverifikasi ketertutupan daerah penyangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ, untuk A = (0, 1), titik x = 2 memenuhi 2 ∉ cl(A) = [0, 1] karena persekitaran (3/2, 5/2) saling asing dengan A. Latihan: nyatakan syarat x ∉ cl({y}) dalam bahasa himpunan terbuka.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan pembaca sudah menguasai operator penutup dan interior dari Buku 06–07.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa dasar untuk karakterisasi T₀ di Bab 2 dan karakterisasi T₃/T₄ di Bab 6–7. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan syarat U ∩ V = ∅ dengan syarat lebih kuat cl(U) ∩ cl(V) = ∅.</p>
  </details>
  <details>
  <summary><h3>E. Peran separasi dalam analisis, geometri, dan jembatan buku berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1E adalah Peran separasi dalam analisis, geometri, dan jembatan buku berikutnya dalam kerangka gagasan aksioma separasi. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan kontribusi aksioma separasi terhadap ketunggalan limit, eksistensi fungsi kontinu pemisah, dan metrisabilitas.</p>
  <h4>Poin bahasan</h4><p>T₂ untuk analisis limit; T₄ untuk Lema Urysohn dan Perluasan Tietze; T₃ + basis terhitung untuk Teorema Metrisasi Urysohn.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur besar: T₂ ⇒ limit unik; T₄ ⇒ fungsi Urysohn; T₃ ∧ keterbilangan-2 ⇒ terpetakan ke metrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan teorema analisis atau geometri apa yang hendak diterapkan. 2. Baca syarat separasi minimum pada hipotesis teorema tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teorema Nilai Ekstrem pada ruang kompak memerlukan kodomain ℝ yang T₂ agar maksimum/minimum tercapai dan unik; Teorema Metrisasi Urysohn (Buku 18) meminta ruang T₃ dan second-countable. Latihan: petakan prasyarat separasi bagi tiga teorema favorit Anda dari kalkulus lanjutan.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Lema Urysohn, Tietze, dan Metrisasi berada di Buku 16 dan 18.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan rumpun 04 agar buku ini fokus pada aksioma separasi murni. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa ruang separasi tinggi (seperti T₄) selalu dapat dimetrisasi tanpa syarat keterbilangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ruang T₀ (Kolmogorov)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji tingkat separasi paling lemah, yaitu T₀, beserta karakterisasi penutup titik tunggal, prati-urutan spesialisasi, contoh tandingan, dan kuosien Kolmogorov. Rujukan utama bab: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <details>
  <summary><h3>A. Definisi formal dan karakterisasi penutup titik tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2A adalah Definisi formal dan karakterisasi penutup titik tunggal dalam kerangka ruang t₀ (kolmogorov). Rujukan utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kesetaraan definisi T₀ dengan sifat bahwa dua titik berbeda memiliki penutup titik tunggal yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Definisi satu arah persekitaran terbuka (x ∈ U, y ∉ U atau y ∈ U, x ∉ U); perbandingan himpunan cl({x}) dan cl({y}).</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₀ ⇔ ∀x ≠ y ∈ X, cl({x}) ≠ cl({y}).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika x ∈ U dan y ∉ U, maka x ∉ cl({y}) sementara x ∈ cl({x}), jadi cl({x}) ≠ cl({y}). 2. Sebaliknya, jika cl({x}) ≠ cl({y}), misal x ∉ cl({y}), maka U = X \ cl({y}) memuat x tetapi tidak memuat y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruang Sierpiński S = {0, 1} dengan τ = {∅, {1}, {0, 1}}, diperoleh cl({0}) = {0} dan cl({1}) = {0, 1}, keduanya berbeda sehingga S adalah T₀. Latihan: periksa apakah cl({a}) ≠ cl({b}) untuk setiap pasang titik pada X = {a, b, c}, τ = {∅, {a}, {a, b}, {a, b, c}}.</p>
  <h4>Batas Cakupan</h4><p>Belum menuntut dua persekitaran saling asing sekaligus (itu tugas T₂).</p>
  <h4>Keterkaitan</h4><p>Menyediakan kriteria uji paling cepat untuk T₀ pada himpunan hingga maupun tak hingga. Sumber utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menuntut keberadaan dua himpunan terbuka sekaligus padahal T₀ hanya meminta satu himpunan terbuka untuk salah satu titik.</p>
  </details>
  <details>
  <summary><h3>B. Ruang Sierpiński dan topologi orde parsial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2B adalah Ruang Sierpiński dan topologi orde parsial dalam kerangka ruang t₀ (kolmogorov). Rujukan utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi sifat T₀ pada ruang Sierpiński serta topologi sinar kanan (a, ∞) pada ℝ.</p>
  <h4>Poin bahasan</h4><p>Konstruksi topologi Alexandrov pada poset; ruang Sierpiński sebagai blok pembangun; topologi sinar atas τ_R = {∅, ℝ} ∪ {(a, ∞) : a ∈ ℝ}.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada (ℝ, τ_R), untuk x &lt; y berlaku y ∈ (x, ∞) dan x ∉ (x, ∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sebarang x, y ∈ ℝ dengan x ≠ y; tanpa mengurangi keumuman misalkan x &lt; y. 2. Pilih U = (x, ∞) ∈ τ_R. 3. Verifikasi y ∈ U dan x ∉ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (ℝ, τ_R), penutup titik tunggal adalah cl({y}) = (-∞, y]. Jika x &lt; y maka x ∈ cl({y}) tetapi y ∉ cl({x}). Latihan: buktikan bahwa (ℝ, τ_R) bukan T₁.</p>
  <h4>Batas Cakupan</h4><p>Keterhubungan dan sifat kompak ruang Sierpiński dibahas di Buku 11–13 dan ringkas di Bab 17A.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh standar T₀ yang gagal T₁ untuk matriks Bab 11. Sumber utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan titik {1} tertutup di ruang Sierpiński hanya karena {1} terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Prati-urutan spesialisasi pada ruang topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2C adalah Prati-urutan spesialisasi pada ruang topologi dalam kerangka ruang t₀ (kolmogorov). Rujukan utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan relasi prati-urutan spesialisasi dari topologi sebarang dan membuktikan sifat antisimetris setara dengan T₀.</p>
  <h4>Poin bahasan</h4><p>Definisi x ≤ y ⇔ x ∈ cl({y}); refleksivitas dan transitivitas pada semua ruang; antisimetri khusus untuk T₀.</p>
  <h4>Definisi &amp; notasi</h4><p>≤ bersifat orde parsial ⇔ (X, τ) adalah ruang T₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Refleksif: x ∈ cl({x}). 2. Transitif: x ∈ cl({y}) ∧ y ∈ cl({z}) ⇒ cl({x}) ⊆ cl({y}) ⊆ cl({z}) ⇒ x ∈ cl({z}). 3. Antisimetri: x ≤ y ∧ y ≤ x ⇒ cl({x}) = cl({y}) ⇒ x = y iff T₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruang Sierpiński S = {0, 1} dengan {1} terbuka, diperoleh 0 ∈ cl({1}) sehingga 0 ≤ 1, sedangkan 1 ∉ cl({0}) sehingga relasi tegas antisimetri. Latihan: tentukan orde parsial spesialisasi pada topologi τ = {∅, {a}, {b}, {a, b}, {a, b, c}}.</p>
  <h4>Batas Cakupan</h4><p>Kajian mendalam topologi domain (Scott topology) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori orde pada aljabar/ilmu komputer teoretis dengan aksioma separasi dasar. Sumber utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira orde parsial spesialisasi selalu tidak trivial di ruang Hausdorff (faktanya pada T₁ orde ini selalu diskrit: x ≤ y ⇔ x = y).</p>
  </details>
  <details>
  <summary><h3>D. Contoh tandingan: ruang indiskrit dan pseudometrik tak metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2D adalah Contoh tandingan: ruang indiskrit dan pseudometrik tak metrik dalam kerangka ruang t₀ (kolmogorov). Rujukan utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkonstruksi ruang yang gagal memenuhi T₀ beserta pasangan titik yang tak terbedakan secara topologis.</p>
  <h4>Poin bahasan</h4><p>Titik-titik tak terbedakan secara topologis (topologically indistinguishable); ruang indiskrit |X| ≥ 2; pseudometrik d(x, y) = |f(x) - f(y)| dengan f tidak injektif.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x, y) = 0 dengan x ≠ y ⇒ setiap bola terbuka B(x, ε) memuat y ⇒ gagal T₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih dua titik berbeda x ≠ y dengan jarak pseudometrik nol. 2. Tunjukkan setiap himpunan terbuka yang memuat x juga memuat y dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ² dengan pseudometrik d((x₁, y₁), (x₂, y₂)) = |x₁ - x₂|, titik (0, 0) dan (0, 1) tidak terbedakan secara topologis sehingga gagal T₀. Latihan: buktikan bahwa ruang L¹ mentah sebelum kuosien fungsi sama hampir di mana-mana gagal memenuhi T₀.</p>
  <h4>Batas Cakupan</h4><p>Teori ukuran dan ruang Lᵖ formal dikaji di cabang Analisis.</p>
  <h4>Keterkaitan</h4><p>Memberi motivasi langsung bagi identifikasi kuosien Kolmogorov pada subbab 2E. Sumber utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap ruang yang memiliki fungsi jarak nonnegatif otomatis T₀.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi kuosien Kolmogorov X/∼</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2E adalah Identifikasi kuosien Kolmogorov X/∼ dalam kerangka ruang t₀ (kolmogorov). Rujukan utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun ruang kuosien T₀ dari sebarang ruang topologi dengan mengidentifikasi titik-titik yang tak terbedakan secara topologis.</p>
  <h4>Poin bahasan</h4><p>Relasi ekuivalensi x ∼ y ⇔ cl({x}) = cl({y}); proyeksi kuosien π: X → X/∼; sifat bahwa π merupakan peta terbuka dan tertutup sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>X/∼ selalu memenuhi T₀; X adalah T₀ ⇔ setiap kelas ekuivalensi [x] berukuran 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan x ∼ y iff cl({x}) = cl({y}). 2. Buktikan setiap himpunan terbuka U ∈ τ bersifat saturasi penuh (π⁻¹(π(U)) = U). 3. Simpulkan jika [x] ≠ [y], maka cl({x}) ≠ cl({y}) menghasilkan himpunan terbuka di X/∼ yang memisahkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kuosien Kolmogorov dari pseudometrik d((x₁, y₁), (x₂, y₂)) = |x₁ - x₂| pada ℝ² adalah garis real ℝ dengan metrik biasa. Latihan: tentukan ruang kuosien Kolmogorov dari X = {1, 2, 3, 4} dengan τ = {∅, {1, 2}, {3, 4}, X}.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji kuosien umum yang merusak T₂ (lihat Bab 10C).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari ruang pseudometrik (Buku 01–04) ke ruang metrik T₂. Sumber utama: Willard (2004), §13, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira kuosien Kolmogorov mengubah sifat kompak atau keterhubungan ruang asal (faktanya tetap terjaga).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ruang T₁ (Fréchet)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aksioma T₁ yang menuntut keterpisahan dua arah dan kesetaraannya dengan ketertutupan setiap titik tunggal. Rujukan utama bab: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Definisi formal dan ekuivalensi titik tunggal tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3A adalah Definisi formal dan ekuivalensi titik tunggal tertutup dalam kerangka ruang t₁ (fréchet). Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa sebuah ruang bersifat T₁ jika dan hanya jika setiap himpunan tunggal {x} tertutup.</p>
  <h4>Poin bahasan</h4><p>Keterpisahan dua arah (∃U: x ∈ U, y ∉ U dan ∃V: y ∈ V, x ∉ V); komplemen {y} sebagai gabungan himpunan terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₁ ⇔ ∀x ∈ X, {x} tertutup ⇔ ∀F ⊆ X berhingga, F tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (⇒) Untuk y ≠ x, pilih U_y terbuka memuat y dan tidak memuat x; maka X \ {x} = ⋃_{y≠x} U_y terbuka sehingga {x} tertutup. 2. (⇐) Untuk x ≠ y, pilih U = X \ {y} dan V = X \ {x}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ℝ dengan topologi biasa memenuhi T₁ karena {x} = ℝ \ ((-∞, x) ∪ (x, ∞)) tertutup. Latihan: buktikan bahwa irisan semua persekitaran terbuka dari x di ruang T₁ tepat sama dengan {x}.</p>
  <h4>Batas Cakupan</h4><p>Belum menuntut U ∩ V = ∅; pada T₁ saja dua persekitaran boleh beririsan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat resmi dalam definisi T₃ dan T₄ pada konvensi Munkres (Bab 1B). Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan U ∩ V = ∅ dari dua persekitaran terpisah U = X \ {y} dan V = X \ {x}.</p>
  </details>
  <details>
  <summary><h3>B. Topologi kofinit: ruang T₁ tak hingga yang bukan T₂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3B adalah Topologi kofinit: ruang T₁ tak hingga yang bukan T₂ dalam kerangka ruang t₁ (fréchet). Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa topologi kofinit pada himpunan tak hingga bersifat T₁ tetapi gagal memenuhi T₂.</p>
  <h4>Poin bahasan</h4><p>Definisi τ_cf = {∅} ∪ {U ⊆ X : X \ U berhingga}; sifat bahwa dua himpunan terbuka tak kosong selalu beririsan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk |X| = ∞: (X, τ_cf) adalah T₁ ∧ ¬T₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk setiap x ∈ X, X \ {x} memiliki komplemen berhingga {x}, jadi {x} tertutup (T₁). 2. Jika U, V ∈ τ_cf tak kosong, maka X \ (U ∩ V) = (X \ U) ∪ (X \ V) berhingga, sehingga U ∩ V tak kosong (gagal T₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (ℕ, τ_cf), ambil x = 1 dan y = 2; setiap dua persekitaran terbuka keduanya saling beririsan pada tak hingga banyaknya bilangan asli. Latihan: tentukan semua barisan yang konvergen ke 1 pada (ℕ, τ_cf).</p>
  <h4>Batas Cakupan</h4><p>Topologi koterhitung dikaji lebih lanjut di Bab 8C dan 12D.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti pemisah tegas T₁ ⇏ T₂ pada tabel hierarki Bab 11. Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan tak kosong terbuka pada (ℕ, τ_cf) harus mengandung interval.</p>
  </details>
  <details>
  <summary><h3>C. Himpunan berhingga yang T₁ pasti berstatus diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3C adalah Himpunan berhingga yang T₁ pasti berstatus diskrit dalam kerangka ruang t₁ (fréchet). Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa setiap ruang T₁ berhingga wajib memiliki topologi diskrit.</p>
  <h4>Poin bahasan</h4><p>Gabungan hingga himpunan tertutup selalu tertutup; penarikan kesimpulan bahwa semua himpunan bagian adalah tertutup sekaligus terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>(|X| &lt; ∞ ∧ X adalah T₁) ⇒ τ = P(X).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan |X| &lt; ∞ dan X adalah T₁. 2. Setiap A ⊆ X adalah gabungan hingga titik-titik tunggal {a} yang tertutup, sehingga A tertutup. 3. Maka X \ A juga tertutup, berarti setiap A terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tidak ada ruang T₁ berhingga yang gagal T₂, karena semua ruang T₁ berhingga adalah diskrit (bahkan metrisabel dan T₄). Latihan: berapa banyak topologi T₁ yang berbeda pada himpunan berhingga berukuran n = 5?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk |X| &lt; ∞; runtuh seketika di |X| = ∞ (lihat 3B).</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman bahwa contoh pemisah T₁ \ T₂ wajib berhimpunan tak hingga. Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mencari contoh ruang T₁ bukan T₂ dengan mencoba mendaftar himpunan 3 atau 4 elemen.</p>
  </details>
  <details>
  <summary><h3>D. Titik limit dan persekitaran tak hingga di ruang T₁</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3D adalah Titik limit dan persekitaran tak hingga di ruang T₁ dalam kerangka ruang t₁ (fréchet). Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa x adalah titik limit himpunan A di ruang T₁ jika dan hanya jika setiap persekitaran terbuka x memuat tak hingga banyak titik A.</p>
  <h4>Poin bahasan</h4><p>Definisi titik limit x ∈ A'; penghapusan berhingga banyak titik dari persekitaran terbuka di ruang T₁ tetap terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Di T₁: x ∈ A' ⇔ ∀U ∋ x terbuka, |U ∩ A| = ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (⇐) Jelas karena setiap U ∋ x memuat titik A selain x. 2. (⇒) Andaikan ada U ∋ x dengan U ∩ A berhingga. Misal F = (U ∩ A) \ {x}; karena F berhingga dan X adalah T₁, F tertutup, maka V = U \ F terbuka memuat x tanpa titik A selain x (kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: himpunan berhingga A = {1, 2, 3} pada ruang T₁ mana pun tidak memiliki titik limit sama sekali. Latihan: berikan contoh ruang T₀ (bukan T₁) di mana himpunan satu titik {1} memiliki titik limit.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin ketunggalan limit barisan (lihat contoh (ℕ, τ_cf) di mana barisan (1, 2, 3, …) konvergen ke setiap n ∈ ℕ).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis barisan dan titik akumulasi di Bab 5. Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat T₁ menjamin setiap titik limit merupakan limit suatu barisan.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan konseptual T₀ vs T₁</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3E adalah Perbandingan konseptual T₀ vs T₁ dalam kerangka ruang t₁ (fréchet). Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum perbedaan kualitatif dan sifat aljabar antara ruang T₀ dan ruang T₁.</p>
  <h4>Poin bahasan</h4><p>Simetri keterpisahan; orde spesialisasi diskrit pada T₁; ketertutupan titik tunggal vs ketidaksamaan penutup.</p>
  <h4>Definisi &amp; notasi</h4><p>T₁ ⇒ T₀; contoh pemisah: ruang Sierpiński S ∈ T₀ \ T₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi ketertutupan titik {x} langsung menjamin T₁ sekaligus T₀. 2. Jika {x} tidak tertutup, uji apakah dua titik berbeda tetap memiliki penutup berbeda (T₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada S = {0, 1}, {1} tidak tertutup sehingga gagal T₁, tetapi cl({0}) ≠ cl({1}) sehingga tetap T₀. Latihan: lengkapi tabel perbandingan T₀ dan T₁ berdasarkan simetri, orde spesialisasi, dan kasus |X| &lt; ∞.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan penuh lima tingkat diletakkan di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan prasyarat sebelum masuk ke ruang Hausdorff (Bab 4). Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan himpunan terbuka satu arah dengan titik tunggal tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ruang Hausdorff (T₂)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan aksioma separasi terpenting dalam analisis dan geometri, yaitu ruang Hausdorff (T₂), beserta kriteria diagonal dan pemisahan himpunan hingga. Rujukan utama bab: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Definisi formal ruang Hausdorff (T₂)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4A adalah Definisi formal ruang Hausdorff (T₂) dalam kerangka ruang hausdorff (t₂). Rujukan utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan dan memverifikasi definisi ruang Hausdorff dengan dua persekitaran terbuka yang saling asing.</p>
  <h4>Poin bahasan</h4><p>Syarat ∀x ≠ y ∈ X, ∃U, V ∈ τ dengan x ∈ U, y ∈ V, dan U ∩ V = ∅; implikasi T₂ ⇒ T₁.</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₂ ⇔ ∀x ≠ y, ∃U, V ∈ τ : x ∈ U, y ∈ V, U ∩ V = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sebarang dua titik berbeda x, y ∈ X. 2. Konstruksikan secara eksplisit U memuat x dan V memuat y. 3. Buktikan tidak ada z ∈ U ∩ V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ℝ dengan topologi biasa memenuhi T₂; untuk x &lt; y pilih r = (y - x)/2, maka U = (x - r, x + r) dan V = (y - r, y + r) saling asing. Latihan: buktikan bahwa setiap ruang diskrit adalah Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut cl(U) ∩ cl(V) = ∅ (itu syarat ruang Urysohn / completely Hausdorff).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar semua sifat ketunggalan limit dan kekompakan di Bab 5. Sumber utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa satu pasangan titik tertentu alih-alih sembarang x ≠ y.</p>
  </details>
  <details>
  <summary><h3>B. Setiap ruang metrik bersifat Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4B adalah Setiap ruang metrik bersifat Hausdorff dalam kerangka ruang hausdorff (t₂). Rujukan utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara formal bahwa topologi yang diinduksi oleh sebarang metrik d selalu memenuhi T₂.</p>
  <h4>Poin bahasan</h4><p>Pemilihan jari-jari r = d(x, y)/2; penggunaan ketaksamaan segitiga untuk membuktikan B(x, r) ∩ B(y, r) = ∅.</p>
  <h4>Definisi &amp; notasi</h4><p>d(x, y) &gt; 0, r = d(x, y)/2 ⇒ B(x, r) ∩ B(y, r) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil x ≠ y; menurut aksioma metrik, ε = d(x, y) &gt; 0. 2. Bentuk bola terbuka U = B(x, ε/2) dan V = B(y, ε/2). 3. Andaikan z ∈ U ∩ V; maka d(x, y) ≤ d(x, z) + d(z, y) &lt; ε/2 + ε/2 = ε, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (C[0, 1], d_∞), jika f ≠ g maka δ = sup |f(t) - g(t)| &gt; 0, sehingga bola sup berjari-jari δ/2 saling asing. Latihan: buktikan ulang teorema ini dengan jari-jari r = d(x, y)/3.</p>
  <h4>Batas Cakupan</h4><p>Konvers tidak berlaku (ada ruang T₂ non-metrisabel seperti garis Sorgenfrey ℝ_ℓ; lihat Buku 17–18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumpun 01 (Ruang Metrik) ke rumpun 04 (Aksioma Separasi). Sumber utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Memakai r = d(x, y) penuh sehingga dua bola terbuka bisa beririsan.</p>
  </details>
  <details>
  <summary><h3>C. Monotonisitas T₂ terhadap penguatan topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4C adalah Monotonisitas T₂ terhadap penguatan topologi dalam kerangka ruang hausdorff (t₂). Rujukan utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa jika τ₁ ⊆ τ₂ dan (X, τ₁) Hausdorff, maka (X, τ₂) juga Hausdorff.</p>
  <h4>Poin bahasan</h4><p>Pengertian topologi lebih halus (finer topology); pengawetan U, V ∈ τ₁ sebagai anggota τ₂; penerapan cepat pada garis Sorgenfrey ℝ_ℓ dan topologi K.</p>
  <h4>Definisi &amp; notasi</h4><p>(τ₁ ⊆ τ₂ ∧ (X, τ₁) ∈ T₂) ⇒ (X, τ₂) ∈ T₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil dua titik berbeda x ≠ y. 2. Karena (X, τ₁) Hausdorff, ada U, V ∈ τ₁ memisahkan x dan y. 3. Karena τ₁ ⊆ τ₂, keduanya juga berada di τ₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis Sorgenfrey ℝ_ℓ lebih halus dari ℝ biasa (τ_std ⊆ τ_ℓ), dan topologi K lebih halus dari ℝ biasa (τ_std ⊆ τ_K), sehingga keduanya langsung T₂ tanpa bukti ulang. Latihan: apakah pelemahan topologi (τ₂ ⊆ τ₁) melestarikan T₂?</p>
  <h4>Batas Cakupan</h4><p>Prinsip ini hanya berlaku untuk T₀, T₁, T₂ (TIDAK berlaku untuk regular/T₃ dan normal/T₄; contoh: topologi K adalah T₂ lebih halus dari ℝ tetapi gagal T₃!).</p>
  <h4>Keterkaitan</h4><p>Menghemat pembuktian pada Bab 6D dan katalog contoh Bab 8. Sumber utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperhalus topologi selalu melestarikan regularitas dan normalitas.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria diagonal tertutup pada hasil kali X × X</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4D adalah Kriteria diagonal tertutup pada hasil kali X × X dalam kerangka ruang hausdorff (t₂). Rujukan utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa (X, τ) Hausdorff jika dan hanya jika diagonal Δ_X = {(x, x) : x ∈ X} tertutup di dalam topologi produk X × X.</p>
  <h4>Poin bahasan</h4><p>Geometri komplemen (X × X) \ Δ_X; persegi panjang terbuka U × V sebagai basis topologi produk.</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₂ ⇔ Δ_X = {(x, x) : x ∈ X} tertutup di X × X.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (⇒) Ambil (x, y) ∉ Δ_X (jadi x ≠ y). Pilih U, V terbuka saling asing memuat x dan y; maka (x, y) ∈ U × V ⊆ (X × X) \ Δ_X. 2. (⇐) Jika (X × X) \ Δ_X terbuka, untuk x ≠ y ada basis U × V memuat (x, y) dan asing dengan Δ_X, sehingga U ∩ V = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ × ℝ, diagonal adalah garis y = x yang tertutup. Pada ruang Sierpiński S = {0, 1}, titik (0, 1) tidak dapat ditutupi persegi panjang terbuka yang menghindari {(0, 0), (1, 1)}. Latihan: buktikan bahwa untuk pemetaan kontinu f, g: Z → X dengan X Hausdorff, himpunan {z ∈ Z : f(z) = g(z)} tertutup di Z.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi pada grafik fungsi kontinu dibahas di Bab 13D.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan terpandu diagonal pada Bab 13A. Sumber utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan Δ_X tertutup karena setiap titik tunggal di Δ_X tertutup (itu hanya perlu T₁).</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan serempak pasangan titik hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4E adalah Pemisahan serempak pasangan titik hingga dalam kerangka ruang hausdorff (t₂). Rujukan utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa n titik berbeda di ruang Hausdorff dapat dipisahkan sekaligus oleh n himpunan terbuka saling asing berpasangan.</p>
  <h4>Poin bahasan</h4><p>Induksi matematika pada n; pemanfaatan irisan hingga himpunan terbuka tetap terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>∀x₁, …, x_n berbeda di T₂, ∃U₁, …, U_n ∈ τ : x_i ∈ U_i ∧ U_i ∩ U_j = ∅ (i ≠ j).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Basis n = 2 adalah definisi T₂. 2. Langkah induksi: pisahkan x₁, …, x_{n-1} oleh W₁, …, W_{n-1}. Untuk tiap i &lt; n, pisahkan x_i dari x_n oleh A_i dan B_i. Tetapkan U_i = W_i ∩ A_i dan U_n = ⋂_{i=1}^{n-1} B_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memisahkan {-1, 0, 1} di ℝ, irisan persekitaran memberi (-3/2, -1/2), (-1/2, 1/2), dan (1/2, 3/2) yang saling asing berpasangan. Latihan: mengapa argumen ini gagal jika himpunan titiknya tak hingga terhitung?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk himpunan berhingga; kasus himpunan kompak dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan sifat irisan hingga pada aksioma topologi. Sumber utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengambil gabungan alih-alih irisan saat membangun persekitaran titik x_n.</p>
  </details>
  <details>
  <summary><h3>F. Contoh standar ruang Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4F adalah Contoh standar ruang Hausdorff dalam kerangka ruang hausdorff (t₂). Rujukan utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi sifat T₂ pada berbagai ruang klasik termasuk ℝⁿ, ruang Sorgenfrey ℝ_ℓ, dan himpunan Cantor.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan contoh: ruang Euklides, topologi orde linier, subruang dari ℝⁿ, dan penguatan topologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh baku: ℝⁿ, Sⁿ, C (Cantor), ℝ_ℓ, ℝ_K, serta semua ruang metrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah ruang berasal dari metrik, orde linier, subruang T₂, atau penguatan topologi T₂. 2. Terapkan kriteria terpendek dari 4B–4C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap topologi orde linier bersifat Hausdorff (untuk x &lt; y, jika ada z di antara x dan y pakai (-∞, z) dan (z, ∞); jika tidak ada, pakai (-∞, y) dan (x, ∞)). Latihan: verifikasi bahwa ruang barisan ℓ^∞ dengan metrik sup bersifat Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Contoh ruang non-Hausdorff dipusatkan pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi koleksi contoh rujukan untuk perbandingan di Bab 5–7. Sumber utama: Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari dua titik berbeda di antara x dan y pada topologi orde tanpa menangani kasus bertetangga langsung (gap).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sifat ruang Hausdorff</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi konsekuensi struktural utama dari aksioma Hausdorff terhadap limit, himpunan kompak, dan pemisahan himpunan kompak saling asing. Rujukan utama bab: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Ketunggalan limit barisan dan jala (net)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5A adalah Ketunggalan limit barisan dan jala (net) dalam kerangka sifat ruang hausdorff. Rujukan utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa di ruang Hausdorff setiap barisan (dan jala) konvergen memiliki tepat satu limit, serta memahami keterbatasan konversnya.</p>
  <h4>Poin bahasan</h4><p>Bukti kontradiksi menggunakan U ∩ V = ∅; perumusan serupa dengan jala untuk ruang non-first-countable; konvers: limit jala unik ⇔ T₂.</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah T₂ ⇒ (x_n → x ∧ x_n → y ⇒ x = y); (∀jala (x_α), limit unik ⇔ X adalah T₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Andaikan x ≠ y dengan x_n → x dan x_n → y. 2. Pilih U ∋ x, V ∋ y terbuka saling asing. 3. Terdapat N₁, N₂ sehingga x_n ∈ U untuk n ≥ N₁ dan x_n ∈ V untuk n ≥ N₂. 4. Untuk n ≥ max(N₁, N₂), x_n ∈ U ∩ V = ∅, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ruang (ℝ, τ_cc) (topologi koterhitung), setiap barisan konvergen hanya yang akhirnya konstan sehingga limit barisan unik, TETAPI ruang ini bukan T₂! Latihan: buktikan pernyataan tersebut untuk barisan di (ℝ, τ_cc).</p>
  <h4>Batas Cakupan</h4><p>Uraian penuh teori jala/filter berada di Buku lanjutan; di sini cukup pernyataan kriteria dan kontradiksi barisan.</p>
  <h4>Keterkaitan</h4><p>Mengantisipasi kesalahan umum di Bab 12D tentang limit barisan unik. Sumber utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketunggalan limit barisan cukup untuk menyimpulkan suatu ruang adalah Hausdorff.</p>
  </details>
  <details>
  <summary><h3>B. Himpunan kompak di ruang Hausdorff selalu tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5B adalah Himpunan kompak di ruang Hausdorff selalu tertutup dalam kerangka sifat ruang hausdorff. Rujukan utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan teorema bahwa jika K kompak di ruang Hausdorff X, maka K tertutup di X.</p>
  <h4>Poin bahasan</h4><p>Pembentukan selimut terbuka dari titik di luar K; ekstraksi subselimut berhingga; irisan hingga persekitaran y ∈ X \ K.</p>
  <h4>Definisi &amp; notasi</h4><p>(K kompak ∧ X adalah T₂) ⇒ K tertutup di X.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang y ∈ X \ K. 2. Untuk tiap x ∈ K, pisahkan x dan y dengan U_x ∋ x dan V_x ∋ y terbuka saling asing. 3. {U_x : x ∈ K} meliputi K; ekstrak subselimut berhingga U_{x₁}, …, U_{x_n}. 4. Tetapkan V = ⋂ V_{x_i} dan U = ⋃ U_{x_i}; maka y ∈ V ⊆ X \ K, sehingga X \ K terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ruang (ℕ, τ_cf), semua himpunan bagian bersifat kompak, termasuk himpunan tak hingga seperti bilangan genap 2ℕ yang TIDAK tertutup karena gagal T₂. Latihan: gunakan teorema ini untuk membuktikan bahwa irisan dua himpunan kompak di T₂ tetap kompak.</p>
  <h4>Batas Cakupan</h4><p>Sifat kekompakan intrinsik dipelajari di Buku 13; bab ini fokus pada peran T₂.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah utama bagi pembuktian pemisahan kompak 5C–5E dan homeomorfisme kompak–Hausdorff 17C. Sumber utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bukti ini tanpa mengasumsikan X bersifat Hausdorff.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan satu titik dan himpunan kompak saling asing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5C adalah Pemisahan satu titik dan himpunan kompak saling asing dalam kerangka sifat ruang hausdorff. Rujukan utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan kembali konstruksi subbab 5B untuk memisahkan titik y ∉ K dan himpunan kompak K oleh dua himpunan terbuka saling asing.</p>
  <h4>Poin bahasan</h4><p>Pasangan U = ⋃_{i=1}^n U_{x_i} dan V = ⋂_{i=1}^n V_{x_i}; bukti U ∩ V = ∅.</p>
  <h4>Definisi &amp; notasi</h4><p>X ∈ T₂, K kompak, y ∉ K ⇒ ∃U, V ∈ τ : K ⊆ U, y ∈ V, U ∩ V = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari konstruksi 5B, periksa K ⊆ U karena subselimut. 2. Periksa y ∈ V karena y berada di setiap V_{x_i}. 3. Jika z ∈ U ∩ V, maka z ∈ U_{x_j} dan z ∈ V ⊆ V_{x_j} untuk suatu j, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ, titik y = 0 dan kompak K = [1, 2] dipisahkan oleh U = (1/2, 5/2) dan V = (-1/2, 1/2). Latihan: mengapa konstruksi ini gagal untuk y = 0 dan himpunan tertutup tak kompak F = {1/n : n ≥ 1}?</p>
  <h4>Batas Cakupan</h4><p>Bukan teorema untuk himpunan tertutup umum (itu menuntut regularitas / Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pemisahan dua himpunan kompak (5D). Sumber utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil ini dapat langsung diterapkan ke dua himpunan tertutup tanpa syarat kompak.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan dua himpunan kompak saling asing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5D adalah Pemisahan dua himpunan kompak saling asing dalam kerangka sifat ruang hausdorff. Rujukan utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa di ruang Hausdorff, dua himpunan kompak K₁ dan K₂ dengan K₁ ∩ K₂ = ∅ dapat dipisahkan oleh dua himpunan terbuka saling asing.</p>
  <h4>Poin bahasan</h4><p>Penerapan berulang subbab 5C untuk tiap titik x ∈ K₁ terhadap K₂; pengambilan subselimut berhingga pada K₁.</p>
  <h4>Definisi &amp; notasi</h4><p>X ∈ T₂, K₁, K₂ kompak, K₁ ∩ K₂ = ∅ ⇒ ∃U, V ∈ τ : K₁ ⊆ U, K₂ ⊆ V, U ∩ V = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk tiap x ∈ K₁, karena x ∉ K₂, gunakan 5C untuk memperoleh A_x ∋ x dan B_x ⊇ K₂ terbuka saling asing. 2. Ekstrak subselimut berhingga A_{x₁}, …, A_{x_m} bagi K₁. 3. Ambil U = ⋃ A_{x_i} dan V = ⋂ B_{x_i}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ², dua lingkaran konsentris K₁ = S¹(0, 1) dan K₂ = S¹(0, 2) dipisahkan oleh anulus terbuka {0,5 &lt; ||z|| &lt; 1,5} dan {1,5 &lt; ||z|| &lt; 2,5}. Latihan: periksa apakah dua kurva tertutup tak terbatas di ℝ², yaitu y = 0 dan y = 1/x, dapat dipisahkan oleh persekitaran berjari-jari konstan.</p>
  <h4>Batas Cakupan</h4><p>Jarak numerik eksplisit d(K₁, K₂) &gt; 0 dibahas dalam konteks pemodelan Bab 15C.</p>
  <h4>Keterkaitan</h4><p>Secara langsung membuktikan bahwa ruang kompak Hausdorff bersifat normal (5E). Sumber utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengekstrak subselimut berhingga pada K₁ sehingga V menjadi irisan tak hingga yang belum tentu terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Teorema: setiap ruang kompak Hausdorff adalah normal (T₄)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5E adalah Teorema: setiap ruang kompak Hausdorff adalah normal (T₄) dalam kerangka sifat ruang hausdorff. Rujukan utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa kompak + Hausdorff secara otomatis menghasilkan ruang T₄.</p>
  <h4>Poin bahasan</h4><p>Fakta bahwa subruang tertutup dari ruang kompak adalah kompak; aplikasi langsung 5D pada dua himpunan tertutup saling asing.</p>
  <h4>Definisi &amp; notasi</h4><p>(X kompak ∧ X ∈ T₂) ⇒ X ∈ T₄ (dan karenanya juga T₃).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan A, B ⊆ X tertutup dan saling asing. 2. Karena X kompak, A dan B kompak. 3. Karena X Hausdorff, gunakan 5D untuk memperoleh U, V terbuka saling asing dengan A ⊆ U dan B ⊆ V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola tertutup B̄ⁿ, torus T², dan himpunan Cantor C semuanya otomatis T₄ tanpa konstruksi metrik. Latihan: gunakan teorema ini untuk membuktikan bahwa ruang kompak Hausdorff juga bersifat regular (T₃).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ruang lokal kompak Hausdorff (lihat Bab 6E untuk sifat T₃-nya).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup jembatan kekompakan–separasi menuju Bab 6–7. Sumber utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua ruang T₄ harus kompak (faktanya ℝ adalah T₄ namun tak kompak).</p>
  </details>
  <details>
  <summary><h3>F. Ruang KC (setiap kompak tertutup) yang bukan Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5F adalah Ruang KC (setiap kompak tertutup) yang bukan Hausdorff dalam kerangka sifat ruang hausdorff. Rujukan utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali bahwa konvers subbab 5B tidak berlaku secara umum melalui contoh ruang satu-titik kompaktifikasi ruang non-lokal kompak.</p>
  <h4>Poin bahasan</h4><p>Definisi sifat KC; perbedaan posisi KC antara T₁ dan T₂; contoh ruang KC non-Hausdorff: topologi koterhitung pada himpunan tak terhitung (ℝ, τ_cc) serta kompaktifikasi satu titik dari ruang Hausdorff non-lokal kompak (misalnya ℚ*).</p>
  <h4>Definisi &amp; notasi</h4><p>T₂ ⇒ KC ⇒ T₁; implikasi balik gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil (X, τ_cc) dengan X tak terhitung; himpunan kompak di sini hanyalah himpunan berhingga. 2. Karena setiap himpunan berhingga tertutup di τ_cc, ruang ini bersifat KC. 3. Namun dua terbuka tak kosong selalu beririsan, jadi gagal T₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (ℝ, τ_cc), jika K tak hingga, pilih barisan titik berbeda {x_n} ⊆ K; himpunan X \ {x_n} terbuka dan membentuk selimut terbuka tanpa subselimut berhingga. Jadi kompak ⇔ berhingga ⇔ tertutup, tetapi gagal T₂. Latihan: buktikan bahwa kompaktifikasi satu titik dari ℚ bersifat T₁ tetapi tidak T₂.</p>
  <h4>Batas Cakupan</h4><p>Hanya dibahas sebagai pengayaan contoh tandingan dari konvers 5B.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas logika pernyataan pada Bab 5B dan matriks Bab 11. Sumber utama: Munkres (2000), §17 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §13 &amp; §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu ruang pasti Hausdorff hanya karena setiap subruang kompaknya tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ruang regular dan T₃</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aksioma separasi antara titik dan himpunan tertutup, beserta karakterisasi persekitaran penutup dan contoh klasik ruang T₂ yang gagal regular. Rujukan utama bab: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <details>
  <summary><h3>A. Definisi ruang regular dan ruang T₃</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6A adalah Definisi ruang regular dan ruang T₃ dalam kerangka ruang regular dan t₃. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan perbedaan definisi regular murni dan T₃ (regular + T₁) serta memverifikasi implikasi T₃ ⇒ T₂.</p>
  <h4>Poin bahasan</h4><p>Pemisahan x ∉ F (F tertutup) oleh U, V ∈ τ dengan x ∈ U, F ⊆ V, U ∩ V = ∅; pemanggilan T₁ agar {y} tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>X ∈ T₃ ⇔ X ∈ T₁ ∧ (∀x ∈ X, ∀F tertutup, x ∉ F ⇒ ∃U, V ∈ τ : x ∈ U, F ⊆ V, U ∩ V = ∅).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika X ∈ T₃ dan x ≠ y, maka {y} tertutup karena T₁. 2. Terapkan sifat regular pada x dan F = {y} untuk memperoleh U, V saling asing. 3. Jadi X ∈ T₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang indiskrit {a, b} regular murni (hanya F = ∅ atau X) namun bukan T₁, jadi bukan T₃. Latihan: buktikan bahwa ruang X = {a, b, c} dengan τ = {∅, {a}, {b, c}, X} regular murni tetapi bukan T₀.</p>
  <h4>Batas Cakupan</h4><p>Konvensi buku ini tetap mengacu pada Munkres (Bab 1B).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat utama Teorema Metrisasi Urysohn bersama keterbilangan kedua. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menghapus syarat T₁ saat membuktikan T₃ ⇒ T₂.</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi persekitaran penutup pada ruang regular</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6B adalah Karakterisasi persekitaran penutup pada ruang regular dalam kerangka ruang regular dan t₃. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa X regular jika dan hanya jika untuk setiap x ∈ U terbuka terdapat V terbuka dengan x ∈ V ⊆ cl(V) ⊆ U.</p>
  <h4>Poin bahasan</h4><p>Konversi F = X \ U tertutup; sifat bahwa V dan W saling asing memaksa V ⊆ X \ W yang tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>X regular ⇔ (∀x ∈ X, ∀U ∈ τ, x ∈ U ⇒ ∃V ∈ τ : x ∈ V ⊆ cl(V) ⊆ U).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (⇒) Set F = X \ U tertutup, x ∉ F. Pisahkan oleh V ∋ x dan W ⊇ F saling asing; maka V ⊆ X \ W tertutup, sehingga cl(V) ⊆ X \ W ⊆ X \ F = U. 2. (⇐) Jika F tertutup dan x ∉ F, ambil U = X \ F; peroleh V dengan x ∈ V ⊆ cl(V) ⊆ U, lalu ambil W = X \ cl(V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ, untuk x = 0 dan U = (-1, 1), pilih V = (-1/2, 1/2); maka cl(V) = [-1/2, 1/2] ⊆ (-1, 1). Latihan: terapkan karakterisasi ini untuk membuktikan bahwa setiap basis lokal terbuka di ruang regular dapat diganti dengan basis lokal himpunan tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membatasi pemilihan V pada bola metrik; berlaku pada ruang topologi umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bukti utama pada Bab 9, 10, dan perbandingan dengan normalitas (Bab 7B). Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Hanya menuliskan x ∈ V ⊆ U tanpa memastikan penutup cl(V) tetap termuat di dalam U.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan pada basis topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6C adalah Pemisahan pada basis topologi dalam kerangka ruang regular dan t₃. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa untuk mengecek regularitas cukup memeriksa himpunan U yang berasal dari suatu basis B bagi τ.</p>
  <h4>Poin bahasan</h4><p>Reduksi pemeriksaan dari seluruh τ ke basis B; penyederhanaan bukti pada ruang Sorgenfrey dan produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Cukup: ∀x ∈ X, ∀B ∈ B dengan x ∈ B, ∃V ∈ τ : x ∈ V ⊆ cl(V) ⊆ B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang U ∈ τ dan x ∈ U. 2. Karena B basis, ada B ∈ B dengan x ∈ B ⊆ U. 3. Terapkan hipotesis untuk memperoleh V sehingga x ∈ V ⊆ cl(V) ⊆ B ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada garis Sorgenfrey ℝ_ℓ, basisnya [a, b) yang sekaligus buka dan tutup (clopen)! Maka untuk V = [a, b), cl(V) = [a, b) ⊆ [a, b), sehingga ℝ_ℓ langsung T₃. Latihan: buktikan bahwa setiap ruang zero-dimensional yang T₁ (memiliki basis himpunan clopen) selalu T₃.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku otomatis untuk menguji sifat normalitas (T₄) karena melibatkan himpunan tertutup sebarang.</p>
  <h4>Keterkaitan</h4><p>Memudahkan analisis ruang Sorgenfrey di Bab 7E dan 10B. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira basis clopen otomatis menjamin ruang bersifat normal tanpa pemeriksaan tambahan (meski untuk ℝ_ℓ ya, secara umum T₃ belum T₄).</p>
  </details>
  <details>
  <summary><h3>D. Contoh klasik T₂ non-regular: topologi K pada ℝ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6D adalah Contoh klasik T₂ non-regular: topologi K pada ℝ dalam kerangka ruang regular dan t₃. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara lengkap bahwa topologi K pada ℝ (ℝ_K) bersifat Hausdorff tetapi gagal regular di titik x = 0.</p>
  <h4>Poin bahasan</h4><p>Definisi basis τ_K = {(a, b)} ∪ {(a, b) \ K} dengan K = {1/n : n ∈ ℕ}; ketertutupan K di ℝ_K; bukti kontradiksi tidak ada U, V saling asing memisahkan 0 dan K.</p>
  <h4>Definisi &amp; notasi</h4><p>ℝ_K ∈ T₂ ∧ ℝ_K ∉ T₃ (gagal pada pasangan x = 0 dan F = K).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. ℝ_K adalah T₂ karena τ_std ⊆ τ_K (Bab 4C). 2. K tertutup karena ℝ \ K = (-∞, 1) \ K ∪ … (sebenarnya K tertutup karena setiap elemennya dapat diisolasi oleh interval terbuka biasa atau dari basis (−1, 1) \ K). 3. Andaikan U ∋ 0 dan V ⊇ K terbuka saling asing. Harus ada (-ε, ε) \ K ⊆ U. Pilih n sehingga 1/n &lt; ε. Karena 1/n ∈ V, ada interval (a, b) ∋ 1/n di dalam V (tidak boleh minus K). Pilih z ∈ (1/n - δ, 1/n) \ K ⊆ U ∩ V, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: jika ε = 0,2, pilih n = 6 sehingga 1/6 ≈ 0,1667 ∈ (0, 0,2). Persekitaran titik 1/6 di V wajib memuat interval biasa (a, b) di sekitar 0,1667, sehingga memotong titik irasional/pecahan di (-0,2, 0,2) \ K ⊆ U. Latihan: periksa apakah titik x = 1 dapat dipisahkan dari F = K \ {1} di ℝ_K.</p>
  <h4>Batas Cakupan</h4><p>Sifat keterhubungan dan kekompakan ℝ_K tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh pemisah utama T₃ ⇏ sebaliknya (T₂ ⇏ T₃) di Bab 11. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa himpunan K harus diperiksa terlebih dahulu benar-benar tertutup di ℝ_K.</p>
  </details>
  <details>
  <summary><h3>E. Sifat T₃ pada ruang lokal kompak Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6E adalah Sifat T₃ pada ruang lokal kompak Hausdorff dalam kerangka ruang regular dan t₃. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa setiap ruang lokal kompak Hausdorff bersifat T₃ melalui kompaktifikasi satu titik.</p>
  <h4>Poin bahasan</h4><p>Konstruksi kompaktifikasi satu titik X* = X ∪ {∞}; fakta X* kompak Hausdorff ⇒ T₄ ⇒ T₃; pewarisan herediter T₃ pada subruang X.</p>
  <h4>Definisi &amp; notasi</h4><p>(X lokal kompak ∧ X ∈ T₂) ⇒ X* ∈ T₄ ⇒ X ∈ T₃.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika X sudah kompak, X ∈ T₄ ⇒ T₃ (Bab 5E). 2. Jika tak kompak, bentuk X* = X ∪ {∞} yang kompak dan Hausdorff. 3. Menurut 5E, X* adalah T₄, khususnya T₃. 4. Karena T₃ bersifat herediter (Bab 9A), X ⊆ X* juga T₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bidang Euklides ℝ², permukaan terbuka (0, 1) × (0, 1), dan semua manifold topologis bersifat lokal kompak Hausdorff sehingga otomatis T₃. Latihan: buktikan langsung (tanpa X*) bahwa ruang lokal kompak Hausdorff regular dengan menggunakan persekitaran kompak dari x ∈ U.</p>
  <h4>Batas Cakupan</h4><p>Kompaktifikasi satu titik secara rinci dibahas di Buku 13; bab ini memakai sifatnya sebagai alat bukti.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kekompakan lokal dengan hierarki separasi (dan jembatan ke Tychonoff di Buku 16). Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang lokal kompak Hausdorff pasti juga T₄ tanpa syarat tambahan.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan praktis T₂ vs T₃ pada ruang metrik dan non-metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6F adalah Perbandingan praktis T₂ vs T₃ pada ruang metrik dan non-metrik dalam kerangka ruang regular dan t₃. Rujukan utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih strategi pembuktian paling efisien untuk membedakan T₂ dan T₃ pada ruang contoh baru.</p>
  <h4>Poin bahasan</h4><p>Ruang metrik otomatis keduanya; ruang non-metrik T₂ perlu diuji kegagalan regularitas di titik istimewa (seperti 0 di ℝ_K).</p>
  <h4>Definisi &amp; notasi</h4><p>T₃ ⇒ T₂; pada ruang metrik keduanya ekuivalen (sama-sama benar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika ruang berasal dari metrik, langsung simpulkan T₂, T₃, dan T₄. 2. Jika ruang diperoleh dari penguatan topologi T₂ dengan menghapus satu himpunan K, curigai kegagalan T₃ di titik limit K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ℝ_K diperoleh dari ℝ dengan membuang himpunan K = {1/n} yang memiliki titik limit 0 di topologi biasa; tepat di x = 0 regularitas runtuh. Latihan: uji apakah topologi ℝ yang ditambah satu himpunan terbuka ℚ tetap Hausdorff dan apakah tetap regular.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan topologi ℚ sebagai penguatan ℝ berada di ranah latihan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan protokol taksir separasi di Bab 16. Sumber utama: Munkres (2000), §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Membuang waktu mencoba membuktikan T₃ gagal pada ruang metrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Ruang normal dan T₄</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tingkat separasi tertinggi dalam rangkaian T₀–T₄, yaitu ruang normal dan T₄, termasuk bukti bahwa semua ruang metrik adalah T₄ serta perannya menuju Lema Urysohn. Rujukan utama bab: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Definisi ruang normal dan ruang T₄</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7A adalah Definisi ruang normal dan ruang T₄ dalam kerangka ruang normal dan t₄. Rujukan utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan normal murni dari T₄ (normal + T₁) dan membuktikan implikasi T₄ ⇒ T₃ ⇒ T₂ ⇒ T₁ ⇒ T₀.</p>
  <h4>Poin bahasan</h4><p>Pemisahan dua himpunan tertutup saling asing A, B oleh U, V ∈ τ; keanggotaan titik tunggal {x} sebagai himpunan tertutup di T₄.</p>
  <h4>Definisi &amp; notasi</h4><p>X ∈ T₄ ⇔ X ∈ T₁ ∧ (∀A, B tertutup, A ∩ B = ∅ ⇒ ∃U, V ∈ τ : A ⊆ U, B ⊆ V, U ∩ V = ∅).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sebarang x ∈ X dan F tertutup dengan x ∉ F. 2. Karena T₁, A = {x} tertutup dan saling asing dengan F. 3. Terapkan sifat normal pada A dan F untuk memperoleh U, V saling asing. 4. Jadi X ∈ T₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang indiskrit X = {a, b} normal secara hampa (tidak ada dua himpunan tertutup tak kosong saling asing) tetapi gagal T₁ sehingga bukan T₄. Latihan: buktikan bahwa ruang X = {a, b, c} dengan τ = {∅, {a}, {a, b}, {a, c}, X} tidak normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup Lema Urysohn maupun Teorema Tietze (dibahas di Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak rantai implikasi standar pada Bab 11. Sumber utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat A ∩ B = ∅ atau mengira A, B cukup saling asing tanpa tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi persekitaran penutup untuk normalitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7B adalah Karakterisasi persekitaran penutup untuk normalitas dalam kerangka ruang normal dan t₄. Rujukan utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa X normal jika dan hanya jika untuk setiap A tertutup dan U terbuka dengan A ⊆ U, ada V terbuka dengan A ⊆ V ⊆ cl(V) ⊆ U.</p>
  <h4>Poin bahasan</h4><p>Konversi B = X \ U tertutup saling asing dengan A; penggunaan V ⊆ X \ W tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>X normal ⇔ (∀A tertutup, ∀U ∈ τ, A ⊆ U ⇒ ∃V ∈ τ : A ⊆ V ⊆ cl(V) ⊆ U).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (⇒) Ambil B = X \ U tertutup, pisahkan A dan B oleh V, W terbuka saling asing; maka A ⊆ V ⊆ cl(V) ⊆ X \ W ⊆ U. 2. (⇐) Untuk A, B tertutup saling asing, ambil U = X \ B; peroleh V dengan A ⊆ V ⊆ cl(V) ⊆ U, lalu ambil W = X \ cl(V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ, untuk A = [0, 1] dan U = (-1, 2), pilih V = (-1/2, 3/2) sehingga [0, 1] ⊆ V ⊆ [-1/2, 3/2] ⊆ U. Latihan: ulangi langkah ini secara rekursif pada bilangan rasional diadik k/2ⁿ untuk melihat intuisi awal Lema Urysohn.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi penuh fungsi kontinu Urysohn f: X → [0, 1] menjadi inti Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan paralelisme langsung dengan karakterisasi regularitas di Bab 6B. Sumber utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan karakterisasi ini hanya untuk A titik tunggal (itu hanya menghasilkan regularitas, bukan normalitas).</p>
  </details>
  <details>
  <summary><h3>C. Teorema: setiap ruang metrik bersifat normal (T₄)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7C adalah Teorema: setiap ruang metrik bersifat normal (T₄) dalam kerangka ruang normal dan t₄. Rujukan utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara eksplisit bahwa sebarang ruang metrik (X, d) adalah T₄ menggunakan fungsi jarak ke himpunan d(x, A).</p>
  <h4>Poin bahasan</h4><p>Definisi d(x, A) = inf_{a∈A} d(x, a); sifat kontinu d(·, A); pemisahan U = {x : d(x, A) kurang dari d(x, B)} dan V = {x : d(x, B) kurang dari d(x, A)}.</p>
  <h4>Definisi &amp; notasi</h4><p>A, B tertutup saling asing di (X, d) ⇒ U = {x : d(x, A) &lt; d(x, B)} dan V = {x : d(x, B) &lt; d(x, A)} terbuka saling asing.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika A = ∅ atau B = ∅, bukti trivial. 2. Untuk A, B ≠ ∅, karena A, B tertutup, x ∈ A ⇒ d(x, A) = 0 dan d(x, B) &gt; 0, jadi A ⊆ U. 3. Secara simetris B ⊆ V. 4. U dan V jelas saling asing dan terbuka karena fungsi f(x) = d(x, A) - d(x, B) kontinu (atau dengan bola B(a, ε_a/2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: di ℝ, untuk A = {0} dan B = [2, ∞), d(x, A) = |x| dan d(x, B) = max(0, 2 - x); maka U = (-∞, 1) dan V = (1, ∞). Latihan: verifikasi bahwa pendekatan gabungan bola U = ⋃_{a∈A} B(a, d(a, B)/2) dan V = ⋃_{b∈B} B(b, d(b, A)/2) juga berhasil.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan bola memanfaatkan ketaksamaan segitiga langsung tanpa perlu memanggil kekontinuan fungsi d(·, A).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan hasil Bab 4B (metrik ⇒ T₂) menjadi T₄ (bahkan T₅/T₆). Sumber utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira d(x, A) &gt; 0 untuk x ∉ A berlaku bagi himpunan A yang tidak tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Ruang Lindelöf regular bersifat normal (T₄)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7D adalah Ruang Lindelöf regular bersifat normal (T₄) dalam kerangka ruang normal dan t₄. Rujukan utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan teorema Munkres §32.1 bahwa setiap ruang regular yang memiliki sifat Lindelöf (setiap selimut terbuka memiliki subselimut terhitung) adalah normal.</p>
  <h4>Poin bahasan</h4><p>Pembentukan selimut terhitung {U_n} bagi A dengan cl(U_n) ∩ B = ∅ dan {V_n} bagi B dengan cl(V_n) ∩ A = ∅; teknik pengurangan penutup berhingga U'_n = U_n \ ⋃_{k=1}^n cl(V_k).</p>
  <h4>Definisi &amp; notasi</h4><p>(X regular ∧ X Lindelöf) ⇒ X normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tutupi A oleh {U_n}_{n=1}^∞ terbuka dengan cl(U_n) ∩ B = ∅, dan tutupi B oleh {V_n}_{n=1}^∞ dengan cl(V_n) ∩ A = ∅. 2. Definisikan U'_n = U_n \ ⋃_{k=1}^n cl(V_k) dan V'_n = V_n \ ⋃_{k=1}^n cl(U_k). 3. Tetapkan U = ⋃ U'_n dan V = ⋃ V'_n; verifikasi A ⊆ U, B ⊆ V, dan U ∩ V = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis Sorgenfrey ℝ_ℓ bersifat T₃ dan Lindelöf (Munkres §30), sehingga secara langsung ℝ_ℓ adalah T₄ tanpa konstruksi fungsi jarak! Latihan: mengapa bukti ini gagal jika selimutnya tidak terhitung?</p>
  <h4>Batas Cakupan</h4><p>Bukti rinci bahwa ℝ_ℓ bersifat Lindelöf berada pada Buku 17 (keterbilangan).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama untuk membedakan ℝ_ℓ (T₄) dan ℝ_ℓ² (bukan T₄) di subbab 7E dan 10B. Sumber utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat pengurangan ⋃_{k=1}^n cl(V_k) sehingga U dan V tidak lagi saling asing.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan T₃ ⇒ T₄: bidang Sorgenfrey ℝ_ℓ² dan bidang Moore</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7E adalah Kegagalan T₃ ⇒ T₄: bidang Sorgenfrey ℝ_ℓ² dan bidang Moore dalam kerangka ruang normal dan t₄. Rujukan utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan struktural mengapa ruang T₃ (bahkan T₃½) tidak selalu normal melalui contoh bidang Sorgenfrey ℝ_ℓ².</p>
  <h4>Poin bahasan</h4><p>Subruang tertutup diskrit tak terhitung L = {(x, -x) : x ∈ ℝ} di ℝ_ℓ²; himpunan padat terhitung ℚ × ℚ; argumen kardinalitas Jones (2^{|ℚ×ℚ|} = c kurang dari 2^c = |P(L)|).</p>
  <h4>Definisi &amp; notasi</h4><p>ℝ_ℓ² ∈ T₃ (bahkan T₃½) ∧ ℝ_ℓ² ∉ T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan L tertutup dan berstatus diskrit di ℝ_ℓ² karena setiap titik (x, -x) diisolasi oleh [x, x+1) × [-x, -x+1). 2. Jika ℝ_ℓ² normal, setiap pemetaan A ↦ U_A ∩ (ℚ × ℚ) untuk A ⊆ L harus injektif (lema pemisahan A dan L \ A). 3. Namun |P(L)| = 2^c &gt; c = 2^{ℵ₀} = |P(ℚ × ℚ)|, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik kardinalitas: himpunan rasional terhitung memiliki kardinalitas ℵ₀ sehingga jumlah subhimpunannya 2^{ℵ₀} = c, jauh lebih kecil daripada jumlah subhimpunan garis antidiagonal 2^c. Latihan: sebutkan mengapa bidang Moore (Niemytzki) juga gagal normal dengan argumen kardinalitas serupa.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ulang dengan lema separasi detail dikerjakan pada latihan Bab 14D.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan juga bahwa hasil kali dua ruang T₄ (ℝ_ℓ × ℝ_ℓ) belum tentu T₄ (Bab 10B). Sumber utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira tidak mungkin ada ruang T₃ yang bukan T₄ hanya karena kedua kondisi terlihat mirip.</p>
  </details>
  <details>
  <summary><h3>F. Posisi normalitas sebagai pintu menuju Lema Urysohn</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7F adalah Posisi normalitas sebagai pintu menuju Lema Urysohn dalam kerangka ruang normal dan t₄. Rujukan utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan peran sentral ruang normal sebagai syarat tepat eksistensi fungsi kontinu pemisah menuju Buku 16.</p>
  <h4>Poin bahasan</h4><p>Hubungan T₄ dengan ekstensi fungsi kontinu; transisi dari pemisahan himpunan terbuka menuju fungsi f: X → [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>X normal ⇔ (∀A, B tertutup saling asing, ∃f ∈ C(X, [0, 1]) : f|_A = 0, f|_B = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari definisi normalitas, bentuk himpunan terbuka tersarang V_r untuk tiap r rasional diadik di [0, 1]. 2. Definisikan f(x) = inf{r : x ∈ V_r} (rinci di Buku 16).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruang normal (ℝ, τ_std), A = (-∞, 0] dan B = [1, ∞) dipisahkan oleh fungsi f(x) = clamp(x, 0, 1). Latihan: mengapa ruang T₂ non-normal seperti bidang Sorgenfrey tidak dapat selalu dipisahkan oleh fungsi kontinu untuk sebarang A, B tertutup saling asing?</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh Lema Urysohn dan Teorema Perluasan Tietze adalah fokus utama Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teori inti T₀–T₄ sebelum masuk ke katalog contoh non-Hausdorff (Bab 8). Sumber utama: Munkres (2000), §32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi kontinu pemisah hanya ada pada ruang metrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Contoh ruang tidak Hausdorff</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan katalog terstruktur contoh tandingan non-Hausdorff dan ruang pemisah hierarki untuk menguji intuisi serta menghindari kesalahan asumsi. Rujukan utama bab: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <details>
  <summary><h3>A. Garis dengan dua titik asal (line with two origins)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8A adalah Garis dengan dua titik asal (line with two origins) dalam kerangka contoh ruang tidak hausdorff. Rujukan utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkonstruksi garis dengan dua titik asal sebagai ruang kuosien dan membuktikan ruang ini lokal Euklides T₁ tetapi bukan Hausdorff.</p>
  <h4>Poin bahasan</h4><p>Ruang kuosien dari ℝ × {0, 1} dengan identifikasi (x, 0) ∼ (x, 1) untuk semua x ≠ 0; ketidakpisahan kedua titik asal 0_a dan 0_b.</p>
  <h4>Definisi &amp; notasi</h4><p>X = (ℝ × {0, 1})/∼ : lokal homeomorfik dengan ℝ, T₁, tetapi ¬T₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setiap titik memiliki persekitaran homeomorfik ke (-ε, ε) sehingga lokal Euklides dan titik tunggal tertutup (T₁). 2. Ambil sembarang U ∋ 0_a dan V ∋ 0_b; keduanya masing-masing memuat interval (-ε, ε) \ {0} yang sama, sehingga U ∩ V ≠ ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika U mengandung (-0,1, 0) ∪ {0_a} ∪ (0, 0,1) dan V mengandung (-0,05, 0) ∪ {0_b} ∪ (0, 0,05), maka 0,01 ∈ U ∩ V. Latihan: mengapa manifold topologis secara definisi wajib mensyaratkan sifat Hausdorff di samping lokal Euklides?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi manifold berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh pemisah bahwa lokal Hausdorff tidak menjamin Hausdorff global (Bab 12E). Sumber utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang yang setiap titiknya punya persekitaran terbuka seperti ℝ pasti global Hausdorff.</p>
  </details>
  <details>
  <summary><h3>B. Ruang Sierpiński: T₀ yang bukan T₁</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8B adalah Ruang Sierpiński: T₀ yang bukan T₁ dalam kerangka contoh ruang tidak hausdorff. Rujukan utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis sifat lengkap ruang Sierpiński S = {0, 1} dengan τ = {∅, {1}, {0, 1}} sebagai ruang T₀ paling kecil yang gagal T₁.</p>
  <h4>Poin bahasan</h4><p>Daftar seluruh himpunan buka, tutup, penutup, dan himpunan kompak pada S; kegagalan keterpisahan dua arah antara 0 dan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>S ∈ T₀, S ∉ T₁, S kompak, S terhubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa 1 ∈ {1} dan 0 ∉ {1} ⇒ T₀. 2. Periksa semua persekitaran terbuka dari 0 hanyalah S = {0, 1}, sehingga 1 selalu termuat di dalamnya ⇒ gagal T₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam ilmu komputer teoretis, S mengklasifikasikan predikat semidesidabel (terbuka = {1} untuk kondisi berhenti). Latihan: tentukan semua fungsi kontinu f: ℝ → S.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi teori domain hanya disinggung singkat sebagai ilustrasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi baris S pada matriks perbandingan Bab 11. Sumber utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang dua titik hanya ada topologi indiskrit dan diskrit saja.</p>
  </details>
  <details>
  <summary><h3>C. Topologi koterhitung (cocountable) pada ℝ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8C adalah Topologi koterhitung (cocountable) pada ℝ dalam kerangka contoh ruang tidak hausdorff. Rujukan utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa topologi koterhitung τ_cc pada himpunan tak terhitung bersifat T₁ tetapi gagal T₂, serta barisan konvergennya hanya yang akhirnya konstan.</p>
  <h4>Poin bahasan</h4><p>Definisi τ_cc = {∅} ∪ {U ⊆ ℝ : ℝ \ U terhitung}; irisan dua terbuka tak kosong selalu tak terhitung; bukti barisan konvergen akhirnya konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>(ℝ, τ_cc) ∈ T₁, ¬T₂, limit barisan unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setiap {x} berhimpunan terhitung sehingga tertutup (T₁). 2. Jika U, V ∈ τ_cc tak kosong, ℝ \ (U ∩ V) = (ℝ \ U) ∪ (ℝ \ V) terhitung, jadi U ∩ V ≠ ∅ (gagal T₂). 3. Jika x_n → L, himpunan A = {x_n : x_n ≠ L} terhitung, maka U = ℝ \ A terbuka memuat L, sehingga hanya berhingga banyak indeks dengan x_n ≠ L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan x_n = 1/n tidak konvergen ke 0 di (ℝ, τ_cc) karena U = ℝ \ {1/n : n ∈ ℕ} terbuka memuat 0 dan tidak memuat satu pun suku barisan. Latihan: periksa apakah (ℝ, τ_cc) bersifat first-countable di x = 0.</p>
  <h4>Batas Cakupan</h4><p>Teori keterbilangan dibahas mendalam pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh tandingan penting terhadap konvers Bab 5A (limit barisan unik ⇏ T₂). Sumber utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua himpunan buka tak kosong di τ_cc harus berisikan interval.</p>
  </details>
  <details>
  <summary><h3>D. Topologi titik tertentu dan titik terkecuali</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8D adalah Topologi titik tertentu dan titik terkecuali dalam kerangka contoh ruang tidak hausdorff. Rujukan utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis ruang titik tertentu τ_p dan ruang titik terkecuali τ_¬p sebagai contoh sederhana kegagalan T₁ dan sifat normalitas/regularitas.</p>
  <h4>Poin bahasan</h4><p>Definisi τ_p = {∅} ∪ {U : p ∈ U} dan τ_¬p = {X} ∪ {U : p ∉ U} pada X dengan |X| ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada |X| ≥ 2: (X, τ_p) dan (X, τ_¬p) keduanya T₀, bukan T₁, dan bukan T₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada τ_p, untuk x ≠ p, himpunan U = {p} terbuka memuat p tanpa memuat x (T₀). 2. Namun setiap persekitaran x juga memuat p, jadi gagal T₁. 3. Sebaliknya, pada τ_¬p, {x} terbuka memuat x tanpa p (T₀), namun satu-satunya persekitaran p adalah X (gagal T₁).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada X = {1, 2, 3} dengan p = 1, τ_p terdiri atas 5 himpunan terbuka dan tidak satu pun dua titik berbeda yang dapat dipisahkan oleh dua terbuka saling asing. Latihan: buktikan bahwa (X, τ_p) selalu normal secara hampa meski bukan T₁.</p>
  <h4>Batas Cakupan</h4><p>Digunakan semata-mata sebagai instrumen diagnostik.</p>
  <h4>Keterkaitan</h4><p>Menyediakan variasi contoh T₀ \ T₁ selain ruang Sierpiński. Sumber utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara syarat p ∈ U dan p ∉ U ketika menentukan penutup suatu himpunan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan contoh pemisah tingkat T₀ hingga T₄</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8E adalah Ringkasan contoh pemisah tingkat T₀ hingga T₄ dalam kerangka contoh ruang tidak hausdorff. Rujukan utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasangkan setiap panah satu arah dalam rantai T₄ ⇒ T₃ ⇒ T₂ ⇒ T₁ ⇒ T₀ dengan minimal satu contoh tandingan terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Peta contoh tandingan minimal: indiskrit (¬T₀), Sierpiński (T₀ \ T₁), kofinit (T₁ \ T₂), topologi K (T₂ \ T₃), bidang Sorgenfrey (T₃ \ T₄).</p>
  <h4>Definisi &amp; notasi</h4><p>Lima pemisah baku: |X|≥2 indiskrit | S | (ℕ, τ_cf) | ℝ_K | ℝ_ℓ².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setiap kali menghadapi klaim konvers T_k ⇒ T_{k+1}, panggil contoh tandingan pasangan dari daftar ini. 2. Verifikasi dua sifat: memenuhi T_k dan gagal T_{k+1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menyanggah klaim 'ruang T₂ pasti T₃', sajikan ℝ_K (Bab 6D). Untuk menyanggah 'ruang T₁ pasti T₂', sajikan (ℕ, τ_cf) (Bab 3B). Latihan: buat diagram alir verifikasi 1 menit untuk kelima contoh pemisah tersebut.</p>
  <h4>Batas Cakupan</h4><p>Contoh tambahan tingkat T₃½ (Tychonoff) dibahas di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan akhir Bab 8 sebelum analisis pewarisan Bab 9–10. Sumber utama: Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Munkres (2000), §17 &amp; §31, ISBN 0-13-181629-2.</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan nama ruang contoh tanpa mampu membuktikan bagian mana yang gagal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pewarisan aksioma pada subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji aksioma separasi mana saja yang diwariskan oleh subruang sebarang (herediter) dan mana yang hanya diwariskan oleh subruang tertutup. Rujukan utama bab: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Sifat herediter dari T₀, T₁, T₂, dan T₃</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9A adalah Sifat herediter dari T₀, T₁, T₂, dan T₃ dalam kerangka pewarisan aksioma pada subruang. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa setiap subruang Y ⊆ X dari ruang T₀, T₁, T₂, atau T₃ tetap memenuhi aksioma yang sama.</p>
  <h4>Poin bahasan</h4><p>Topologi subruang τ_Y = {U ∩ Y : U ∈ τ}; pemotongan himpunan terbuka saling asing tetap saling asing; keterutupan di Y sebagai F ∩ Y.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Y ⊆ X dan X ∈ T_k (k ∈ {0, 1, 2, 3}), maka Y ∈ T_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk T₀, T₁, T₂: pisahkan x ≠ y di X oleh U, V ∈ τ, lalu ambil U ∩ Y dan V ∩ Y di τ_Y. 2. Untuk T₃: jika F tertutup di Y, maka F = C ∩ Y dengan C tertutup di X. Untuk y ∈ Y \ F, diperoleh y ∉ C; pisahkan y dan C di X oleh U, V, lalu potong dengan Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap subruang dari garis Sorgenfrey ℝ_ℓ (seperti ℚ dengan topologi Sorgenfrey) otomatis bersifat T₃ dan T₂. Latihan: tunjukkan mengapa cara bukti T₃ gagal bila langsung dicoba pada ruang normal T₄.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sifat herediter ruang T₃½ (yang juga herediter; lihat Buku 16).</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk membuktikan sifat T₃ pada ruang lokal kompak Hausdorff (Bab 6E). Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira F tertutup di subruang Y berarti F sendiri pasti tertutup di ruang induk X.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan pewarisan normalitas pada subruang sembarang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9B adalah Kegagalan pewarisan normalitas pada subruang sembarang dalam kerangka pewarisan aksioma pada subruang. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa normalitas (T₄) tidak bersifat herediter menggunakan contoh papan Tychonoff yang dihapus satu titik sudut.</p>
  <h4>Poin bahasan</h4><p>Konstruksi ordinal [0, ω₁] × [0, ω] (kompak Hausdorff ⇒ T₄); penghapusan sudut p = (ω₁, ω) membentuk papan Tychonoff T yang gagal normal.</p>
  <h4>Definisi &amp; notasi</h4><p>X ∈ T₄ ∧ Y ⊆ X ⇏ Y ∈ T₄ (contoh: papan Tychonoff T ⊂ [0, ω₁] × [0, ω]).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. [0, ω₁] × [0, ω] adalah hasil kali dua ruang kompak Hausdorff sehingga kompak Hausdorff ⇒ T₄ (Bab 5E). 2. Pada subruang T = ([0, ω₁] × [0, ω]) \ {(ω₁, ω)}, sisi kanan A = {ω₁} × [0, ω) dan sisi atas B = [0, ω₁) × {ω} tertutup di T dan saling asing, tetapi tidak dapat dipisahkan oleh himpunan terbuka saling asing di T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan A dan B pada papan Tychonoff berperan mirip titik-titik yang ditarik oleh sudut (ω₁, ω) yang hilang. Latihan: jelaskan mengapa penghapusan titik sudut (ω₁, ω) membuat subruang T menjadi tidak tertutup di dalam [0, ω₁] × [0, ω].</p>
  <h4>Batas Cakupan</h4><p>Argumen ordinal tak terhitung ω₁ diberikan secara konseptual; rujukan penuh di Munkres §32 dan Steen &amp; Seebach No. 82.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh tandingan utama pada baris subruang tabel Bab 11. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap himpunan bagian dari ruang kompak Hausdorff pasti normal.</p>
  </details>
  <details>
  <summary><h3>C. Pewarisan normalitas pada subruang tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9C adalah Pewarisan normalitas pada subruang tertutup dalam kerangka pewarisan aksioma pada subruang. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa setiap subruang tertutup Y dari ruang normal (atau T₄) tetap normal (atau T₄).</p>
  <h4>Poin bahasan</h4><p>Fakta bahwa jika Y tertutup di X dan A tertutup di Y, maka A juga tertutup di X; pemotongan persekitaran terbuka U ∩ Y dan V ∩ Y.</p>
  <h4>Definisi &amp; notasi</h4><p>(X ∈ T₄ ∧ Y tertutup di X) ⇒ Y ∈ T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil A, B tertutup di Y dan saling asing. 2. Karena Y tertutup di X, maka A dan B juga tertutup di X dan saling asing. 3. Gunakan normalitas X untuk memperoleh U, V terbuka di X saling asing dengan A ⊆ U, B ⊆ V. 4. Ambil U ∩ Y dan V ∩ Y di τ_Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola tertutup S¹ di dalam ℝ² dan himpunan Cantor di dalam [0, 1] otomatis T₄ sebagai subruang tertutup dari ruang normal. Latihan: apakah subruang terbuka dari ruang normal pasti normal?</p>
  <h4>Batas Cakupan</h4><p>Subruang terbuka dari ruang normal juga belum tentu normal (papan Tychonoff T justru subruang terbuka dari [0, ω₁] × [0, ω]!).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembedaan kolom subruang vs subruang tertutup pada matriks Bab 11. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sifat tertutup tidak diperlukan untuk mewariskan normalitas.</p>
  </details>
  <details>
  <summary><h3>D. Ruang normal sempurna (T₅ / completely normal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9D adalah Ruang normal sempurna (T₅ / completely normal) dalam kerangka pewarisan aksioma pada subruang. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan ruang yang seluruh subruangnya normal (herediter normal) dan membuktikan sifat ini berlaku pada semua ruang metrik.</p>
  <h4>Poin bahasan</h4><p>Karakterisasi himpunan terpisah: A ∩ cl(B) = ∅ ∧ cl(A) ∩ B = ∅; bukti bahwa setiap ruang metrik memenuhi T₅.</p>
  <h4>Definisi &amp; notasi</h4><p>X herediter normal (T₅) ⇔ ∀A, B dengan A ∩ cl(B) = cl(A) ∩ B = ∅, ∃U, V ∈ τ : A ⊆ U, B ⊆ V, U ∩ V = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Di ruang metrik (X, d), ambil A, B terpisah sehingga d(a, B) &gt; 0 ∀a ∈ A dan d(b, A) &gt; 0 ∀b ∈ B. 2. Tetapkan U = ⋃_{a∈A} B(a, d(a, B)/2) dan V = ⋃_{b∈B} B(b, d(b, A)/2). 3. Uji U ∩ V = ∅ dengan ketaksamaan segitiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena setiap subruang dari ruang metrik adalah ruang metrik lagi, setiap subruang dari ℝⁿ otomatis normal, sehingga ℝⁿ adalah T₅. Latihan: periksa apakah papan Tychonoff T merupakan ruang T₅.</p>
  <h4>Batas Cakupan</h4><p>Sifat perfectly normal (T₆, setiap himpunan tertutup adalah G_δ) hanya disebutkan sebagai catatan penutup.</p>
  <h4>Keterkaitan</h4><p>Memperjelas posisi ruang metrik relatif terhadap ruang normal umum. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat himpunan terpisah sama dengan syarat sederhana A ∩ B = ∅.</p>
  </details>
  <details>
  <summary><h3>E. Uji pewarisan pada subruang padat dan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9E adalah Uji pewarisan pada subruang padat dan terbuka dalam kerangka pewarisan aksioma pada subruang. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan fakta bahwa papan Tychonoff adalah subruang terbuka sekaligus padat di ruang kompak Hausdorff untuk menyanggah klaim pewarisan pada subruang terbuka maupun padat.</p>
  <h4>Poin bahasan</h4><p>Pengecekan apakah titik sudut (ω₁, ω) tertutup dan titik limit dari T; rangkuman status pewarisan untuk semua kategori subruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Subruang terbuka dan subruang padat melestarikan T₀–T₃, TIDAK melestarikan T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Karena {(ω₁, ω)} tertutup di [0, ω₁] × [0, ω], komplemennya T terbuka. 2. Setiap persekitaran sudut (ω₁, ω) memuat titik dari T sehingga T padat. 3. Karena T gagal normal, klaim pewarisan terbuka dan padat untuk T₄ langsung gugur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap subruang terbuka dari ℝ_K tetap T₂ dan bisa saja T₃ (misalnya (0, 1) ⊆ ℝ_K bertepatan dengan topologi biasa yang bahkan T₄!), tetapi tidak sebaliknya. Latihan: berikan contoh subruang terbuka dari ℝ_K yang tetap gagal T₃.</p>
  <h4>Batas Cakupan</h4><p>Hanya menutup pembahasan pewarisan subruang; hasil kali dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kewaspadaan pembaca terhadap sifat yang gagal diwariskan. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena subruang tertutup gagal atau subruang terbuka terlihat 'besar', normalitas pasti terbawa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pewarisan pada hasil kali dan kuosien</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji perilaku aksioma separasi terhadap operasi hasil kali Kartesius, hasil bagi (kuosien), dan jumlah terlepas. Rujukan utama bab: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Pewarisan T₀, T₁, T₂, dan T₃ pada hasil kali sebarang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10A adalah Pewarisan T₀, T₁, T₂, dan T₃ pada hasil kali sebarang dalam kerangka pewarisan pada hasil kali dan kuosien. Rujukan utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa produk Kartesius ∏_{α∈J} X_α (dengan topologi produk) memenuhi T_k (k ∈ {0, 1, 2, 3}) jika dan hanya jika setiap faktor X_α tak kosong memenuhinya.</p>
  <h4>Poin bahasan</h4><p>Proyeksi kontinu π_α; basis himpunan terbuka silinder; penarikan persekitaran terbuka dari faktor koordinat pembeda.</p>
  <h4>Definisi &amp; notasi</h4><p>∏_{α∈J} X_α ∈ T_k ⇔ ∀α ∈ J, X_α ∈ T_k (untuk k ∈ {0, 1, 2, 3} dan X_α ≠ ∅).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (⇒) Setiap faktor X_α homeomorfik dengan irisan subruang produk; gunakan sifat herediter Bab 9A. 2. (⇐) Untuk x ≠ y, ada koordinat β dengan x_β ≠ y_β. Pisahkan di X_β oleh U_β, V_β, lalu tarik kembali lewat π_β⁻¹(U_β) dan π_β⁻¹(V_β) untuk T₀–T₂. Untuk T₃, gunakan karakterisasi basis silinder ∏ U_α (hanya berhingga banyak α bukan X_α).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil kali tak terhitung [0, 1]^ℝ otomatis T₃ (bahkan T₃½ dan T₄ karena kompak Hausdorff oleh Tychonoff). Latihan: buktikan secara rinci langkah T₃ pada hasil kali dua ruang X × Y dengan memakai karakterisasi 6B.</p>
  <h4>Batas Cakupan</h4><p>Teorema Tychonoff untuk kekompakan dibahas pada Buku 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kolom hasil kali pada matriks Bab 11. Sumber utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil kali tak terhitung membutuhkan irisan tak hingga himpunan terbuka pada topologi produk.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan pewarisan T₄ pada hasil kali: ℝ_ℓ × ℝ_ℓ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10B adalah Kegagalan pewarisan T₄ pada hasil kali: ℝ_ℓ × ℝ_ℓ dalam kerangka pewarisan pada hasil kali dan kuosien. Rujukan utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum bahwa hasil kali dua ruang normal (T₄) belum tentu normal dengan menjadikan bidang Sorgenfrey ℝ_ℓ² sebagai bukti utama.</p>
  <h4>Poin bahasan</h4><p>Fakta ℝ_ℓ ∈ T₄ (Lindelöf + regular, Bab 7D); kegagalan ℝ_ℓ² ∈ T₄ (argumen Jones, Bab 7E); kontras dengan ruang kompak Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4><p>ℝ_ℓ ∈ T₄ ∧ ℝ_ℓ ∈ T₄, tetapi ℝ_ℓ × ℝ_ℓ ∉ T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi faktor tunggal ℝ_ℓ adalah T₄ (Bab 7D). 2. Rujuk argumen himpunan tertutup diskrit L = {(x, -x)} dan kepadatan ℚ × ℚ (Bab 7E) untuk menyimpulkan ℝ_ℓ² bukan T₄.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan A = {(x, -x) : x ∈ ℚ} dan B = {(x, -x) : x ∉ ℚ} adalah dua himpunan tertutup saling asing pada ℝ_ℓ² yang tak dapat dipisahkan (bukti argumen kategori Baire di Munkres §31). Latihan: jelaskan mengapa produk dua ruang metrik (misalnya ℝ × ℝ) tetap T₄.</p>
  <h4>Batas Cakupan</h4><p>Rincian lengkap pembuktian kategori Baire diletakkan pada Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menghindari pengulangan panjang dengan merujuk Bab 7D–7E dan menyoroti kegagalan sifat produk. Sumber utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa semua aksioma T₀–T₄ berkelakuan sama pada operasi produk.</p>
  </details>
  <details>
  <summary><h3>C. Aksioma separasi pada ruang kuosien</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10C adalah Aksioma separasi pada ruang kuosien dalam kerangka pewarisan pada hasil kali dan kuosien. Rujukan utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa ruang kuosien tidak selalu mewarisi T₂ (bahkan T₁) serta mengenali syarat peta tertutup untuk mempertahankan sifat T₄.</p>
  <h4>Poin bahasan</h4><p>Contoh garis dengan dua titik asal (kuosien dari ruang T₄ ℝ × {0, 1} yang gagal T₂); identifikasi himpunan tak tertutup yang merusak T₁; teorema pengawetan normalitas oleh peta kuosien tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>q: X → Y kuosien tertutup ∧ X normal ⇒ Y normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan A, B ⊆ Y tertutup saling asing. 2. Karena q kontinu, q⁻¹(A) dan q⁻¹(B) tertutup saling asing di X. 3. Pisahkan di X oleh U, V terbuka saling asing. 4. Karena q tertutup, U' = Y \ q(X \ U) dan V' = Y \ q(X \ V) terbuka di Y, memuat A dan B, serta saling asing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kuosien ℝ / ℚ (menciutkan ℚ menjadi satu titik) gagal bahkan T₁ karena titik tunggal {q(ℚ)} tidak tertutup di ℝ/ℚ (sebab q⁻¹({q(ℚ)}) = ℚ tidak tertutup di ℝ). Latihan: buktikan bahwa jika q: X → Y kuosien dengan X kompak Hausdorff, maka Y Hausdorff ⇔ relasi ekuivalensi tertutup di X × X.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi peta kuosien pada kompleks CW berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara struktural asal-usul ruang non-Hausdorff Bab 8A. Sumber utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengambil kuosien dari ruang bagus seperti ℝⁿ selalu menghasilkan ruang Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Peran Tychonoff dan hasil kali ruang kompak Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10D adalah Peran Tychonoff dan hasil kali ruang kompak Hausdorff dalam kerangka pewarisan pada hasil kali dan kuosien. Rujukan utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa hasil kali sebarang ruang kompak Hausdorff kembali normal (T₄) meskipun produk umum tidak melestarikan T₄.</p>
  <h4>Poin bahasan</h4><p>Kombinasi Teorema Tychonoff (Buku 13) + pewarisan T₂ (10A) + teorema kompak Hausdorff ⇒ T₄ (Bab 5E).</p>
  <h4>Definisi &amp; notasi</h4><p>(∀α, X_α kompak ∧ T₂) ⇒ ∏ X_α kompak ∧ T₂ ⇒ ∏ X_α ∈ T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Karena setiap X_α kompak, ∏ X_α kompak (Teorema Tychonoff). 2. Karena setiap X_α Hausdorff, ∏ X_α Hausdorff (10A). 3. Terapkan Bab 5E untuk menyimpulkan ∏ X_α normal (T₄).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kubus Hilbert [0, 1]^ℕ dan ruang fungsi {0, 1}^ℝ otomatis T₄. Latihan: bandingkan hasil ini dengan produk ℝ_ℓ × ℝ_ℓ; syarat mana yang tidak terpenuhi oleh ℝ_ℓ?</p>
  <h4>Batas Cakupan</h4><p>Bukti Teorema Tychonoff dengan Aksioma Pilihan berada di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi kuat antara kekompakan dan aksioma separasi. Sumber utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira kubus Hilbert [0, 1]^ℕ gagal normal karena berdimensi tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Pewarisan pada jumlah terlepas (disjoint union)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10E adalah Pewarisan pada jumlah terlepas (disjoint union) dalam kerangka pewarisan pada hasil kali dan kuosien. Rujukan utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa seluruh aksioma T₀–T₄ dilestarikan oleh jumlah terlepas X = ∐_{α∈J} X_α.</p>
  <h4>Poin bahasan</h4><p>Definisi himpunan terbuka pada jumlah terlepas (U terbuka iff U ∩ X_α terbuka untuk tiap α); pemisahan komponen terpisah secara langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>∐_{α∈J} X_α ∈ T_k ⇔ ∀α ∈ J, X_α ∈ T_k (untuk semua k ∈ {0, 1, 2, 3, 4}).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk pasangan objek di komponen berbeda X_α dan X_β, masing-masing X_α dan X_β sendiri sudah terbuka dan saling asing. 2. Untuk pasangan di komponen yang sama X_α, pisahkan di dalam X_α lalu pandang kembali sebagai terbuka di ∐ X_α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jumlah terlepas dari tak terhitung banyaknya salinan ℝ tetap T₄ (bahkan metrisabel dengan metrik jarak 1 antar komponen). Latihan: apakah jumlah terlepas dari tak terhitung banyaknya salinan ℝ tetap Lindelöf?</p>
  <h4>Batas Cakupan</h4><p>Operasi baji (wedge sum) tidak dibahas karena merupakan kuosien dari jumlah terlepas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar operasi konstruksi ruang topologi dari Buku 09–10. Sumber utama: Munkres (2000), §31–§32 &amp; §37, ISBN 0-13-181629-2; Willard (2004), §13–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa pasangan objek yang berada di dua komponen berbeda saat membuktikan T₄.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel hierarki separasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonsolidasikan seluruh implikasi, sifat pewarisan, contoh pemisah, dan perbedaan konvensi ke dalam satu peta referensi terpadu. Rujukan utama bab: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <details>
  <summary><h3>A. Rantai implikasi T₄ ⇒ T₃ ⇒ T₂ ⇒ T₁ ⇒ T₀</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11A adalah Rantai implikasi T₄ ⇒ T₃ ⇒ T₂ ⇒ T₁ ⇒ T₀ dalam kerangka tabel hierarki separasi. Rujukan utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkai dan membuktikan ulang secara ringkas keempat panah implikasi dalam konvensi Munkres.</p>
  <h4>Poin bahasan</h4><p>T₄ ⇒ T₃ (titik tertutup di T₁), T₃ ⇒ T₂ (titik tertutup di T₁), T₂ ⇒ T₁ (ambil satu arah), T₁ ⇒ T₀ (ambil salah satu arah).</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik ⇒ T₆ ⇒ T₅ ⇒ T₄ ⇒ T₃½ ⇒ T₃ ⇒ T₂ ⇒ T₁ ⇒ T₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari asumsi T_k. 2. Jika k ∈ {3, 4}, gunakan fakta T₁ bahwa {x} tertutup untuk menurunkan ke T_{k-1}. 3. Jika k ∈ {1, 2}, longgarkan syarat keterpisahan untuk memperoleh T_{k-1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena (ℝⁿ, d₂) adalah ruang metrik, ia sekaligus memenuhi seluruh rantai dari T₆ sampai T₀. Latihan: tuliskan satu kalimat alasan tepat di atas tiap panah T₄ → T₃ → T₂ → T₁ → T₀.</p>
  <h4>Batas Cakupan</h4><p>Implikasi yang melibatkan keterbilangan dan metrisasi disimpan untuk Buku 17–18.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan visual sebelum membandingkan tabel pewarisan. Sumber utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan panah berlaku dua arah tanpa syarat tambahan (seperti kompak atau metrik).</p>
  </details>
  <details>
  <summary><h3>B. Posisi ruang Tychonoff (T₃½) dalam hierarki</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11B adalah Posisi ruang Tychonoff (T₃½) dalam hierarki dalam kerangka tabel hierarki separasi. Rujukan utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menempatkan ruang completely regular (T₃½) secara tepat di antara T₃ dan T₄ tanpa mencampuradukkannya dengan Lema Urysohn.</p>
  <h4>Poin bahasan</h4><p>Definisi T₃½ (titik dan tertutup dipisahkan oleh fungsi kontinu f: X → [0, 1]); posisi T₄ ⇒ T₃½ ⇒ T₃; keterkaitan dengan subruang ruang kompak Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4><p>T₄ ⇒ T₃½ ⇒ T₃ (masing-masing panah ketat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. T₄ ⇒ T₃½ menyusul langsung dari Lema Urysohn (Buku 16). 2. T₃½ ⇒ T₃ diperoleh dengan mengambil U = f⁻¹([0, 1/2)) dan V = f⁻¹((1/2, 1]).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bidang Sorgenfrey ℝ_ℓ² dan papan Tychonoff T keduanya adalah T₃½ tetapi gagal T₄; contoh T₃ yang bukan T₃½ jauh lebih rumit (konstruksi Mysior / Steen &amp; Seebach). Latihan: verifikasi bahwa ruang T₃½ bersifat herediter.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh T₃½, Lema Urysohn, dan kompaktifikasi Stone–Čech berada di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Mencegah celah pengetahuan antara Buku 15 dan Buku 16. Sumber utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang T₃ otomatis dapat dipisahkan oleh fungsi kontinu (T₃½).</p>
  </details>
  <details>
  <summary><h3>C. Matriks pewarisan lintas operasi topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11C adalah Matriks pewarisan lintas operasi topologi dalam kerangka tabel hierarki separasi. Rujukan utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan merekonstruksi matriks Ya/Tidak pewarisan T₀–T₄ pada subruang, subruang tertutup, hasil kali, dan kuosien.</p>
  <h4>Poin bahasan</h4><p>Ringkasan Bab 9–10 dalam satu tabel tegas: T₀–T₃ (Ya, Ya, Ya, Tidak), T₄ (Tidak, Ya, Tidak, Tidak; Ya untuk kuosien tertutup), jumlah terlepas (Ya semua).</p>
  <h4>Definisi &amp; notasi</h4><p>Subruang: T₀–T₃ Ya, T₄ Tidak | Tertutup: T₀–T₄ Ya | Produk: T₀–T₃ Ya, T₄ Tidak | Disjoint union: T₀–T₄ Ya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi operasi yang dipakai membangun ruang baru. 2. Cocokkan dengan baris aksioma separasi yang ingin dibuktikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika melihat ruang X × Y dengan X, Y ∈ T₃, langsung simpulkan T₃ (Ya). Ketika melihat X × Y dengan X, Y ∈ T₄, jangan simpulkan T₄ (Tidak — lihat ℝ_ℓ²). Latihan: tambahkan kolom 'penguatan topologi' ke matriks ini berdasarkan Bab 4C dan 6D.</p>
  <h4>Batas Cakupan</h4><p>Kuosien oleh peta terbuka tidak selalu melestarikan T₂; verifikasi kasus per kasus.</p>
  <h4>Keterkaitan</h4><p>Menjadi lembar contekan (*cheat sheet*) utama buku ini. Sumber utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom kuosien dengan 'Ya' untuk ruang T₂ karena lupa contoh garis dengan dua titik asal.</p>
  </details>
  <details>
  <summary><h3>D. Peta contoh tandingan penentu setiap panah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11D adalah Peta contoh tandingan penentu setiap panah dalam kerangka tabel hierarki separasi. Rujukan utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan setiap kegagalan implikasi dan kegagalan pewarisan ke tepat satu contoh tandingan standar.</p>
  <h4>Poin bahasan</h4><p>¬T₀: indiskrit |X|≥2; T₀\T₁: Sierpiński; T₁\T₂: kofinit tak hingga; T₂\T₃: ℝ_K; T₃\T₄: ℝ_ℓ²; T₄ subruang gagal: papan Tychonoff; T₄ produk gagal: ℝ_ℓ²; T₂ kuosien gagal: garis dua asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim negatif ('tidak berlaku') wajib disertai minimal satu pasangan (ruang, bukti gagal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih klaim negatif. 2. Sebutkan ruang pemisah. 3. Tulis 2–3 baris verifikasi dua sisi (memenuhi premis, melanggar kesimpulan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk klaim 'T₁ dan limit barisan unik belum tentu T₂', pakai (ℝ, τ_cc) (Bab 8C). Latihan: susun kuis pencocokan 6 pernyataan negatif dengan 6 contoh tandingan yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan contoh kompleks yang membutuhkan aksioma himpunan khusus di luar ZFC.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan temuan Bab 2, 3, 6, 7, 8, 9, dan 10. Sumber utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ruang indiskrit sebagai contoh untuk menyanggah T₂ ⇒ T₃ (salah karena indiskrit tidak T₂!).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan konvensi Munkres, Willard, Steen–Seebach, dan Engelking</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11E adalah Perbandingan konvensi Munkres, Willard, Steen–Seebach, dan Engelking dalam kerangka tabel hierarki separasi. Rujukan utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan notasi separasi dari empat buku teks utama topologi umum tanpa salah tafsir.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pemakaian T₃, T₄, dan T₅ pada Munkres/Engelking vs Steen–Seebach; istilah 'Urysohn space' / 'completely Hausdorff' vs 'completely regular'.</p>
  <h4>Definisi &amp; notasi</h4><p>Munkres/Willard/Engelking: T₃ = regular+T₁; Steen–Seebach: T₃ = regular tanpa T₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat berpindah referensi, baca bagian definisi aksioma separasi penulis tersebut. 2. Catat apakah T₁ disertakan di T₃, T₄, T₅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Steen &amp; Seebach, ruang indiskrit {a, b} disebut T₃ dan T₄, sedangkan di Munkres, Willard, dan Engelking disebut regular dan normal tetapi BUKAN T₃ maupun T₄. Latihan: periksa definisi 'normal' pada Willard §15 dan bandingkan dengan Munkres §32.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup notasi kategori atau topologi tanpa titik (*pointless topology*).</p>
  <h4>Keterkaitan</h4><p>Memenuhi standar keterlacakan lintas sumber primer. Sumber utama: Munkres (2000), §31–§33, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengutip hasil dari makalah lama tanpa mengecek apakah penulis memasukkan syarat T₁.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum separasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan lima miskonsepsi paling sering terjadi saat membuktikan atau memakai aksioma separasi beserta contoh tandingannya. Rujukan utama bab: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <details>
  <summary><h3>A. Mengacaukan regular dengan T₃ dan normal dengan T₄</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12A adalah Mengacaukan regular dengan T₃ dan normal dengan T₄ dalam kerangka kesalahan umum separasi. Rujukan utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi dan memperbaiki bukti yang mengklaim T₃ ⇒ T₂ atau T₄ ⇒ T₃ tanpa memanggil syarat T₁.</p>
  <h4>Poin bahasan</h4><p>Sumber galat: menganggap titik tunggal {x} otomatis tertutup pada semua ruang topologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Regular saja ⇏ T₀ (contoh: ruang indiskrit {a, b}).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah pembuktian memakai fakta '{y} tertutup'. 2. Pastikan hipotesis menyebut T₁ atau definisi T₃/T₄ mengikuti konvensi Munkres.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada {a, b} bertopologi indiskrit, syarat pemisahan titik dari himpunan tertutup selalu terpenuhi secara hampa, tetapi tidak bisa memisahkan a dan b. Latihan: temukan kalimat yang hilang dalam bukti keliru: 'Misal X normal; ambil x ≠ y, pisahkan {x} dan {y} sehingga X adalah T₂'.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan definisi formal di awal pembuktian.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali konvensi Bab 1B dan 11E. Sumber utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan penulis buku referensi padahal perbedaan muncul dari konvensi definisi.</p>
  </details>
  <details>
  <summary><h3>B. Mengira dua himpunan tertutup saling asing pasti memiliki jarak positif di ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12B adalah Mengira dua himpunan tertutup saling asing pasti memiliki jarak positif di ruang metrik dalam kerangka kesalahan umum separasi. Rujukan utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyanggah anggapan salah d(A, B) &gt; 0 untuk dua himpunan tertutup saling asing tak kompak dan memperbaiki buktinya.</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan di ℝ²: A = {(x, 0) : x ∈ ℝ} dan B = {(x, 1/x) : x lebih dari 0}; keduanya tertutup dan saling asing tetapi d(A, B) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>A, B tertutup saling asing ⇒ d(A, B) = 0 mungkin terjadi; wajib kompak salah satu agar d(A, B) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji jarak infimum d(A, B). 2. Bila ingin memisahkan dengan jari-jari tetap ε, pastikan minimal salah satu himpunan kompak. 3. Bila keduanya tak kompak, pakai jari-jari lokal δ(x) = d(x, B)/2 (Bab 7C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: untuk A = {y = 0} dan B = {y = 1/x, x &gt; 0}, pasangan (n, 0) ∈ A dan (n, 1/n) ∈ B berjarak 1/n → 0, sehingga d(A, B) = 0. Namun bola terbuka lokal U = {p : d(p, A) &lt; d(p, B)} dan V = {p : d(p, B) &lt; d(p, A)} tetap memisahkan A dan B. Latihan: buktikan bahwa jika A kompak dan B tertutup saling asing di ruang metrik, maka d(A, B) &gt; 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membatasi ruang metrik tertentu; berlaku untuk semua (X, d).</p>
  <h4>Keterkaitan</h4><p>Memperjelas alasan pemakaian jari-jari bergantung titik pada Bab 7C dan 15D. Sumber utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Memilih U = ⋃ B(a, d(A, B)/2) yang menjadi himpunan kosong ketika d(A, B) = 0!</p>
  </details>
  <details>
  <summary><h3>C. Mengira subruang dari ruang normal selalu normal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12C adalah Mengira subruang dari ruang normal selalu normal dalam kerangka kesalahan umum separasi. Rujukan utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi langkah pembuktian keliru yang menerapkan sifat normal ruang induk X kepada subruang tak tertutup Y ⊆ X.</p>
  <h4>Poin bahasan</h4><p>Pemisahan di X hanya dapat diterapkan jika A, B tertutup di X; pada subruang tak tertutup Y, A dan B mungkin tidak tertutup di X.</p>
  <h4>Definisi &amp; notasi</h4><p>Salah: X ∈ T₄ ∧ Y ⊆ X ⇒ Y ∈ T₄. Benar: tambahkan syarat Y tertutup di X (atau X ∈ T₅).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sebelum memanggil normalitas X pada A, B ⊆ Y, periksa apakah A dan B benar-benar tertutup di X. 2. Bila Y tidak tertutup, cari cara lain (misalnya buktikan Y metrisabel atau Lindelöf regular).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: papan Tychonoff T adalah subruang terbuka dari ruang kompak Hausdorff [0, ω₁] × [0, ω], tetapi A = {ω₁} × [0, ω) tidak tertutup di ruang induk karena penutupnya memuat sudut (ω₁, ω). Latihan: berikan contoh subruang tak tertutup dari ℝ yang tetap normal dan jelaskan mengapa (pakai T₅!).</p>
  <h4>Batas Cakupan</h4><p>Sifat papan Tychonoff telah diperkenalkan di Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan pemakaian teorema pewarisan Bab 9. Sumber utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap himpunan tertutup di Y otomatis tertutup di X.</p>
  </details>
  <details>
  <summary><h3>D. Mengira limit barisan unik otomatis menjamin ruang Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12D adalah Mengira limit barisan unik otomatis menjamin ruang Hausdorff dalam kerangka kesalahan umum separasi. Rujukan utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa barisan (indeks ℕ) tidak cukup mendeteksi sifat Hausdorff pada ruang yang tidak first-countable.</p>
  <h4>Poin bahasan</h4><p>Contoh (ℝ, τ_cc) dari Bab 8C; keterbatasan barisan vs kekuatan jala (net) / filter.</p>
  <h4>Definisi &amp; notasi</h4><p>Limit barisan unik ∧ X first-countable ⇒ X adalah T₂; tanpa first-countable gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika ingin menyimpulkan T₂ dari ketunggalan limit barisan, wajib periksa sifat first-countable terlebih dahulu. 2. Bila tidak first-countable, gunakan jala atau langsung periksa definisi T₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (ℝ, τ_cc), setiap barisan konvergen akhirnya konstan sehingga limit unik, tetapi (ℝ, τ_cc) bukan T₂ karena gagal first-countable (tidak ada basis lokal terhitung di titik mana pun). Latihan: buktikan bahwa jika X first-countable dan limit setiap barisan konvergen unik, maka X pasti T₂.</p>
  <h4>Batas Cakupan</h4><p>Bukti dengan jala secara penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat keterbilangan (Buku 17) dengan aksioma Hausdorff. Sumber utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengeneralisasi teorema ruang metrik ('limit barisan unik ⇔ T₂') ke semua ruang topologi.</p>
  </details>
  <details>
  <summary><h3>E. Mengira ruang lokal Hausdorff pasti Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12E adalah Mengira ruang lokal Hausdorff pasti Hausdorff dalam kerangka kesalahan umum separasi. Rujukan utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membantah klaim salah bahwa setiap titik memiliki persekitaran terbuka Hausdorff menjamin seluruh ruang bersifat Hausdorff.</p>
  <h4>Poin bahasan</h4><p>Contoh garis dengan dua titik asal (Bab 8A); sifat lokal hanya berlaku di dalam satu persekitaran U, bukan untuk dua titik di persekitaran berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Lokal T₂ ⇏ T₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil dua titik istimewa yang masing-masing punya persekitaran terbuka homeomorfik ℝ. 2. Periksa apakah keduanya dapat dipisahkan secara global di dalam X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada garis dengan dua titik asal, U_a = (ℝ \ {0}) ∪ {0_a} dan U_b = (ℝ \ {0}) ∪ {0_b} keduanya homeomorfik dengan ℝ (T₂), tetapi pasangan (0_a, 0_b) tidak terpisahkan di X. Latihan: sebutkan syarat tambahan global (seperti definisi manifold) yang dipakai dalam geometri diferensial.</p>
  <h4>Batas Cakupan</h4><p>Topologi étalé dan sheaf non-Hausdorff hanya dicatat sebagai konteks lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koreksi intuisi lokal–global dalam topologi. Sumber utama: Munkres (2000), §17 &amp; §31–§32, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sifat pemisahan bersifat lokal seperti konektivitas lokal atau kompak lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan terpandu Hausdorff</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi lima latihan pembuktian terstruktur yang mengasah penggunaan definisi Hausdorff, diagonal tertutup, dan keunikan fungsi kontinu. Rujukan utama bab: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Pembuktian diagonal tertutup ⇔ Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13A adalah Pembuktian diagonal tertutup ⇔ Hausdorff dalam kerangka latihan terpandu hausdorff. Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis bukti dua arah yang lengkap dan tanpa celah bahwa Δ_X tertutup di X × X jika dan hanya jika X Hausdorff.</p>
  <h4>Poin bahasan</h4><p>Latihan pembalikan definisi komplemen (X × X) \ Δ_X; penerapan basis persegi panjang terbuka U × V.</p>
  <h4>Definisi &amp; notasi</h4><p>Target: buktikan (X ∈ T₂) ⇔ (Δ_X tertutup di X × X).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. (⇒) Tunjukkan (X × X) \ Δ_X terbuka dengan menempatkan setiap (x, y) di dalam U × V yang saling asing dari Δ_X. 2. (⇐) Ambil x ≠ y, temukan basis U × V ⊆ (X × X) \ Δ_X memuat (x, y), lalu buktikan U ∩ V = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kunci jawaban ringkas: jika z ∈ U ∩ V, maka (z, z) ∈ (U × V) ∩ Δ_X, kontradiksi dengan U × V ⊆ (X × X) \ Δ_X. Latihan tambahan: buktikan bahwa jika X adalah T₂ dan Y sebarang, maka untuk f, g: Y → X kontinu, himpunan E = {y ∈ Y : f(y) = g(y)} tertutup di Y.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterapian logika dua arah dan pemilihan basis produk.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung materi Bab 4D. Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan U × V terbuka saja tanpa menyertakan fakta U ∩ V = ∅.</p>
  </details>
  <details>
  <summary><h3>B. Induksi pemisahan n titik berlainan sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13B adalah Induksi pemisahan n titik berlainan sekaligus dalam kerangka latihan terpandu hausdorff. Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengerjakan latihan pembuktian pemisahan n titik dengan struktur induksi yang ketat termasuk penanganan indeks irisan.</p>
  <h4>Poin bahasan</h4><p>Kasus dasar n = 2; pemanggilan hipotesis induksi pada n - 1 titik; pemisahan masing-masing x_i dengan x_n; irisan hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Target: ∀n ≥ 2 dan x₁, …, x_n berlainan di T₂, bangun U₁, …, U_n saling asing berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan langkah n = 1 (trivial: U₁ = X) dan n = 2 (definisi T₂). 2. Pada langkah induksi, periksa tiga hal: x_i ∈ U_i, U_i terbuka, dan U_i ∩ U_j = ∅ untuk semua i ≠ j (baik i, j &lt; n maupun salah satunya n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji n = 3 pada X = {1, 2, 3, 4} di ℝ: pilih W₁ = (0, 3/2), W₂ = (3/2, 5/2), lalu pisahkan 1 dan 3 dengan (1/2, 3/2) dan (5/2, 7/2), serta 2 dan 3 dengan (3/2, 5/2) dan (5/2, 7/2). Hasil akhir: U₁ = (1/2, 3/2), U₂ = (3/2, 5/2), U₃ = (5/2, 7/2). Latihan: uji langkah irisan bila himpunan titiknya {0, 1/2, 1/3, 1/4, …} dan jelaskan di titik mana induksi berhenti.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke induksi tak hingga (karena irisan tak hingga belum tentu terbuka).</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian bukti dari Bab 4E. Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menulis U_i = A_i tanpa memotongnya dengan W_i sehingga U₁ dan U₂ bisa kembali beririsan.</p>
  </details>
  <details>
  <summary><h3>C. Ketunggalan perluasan kontinu pada subruang padat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13C adalah Ketunggalan perluasan kontinu pada subruang padat dalam kerangka latihan terpandu hausdorff. Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa jika D padat di X, Y Hausdorff, dan f, g: X → Y kontinu dengan f|_D = g|_D, maka f = g di seluruh X.</p>
  <h4>Poin bahasan</h4><p>Himpunan penyama E = {x ∈ X : f(x) = g(x)} tertutup di X (dari 13A); keterkurungan D ⊆ E ⊆ X ⇒ cl(D) ⊆ cl(E) = E ⇒ E = X.</p>
  <h4>Definisi &amp; notasi</h4><p>(D padat di X ∧ Y ∈ T₂ ∧ f|_D = g|_D) ⇒ f = g.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan E tertutup di X memakai sifat Y adalah T₂ (jika f(x) ≠ g(x), pisahkan f(x) dan g(x) oleh U, V, maka x ∈ f⁻¹(U) ∩ g⁻¹(V) ⊆ X \ E). 2. Karena D ⊆ E dan E tertutup, X = cl(D) ⊆ cl(E) = E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua fungsi kontinu f, g: ℝ → ℝ yang bernilai sama untuk seluruh x ∈ ℚ pasti identik di seluruh ℝ (termasuk di semua bilangan irasional). Latihan: berikan contoh tandingan apabila Y hanya T₁ (misalnya (ℝ, τ_cf)) sehingga f|_ℚ = g|_ℚ tidak memaksa f = g.</p>
  <h4>Batas Cakupan</h4><p>Prinsip ini tidak menyatakan bahwa setiap fungsi kontinu pada D pasti dapat diperluas ke X.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi analisis paling sering dipakai dari aksioma Hausdorff. Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa hipotesis bahwa kodomain Y wajib Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Ketertutupan grafik fungsi kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13D adalah Ketertutupan grafik fungsi kontinu dalam kerangka latihan terpandu hausdorff. Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa grafik Γ_f = {(x, f(x)) : x ∈ X} dari fungsi kontinu f: X → Y selalu tertutup di X × Y apabila Y bersifat Hausdorff.</p>
  <h4>Poin bahasan</h4><p>Pemetaan kontinu H: X × Y → Y × Y dengan H(x, y) = (f(x), y); penulisan Γ_f = H⁻¹(Δ_Y).</p>
  <h4>Definisi &amp; notasi</h4><p>f: X → Y kontinu ∧ Y ∈ T₂ ⇒ Γ_f tertutup di X × Y.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan H(x, y) = (f(x), y). 2. Karena kedua komponen kontinu, H kontinu. 3. Periksa (x, y) ∈ Γ_f ⇔ f(x) = y ⇔ H(x, y) ∈ Δ_Y. 4. Karena Y adalah T₂, Δ_Y tertutup (Bab 4D), jadi Γ_f = H⁻¹(Δ_Y) tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik fungsi f(x) = sin(x) di ℝ × ℝ tertutup karena ℝ adalah T₂. Latihan: periksa apakah grafik fungsi f: ℝ → (ℝ, τ_cf) dengan f(x) = x tertutup di ℝ × (ℝ, τ_cf).</p>
  <h4>Batas Cakupan</h4><p>Konvers (grafik tertutup ⇒ f kontinu) tidak berlaku umum tanpa syarat Y kompak (Closed Graph Theorem di ruang topologi).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali hasil Bab 4D dengan elegan tanpa bukti persekitaran ulang. Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira domain X yang harus Hausdorff padahal syaratnya ada pada kodomain Y.</p>
  </details>
  <details>
  <summary><h3>E. Uji cepat ruang kuosien non-Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13E adalah Uji cepat ruang kuosien non-Hausdorff dalam kerangka latihan terpandu hausdorff. Rujukan utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengerjakan latihan diagnosis mengapa sebuah ruang kuosien gagal T₂ dengan mencari dua kelas ekuivalensi yang selalu berbagi titik silang.</p>
  <h4>Poin bahasan</h4><p>Penerapan definisi terbuka di ruang kuosien (π⁻¹(U) terbuka di X); pengujian pada lingkaran S¹ / ∼ atau garis dua asal.</p>
  <h4>Definisi &amp; notasi</h4><p>U terbuka di X/∼ ⇔ π⁻¹(U) terbuka di X.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dua titik berbeda [a] ≠ [b] di X/∼ yang dicurigai gagal dipisahkan. 2. Ambil sembarang terbuka U ∋ [a], V ∋ [b]. 3. Tarik kembali ke X menjadi π⁻¹(U) dan π⁻¹(V) lalu temukan titik z ∈ π⁻¹(U) ∩ π⁻¹(V) sehingga π(z) ∈ U ∩ V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ / ∼ dengan x ∼ y iff x - y ∈ ℚ, ambil [0] ≠ [√2]; setiap terbuka U ∋ [0] memiliki π⁻¹(U) memuat interval (-ε, ε) sehingga memuat bilangan yang selisihnya dengan √2 berada di ℚ (karena ℚ + √2 padat di ℝ!). Akibatnya [√2] ∈ U. Latihan: periksa apakah ℝ / ∼ dengan x ∼ y iff x - y ∈ ℤ bersifat Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Tidak membatasi ruang kuosien dari ruang metrik saja.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman perbedaan hasil kuosien Hausdorff (S¹ = ℝ/ℤ) vs non-Hausdorff (ℝ/ℚ). Sumber utama: Munkres (2000), §17, ISBN 0-13-181629-2; Willard (2004), §13, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat T₂ hanya bergantung pada apakah masing-masing kelas ekuivalensi tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan terpandu regular dan normal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima latihan pembuktian tingkat menengah untuk menguji regularitas, normalitas, dan contoh tandingan T₃ \ T₄. Rujukan utama bab: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Verifikasi kegagalan regularitas ℝ_K di titik x = 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14A adalah Verifikasi kegagalan regularitas ℝ_K di titik x = 0 dalam kerangka latihan terpandu regular dan normal. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun ulang secara mandiri setiap langkah bukti bahwa ℝ_K tidak regular dengan angka konkret n dan ε.</p>
  <h4>Poin bahasan</h4><p>Pengecekan bahwa ℝ \ K terbuka (diambil dari basis (-∞, ∞) \ K); pencarian 1/n di dalam (-ε, ε); pemotongan dua persekitaran terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan kunci di ℝ_K: x = 0 dan F = K = {1/n : n ∈ ℕ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan K tertutup di ℝ_K dengan menunjukkan (-∞, ∞) \ K ∈ τ_K. 2. Andaikan U ∋ 0 dan V ⊇ K terbuka saling asing. 3. Pilih basis (-ε, ε) \ K ⊆ U; pilih bilangan asli n dengan 1/n &lt; ε. 4. Karena 1/n ∈ V, ada basis (a, b) memuat 1/n di dalam V. 5. Pilih titik z ∈ (max(a, 0), min(b, ε)) \ K; maka z ∈ U ∩ V, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: bila ε = 0,1, pilih n = 11 sehingga 1/11 ≈ 0,0909. Bila V memuat (0,08, 0,12), pilih z = 0,085 yang bukan anggota K; jelas z ∈ (-0,1, 0,1) \ K ⊆ U dan z ∈ (0,08, 0,12) ⊆ V. Latihan: buktikan bahwa jika kita mengganti K dengan K_0 = {1/n : n ≥ 1} ∪ {0}, maka K_0 tetap tertutup namun tidak lagi relevan untuk x = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji ℝ_K; varian ruang T₂ non-regular lain (seperti topologi setengah-buka modifikasi) dirujuk ke Steen &amp; Seebach.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan pemahaman dari Bab 6D dalam bentuk latihan berlangkah. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengambil elemen basis (a, b) \ K untuk memuat 1/n (tidak mungkin karena 1/n ∈ K!).</p>
  </details>
  <details>
  <summary><h3>B. Topologi orde linier bersifat normal (T₄)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14B adalah Topologi orde linier bersifat normal (T₄) dalam kerangka latihan terpandu regular dan normal. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami dan menerapkan skema bukti bahwa setiap ruang dengan topologi orde linier bersifat T₄.</p>
  <h4>Poin bahasan</h4><p>Pemakaian sifat keterpisahan interval terbuka pada (X, kurang dari ); kasus celah (*gap*) antar dua titik berurutan; rujukan bukti Munkres §32 Latihan / Steen &amp; Seebach.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang topologi orde linier (X, &lt;) memenuhi T₄ (dan karenanya T₃ dan T₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi terlebih dahulu X adalah T₁ (dari Bab 4F). 2. Untuk A, B tertutup saling asing, tinjau komponen konveks terpisah atau terapkan konstruksi persekitaran interval yang menyusut ke setiap titik A dan B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh sederhana pada ℝ: untuk A = {0} dan B = [1, 2], interval (-1, 1/2) dan (1/2, 3) memisahkan keduanya. Contoh pada garis panjang (*long line*): meskipun tidak metrisabel dan tidak Lindelöf, garis panjang tetap T₄ sebagai ruang orde linier. Latihan: buktikan langsung (tanpa teorema umum) bahwa [0, ω₁] dengan topologi orde bersifat T₄ karena kompak Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap umum untuk semua orde linier (dengan atau tanpa supremum) cukup diuraikan skemanya.</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan contoh T₄ non-metrik di luar ruang kompak Hausdorff. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap topologi orde linier harus metrisabel karena selalu T₄.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi fungsi pemisah jarak di ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14C adalah Konstruksi fungsi pemisah jarak di ruang metrik dalam kerangka latihan terpandu regular dan normal. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung secara eksplisit U = {x : d(x, A) &lt; d(x, B)} dan V = {x : d(x, B) &lt; d(x, A)} pada dua himpunan tertutup di ℝ².</p>
  <h4>Poin bahasan</h4><p>Perhitungan d(x, A) dan d(x, B); penentuan batas kurva d(x, A) = d(x, B) (seperti garis bagi atau parabola).</p>
  <h4>Definisi &amp; notasi</h4><p>U = {x : d(x, A) - d(x, B) &lt; 0}, V = {x : d(x, A) - d(x, B) &gt; 0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis rumus analitik d(x, A) dan d(x, B). 2. Selesaikan persamaan batas d(x, A) = d(x, B). 3. Verifikasi kedua daerah terbuka saling asing dan memuat himpunan asalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ², untuk A = {(0, 1)} dan B = {(x, -1) : x ∈ ℝ}, diperoleh d((x, y), A) = √(x² + (y - 1)²) dan d((x, y), B) = |y + 1|. Batas y = x²/4 adalah parabola sehingga U = {y &gt; x²/4} dan V = {y &lt; x²/4}. Latihan: tentukan batas daerah pemisah untuk A = {(0, 0)} dan B = {(x, y) : x² + y² ≥ 4}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membatasi ruang metrik; contoh analitik dipilih di ℝ² untuk kejelasan hitungan.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan bukti Bab 7C dengan geometri nyata. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda mutlak pada d((x, y), B) saat menyelesaikan persamaan batas.</p>
  </details>
  <details>
  <summary><h3>D. Analisis argumen kardinalitas Jones pada ℝ_ℓ²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14D adalah Analisis argumen kardinalitas Jones pada ℝ_ℓ² dalam kerangka latihan terpandu regular dan normal. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun ulang langkah-langkah pembuktian bahwa ℝ_ℓ² gagal normal memakai lema kardinalitas Jones.</p>
  <h4>Poin bahasan</h4><p>Lema: jika X normal, D padat di X, dan L tertutup diskrit di X, maka 2^{|L|} ≤ 2^{|D|}; aplikasi pada D = ℚ × ℚ dan L = {(x, -x)}.</p>
  <h4>Definisi &amp; notasi</h4><p>Lema Jones: normal ∧ D padat ∧ L tertutup diskrit ⇒ 2^{|L|} ≤ 2^{|D|}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk setiap A ⊆ L, karena L tertutup dan diskrit, baik A maupun L \ A tertutup di X dan saling asing. 2. Gunakan normalitas untuk memilih U_A, V_A terbuka saling asing dengan A ⊆ U_A, L \ A ⊆ V_A. 3. Buktikan peta φ(A) = U_A ∩ D dari P(L) ke P(D) injektif (jika A ≠ B, misal x ∈ A \ B, maka U_A ∩ V_B persekitaran terbuka tak kosong x sehingga memotong D!). 4. Bandingkan kardinalitas 2^{|L|} = 2^c &gt; 2^{ℵ₀} = c = 2^{|D|}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perhitungan kardinalitas: pada ℝ_ℓ², |D| = |ℚ × ℚ| = ℵ₀ dan |L| = |ℝ| = c = 2^{ℵ₀}, sehingga pertidaksamaan Jones 2^c ≤ 2^{ℵ₀} = c jelas melanggar teorema Cantor c &lt; 2^c. Latihan: gunakan lema Jones untuk membuktikan bahwa bidang Moore (setengah bidang atas dengan cakram menyinggung sumbu-x) juga gagal normal.</p>
  <h4>Batas Cakupan</h4><p>Ketaksamaan kardinalitas mengasumsikan teorema Cantor standar (|S| &lt; |P(S)|).</p>
  <h4>Keterkaitan</h4><p>Melengkapi sketsa Bab 7E menjadi bukti utuh. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira L cukup diskrit saja tanpa memeriksa bahwa L benar-benar tertutup di ℝ_ℓ².</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan regularitas dan T₃ pada ruang pseudometrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14E adalah Perbandingan regularitas dan T₃ pada ruang pseudometrik dalam kerangka latihan terpandu regular dan normal. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa bahwa setiap ruang pseudometrik selalu regular murni dan normal murni, tetapi tidak T₃ maupun T₄ kecuali berupa metrik.</p>
  <h4>Poin bahasan</h4><p>Keberlakuan d(x, A) pada pseudometrik; kegagalan T₁ apabila ada dua titik berbeda dengan d(x, y) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Pseudometrik tak metrik: regular ∧ normal, tetapi ¬T₀, ¬T₁, ¬T₂, ¬T₃, ¬T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Salin persis bukti bola terbuka pemisah Bab 7C pada pseudometrik untuk melihat normalitas/regularitas murni. 2. Jika ada x ≠ y dengan d(x, y) = 0, tunjukkan {x} tidak tertutup sehingga gagal T₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ² dengan d((x₁, y₁), (x₂, y₂)) = |x₁ - x₂|, himpunan tertutup selalu berbentuk F_x × ℝ sehingga regular murni dan normal murni, tetapi titik (0, 0) dan (0, 1) tidak dapat dipisahkan (bukan T₃/T₄ dalam konvensi Munkres). Latihan: bagaimana status ruang ini dalam konvensi Steen &amp; Seebach?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk melatih ketelitian perbedaan konvensi dan definisi.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan kembali Bab 1B, 2D, 6A, dan 7A. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §14–§15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan ruang pseudometrik gagal normal padahal yang gagal adalah syarat T₁.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita memisahkan dua daerah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan aksioma separasi ke dalam pemodelan geometris pemisahan daerah larangan, koridor penyangga terbuka, dan jarak minimum pada domain ruang. Rujukan utama bab: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Pemodelan titik sensor dan daerah larangan tertutup (regularitas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15A adalah Pemodelan titik sensor dan daerah larangan tertutup (regularitas) dalam kerangka soal cerita memisahkan dua daerah. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memodelkan syarat keamanan titik sensor x berada di luar daerah larangan tertutup F dengan persekitaran aman U yang terpisah dari zona penyangga V ⊇ F.</p>
  <h4>Poin bahasan</h4><p>Identifikasi ruang kerja (ℝ², d₂); keterpisahan x ∈ U, F ⊆ V, U ∩ V = ∅; pemilihan jari-jari aman r = d(x, F)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak aman titik ke daerah larangan: d(x, F) = r₀ &gt; 0 ⇒ U = B(x, r₀/2), V = ⋃_{p∈F} B(p, r₀/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak minimum r₀ dari lokasi sensor x ke batas daerah tertutup F. 2. Tetapkan radius aman r = r₀/2 untuk sensor dan koridor r₀/2 untuk daerah larangan. 3. Pastikan tidak ada titik yang masuk ke kedua daerah sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor di x = (0, 0) dan daerah larangan persegi tertutup F = [3, 5] × [4, 6]. Titik terdekat pada F adalah (3, 4) dengan r₀ = √(3² + 4²) = 5. Maka U = B((0, 0), 2,5) dan koridor F berjarak 2,5 dari F saling asing. Latihan: tentukan radius aman maksimum bila sensor berada di x = (1, 1) dan F = {(u, v) : u ≥ 4}.</p>
  <h4>Batas Cakupan</h4><p>Model murni geometris–topologis, tidak membahas dinamika gerak atau kendali fisik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan makna konkret dari aksioma regularitas (Bab 6). Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan r = r₀ untuk kedua zona sehingga titik tengahnya berhimpit atau beririsan.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi koridor penyangga terbuka untuk dua zona tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15B adalah Konstruksi koridor penyangga terbuka untuk dua zona tertutup dalam kerangka soal cerita memisahkan dua daerah. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang koridor penyangga terbuka di ℝ² untuk memisahkan dua zona bangunan atau hutan lindung yang tertutup dan saling asing.</p>
  <h4>Poin bahasan</h4><p>Dua himpunan tertutup A, B di ℝ²; penerapan rumus pemisah U = {p : d(p, A) kurang dari d(p, B)} dan kurva pembatas d(p, A) = d(p, B) (diagram Voronoi).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas netral: Γ = {p ∈ ℝ² : d(p, A) = d(p, B)}; U dan V kedua sisinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan fungsi jarak ke masing-masing zona A dan B. 2. Gambar kurva tengah Γ = {d(p, A) = d(p, B)}. 3. Zona U dan V terbuka saling asing menjamin tiap zona punya ruang penyangga lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk dua menara titik A = {(0, 0)} dan B = {(6, 0)}, kurva pemisah Γ adalah garis vertikal x = 3, sehingga U = {x &lt; 3} dan V = {x &gt; 3}. Latihan: hitung persamaan kurva pemisah jika zona A adalah lingkaran berpusat (0, 0) berjari-jari 1 dan zona B adalah titik (5, 0).</p>
  <h4>Batas Cakupan</h4><p>Diagram Voronoi untuk banyak titik dibahas dalam geometri komputasional, bukan di sini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung konstruksi normalitas Bab 7C dan latihan 14C. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketebalan koridor selalu konstan padahal untuk daerah tak terbatas ketebalan bisa menyempit menuju 0.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan dua objek kompak oleh jarak minimum positif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15C adalah Pemisahan dua objek kompak oleh jarak minimum positif dalam kerangka soal cerita memisahkan dua daerah. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jarak minimum positif δ = d(K₁, K₂) &gt; 0 antara dua objek kompak saling asing dan menggunakannya untuk menetapkan toleransi seragam δ/2.</p>
  <h4>Poin bahasan</h4><p>Fungsi jarak kontinu pada produk kompak K₁ × K₂; pencapaian nilai minimum global oleh Teorema Nilai Ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>K₁, K₂ kompak di (X, d), K₁ ∩ K₂ = ∅ ⇒ δ = min_{(x, y)∈K₁×K₂} d(x, y) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan kedua objek K₁ dan K₂ tertutup dan terbatas (kompak di ℝⁿ). 2. Cari pasangan titik terdekat (x*, y*) ∈ K₁ × K₂. 3. Tetapkan toleransi seragam r = δ/2 di sekeliling K₁ dan K₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua cakram tertutup K₁ = B̄((0, 0), 1) dan K₂ = B̄((4, 3), 2). Jarak antar pusat adalah √(4² + 3²) = 5; jarak tepi δ = 5 - 1 - 2 = 2 &gt; 0, sehingga toleransi seragam δ/2 = 1 memisahkan kedua cakram. Latihan: hitung toleransi seragam antara K₁ = [0, 1] × [0, 1] dan K₂ = [3, 4] × [2, 3].</p>
  <h4>Batas Cakupan</h4><p>Toleransi fisik manufaktur hanya sebagai analogi matematis, bukan standar teknik.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan teorema pemisahan kompak Bab 5D. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak antar pusat tanpa mengurangi jari-jari kedua cakram.</p>
  </details>
  <details>
  <summary><h3>D. Batas topologis ketika dua daerah tertutup tak kompak saling mendekat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15D adalah Batas topologis ketika dua daerah tertutup tak kompak saling mendekat dalam kerangka soal cerita memisahkan dua daerah. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis kasus dua jalur tertutup tak terbatas yang tidak berpotongan namun jarak infimumnya nol, sehingga gagal memiliki penyangga seragam.</p>
  <h4>Poin bahasan</h4><p>Himpunan A = {(x, 0) : x ≥ 1} dan B = {(x, 1/x) : x ≥ 1}; pemisahan non-seragam r(x) = 1/(2x) → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>d(A, B) = 0 ⇒ tidak ada ε &gt; 0 konstan, tetapi pemisahan topologis tetap ada via r(x) = d(x, B)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi kedua daerah tertutup dan tidak berpotongan (1/x ≠ 0). 2. Hitung infimum jarak d((x, 0), (x, 1/x)) = 1/x → 0. 3. Rancang penyangga adaptif berjari-jari mengecil r(x) = 1/(2x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: di x = 10 jaraknya 0,1 sehingga penyangga lokal maksimal 0,05; di x = 1000 jaraknya 0,001 sehingga penyangga lokal maksimal 0,0005. Latihan: buktikan bahwa kedua daerah tetap dapat dipisahkan oleh dua himpunan terbuka di ℝ².</p>
  <h4>Batas Cakupan</h4><p>Mengilustrasikan mengapa kekompakan dibutuhkan untuk batas toleransi seragam.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung kesalahan umum Bab 12B dengan pemodelan praktis. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua jalur tidak dapat dipisahkan secara topologis hanya karena tidak ada ε konstan.</p>
  </details>
  <details>
  <summary><h3>E. Transisi dari pemisahan daerah ke fungsi pemisah kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15E adalah Transisi dari pemisahan daerah ke fungsi pemisah kontinu dalam kerangka soal cerita memisahkan dua daerah. Rujukan utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan masalah pemisahan dua daerah dengan nilai gradasi kontinu antara 0 dan 1 sebagai jembatan langsung ke Lema Urysohn (Buku 16).</p>
  <h4>Poin bahasan</h4><p>Fungsi f(p) = d(p, A) / (d(p, A) + d(p, B)) pada ruang metrik; penyebut tak pernah nol karena A, B tertutup saling asing.</p>
  <h4>Definisi &amp; notasi</h4><p>f(p) = d(p, A) / (d(p, A) + d(p, B)) : f|_A = 0, f|_B = 1, f kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan A, B tertutup saling asing dan tak kosong. 2. Verifikasi penyebut d(p, A) + d(p, B) &gt; 0 di semua p ∈ X. 3. Periksa f(p) = 0 untuk p ∈ A dan f(p) = 1 untuk p ∈ B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {0} dan B = {2} di ℝ, rumus menghasilkan f(x) = |x| / (|x| + |x - 2|); pada x ∈ [0, 2] diperoleh fungsi linear f(x) = x/2. Latihan: hitung nilai f(1), f(3), dan f(-1) untuk pasangan A = {0} dan B = {2}.</p>
  <h4>Batas Cakupan</h4><p>Di ruang normal non-metrik, rumus d(p, A) tidak tersedia sehingga harus memakai Lema Urysohn (Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional sekaligus pratinjau langsung Buku 16. Sumber utama: Munkres (2000), §31–§32, ISBN 0-13-181629-2; Willard (2004), §15, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus ini saat A atau B tidak tertutup sehingga penyebut bisa bernilai 0 di titik batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir tingkat separasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan protokol sistematis untuk mengklasifikasikan tingkat separasi tertinggi T_k dari suatu ruang topologi yang baru diberikan. Rujukan utama bab: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <details>
  <summary><h3>A. Protokol pengujian berurutan T₀ → T₁ → T₂ → T₃ → T₄</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16A adalah Protokol pengujian berurutan T₀ → T₁ → T₂ → T₃ → T₄ dalam kerangka menaksir tingkat separasi. Rujukan utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan alur pengujian bertingkat agar berhenti tepat di aksioma tertinggi yang terpenuhi dan segera menemukan bukti gagal di tingkat berikutnya.</p>
  <h4>Poin bahasan</h4><p>Uji awal cepat: apakah metrik/kompak T₂/Lindelöf T₃/berhingga T₁? Uji berjenjang naik jika tidak langsung tercakup teorema pintas.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan: Uji jalan pintas (metrik/kompak/berhingga) → Uji T₀ → T₁ → T₂ → T₃ → T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek apakah ruang memenuhi teorema pintas (metrik ⇒ T₄; kompak T₂ ⇒ T₄; berhingga T₁ ⇒ T₄). 2. Bila tidak, uji T₀ (cl({x}) ≠ cl({y})), T₁ ({x} tertutup), T₂ (U ∩ V = ∅ atau diagonal), T₃ (basis x ∈ V ⊆ cl(V) ⊆ B), lalu T₄ (Lindelöf/orde/fungsi jarak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk (ℝ, τ_K), tes jalan pintas gagal (bukan metrik, tak kompak); T₀–T₂ lolos karena lebih halus dari ℝ biasa; T₃ gagal di pasangan (0, K). Kesimpulan tegas: tepat T₂. Latihan: jalankan protokol ini untuk X = {1, 2, 3, 4} dengan τ = {∅, {1}, {2, 3}, {1, 2, 3}, X}.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengklasifikasikan lima tingkat utama T₀–T₄.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh kriteria dari Bab 2–10 menjadi satu alur kerja. Sumber utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencoba membuktikan T₄ sebelum memeriksa apakah ruang tersebut bahkan T₁.</p>
  </details>
  <details>
  <summary><h3>B. Uji cepat berbasis basis dan subbasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16B adalah Uji cepat berbasis basis dan subbasis dalam kerangka menaksir tingkat separasi. Rujukan utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi sifat T₀, T₁, T₂, dan T₃ secara cepat hanya dari deskripsi basis B topologi.</p>
  <h4>Poin bahasan</h4><p>Pengamatan titik anggota basis terkecil; pengecekan apakah elemen basis bersifat clopen; pengujian irisan dua elemen basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis terdiri atas himpunan clopen + T₁ ⇒ langsung T₃ (bahkan T₃½ / zero-dimensional).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk tiap titik x, periksa irisan semua anggota basis yang memuat x; bila hasilnya ≠ {x}, gagal T₁. 2. Periksa apakah elemen basis sekaligus tertutup (clopen); bila ya dan T₁, langsung simpulkan T₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: basis [a, b) pada ℝ_ℓ menghasilkan ⋂_{ε&gt;0} [x, x+ε) = {x} (T₁) dan tiap [a, b) adalah clopen sehingga langsung T₃. Latihan: jalankan uji basis pada topologi batas atas (-∞, b] (atau (a, b]).</p>
  <h4>Batas Cakupan</h4><p>Tidak bekerja langsung untuk menyimpulkan T₄ (contoh: ℝ_ℓ² memiliki basis clopen namun bukan T₄).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali hasil Bab 6C. Sumber utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Mengira basis himpunan buka beririsan tak kosong langsung menggugurkan T₂ (cukup ada satu pasang yang asing).</p>
  </details>
  <details>
  <summary><h3>C. Uji diagonal dan produk untuk Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16C adalah Uji diagonal dan produk untuk Hausdorff dalam kerangka menaksir tingkat separasi. Rujukan utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali kapan lebih mudah memverifikasi sifat T₂ melalui ketertutupan diagonal Δ_X atau melalui proyeksi ke faktor koordinat.</p>
  <h4>Poin bahasan</h4><p>Strategi untuk ruang fungsi/kuosien/produk; pemanfaatan peta kontinu injektif f: X → Y dengan Y Hausdorff ⇒ X Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4><p>∃f: X → Y kontinu injektif ∧ Y ∈ T₂ ⇒ X ∈ T₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari peta kontinu injektif f menuju ruang yang sudah diketahui T₂ (seperti ℝⁿ atau ruang metrik). 2. Bila x ≠ y, maka f(x) ≠ f(y); pisahkan di Y oleh U, V lalu tarik kembali f⁻¹(U) dan f⁻¹(V) ke X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang C([0, 1]) dengan topologi konvergensi titik demi titik memiliki keluarga proyeksi evaluasi ev_t: f ↦ f(t) ke ℝ yang memisahkan titik sehingga langsung T₂ (dan bahkan T₃ sebagai subruang dari ℝ^[0,1]). Latihan: gunakan kriteria peta kontinu injektif untuk membuktikan bahwa setiap penguatan topologi T₂ tetap T₂.</p>
  <h4>Batas Cakupan</h4><p>Peta kontinu injektif tidak melestarikan T₃ atau T₄.</p>
  <h4>Keterkaitan</h4><p>Menyediakan jalan pintas terkuat selain sifat metrik. Sumber utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa syarat injektif saat menarik kembali persekitaran dari Y.</p>
  </details>
  <details>
  <summary><h3>D. Jalan pintas teorema: metrik, kompak, dan Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16D adalah Jalan pintas teorema: metrik, kompak, dan Lindelöf dalam kerangka menaksir tingkat separasi. Rujukan utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai kombinasi sifat topologis lain (metrik, kompak, lokal kompak, Lindelöf, orde linier) untuk langsung melompati bukti langsung T₃/T₄.</p>
  <h4>Poin bahasan</h4><p>Peta jalan pintas: metrik ⇒ T₄; kompak T₂ ⇒ T₄; lokal kompak T₂ ⇒ T₃; Lindelöf T₃ ⇒ T₄; orde linier ⇒ T₄.</p>
  <h4>Definisi &amp; notasi</h4><p>Lima teorema pintas: Metrik, Kompak+T₂, Lokal Kompak+T₂, Lindelöf+T₃, Orde Linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa dulu sifat yang mudah diverifikasi (seperti metrik atau kompak). 2. Terapkan teorema pintas yang cocok dan sebutkan secara eksplisit alasan penggunaannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membuktikan torus T² = S¹ × S¹ adalah T₄, cukup sebut S¹ kompak T₂ ⇒ T² kompak T₂ ⇒ T² adalah T₄ (3 baris). Latihan: tentukan jalan pintas terpendek untuk membuktikan bahwa ℝ_ℓ adalah T₄ dan [0, ω₁] adalah T₄.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup Teorema Metrisasi penuh (yang bekerja di arah sebaliknya: dari separasi ke metrik).</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu pembuktian dan menjaga keterbacaan naskah. Sumber utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jalan pintas 'Lindelöf ⇒ T₄' tanpa memeriksa syarat regular/T₃.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi sistematis ketika pengujian gagal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16E adalah Dokumentasi sistematis ketika pengujian gagal dalam kerangka menaksir tingkat separasi. Rujukan utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun argumen penyangkalan yang rapi setiap kali suatu ruang gagal memenuhi T_k dengan menyebutkan objek pemisah konkret.</p>
  <h4>Poin bahasan</h4><p>Format baku bukti gagal: (1) sebut dua objek pemisah, (2) buktikan keduanya memenuhi syarat definisi (misal tertutup &amp; saling asing), (3) buktikan setiap U, V memaksa irisan tak kosong atau melanggar kardinalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti ¬T_k = pasangan objek spesifik + bukti syarat objek + bukti kontradiksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih objek paling sederhana (biasanya titik 0, himpunan {1/n}, atau dua garis). 2. Verifikasi syarat tertutup/saling asing. 3. Tulis kontradiksi secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ_K, dokumentasi gagal T₃ cukup memuat: (a) objek x = 0 dan F = K, (b) bukti K tertutup di ℝ_K, (c) bukti 1/n &lt; ε memicu irisan tak kosong antara (-ε, ε) \ K dan (a, b) ⊆ V. Latihan: tuliskan dokumentasi gagal T₂ pada garis dengan dua titik asal menggunakan format tiga langkah ini.</p>
  <h4>Batas Cakupan</h4><p>Menjadi standar penulisan solusi pada seluruh latihan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup panduan algoritmik Bab 16 sebelum masuk ke interaksi sifat Bab 17. Sumber utama: Willard (2004), §13–§15, ISBN 0-486-43479-6; Steen &amp; Seebach (1995), ISBN 0-486-68735-X.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'jelas tidak bisa dipisahkan' tanpa menyebutkan pasangan objek dan kontradiksinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Separasi dan sifat ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji interaksi antara aksioma separasi dengan sifat keterhubungan, kekompakan, pemetaan kontinu bijektif, dan retraksi. Rujukan utama bab: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <details>
  <summary><h3>A. Keterhubungan ruang T₀–T₁ kecil vs separasi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17A adalah Keterhubungan ruang T₀–T₁ kecil vs separasi tinggi dalam kerangka separasi dan sifat ruang. Rujukan utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan antara sifat separasi dan keterhubungan, termasuk fakta bahwa ruang terhubung T₃½ yang tak trivial harus berhimpunan tak terhitung.</p>
  <h4>Poin bahasan</h4><p>Keterhubungan ruang Sierpiński S dan (ℕ, τ_cf); tidak adanya himpunan clopen tak trivial pada ruang terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang terhubung T₁ berhingga hanya mungkin berukuran |X| ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika |X| ≥ 2 dan T₁ berhingga, X diskrit (Bab 3C) sehingga terpisah total. 2. Pada ruang terhubung T₃½ dengan |X| ≥ 2, fungsi pemisah f: X → [0, 1] wajib surjektif oleh sifat nilai antara, jadi |X| ≥ c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (ℕ, τ_cf) bersifat T₁ dan terhubung (karena dua terbuka tak kosong selalu beririsan!), tetapi gagal T₂. Di sisi lain, ℝ adalah ruang terhubung T₄ yang memiliki kardinalitas kontinu c. Latihan: buktikan bahwa setiap ruang dengan sifat dua terbuka tak kosong selalu beririsan (ruang *hyperconnected*) pasti terhubung.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyoroti interaksi separasi–keterhubungan; teori keterhubungan penuh berada di Buku 11–12.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 3B–3C dengan sifat keterhubungan ruang. Sumber utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang yang bersifat T₁ otomatis tidak bisa terhubung jika himpunannya terhitung.</p>
  </details>
  <details>
  <summary><h3>B. Ruang kompak Hausdorff: maksimal kompak dan minimal Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17B adalah Ruang kompak Hausdorff: maksimal kompak dan minimal Hausdorff dalam kerangka separasi dan sifat ruang. Rujukan utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa pada himpunan X dengan topologi kompak Hausdorff τ, tidak ada topologi lebih halus yang tetap kompak dan tidak ada topologi lebih lemah yang tetap Hausdorff.</p>
  <h4>Poin bahasan</h4><p>Penerapan teorema bijeksi kontinu kompak → Hausdorff adalah homeomorfisme pada peta identitas id: (X, τ') → (X, τ).</p>
  <h4>Definisi &amp; notasi</h4><p>τ kompak T₂ ⇒ (τ₁ ⊊ τ ⇒ τ₁ ¬T₂) dan (τ ⊊ τ₂ ⇒ τ₂ ¬kompak).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika τ ⊆ τ₂ dan (X, τ₂) kompak, peta identitas id: (X, τ₂) → (X, τ) kontinu bijektif dari kompak ke Hausdorff sehingga homeomorfisme, jadi τ₂ = τ. 2. Secara simetris, jika τ₁ ⊆ τ dan (X, τ₁) Hausdorff, id: (X, τ) → (X, τ₁) homeomorfisme, jadi τ₁ = τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada interval [0, 1] bertopologi biasa, kita tidak bisa menambah satu himpunan terbuka baru tanpa merusak kekompakan, dan tidak bisa menghapus satu himpunan terbuka tanpa merusak sifat Hausdorff. Latihan: berikan contoh topologi pada [0, 1] yang lebih halus dari topologi biasa dan tunjukkan mengapa tidak kompak.</p>
  <h4>Batas Cakupan</h4><p>Merujuk langsung teorema pemetaan 17C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekakuan ekstrem (*rigidity*) struktur kompak Hausdorff. Sumber utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat ini juga berlaku pada ruang tak kompak seperti ℝ (faktanya ℝ_ℓ lebih halus dari ℝ dan tetap T₂).</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan kontinu bijektif dari kompak ke Hausdorff adalah homeomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17C adalah Pemetaan kontinu bijektif dari kompak ke Hausdorff adalah homeomorfisme dalam kerangka separasi dan sifat ruang. Rujukan utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan salah satu teorema paling terkenal di topologi umum dan menunjukkan kebutuhan eksplisit akan sifat Hausdorff di kodomain.</p>
  <h4>Poin bahasan</h4><p>Peta f mengirim himpunan tertutup di X (kompak) ke himpunan kompak di Y (tertutup karena T₂); akibatnya f peta tertutup sehingga f⁻¹ kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>(X kompak ∧ Y ∈ T₂ ∧ f: X → Y kontinu bijektif) ⇒ f homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil F tertutup di X. 2. Karena X kompak, F kompak. 3. Karena f kontinu, f(F) kompak di Y. 4. Karena Y Hausdorff, f(F) tertutup di Y (Bab 5B). 5. Karena f bijektif dan tertutup, f⁻¹ kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan f: [0, 2π) → S¹ dengan f(t) = (cos t, sin t) kontinu bijektif ke kodomain Hausdorff S¹ tetapi gagal menjadi homeomorfisme karena domain [0, 2π) tidak kompak. Latihan: berikan contoh f: X → Y kontinu bijektif dengan X kompak tetapi Y bukan Hausdorff sehingga f bukan homeomorfisme (petunjuk: pakai identitas ke topologi indiskrit!).</p>
  <h4>Batas Cakupan</h4><p>Dipakai sebagai alat pembuktian utama bagi homeomorfisme ruang kuosien seperti ℝPⁿ (Bab 18B).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5B langsung ke aplikasi pemetaan. Sumber utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa salah satu dari dua syarat: kompak pada domain atau Hausdorff pada kodomain.</p>
  </details>
  <details>
  <summary><h3>D. Retrak pada ruang Hausdorff selalu tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17D adalah Retrak pada ruang Hausdorff selalu tertutup dalam kerangka separasi dan sifat ruang. Rujukan utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa jika A ⊆ X adalah retrak dari ruang Hausdorff X, maka A merupakan himpunan tertutup di X.</p>
  <h4>Poin bahasan</h4><p>Definisi retraksi r: X → A (kontinu, r|_A = id_A); penulisan A = {x ∈ X : r(x) = x} sebagai himpunan penyama dua peta kontinu ke kodomain Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4><p>X ∈ T₂ ∧ A retrak dari X ⇒ A tertutup di X.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pandang r: X → X (dengan inklusi ke X) dan id_X: X → X; keduanya kontinu ke kodomain Hausdorff X. 2. Periksa A = {x ∈ X : r(x) = id_X(x)}. 3. Menurut latihan 13A/13C, himpunan penyama ke kodomain T₂ selalu tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: subruang terbuka (0, 1) tidak mungkin menjadi retrak dari [0, 1] karena [0, 1] adalah Hausdorff sedangkan (0, 1) tidak tertutup di [0, 1]. Latihan: gunakan fakta ini untuk menguji apakah {(x, y) : x² + y² &lt; 1} merupakan retrak dari cakram tertutup B̄².</p>
  <h4>Batas Cakupan</h4><p>Teori homotopi dan retraksi deformasi dibahas pada cabang Topologi Aljabar.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali hasil latihan Bab 13A secara langsung. Sumber utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua himpunan tertutup di ruang Hausdorff otomatis menjadi retrak (salah: {0, 1} tidak retrak dari [0, 1]).</p>
  </details>
  <details>
  <summary><h3>E. Batas peran separasi terhadap metrisabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17E adalah Batas peran separasi terhadap metrisabilitas dalam kerangka separasi dan sifat ruang. Rujukan utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa aksioma separasi saja (bahkan T₄ atau T₆) belum cukup untuk menjamin suatu ruang dapat dimetrisasi.</p>
  <h4>Poin bahasan</h4><p>Contoh ruang T₄ non-metrisabel: garis Sorgenfrey ℝ_ℓ dan [0, ω₁]; kebutuhan aksioma keterbilangan kedua (Urysohn) atau basis σ-lokal berhingga (Nagata–Smirnov).</p>
  <h4>Definisi &amp; notasi</h4><p>Metrisabel ⇒ T₄ (tetapi T₄ ⇏ metrisabel).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi syarat perlu: setiap ruang metrisabel pasti T₄ (Bab 7C). 2. Tunjukkan contoh tandingan arah balik: ℝ_ℓ adalah T₄ tetapi gagal mempunyai basis terhitung sehingga tak metrisabel (karena separable + metrisabel ⇒ second-countable).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada garis Sorgenfrey ℝ_ℓ, ℚ padat sehingga separable; andaikan metrisabel maka harus second-countable. Padahal setiap basis bagi ℝ_ℓ wajib memuat satu himpunan yang titik terkecilnya x untuk tiap x ∈ ℝ (tak terhitung!). Latihan: sebutkan syarat tambahan pada ruang kompak Hausdorff agar bersifat metrisabel.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Teorema Metrisasi Urysohn dan Nagata–Smirnov menjadi topik Buku 17–18.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan yang rapi dari Buku 15 ke Buku 17–18. Sumber utama: Munkres (2000), §23 &amp; §26, ISBN 0-13-181629-2; Willard (2004), §17, ISBN 0-486-43479-6.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang T₄ pasti memiliki fungsi jarak metrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus aksioma pada topologi khusus</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menguji penerapan menyeluruh seluruh teori separasi pada empat kajian kasus lanjutan: topologi Zariski, ruang proyektif real, topologi produk vs kotak, dan papan Moore, sekaligus merangkum peta jalan menuju Buku 16. Rujukan utama bab: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <details>
  <summary><h3>A. Topologi Zariski pada ruang afin 𝔸ⁿ_k</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18A adalah Topologi Zariski pada ruang afin 𝔸ⁿ_k dalam kerangka kajian kasus aksioma pada topologi khusus. Rujukan utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis aksioma separasi pada topologi Zariski di atas medan tak hingga k dan menunjukkan ruang ini bersifat T₁ tetapi tidak T₂.</p>
  <h4>Poin bahasan</h4><p>Himpunan tertutup sebagai himpunan nol polinomial V(S); pada n = 1 bertepatan dengan topologi kofinit; ketakpisahan dua terbuka tak kosong (domain integral k[x₁, …, x_n]).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada medan tak hingga k: (𝔸ⁿ_k, τ_Z) ∈ T₁, ¬T₂ (dan irredusibel).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Titik p = (a₁, …, a_n) = V(x₁ - a₁, …, x_n - a_n) tertutup sehingga T₁. 2. Ambil dua himpunan terbuka basis tak kosong D(f) dan D(g) dengan f, g ≠ 0. Karena k[x₁, …, x_n] domain integral, fg ≠ 0; karena k tak hingga, terdapat q dengan (fg)(q) ≠ 0, jadi q ∈ D(f) ∩ D(g) ≠ ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 𝔸¹_ℂ = ℂ, himpunan tertutup Zariski hanyalah himpunan hingga dan seluruh ℂ (identik dengan topologi kofinit Bab 3B). Latihan: bagaimana status separasi 𝔸ⁿ_k apabila medan k berhingga (misalnya k = 𝔽₂)?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan skema dan geometri aljabar modern berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan contoh abstrak Bab 3B dengan ruang utama geometri aljabar. Sumber utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang 𝔸²_ℂ dengan topologi Zariski memiliki dua persekitaran terbuka saling asing seperti ℂ² biasa.</p>
  </details>
  <details>
  <summary><h3>B. Ruang proyektif real ℝPⁿ sebagai kuosien kompak Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18B adalah Ruang proyektif real ℝPⁿ sebagai kuosien kompak Hausdorff dalam kerangka kajian kasus aksioma pada topologi khusus. Rujukan utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa ruang proyektif real ℝPⁿ bersifat kompak dan Hausdorff (dan karenanya T₄) meski dibangun sebagai ruang kuosien.</p>
  <h4>Poin bahasan</h4><p>Konstruksi ℝPⁿ = Sⁿ / {x ∼ -x}; sifat peta kuosien tertutup (q⁻¹(q(F)) = F ∪ (-F)); pewarisan normalitas dari Sⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>ℝPⁿ adalah kuosien tertutup dari Sⁿ (kompak T₄) ⇒ ℝPⁿ kompak T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika F ⊆ Sⁿ tertutup, maka q⁻¹(q(F)) = F ∪ (-F) gabungan dua himpunan tertutup sehingga tertutup di Sⁿ; jadi q peta kuosien tertutup. 2. Karena Sⁿ normal dan q kuosien tertutup, ℝPⁿ normal (Bab 10C). 3. Titik tunggal q⁻¹({[x]}) = {x, -x} tertutup sehingga T₁; jadi ℝPⁿ adalah T₄.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 1, ℝP¹ homeomorfik dengan lingkaran S¹; untuk n = 2, ℝP² adalah ruang tertutup kompak T₄ yang non-orientabel. Latihan: gunakan argumen peta kuosien tertutup serupa untuk memeriksa apakah ruang kuosien Sⁿ / O(n) bersifat T₄.</p>
  <h4>Batas Cakupan</h4><p>Sifat homologi dan orientabilitas ℝPⁿ dipelajari dalam Topologi Aljabar.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras positif terhadap kuosien non-Hausdorff di Bab 8A dan 10C. Sumber utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua kuosien ruang kompak otomatis Hausdorff tanpa memeriksa ketertutupan peta q atau relasi ekuivalensi.</p>
  </details>
  <details>
  <summary><h3>C. Topologi kotak vs topologi produk pada ℝ^ω</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18C adalah Topologi kotak vs topologi produk pada ℝ^ω dalam kerangka kajian kasus aksioma pada topologi khusus. Rujukan utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan aksioma separasi pada topologi produk dan topologi kotak pada ruang barisan real tak hingga ℝ^ω.</p>
  <h4>Poin bahasan</h4><p>Definisi basis kotak ∏ (a_n, b_n) tanpa syarat hampir semua faktor ℝ; penguatan τ_produk ⊆ τ_kotak; pewarisan T₂ dan T₃ pada keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Baik (ℝ^ω, τ_produk) maupun (ℝ^ω, τ_kotak) bersifat T₃ (dan T₂, T₁, T₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Produk: T₃ langsung dari Bab 10A. 2. Kotak: untuk x ∈ B = ∏ (a_n, b_n), pilih (c_n, d_n) dengan a_n &lt; c_n &lt; x_n &lt; d_n &lt; b_n untuk setiap n; maka V = ∏ (c_n, d_n) terbuka kotak dengan cl(V) = ∏ [c_n, d_n] ⊆ B (karakterisasi 6B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk x = (0, 0, …) dan B = ∏ (-1/n, 1/n), pilih V = ∏ (-1/(2n), 1/(2n)) sehingga cl(V) = ∏ [-1/(2n), 1/(2n)] ⊆ B. Latihan: periksa mengapa bukti sifat normal (T₄) untuk topologi kotak jauh lebih sulit dibandingkan bukti T₃.</p>
  <h4>Batas Cakupan</h4><p>Fakta normalitas topologi kotak pada ℝ^ω berkaitan dengan Hipotesis Kontinum (hasil Rudin, 1972) dan tidak dibuktikan di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan diskusi topologi produk Bab 10A dengan contoh klasik Munkres §19. Sumber utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Mengira topologi kotak gagal T₃ hanya karena gagal sifat-sifat lain seperti keterhubungan dan first-countability.</p>
  </details>
  <details>
  <summary><h3>D. Bidang Moore (Niemytzki) sebagai ruang T₃½ non-normal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18D adalah Bidang Moore (Niemytzki) sebagai ruang T₃½ non-normal dalam kerangka kajian kasus aksioma pada topologi khusus. Rujukan utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkonstruksi bidang Moore M pada setengah bidang atas ℝ × [0, ∞) dan menjelaskan status separasinya sebagai T₃½ yang gagal normal.</p>
  <h4>Poin bahasan</h4><p>Basis pada y lebih dari 0: bola terbuka biasa; basis pada (x, 0): {(x, 0)} ∪ B((x, r), r); pembuktian T₃ langsung dari sifat fungsi kontinu lokal; kegagalan T₄ lewat lema Jones (Bab 14D).</p>
  <h4>Definisi &amp; notasi</h4><p>M ∈ T₃½ (khususnya T₃ dan T₂) ∧ M ∉ T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sumbu-x L = {(x, 0) : x ∈ ℝ} tertutup dan diskrit (setiap titik diisolasi oleh cakramnya sendiri). 2. Himpunan D = (ℚ × ℚ) ∩ (ℝ × (0, ∞)) padat dan terhitung. 3. Terapkan Lema Jones 14D: 2^{|L|} = 2^c &gt; c = 2^{|D|}, sehingga M tidak normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: pada titik (0, 0), cakram terbuka berjari-jari r = 1 berpusat di (0, 1) menyinggung sumbu-x tepat di (0, 0) sehingga tidak memuat titik lain (x, 0) untuk x ≠ 0. Latihan: periksa apakah subruang L = ℝ × {0} yang tertutup di M bersifat normal.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi fungsi Urysohn eksplisit untuk membuktikan M adalah T₃½ ditangguhkan ke Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh pemisah kedua untuk T₃½ ⇏ T₄ selain bidang Sorgenfrey ℝ_ℓ². Sumber utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Mengira cakram singgung B((x, r), r) sudah memuat titik (x, 0) tanpa menggabungkannya secara eksplisit.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan dari aksioma separasi menuju Lema Urysohn dan metrisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18E adalah Peta jalan dari aksioma separasi menuju Lema Urysohn dan metrisasi dalam kerangka kajian kasus aksioma pada topologi khusus. Rujukan utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum pencapaian seluruh 18 bab Buku 15 dan memetakan secara tegas apa yang diserahkan kepada Buku 16, 17, dan 18.</p>
  <h4>Poin bahasan</h4><p>Buku 15: T₀–T₄, sifat dasar, contoh tandingan, pewarisan, protokol uji. Buku 16: Lema Urysohn, Tietze, T₃½. Buku 17: keterbilangan. Buku 18: metrisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>T₄ (Buku 15) → Urysohn &amp; Tietze (Buku 16) → Keterbilangan (Buku 17) → Metrisasi (Buku 18).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan pemahaman tuntas terhadap lima pemisah utama T₀–T₄ (Bab 8E) dan matriks pewarisan (Bab 11C). 2. Gunakan latihan 15E sebagai pintu masuk menuju bukti konstruktif Lema Urysohn di Buku 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh peninjauan akhir: dapatkah Anda menyebutkan dalam 1 menit satu ruang yang (a) T₂ tapi bukan T₃, (b) T₃ tapi bukan T₄, dan (c) T₄ tapi bukan metrisabel? (Jawaban: ℝ_K, ℝ_ℓ², dan ℝ_ℓ). Latihan: rangkum lima teorema utama Buku 15 beserta hipotesis minimumnya.</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 15 tanpa menumpuk materi Buku 16–18.</p>
  <h4>Keterkaitan</h4><p>Menjaga kesinambungan rumpun 04. Separasi, Keterbilangan, dan Metrisasi. Sumber utama: Munkres (2000), §19 &amp; §31, ISBN 0-13-181629-2; Steen &amp; Seebach (1995), ISBN 0-486-68735-X; Engelking (1989), ISBN 3-88538-006-4.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke Teorema Metrisasi Urysohn sebelum menguasai perbedaan T₂, T₃, dan T₄.</p>
  </details>
</details>

<h2>Referensi dan Keterlacakan Sumber</h2>
<ul>
<li><strong>Munkres (2000), ISBN 0-13-181629-2:</strong> Bab 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18 (§17, §19, §23, §26, §31–§32, §37).</li>
<li><strong>Willard (2004), ISBN 0-486-43479-6:</strong> Bab 1, 2, 3, 4, 5, 7, 9, 10, 11, 13, 14, 15, 16, 17 (§13–§15, §17).</li>
<li><strong>Steen &amp; Seebach (1995), ISBN 0-486-68735-X:</strong> Bab 2, 6, 8, 11, 12, 16, 18 (katalog contoh tandingan T₀–T₄, papan Tychonoff, bidang Moore, dan topologi kofinit/koterhitung).</li>
<li><strong>Engelking (1989), ISBN 3-88538-006-4:</strong> Bab 11E dan 18 (konvensi terminologi dan perbandingan ruang separasi lanjutan).</li>
</ul>
