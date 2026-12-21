<h1>Eigen Kompleks: Klasifikasi Geometrik Titik Keseimbangan</h1>
<p>Cetak biru ini merancang buku <strong>Eigen Kompleks: Klasifikasi Geometrik Titik Keseimbangan</strong> (Buku 20, Rumpun 05 Sistem Persamaan Diferensial Linier, Cabang Persamaan Diferensial, Bidang 01 Matematika). Fokus buku ini adalah sistem linier homogen planar berkoefisien konstan <strong>x</strong>'(<em>t</em>) = <em>A</em><strong>x</strong>(<em>t</em>) dengan nilai eigen kompleks konjugat, dekomposisi real-imajiner berbasis rumus Euler, matriks rotasi-penskalaan, orientasi lintasan, geometri elips miring, bidang jejak-determinan (<em>τ</em>, <em>Δ</em>), serta klasifikasi geometrik lengkap titik keseimbangan (pusat, spiral stabil/tak stabil, simpul, dan pelana) beserta latihan terhitung dan kajian kasus.</p>
<h2>Daftar Bab Buku 20</h2>
<ol>
<li>Bab 1: Gagasan eigen kompleks</li>
<li>Bab 2: Solusi berbentuk sinus dan kosinus</li>
<li>Bab 3: Bagian real dan bagian imajiner</li>
<li>Bab 4: Jenis titik seimbang</li>
<li>Bab 5: Spiral menuju dan menjauh</li>
<li>Bab 6: Arah putaran lintasan</li>
<li>Bab 7: Menentukan arah dari matriks</li>
<li>Bab 8: Sumbu utama sistem</li>
<li>Bab 9: Menggambar lintasan bidang fase</li>
<li>Bab 10: Membandingkan jenis titik</li>
<li>Bab 11: Klasifikasi dari jejak dan determinan</li>
<li>Bab 12: Tabel klasifikasi titik</li>
<li>Bab 13: Kesalahan umum eigen kompleks</li>
<li>Bab 14: Latihan pusat</li>
<li>Bab 15: Latihan spiral</li>
<li>Bab 16: Soal cerita osilasi tergandeng</li>
<li>Bab 17: Menaksir perilaku putaran</li>
<li>Bab 18: Kajian kasus bidang fase sistem dua peubah</li>
</ol>
<p><strong>Batas Cakupan:</strong> pasangan eigen kompleks, matriks rotasi-penskalaan, bentuk real kanonik 2×2, lintasan spiral dan pusat, orientasi putaran, sumbu utama elips, bidang jejak-determinan, serta perbandingan geometrik dengan simpul dan pelana; linearisasi sistem nonlinier menjadi milik Buku 22, teori formal kestabilan asimptotik dan perilaku jangka panjang menjadi milik Buku 21, sedangkan formulasi matriks fundamental dan solusi eigen real murni telah dibahas pada Buku 17 dan Buku 18.</p>
<details>
<summary><h2>Bab 1: Gagasan eigen kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan kemunculan nilai eigen kompleks konjugat pada matriks real 2×2, hubungan diskriminan negatif polinomial karakteristik dengan rotasi, serta batasannya dari solusi eigen real murni pada Buku 18.</p>
  <details>
  <summary><h3>A. Kemunculan nilai eigen kompleks pada matriks real</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sistem dengan entri seluruhnya real tetap dapat memiliki akar karakteristik kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi kondisi aljabar pada entri matriks real 2×2 yang menghasilkan sepasang nilai eigen kompleks konjugat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik λ² − τλ + Δ = 0 untuk matriks A = [[a, b], [c, d]].</li>
    <li>Syarat diskriminan negatif D = τ² − 4Δ &lt; 0 pada komponen luar-diagonal yang berbeda tanda.</li>
    <li>Peran hubungan bc &lt; −((a − d)/2)² sebagai pemicu rotasi dalam bidang fase.</li>
    <li>Pembedaan awal terhadap kasus eigen real berbeda pada Buku 18 (Boyce, DiPrima, &amp; Meade, 2017, §7.6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks real A ∈ R^{2×2} memiliki jejak τ = tr(A) = a + d, determinan Δ = det(A) = ad − bc, dan diskriminan D = τ² − 4Δ = (a − d)² + 4bc. Nilai eigen λ = α ± iβ dengan β &gt; 0 muncul tepat ketika D &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung τ = a + d dan Δ = ad − bc. Evaluasi D = τ² − 4Δ. Bila D &lt; 0, tentukan α = τ/2 dan β = √(4Δ − τ²)/2, lalu tulis pasangan eigen λ₁ = α + iβ dan λ₂ = α − iβ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk M1 = [[−0,5, −2], [2, −0,5]], diperoleh τ = −1, Δ = 4,25, dan D = 1 − 17 = −16 &lt; 0, sehingga α = −0,5 dan β = 2 (λ = −0,5 ± 2i). Latihan: uji apakah matriks [[1, 3], [−2, 5]] menghasilkan eigen kompleks dan hitung nilai α serta β-nya.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas matriks real 2×2 berkoefisien konstan; kasus 3×3 dan sistem berkoefisien waktu diserahkan ke referensi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Berlandaskan formulasi matriks fundamental Buku 17 dan melengkapi kasus eigen real Buku 18; digunakan langsung di Bab 2. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap entri negatif di diagonal otomatis menyebabkan eigen kompleks, padahal pemicu utamanya adalah tanda dan besar produk bc.</p>
  </details>
  <details>
  <summary><h3>B. Sifat simetri pasangan konjugat kompleks</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa nilai dan vektor eigen kompleks pada matriks real selalu datang berpasangan secara konjugat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan sifat konjugasi kompleks untuk menghemat setengah perhitungan vektor eigen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti singkat bahwa Av = λv berimplikasi A·conj(v) = conj(λ)·conj(v) karena conj(A) = A.</li>
    <li>Konsekuensi bahwa hanya satu pasangan (λ₁, v₁) yang perlu diselesaikan dari sistem homogen (A − λ₁I)v₁ = 0.</li>
    <li>Penulisan vektor eigen kompleks v₁ = p + iq dengan vektor real p, q ∈ R² yang bebas linier.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika λ = α + iβ (β &gt; 0) dan v = p + iq memenuhi Av = λv, maka konjugat kompleks λ̄ = α − iβ memiliki vektor eigen v̄ = p − iq. Vektor real p = Re(v) dan q = Im(v) selalu tak nol dan tidak sejajar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan (A − (α + iβ)I)v = 0 menggunakan satu baris tak nol (a − α − iβ)v₁ + bv₂ = 0. Pilih bilangan sederhana untuk v₁ atau v₂, pecah v menjadi bagian real p dan imajiner q, lalu verifikasi Av̄ = λ̄v̄.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 = [[−0,5, −2], [2, −0,5]] dengan λ₁ = −0,5 + 2i, matriks A − λ₁I = [[−2i, −2], [2, −2i]] menghasilkan −2iv₁ − 2v₂ = 0 atau v₂ = −iv₁. Pilih v₁ = 1 sehingga v = [1, −i]ᵀ = [1, 0]ᵀ + i[0, −1]ᵀ. Latihan: cari pasangan konjugat vektor eigen untuk M10 = [[−1, 3], [−3, −1]].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas vektor eigen tergeneralisasi atau blok Jordan kompleks berdimensi ≥ 4.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk menyusun solusi kompleks x(t) = v·e^{λt} pada subbab 1.C dan pemisahan real-imajiner di Bab 3. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menghitung ulang sistem kedua secara terpisah lalu salah tanda pada komponen imajiner sehingga v₂ bukan konjugat dari v₁.</p>
  </details>
  <details>
  <summary><h3>C. Solusi kompleks dan prinsip superposisi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan solusi eksponensial kompleks dengan ruang solusi real dua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan solusi umum kompleks dan memastikan kedua bagiannya secara terpisah memenuhi ODE linier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi langsung bahwa x(t) = v·e^{(α+iβ)t} memenuhi x'(t) = Ax(t).</li>
    <li>Pemisahan menjadi u(t) = Re(x(t)) dan w(t) = Im(x(t)) sebagai fungsi bernilai real.</li>
    <li>Penerapan prinsip superposisi real: setiap kombinasi linier c₁u(t) + c₂w(t) adalah solusi valid (Hirsch, Smale, &amp; Devaney, 2013, §3.2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena A real, turunan memenuhi (u' + iw') = A(u + iw) = Au + iAw. Menyamakan bagian real dan imajiner memberi u' = Au dan w' = Aw secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan x(t) = (p + iq)e^{(α+iβ)t}. Gunakan identitas Euler e^{iβt} = cos(βt) + i sin(βt), kalikan secara aljabar, kelompokkan suku real sebagai u(t) dan suku imajiner sebagai w(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk M1 dengan α = −0,5, β = 2, p = [1, 0]ᵀ, dan q = [0, −1]ᵀ, diperoleh u(t) = e^{−0,5t}[cos(2t), sin(2t)]ᵀ dan w(t) = e^{−0,5t}[sin(2t), −cos(2t)]ᵀ. Latihan: turunkan u(t) dan pastikan u'(t) = M1·u(t).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi eksistensi dua solusi real; kebebasan linier (Wronskian) dibahas lebih dalam di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat konjugat di 1.B menuju bentuk trigonometri penuh pada Bab 2 dan Bab 3. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan konstanta integrasi bernilai kompleks secara sembarangan saat memodelkan besaran fisis yang wajib bernilai real.</p>
  </details>
  <details>
  <summary><h3>D. Kebebasan linier solusi melalui Wronskian</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa bagian real dan imajiner dari satu solusi eigen kompleks selalu membentuk basis solusi real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung Wronskian dari u(t) dan w(t) pada t = 0 untuk menjamin keutuhan basis solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Wronskian W(u, w)(t) = det([u(t), w(t)]).</li>
    <li>Evaluasi mudah di t = 0: W(0) = det([p, q]).</li>
    <li>Teorema Abel: karena W(0) ≠ 0, maka W(t) = W(0)e^{τt} ≠ 0 untuk semua t ∈ R.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena p dan q tidak sejajar (jika p = kq maka v = (k + i)q menjadi vektor eigen real yang memicu λ ∈ R, kontradiksi dengan β ≠ 0), determinan det([p, q]) selalu tak nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk matriks 2×2 [u(0), w(0)] = [p, q]. Hitung determinannya p₁q₂ − p₂q₁. Jika nilainya tak nol, himpunan {u(t), w(t)} membentuk basis fundamental sistem planar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1, p = [1, 0]ᵀ dan q = [0, −1]ᵀ memberi W(0) = det([[1, 0], [0, −1]]) = −1 ≠ 0, sehingga W(t) = −e^{−t} ≠ 0. Latihan: hitung W(0) dan W(t) untuk M4 = [[−1, −4], [1, −1]].</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan kebebasan linier pada dimensi 2; generalisasi ke ruang invariant berdimensi genap lebih tinggi tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi bahwa solusi umum x(t) = c₁u(t) + c₂w(t) telah mencakup seluruh kondisi awal x(0) ∈ R². Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menguji Wronskian hanya pada satu nilai t tertentu tanpa merujuk pada rumus Abel atau sifat p, q yang tak sejajar.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi fisis osilasi dan redaman</h3></summary>
  <p><strong>Catatan:</strong> Mengkaitkan parameter α dan β dari nilai eigen kompleks dengan perilaku osilasi di dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan α dan β menjadi periode, frekuensi sudut, dan faktor redaman sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran bagian imajiner β sebagai frekuensi sudut osilasi alami (rad/detik).</li>
    <li>Hubungan periode satu putaran penuh T = 2π/β dan frekuensi f = β/(2π).</li>
    <li>Peran bagian real α sebagai laju pertumbuhan (α &gt; 0) atau peluruhan amplitudo (α &lt; 0) melalui selubung e^{αt}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo efektif lintasan tumbuh atau meluruh mengikuti selubung eksponensial e^{αt}, sedangkan posisi sudut berputar konstan dengan kecepatan sudut β (Strogatz, 2018, §5.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi α = Re(λ) dan β = |Im(λ)|. Hitung periode osilasi T = 2π/β dan waktu paruh amplitudo t_{1/2} = ln(2)/|α| bila α &lt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 (α = −0,5, β = 2), sistem berosilasi dengan periode T = π ≈ 3,1416 satuan waktu sambil amplitudonya menyusut separuh setiap t_{1/2} = ln(2)/0,5 ≈ 1,3863 satuan waktu. Latihan: tentukan periode dan faktor peluruhan per satu periode untuk M16 = [[−0,2, −0,8], [0,5, −0,6]] dengan λ = −0,4 ± 0,6i.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas resonansi terpaksa atau frekuensi kritis akibat gaya luar (ditangani di Buku 07 dan Buku 19).</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi fisis sebelum pembaca masuk ke manipulasi sinus-kosinus pada Bab 2 dan grafik spiral pada Bab 5. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara frekuensi sudut β (rad/s) dengan frekuensi siklus f = β/(2π) (Hz) saat melaporkan periode.</p>
  </details>
  <details>
  <summary><h3>F. Menentukan orientasi awal dari medan vektor</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan uji cepat arah putaran lintasan sebelum menggambar solusi eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan arah rotasi (searah atau berlawanan jarum jam) langsung dari satu titik uji di bidang fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi vektor kecepatan x'(0) = Ax(0) pada titik acuan (1, 0).</li>
    <li>Tanda komponen kedua y' = c sebagai penentu awal arah putaran.</li>
    <li>Perumusan perkalian silang 2D: x·y' − y·x' untuk sembarang titik tak nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada koordinat polar x = r cos θ, y = r sin θ, laju perubahan sudut memenuhi r²θ' = x·y' − y·x'. Jika hasilnya positif maka lintasan berputar berlawanan jarum jam (CCW), dan jika negatif maka searah jarum jam (CW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih titik uji (1, 0). Hitung A[1, 0]ᵀ = [a, c]ᵀ. Periksa tanda c: c &gt; 0 berarti CCW, c &lt; 0 berarti CW. Jika c = 0, pilih titik (0, 1) dan periksa tanda −b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1, A[1, 0]ᵀ = [−0,5, 2]ᵀ memberi x·y' − y·x' = 2 &gt; 0 (CCW). Sebaliknya pada M3 = [[1, 2], [−2, 1]], c = −2 &lt; 0 (CW). Latihan: uji orientasi putaran M5 = [[2, −5], [1, −2]] dan M12 = [[1, 2], [−5, −1]].</p>
  <h4>Batas Cakupan</h4><p>Uji satu titik sah untuk menentukan orientasi global hanya bila D &lt; 0 (tidak ada sinar invariant real yang menghentikan putaran).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 6 (arah putaran lintasan) dan Bab 7 (uji tanda dari entri matriks). Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan uji CCW/CW dari titik (1, 0) pada pelana atau simpul (D &gt; 0), padahal lintasan di kuadran berbeda dapat berputar berlawanan arah.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Solusi berbentuk sinus dan kosinus</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan penurunan lengkap solusi umum berbentuk sinus dan kosinus menggunakan rumus Euler serta teknik eliminasi bilangan imajiner tanpa kehilangan informasi kondisi awal.</p>
  <details>
  <summary><h3>A. Penurunan identitas Euler untuk matriks eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk cos(βt) dan sin(βt) langsung dari deret pangkat eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan ekspansi real e^{(α+iβ)t} = e^{αt}(cos βt + i sin βt) dari definisi deret Maclaurin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan eksponensial e^{(α+iβ)t} = e^{αt}·e^{iβt} karena α dan β skalar yang saling komut.</li>
    <li>Pengelompokan suku pangkat genap (kosinus) dan pangkat ganjil (sinus) pada deret e^{iβt}.</li>
    <li>Identitas rotasi dasar untuk matriks J = [[0, −1], [1, 0]] dengan J² = −I.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk skalar kompleks λ = α + iβ, berlaku e^{λt} = e^{αt}(cos βt + i sin βt). Untuk matriks kanonik [[α, −β], [β, α]], eksponensial matriksnya adalah e^{αt}[[cos βt, −sin βt], [sin βt, cos βt]].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan bagian real dan imajiner deret ∑ (iβt)^n / n!. Untuk matriks 2×2 [[α, −β], [β, α]], tulis sebagai αI + βJ lalu gunakan komutativitas I dan J untuk memperoleh e^{αt}R(βt).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk M2 = [[0, −3], [3, 0]], α = 0 dan β = 3 sehingga e^{M2·t} = [[cos 3t, −sin 3t], [sin 3t, cos 3t]]. Latihan: tuliskan matriks eksponensial e^{M3·t} untuk M3 = [[1, 2], [−2, 1]].</p>
  <h4>Batas Cakupan</h4><p>Eksponensial matriks untuk blok eigen kembar atau matriks non-komutatif penuh berada pada Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 1.C dan memberi rumus matriks tertutup untuk Bab 4 dan Bab 5. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap e^{A+B} = e^A·e^B berlaku untuk sembarang matriks A dan B, padahal sifat itu hanya berlaku bila AB = BA.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun solusi umum real dari satu vektor eigen</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan formula baku untuk mengubah v·e^{λt} menjadi kombinasi c₁u(t) + c₂w(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis solusi umum real secara sistematis untuk sembarang pasangan (α ± iβ, p ± iq).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian (p + iq)(cos βt + i sin βt) = (p cos βt − q sin βt) + i(p sin βt + q cos βt).</li>
    <li>Identifikasi pasangan basis u(t) = e^{αt}(p cos βt − q sin βt) dan w(t) = e^{αt}(p sin βt + q cos βt).</li>
    <li>Konsistensi tanda negatif pada suku −q sin βt di dalam bagian real.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus umum: x(t) = e^{αt}[c₁(p cos βt − q sin βt) + c₂(p sin βt + q cos βt)], dengan c₁, c₂ ∈ R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tulis v = p + iq secara eksplisit. Langkah 2: susun tabel tanda cos/sin untuk u(t) dan w(t). Langkah 3: gabungkan dengan konstanta real c₁, c₂ dan kalikan selubung e^{αt}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 = [[−1, −4], [1, −1]], λ = −1 + 2i, (A − λI) = [[−2i, −4], [1, −2i]] memberi v = [2i, 1]ᵀ = [0, 1]ᵀ + i[2, 0]ᵀ. Maka x(t) = e^{−t}[c₁(−2 sin 2t, cos 2t)ᵀ + c₂(2 cos 2t, sin 2t)ᵀ]. Latihan: susun solusi umum real untuk M6 = [[−0,5, 1], [−4,25, −1,5]].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik integrasi variasi parameter untuk sistem tak homogen (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi aljabar untuk memecahkan masalah nilai awal (MNA) di subbab 2.C. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin tanda i² = −1 sehingga menulis +q sin βt di bagian real, yang langsung menggagalkan uji substitusi.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan konstanta integrasi dari syarat awal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan syarat awal x(0) = x₀ untuk mengunci nilai unik c₁ dan c₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan sistem linier 2×2 [p, q][c₁, c₂]ᵀ = x₀ secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi t = 0 mereduksi solusi umum menjadi c₁p + c₂q = x₀.</li>
    <li>Peran matriks P = [p, q] sebagai matriks transisi koordinat.</li>
    <li>Metode invers 2×2 atau eliminasi Gauss untuk menghitung c₁ dan c₂.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena cos(0) = 1, sin(0) = 0, dan e^0 = 1, evaluasi awal selalu menghasilkan P c = x₀ dengan c = [c₁, c₂]ᵀ dan P = [p, q].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis matriks P = [p, q]. Pastikan det(P) ≠ 0. Hitung c = P⁻¹x₀, lalu substitusikan kembali ke x(t) dan verifikasi x(0) = x₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 dengan p = [0, 1]ᵀ, q = [2, 0]ᵀ, dan syarat awal x(0) = [4, 3]ᵀ, sistem [2c₂, c₁]ᵀ = [4, 3]ᵀ langsung memberi c₁ = 3 dan c₂ = 2, sehingga x(t) = e^{−t}[4 cos 2t − 6 sin 2t, 3 cos 2t + 2 sin 2t]ᵀ. Latihan: selesaikan MNA untuk M1 dengan x(0) = [1, 2]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk syarat awal pada t = 0; syarat awal pada t = t₀ ≠ 0 dibahas di subbab 2.D.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan verifikasi penuh dan pergeseran waktu t − t₀ di subbab berikutnya. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa kolom kedua P adalah q = Im(v) dan bukan −q, sehingga tanda c₂ terbalik.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran waktu untuk syarat awal di t₀ ≠ 0</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan solusi sinus-kosinus untuk sistem otonom ketika syarat awal diberikan pada sembarang t₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis solusi x(t) dalam fungsi (t − t₀) tanpa perlu mengulang aljabar rumit di t₀.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat invariansi translasi waktu pada sistem otonom x'(t) = Ax(t).</li>
    <li>Penggantian variabel s = t − t₀ untuk memindahkan syarat awal ke s = 0.</li>
    <li>Keunggulan stabilitas numerik bila t₀ besar (menghindari luapan e^{αt₀}).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika x(t₀) = x₀, maka solusi uniknya adalah x(t) = e^{α(t−t₀)}[c₁(p cos β(t−t₀) − q sin β(t−t₀)) + c₂(p sin β(t−t₀) + q cos β(t−t₀))] dengan c₁p + c₂q = x₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: abaikan dulu t₀ dan selesaikan c = P⁻¹x₀ seolah syarat awal di 0. Langkah 2: ganti setiap t pada rumus basis dengan (t − t₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk M4 dengan x(π/2) = [4, 3]ᵀ, langsung tulis x(t) = e^{−(t−π/2)}[4 cos(2t−π) − 6 sin(2t−π), 3 cos(2t−π) + 2 sin(2t−π)]ᵀ = e^{−(t−π/2)}[−4 cos 2t + 6 sin 2t, −3 cos 2t − 2 sin 2t]ᵀ. Latihan: tulis solusi M2 jika x(π/6) = [0, 2]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk sistem otonom (A konstan); sistem tak otonom A(t) tidak memiliki sifat translasi waktu.</p>
  <h4>Keterkaitan</h4><p>Berguna untuk soal cerita osilasi dengan waktu pengukuran awal tidak nol pada Bab 16. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi c₁ dan c₂ menggunakan rumus cos(βt₀) dengan salah menyalin nilai e^{−αt₀}.</p>
  </details>
  <details>
  <summary><h3>E. Uji substitusi dan verifikasi amplitudo-fase</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kebenaran solusi sinus-kosinus dengan mengubah ke bentuk amplitudo-fase R cos(βt − δ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi kombinasi c₁ cos βt + c₂ sin βt ke bentuk amplitudo-fase dan menguji x' = Ax secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas R = √(c₁² + c₂²) dan tan δ = c₂/c₁ dengan penyesuaian kuadran.</li>
    <li>Verifikasi turunan x'(t) terhadap perkalian matriks Ax(t) untuk kedua komponen.</li>
    <li>Pemeriksaan rasio amplitudo komponen x₁ dan x₂ untuk mengonfirmasi bentuk elips.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap komponen solusi xᵢ(t) dapat ditulis sebagai Rᵢ e^{αt} cos(βt − δᵢ). Selisih fase δ₁ − δ₂ menentukan kemiringan dan eksentrisitas elips yang dipindai lintasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan kedua komponen x₁(t) dan x₂(t) memakai aturan hasil kali, hitung Ax(t), lalu bandingkan koefisien e^{αt} cos βt dan e^{αt} sin βt satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada hasil M4 di 2.C, x₁(t) = e^{−t}(4 cos 2t − 6 sin 2t) memiliki R₁ = √52 ≈ 7,2111, sedangkan x₂(t) = e^{−t}(3 cos 2t + 2 sin 2t) memiliki R₂ = √13 ≈ 3,6056 (rasio amplitudo 2:1 sesuai rasio |v₁|/|v₂|). Latihan: uji bahwa x₁' = −x₁ − 4x₂ dan x₂' = x₁ − x₂.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode numerik Runge-Kutta untuk verifikasi; cukup verifikasi analitik simbolik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menyiapkan pembaca untuk analisis dekomposisi real-imajiner di Bab 3. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Melupakan penyesuaian kuadran atan2(c₂, c₁) sehingga sudut fase δ meleset 180°.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Bagian real dan bagian imajiner</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas secara geometris makna matriks P = [p, q] yang mengubah sistem matriks umum menjadi bentuk normal rotasi-penskalaan [[α, −β], [β, α]].</p>
  <details>
  <summary><h3>A. Representasi geometris vektor real p dan q</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti posisi, panjang, dan sudut antara vektor p = Re(v) dan q = Im(v) di bidang fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambarkan vektor p dan q pada bidang (x, y) dan menjelaskan perannya sebagai pasangan jari-jari konjugat elips.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi p dan q sebagai dua vektor posisi pada t = 0 dan t = −π/(2β).</li>
    <li>Fakta bahwa untuk matriks simetris-miring p ⊥ q dan ||p|| = ||q|| (lintasan lingkaran).</li>
    <li>Untuk matriks umum, p dan q miring dengan panjang berbeda (lintasan elips).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika A = [[α, −β], [β, α]], maka lintasan berupa lingkaran (α = 0) atau spiral logaritmik murni (α ≠ 0). Jika tidak, pasangan (p, q) mendefinisikan transformasi afin dari lingkaran menjadi elips.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p = Re(v) dan q = Im(v). Periksa hasil kali titik p·q dan perbandingan norma ||p|| vs ||q|| untuk menilai seberapa lonjong dan miring elips yang dihasilkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 = [[−1, −4], [1, −1]], p = [0, 1]ᵀ dan q = [2, 0]ᵀ sehingga p·q = 0 (tegak lurus sumbu) tetapi ||q|| = 2||p|| (elips mendatar). Pada M5 = [[2, −5], [1, −2]], v = [2 + i, 1]ᵀ memberi p = [2, 1]ᵀ dan q = [1, 0]ᵀ yang tidak tegak lurus (elips miring). Latihan: hitung p·q dan rasio panjang untuk M12.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi nilai singular (SVD) secara formal; cukup interpretasi geometri bidang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi Bab 2 dengan sumbu utama elips pada Bab 8. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira p dan q selalu membentuk sumbu mayor dan minor tegak lurus elips padahal umumnya hanya merupakan diameter konjugat.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi real kanonik P⁻¹AP = C</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap matriks real 2×2 dengan eigen kompleks serupa dengan blok rotasi-penskalaan C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun matriks P = [q, p] atau P = [p, q] dan memverifikasi persamaan keserupaan P⁻¹AP = [[α, −β], [β, α]].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kolom: Ap = αp − βq dan Aq = βp + αq.</li>
    <li>Pengurutan kolom P = [q, p] agar P⁻¹AP menghasilkan matriks rotasi standar [[α, −β], [β, α]].</li>
    <li>Perbedaan tanda β bila urutan kolom dibalik menjadi [p, q] (menghasilkan [[α, β], [−β, α]]).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan P = [q, p], diperoleh AP = [Aq, Ap] = [βp + αq, αp − βq] = P[[α, −β], [β, α]]. Jadi P⁻¹AP = C dengan C = [[α, −β], [β, α]] (Hirsch, Smale, &amp; Devaney, 2013, §3.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pecah Av = (α + iβ)v menjadi bagian real Ap = αp − βq dan bagian imajiner Aq = βp + αq. Langkah 2: susun P = [q, p]. Langkah 3: hitung P⁻¹AP dan pastikan tepat sama dengan [[α, −β], [β, α]].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 (α = −1, β = 2), p = [0, 1]ᵀ dan q = [2, 0]ᵀ. Susun P = [[2, 0], [0, 1]]. Hitung P⁻¹M4P = [[0,5, 0], [0, 1]][[−1, −4], [1, −1]][[2, 0], [0, 1]] = [[−1, −2], [2, −1]] = C. Latihan: verifikasi P⁻¹M5P untuk M5.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada keserupaan real 2×2; bentuk kanonik Jordan untuk eigen kembar berada di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat kunci untuk memahami rotasi, arah putaran, dan orientasi transformasi di Bab 6 dan Bab 7. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan kolom [p, q] dan tetap menulis [[α, −β], [β, α]] tanpa menyesuaikan tanda β.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh tanda determinan P terhadap orientasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa pemetaan koordinat baru P dapat mempertahankan atau membalik arah putaran jarum jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan apakah orientasi bidang asli sama atau berlawanan dengan koordinat kanonik menggunakan det(P).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika det(P) &gt; 0, transformasi P mempertahankan orientasi (CCW di koordinat baru tetap CCW di bidang asli).</li>
    <li>Jika det(P) &lt; 0, transformasi P membalik orientasi (CCW di koordinat baru menjadi CW di bidang asli).</li>
    <li>Verifikasi konsistensi dengan uji vektor kecepatan pada Bab 1.F.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Orientasi bidang fase di bawah x = Py ditentukan oleh tanda det(P). Dalam koordinat y = P⁻¹x dengan y' = [[α, −β], [β, α]]y (β &gt; 0), gerak selalu CCW; maka di bidang x gerak CCW jika det(P) &gt; 0 dan CW jika det(P) &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung det(P) untuk P = [q, p]. Cocokkan tandanya dengan tanda entri kiri-bawah A (yakni c = A₂₁). Keduanya wajib sejalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 dengan P = [[2, 0], [0, 1]], det(P) = +2 &gt; 0 sehingga gerak tetap CCW (cocok dengan c = +1 &gt; 0). Pada M10 = [[−1, 3], [−3, −1]] dengan λ = −1 + 3i, v = [1, i]ᵀ memberi p = [1, 0]ᵀ, q = [0, 1]ᵀ, P = [[0, 1], [1, 0]], det(P) = −1 &lt; 0 sehingga gerak menjadi CW (cocok dengan c = −3 &lt; 0). Latihan: cek tanda det(P) untuk M6.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pemetaan linier konstan invertibel.</p>
  <h4>Keterkaitan</h4><p>Memperkuat metode penentuan arah putaran yang akan diringkas di Bab 7. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap β &gt; 0 selalu menjamin rotasi berlawanan jarum jam di bidang (x, y) tanpa memeriksa orientasi basis P.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah sistem ke koordinat polar di basis kanonik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa lintasan dalam koordinat y = P⁻¹x adalah spiral logaritmik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan diferensial polar r' = αr dan θ' = β pada koordinat kanonik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y₁ = r cos θ, y₂ = r sin θ ke dalam sistem y' = [[α, −β], [β, α]]y.</li>
    <li>Solusi tertutup r(t) = r₀e^{αt} dan θ(t) = θ₀ + βt.</li>
    <li>Bentuk lintasan eksak r(θ) = r₀ e^{(α/β)(θ − θ₀)} (spiral logaritmik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan mengeliminasi t dari r(t) dan θ(t), diperoleh persamaan polar r = r₀ exp((α/β)(θ − θ₀)). Rasio |α/β| menentukan seberapa rapat lilitan spiral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r' = (y₁y₁' + y₂y₂')/r = αr dan θ' = (y₁y₂' − y₂y₁')/r² = β. Integralkan masing-masing terhadap t, lalu substitusikan t = (θ − θ₀)/β ke dalam rumus r(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 (α = −0,5, β = 2), rasio α/β = −0,25 sehingga setelah satu putaran penuh (Δθ = 2π), jari-jari menyusut dengan faktor e^{−π/2} ≈ 0,2079 (tinggal 20,8% dari jari-jari awal). Latihan: hitung rasio penyusutan per putaran untuk M16 (α = −0,4, β = 0,6).</p>
  <h4>Batas Cakupan</h4><p>Bentuk lingkaran/spiral murni berlaku di ruang y; saat dipetakan kembali ke ruang x = Py bentuknya terdeformasi secara afin menjadi elips berputar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif kerapatan spiral yang dibahas pada Bab 5 dan estimasi putaran Bab 17. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa faktor penyusutan satu putaran adalah e^{2πα/β} dan bukan e^{α}, mengabaikan frekuensi β.</p>
  </details>
  <details>
  <summary><h3>E. Latihan terpadu dekomposisi dan rekonstruksi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pemisahan real-imajiner, matriks P, dan uji orientasi pada satu paket latihan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengekstrak seluruh parameter geometrik sistem planar hanya dari entri matriks A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur lengkap dari A menuju λ, v, p, q, P, C, dan rasio penyusutan per putaran.</li>
    <li>Verifikasi tiga titik: AP = PC, det(P) konsisten dengan c, dan W(0) ≠ 0.</li>
    <li>Latihan bertingkat dengan matriks berskala pecahan dan negatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar cek validasi: (1) tr(C) = tr(A), (2) det(C) = det(A), (3) AP = PC secara eksak, (4) tanda det(P) = tanda A₂₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan secara berurutan pada matriks yang diberikan; setiap akhir langkah wajib melakukan cek jejak dan determinan sebelum melangkah ke proses berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung pada M16 = [[−0,2, −0,8], [0,5, −0,6]]: tr = −0,8, det = 0,52, λ = −0,4 ± 0,6i. Dari (0,2 − 0,6i)v₁ − 0,8v₂ = 0 pilih v₁ = 4 sehingga v₂ = 1 − 3i, maka p = [4, 1]ᵀ, q = [0, −3]ᵀ. P = [q, p] = [[0, 4], [−3, 1]] memberi det(P) = +12 &gt; 0 (CCW, cocok dengan c = 0,5 &gt; 0). Latihan: lakukan verifikasi yang sama untuk [[−2, −5], [1, 0]].</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup matriks 2×2 tak degenerasi dengan D &lt; 0.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan puncak bagian fondasi aljabar sebelum memasuki klasifikasi geometrik di Bab 4. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Melangkahi pemeriksaan AP = PC sehingga kesalahan tanda kecil pada q terbawa ke seluruh gambar fase.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Jenis titik seimbang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan seluruh keluarga titik keseimbangan sistem linier planar (simpul, pelana, pusat, dan spiral) sebagai satu peta geometrik yang utuh di titik asal (0, 0).</p>
  <details>
  <summary><h3>A. Simpul stabil dan simpul tak stabil</h3></summary>
  <p><strong>Catatan:</strong> Mengulas ciri geometrik lintasan pada sistem dengan dua nilai eigen real bertanda sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali arah dominan lambat dan cepat pada potret fase simpul (node).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua eigen real berbeda λ₁ &lt; λ₂ &lt; 0 menghasilkan simpul stabil (sink).</li>
    <li>Dua eigen real berbeda 0 &lt; λ₁ &lt; λ₂ menghasilkan simpul tak stabil (source).</li>
    <li>Peran vektor eigen lambat sebagai garis singgung hampir semua lintasan saat mendekati titik asal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Titik asal adalah simpul bila Δ &gt; 0 dan D = τ² − 4Δ &gt; 0. Lintasan mengikuti x(t) = c₁e^{λ₁t}v₁ + c₂e^{λ₂t}v₂ tanpa mengitari titik asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari kedua eigen dan vektor eigen real. Gambar garis-garis sinar sepanjang v₁ dan v₂ dengan panah masuk (λ &lt; 0) atau keluar (λ &gt; 0). Lengkungkan lintasan lain agar tangensial terhadap eigen lambat dekat asal (untuk sink) atau sejajar eigen cepat jauh dari asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M8 = [[−3, 1], [0, −1]], λ₁ = −3 (v₁ = [1, 0]ᵀ) dan λ₂ = −1 (v₂ = [1, 2]ᵀ). Karena |−1| &lt; |−3|, hampir semua lintasan mendekati (0, 0) sambil menyinggung garis y = 2x. Latihan: sketsa simpul tak stabil M9 = [[3, 1], [1, 3]].</p>
  <h4>Batas Cakupan</h4><p>Kasus eigen real kembar (simpul bintang dan simpul degenerasi) hanya disinggung sebagai batas D = 0.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi pusat dan spiral di Bab 10 serta wilayah kanan-parabola di Bab 11. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menggambar lintasan sink menyinggung eigen cepat alih-alih eigen lambat saat t → +∞.</p>
  </details>
  <details>
  <summary><h3>B. Titik pelana dan separatriks stabil-tak stabil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan geometri hiperbolik pada titik pelana yang memiliki dua eigen real berlawanan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi dan menggambar separatriks stabil serta tak stabil pada titik pelana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri mutlak titik pelana: determinan Δ = det(A) &lt; 0 sehingga λ₁ &lt; 0 &lt; λ₂.</li>
    <li>Subruang stabil (panah masuk) dan subruang tak stabil (panah keluar) yang membagi bidang menjadi empat sektor.</li>
    <li>Sifat hiperbolik lintasan umum yang mendekat lalu membelok menjauhi titik asal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ketika Δ &lt; 0, otomatis D = τ² − 4Δ &gt; 0 sehingga eigen selalu real berlainan tanda. Titik asal selalu tak stabil (Boyce, DiPrima, &amp; Meade, 2017, §9.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung λ₁ &lt; 0 dan λ₂ &gt; 0 beserta vektor eigennya. Gambar dua garis lurus separatriks melalui asal, beri panah sesuai tanda λ, lalu isi keempat kuadran miring dengan kurva menyerupai hiperbola.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M7 = [[1, 2], [2, 1]], τ = 2, Δ = −3 &lt; 0, diperoleh λ₁ = −1 (v₁ = [1, −1]ᵀ, garis masuk y = −x) dan λ₂ = 3 (v₂ = [1, 1]ᵀ, garis keluar y = x). Latihan: tentukan persamaan garis separatriks untuk [[2, 1], [3, 0]].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manifold stabil-tak stabil melengkung pada sistem nonlinier (milik Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu kategori utama di tabel klasifikasi Bab 12 dan bidang (τ, Δ) Bab 11. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira jejak τ = 0 dapat mencegah titik pelana, padahal tanda Δ &lt; 0 tunggal sudah memastikan terbentuknya pelana.</p>
  </details>
  <details>
  <summary><h3>C. Titik pusat dan orbit periodik tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus batas khusus eigen imajiner murni yang menghasilkan keluarga elips konsentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali syarat pusat murni dan menunjukkan kekekalan besaran energi (integral pertama).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pusat pada sistem linier: τ = tr(A) = 0 dan Δ = det(A) &gt; 0 sehingga λ = ±iβ.</li>
    <li>Semua lintasan tak nol berupa elips tertutup sepusat dengan periode seragam T = 2π/β.</li>
    <li>Konsep kestabilan Lyapunov netral: orbit tetap dekat tetapi tidak menuju nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk A dengan τ = 0 dan Δ &gt; 0, berlaku x'(t) = Ax(t) dengan integral kuadratik H(x, y) = c x² − 2a xy − b y² = konstan (karena a = −d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa τ = 0 dan Δ &gt; 0. Turunkan dH/dt = 0 untuk memastikan kurva level berupa elips, lalu tandai arah putaran memakai tanda c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M2 = [[0, −3], [3, 0]], H(x, y) = 3x² + 3y² = R² (lingkaran). Pada M5 = [[2, −5], [1, −2]], diperoleh H(x, y) = x² − 4xy + 5y² = konstan (cek: dH/dt = (2x − 4y)(2x − 5y) + (−4x + 10y)(x − 2y) = 0). Latihan: cari integral kuadratik H(x, y) untuk M12 = [[1, 2], [−5, −1]].</p>
  <h4>Batas Cakupan</h4><p>Pusat linier rapuh (tidak struktural stabil): gangguan kecil pada τ menggesernya menjadi spiral; bahasan nonlinier ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan latihan khusus pusat di Bab 14 dan perbandingan dengan spiral di Bab 10. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sembarang sistem nonlinier yang linearisasinya pusat pasti memiliki orbit tertutup (gagal akibat suku orde tinggi).</p>
  </details>
  <details>
  <summary><h3>D. Titik spiral dan deformasi elips</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sifat simpul (perubahan jarak) dengan pusat (rotasi) untuk menggambarkan fokus/spiral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan bentuk geometrik spiral stabil dan tak stabil dari tanda jejak τ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat spiral: D = τ² − 4Δ &lt; 0 dan τ ≠ 0.</li>
    <li>Spiral stabil (τ &lt; 0) menarik semua lintasan menuju (0, 0) sambil berputar tak hingga kali.</li>
    <li>Spiral tak stabil (τ &gt; 0) memutar lintasan menjauhi (0, 0) menuju tak hingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem spiral dengan λ = α ± iβ (α ≠ 0, β &gt; 0), jarak kuadrat ke asal dalam koordinat kanonik memenuhi d(r²)/dt = 2αr², sehingga perubahan radius bersifat monoton mutlak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan τ dan Δ. Jika τ² &lt; 4Δ dan τ ≠ 0, kategorikan sebagai spiral stabil (τ &lt; 0) atau tak stabil (τ &gt; 0). Gunakan tanda c untuk arah putaran dan gambar lilitan lonjong mendekati atau menjauhi asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 (τ = −1, Δ = 4,25), asal adalah spiral stabil CCW; pada M3 (τ = 2, Δ = 5), asal adalah spiral tak stabil CW. Latihan: klasifikasikan titik asal untuk [[−3, 5], [−2, 1]] dan tentukan apakah lintasan masuk atau keluar.</p>
  <h4>Batas Cakupan</h4><p>Rincian perbandingan kerapatan lilitan dan sudut potong garis sumbu dibahas khusus di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori pusat 4.C dengan analisis penuh spiral pada Bab 5. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap lintasan spiral dalam koordinat asli (x, y) harus selalu memperlihatkan jarak Euclidean yang menyusut monoton pada setiap sudut t.</p>
  </details>
  <details>
  <summary><h3>E. Titik keseimbangan degenerasi pada garis batas</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kasus batas Δ = 0 (eigen nol) dan D = 0 (eigen kembar) agar peta klasifikasi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali kasus tak terisolasi Δ = 0 dan kasus perbatasan parabola D = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus Δ = 0: setidaknya satu nilai eigen nol, memunculkan garis titik keseimbangan tak terisolasi.</li>
    <li>Kasus D = 0 dengan dua vektor eigen bebas (matriks kelipatan identitas): titik bintang (star node).</li>
    <li>Kasus D = 0 dengan satu vektor eigen bebas: simpul degenerasi (improper node).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kasus D = 0 dan Δ &gt; 0 berada tepat pada parabola τ² = 4Δ yang memisahkan domain simpul (real) dari domain spiral (kompleks) (Strogatz, 2018, §5.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Δ = 0, cari ruang nol ker(A) sebagai garis titik diam. Jika D = 0 dan A = λI, gambar garis lurus radial; jika A ≠ λI, gambar lintasan berbentuk huruf S yang menyinggung satu garis vektor eigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M13 = [[−2, 1], [0, −2]], τ = −4, Δ = 4, D = 0, hanya ada satu vektor eigen [1, 0]ᵀ sehingga membentuk simpul degenerasi stabil. Latihan: identifikasi jenis titik untuk [[0, 2], [0, 0]] dan [[3, 0], [0, 3]].</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pelengkap peta geometrik; pembahasan teori Jordan lengkap ada pada Buku 18.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman seluruh wilayah bidang (τ, Δ) pada Bab 11 dan Bab 12. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap matriks dengan D = 0 pasti berbentuk bintang radial tanpa mengecek apakah A − λI = 0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Spiral menuju dan menjauh</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperdalam geometri spiral logaritmik: kerapatan lilitan, perbandingan laju redaman terhadap frekuensi sudut, serta perilaku jarak radial dalam koordinat asli maupun kanonik.</p>
  <details>
  <summary><h3>A. Parameter kerapatan lilitan spiral</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh rasio |α|/β terhadap berapa banyak putaran yang terlihat sebelum amplitudo meredup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor perubahan amplitudo setiap satu putaran penuh maupun setengah putaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio peluruhan satu putaran penuh: ρ_{2π} = exp(2πα/β).</li>
    <li>Spiral sangat rapat bila |α| ≪ β (mendekati pusat) dan sangat renggang bila |α| ≫ β (mendekati simpul degenerasi).</li>
    <li>Interpretasi setengah putaran ρ_π = exp(πα/β) untuk memplot titik potong sumbu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena θ(t) bertambah 2π setiap selang waktu T = 2π/β, rasio jari-jari dalam koordinat kanonik setelah satu putaran adalah r(t + T)/r(t) = e^{αT} = e^{2πα/β}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung α dan β dari A. Evaluasi ρ_{2π} = exp(2πα/β) dan ρ_π = exp(πα/β). Gunakan nilai ini untuk menandai jarak perpotongan berturut-turut pada sinar berlawanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M10 = [[−1, 3], [−3, −1]] (α = −1, β = 3), ρ_{2π} = e^{−2π/3} ≈ 0,1232 (menyusut menjadi 12,3% per putaran). Untuk M16 (α = −0,4, β = 0,6), ρ_{2π} = e^{−4π/3} ≈ 0,0152 (sangat rapat ke asal dalam satu putaran). Latihan: hitung ρ_{2π} untuk M3 (α = 1, β = 2) dan tafsirkan pertumbuhannya.</p>
  <h4>Batas Cakupan</h4><p>Rasio ini eksak untuk jari-jari di koordinat kanonik y = P⁻¹x dan sama untuk titik pada sinar yang sama di koordinat asli x.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar hitungan estimasi putaran cepat pada Bab 17. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai |α| langsung tanpa membagi β untuk menilai apakah sebuah spiral tampak rapat atau longgar.</p>
  </details>
  <details>
  <summary><h3>B. Spiral stabil dan waktu menuju lingkungan nol</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa lama dan berapa putaran waktu yang diperlukan spiral stabil untuk masuk ke dalam bola kecil ε.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu peluruhan t_ε dan jumlah putaran N_ε hingga amplitudo turun di bawah batas ε.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus waktu t_ε = (1/|α|) ln(r₀/ε) pada sistem spiral stabil (α &lt; 0).</li>
    <li>Jumlah putaran penuh N_ε = (β / (2π|α|)) ln(r₀/ε).</li>
    <li>Catatan bahwa secara matematis lintasan tidak pernah tepat menyentuh (0, 0) dalam waktu berhingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dari r(t) = r₀e^{αt} ≤ ε dengan α &lt; 0, diperoleh t ≥ ln(r₀/ε)/|α| dan total sudut tempuh Δθ = βt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan r₀, ambang target ε, nilai |α|, dan β. Hitung t_ε, kalikan dengan β/(2π) untuk mendapatkan banyaknya putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 (α = −0,5, β = 2) dengan r₀ = 1 dan ambang ε = 0,01 (1%), diperoleh t_ε = ln(100)/0,5 ≈ 9,2103 detik dan N_ε = (2 × 9,2103)/(2π) ≈ 2,93 putaran. Latihan: hitung t_ε dan N_ε bagi M14 (α = −1, β = 3) untuk turun ke 5% amplitudo awal.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan faktor eksentrisitas elips P; untuk batas ketat di koordinat x gunakan norma operator ||P||·||P⁻¹||.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan ke analisis waktu menetap (settling time) dan kajian kasus Bab 18. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan lintasan spiral stabil akan berhenti tepat di (0, 0) dalam waktu terhitung t_ε.</p>
  </details>
  <details>
  <summary><h3>C. Spiral tak stabil dan laju pelarian amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pertumbuhan amplitudo spiral saat α &gt; 0 dan membandingkan bentuknya saat t → −∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu penggandaan jari-jari dan perilaku kebalikan waktu pada spiral tak stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu penggandaan jari-jari t_2 = ln(2)/α saat α &gt; 0.</li>
    <li>Kesimetrian pembalikan waktu: mengganti t → −t mengubah spiral tak stabil menjadi spiral stabil dengan arah putaran terbalik.</li>
    <li>Contoh fisik: osilasi dengan redaman negatif pada penguat umpan balik tak stabil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk A dengan α &gt; 0, sistem waktu mundur s = −t memenuhi dx/ds = (−A)x yang memiliki eigen −α ∓ iβ (α &gt; 0 → −α &lt; 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung t_2 = ln(2)/α dan faktor pembesaran satu putaran e^{2πα/β}. Untuk mengetahui asal lintasan saat t → −∞, tinjau perilaku −A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M11 = [[0,5, −2], [2, 0,5]] (α = 0,5, β = 2), jari-jari berlipat dua setiap t_2 ≈ 1,3863 satuan waktu dan membesar e^{π/2} ≈ 4,8105 kali tiap satu putaran CCW. Latihan: tentukan waktu pelipatan tiga dan arah putaran saat t → −∞ untuk M3.</p>
  <h4>Batas Cakupan</h4><p>Model linier bertumbuh tanpa batas; saturasi fisik menjadi siklus batas (limit cycle) berada di ruang nonlinier (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan stabilitas waktu maju dan mundur pada Bab 15. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira pembalikan waktu t → −t mempertahankan arah putaran yang sama pada bidang fase.</p>
  </details>
  <details>
  <summary><h3>D. Fluktuasi jarak Euclidean pada spiral miring</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa jarak ||x(t)|| ke asal pada spiral stabil miring kadang bisa naik sesaat sebelum turun kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi d(||x||²)/dt = xᵀ(A + Aᵀ)x untuk mengenali zona kenaikan jarak sesaat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kuadratik laju perubahan jarak Euclidean: d(||x||²)/dt = 2xᵀAx = xᵀ(A + Aᵀ)x.</li>
    <li>Ciri matriks simetris S = (A + Aᵀ)/2: bila S punya nilai eigen positif meskipun α &lt; 0, jarak sempat membesar.</li>
    <li>Mengapa jarak kanonik ||P⁻¹x|| tetap menyusut monoton meski jarak Euclidean berosilasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk matriks non-normal A, nilai eigen dari bagian simetris S = (A + Aᵀ)/2 menentukan apakah ||x(t)|| menyusut monoton (S definit negatif) atau dapat membesar sementara (S indefinit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk S = (A + Aᵀ)/2. Hitung tr(S) = tr(A) = 2α dan det(S). Jika det(S) &lt; 0, ada sektor sudut tempat lintasan spiral stabil menjauh sesaat dari titik asal!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 = [[−1, −4], [1, −1]], S = [[−1, −1,5], [−1,5, −1]] memiliki det(S) = 1 − 2,25 = −1,25 &lt; 0, jadi pada titik [−1, 1]ᵀ diperoleh xᵀSx = −1 + 1,5 + 1,5 − 1 = +1 &gt; 0 (jarak sesaat membesar walau sistem spiral stabil!). Latihan: periksa apakah ||x(t)|| selalu turun monoton untuk M1 dan M16.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam mengenai pseudospektra dan pertumbuhan transien matriks berdimensi besar tidak masuk cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan anomali visual yang sering membingungkan pembaca saat menggambar spiral miring di Bab 9. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan sistem tak stabil hanya karena melihat satu potongan lintasan yang menjauhi lingkaran satuan pada kuadran tertentu.</p>
  </details>
  <details>
  <summary><h3>E. Kajian perbandingan tiga tingkat redaman</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan tiga nilai α berbeda pada frekuensi β tetap untuk melihat transisi dari pusat ke spiral longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih sketsa dan parameter rasio redaman ζ = −α/√(α² + β²) yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan parameter eigen kompleks dengan rasio redaman klasik ζ = −α/√(α² + β²).</li>
    <li>Perbandingan kuantitatif untuk α = 0 (pusat), α = −0,2β (spiral rapat), dan α = −β (spiral cepat).</li>
    <li>Tabel perputaran dan persentase sisa amplitudo per siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem orde dua y'' + 2ζω₀y' + ω₀²y = 0, eigen kompleksnya λ = −ζω₀ ± iω₀√(1 − ζ²), sehingga α/β = −ζ/√(1 − ζ²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi alami ω₀ = √(α² + β²) = √Δ dan rasio redaman ζ = −α/ω₀. Bandingkan nilai ρ_{2π} = exp(−2πζ/√(1 − ζ²)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ω₀ = √10 ≈ 3,1623 pada M14 ([[0, 1], [−10, −2]]), α = −1 dan β = 3 memberi ζ = 1/√10 ≈ 0,3162 dan ρ_{2π} = e^{−2π/3} ≈ 0,1232. Latihan: tentukan nilai α yang dibutuhkan bila ingin ζ = 0,1 dengan ω₀ = 5.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kasus teredam kurang (0 ≤ ζ &lt; 1); kasus redaman kritis ζ = 1 dan lebih ζ &gt; 1 ada di Bab 4 dan Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan aplikasi teknik mesin/listrik untuk soal cerita Bab 16. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ω₀ sama dengan bagian imajiner β, padahal β = ω₀√(1 − ζ²) selalu lebih kecil dari ω₀ saat ζ &gt; 0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Arah putaran lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada geometri orientasi gerak lintasan di sekitar titik keseimbangan agar pembaca tidak pernah salah menggambar arah panah pada pusat maupun spiral.</p>
  <details>
  <summary><h3>A. Uji laju sudut polar r²θ' = xy' − yx'</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus kecepatan sudut dari sistem koordinat Kartesius menuju polar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung θ' pada sembarang titik (x, y) dan membuktikan tanda θ' selalu tetap saat D &lt; 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dari x = r cos θ, y = r sin θ menjadi xy' − yx' = r²θ'.</li>
    <li>Ekspansi bentuk kuadratik xy' − yx' = cx² + (d − a)xy − by².</li>
    <li>Bukti diskriminan bentuk kuadratik: (d − a)² + 4bc = D = τ² − 4Δ &lt; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena bentuk kuadratik Q(x, y) = cx² + (d − a)xy − by² memiliki diskriminan persis sama dengan D = τ² − 4Δ, saat D &lt; 0 fungsi Q(x, y) bersifat definit positif (selalu CCW) atau definit negatif (selalu CW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan x' = ax + by dan y' = cx + dy ke dalam Q(x, y) = xy' − yx'. Periksa tanda koefisien c dan pastikan D &lt; 0 untuk menyimpulkan arah global.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 = [[−1, −4], [1, −1]], Q(x, y) = x² + 4y² &gt; 0 untuk semua (x, y) ≠ (0, 0), membuktikan kecepatan sudut selalu positif (CCW) di seluruh bidang. Latihan: tulis Q(x, y) untuk M6 = [[−0,5, 1], [−4,25, −1,5]] dan buktikan selalu negatif (CW).</p>
  <h4>Batas Cakupan</h4><p>Kecepatan sudut θ' pada elips tidak konstan (lebih cepat di dekat sumbu minor, lebih lambat di ujung sumbu mayor), meski tandanya konstan.</p>
  <h4>Keterkaitan</h4><p>Memformalkan metode uji cepat yang diperkenalkan pada Bab 1.F dan menjadi dasar Bab 7. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan sudut θ' konstan sepanjang lintasan elips hanya karena β konstan.</p>
  </details>
  <details>
  <summary><h3>B. Aturan satu titik uji pada sumbu koordinat</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan penentuan arah putaran hanya dengan mengevaluasi A di (1, 0) atau (0, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan tanda entri matriks pada sumbu positif x dan y dengan tanpa kesalahan kuadran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi di (1, 0) memberi (x', y') = (a, c): y' &gt; 0 ke atas (CCW), y' &lt; 0 ke bawah (CW).</li>
    <li>Evaluasi di (0, 1) memberi (x', y') = (b, d): x' &lt; 0 ke kiri (CCW), x' &gt; 0 ke kanan (CW).</li>
    <li>Hubungan wajib tanda b dan c saat D &lt; 0 (selalu berlawanan tanda: bc &lt; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Saat D &lt; 0, (a − d)² + 4bc &lt; 0 memaksa bc &lt; −(a − d)²/4 ≤ 0, sehingga b dan c pasti tak nol dan selalu berlawanan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca langsung entri pojok kiri bawah c = A₂₁ (atau kanan atas b = A₁₂). Jika c &gt; 0 (dan b &lt; 0), maka CCW; jika c &lt; 0 (dan b &gt; 0), maka CW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M5 = [[2, −5], [1, −2]], c = +1 &gt; 0 dan b = −5 &lt; 0 → CCW. Pada M14 = [[0, 1], [−10, −2]], c = −10 &lt; 0 dan b = +1 &gt; 0 → CW. Latihan: tentukan arah putaran sistem M12 dan M15 tanpa menghitung vektor eigen.</p>
  <h4>Batas Cakupan</h4><p>Uji satu entri b/c ini hanya berlaku bila sudah dipastikan D &lt; 0 (tidak ada akar real).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju prosedur tabel cepat pada Bab 7. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai c &gt; 0 otomatis berputar CCW untuk semua sistem termasuk simpul dan pelana.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan sudut maksimum dan minimum pada elips</h3></summary>
  <p><strong>Catatan:</strong> Menemukan sudut lintasan saat partikel berputar paling cepat dan paling lambat di sepanjang elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis rasio Q(x, y)/r² menggunakan nilai eigen dari matriks simetris terkait.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan θ'(θ) = [cx² + (d − a)xy − by²]/(x² + y²) sebagai kuosien Rayleigh.</li>
    <li>Matriks simetris rotasi R_rot = [[c, (d − a)/2], [(d − a)/2, −b]].</li>
    <li>Hubungan kecepatan sudut rata-rata geometrik √(det R_rot) = β.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen ekstrem dari matriks simetris R_rot memberi nilai θ'_maks dan θ'_min, dengan hasil kali θ'_maks · θ'_min = −bc − (d − a)²/4 = −D/4 = β².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk R_rot = [[c, (d − a)/2], [(d − a)/2, −b]]. Hitung nilai eigennya dari persamaan karakteristik μ² − (c − b)μ + β² = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 (a = −1, b = −4, c = 1, d = −1), R_rot = [[1, 0], [0, 4]] menghasilkan θ'_min = 1 rad/s (di sepanjang sumbu x) dan θ'_maks = 4 rad/s (di sepanjang sumbu y), dengan rata-rata geometrik √(1×4) = 2 = β! Latihan: hitung θ'_min dan θ'_maks untuk M15 = [[0, 1], [−5, −2]].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kuosien Rayleigh dua dimensi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara analitik mengapa kerapatan titik solusi numerik tampak berbeda di tiap sisi elips (Bab 9). Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai maksimum kecepatan sudut selalu terjadi di sumbu koordinat x atau y (hanya benar bila a = d).</p>
  </details>
  <details>
  <summary><h3>D. Perubahan arah putaran di bawah transformasi linier</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kapan perubahan koordinat x = T z mempertahankan atau membalik orientasi lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi arah putaran sistem baru B = T⁻¹AT menggunakan tanda determinan T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keserupaan matriks menjaga nilai eigen α ± iβ dan diskriminan D.</li>
    <li>Transformasi pencerminan (det T &lt; 0) membalik arah putaran CCW ↔ CW.</li>
    <li>Transformasi rotasi atau penskalaan positif (det T &gt; 0) melestarikan arah putaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika B = T⁻¹AT dengan det(T) ≠ 0, tanda arah putaran B sama dengan sgn(det T) × sgn(arah putaran A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung det(T). Bila det(T) &lt; 0, balik label CCW menjadi CW atau sebaliknya tanpa perlu menghitung ulang eigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencerminkan M1 (CCW) terhadap sumbu x memakai T = [[1, 0], [0, −1]] (det = −1) menghasilkan B = [[−0,5, 2], [−2, −0,5]] yang memiliki c = −2 &lt; 0 (CW). Latihan: uji hasil transformasi T = [[0, 1], [1, 0]] terhadap M5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi nonlinier atau koordinat melengkung.</p>
  <h4>Keterkaitan</h4><p>Memperkuat konsep det(P) pada Bab 3.C. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan basis selalu menjaga orientasi jarum jam potret fase.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca arah putaran dari bidang fase</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menentukan arah putaran, tanda c, dan tanda α hanya dari kurva lintasan gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan pembacaan balik (reverse engineering) tanda parameter matriks dari sketsa panah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan tanda τ dari panah menuju atau menjauhi asal.</li>
    <li>Menentukan tanda c dan b dari arah gerak saat memotong sumbu x positif dan sumbu y positif.</li>
    <li>Menentukan batas tanda a dan d dari kemiringan garis nol (nullcline).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap perpotongan dengan sumbu x (y = 0) memiliki kemiringan garis singgung dy/dx = c/a; dari sini tanda rasio a/c terbaca langsung pada grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lihat arah panah di sumbu x positif: ke atas berarti c &gt; 0, ke bawah berarti c &lt; 0. Periksa apakah panah miring ke kiri (a &lt; 0) atau ke kanan (a &gt; 0). Gunakan nilai a dan c untuk memprediksi kuadran tanda entri lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila di (1, 0) panah mengarah ke kiri-atas (x' &lt; 0, y' &gt; 0), maka a &lt; 0 dan c &gt; 0 (CCW). Jika di (0, 1) panah mengarah ke kiri-bawah (x' &lt; 0, y' &lt; 0), maka b &lt; 0 dan d &lt; 0, sehingga τ = a + d &lt; 0 (spiral stabil CCW). Latihan: tafsirkan tanda entri A jika di (1, 0) panah ke kanan-bawah dan di (0, 1) panah ke kanan-atas.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengidentifikasi tanda (kualitatif), bukan nilai numerik eksak entri matriks.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan aturan praktis matriks pada Bab 7. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan tanda a dari arah panah di kuadran I, bukan tepat di sumbu x positif tempat y = 0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Menentukan arah dari matriks</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan metode aljabar cepat untuk membaca orientasi rotasi, simetri, dan sifat elips langsung dari entri-entri matriks A tanpa menyelesaikan persamaan diferensial secara penuh.</p>
  <details>
  <summary><h3>A. Alur cepat klasifikasi tanda dari entri matriks A</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan diagram keputusan singkat berbasis jejak, determinan, diskriminan, dan entri c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan jenis titik sekaligus arah putarannya dalam kurang dari 30 detik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan hitung empat bilangan: τ = a + d, Δ = ad − bc, D = τ² − 4Δ, dan c = A₂₁.</li>
    <li>Verifikasi prasyarat D &lt; 0 sebelum membaca tanda c.</li>
    <li>Penandaan instan empat kategori spiral/pusat beserta arah CCW atau CW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Prosedur empat langkah menghasilkan label lengkap: (1) pusat vs spiral dari τ, (2) stabil vs tak stabil dari tanda τ, (3) arah rotasi dari tanda c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung τ, Δ, dan D. Jika D &lt; 0, tentukan arah dari sgn(c) (+1 CCW, −1 CW). Jika τ = 0 beri label pusat; jika τ &lt; 0 spiral stabil; jika τ &gt; 0 spiral tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk [[−3, −5], [2, 1]], τ = −2, Δ = −3 + 10 = 7, D = 4 − 28 = −24 &lt; 0, dan c = +2 &gt; 0 → spiral stabil berlawanan jarum jam (CCW). Latihan: klasifikasikan [[4, 5], [−4, −4]] dan [[1, 10], [−2, −5]].</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila D ≥ 0; untuk kasus D ≥ 0 gunakan klasifikasi simpul/pelana di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 6.B dan menjadi fondasi tabel ringkasan Bab 12. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan CCW dari c &gt; 0 sebelum mengecek apakah D = τ² − 4Δ benar-benar negatif.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh tanda diagonal a dan d pada kuadran putaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana nilai a dan d menggeser kemiringan lintasan di sepanjang sumbu koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi arah masuk/keluar lintasan tepat saat memotong sumbu x dan sumbu y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di sumbu x (y = 0): komponen horizontal x' = ax menentukan lintasan memotong masuk atau keluar.</li>
    <li>Di sumbu y (x = 0): komponen vertikal y' = dy menentukan arah gerakan di sumbu vertikal.</li>
    <li>Kasus a = d menghasilkan kemiringan seragam di sumbu-sumbu sejajar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada titik (x₀, 0) dengan x₀ &gt; 0, lintasan memotong ke arah sumbu y jika a &lt; 0 dan menjauh jika a &gt; 0. Pada (0, y₀) dengan y₀ &gt; 0, lintasan turun jika d &lt; 0 dan naik jika d &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel dua baris untuk titik (1, 0) → (a, c) dan titik (0, 1) → (b, d). Gunakan keempat tanda tersebut untuk menentukan arah panah di keempat perpotongan sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M5 = [[2, −5], [1, −2]], di (1, 0) vektornya (2, 1) (ke kanan-atas, menjauhi asal!) sedangkan di (0, 1) vektornya (−5, −2) (ke kiri-bawah, mendekati asal!). Hal ini tepat membentuk pusat elips miring CCW. Latihan: gambar panah sumbu untuk M12 = [[1, 2], [−5, −1]].</p>
  <h4>Batas Cakupan</h4><p>Untuk titik di dalam kuadran (x ≠ 0, y ≠ 0), vektor kecepatan adalah kombinasi kedua kolom A.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda matriks dengan metode gambar lintasan akurat di Bab 9. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pusat murni (τ = 0) harus selalu memotong sumbu x secara tegak lurus (hanya terjadi saat a = d = 0).</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi nullcline vertikal dan horizontal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan garis x' = 0 dan y' = 0 sebagai kerangka bantu menggambar kelengkungan spiral dan elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menemukan persamaan dua garis nullcline dan membaca arah panah tepat di sepanjang keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nullcline vertikal (V-nullcline): ax + by = 0, tempat lintasan selalu bergerak lurus ke atas atau ke bawah.</li>
    <li>Nullcline horizontal (H-nullcline): cx + dy = 0, tempat lintasan selalu bergerak lurus ke kiri atau ke kanan.</li>
    <li>Perpotongan kedua nullcline selalu di (0, 0) ketika Δ ≠ 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada V-nullcline berlaku dy/dx = ∞ (garis singgung vertikal); pada H-nullcline berlaku dy/dx = 0 (garis singgung horizontal). Urutan pemotongan nullcline oleh lintasan selalu selaras dengan arah putaran CCW/CW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan y = −(a/b)x untuk V-nullcline dan y = −(c/d)x untuk H-nullcline (bila b, d ≠ 0). Uji satu titik pada tiap sinar untuk menggambar panah tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M5 = [[2, −5], [1, −2]], V-nullcline adalah y = 0,4x (di x = 5, y = 2: y' = 5 − 4 = +1, naik vertikal) dan H-nullcline adalah y = 0,5x (di x = 2, y = 1: x' = 4 − 5 = −1, kiri horizontal). Latihan: gambar kedua nullcline untuk M16 = [[−0,2, −0,8], [0,5, −0,6]].</p>
  <h4>Batas Cakupan</h4><p>Bila a = 0 atau d = 0, salah satu nullcline berimpit dengan sumbu koordinat; bila b = 0 atau c = 0, eigen pasti real (bukan kasus D &lt; 0).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama saat membuat sketsa akurat bidang fase pada Bab 9. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara garis tempat x' = 0 (tangen vertikal) dan garis tempat y' = 0 (tangen horizontal).</p>
  </details>
  <details>
  <summary><h3>D. Hubungan invers dan transpos matriks dengan arah putaran</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana operasi aljabar Aᵀ dan A⁻¹ memengaruhi jenis titik dan orientasi putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi jenis titik serta arah rotasi sistem transpos x' = Aᵀx dan sistem invers x' = A⁻¹x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks transpos Aᵀ memiliki τ, Δ, dan D identik dengan A, tetapi menukar b ↔ c sehingga arah putaran terbalik.</li>
    <li>Matriks invers A⁻¹ memiliki nilai eigen 1/λ = (α ∓ iβ)/(α² + β²), sehingga mempertahankan tanda α (stabilitas) tetapi membalik arah putaran.</li>
    <li>Verifikasi tepat tanda A₂₁ pada A⁻¹ = (1/Δ)[[d, −b], [−c, a]]: karena Δ &gt; 0 untuk D &lt; 0, tanda entri kiri bawah adalah −c (arah putaran terbalik!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika A memiliki D &lt; 0 (sehingga Δ &gt; 0), maka baik Aᵀ maupun A⁻¹ tetap memiliki jenis stabilitas yang sama dengan A (stabil tetap stabil, pusat tetap pusat) tetapi keduanya memiliki arah putaran yang berlawanan dengan A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung b_baru dan c_baru setelah transpos atau invers. Periksa bahwa tanda entri kiri bawah berubah dari c menjadi b (pada Aᵀ, b berlawanan tanda dengan c) atau menjadi −c/Δ (pada A⁻¹).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 = [[−0,5, −2], [2, −0,5]] (spiral stabil CCW), M1ᵀ = [[−0,5, 2], [−2, −0,5]] menjadi spiral stabil CW, dan M1⁻¹ = (1/4,25)[[−0,5, 2], [−2, −0,5]] juga spiral stabil CW dengan λ = (−0,5 ± 2i)/4,25. Latihan: uji jenis titik dan arah putaran M4ᵀ dan M4⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada matriks 2×2 invertibel dengan D &lt; 0.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan pembaca memanipulasi matriks dalam soal uji konsep Bab 13. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menebak bahwa A⁻¹ memiliki stabilitas berlawanan dengan A (keliru, kebalikan stabilitas terjadi pada −A, bukan A⁻¹).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi konsistensi aljabar dan geometri</h3></summary>
  <p><strong>Catatan:</strong> Merancang daftar periksa silang antara nilai eigen, entri matriks, dan gambar arah putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi ketidakkonsistenan antara hasil hitung aljabar dan sketsa medan vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: jumlah nilai eigen sama dengan τ = a + d.</li>
    <li>Cek 2: hasil kali nilai eigen α² + β² sama dengan Δ = ad − bc.</li>
    <li>Cek 3: sgn(c) sama dengan sgn(det([q, p])) dan sesuai tanda panah di (1, 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga identitas invariansi menjadi jaring pengaman wajib: 2α = τ, α² + β² = Δ, dan β² = −D/4 = |bc| − (a − d)²/4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menggambar atau menutup solusi, cocokkan ketiganya satu per satu. Apabila salah satu gagal, telusuri ulang tanda −b atau perkalian silang ad − bc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila seseorang mengklaim M14 = [[0, 1], [−10, −2]] memiliki λ = −1 ± 3i dan berputar CCW, Cek 3 langsung menolak klaim tersebut karena c = −10 &lt; 0 (wajib CW). Cek 1 (2(−1) = −2) dan Cek 2 (1 + 9 = 10) lulus. Latihan: periksa klaim untuk M16 dengan λ = −0,4 ± 0,6i dan arah CW.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji konsistensi internal parameter 2×2; tidak mendeteksi salah baca pemodelan dari soal cerita.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menjadi gerbang menuju analisis sumbu utama elips di Bab 8. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar lintasan tanpa melakukan cek hasil kali α² + β² = Δ.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Sumbu utama sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah geometri elips pada sistem pusat dan spiral miring: cara menemukan arah sumbu mayor/minor, rasio panjang sumbu, serta sudut kemiringan terhadap sumbu Kartesius.</p>
  <details>
  <summary><h3>A. Persamaan elips invariansi dari bentuk kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi solusi pusat (τ = 0, Δ &gt; 0) menjadi persamaan elips implisit Ax² + Bxy + Cy² = K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan kurva level elips untuk sembarang matriks pusat 2×2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk A = [[a, b], [c, −a]] dengan Δ = −a² − bc &gt; 0, sistem bersifat Hamiltonian.</li>
    <li>Fungsi Hamilton / integral pertama H(x, y) = (c/2)x² − axy − (b/2)y².</li>
    <li>Bentuk positif definit bila c &gt; 0 (atau −H bila c &lt; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Memeriksa turunan total: dH/dt = (cx − ay)x' + (−ax − by)y' = (cx − ay)(ax + by) + (−ax − by)(cx − ay) = 0 secara identik untuk semua x, y ∈ R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan langsung koefisien dari A = [[a, b], [c, −a]]: tulis Q(x, y) = cx² − 2axy − by² = K (pastikan tanda dipilih agar koefisien x² dan y² positif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M5 = [[2, −5], [1, −2]], diperoleh Q(x, y) = x² − 4xy + 5y² = K. Pada titik (1, 0), K = 1 sehingga elips melalui (1, 0) memenuhi x² − 4xy + 5y² = 1. Latihan: tulis persamaan elips M12 = [[1, 2], [−5, −1]] yang melalui titik (0, 1).</p>
  <h4>Batas Cakupan</h4><p>Integral pertama kuadratik murni seperti ini hanya berlaku untuk pusat (τ = 0); untuk spiral (τ ≠ 0), nilai Q(x, y) meluruh atau tumbuh mengikuti faktor e^{2αt}.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 4.C dan menjadi input utama untuk mencari sumbu utama elips di subbab 8.B. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.4).</p>
  <h4>Kesalahan umum</h4><p>Salah tanda suku silang −2axy sehingga dH/dt tidak sama dengan nol.</p>
  </details>
  <details>
  <summary><h3>B. Diagonalisasi matriks bentuk kuadratik untuk sumbu utama</h3></summary>
  <p><strong>Catatan:</strong> Menentukan arah sumbu mayor dan minor elips melalui nilai eigen matriks simetris bentuk kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung sudut kemiringan φ dan rasio sumbu mayor/minor elips dari matriks simetris M_Q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan Q(x, y) = xᵀ M_Q x dengan M_Q = [[c, −a], [−a, −b]] (simetris).</li>
    <li>Nilai eigen μ₁ ≤ μ₂ positif dari M_Q menentukan setengah sumbu: sumbu mayor sejajar vektor eigen μ₁.</li>
    <li>Rasio panjang sumbu mayor terhadap minor adalah √(μ₂/μ₁).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena elips didefinisikan oleh μ₁u² + μ₂v² = K, panjang setengah sumbu adalah √(K/μ₁) (mayor, milik eigen terkecil) dan √(K/μ₂) (minor, milik eigen terbesar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun M_Q = [[c, −a], [−a, −b]] (dengan c &gt; 0). Selesaikan μ² − (c − b)μ + Δ = 0. Hitung sudut kemiringan sumbu mayor memakai tan(2φ) = −2a / (c + b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M5 (a = 2, b = −5, c = 1), M_Q = [[1, −2], [−2, 5]]. Karakteristiknya μ² − 6μ + 1 = 0 memberi μ = 3 ± 2√2 (μ₁ ≈ 0,1716 dan μ₂ ≈ 5,8284). Rasio sumbu mayor:minor adalah √(μ₂/μ₁) = (√2 + 1) / (√2 − 1) = 3 + 2√2 ≈ 5,8284! Sumbu mayor sangat lonjong dengan sudut tan(2φ) = −4/(1 − 5) = +1 → φ = 22,5°. Latihan: cari sudut dan rasio sumbu untuk M12.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas sumbu utama elips 2D; elipsoid berdimensi tinggi tidak masuk lingkup.</p>
  <h4>Keterkaitan</h4><p>Menjawab kebingungan umum dari Bab 3.A tentang beda antara vektor (p, q) dan sumbu utama elips. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sumbu mayor sejajar dengan nilai eigen terbesar μ₂, padahal di persamaan μ₁u² + μ₂v² = K justru μ₁ terkecil yang memberi sumbu terpanjang.</p>
  </details>
  <details>
  <summary><h3>C. Sumbu utama untuk spiral miring melalui bentuk kanonik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan bentuk elips sesaat yang mengembang atau menyusut pada sistem spiral (τ ≠ 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun matriks kuadratik Q_s(x) = xᵀ (P⁻¹)ᵀ P⁻¹ x yang mendefinisikan selubung elips spiral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi P = [q, p] memetakan lingkaran r² = y₁² + y₂² menjadi elips xᵀ (P⁻¹)ᵀ P⁻¹ x = r².</li>
    <li>Pengaruh penskalaan r(t) = r₀e^{αt}: bentuk dan orientasi sumbu elips tetap identik sepanjang waktu, hanya ukurannya membesar/menyusut.</li>
    <li>Matriks simetris H = (PPᵀ)⁻¹ menentukan sumbu utama elips selubung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem spiral, fungsi Lyapunov kuadratik V(x) = xᵀ (P⁻¹)ᵀ P⁻¹ x memenuhi dV/dt = 2αV secara eksak, sehingga kurva level V(x) = konstanta dipotong lintasan dari luar ke dalam (α &lt; 0) pada sudut yang seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P = [q, p], bentuk G = PPᵀ = qqᵀ + ppᵀ, lalu cari eigen dari G: vektor eigen terbesar G adalah sumbu mayor elips selubung (tidak perlu menginvers matriks!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 = [[−1, −4], [1, −1]], P = [[2, 0], [0, 1]] sehingga G = [[4, 0], [0, 1]]. Sumbu mayor mendatar (sepanjang sumbu x) dan sumbu minor tegak (sepanjang sumbu y) dengan rasio panjang 2:1. Latihan: hitung matriks G dan arah sumbu mayor elips selubung untuk M16 = [[−0,2, −0,8], [0,5, −0,6]].</p>
  <h4>Batas Cakupan</h4><p>Pemilihan vektor eigen v dengan skala kompleks e^{iγ} tidak mengubah matriks G karena ppᵀ + qqᵀ = Re(v v*). Ini sifat invarian fundamental.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara rigor bagaimana menggambar lilitan spiral eliptis di Bab 9 dan kajian kasus Bab 18. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio sumbu elips spiral berubah-ubah terhadap waktu t.</p>
  </details>
  <details>
  <summary><h3>D. Menguji keortogonalan dan sifat lingkaran murni</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan lintasan pusat berupa lingkaran sejati atau spiral logaritmik simetris sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali syarat tepat pada entri matriks A agar lintasan bebas lonjong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat lingkaran/spiral logaritmik murni: a = d dan b = −c.</li>
    <li>Dalam kasus ini, A = αI + βJ sehingga P = I dan G = I.</li>
    <li>Tampilan visual: jarak ||x(t)|| selalu turun atau naik secara eksponensial murni.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks real 2×2 dengan D &lt; 0 menghasilkan lintasan simetris bulat (lingkaran atau spiral murni) jika dan hanya jika A + Aᵀ = 2αI, yakni a = d dan b + c = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua kesamaan: apakah a = d dan apakah b = −c. Jika keduanya benar, tidak perlu menghitung matriks G atau sudut miring φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: M1 = [[−0,5, −2], [2, −0,5]], M2 = [[0, −3], [3, 0]], dan M10 = [[−1, 3], [−3, −1]] semuanya melingkar murni karena a = d dan b = −c. Sebaliknya, M4 = [[−1, −4], [1, −1]] meski a = d namun b = −4 ≠ −1 sehingga menjadi elips 2:1. Latihan: uji apakah [[2, −7], [7, 2]] menghasilkan spiral bulat murni.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji kebulatan dalam koordinat Kartesius ortogonal standar.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan sketsa pada soal-soal lingkaran dan spiral simetris Bab 14–15. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.4).</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat a = d saja sudah cukup menjamin spiral murni tanpa memeriksa b = −c.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun peta sumbu utama dibandingkan kasus eigen real</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran sumbu utama elips (kompleks) dengan garis vektor eigen invariant (real).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan secara tajam mengapa lintasan pada eigen kompleks selalu memotong sumbu utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada simpul/pelana (D &gt; 0), vektor eigen adalah lintasan garis lurus yang tidak pernah dipotong lintasan lain.</li>
    <li>Pada pusat/spiral (D &lt; 0), tidak ada garis lurus invariant real; sumbu utama elips selalu dipotong lintasan secara transversal.</li>
    <li>Kegunaan praktis kedua objek dalam sketsa bidang fase.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Subruang invariant real berdimensi 1 ada bila dan hanya bila D ≥ 0. Pada D &lt; 0, seluruh bidang fase R² merupakan satu subruang invariant tak tereduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan dua kolom: saat D &gt; 0 cari garis invariant v₁, v₂; saat D &lt; 0 cari sumbu mayor/minor G serta kedua nullcline.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M7 (pelana, D = 16 &gt; 0) garis y = x dan y = −x tidak pernah dilintasi kurva lain; pada M5 (pusat, D = −4 &lt; 0) sumbu mayor bersudut 22,5° justru memotong tegak lurus setiap elips orbit. Latihan: bandingkan struktur sumbu antara M8 dan M4.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem linier planar homogen.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk perbandingan menyeluruh di Bab 10. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.4).</p>
  <h4>Kesalahan umum</h4><p>Menggambar lintasan spiral menyinggung sumbu mayor seolah sumbu mayor adalah vektor eigen real.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Menggambar lintasan bidang fase</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan protokol praktis menggambar potret fase sistem eigen kompleks dengan presisi tinggi memakai tangan maupun panduan titik potong terukur.</p>
  <details>
  <summary><h3>A. Protokol lima langkah sketsa potret fase akurat</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan alur kerja standar untuk menggambar pusat atau spiral miring dari matriks A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan lima langkah terstruktur sehingga proporsi elips, arah panah, dan kerapatan spiral sesuai analitik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Hitung τ, Δ, D, α, β dan pastikan jenis titik.</li>
    <li>Langkah 2: Tentukan arah putaran (CCW/CW) dari tanda c.</li>
    <li>Langkah 3: Gambar nullcline vertikal (x' = 0) dan horizontal (y' = 0) sebagai pemandu sudut potong.</li>
    <li>Langkah 4: Tentukan sumbu mayor/minor (G = PPᵀ atau M_Q) dan rasio sumbu.</li>
    <li>Langkah 5: Plot lintasan dan tandai faktor penyusutan ρ_{2π} = exp(2πα/β).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap potret fase yang akurat memenuhi tiga cek visual: (1) tangen vertikal tepat di V-nullcline, (2) tangen horizontal tepat di H-nullcline, (3) rasio jarak dua potong sumbu sama dengan ρ_{2π}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti urutan langkah 1–5 tanpa melompati nullcline; gunakan garis putus-putus tipis untuk nullcline dan sumbu mayor/minor, lalu garis penuh berpanah untuk lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk M4 = [[−1, −4], [1, −1]], V-nullcline adalah y = −0,25x, H-nullcline adalah y = x, sumbu mayor di sumbu x (rasio 2:1), arah CCW, dan faktor satu putaran ρ_{2π} = e^{−π} ≈ 0,0432 (sangat rapat ke asal). Latihan: jalankan kelima langkah untuk M16.</p>
  <h4>Batas Cakupan</h4><p>Difokuskan pada sketsa kualitatif-terukur dengan tangan, bukan pemrograman plotting komputer.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh alat dari Bab 3, 5, 6, 7, dan 8 menjadi keterampilan gambar utuh. Sumber: Strogatz (2018, §6.1).</p>
  <h4>Kesalahan umum</h4><p>Menggambar spiral berbentuk lingkaran sempurna untuk matriks miring yang rasio sumbunya 2:1 atau lebih besar.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan titik potong sumbu dan kemiringan tangen</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan titik potong pada sumbu x dan y untuk mengunci bentuk elips secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kemiringan garis singgung dy/dx di sumbu koordinat dan di titik potong nullcline.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di sumbu x (y = 0): dy/dx = c/a.</li>
    <li>Di sumbu y (x = 0): dy/dx = d/b.</li>
    <li>Peralihan kemiringan yang mulus melewati empat sektor yang dipisahkan nullcline.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Slope field pada sistem planar ditentukan oleh dy/dx = (cx + dy)/(ax + by). Garis lurus melalui asal adalah isoklin (garis bergradien sama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan (1, 0) dan (0, 1) ke rumus dy/dx untuk menggambar segmen garis singgung pendek. Gambar juga segmen vertikal di V-nullcline dan horizontal di H-nullcline.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M5 = [[2, −5], [1, −2]], di sumbu x kemiringannya c/a = 1/2 = 0,5; di sumbu y kemiringannya d/b = (−2)/(−5) = 0,4. Kedua kemiringan positif hampir sejajar membentuk elips miring tipis di kuadran I dan III! Latihan: hitung kemiringan di sumbu x dan y untuk M14 = [[0, 1], [−10, −2]].</p>
  <h4>Batas Cakupan</h4><p>Hindari pembagian nol saat a = 0 (tangen vertikal di sumbu x) atau b = 0 (tangen horizontal di sumbu y).</p>
  <h4>Keterkaitan</h4><p>Memastikan keakuratan bentuk lokal lintasan sebelum dirangkai menjadi kurva utuh. Sumber: Strogatz (2018, §6.1).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada rasio c/a dan d/b sehingga kurva melengkung berlawanan arah di kuadran II dan IV.</p>
  </details>
  <details>
  <summary><h3>C. Memilih skala tampilan agar lilitan spiral terbaca</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan garis di dekat titik asal pada spiral yang sangat rapat atau sangat cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih rasio jendela sumbu (x, y) dan titik awal r₀ agar satu sampai dua putaran terlihat jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada spiral sangat cepat (ρ_{2π} &lt; 0,05), mulai plot dari lingkaran luar agar satu putaran penuh masih terlihat.</li>
    <li>Pada elips lonjong (rasio sumbu &gt; 3:1), gunakan aspek rasio 1:1 untuk mempertahankan sudut sebenarnya.</li>
    <li>Memilih beberapa syarat awal terdistribusi simetris (misal (r₀, 0) dan (−r₀, 0)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Satu putaran spiral dari titik r₀ menghasilkan jejak antara ρ_{2π}r₀ dan r₀. Bila ρ_{2π} terlalu kecil, bagian dalam putaran tampak menyatu dengan asal pada resolusi kertas biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ρ_{2π} dan rasio sumbu dari G. Pilih kotak batas [−L, L] × [−L, L] dengan L cukup besar agar elips luar muat tanpa terpotong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M16 (ρ_{2π} = 0,0152), jika memulai dari jarak 1,0 satuan maka setelah satu putaran jaraknya tinggal 0,015 satuan (nyaris di titik asal); cukup gambar satu putaran dari 10 satuan atau tampilkan setengah putaran ρ_π = e^{−2π/3} ≈ 0,1232 agar lintasan jelas terbaca. Latihan: rancang skala tampilan ideal untuk M1.</p>
  <h4>Batas Cakupan</h4><p>Tips presentasi visual untuk cetak e-book dan papan tulis.</p>
  <h4>Keterkaitan</h4><p>Membantu penulisan kajian kasus akhir pada Bab 18. Sumber: Strogatz (2018, §6.1).</p>
  <h4>Kesalahan umum</h4><p>Mengubah skala sumbu x dan y secara tak sebanding sehingga lingkaran terlihat seperti elips atau sudut putar terdistorsi.</p>
  </details>
  <details>
  <summary><h3>D. Memanfaatkan simetri pusat terhadap titik asal</h3></summary>
  <p><strong>Catatan:</strong> Memakai sifat linearitas A(−x) = −Ax untuk menggandakan jumlah lintasan sketsa secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencerminkan satu kurva solusi melalui titik asal (x, y) → (−x, −y) dengan panah yang tetap konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika x(t) adalah solusi, maka −x(t) juga solusi sistem homogen linier.</li>
    <li>Pada spiral, pencerminan titik awal memberi spiral kembar yang berjalin rapi tanpa pernah berpotongan.</li>
    <li>Sifat ketakberpotongan (keunikan Picard-Lindelöf) sebagai uji validasi sketsa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan lintasan sistem linier otonom simetris penuh terhadap inversi titik asal x ↦ −x, dan dua lintasan berbeda tidak boleh saling memotong di titik mana pun selain (0, 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar satu lintasan lengkap dari (r₀, 0). Cerminkan setiap titiknya menjadi (−x, −y) dengan mempertahankan arah maju parameter t (stabil tetap masuk, tak stabil tetap keluar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M2 (pusat lingkaran) dan M5 (pusat elips), mencerminkan setengah orbit bagian atas ke bawah langsung melengkapi seluruh elips tertutup. Latihan: periksa apakah lintasan spiral dari (1, 0) dan (−1, 0) pada M1 pernah bertemu di titik selain asal.</p>
  <h4>Batas Cakupan</h4><p>Simetri x ↦ −x berlaku untuk semua sistem linier homogen, tetapi hilang jika ada suku konstan/tak homogen atau nonlinier genap.</p>
  <h4>Keterkaitan</h4><p>Memastikan gambar bidang fase pada Bab 14–16 bebas persilangan lintasan. Sumber: Strogatz (2018, §6.1).</p>
  <h4>Kesalahan umum</h4><p>Menggambar dua lengan spiral dari (1, 0) dan (−1, 0) yang saling bersilangan akibat ketidakrapian skala.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca ulang kesalahan gambar sketsa</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis potret fase yang salah gambar memakai empat kriteria pemeriksaan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi kesalahan orientasi panah, titik tangen nullcline, dan persilangan lintasan pada sketsa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit 1: Apakah panah di sumbu x dan y sesuai tanda a, b, c, d?</li>
    <li>Audit 2: Apakah garis singgung vertikal dan horizontal tepat berada di nullcline?</li>
    <li>Audit 3: Apakah semua lintasan spiral tidak saling berpotongan dan memiliki arah putaran tunggal?</li>
    <li>Audit 4: Apakah stabilitas (masuk/keluar) sesuai tanda jejak τ?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap kesalahan konsep pada matriks selalu meninggalkan jejak visual spesifik pada salah satu dari empat audit tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau sebuah sketsa fase beserta matriks A-nya. Tandai lokasi pertama tempat panah atau kemiringan berlawanan dengan nilai Ax, lalu perbaiki sketsanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah gambar untuk M14 = [[0, 1], [−10, −2]] menunjukkan lintasan masuk ke asal tetapi berputar CCW, Audit 1 langsung menolak karena di (1, 0), y' = −10 &lt; 0 (wajib CW), dan di (0, 1), x' = +1 &gt; 0 (ke kanan). Latihan: temukan dan perbaiki tiga cacat sketsa hipotesis untuk M3.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis visual potret fase 2D linier.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan memberi kepekaan analitik bagi perbandingan jenis titik di Bab 10. Sumber: Strogatz (2018, §6.1).</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa apakah gambar 'tampak seperti spiral' tanpa menguji kecocokan panah pada sumbu-sumbu koordinat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Membandingkan jenis titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara berdampingan perilaku geometrik, spektral, dan fisis antara simpul, pelana, pusat, dan spiral saat parameter matriks digeser secara kontinu.</p>
  <details>
  <summary><h3>A. Perbandingan langsung pusat versus spiral stabil</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kesamaan frekuensi rotasi dan perbedaan sifat asimptotik antara τ = 0 dan τ &lt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana redaman sangat kecil α = −ε mengubah orbit tertutup menjadi spiral rapat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan: sama-sama memiliki D &lt; 0, arah rotasi seragam, dan tidak punya subruang invariant real.</li>
    <li>Perbedaan: pusat menjaga integral energi H(x, y) konstan, sedangkan spiral stabil meluruhkannya ke nol.</li>
    <li>Kerapuhan struktural titik pusat terhadap gangguan parameter sekecil apa pun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Menambahkan matriks diagonal −εI (ε &gt; 0) pada matriks pusat A₀ menggeser eigen dari ±iβ menjadi −ε ± iβ, sehingga seluruh orbit tertutup langsung terbuka menjadi spiral stabil rapat (Hirsch, Smale, &amp; Devaney, 2013, §4.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai τ, Δ, dan fungsi energi Q(x, y). Evaluasi dQ/dt: bernilai 0 pada pusat dan bernilai negatif pada spiral stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan M2 = [[0, −3], [3, 0]] (pusat, T = 2π/3) dengan M10 = [[−1, 3], [−3, −1]] (spiral stabil, T = 2π/3, namun jari-jari menyusut menjadi 12,3% per siklus). Latihan: amati transisi A(ε) = [[ε, −2], [2, ε]] untuk ε = −0,1, 0, dan +0,1.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan bifokasi Hopf pada sistem nonlinier saat τ melewati nol berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan mengapa titik pusat jarang muncul sempurna di dunia nyata tanpa hukum kekekalan. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap spiral sangat rapat secara praktis identik dengan pusat dalam jangka panjang t → ∞.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan spiral versus simpul stabil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan transisi dari gerak berosilasi ke gerak monoton saat diskriminan melewati D = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan respon fisis teredam kurang (spiral) versus teredam lebih (simpul) pada batas kritis D = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada spiral stabil (τ² &lt; 4Δ), komponen x(t) dan y(t) melintasi nol tak hingga kali.</li>
    <li>Pada simpul stabil (τ² &gt; 4Δ), setiap komponen melintasi nol paling banyak satu kali.</li>
    <li>Pada batas kritis D = 0, terjadi transisi paling cepat menuju keseimbangan tanpa osilasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Perhatikan osilator y'' + cy' + ky = 0 dengan matriks [[0, 1], [−k, −c]]: τ = −c, Δ = k, sehingga D = c² − 4k. Redaman kurang (c &lt; 2√k) adalah spiral stabil; redaman lebih (c &gt; 2√k) adalah simpul stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan k &gt; 0 lalu variasikan redaman c melewati nilai kritis c_k = 2√k. Hitung waktu peluruhan dan banyaknya perpotongan sumbu nol pada tiap kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk k = 9, c_k = 6. Saat c = 4 (spiral stabil, λ = −2 ± √5·i) solusi berosilasi menuju 0; saat c = 6 (simpul degenerasi, λ = −3 kembar) dan c = 10 (simpul stabil, λ = −1, −9) solusi turun tanpa berosilasi. Latihan: cari c_k untuk k = 16 dan klasifikasikan c = 6, 8, dan 10.</p>
  <h4>Batas Cakupan</h4><p>Analisis sistem orde dua dengan gaya luar dibahas terpisah pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik batas parabola τ² = 4Δ pada peta Bab 11. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap memperbesar redaman terus-menerus mempercepat sistem kembali ke nol (padahal akar lambat pada overdamped justru melambatkan konvergensi!).</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan pelana terhadap simpul dan spiral</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan mendasar antara determinan negatif (pelana) dan determinan positif (simpul/pusat/spiral).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan geometri hiperbolik pelana dari lintasan konvergen/divergen eliptik dan radial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelana selalu memiliki Δ &lt; 0, otomatis D &gt; 0 dan satu eigen negatif plus satu positif.</li>
    <li>Tidak ada titik pelana yang stabil; hanya dua lintasan separatriks yang menuju asal.</li>
    <li>Perubahan arah putaran kuadran pada pelana berbeda dari orientasi tunggal spiral.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan titik awal yang menuju asal pada pelana hanya berupa garis satu dimensi (berukuran nol di R²), sedangkan pada sink dan spiral stabil seluruh bidang R² menuju asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda Δ terlebih dahulu. Bila Δ &lt; 0, langsung kategorikan pelana tanpa perlu menghitung diskriminan D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: M7 = [[1, 2], [2, 1]] (Δ = −3) menarik lintasan sepanjang y = −x tetapi melempar semua lintasan lain sepanjang y = x; berbanding terbalik dengan M9 = [[3, 1], [1, 3]] (Δ = +8) yang menolak ke segala arah. Latihan: bandingkan nasib titik awal (1, 0) pada M7 dan M8.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem linier homogen 2D.</p>
  <h4>Keterkaitan</h4><p>Menegaskan garis Δ = 0 sebagai batas paling tajam di bidang (τ, Δ) Bab 11. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa pada pelana nilai jejak τ bisa negatif, nol, maupun positif tanpa mengubah sifat ketidakstabilan pelana.</p>
  </details>
  <details>
  <summary><h3>D. Studi keluarga matriks satu parameter A(μ)</h3></summary>
  <p><strong>Catatan:</strong> Melacak perubahan jenis titik secara berurutan saat satu parameter tunggal μ digeser dari −∞ ke +∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan seluruh nilai ambang (bifokasi linier) tempat jenis titik berubah kategori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva parametrik (τ(μ), Δ(μ)) di bidang jejak-determinan.</li>
    <li>Menentukan akar-akar persamaan Δ(μ) = 0, τ(μ) = 0, dan D(μ) = τ(μ)² − 4Δ(μ) = 0.</li>
    <li>Membuat garis bilangan klasifikasi untuk semua selang μ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap perubahan jenis titik keseimbangan pada keluarga A(μ) terjadi tepat ketika kurva (τ(μ), Δ(μ)) memotong sumbu Δ = 0, sumbu τ = 0 (dengan Δ &gt; 0), atau parabola D = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspresikan τ(μ), Δ(μ), dan D(μ) dalam fungsi μ. Selesaikan ketiga persamaan batas = 0, urutkan akarnya, lalu uji satu titik di setiap selang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A(μ) = [[μ, −1], [1, −2]], diperoleh τ = μ − 2, Δ = −2μ + 1, dan D = (μ − 2)² − 4(1 − 2μ) = μ² + 4μ = μ(μ + 4). Ambang batasnya di μ = −4 (D = 0), μ = 0 (D = 0), μ = 0,5 (Δ = 0), dan μ = 2 (τ = 0, tidak relevan karena Δ &lt; 0!). Jadi: μ &lt; −4 simpul stabil; −4 &lt; μ &lt; 0 spiral stabil; 0 &lt; μ &lt; 0,5 simpul stabil; μ &gt; 0,5 pelana. Latihan: klasifikasikan A(μ) = [[μ, 1], [−4, μ]].</p>
  <h4>Batas Cakupan</h4><p>Keluarga linier berdimensi dua; analisis bifurkasi nonlinier lengkap berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan parametrik komprehensif pada Bab 11 dan Bab 14–15. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Langsung menyatakan terjadi pusat saat τ(μ) = 0 tanpa mengecek apakah Δ(μ) &gt; 0 pada nilai μ tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman indikator pembeda kualitatif dan spektral</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan cepat empat pilar pembeda untuk ujian dan pemodelan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencocokkan jenis titik, sifat eigen, perilaku limit t → ∞, dan bentuk kurva dalam satu kerangka mental.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikator 1: tanda Δ memisahkan pelana dari non-pelana.</li>
    <li>Indikator 2: tanda D memisahkan eigen real (tanpa rotasi) dari eigen kompleks (berotasi).</li>
    <li>Indikator 3: tanda τ memisahkan stabil (sink/spiral stabil), netral (pusat), dan tak stabil (source/spiral tak stabil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel logika pembeda bersifat partisi lengkap (mutual eksklusif dan kolektif menyeluruh) atas semua matriks A ∈ R^{2×2} dengan Δ ≠ 0 dan D ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon biner 3 pertanyaan: (1) Apakah Δ &lt; 0? (2) Apakah D &lt; 0? (3) Apa tanda τ?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji M1 = [[−0,5, −2], [2, −0,5]]: Δ = 4,25 &gt; 0 → D = −16 &lt; 0 → τ = −1 &lt; 0 ⇒ spiral stabil. Uji M7 = [[1, 2], [2, 1]]: Δ = −3 &lt; 0 ⇒ pelana. Latihan: klasifikasikan enam matriks acak dalam satu menit menggunakan pohon biner.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kasus garis batas Δ = 0 dan D = 0 yang telah diulas pada Bab 4.E.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke geometri bidang (τ, Δ) di Bab 11. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.2).</p>
  <h4>Kesalahan umum</h4><p>Menghafal daftar kasus terpisah tanpa memanfaatkan hierarki Δ → D → τ.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Klasifikasi dari jejak dan determinan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara visual dan analitik diagram jejak-determinan (bidang Poincaré / τ-Δ) yang merangkum seluruh sistem linier planar dalam satu peta tunggal.</p>
  <details>
  <summary><h3>A. Konstruksi bidang (τ, Δ) dan parabola diskriminan</h3></summary>
  <p><strong>Catatan:</strong> Menggambar sumbu horizontal τ, sumbu vertikal Δ, dan kurva batas Δ = τ²/4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melokalisasi wilayah semua jenis titik pada bidang (τ, Δ) dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setengah bidang bawah (Δ &lt; 0): wilayah titik pelana (saddle).</li>
    <li>Di atas parabola (Δ &gt; τ²/4) sebelah kiri (τ &lt; 0): spiral stabil; sebelah kanan (τ &gt; 0): spiral tak stabil.</li>
    <li>Sumbu vertikal positif (τ = 0, Δ &gt; 0): titik pusat (center).</li>
    <li>Di antara sumbu τ dan parabola (0 &lt; Δ &lt; τ²/4): simpul stabil (τ &lt; 0) dan simpul tak stabil (τ &gt; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena persamaan karakteristik λ² − τλ + Δ = 0 hanya bergantung pada dua skalar τ dan Δ, peta bidang (τ, Δ) memuat seluruh informasi topologis sistem linier 2×2 (Strogatz, 2018, §5.2; Boyce, DiPrima, &amp; Meade, 2017, §9.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot sumbu τ (datar) dan Δ (tegak). Gambar parabola Δ = τ²/4 yang membuka ke atas melalui (0, 0). Beri label keenam wilayah utama dan tiga kurva batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik (τ, Δ) = (−2, 5) milik M4 berada di kuadran II jauh di atas parabola (5 &gt; (−2)²/4 = 1) sehingga pasti spiral stabil. Titik (6, 8) milik M9 berada di kuadran I di bawah parabola (8 &lt; 36/4 = 9) sehingga pasti simpul tak stabil. Latihan: plot posisi titik M1, M2, M3, M5, M7, M8, dan M13 di bidang (τ, Δ).</p>
  <h4>Batas Cakupan</h4><p>Diagram (τ, Δ) tidak mencatat arah putaran (CCW vs CW) karena informasi tanda entri c telah hilang dalam τ dan Δ.</p>
  <h4>Keterkaitan</h4><p>Menyatukan semua pembahasan Bab 4 dan Bab 10 menjadi satu representasi visual. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi sumbu dengan meletakkan Δ pada sumbu datar dan τ pada sumbu tegak sehingga bentuk parabola terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Analisis sifat struktural wilayah dan batas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan wilayah stabil struktural (terbuka) dari kurva batas rapuh (berukuran nol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai apakah suatu sistem tetap mempertahankan jenis titiknya saat entri matriks sedikit terganggu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima wilayah terbuka (pelana, simpul stabil/tak stabil, spiral stabil/tak stabil) bersifat kokoh terhadap gangguan kecil.</li>
    <li>Tiga batas (τ = 0 dengan Δ &gt; 0, Δ = 0, dan parabola Δ = τ²/4) bersifat rapuh.</li>
    <li>Konsekuensi praktis bagi pengukuran parameter laboratorium dan pemodelan teknik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Suatu titik (τ₀, Δ₀) disebut kokoh secara jenis jika terdapat lingkungan terbuka B_ε(τ₀, Δ₀) yang seluruhnya berada di dalam wilayah tipe yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak dari (τ₀, Δ₀) ke batas terdekat. Jika positif, sistem kokoh untuk gangguan parameter di bawah toleransi tersebut; jika nol, sistem berada pada titik transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: M1 (−1, 4,25) kokoh sebagai spiral stabil karena jauh di atas parabola (0,25) dan jauh di kiri sumbu τ = 0. Sebaliknya, M2 (0, 9) sangat rapuh karena gangguan sekecil +0,001 pada τ langsung mengubahnya menjadi spiral tak stabil. Latihan: ukur margin gangguan Δ agar M8 (−4, 3) tidak berubah menjadi spiral stabil.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan struktural umum sistem dinamis berada di Buku 21–22.</p>
  <h4>Keterkaitan</h4><p>Memberi pemahaman penting bagi pemodelan dunia nyata pada Bab 16 dan Bab 18. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik pada parabola Δ = τ²/4 akan tetap menghasilkan eigen kembar meski koefisien dibulatkan dua desimal.</p>
  </details>
  <details>
  <summary><h3>C. Memetakan hubungan antara jejak, divergensi, dan luas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda jejak τ = tr(A) dengan laju pengembangan atau penyusutan luas daerah di bidang fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan luas elemen area A(t) = A(0)e^{τt} memakai teorema Liouville.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Divergensi medan vektor planar div(Ax) = ∂x'/∂x + ∂y'/∂y = a + d = τ.</li>
    <li>Rumus Liouville: luas himpunan kondisi awal berkembang mengikuti A(t) = A(0)e^{τt}.</li>
    <li>Konservasi luas pada titik pusat (τ = 0) dan pelana Hamiltonian (τ = 0, Δ &lt; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika D₀ ⊂ R² adalah daerah dengan luas L₀, maka bayangan daerah tersebut di bawah aliran linier pada waktu t memiliki luas L(t) = L₀ exp(τt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung τ = tr(A). Evaluasi exp(τt) untuk menentukan persentase penyusutan (τ &lt; 0) atau pengembangan (τ &gt; 0) luas dalam selang waktu t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 (τ = −1), luas suatu cakram kondisi awal menyusut menjadi e^{−2} ≈ 13,53% dari luas semula setelah t = 2 detik. Pada M5 (τ = 0), luas tetap 100% sepanjang waktu (sistem konservatif). Latihan: hitung waktu hingga luas kondisi awal pada M16 (τ = −0,8) tinggal 10%.</p>
  <h4>Batas Cakupan</h4><p>Rumus eksak untuk semua sistem linier homogen; pada sistem nonlinier divergensi bergantung posisi (x, y).</p>
  <h4>Keterkaitan</h4><p>Memperkaya interpretasi geometrik dari sumbu horizontal bidang (τ, Δ). Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menyangka pelana tidak bisa bersifat konservatif luas, padahal pelana dengan τ = 0 (misal [[1, 0], [0, −1]]) menjaga luas tetap konstan.</p>
  </details>
  <details>
  <summary><h3>D. Membaca batas kestabilan Routh-Hurwitz pada dimensi 2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kriteria aljabar τ &lt; 0 dan Δ &gt; 0 tepat setara dengan syarat kestabilan asimptotik Routh-Hurwitz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa kuadran II pada bidang (τ, Δ) merupakan seluruh wilayah stabil asimptotik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada λ² − τλ + Δ = 0, semua akar memiliki Re(λ) &lt; 0 jika dan hanya jika τ &lt; 0 dan Δ &gt; 0.</li>
    <li>Mencakup spiral stabil, simpul stabil, bintang stabil, dan simpul degenerasi stabil sekaligus.</li>
    <li>Kegunaan praktis untuk sistem kendali tanpa perlu menghitung akar kuadrat diskriminan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema kestabilan planar: Re(λ₁) &lt; 0 dan Re(λ₂) &lt; 0 ⇔ τ = tr(A) &lt; 0 dan Δ = det(A) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan kestabilan sistem 2×2 berparameter, cukup susun dan selesaikan dua pertidaksamaan: τ &lt; 0 dan Δ &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem A = [[−k, −2], [3, −1]] dengan parameter k, syarat kestabilan asimptotik adalah τ = −k − 1 &lt; 0 (k &gt; −1) dan Δ = k + 6 &gt; 0 (k &gt; −6), sehingga seluruh nilai k &gt; −1 menghasilkan sistem stabil. Latihan: tentukan rentang parameter p agar [[p − 2, 1], [−5, p + 1]] stabil asimptotik.</p>
  <h4>Batas Cakupan</h4><p>Ekuivalensi sederhana τ &lt; 0 dan Δ &gt; 0 hanya sah pada dimensi n = 2; dimensi n ≥ 3 memerlukan syarat Routh-Hurwitz tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan resmi ke pembahasan formal stabilitas asimptotik di Buku 21. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap τ &lt; 0 saja sudah cukup menjamin sistem stabil tanpa memeriksa Δ &gt; 0.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pemetaan lintasan parameter pada bidang (τ, Δ)</h3></summary>
  <p><strong>Catatan:</strong> Melatih penelusuran lintasan kurva parameter (τ(μ), Δ(μ)) saat dua koefisien berubah serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar kurva parametrik pada bidang (τ, Δ) dan membaca urutan perubahan jenis titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghilangkan parameter μ untuk menemukan bentuk geometri kurva di bidang (τ, Δ).</li>
    <li>Menghitung titik potong dengan sumbu τ = 0, sumbu Δ = 0, dan parabola Δ = τ²/4.</li>
    <li>Menafsirkan pergerakan searah panah peningkatan μ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sebuah sistem linier satu parameter memetakan garis lurus atau kurva halus di bidang (τ, Δ) sehingga seluruh perubahan perilakunya terbaca secara geometris sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan τ(μ) dan Δ(μ). Bila τ linier, eliminasi μ untuk menyatakan Δ dalam τ, lalu plot bersama parabola Δ = τ²/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem [[0, 1], [−ω², −2b]] dengan b tetap = 1 dan ω bervariasi dari 0 hingga ∞, titiknya bergerak vertikal sepanjang garis τ = −2 dari Δ = 0 naik ke ∞, melewati batas parabola di ω = 1 (Δ = 1) dari simpul stabil menjadi spiral stabil! Latihan: telusuri lintasan bila ω = 2 tetap dan b naik dari −3 hingga +3.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem dengan tiga atau lebih parameter bebas sekaligus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemodelan tabel klasifikasi pada Bab 12. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Lupa menentukan arah gerak sepanjang kurva saat parameter μ bertambah besar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Tabel klasifikasi titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh aturan aljabar, tanda ukuran, arah putaran, dan gambar ikonografis menjadi tabel referensi cepat siap pakai bagi pembaca dan penulis soal.</p>
  <details>
  <summary><h3>A. Kolom tanda ukuran: Δ, D, τ, dan c</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan pengisian kolom angka dan tanda penentu pada tabel klasifikasi sistem planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun header kolom minimal yang bebas ambiguitas untuk mengidentifikasi satu sistem 2×2 secara penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom identitas matriks A = [[a, b], [c, d]].</li>
    <li>Kolom empat indikator inti: τ = a + d, Δ = ad − bc, D = τ² − 4Δ, dan sgn(c).</li>
    <li>Kolom nilai eigen λ₁, λ₂ dan parameter geometrik α, β, ω₀.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Empat kolom indikator (Δ, D, τ, sgn(c)) secara unik menentukan kategori titik keseimbangan beserta arah rotasinya untuk seluruh kasus non-degenerasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel terurut dari Δ → D → τ → sgn(c). Tandai batas nol secara tegas (misal τ = 0, Δ = 0, atau D = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris M1: τ = −1 (&lt; 0), Δ = 4,25 (&gt; 0), D = −16 (&lt; 0), sgn(c) = +1 → λ = −0,5 ± 2i, spiral stabil CCW. Latihan: lengkapi baris tabel untuk M10 dan M12.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada matriks real 2×2 berkoefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pohon keputusan Bab 10.E dan diagram Bab 11. Sumber: Boyce, DiPrima, &amp; Meade (2017, §9.1).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda sgn(c) sehingga dua sistem berlawanan arah putaran diklasifikasikan identik.</p>
  </details>
  <details>
  <summary><h3>B. Kolom jenis titik dan sifat kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Memasangkan setiap kombinasi tanda pada kolom indikator dengan nama baku Bahasa Indonesia dan istilah Inggrisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan padanan istilah baku (spiral/fokus, pusat/center, simpul/node, pelana/saddle) beserta status stabilitasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spiral stabil (stable spiral / sink fokus) vs spiral tak stabil (unstable spiral / source fokus).</li>
    <li>Titik pusat (center) berstatus stabil netral (Lyapunov stabil, tidak asimptotik).</li>
    <li>Simpul stabil/tak stabil (node sink/source), bintang (star), simpul degenerasi (improper), dan pelana (saddle).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Terminologi kestabilan mengikuti tiga kelas ketat: stabil asimptotik (semua Re(λ) &lt; 0), stabil netral/Lyapunov (pusat murni, Re(λ) = 0 tak degenerasi), dan tak stabil (ada Re(λ) &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan setiap baris indikator dengan dua kolom terpisah: Jenis Geometrik dan Status Kestabilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk M2 ([[0, −3], [3, 0]]), Jenis Geometrik = Titik pusat (center), Status Kestabilan = Stabil netral (bukan stabil asimptotik). Untuk M7 ([[1, 2], [2, 1]]), Jenis = Pelana (saddle), Status = Tak stabil. Latihan: tentukan label baku untuk M13 = [[−2, 1], [0, −2]].</p>
  <h4>Batas Cakupan</h4><p>Definisi pembuktian ε-δ kestabilan Lyapunov dibahas formal pada Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menyeragamkan kosakata seluruh bab latihan (Bab 14–18). Sumber: Boyce, DiPrima, &amp; Meade (2017, §9.1).</p>
  <h4>Kesalahan umum</h4><p>Menyebut titik pusat sebagai 'stabil asimptotik' hanya karena lintasannya tidak menuju tak hingga.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian tabel lengkap 10 matriks rujukan</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan tabel perbandingan terstruktur untuk 10 matriks rujukan (4 baris contoh terisi lengkap dan 6 baris latihan mandiri) dari spektrum M1 hingga M14 agar pembaca dapat melakukan perbandingan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa dan mereplikasi perhitungan tabel klasifikasi lengkap lintas semua kategori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan minimal satu contoh untuk tiap jenis: spiral stabil CCW/CW, spiral tak stabil CCW/CW, pusat CCW/CW, simpul stabil/tak stabil, pelana, dan degenerasi.</li>
    <li>Menyertakan periode T = 2π/β dan rasio penyusutan ρ_{2π} khusus untuk baris D &lt; 0.</li>
    <li>Catatan verifikasi silang tr(A) dan det(A).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel rujukan berfungsi sebagai tolok ukur (benchmark) untuk memvalidasi perangkat lunak maupun latihan manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi kolom demi kolom mulai dari hitungan dasar (τ, Δ, D), lalu eigen, kategori, arah rotasi, dan parameter periode/rasio.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh empat baris inti: M1 (−1; 4,25; −16; CCW; Spiral stabil; T = π); M2 (0; 9; −36; CCW; Pusat; T = 2π/3); M3 (2; 5; −16; CW; Spiral tak stabil; T = π); M7 (2; −3; 16; non-global; Pelana; tak periodik). Latihan: tambahkan baris M4, M5, M6, M8, M9, dan M13 lengkap.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan contoh terverifikasi numerik dalam Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung saat mengerjakan latihan pada Bab 14–16. Sumber: Boyce, DiPrima, &amp; Meade (2017, §9.1).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan angka periode T untuk baris simpul atau pelana yang sebenarnya tidak berosilasi.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa kelengkapan dan konsistensi tabel</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan audit logika pada baris-baris tabel untuk mendeteksi kontradiksi antar-kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menangkap kesalahan hitung tanda pada tabel klasifikasi hanya dengan membaca hubungan antar-kolom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1: Bila Δ &lt; 0, maka D wajib &gt; 0 dan label wajib Pelana.</li>
    <li>Uji 2: Bila D &lt; 0, maka Δ wajib &gt; 0 dan b, c wajib berlawanan tanda.</li>
    <li>Uji 3: Bila label Pusat, maka τ wajib = 0 dan ρ_{2π} wajib = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan implikasi logika antar-kolom bertindak sebagai validator otomatis untuk mendeteksi kesalahan aritmatika sejak dini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai setiap baris tabel dari kiri ke kanan menggunakan Uji 1, 2, dan 3. Tandai baris mana pun yang melanggar implikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baris hipotesis dengan τ = 0, Δ = −4, dan label 'Pusat' langsung gagal Uji 1 karena Δ &lt; 0 memaksa label Pelana (λ = ±2). Baris dengan D = −8 dan b = 2, c = 3 gagal Uji 2 karena bc = +6 &gt; 0. Latihan: audit empat baris tabel yang sengaja disisipkan satu kesalahan tanda masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada format tabel sistem linier planar.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kemampuan deteksi galat yang diperdalam pada Bab 13. Sumber: Boyce, DiPrima, &amp; Meade (2017, §9.1).</p>
  <h4>Kesalahan umum</h4><p>Memercayai satu kolom hasil hitung tanpa mencocokkan implikasi logisnya dengan kolom lain.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat ringkasan tabel ke dalam kartu referensi kerja</h3></summary>
  <p><strong>Catatan:</strong> Memadatkan tabel klasifikasi menjadi lembar contekan satu halaman yang rapi untuk pemecahan soal cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengekstrak aturan inti, rumus ρ_{2π}, dan uji orientasi ke dalam satu ringkasan visual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format ringkas empat bagian: rumus eigen kompleks, pohon keputusan Δ-D-τ, uji arah c, dan bentuk elips G/M_Q.</li>
    <li>Pengingat khusus perbedaan pusat rapuh vs spiral stabil.</li>
    <li>Daftar simbol baku yang dipakai konsisten sepanjang buku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kartu referensi standar menggunakan simbol τ, Δ, D, α, β, T, ρ_{2π}, dan c sesuai notasi seragam Boyce, DiPrima, &amp; Meade (2017) serta Strogatz (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun keempat blok pada satu halaman tegak tanpa kalimat panjang; pastikan setiap rumus memuat syarat berlakunya (misal D &lt; 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh item kartu: 'Untuk D &lt; 0: ρ_{2π} = e^{2πα/β}; bila τ = 0 → pusat; arah = CCW jika c &gt; 0, CW jika c &lt; 0.' Latihan: tulis ulang kartu referensi Anda dan uji pada matriks M15 = [[0, 1], [−5, −2]].</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat ringkasan rumus yang sudah dibuktikan pada Bab 1–11.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian teori-klasifikasi dan menjadi jembatan masuk ke Bab 13 (kesalahan umum) serta Bab 14–18 (latihan dan kasus). Sumber: Boyce, DiPrima, &amp; Meade (2017, §9.1).</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus di kartu referensi tanpa menyertakan syarat domain seperti D &lt; 0 atau Δ &gt; 0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Kesalahan umum eigen kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima sumber kesalahan paling sering terjadi dalam perhitungan dan sketsa eigen kompleks beserta cara deteksi cepat dan perbaikan sistematisnya.</p>
  <details>
  <summary><h3>A. Lupa memakai pasangan konjugat atau salah tanda imajiner</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kekeliruan saat memecah solusi v·e^{λt} menjadi u(t) dan w(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menemukan dan memperbaiki kesalahan tanda i² = −1 pada ekspansi rumus Euler.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan menyalin +q sin βt alih-alih −q sin βt pada bagian real u(t).</li>
    <li>Kesalahan mempertahankan bilangan i di dalam solusi akhir sistem fisis real.</li>
    <li>Penggunaan uji substitusi pada t = 0 dan t = π/(2β) sebagai penangkap kesalahan instan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena e^{iπ/2} = i, pada t = π/(2β) harus berlaku u(π/(2β)) = −e^{απ/(2β)}q dan w(π/(2β)) = e^{απ/(2β)}p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai solusi real x(t) Anda terhadap rumus dasar x(0) = c₁p + c₂q dan x'(0) = Ax(0). Bila x'(0) ≠ Ax(0), hampir pasti tanda suku q sin βt tertukar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 ([[−0,5, −2], [2, −0,5]]) dengan p = [1, 0]ᵀ, q = [0, −1]ᵀ, menulis u(t) = e^{−0,5t}[cos 2t, −sin 2t]ᵀ akan memberi u'(0) = [−0,5, −2]ᵀ padahal M1·u(0) = [−0,5, +2]ᵀ (salah tanda!). Bentuk benar adalah [cos 2t, +sin 2t]ᵀ. Latihan: perbaiki kesalahan tanda pada solusi klaim untuk M4.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan aljabar dasar saat membangun solusi real dari eigen kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar periksa koreksi sebelum mengerjakan latihan Bab 14 dan Bab 15. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa x(0) = x₀ saat validasi MNA tanpa mengecek turunan awal x'(0) = Ax₀.</p>
  </details>
  <details>
  <summary><h3>B. Salah menentukan arah putaran lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari ketertukaran CCW dan CW saat membaca nilai eigen atau menggambar elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi panah arah putaran yang terbalik menggunakan dua uji independen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeliruan umum: mengira β &gt; 0 selalu menghasilkan rotasi berlawanan jarum jam (CCW).</li>
    <li>Uji 1: evaluasi tanda entri kiri bawah c = A₂₁ pada titik (1, 0).</li>
    <li>Uji 2: evaluasi tanda det([q, p]) untuk matriks kanonik P⁻¹AP = [[α, −β], [β, α]].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tanda β tidak pernah menentukan arah putaran karena pasangan eigen selalu ±iβ; penentu mutlak orientasi pada bidang (x, y) adalah tanda c (atau −b) ketika D &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Abaikan tanda β. Langsung hitung y' di (1, 0) yaitu c, lalu cocokkan dengan arah panah di sumbu x positif (naik = CCW, turun = CW).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M14 = [[0, 1], [−10, −2]], eigennya −1 ± 3i. Jika seorang siswa memilih λ = −1 + 3i lalu menggambar CCW, ia salah karena c = −10 &lt; 0 berarti partikel di (1, 0) bergerak turun ke bawah (CW). Latihan: koreksi klaim arah putaran untuk M3, M6, dan M10.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk D &lt; 0.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 6 dan Bab 7 dalam konteks diagnosis galat. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Membayangkan arah putaran dari grafik fungsi x(t) terhadap t saja tanpa memeriksa hubungan fase x(t) dan y(t).</p>
  </details>
  <details>
  <summary><h3>C. Salah membaca jejak dan determinan</h3></summary>
  <p><strong>Catatan:</strong> Menangani kesalahan tanda saat menghitung τ = a + d, Δ = ad − bc, dan D = τ² − 4Δ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghindari jebakan tanda minus ganda pada −bc dan salah klasifikasi pusat/pelana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jebakan Δ = ad + bc alih-alih ad − bc ketika b atau c negatif.</li>
    <li>Jebakan mengabaikan tanda negatif di depan τ dalam persamaan λ² − τλ + Δ = 0.</li>
    <li>Jebakan menyimpulkan pusat hanya dari τ = 0 tanpa memeriksa Δ &gt; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen selalu memenuhi dua identitas Vieta: λ₁ + λ₂ = τ dan λ₁λ₂ = Δ. Untuk akar kompleks α ± iβ, selalu berlaku α = τ/2 dan α² + β² = Δ &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang tanda negatif dalam tanda kurung eksplisit saat menghitung Δ = (a)(d) − (b)(c), lalu cek apakah (a − d)² + 4bc memberi nilai D yang sama dengan τ² − 4Δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M7 = [[1, 2], [2, 1]], salah hitung ad + bc = 5 akan menghasilkan D = 4 − 20 = −16 (salah dikira spiral tak stabil!), padahal nilai benar Δ = 1 − 4 = −3 (pelana). Latihan: hitung ulang Δ dan D secara aman untuk [[−2, −3], [4, 2]].</p>
  <h4>Batas Cakupan</h4><p>Kesalahan aritmatika dasar pada matriks 2×2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan audit tabel Bab 12.D dengan praktik penyelesaian soal. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menghitung λ langsung dengan rumus kuadrat tanpa mencatat terlebih dahulu nilai τ dan Δ.</p>
  </details>
  <details>
  <summary><h3>D. Mengira semua spiral stabil meluruh monoton secara Euclidean</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah paham tentang kenaikan jarak sesaat ||x(t)|| pada spiral miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan secara geometris dan aljabar mengapa jarak Euclidean sesaat bisa membesar pada spiral stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan norma Euclidean ||x|| dengan norma energi Lyapunov ||P⁻¹x||.</li>
    <li>Contoh konkret lintasan elips tipis miring (M4) yang membesar radiusnya di kuadran II/IV.</li>
    <li>Cara memastikan stabilitas sejati dari tanda Re(λ) &lt; 0, bukan dari satu titik uji xᵀAx.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sebuah sistem dapat memiliki α &lt; 0 (spiral stabil) sekaligus xᵀ(A + Aᵀ)x &gt; 0 pada beberapa sektor sudut selama matriks A tidak normal (AAᵀ ≠ AᵀA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai eigen A untuk stabilitas jangka panjang. Gunakan S = (A + Aᵀ)/2 hanya jika ingin mengetahui apakah peluruhan Euclidean bersifat monoton di semua sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M4 = [[−1, −4], [1, −1]], α = −1 &lt; 0 (stabil asimptotik), tetapi di titik (−1, 1), d(||x||²)/dt = 2xᵀAx = +2 &gt; 0. Jangan mengira sistem ini tak stabil! Latihan: temukan satu titik (x, y) di mana d(||x||²)/dt &gt; 0 untuk M16 = [[−0,2, −0,8], [0,5, −0,6]].</p>
  <h4>Batas Cakupan</h4><p>Konsep pertumbuhan transien penuh dibahas pada literatur aljabar linier lanjut.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti analisis jarak Euclidean pada Bab 5.D. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi kandidat Lyapunov standar V(x) = x² + y² untuk membuktikan semua spiral stabil, lalu keliru menyimpulkan tak stabil saat dV/dt berubah tanda.</p>
  </details>
  <details>
  <summary><h3>E. Protokol perbaikan mandiri empat tahap</h3></summary>
  <p><strong>Catatan:</strong> Memberikan daftar periksa koreksi cepat setiap kali hasil solusi berbeda dari kunci atau grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melokalisasi letak kesalahan (di karakteristik, vektor eigen, rumus Euler, atau MNA) dalam dua menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Uji Vieta (τ, Δ, D) untuk memastikan λ benar.</li>
    <li>Tahap 2: Uji Av = λv untuk memastikan vektor eigen v benar.</li>
    <li>Tahap 3: Uji x'(0) = Ax(0) untuk memastikan rumus Euler dan tanda q sin βt benar.</li>
    <li>Tahap 4: Uji tanda c untuk memastikan panah sketsa bidang fase benar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pengujian berurutan empat tahap memutus rantai propagasi kesalahan aljabar sebelum merambat ke tahap akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari Tahap 1 ke Tahap 4; berhenti dan perbaiki pada tahap pertama yang gagal, baru lanjutkan pengujian ke tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila x(0) cocok tetapi x'(0) meleset, Tahap 1 dan Tahap 2 lolos sementara Tahap 3 menangkap salah tanda sin/cos atau salah invers P⁻¹. Latihan: jalankan protokol empat tahap pada sebuah penyelesaian lengkap M15.</p>
  <h4>Batas Cakupan</h4><p>Menjadi daftar periksa penutup sebelum memasuki bab latihan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi paket soal Bab 14, 15, dan 16 dengan tingkat ketelitian tinggi. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengulang seluruh hitungan dari awal tanpa mengidentifikasi tahap spesifik mana yang gagal.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan pusat</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi paket latihan bertahap khusus titik pusat (τ = 0, Δ &gt; 0): dari osilator lingkaran sederhana, pusat eliptis miring, pergeseran titik seimbang, hingga pembahasan lengkap.</p>
  <details>
  <summary><h3>A. Latihan pusat lingkaran sederhana</h3></summary>
  <p><strong>Catatan:</strong> Melatih penguasaan dasar pada matriks pusat simetris-miring tanpa kemiringan elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan MNA pusat lingkaran, menghitung periode, dan menentukan arah putarannya dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal matriks berbentuk [[0, −ω], [ω, 0]] dan [[0, ω], [−ω, 0]].</li>
    <li>Menghitung periode T = 2π/ω, jari-jari orbit R = √(x₀² + y₀²), dan posisi pada t = T/4.</li>
    <li>Menentukan arah putaran CCW atau CW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem M2 = [[0, −ω], [ω, 0]], semua orbit adalah lingkaran berjari-jari konstan dengan posisi x(t) = x₀ cos ωt − y₀ sin ωt, y(t) = x₀ sin ωt + y₀ cos ωt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω = √Δ, tentukan arah dari sgn(c), lalu substitusikan x₀ dan y₀ langsung ke formula rotasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: selesaikan x' = M2·x (M2 = [[0, −3], [3, 0]]) dengan x(0) = [2, 0]ᵀ. Hasilnya x(t) = [2 cos 3t, 2 sin 3t]ᵀ, periode T = 2π/3 ≈ 2,0944 s, arah CCW, posisi di t = π/6 adalah [0, 2]ᵀ. Latihan mandiri: selesaikan [[0, 4], [−4, 0]] dengan x(0) = [0, 3]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pusat lingkaran standar berpusat di (0, 0).</p>
  <h4>Keterkaitan</h4><p>Membangun kelancaran awal sebelum latihan pusat eliptis dan tergeser. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung sudut saat t = T/4 sehingga menaruh posisi di kuadran yang berlawanan arah.</p>
  </details>
  <details>
  <summary><h3>B. Latihan pusat dengan pergeseran titik keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan translasi koordinat u = x − x* pada sistem afin x' = Ax + g yang memiliki titik pusat bukan di asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencari titik keseimbangan x* = −A⁻¹g, memindahkan sistem ke asal, lalu menulis solusi akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan titik diam x* dari penyelesaian Ax* + g = 0.</li>
    <li>Penggantian peubah u = x − x* yang mereduksi sistem menjadi u' = Au.</li>
    <li>Pergeseran balik x(t) = u(t) + x* saat menyimpulkan orbit dan batas maksimum/minimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem x' = Ax + g dengan Δ ≠ 0 memiliki titik seimbang tunggal x* = −A⁻¹g. Bentuk geometrik orbitnya identik dengan x' = Ax tetapi berpusat di x*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: selesaikan Ax* = −g. Langkah 2: hitung u₀ = x₀ − x*. Langkah 3: selesaikan u' = Au dengan u(0) = u₀. Langkah 4: tambahkan kembali x*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk x' = −3y + 6, y' = 3x − 3, titik diamnya x* = [1, 2]ᵀ. Jika x(0) = [3, 2]ᵀ, maka u₀ = [2, 0]ᵀ sehingga x(t) = [1 + 2 cos 3t, 2 + 2 sin 3t]ᵀ (lingkaran berpusat di (1, 2) berjari-jari 2, CCW). Latihan: selesaikan x' = 2x − 5y + 1, y' = x − 2y + 1 dengan x(0) = [0, 0]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sistem linier afin berkoefisien konstan (g vektor tetapan).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa untuk model kesetimbangan bukan nol pada soal cerita Bab 16. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan syarat awal x₀ langsung ke dalam solusi homogen u(t) sebelum menguranginya dengan titik seimbang x*.</p>
  </details>
  <details>
  <summary><h3>C. Latihan pusat eliptis miring (non-ortogonal)</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan mencari integral pertama, arah sumbu utama, dan solusi eksak pada matriks pusat tak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan MNA pusat eliptis lengkap beserta kemiringan sudut sumbu mayornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan eigen ±iβ dan vektor eigen kompleks v = p + iq.</li>
    <li>Mencari persamaan elips implisit Q(x, y) = K.</li>
    <li>Menentukan rasio sumbu mayor/minor dan arah putaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Seluruh matriks pusat memenuhi a = −d dan −a² − bc = Δ = β² &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung β = √Δ, tentukan Q(x, y) = cx² − 2axy − by², substitusi x₀ untuk mendapat K, dan hitung nilai eigen matriks simetris M_Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M12 = [[1, 2], [−5, −1]], τ = 0, Δ = 9 (λ = ±3i), c = −5 &lt; 0 (CW). Integral pertamanya Q(x, y) = 5x² + 2xy + 2y² = K (cek: dQ/dt = (10x + 2y)(x + 2y) + (2x + 4y)(−5x − y) = 0!). Untuk x(0) = [0, 1]ᵀ, K = 2 sehingga elips memenuhi 5x² + 2xy + 2y² = 2. Latihan: cari solusi eksplisit x(t), y(t) untuk M12 dengan x(0) = [0, 1]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem dengan suku pemaksa periodik (Bab 19).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 2, 4.C, dan 8.B dalam satu paket soal terpadu. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa tanda negatif pada dQ/dt sehingga menulis Q yang tidak kekal.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan langkah demi langkah dan cek kekekalan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan verifikasi solusi soal pusat menggunakan substitusi balik dan uji invarian energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi sendiri latihan 14.A–14.C melalui pengecekan nilai Q(x(t), y(t)) pada beberapa sudut t.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi solusi pada tiga sudut istimewa: t = 0, t = π/(2β), dan t = π/β.</li>
    <li>Pembuktian posisi di t = π/β harus tepat sama dengan −x₀ (untuk pusat di asal).</li>
    <li>Pengecekan bahwa energi Q bernilai identik di ketiga titik waktu tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada pusat murni di asal, separuh periode T/2 = π/β selalu membalik tanda koordinat menjadi tepat x(T/2) = −x₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung x(T/4) dan x(T/2). Pastikan x(T/2) = −x₀ dan Q(x(T/4)) = Q(x₀). Bila berbeda, ada kesalahan aljabar pada konstanta c₁ atau c₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M5 ([[2, −5], [1, −2]], β = 1, Q = x² − 4xy + 5y²) dengan x(0) = [1, 0]ᵀ (Q = 1), solusi x(t) = [cos t + 2 sin t, sin t]ᵀ memberi x(π/2) = [2, 1]ᵀ (Q = 4 − 8 + 5 = 1, benar!) dan x(π) = [−1, 0]ᵀ = −x₀ (benar!). Latihan: terapkan uji tiga titik waktu pada hasil M12 Anda.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tepat untuk sistem pusat (τ = 0).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok latihan pusat dengan penjaminan mutu mandiri. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada pengecekan t = 0 tanpa menguji t = T/4 tempat suku sinus aktif.</p>
  </details>
  <details>
  <summary><h3>E. Uji arah putaran dan posisi ekstrem pada orbit tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik tertinggi, terendah, paling kiri, dan paling kanan yang dicapai oleh orbit elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menemukan koordinat ekstrem x_maks, y_maks menggunakan garis nullcline pada elips Q(x, y) = K.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai ekstrem x terjadi tepat saat elips memotong V-nullcline (x' = 0).</li>
    <li>Nilai ekstrem y terjadi tepat saat elips memotong H-nullcline (y' = 0).</li>
    <li>Menghitung rentang amplitudo osilasi untuk pemodelan fisik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena x' = 0 di y = −(a/b)x, substitusi ke persamaan elips Q(x, y) = K langsung menghasilkan nilai ±x_maks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan persamaan V-nullcline ke Q(x, y) = K untuk mencari x_maks, dan substitusikan H-nullcline untuk mencari y_maks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M5 dengan elips x² − 4xy + 5y² = 1, H-nullcline y = 0,5x memberi x² − 2x² + 1,25x² = 1 → 0,25x² = 1 → x = ±2, y = ±1 (maka y_maks = 1!). V-nullcline y = 0,4x memberi x² − 1,6x² + 0,8x² = 1 → 0,2x² = 1 → x_maks = √5 ≈ 2,2361! Latihan: cari x_maks dan y_maks orbit M12 dengan K = 2.</p>
  <h4>Batas Cakupan</h4><p>Khusus orbit elips terpusat di (0, 0); untuk pusat tergeser tambahkan koordinat titik diam x*.</p>
  <h4>Keterkaitan</h4><p>Berguna langsung untuk menganalisis simpangan maksimum pada soal cerita osilasi Bab 16. Sumber: Hirsch, Smale, &amp; Devaney (2013, §3.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai x_maks selalu terjadi saat memotong sumbu x (y = 0); hal tersebut hanya benar jika elips tegak tidak miring.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Latihan spiral</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengemas latihan bertingkat untuk spiral stabil maupun tak stabil: mulai dari penyelesaian MNA, perbandingan kerapatan lilitan, hingga pembahasan penuh dan verifikasi peluruhan.</p>
  <details>
  <summary><h3>A. Latihan spiral stabil (menuju titik keseimbangan)</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi solusi eksak dan analisis peluruhan amplitudo pada matriks dengan α &lt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung solusi umum, waktu paruh, faktor satu putaran ρ_{2π}, dan arah putaran spiral stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal spiral stabil simetris (M1, M10) dan spiral stabil miring (M4, M16).</li>
    <li>Perhitungan waktu paruh t_{1/2} = ln(2)/|α| dan waktu turun ke ambang 1% t_{1%}.</li>
    <li>Menandai arah putaran CCW/CW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap spiral stabil memiliki λ = α ± iβ dengan α &lt; 0 dan β &gt; 0, sehingga semua solusi memenuhi lim_{t→+∞} x(t) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung α, β, dan v = p + iq. Tulis x(t) = e^{αt}[c₁(p cos βt − q sin βt) + c₂(p sin βt + q cos βt)], cocokkan x(0) = x₀, lalu hitung t_{1/2} dan ρ_{2π}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M10 = [[−1, 3], [−3, −1]] dengan x(0) = [2, 0]ᵀ, diperoleh α = −1, β = 3, CW (c = −3 &lt; 0), solusi x(t) = 2e^{−t}[cos 3t, −sin 3t]ᵀ, t_{1/2} = ln(2) ≈ 0,6931 s, dan ρ_{2π} = e^{−2π/3} ≈ 0,1232. Latihan: selesaikan M6 = [[−0,5, 1], [−4,25, −1,5]] dengan x(0) = [1, 0]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gaya pemaksa eksternal.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 5.B dengan latihan terhitung penuh. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Mengambil tanda positif pada eksponen sehingga menulis e^{+t} padahal jejak matriks bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Latihan spiral tak stabil (menjauhi titik keseimbangan)</h3></summary>
  <p><strong>Catatan:</strong> Melatih analisis pertumbuhan eksponensial berosilasi pada matriks dengan α &gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung solusi MNA, waktu penggandaan amplitudo t_2, dan batas menuju nol saat t → −∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal spiral tak stabil CCW (M11) dan CW (M3).</li>
    <li>Menentukan waktu hingga jarak melebihi ambang batas R_maks.</li>
    <li>Menentukan arah gerak jika waktu dibalik (t → −∞).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk spiral tak stabil (α &gt; 0, β &gt; 0), lim_{t→+∞} ||x(t)|| = +∞ sementara lim_{t→−∞} x(t) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti langkah identik seperti 15.A dengan menjaga α &gt; 0. Hitung waktu penggandaan t_2 = ln(2)/α dan faktor pembesaran per putaran e^{2πα/β}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M3 = [[1, 2], [−2, 1]] dengan x(0) = [1, 0]ᵀ, α = 1, β = 2, CW (c = −2 &lt; 0), solusi x(t) = e^t[cos 2t, −sin 2t]ᵀ. Amplitudo mencapai 10 kali semula pada t = ln(10) ≈ 2,3026 s, dan membesar e^π ≈ 23,1407 kali tiap satu putaran! Latihan: selesaikan M11 = [[0,5, −2], [2, 0,5]] dengan x(0) = [0, 2]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model linier (tanpa saturasi nonlinier).</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan latihan spiral stabil 15.A dan melengkapi spektrum latihan Bab 15. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap lintasan spiral tak stabil berputar menuju nol bila dilihat saat t meningkat.</p>
  </details>
  <details>
  <summary><h3>C. Latihan campuran dan klasifikasi parameter</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan memilah matriks spiral stabil, tak stabil, pusat, simpul, dan pelana secara acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan serta menyelesaikan masalah campuran tanpa diberi petunjuk awal jenis titiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket 5 matriks campuran dengan kombinasi parameter bervariasi.</li>
    <li>Satu soal matriks dengan parameter k untuk mencari rentang k yang menghasilkan spiral stabil vs tak stabil.</li>
    <li>Verifikasi konsistensi arah putaran untuk semua baris yang memiliki D &lt; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat spiral stabil untuk matriks berparameter k adalah τ(k) &lt; 0 dan τ(k)² &lt; 4Δ(k); spiral tak stabil bila τ(k) &gt; 0 dan τ(k)² &lt; 4Δ(k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan pertidaksamaan kuadrat D(k) &lt; 0 terlebih dahulu untuk mendapatkan selang kompleks, lalu iris dengan τ(k) &lt; 0 atau τ(k) &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada A(k) = [[k, −4], [1, k]], τ = 2k, Δ = k² + 4, D = 4k² − 4(k² + 4) = −16 &lt; 0 untuk SEMUA k ∈ R! Jadi jenisnya selalu berotasi CCW (c = +1): spiral stabil untuk k &lt; 0, pusat untuk k = 0, spiral tak stabil untuk k &gt; 0. Latihan: tentukan rentang k untuk spiral stabil pada [[k, −1], [4, −1]].</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan satu parameter bebas real k.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori peta (τ, Δ) Bab 11 dengan kemampuan penyelesaian soal ujian. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan syarat spiral hanya sebagai τ &lt; 0 tanpa memeriksa D(k) &lt; 0.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan terperinci dan verifikasi substitusi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa solusi spiral dengan memisahkan turunan selubung e^{αt} dan turunan faktor trigonometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi solusi spiral miring secara aljabar penuh tanpa melewatkan satu pun suku silang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan hasil kali untuk u'(t) = αu(t) + e^{αt}β(−p sin βt − q cos βt).</li>
    <li>Pencocokan langsung dengan Au(t) = e^{αt}(Ap cos βt − Aq sin βt).</li>
    <li>Evaluasi numerik singkat pada t = π/(2β) untuk memastikan arah vektor tepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi x'(t) = Ax(t) untuk spiral dijamin terpenuhi bila dan hanya bila Ap = αp − βq dan Aq = βp + αq.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua cek cepat pada hasil akhir x(t): periksa apakah x(0) = x₀ dan apakah x(π/(2β)) = e^{απ/(2β)}[c₂p − c₁q] cocok dengan orientasi bidang fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M10 di 15.A dengan x(t) = 2e^{−t}[cos 3t, −sin 3t]ᵀ, diperoleh x'(t) = 2e^{−t}[−cos 3t − 3 sin 3t, sin 3t − 3 cos 3t]ᵀ. Sementara M10·x(t) = 2e^{−t}[−cos 3t − 3 sin 3t, −3 cos 3t + sin 3t]ᵀ (identik tepat!). Latihan: verifikasi solusi M6 Anda dari 15.A dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi analitik eksak; tidak memerlukan perangkat lunak tambahan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan ketepatan latihan sebelum masuk ke aplikasi soal cerita Bab 16. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku turunan e^{αt} (faktor α) saat memverifikasi x'(t).</p>
  </details>
  <details>
  <summary><h3>E. Mencatat profil peluruhan dan metrik osilasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil latihan spiral dalam format metrik rekayasa standar (periode, ζ, t_{1/2}, ρ_{2π}).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan solusi matematis spiral menjadi laporan ringkas yang mudah dibaca insinyur atau ilmuwan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format ringkasan 5 metrik: λ, ω₀ = √Δ, ζ = −α/ω₀, T = 2π/β, dan ρ_{2π} = e^{2πα/β}.</li>
    <li>Keterangan arah putaran (CCW/CW) dan rentang waktu menetap (settling time ~ 4/|α| untuk ambang ~1,8%).</li>
    <li>Pembandingan efisiensi redaman antar soal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis rekayasa 4 konstanta waktu (t_s ≈ 4/|α|) berasal dari e^{−4} ≈ 0,0183 (di bawah 2% amplitudo awal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung keempat metrik dan susun ke dalam satu paragraf laporan singkat beserta interpretasi fisisnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk M14 ([[0, 1], [−10, −2]]), λ = −1 ± 3i, ω₀ = 3,1623 rad/s, ζ = 0,3162, T = 2,0944 s, ρ_{2π} = 0,1232, dan waktu menetap 2% ≈ 4 s (~1,91 putaran). Latihan: susun profil metrik serupa untuk M1 dan M16.</p>
  <h4>Batas Cakupan</h4><p>Aturan t_s ≈ 4/|α| adalah estimasi berbasis selubung eksponensial kanonik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil latihan murni menuju kajian aplikasi Bab 16–18. Sumber: Boyce, DiPrima, &amp; Meade (2017, §7.6).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan waktu menetap positif untuk sistem spiral tak stabil (α &gt; 0) yang sebenarnya tidak pernah menetap.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Soal cerita osilasi tergandeng</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan sistem fisik nyata (rangkaian RLC seri, osilator mekanik teredam, serta sistem interaksi dua variabel) ke dalam bentuk matriks 2×2 dan membaca makna bidang fasenya.</p>
  <details>
  <summary><h3>A. Membaca model fisis dan mereduksi ke sistem 2×2</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan diferensial orde dua berkoefisien konstan menjadi sistem linier planar x' = Ax.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih variabel keadaan (posisi/kecepatan atau arus/muatan) dan menyusun matriks A secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi osilator pegas-massa-peredam my'' + cy' + ky = 0 dengan x₁ = y, x₂ = y'.</li>
    <li>Reduksi rangkaian RLC seri Lq'' + Rq' + (1/C)q = 0 dengan x₁ = q, x₂ = I = q'.</li>
    <li>Syarat satuan SI konsisten untuk massa, redaman, kekakuan, induktansi, resistansi, dan kapasitansi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan x = [y, y']ᵀ, matriks sistemnya adalah matriks pendamping (companion matrix) A = [[0, 1], [−k/m, −c/m]] dengan τ = −c/m, Δ = k/m, dan D = (c² − 4mk)/m².</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tulis hukum Newton atau Kirchhoff. Langkah 2: bagi koefisien tertinggi hingga koefisien y'' = 1. Langkah 3: definisikan x₁ = y dan x₂ = y' lalu isi baris kedua matriks A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangkaian RLC seri dengan L = 1 H, R = 2 Ω, C = 0,1 F menghasilkan q'' + 2q' + 10q = 0, sehingga A = [[0, 1], [−10, −2]] (persis matriks M14!). Latihan: susun matriks A untuk sistem pegas-massa dengan m = 2 kg, c = 4 N·s/m, dan k = 10 N/m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem dua massa berdimensi 4×4 penuh (membutuhkan ruang keadaan 4D); fokus pada reduksi planar atau mode tergandeng efektif 2D.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh teori eigen kompleks pada masalah nyata lintas fisika dan teknik. Sumber: Strogatz (2018, §5.1).</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda negatif saat memindahkan suku cy' dan ky ke ruas kanan sehingga menulis matriks [[0, 1], [k/m, c/m]].</p>
  </details>
  <details>
  <summary><h3>B. Mencari eigen kompleks dan kondisi teredam kurang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas nilai parameter fisik (c, R) agar sistem mengalami osilasi teredam (spiral stabil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ambang resistansi/redaman kritis R_k = 2√(L/C) atau c_k = 2√(mk).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat spiral stabil pada RLC seri: 0 &lt; R &lt; 2√(L/C).</li>
    <li>Nilai eigen kompleks: α = −R/(2L) dan β = √(1/(LC) − (R/(2L))²).</li>
    <li>Kasus ideal tanpa hambatan (R = 0): titik pusat murni dengan frekuensi alami ω₀ = 1/√(LC).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi teredam β selalu lebih kecil daripada frekuensi alami ω₀ = √(k/m) saat redaman tak nol: β = ω₀√(1 − ζ²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai kritis R_k = 2√(L/C). Bandingkan nilai R aktual dengan R_k untuk menentukan apakah sistem berosilasi (spiral stabil), kritis (simpul degenerasi), atau overdamped (simpul stabil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M14 (L = 1 H, C = 0,1 F), R_k = 2√10 ≈ 6,3246 Ω. Karena R = 2 Ω &lt; 6,3246 Ω, sistem berada di daerah teredam kurang dengan λ = −1 ± 3i. Latihan: tentukan nilai R_k dan jenis titik jika L = 0,5 H, C = 0,02 F, dan R = 6 Ω.</p>
  <h4>Batas Cakupan</h4><p>Model linier mengasumsikan komponen R, L, C ideal konstan tanpa saturasi atau efek suhu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas parabola Bab 11 dengan desain rangkaian nyata. Sumber: Strogatz (2018, §5.1).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan frekuensi osilasi rangkaian RLC teredam tepat sama dengan 1/√(LC) meskipun R cukup besar.</p>
  </details>
  <details>
  <summary><h3>C. Menggambar bidang fase (posisi, kecepatan)</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan orientasi putaran searah jarum jam (CW) yang selalu terjadi pada bidang fase standar (y, y').</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan secara fisis mengapa semua osilator mekanik dan listrik standar selalu berputar CW di bidang (x₁, x₂).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena entri A₁₂ = +1 (y' = x₂), di setengah bidang atas (x₂ &gt; 0) nilai x₁ pasti bertambah (bergerak ke kanan).</li>
    <li>Di setengah bidang bawah (x₂ &lt; 0) nilai x₁ pasti berkurang (bergerak ke kiri).</li>
    <li>Karena itu, setiap titik pusat atau spiral pada bidang (x, x') wajib berputar searah jarum jam (CW).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks pendamping [[0, 1], [−ω₀², −2ζω₀]] memiliki b = +1 &gt; 0 dan c = −ω₀² &lt; 0, sehingga arah putaran selalu CW tanpa memandang besar parameter positif ω₀ dan ζ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot sumbu x = simpangan (atau muatan) dan y = kecepatan (atau arus). Gunakan arah CW, tandai tangen vertikal di sumbu x (x₂ = 0) dan garis nullcline miring x₂ = −(ω₀/(2ζ))x₁ untuk tangen horizontal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M14 ([[0, 1], [−10, −2]]), tangen vertikal di sumbu q (I = 0) dan tangen horizontal di garis I = −5q. Spiral berputar CW masuk menuju (0, 0) dengan ρ_{2π} = 0,1232. Latihan: gambar bidang fase (y, y') untuk sistem pegas-massa M15 = [[0, 1], [−5, −2]].</p>
  <h4>Batas Cakupan</h4><p>Arah CW bergantung pada konvensi urutan sumbu (posisi horizontal, kecepatan vertikal); jika sumbu dibalik maka menjadi CCW.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisis mengapa M14 dan M15 di Bab 15 selalu berputar CW. Sumber: Strogatz (2018, §5.1).</p>
  <h4>Kesalahan umum</h4><p>Menggambar panah bergerak ke kiri di kuadran I bidang fase (posisi, kecepatan), yang secara fisis mustahil karena kecepatan positif wajib menambah posisi.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan perilaku energi dan pelepasan daya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju disipasi energi mekanik atau listrik dari turunan energi total sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menunjukkan bahwa energi mekanik E(t) meluruh sebanding dengan −cv² (atau −RI²).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi mekanik total E = ½ky² + ½m(y')² (atau energi elektromagnetik ½q²/C + ½LI²).</li>
    <li>Turunan energi dE/dt = −c(y')² ≤ 0 (membuktikan sifat pasif dan kestabilan fisis).</li>
    <li>Sebab dE/dt = 0 tepat saat y' = 0 (pada sumbu horizontal), kurva level energi menyinggung mendatar saat memotong sumbu y.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena dE/dt ≤ 0 dan himpunan tempat dE/dt = 0 tidak memuat lintasan tak nol utuh (hanya titik asal), energi total selalu turun menuju nol untuk setiap kondisi awal (prinsip LaSalle).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis fungsi energi E(x₁, x₂), turunkan terhadap t, substitusikan x₁' dan x₂' dari sistem, lalu pastikan semua suku elastis/induktif saling meniadakan sehingga menyisakan suku disipasi −c(x₂)².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M14 (L = 1, R = 2, C = 0,1), E = 5q² + ½I² dan dE/dt = 10qI + I(−10q − 2I) = −2I² ≤ 0. Saat I = 0 (titik balik muatan maksimum), laju kehilangan daya sesaat tepat nol! Latihan: turunkan dE/dt untuk sistem pegas-massa M15 (m = 1, c = 2, k = 5).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada komponen pasif (R ≥ 0, c ≥ 0); rangkaian dengan penguat aktif (R efektif &lt; 0) menyuntikkan energi sehingga menjadi spiral tak stabil.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori integral pertama Bab 8 dengan hukum kekekalan fisika. Sumber: Strogatz (2018, §5.1).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi meluruh secara eksponensial murni mulus e^{−2αt} tanpa bagian datar sesaat ketika kecepatan/arus bernilai nol.</p>
  </details>
  <details>
  <summary><h3>E. Model interaksi dua populasi atau reaktor sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengulas aplikasi non-pendamping (matriks penuh) dengan suku interaksi silang berlawanan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan asal-usul rotasi pada model interaksi dua spesies atau dua tangki berumpan balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh sistem linier interaksi mangsa-pemangsa di sekitar titik keseimbangan (entri luar-diagonal berlawanan tanda).</li>
    <li>Contoh reaktor kimia/dua tangki berpengaduk dengan umpan balik negatif.</li>
    <li>Peran bagian real negatif sebagai laju peluruhan bersih menuju kesetimbangan stabil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Interaksi umpan balik negatif (variabel 1 menaikkan variabel 2, variabel 2 menekan variabel 1) secara alami menghasilkan produk bc &lt; 0 yang memicu nilai eigen kompleks dan siklus osilasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tanda entri b dan c dari diagram sebab-akibat dua variabel. Pastikan Δ &gt; 0 dan hitung eigen untuk melihat apakah osilasi teredam atau menetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem M16 = [[−0,2, −0,8], [0,5, −0,6]] menggambarkan dua konsentrasi yang saling mengalami umpan balik negatif (x₁ meningkatkan x₂ dengan laju 0,5, x₂ menurunkan x₁ dengan laju −0,8) sekaligus peluruhan sendiri. Diperoleh λ = −0,4 ± 0,6i (spiral stabil CCW menuju keseimbangan). Latihan: tafsirkan perubahan stabilitas jika peluruhan sendiri −0,2 berubah menjadi pertumbuhan +0,6.</p>
  <h4>Batas Cakupan</h4><p>Untuk model Lotka-Volterra nonlinier penuh dan linearisasi Jacobiannya, rujuk Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konteks langsung menuju kajian kasus akhir di Bab 18. Sumber: Strogatz (2018, §5.1).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap matriks dengan tanda diagonal negatif pasti menghasilkan stabilitas tanpa mengecek produk bc.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Menaksir perilaku putaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan teknik estimasi cepat (aritmatika mental) untuk menilai kerapatan spiral, periode, dan kestabilan tanpa kalkulator ilmiah.</p>
  <details>
  <summary><h3>A. Taksiran cepat faktor penyusutan dengan aturan e ≈ 2,72</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi besar rasio ρ_{2π} = exp(2πα/β) menggunakan patokan bilangan bulat sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelompokkan spiral ke kategori sangat rapat, sedang, atau sangat renggang hanya dari perbandingan |α|/β.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Patokan |α|/β = 1/2π ≈ 0,16 → ρ_{2π} ≈ e^{−1} ≈ 0,37 (menyusut sekitar 63% per putaran).</li>
    <li>Patokan |α|/β = 0,5 → ρ_{2π} ≈ e^{−π} ≈ 0,043 (menyusut lebih dari 95% per putaran).</li>
    <li>Patokan |α|/β = 0,05 → ρ_{2π} ≈ e^{−0,31} ≈ 0,73 (spiral sangat rapat menyerupai pusat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Eksponen 2πα/β menentukan orde besaran penyusutan. Dengan pendekatan kasar 2π ≈ 6,28, nilai eksponen dapat dihitung secara mental sebagai ≈ 6,3(α/β).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio s = α/β. Kalikan dengan 6,3 untuk menaksir eksponen E = 6,3s, lalu cocokkan dengan tabel mental: e^{−1} ≈ 0,37, e^{−2} ≈ 0,14, e^{−3} ≈ 0,05, e^{−4} ≈ 0,02.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M10 (α = −1, β = 3), s = −0,333 → E ≈ −2,1 → taksiran ρ_{2π} ≈ 0,12 (eksak: 0,1232, galat kurang dari 3%!). Untuk M1 (α = −0,5, β = 2), s = −0,25 → E ≈ −1,57 → antara 0,37 dan 0,14 (~0,21; eksak: 0,2079). Latihan: taksir ρ_{2π} untuk M16 dan M15 tanpa kalkulator.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai estimasi cepat; laporan final tetap membutuhkan nilai eksak atau presisi 4 desimal.</p>
  <h4>Keterkaitan</h4><p>Membantu memverifikasi kewajaran hasil hitung kalkulator pada Bab 5 dan Bab 15. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan rasio α/β dengan faktor 2π ≈ 6,28 sehingga menaksir penyusutan jauh lebih lambat dari kenyataan.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran periode dan kecepatan putar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pendekatan π ≈ 3,14 untuk mengonversi frekuensi sudut β menjadi periode waktu T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai apakah hasil hitung periode sistem masuk akal secara fisis terhadap ukuran entri matriks A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus batas atas kasar: karena β² ≤ Δ = ad − bc, berlaku β ≤ √Δ.</li>
    <li>Periode minimal yang mungkin terjadi untuk suatu matriks berdeterminan Δ adalah T_min = 2π/√Δ.</li>
    <li>Bila τ ≈ 0 (redaman kecil), maka T ≈ 2π/√Δ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena β = √(Δ − τ²/4) ≤ √Δ, nilai periode osilasi T = 2π/β selalu lebih besar atau sama dengan 2π/√Δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung √Δ sebagai taksiran cepat frekuensi. Jika periode hasil hitungan Anda lebih kecil dari 6,28/√Δ, pasti ada kesalahan hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M14 (Δ = 10, √Δ ≈ 3,16), periode minimalnya 6,28/3,16 ≈ 1,99 s; hasil eksak T = 2π/3 ≈ 2,0944 s berada tepat di atas batas bawah tersebut! Latihan: periksa kewajaran klaim T = 1,2 s untuk sistem dengan Δ = 9.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila D &lt; 0 (terjadi osilasi).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat cek kewajaran penting pada kajian kasus Bab 18. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil periode negatif atau jauh lebih kecil dari 2π/√Δ tanpa kecurigaan.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir jumlah putaran yang terlihat sebelum redam</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara cepat berapa kali lintasan sempat mengitari titik asal sebelum amplitudonya turun di bawah 5%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan banyaknya siklus terlihat N_{5%} ≈ β / (2|α|) pada spiral stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena ln(20) ≈ 2,9957 ≈ 3 dan 2π ≈ 6,28, maka N_{5%} = (3/2π)(β/|α|) ≈ 0,48 (β/|α|) ≈ β/(2|α|).</li>
    <li>Aturan praktis sederhana: jika β = 10|α|, akan tampak sekitar 5 putaran jelas.</li>
    <li>Perbandingan dengan aturan ambang 1%: ln(100)/(2π) ≈ 0,73 (β/|α|).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus pendekatan N_{5%} ≈ β/(2|α|) cukup akurat (galat ~4%) untuk semua sistem spiral stabil dengan rasio redaman rendah maupun sedang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi β dengan 2|α|. Hasilnya memberi gambaran langsung apakah grafik akan tampak seperti spiral rapat (N &gt; 2) atau hanya satu lengkungan cepat menuju asal (N &lt; 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada M1 (α = −0,5, β = 2), β/(2|α|) = 2/(1) = 2 putaran hingga sisa 5% (eksak: (2/(2π·0,5)) ln(20) ≈ 1,91 putaran!). Pada M16 (α = −0,4, β = 0,6), 0,6/0,8 = 0,75 putaran (eksak: 0,715 putaran). Latihan: taksir banyaknya putaran N_{5%} untuk M10 dan M14.</p>
  <h4>Batas Cakupan</h4><p>Khusus spiral stabil (α &lt; 0) pada koordinat kanonik.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan skala tampilan visual pada Bab 9.C. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem dengan α = −1, β = 0,5 masih menampilkan banyak putaran jelas sebelum meredam.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi sensitivitas terhadap gangguan kecil entri matriks</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah suatu sistem berisiko berpindah jenis titik bila entri matriksnya dibulatkan atau mengandung galat ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jarak aman ke garis batas τ = 0 dan parabola D = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Margin stabilitas: |τ|/2 = |α| (seberapa jauh dari titik pusat).</li>
    <li>Margin osilasi: |D| = |τ² − 4Δ| (seberapa jauh dari simpul real kembar).</li>
    <li>Aturan kewaspadaan: makin kecil |α| atau |D| relatif terhadap norma matriks, makin sensitif klasifikasinya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika sistem adalah spiral dengan |τ| sangat kecil dibandingkan √Δ, kesalahan kecil pada pembacaan diagonal a atau d dapat mengubah sifat kestabilan dari stabil menjadi tak stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai |τ| dan |D| terhadap nilai |a| + |b| + |c| + |d|. Jika salah satunya kurang dari 5% skala matriks, laporkan sistem sebagai 'dekat batas transisi'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk matriks [[−0,01, −2], [2, 0]], τ = −0,01 dan Δ = 4 (margin stabilitas |α| = 0,005, hanya 0,12% dari skala entri!). Galat ukur 0,02 pada a sudah mengubah spiral stabil menjadi spiral tak stabil. Latihan: evaluasi sensitivitas M16 (τ = −0,8, Δ = 0,52, D = −1,44).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan kualitatif-heuristik untuk evaluasi kepekaan awal.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan rekomendasi kehati-hatian analisis pada laporan Bab 18. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan label 'spiral stabil' tanpa catatan peringatan ketika τ = −0,001.</p>
  </details>
  <details>
  <summary><h3>E. Latihan estimasi mental cepat berbatas waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengasah intuisi geometrik pembaca dengan membandingkan dua matriks sekaligus tanpa hitungan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengurutkan tiga sistem spiral berdasarkan kerapatan, kecepatan rotasi, dan waktu menetapnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan frekuensi osilasi dari Δ − τ²/4.</li>
    <li>Membandingkan waktu menetap dari 4/|α| = 8/|τ|.</li>
    <li>Membandingkan kerapatan lilitan dari rasio |τ|/√Δ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Semakin kecil nilai rasio redaman ζ = −τ/(2√Δ), semakin rapat spiral yang dihasilkan; semakin besar |τ|, semakin cepat sistem menetap ke titik keseimbangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tiga matriks berdampingan, hitung mental τ dan Δ saja, lalu urutkan menurut masing-masing kriteria sebelum memeriksa dengan perhitungan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan M1 (τ = −1, Δ = 4,25), M10 (τ = −2, Δ = 10), dan M16 (τ = −0,8, Δ = 0,52). Waktu menetap tercepat adalah M10 (|τ| terbesar = 2), terlama adalah M16 (0,8). Frekuensi putar tertinggi adalah M10 (β = 3), terendah adalah M16 (β = 0,6). Latihan: urutkan ketiganya menurut kerapatan spiral (ζ terkecil hingga terbesar).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perbandingan antar sistem dengan D &lt; 0.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebagai persiapan final menuju kajian kasus terpadu Bab 18. Sumber: Strogatz (2018, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem dengan waktu menetap tercepat otomatis memiliki spiral paling renggang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus bidang fase sistem dua peubah</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh keterampilan Buku 20 dalam satu kajian kasus lengkap mulai dari pembacaan data matriks sistem dua peubah, analisis spektral-geometrik, sketsa terukur, hingga laporan kesimpulan terverifikasi.</p>
  <details>
  <summary><h3>A. Membaca data model dan memvalidasi parameter awal</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kasus utama M16 = [[−0,2, −0,8], [0,5, −0,6]] sebagai sistem interaksi umpan balik dua peubah teredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengekstrak seluruh parameter dasar (τ, Δ, D, c, syarat awal) dan memeriksa konsistensi satuan serta batas model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sistem: dx₁/dt = −0,2x₁ − 0,8x₂, dx₂/dt = 0,5x₁ − 0,6x₂.</li>
    <li>Arti fisik peubah x₁, x₂ sebagai simpangan konsentrasi atau besaran terpusat terhadap kesetimbangan.</li>
    <li>Syarat awal uji x(0) = [1, 0]ᵀ dan parameter awal τ = −0,8, Δ = 0,52, D = −1,44 &lt; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem berkoefisien real konstan homogen dengan Δ = (−0,2)(−0,6) − (−0,8)(0,5) = 0,12 + 0,40 = 0,52 &gt; 0 dan τ = −0,8 &lt; 0 sehingga memenuhi syarat kestabilan asimptotik planar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ulang keempat entri matriks dari deskripsi masalah, hitung τ, Δ, dan D, lalu catat arah putaran awal dari c = +0,5 &gt; 0 (CCW).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan x(0) = [1, 0]ᵀ, vektor kecepatan awal adalah x'(0) = [−0,2, +0,5]ᵀ yang menunjuk ke kuadran II (bergerak masuk sambil berputar berlawanan jarum jam). Latihan: lakukan pembacaan awal yang sama untuk syarat awal x(0) = [0, 1]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Kajian kasus terbatas pada model linier homogen 2×2; gangguan eksternal dan nonlinieritas tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan prosedur Bab 1, 7, dan 16 dalam satu studi kasus nyata. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.1).</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari rumus solusi sebelum memeriksa satuan, tanda umpan balik, dan nilai determinan Δ.</p>
  </details>
  <details>
  <summary><h3>B. Analisis spektral, dekomposisi kanonik, dan sumbu elips</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan nilai eigen, vektor eigen kompleks, matriks P, bentuk kanonik C, dan sumbu utama elips selubung G = PPᵀ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung seluruh komponen aljabar dan geometri kasus M16 secara akurat dan terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eigen: α = −0,4, β = √(1,44)/2 = 0,6 → λ = −0,4 ± 0,6i.</li>
    <li>Vektor eigen kompleks: dari (0,2 − 0,6i)v₁ − 0,8v₂ = 0 dipilih v₁ = 4, v₂ = 1 − 3i → p = [4, 1]ᵀ, q = [0, −3]ᵀ.</li>
    <li>Matriks P = [q, p] = [[0, 4], [−3, 1]], det(P) = +12 &gt; 0 (CCW), dan verifikasi P⁻¹M16P = [[−0,4, −0,6], [0,6, −0,4]].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks elips selubung G = PPᵀ = [[16, 4], [4, 10]] memiliki jejak 26 dan determinan 144, menghasilkan nilai eigen g₁,₂ = 13 ± √25 = 13 ± 5, yaitu g_maks = 18 dan g_min = 8!</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio panjang sumbu mayor terhadap minor dari √(g_maks/g_min) = √(18/8) = √(9/4) = 1,5 tepat! Vektor eigen mayor dari (G − 18I)u = 0 adalah [2, 1]ᵀ (kemiringan 1/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh solusi eksak untuk x(0) = [1, 0]ᵀ: dari c₁p + c₂q = [1, 0]ᵀ diperoleh 4c₁ = 1 (c₁ = 1/4) dan c₁ − 3c₂ = 0 (c₂ = 1/12). Maka x₁(t) = e^{−0,4t}(cos 0,6t + (1/3)sin 0,6t) dan x₂(t) = e^{−0,4t}(0,25 cos 0,6t − 0,25 sin 0,6t + (1/12)cos 0,6t + (3/4)sin 0,6t) = e^{−0,4t}((5/6)sin 0,6t): cek tepat: di t = 0 memberi x₁(0) = 1, x₂(0) = 0, dan x₁'(0) = −0,4 + 0,2 = −0,2, x₂'(0) = 0,5! Latihan: selesaikan konstanta untuk x(0) = [0, 1]ᵀ.</p>
  <h4>Batas Cakupan</h4><p>Pengecekan eksak memastikan seluruh nilai eigen dan vektor eigen konsisten tanpa pembulatan premature.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak penggabungan metode Bab 2, 3, dan 8 dalam satu kasus utuh. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.1).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecekan x'(0) = M16·x(0) pada solusi akhir sehingga salah menyalin koefisien pecahan.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi bidang fase, nullcline, dan metrik redaman</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan garis nullcline, rasio elips 3:2, periode, dan faktor peluruhan ke dalam panduan visual kasus M16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar dan menginterpretasi bidang fase kasus M16 beserta sektor kenaikan jarak sesaatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>V-nullcline (x₁' = 0): x₂ = −0,25x₁; H-nullcline (x₂' = 0): x₂ = (5/6)x₁.</li>
    <li>Metrik osilasi: ω₀ = √0,52 ≈ 0,7211 rad/s, ζ = 0,4/0,7211 ≈ 0,5547, T = 2π/0,6 ≈ 10,4720 s.</li>
    <li>Faktor penyusutan: ρ_π = e^{−2π/3} ≈ 0,1232 (setengah putaran), ρ_{2π} = e^{−4π/3} ≈ 0,0152 (satu putaran penuh).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena S = (M16 + M16ᵀ)/2 = [[−0,2, −0,15], [−0,15, −0,6]] memiliki det(S) = 0,12 − 0,0225 = +0,0975 &gt; 0 dan tr(S) = −0,8 &lt; 0, maka matriks S definit negatif! Artinya jarak Euclidean ||x(t)|| pada M16 meluruh monoton di seluruh sudut tanpa anomali kenaikan sesaat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kedua nullcline, tandai sumbu mayor elips di sepanjang garis x₂ = 0,5x₁, tandai titik awal (1, 0), lalu tarik spiral CCW yang masuk tajam ke asal (tersisa 12,3% di setengah putaran dan 1,5% di satu putaran).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh posisi di seperempat periode t = π/(1,2) ≈ 2,6180 s (0,6t = π/2): x₁ = e^{−π/3}(1/3) ≈ 0,1170 dan x₂ = e^{−π/3}(5/6) ≈ 0,2924. Jaraknya dari asal turun tajam dari 1,0 menjadi 0,3150! Latihan: hitung posisi pada setengah periode t = π/0,6 ≈ 5,2360 s.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi visual didasarkan pada koordinat ortogonal 1:1.</p>
  <h4>Keterkaitan</h4><p>Menyatukan protokol Bab 5, 6, 9, dan 17 ke dalam satu profil kasus yang koheren. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.1).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji S = (A + Aᵀ)/2 saat mengklaim jarak Euclidean turun monoton.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun kesimpulan teknis dan rekomendasi batas model</h3></summary>
  <p><strong>Catatan:</strong> Merangkum implikasi praktis hasil analisis bagi stabilitas, waktu menetap, dan sensitivitas parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis simpulan objektif yang memisahkan fakta matematis dari asumsi pemodelan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpulan kategori: spiral stabil berlawanan jarum jam (CCW) dengan rasio redaman sedang ζ ≈ 0,5547.</li>
    <li>Waktu menetap 2% (e^{−0,4t} ≤ 0,02): t_s = ln(50)/0,4 ≈ 9,7801 s (kurang dari satu periode penuh!).</li>
    <li>Analisis sensitivitas: jarak ke batas τ = 0 cukup aman (|α| = 0,4); pergeseran ke simpul terjadi jika redaman meningkat melewati parabola D = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena waktu menetap (~9,78 s) lebih singkat dari satu periode penuh (~10,47 s), secara praktis sistem hanya menampakkan kurang dari satu ayunan jelas sebelum kembali tenang di dekat keseimbangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kesimpulan dalam tiga poin padat: (1) jenis titik dan arah, (2) metrik waktu/redaman terukur, (3) batas keberlakuan asumsi linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rumusan: 'Sistem M16 konvergen monoton secara Euclidean menuju (0, 0) dengan putaran CCW dan amplitudo tersisa di bawah 2% setelah t ≈ 9,78 satuan waktu.' Latihan: tulis rekomendasi serupa jika koefisien −0,2 dinaikkan menjadi 0,0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perencanaan kendali umpan balik aktif untuk mengubah letak nilai eigen.</p>
  <h4>Keterkaitan</h4><p>Menjadi model laporan akhir yang dapat diadopsi pembaca untuk studi kasus nyata lain. Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.1).</p>
  <h4>Kesalahan umum</h4><p>Mengambil kesimpulan sistem 'sangat mudah berosilasi berulang-ulang' padahal ρ_{2π} hanya 1,5% per putaran.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun arsip hasil dan peta lanjutan ke Buku 21–22</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan seluruh hasil Buku 20 dalam peta perjalanan cabang Persamaan Diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengarsipkan berkas solusi lengkap dan mengidentifikasi topik yang harus dilanjutkan ke Buku 21 dan Buku 22.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa arsip: identitas matriks, tabel (τ, Δ, D, c), pembuktian eigen, grafik nullcline, dan verifikasi substitusi.</li>
    <li>Peta lanjutan ke Buku 21: definisi formal kestabilan Lyapunov, asimptotik, dan perilaku jangka panjang sistem berdimensi lebih tinggi.</li>
    <li>Peta lanjutan ke Buku 22: linearisasi Jacobian, teorema Hartman-Grobman, serta mengapa titik pusat rapuh pada sistem nonlinier.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Setelah menguasai geometri planar linier di Buku 20, pembaca telah memiliki prasyarat penuh untuk mempelajari stabilitas formal (Buku 21) dan dinamika nonlinier (Buku 22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lengkapi lembar arsip dengan menuliskan daftar sumber rujukan utama yang mendukung setiap definisi dan teorema (Boyce, DiPrima, &amp; Meade, 2017; Hirsch, Smale, &amp; Devaney, 2013; Strogatz, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh catatan lanjutan: 'Untuk sistem dengan suku nonlinier +εx₁³, hasil pusat (τ = 0) dari Buku 20 tidak lagi memadai dan wajib diuji menggunakan fungsi Lyapunov atau analisis orde tinggi di Buku 22.' Latihan: buat peta konsep satu halaman yang menghubungkan Buku 17, 18, 19, 20, 21, dan 22.</p>
  <h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Buku 20.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Rumpun 05 bagian geometrik dan membuka pintu ke Buku 21 (Stabilitas Sistem Linier). Sumber: Hirsch, Smale, &amp; Devaney (2013, §4.1).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan batas bahasan stabilitas nonlinier ke dalam arsip sistem linier homogen.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Ed. 11). John Wiley &amp; Sons. ISBN 978-1-119-32063-0. Tersedia di: https://www.wiley.com/en-us/shop/general-introductory-mathematics/elementary-differential-equations-enhanced-etext-11th-edition-p-9781119320630</li>
<li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (Ed. 3). Academic Press / Elsevier. ISBN 978-0-12-382010-5. Tersedia di: https://shop.elsevier.com/books/differential-equations-dynamical-systems-and-an-introduction-to-chaos/hirsch/978-0-12-382010-5</li>
<li>Strogatz, S. H. (2018). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (Ed. 2). CRC Press / Chapman &amp; Hall. ISBN 978-0-8133-4910-7. Tersedia di: https://www.biodyn.ro/course/literatura/Nonlinear_Dynamics_and_Chaos_2018_Steven_H._Strogatz.pdf</li>
</ol>
