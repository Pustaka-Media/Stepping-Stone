<h1>Potensial Listrik: Menghitung Energi dengan Mudah</h1>
<p><strong>Identitas Blueprint:</strong> Bidang <code>03. FISIKA</code> | Cabang <code>02. Elektromagnetisme</code> | Rumpun <code>Elektrostatika</code> | Nomor Buku <code>20</code> (No. 75 Master Tracker, tab <code>03</code> baris <code>82</code>) | Standar Satuan: SI 2019 &amp; NIST CODATA 2022 | Bahasa: Bahasa Indonesia baku.</p>
<p><strong>Batas Cakupan Buku:</strong> Blueprint ini membahas seluruh fondasi dan aplikasi kuantitatif potensial skalar listrik <em>V</em>(<strong>r</strong>) dan energi potensial elektrostatik <em>U</em>: usaha elektrostatik, sifat konservatif, potensial muatan titik dan dipol, distribusi kontinu (cincin, cakram, batang, bola), ekspansi multipol pengantar, hubungan gradien <strong>E</strong> = −∇<em>V</em>, permukaan ekuipotensial, percepatan partikel (termasuk koreksi relativistik), hamburan Rutherford, potensial skala atom hidrogen, persamaan Poisson/Laplace, metode relaksasi numerik 2D, batas validitas SI 2019 serta hukum Faraday, dan studi kasus terpadu (spektrometer massa &amp; batas kubah Van de Graaff). Buku ini <strong>tidak</strong> mengambil alih materi hukum Coulomb &amp; integrasi medan (<strong>Buku 18</strong>), hukum Gauss &amp; permukaan Gaussian (<strong>Buku 19</strong>), kapasitansi &amp; rapat energi medan <em>u</em> = ½ε<sub>0</sub><em>E</em><sup>2</sup> (<strong>Buku 21</strong>), perisai konduktor/Faraday cage (<strong>Buku 22</strong>), metode bayangan penuh (<strong>Buku 23</strong>), maupun konstruksi/proteksi petir &amp; pentanahan (<strong>Buku 24</strong>).</p>
<p><strong>Daftar Sumber Utama:</strong> (1) Ling, Moebs, &amp; Sanny (2016), <em>University Physics Volume 2</em>, Bab 7 (OpenStax); (2) Griffiths (2024), <em>Introduction to Electrodynamics</em>, ed. 5, Bab 2.3–2.5, 3.1, &amp; 3.4 (Cambridge University Press, ISBN 978-1-009-39775-9); (3) Purcell &amp; Morin (2013), <em>Electricity and Magnetism</em>, ed. 3 SI, Bab 2 (Cambridge University Press, ISBN 978-1-107-01402-2); (4) Jackson (1999), <em>Classical Electrodynamics</em>, ed. 3, Bab 1.6–1.9 &amp; 4.1 (Wiley, ISBN 978-0-471-30932-1); (5) NIST CODATA (2022) untuk nilai konstanta fundamental SI 2019.</p>
<p><strong>Konvensi Notasi &amp; Konstanta SI 2019 (CODATA 2022):</strong> <em>e</em> = 1,602176634×10<sup>−19</sup> C (eksak); <em>c</em> = 299 792 458 m/s (eksak); <em>k</em><sub>B</sub> = 1,380649×10<sup>−23</sup> J/K (eksak); ε<sub>0</sub> = 8,8541878188(14)×10<sup>−12</sup> F/m; <em>k</em><sub>e</sub> = 1/(4πε<sub>0</sub>) = 8,9875517862×10<sup>9</sup> N·m<sup>2</sup>/C<sup>2</sup>; <em>m</em><sub>e</sub> = 9,1093837×10<sup>−31</sup> kg; <em>m</em><sub>p</sub> = 1,67262192369×10<sup>−27</sup> kg; <em>u</em> = 1,66053906660×10<sup>−27</sup> kg; <em>a</em><sub>0</sub> = 5,29177210903×10<sup>−11</sup> m.</p>

<details>
<summary><h2>Bab 1: Usaha Elektrostatik dan Sifat Konservatif Medan Listrik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini menghubungkan konsep gaya listrik dari Buku 18 dengan definisi usaha mekanik W = ∫F·dl serta membuktikan sifat konservatif gaya elektrostatik sebagai dasar keberadaan energi potensial.</p>
  <details>
  <summary><h3>A. Usaha oleh Gaya Listrik pada Medan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menghitung usaha yang dilakukan gaya listrik saat memindahkan muatan uji di ruang bermedan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan tanda dan besar usaha gaya listrik W_e untuk perpindahan sejajar, berlawanan, dan miring terhadap medan seragam.</p>
  <h4>Poin bahasan</h4><p>Definisi usaha W = F·d = qEd cos θ; perbedaan usaha oleh medan listrik vs usaha oleh agen luar (W_ext = −W_e); perpindahan tegak lurus medan tidak menghasilkan usaha.</p>
  <h4>Definisi &amp; notasi</h4><p>W_e = q E · d = q E d cos θ [J]; F = qE [N]; E [N/C = V/m]; d [m] vektor perpindahan dari titik awal ke akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan tanda muatan uji q; gambar vektor gaya F = qE dan perpindahan d; evaluasi perkalian titik qEd cos θ; periksa tanda usaha terhadap perubahan kelajuan partikel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan +2,0 nC berpindah d = 4,0 cm searah medan seragam E = 500 V/m → W_e = (2×10⁻⁹)(500)(0,04) = 4,00×10⁻⁸ J. Latihan: hitung usaha bila muatan −2,0 nC berpindah 4,0 cm membentuk sudut 60° terhadap E.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada medan elektrostatik seragam tanpa gaya magnetik atau hambatan medium.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya F = qE dari Buku 18 menuju definisi energi potensial di Bab 2. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.1); Purcell &amp; Morin (2013, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan usaha oleh gaya listrik dengan usaha oleh tangan/agen luar sehingga tanda positif dan negatif tertukar.</p>
  </details>
  <details>
  <summary><h3>B. Integral Garis Usaha untuk Medan Tidak Seragam</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus usaha dari perkalian titik sederhana menjadi integral lintasan sepanjang kurva lengkung sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun dan mengevaluasi integral garis ∫qE·dl untuk lintasan radial maupun kurva parametrik sederhana.</p>
  <h4>Poin bahasan</h4><p>Partisi lintasan menjadi segmen diferensial dl; perkalian titik E·dl pada koordinat Kartesian dan bola; interpretasi geometris luas di bawah kurva E(x).</p>
  <h4>Definisi &amp; notasi</h4><p>W_e = ∫_a^b q E(r) · dl [J]; dalam bola radial E = (k_e Q/r²) r̂ dan dl = dr r̂ + r dθ θ̂ + r sinθ dφ φ̂; k_e = 8,9875517862×10⁹ N·m²/C² (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Parametrisasi kurva dari a ke b; substitusi E(r) dan dl dalam basis yang sama; evaluasi E·dl menjadi skalar; integralkan dari batas awal ke akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan q = +1,0 nC bergerak radial dari r_a = 10 cm ke r_b = 20 cm di medan muatan Q = +5,0 nC → W_e = k_e q Q (1/0,10 − 1/0,20) = 2,25×10⁻⁷ J. Latihan: hitung usaha untuk gerak melingkar pada radius tetap r = 10 cm.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas medan elektrostatik murni (∂B/∂t = 0); medan induksi non-konservatif dibahas di cabang Magnetostatika dan Induksi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bukti ketakbergantungan lintasan pada Subbab 1.C dan integral potensial Bab 3. <em>Sumber:</em> Griffiths (2024, Bab 2.3.1); Purcell &amp; Morin (2013, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Melupakan komponen sudut dalam dl ketika lintasan melengkung atau menukar urutan batas atas dan bawah integral.</p>
  </details>
  <details>
  <summary><h3>C. Ketakbergantungan Lintasan pada Medan Muatan Titik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa usaha gaya Coulomb hanya bergantung pada jarak radial awal dan akhir, bukan bentuk kurva penghubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa perpindahan tangensial tidak berkontribusi pada usaha dan menjumlahkan usaha lintasan patah-patah.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi lintasan sembarang menjadi segmen radial dr dan busur tangensial r dθ; kontribusi tangensial selalu nol karena E ⊥ dθ; perumuman ke superposisi banyak muatan titik.</p>
  <h4>Definisi &amp; notasi</h4><p>E · dl = E_r(r) dr = (k_e Q/r²) dr; hasil integral hanya bergantung pada r_a dan r_b: W_e = k_e q Q (1/r_a − 1/r_b) [J].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan setiap langkah kecil dl menjadi komponen radial dan tangensial; buktikan suku E_r(r dθ) = 0; jumlahkan seluruh segmen radial secara teleskopik dari r_a ke r_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari (10 cm, 0°) ke (20 cm, 90°) di medan Q = +5 nC dan q = +1 nC, usaha melalui jalur L maupun busur sama persis yakni 2,25×10⁻⁷ J. Latihan: buktikan sifat yang sama untuk medan gabungan dua muatan titik menggunakan superposisi linear.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian menggunakan medan statis di ruang hampa; lintasan tidak boleh melompati singularitas tepat di posisi muatan sumber r = 0.</p>
  <h4>Keterkaitan</h4><p>Merupakan dasar fisis diperkenalkannya fungsi potensial skalar tunggal pada Bab 3 dan Bab 4. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.1); Griffiths (2024, Bab 2.3.1).</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak tempuh fisik lintasan yang lebih panjang selalu menghasilkan usaha gaya listrik lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Integral Garis Tertutup dan Rotasi Medan (∇×E = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat matematis konservatif dalam bentuk integral ∮E·dl = 0 dan bentuk diferensial ∇×E = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji apakah suatu medan vektor 2D/3D yang diberikan memenuhi syarat elektrostatik konservatif.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi ketakbergantungan lintasan pada loop tertutup; teorema Stokes penghubung ∮E·dl dan ∬(∇×E)·dA; uji cepat komponen turunan silang ∂E_y/∂x = ∂E_x/∂y.</p>
  <h4>Definisi &amp; notasi</h4><p>∮ E · dl = 0 [V]; ∇ × E = 0 [N/(C·m)]; dalam 2D: syarat konservatif adalah ∂E_y/∂x − ∂E_x/∂y = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung setiap komponen curl (∇×E)_z = ∂E_y/∂x − ∂E_x/∂y; jika tidak nol, medan tersebut mustahil berasal dari muatan statis murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: medan E = (2y, 3x) N/C memiliki (∇×E)_z = 3 − 2 = 1 N/(C·m) ≠ 0 sehingga bukan medan elektrostatik. Latihan: periksa apakah medan E = (2xy, x²) memenuhi syarat konservatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hukum induksi Faraday ∇×E = −∂B/∂t (cakupan cabang Magnetostatika dan Induksi).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat teknis keberadaan fungsi potensial skalar V sehingga E = −∇V di Bab 10. <em>Sumber:</em> Griffiths (2024, Bab 2.2.4 &amp; Bab 2.3.1); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap medan vektor dengan divergensi nol pasti konservatif; sifat konservatif ditentukan oleh curl nol.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Usaha Medan Listrik vs Usaha Medan Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan analogi formal hukum kuadrat terbalik untuk mempercepat intuisi kerja dan potensial listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan besaran gravitasi (m, g, U_g = mgh, −GMm/r) ke besaran elektrostatik (q, E, U_e = qEy, k_eQq/r) beserta perbedaan tandanya.</p>
  <h4>Poin bahasan</h4><p>Kemiripan bentuk 1/r² yang menjamin keduanya konservatif; perbedaan mendasar pada adanya dua tanda muatan (menarik dan menolak) dibandingkan massa yang selalu positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Gravitasi: F = −(GMm/r²)r̂, U_g = −GMm/r [J]; Listrik: F = +(k_eqQ/r²)r̂, U_e = +k_eqQ/r [J] (tolak jika qQ &gt; 0, tarik jika qQ &lt; 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ekspresi usaha dari tak hingga ke r untuk kedua gaya; perhatikan bahwa tanda positif pada k_e q Q/r otomatis menghasilkan energi potensial positif untuk muatan sejenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ketinggian Δy = 4 cm, massa m = 1 g dalam g = 9,81 m/s² memberi ΔU_g = +3,92×10⁻⁴ J; analog dengan q = +2 nC melawan E = 500 V/m sejauh 4 cm memberi ΔU_e = +4,00×10⁻⁸ J. Latihan: jelaskan mengapa muatan negatif yang bergerak searah E justru mengalami kenaikan energi potensial.</p>
  <h4>Batas Cakupan</h4><p>Hanya analogi klasik Newtonian–Coulomb; tidak membahas kelengkungan ruang-waktu relativitas umum.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman tanda pada Bab 2 dan membantu menghindari salah tanda pada partikel bermuatan negatif. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.1); Purcell &amp; Morin (2013, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Menganggap arah gerak spontan selalu menuju potensial V lebih rendah; kaidah itu hanya berlaku untuk muatan positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Energi Potensial Listrik dan Konversi Energi Mekanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan perubahan energi potensial ΔU = −W_e dan menerapkan hukum kekekalan energi mekanik untuk menyelesaikan soal kelajuan tanpa menghitung percepatan.</p>
  <details>
  <summary><h3>A. Definisi Perubahan Energi Potensial Listrik ΔU</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan hubungan tanda baku antara perubahan energi potensial sistem dan usaha gaya listrik internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung ΔU untuk muatan positif maupun negatif yang berpindah di dalam medan seragam maupun tak seragam.</p>
  <h4>Poin bahasan</h4><p>Definisi ΔU = U_b − U_a = −W_e = −∫qE·dl; pembedaan energi potensial milik konfigurasi sistem vs muatan uji; peran usaha luar kuasi-statik W_ext = +ΔU.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔU = −W_e = −q ∫_a^b E · dl [J]; kondisi kuasi-statik (ΔK = 0): W_ext = ΔU [J].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung usaha oleh medan listrik W_e terlebih dahulu; kalikan −1 untuk memperoleh ΔU; verifikasi apakah gaya listrik mendorong perpindahan (ΔU &lt; 0) atau melawan perpindahan (ΔU &gt; 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proton (q = +1,602×10⁻¹⁹ C) bergerak sejauh d = 4,0 cm searah medan seragam E = 500 V/m → W_e = +3,20×10⁻¹⁸ J sehingga ΔU = −3,20×10⁻¹⁸ J. Latihan: hitung ΔU bila yang bergerak sejauh 4,0 cm searah E adalah elektron.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kehilangan energi akibat radiasi elektromagnetik atau tumbukan inelastik.</p>
  <h4>Keterkaitan</h4><p>Mengubah hasil integral usaha Bab 1 menjadi besaran keadaan skalar ΔU untuk definisi V = U/q di Bab 3. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.1); Griffiths (2024, Bab 2.4.1).</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda minus pada ΔU = −W_e sehingga mengira energi potensial naik saat partikel dilepas bebas oleh gaya listrik.</p>
  </details>
  <details>
  <summary><h3>B. Energi Potensial Pasangan Muatan Titik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi energi potensial dua muatan titik dengan titik acuan U(∞) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung energi potensial tarik atau tolak untuk pasangan muatan titik pada jarak pisah r.</p>
  <h4>Poin bahasan</h4><p>Pemilihan titik acuan alami U(∞) = 0; tafsir tanda positif (keadaan tak terikat/tolak-menolak) dan tanda negatif (keadaan terikat/tarik-menarik); perubahan energi saat jarak diubah dari r₁ ke r₂.</p>
  <h4>Definisi &amp; notasi</h4><p>U(r) = k_e q₁ q₂ / r [J] = q₁ q₂ / (4πε₀ r); ε₀ = 8,8541878188×10⁻¹² F/m (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi nilai q₁ dan q₂ beserta tanda aljabarnya langsung ke rumus; perhatikan penyebut berpangkat satu (r, bukan r²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan q₁ = +2,0 nC dan q₂ = −3,0 nC pada jarak r = 5,0 cm memiliki U = k_e(2×10⁻⁹)(−3×10⁻⁹)/0,05 = −1,079×10⁻⁶ J. Latihan: hitung energi luar yang harus diberikan untuk memisahkan keduanya dari 5,0 cm ke 20,0 cm.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk muatan titik statis atau bola bermuatan simetris di luar jari-jarinya; tidak berlaku pada tumpang tindih atomik kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu bata utama energi perakitan sistem multi-muatan di Bab 6. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.1); Purcell &amp; Morin (2013, Bab 2.4).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan r² di penyebut akibat tertukar dengan rumus gaya Coulomb, atau membuang tanda negatif muatan.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Kekekalan Energi Mekanik (K + U = Konstan)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan prinsip skalar K_a + U_a = K_b + U_b untuk menghitung kelajuan akhir partikel tanpa kinematika vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memecahkan persoalan kelajuan akhir atau titik balik partikel bermuatan dalam medan tak seragam.</p>
  <h4>Poin bahasan</h4><p>Transformasi energi potensial menjadi energi kinetik (ΔK = −ΔU); analisis titik balik (K = 0); keunggulan metode energi dibanding integrasi percepatan tak konstan F(r)/m.</p>
  <h4>Definisi &amp; notasi</h4><p>½ m v_a² + U_a = ½ m v_b² + U_b [J]; untuk elektron dari diam dalam ΔV: v = √(2e|ΔV|/m_e) [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dua keadaan awal (a) dan akhir (b); tulis K dan U di kedua keadaan; isolasi variabel yang dicari (v atau r_balik); cek kelajuan akhir terhadap batas klasik 0,1 c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron dilepas dari diam melewati beda potensial +100 V (ΔU = −100 eV = −1,602×10⁻¹⁷ J) → v = √(2e·100/m_e) = 5,931×10⁶ m/s. Latihan: hitung kelajuan proton yang dipercepat dari diam melalui beda potensial 1000 V (cek hasil: 4,377×10⁵ m/s).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan nonrelativistik; koreksi energi kinetik relativistik (γ − 1)mc² dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan persoalan dinamika Buku 18 dan dipakai kembali pada jarak pendekatan terdekat Bab 14. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus kinematika v² = v₀² + 2ax pada medan tak seragam seperti di sekitar muatan titik atau cincin.</p>
  </details>
  <details>
  <summary><h3>D. Energi Potensial dalam Koordinat Medan Seragam (U = qEy)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi energi potensial sederhana di dalam ruang antar-pelat sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan posisi titik balik dan perubahan energi kinetik partikel dalam medan vertikal/horizontal seragam.</p>
  <h4>Poin bahasan</h4><p>Analogi langsung U = mgy; pemilihan bidang nol potensial bebas di pelat bawah atau tengah; perpaduan energi potensial listrik dan gravitasi untuk partikel bermassa makroskopik.</p>
  <h4>Definisi &amp; notasi</h4><p>U(y) = −q E y + U₀ [J] bila E = E ŷ; energi total K + U_listrik + U_grav = konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan arah sumbu y sejajar vektor E; tulis −qEy sesuai tanda muatan; jika ada gravitasi, tambahkan +mgy; gunakan kekekalan energi antara dua ketinggian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proton ditembakkan melawan medan seragam E = 500 V/m dengan energi kinetik awal 20 eV → jarak tempuh maksimum sebelum berhenti d = ΔV/E = 20/500 = 4,00 cm. Latihan: berapa jarak henti partikel alfa (q = +2e) dengan energi awal yang sama?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek tepi (fringing field) dan hambatan udara.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung antara ΔV = Ed (Bab 3) dan dinamika proyektil pada pelat defleksi. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.1–7.2).</p>
  <h4>Kesalahan umum</h4><p>Menulis U = +qEy saat vektor E searah +y sehingga muatan positif seolah naik energinya saat mengikuti arah gaya listrik.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kestabilan Sistem dan Diagram Sumur Potensial</h3></summary>
  <p><strong>Catatan:</strong> Membaca titik kesetimbangan stabil, labil, dan netral dari kurva energi potensial 1D U(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan posisi kesetimbangan dan arah gaya pemulih dari grafik U(x) tanpa menghitung ulang gaya Coulomb.</p>
  <h4>Poin bahasan</h4><p>Hubungan F_x = −dU/dx; minimum lokal (stabil), maksimum lokal (labil), dan kurva datar (netral); analisis energi ikat dan kelajuan lepas sistem muatan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_x = −dU/dx [N]; kesetimbangan: dU/dx = 0; stabil jika d²U/dx² &gt; 0, labil jika d²U/dx² &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar sketsa U(x); cari lokasi lereng nol; periksa kelengkungan kurva untuk menentukan sifat kestabilan; bandingkan garis energi total E_tot terhadap puncak penghalang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua muatan +Q tetap di x = ±10 cm membentuk sumur potensial 1D bagi muatan uji +q di sumbu-x dengan titik minimum stabil di x = 0 (U(0) = 2k_eQq/0,10 m). Latihan: uji mengapa kesetimbangan yang sama di sepanjang sumbu-y bersifat labil.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada analisis grafik 1D; teorema Earnshaw 3D dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan intuisi turunan negatif −dU/dx sebelum generalisasi operator gradien 3D di Bab 10. <em>Sumber:</em> Griffiths (2024, Bab 2.3.1 &amp; Bab 3.1.4); Purcell &amp; Morin (2013, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Mengira benda berada dalam kesetimbangan stabil hanya karena gaya F_x = 0 tanpa memeriksa tanda turunan kedua d²U/dx².</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Potensial Listrik, Beda Potensial, dan Satuan Elektron-Volt</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan besaran skalar potensial listrik V = U/q beserta beda potensial (tegangan) ΔV dan satuan energi mikroskopik elektron-volt (eV).</p>
  <details>
  <summary><h3>A. Definisi Potensial Listrik dan Tegangan (Volt)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan potensial listrik sebagai energi potensial per satuan muatan uji dan menurunkan satuan SI volt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan dengan tegas energi potensial (joule) dari potensial listrik (volt = joule/coulomb).</p>
  <h4>Poin bahasan</h4><p>V = U/q [V = J/C]; independensi V terhadap besar muatan uji q; sifat medan potensial sebagai properti sumber saja (analog dengan E = F/q).</p>
  <h4>Definisi &amp; notasi</h4><p>V(r) = U(r)/q [V]; ΔV = V_b − V_a = ΔU/q = −∫_a^b E · dl [V]; 1 V = 1 J/C = 1 kg·m²/(s³·A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung atau ketahui perubahan energi potensial ΔU untuk muatan q; bagi dengan nilai bertanda q untuk mendapatkan ΔV; pastikan satuan akhir adalah V (bukan J).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika diperlukan usaha luar 6,0×10⁻⁸ J untuk memindahkan muatan +3,0 nC dari titik A ke B, maka V_B − V_A = 6,0×10⁻⁸ / 3,0×10⁻⁹ = +20,0 V. Latihan: tentukan ΔV bila muatan −3,0 nC membutuhkan usaha luar yang sama.</p>
  <h4>Batas Cakupan</h4><p>Bukan membahas sumber tegangan elektrokimia/baterai atau rangkaian hambatan Ohm (cakupan cabang Rangkaian Listrik).</p>
  <h4>Keterkaitan</h4><p>Mengubah besaran energi Bab 2 menjadi besaran sifat ruang V yang siap dihitung untuk semua geometri di Bab 4–9. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Menyebut "energi potensial sebesar 12 volt" atau menganggap tegangan adalah jumlah energi total tanpa mengalikan muatan.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Praktis ΔV = −Ed pada Medan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan integral garis menjadi hubungan aljabar cepat antara beda potensial, kuat medan, dan jarak pisah pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung tegangan antar-pelat atau kuat medan listrik seragam dengan satuan V/m yang setara dengan N/C.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan dimensi 1 N/C = 1 V/m; arah penurunan potensial selalu searah vektor E; hubungan beda potensial nol pada perpindahan tegak lurus medan.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV = V_b − V_a = −E d cos θ [V]; besar |E| = |ΔV|/d [V/m] bila perpindahan sejajar medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan titik berpotensial lebih tinggi (ujung pangkal vektor E); ukur jarak komponen sejajar medan d_∥; kalikan |E|·d_∥ untuk besar beda potensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat sejajar terpisah d = 4,0 cm dengan beda potensial 20,0 V memiliki kuat medan seragam E = 20,0/0,04 = 500 V/m dari pelat positif ke negatif. Latihan: pada medan 25 kV per 4,0 cm, hitung kuat medan E (6,25×10⁵ V/m) dan gaya pada muatan 0,50 μC.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku eksak apabila kuat medan E seragam sepanjang lintasan integrasi.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam desain pelat akselerator Bab 13 dan verifikasi tembus udara. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan kuat medan dengan panjang lintasan miring total alih-alih komponen proyeksi sejajar vektor E.</p>
  </details>
  <details>
  <summary><h3>C. Satuan Elektron-Volt (eV) dan Kelipatannya (keV, MeV, GeV)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan satuan energi praktis fisika atom, nuklir, dan partikel beserta konversi eksaknya berdasarkan SI 2019.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengonversi energi secara cepat antara joule dan elektron-volt serta menghitung energi kinetik ion bermuatan ganda.</p>
  <h4>Poin bahasan</h4><p>Definisi 1 eV sebagai energi yang diperoleh muatan elementer e melewati beda potensial 1 V; nilai eksak e = 1,602176634×10⁻¹⁹ C (CODATA 2022); kelipatan keV, MeV, GeV.</p>
  <h4>Definisi &amp; notasi</h4><p>1 eV = 1,602176634×10⁻¹⁹ J (eksak); 1 keV = 10³ eV; 1 MeV = 10⁶ eV; ΔK = |q|·|ΔV|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk muatan q = n·e melewati ΔV volt, energi dalam eV langsung bernilai n·|ΔV| eV; kalikan 1,602176634×10⁻¹⁹ untuk mengonversi ke joule.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: partikel alfa (q = +2e) dipercepat melewati beda potensial 5,0 kV memperoleh energi kinetik 10,0 keV = 1,602×10⁻¹⁵ J. Latihan: konversi energi ionisasi atom hidrogen 13,6 eV ke joule.</p>
  <h4>Batas Cakupan</h4><p>Bukan satuan tegangan; elektron-volt adalah satuan energi (dimensi M L² T⁻²).</p>
  <h4>Keterkaitan</h4><p>Digunakan intensif pada Bab 13 (akselerator), Bab 14 (hamburan 5 MeV), dan Bab 15 (skala atom). <em>Sumber:</em> NIST CODATA (2022); Ling, Moebs, &amp; Sanny (2016, Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap elektron-volt sebagai satuan muatan atau tegangan, atau lupa mengalikan faktor 2 untuk ion bermuatan +2e.</p>
  </details>
  <details>
  <summary><h3>D. Beda Potensial Fisik vs Potensial Absolut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebebasan pergeseran konstanta potensial V′(r) = V(r) + C tanpa mengubah medan listrik fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan hanya beda potensial ΔV yang terukur secara fisik di voltmeter.</p>
  <h4>Poin bahasan</h4><p>Invariansi medan listrik E = −∇(V + C) = −∇V (sifat gauge elektrostatik paling sederhana); contoh acuan tanah (ground = 0 V) dalam laboratorium vs V(∞) = 0 dalam teori.</p>
  <h4>Definisi &amp; notasi</h4><p>V′(r) = V(r) + C → ΔV′ = V′(b) − V′(a) = V(b) − V(a); konstanta C [V] sembarang namun seragam di seluruh ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa perubahan titik acuan hanya menggeser seluruh kurva V secara vertikal tanpa mengubah kemiringan dV/dr maupun beda tinggi antar-titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila potensial pelat negatif digeser dari 0 V ke −10 V sehingga pelat positif menjadi +10 V, beda potensial tetap 20 V dan kuat medan E = 20/0,04 = 500 V/m tidak berubah. Latihan: tentukan nilai C agar potensial di r = 10 cm dari muatan +5 nC tepat bernilai 0 V.</p>
  <h4>Batas Cakupan</h4><p>Invariansi gauge penuh elektrodinamika dinamis (potensial vektor A dan transformasi χ) dibahas pada rumpun Elektrodinamika Klasik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan konvensi titik acuan di Bab 4C dan syarat batas Laplace di Bab 16. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai potensial tunggal di satu titik (mis. "potensial 50 V") bermakna mutlak tanpa menyebut titik acuannya.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Beda Potensial dan Kepekaan Instrumen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja dasar voltmeter ideal (impedansi sangat besar) dan elektroskop dalam mengukur beda potensial statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan pengukuran tegangan rangkaian elektronik biasa dari pengukuran potensial elektrostatik bermuatan kecil.</p>
  <h4>Poin bahasan</h4><p>Syarat arus bocor sangat kecil agar tidak mengubah muatan sumber; peran resistansi input tinggi (≥10¹² Ω pada elektrometer); perbedaan efek pembebanan (loading effect).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus bocor I_bocor = ΔV/R_in [A]; syarat pengukuran tak mengganggu: ΔQ = I_bocor·t ≪ Q_sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir muatan sumber Q dan tegangan perkiraan ΔV; hitung laju kebocoran ΔV/R_in untuk menentukan apakah alat ukur biasa (R_in = 10 MΩ) layak dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola terisolasi bermuatan Q = 80 nC pada V = 1500 V yang dihubungkan ke voltmeter 10 MΩ akan mengalirkan arus awal 0,15 mA dan mengosongkan muatan dalam ~0,5 ms. Latihan: hitung arus awal bila digunakan elektrometer dengan R_in = 10¹⁴ Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sirkuit penguat operasional (op-amp) atau kalibrasi elektronik multimeter.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks eksperimen nyata bagi konsep beda potensial teoretis Bab 3 dan batas keamanan Bab 18. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan voltmeter biasa secara langsung ke benda isolator bermuatan statis lalu menyimpulkan benda tersebut tidak bermuatan karena pembacaan cepat turun ke nol.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Hubungan Segi Empat Elektrostatika: q, F, E, U, dan V</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh besaran dasar elektrostatika dalam satu diagram hubungan skalar–vektor yang mudah dihafal dan diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu berpindah secara akurat antara F, E, U, dan V melalui operasi kali/bagi q, integral garis, atau turunan negatif.</p>
  <h4>Poin bahasan</h4><p>Peta transformasi: F ↔ E (faktor q), U ↔ V (faktor q), E ↔ V (integral garis / gradien), dan F ↔ U (integral usaha / turunan); pengelompokan besaran vektor vs skalar.</p>
  <h4>Definisi &amp; notasi</h4><p>F = qE; U = qV; ΔV = −∫E·dl; E = −∇V; ΔU = −∫F·dl; F = −∇U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menyelesaikan soal, petakan besaran yang diketahui dan ditanyakan pada segi empat ini; pilih jalur terpendek lewat besaran skalar V bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mencari laju elektron dari muatan sumber +5 nC di r = 10 cm, gunakan V = 449,38 V → ΔU = −eV → v tanpa menghitung gaya Coulomb. Latihan: susun tabel dimensi SI untuk kelima besaran tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada rezim elektrostatik (medan konservatif).</p>
  <h4>Keterkaitan</h4><p>Menjadi kompas navigasi konseptual dari Bab 4 hingga Bab 19 buku ini. <em>Sumber:</em> Griffiths (2024, Bab 2.3.5); Ling, Moebs, &amp; Sanny (2016, Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan rumus vektor (mis. mengira V memiliki arah seperti E) atau menggunakan faktor 1/r² untuk potensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Potensial Muatan Titik dan Konvensi Titik Acuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan ekspresi potensial V(r) = k_e q/r untuk satu muatan titik serta mengkaji secara teliti kapan titik acuan di tak hingga boleh atau tidak boleh digunakan.</p>
  <details>
  <summary><h3>A. Derivasi Potensial Muatan Titik dari Integral Garis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan V(r) = q/(4πε₀r) langsung dari integral garis medan Coulomb dengan acuan V(∞) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengikuti langkah integrasi radial 1/r² hingga memperoleh fungsi 1/r tanpa kesalahan tanda.</p>
  <h4>Poin bahasan</h4><p>Pemilihan jalur radial lurus dari r_ref = ∞ menuju titik r; evaluasi antiturunan ∫r⁻² dr = −1/r; pencocokan tanda positif untuk muatan sumber positif.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r) = −∫_∞^r (k_e q/r′²) dr′ = k_e q/r [V]; peluruhan lebih lambat (1/r) dibandingkan kuat medan E (1/r²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dl = dr′ r̂; lakukan integrasi dari ∞ ke r; evaluasi [1/r′]_∞^r = 1/r − 0; kalikan dengan k_e q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan titik q = +5,0 nC pada jarak r = 10,0 cm menghasilkan V = (8,987552×10⁹)(5×10⁻⁹)/0,10 = +449,38 V. Latihan: hitung V pada r = 25,0 cm dan bandingkan rasio penurunannya terhadap rasio penurunan E.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku di titik singular tepat r = 0 (tempat V → ±∞ untuk model muatan titik ideal).</p>
  <h4>Keterkaitan</h4><p>Menjadi fungsi Green elektrostatik paling dasar bagi superposisi Bab 5 dan integrasi kontinu Bab 8–9. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Lupa meniadakan tanda negatif integral dengan tanda negatif hasil antiturunan −1/r.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi Fisis Tanda Positif dan Negatif Potensial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna grafis bukit potensial (q &gt; 0) dan sumur potensial (q &lt; 0) terhadap arah kerja luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprediksi arah perpindahan alami muatan positif maupun negatif berdasarkan tanda gradien potensial.</p>
  <h4>Poin bahasan</h4><p>Potensial positif menolak muatan uji positif (memerlukan usaha positif untuk mendekat); potensial negatif membentuk sumur tarik bagi muatan positif; pembalikan peran untuk muatan uji negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>V &gt; 0 bila q &gt; 0 (bukit hiperbolik); V &lt; 0 bila q &lt; 0 (sumur hiperbolik); syarat acuan V(∞) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda muatan sumber q untuk menentukan apakah kurva V(r) berada di atas atau bawah sumbu horizontal; tentukan gaya pada q₀ dari tanda −q₀(dV/dr).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan −5,0 nC menghasilkan V = −449,38 V di r = 10 cm; elektron (q = −e) yang ditempatkan di sana memiliki U = +449,38 eV sehingga terdorong menjauhi sumber. Latihan: sketsa kurva V(r) untuk +5 nC dan −5 nC pada sumbu sama.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi berlaku untuk distribusi tunggal terisolasi dengan acuan V(∞) = 0.</p>
  <h4>Keterkaitan</h4><p>Menguatkan intuisi topografi ekuipotensial pada Bab 11. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3).</p>
  <h4>Kesalahan umum</h4><p>Menganggap potensial negatif berarti energi kinetik bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Acuan V(∞) = 0 Gagal Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi distribusi muatan tak terhingga yang menyebabkan integral dari ∞ divergen sehingga wajib memakai acuan berhingga r₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan mengapa kawat lurus tak hingga dan bidang datar tak hingga tidak dapat diberi V(∞) = 0.</p>
  <h4>Poin bahasan</h4><p>Divergensi logaritmik ∫dr/r untuk kawat tak hingga; divergensi linear ∫dz untuk bidang tak hingga; pemilihan titik acuan r₀ berhingga yang tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kawat tak hingga: V(r) = −(λ/(2πε₀)) ln(r/r₀) [V]; Bidang tak hingga: V(z) = −(σ/(2ε₀))|z − z₀| [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji konvergensi integral ∫_r^∞ E(r′) dr′; jika hasil divergen, tetapkan posisi acuan r₀ &gt; 0 dengan V(r₀) = 0 dan nyatakan hasil dalam beda potensial V(r) − V(r₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat panjang λ = 3,0 nC/m dengan r₁ = 2,0 cm dan r₂ = 10,0 cm memiliki beda potensial V(10 cm) − V(2 cm) = −(3×10⁻⁹/(2πε₀)) ln(5) = −86,79 V. Latihan: tunjukkan bahwa untuk kawat hingga L, V(∞) = 0 tetap sah.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh penurunan geometri garis dilakukan di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan matematis serius sebelum masuk ke distribusi kontinu Bab 8–9. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan batas r_ref = ∞ ke dalam fungsi ln(r/r_ref) sehingga menghasilkan nilai tak hingga tak terdefinisi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Profil Jarak V(r) ~ 1/r vs E(r) ~ 1/r²</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju peluruhan medan dan potensial terhadap perubahan skala jarak r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengestimasi dampak penggandaan atau pembagian jarak pada nilai potensial dibanding kuat medan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan eksponen jarak: V ∝ r⁻¹ turun 2× saat r digandakan, sedangkan E ∝ r⁻² turun 4×; implikasi terhadap jangkauan pengaruh potensial.</p>
  <h4>Definisi &amp; notasi</h4><p>V(kr)/V(r) = 1/k; E(kr)/E(r) = 1/k² untuk faktor pengali jarak k &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan proporsionalitas cepat tanpa menghitung ulang k_e q setiap kali jarak berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di r = 10 cm, q = +5 nC memberi V = 449,38 V dan E = 4493,8 V/m; saat jarak menjadi r = 50 cm (5×), V turun menjadi 89,88 V (1/5×) sedangkan E turun menjadi 179,75 V/m (1/25×). Latihan: hitung rasio V/E untuk muatan titik dan tafsirkan satuan serta maknanya.</p>
  <h4>Batas Cakupan</h4><p>Rasio V/E = r hanya berlaku untuk satu muatan titik terisolasi dengan V(∞) = 0.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca memverifikasi kewajaran hasil angka pada Bab 5 dan Bab 7. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hukum V = Er yang hanya berlaku pada medan seragam untuk menghitung potensial muatan titik.</p>
  </details>
  <details>
  <summary><h3>E. Singularitas r = 0 dan Pemodelan Ukuran Muatan Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan model muatan titik pada r → 0 dan cara menghindari energi diri tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan singularitas matematis muatan titik dari potensial hingga pada kulit atau bola bermuatan berjari-jari R.</p>
  <h4>Poin bahasan</h4><p>Energi potensial menuju ∞ saat r → 0 pada muatan titik; penghilangan singularitas pada kulit bola konduktor atau distribusi proton berjari-jari R_p ~ 0,84 fm; batas klasik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kulit bola jari-jari R: V_maks = k_e Q/R [V] (terhingga di seluruh ruang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti model muatan titik dengan bola/kulit berjari-jari R bila titik pengamatan mendekati ukuran fisik objek sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan Q = 10 nC pada titik r → 0 memberi V → ∞, tetapi bila tersebar pada bola R = 10 cm potensial maksimumnya terhingga yakni 898,76 V. Latihan: taksir potensial di permukaan inti proton dengan R_p ≈ 0,84 fm.</p>
  <h4>Batas Cakupan</h4><p>Renormalisasi energi diri elektron dalam elektrodinamika kuantum (QED) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan profil potensial kontinu bola pada Bab 9D. <em>Sumber:</em> Griffiths (2024, Bab 2.4.4); Jackson (1999, Bab 1.1).</p>
  <h4>Kesalahan umum</h4><p>Menganggap potensial tepat di tengah proton atau elektron nyata bernilai tak hingga dalam fisika eksperimen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Prinsip Superposisi Skalar untuk Sistem Muatan Diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan keunggulan terbesar potensial listrik: penjumlahan skalar aljabar biasa V = Σ k_e q_i/r_i tanpa menguraikan komponen vektor.</p>
  <details>
  <summary><h3>A. Superposisi Skalar V(r) = Σ k_e q_i / r_i</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa sifat linear medan E langsung menurunkan sifat superposisi aljabar murni bagi potensial V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung potensial listrik di satu titik akibat sistem tiga hingga empat muatan titik secara cepat.</p>
  <h4>Poin bahasan</h4><p>Penurunan V(r) = −∫(ΣE_i)·dl = ΣV_i(r); ketiadaan sudut proyeksi cos θ dan sin θ; syarat konsistensi titik acuan V(∞) = 0 bagi seluruh suku.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r) = k_e Σ_{i=1}^N q_i / |r − r_i| [V]; jarak skalar r_i = √[(x−x_i)² + (y−y_i)² + (z−z_i)²].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak lurus positif r_i dari masing-masing muatan sumber ke titik pengamatan; evaluasi suku bertanda k_e q_i/r_i; jumlahkan seluruh suku secara aljabar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua muatan q₁ = +4 nC di (−3 cm, 0) dan q₂ = −2 nC di (+3 cm, 0) pada titik (0, 4 cm) memiliki r₁ = r₂ = 5 cm → V = k_e(4−2)×10⁻⁹/0,05 = +359,50 V. Latihan: hitung V di titik asal (0, 0).</p>
  <h4>Batas Cakupan</h4><p>Semua suku wajib memakai titik acuan nol yang sama (umumnya tak hingga).</p>
  <h4>Keterkaitan</h4><p>Memangkas beban aljabar dibanding superposisi vektor Buku 18 dan dipakai kembali pada Bab 7 dan Bab 8. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3); Griffiths (2024, Bab 2.3.2).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguraikan potensial menjadi komponen V_x dan V_y atau memasukkan nilai negatif ke dalam jarak r_i.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Simetri dan Pembatalan Potensial Nol (V = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tempat kedudukan titik dan bidang berpotensial nol pada sistem dua muatan tak sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa himpunan titik V = 0 untuk (+q₁, −q₂) membentuk bidang datar atau bola Apollonius.</p>
  <h4>Poin bahasan</h4><p>Kasus dipol (+q, −q) dengan bidang ekuipotensial V = 0 tepat di tengah; kasus tak sama (+4q, −q) yang menghasilkan bola tertutup V = 0; pembedaan V = 0 dari E = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat V = 0: q₁/r₁ + q₂/r₂ = 0 → r₁/r₂ = |q₁/q₂| (persamaan bola Apollonius bila |q₁| ≠ |q₂|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan posisi muatan pada sumbu x; tulis r₁ = √((x−x₁)²+y²+z²) dan r₂ = √((x−x₂)²+y²+z²); kuadratkan persamaan r₁/r₂ = k untuk memperoleh pusat dan jari-jari bola.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan +4 nC di x = 0 dan −1 nC di x = 6 cm memiliki dua titik V = 0 pada sumbu-x di x = 4,8 cm dan x = 8,0 cm (membentuk bola berpusat di x = 6,4 cm berjari-jari 1,6 cm). Latihan: uji bahwa E ≠ 0 di titik x = 4,8 cm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem dua muatan titik; permukaan ekuipotensial umum dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mempertegas pembedaan krusial antara V = 0 dan E = 0 yang disambungkan ke metode bayangan di Buku 23. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.2); Griffiths (2024, Bab 2.3.2).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa titik berpotensial nol pasti memiliki medan listrik nol, atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Menghitung V Jauh Lebih Ringkas daripada E</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kompleksitas komputasi antara mencari E langsung vs menghitung V lalu mengambil −∇V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan strategi perhitungan mana yang paling efisien untuk sistem N muatan diskret.</p>
  <h4>Poin bahasan</h4><p>Jumlah operasi per muatan: E memerlukan 3 komponen vektor dengan pangkat 3 di penyebut; V hanya 1 skalar dengan pangkat 1 di penyebut; penerapan aturan ini pada kalkulasi numerik dan analitis.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya hitung N muatan: E → 3N evaluasi vektor; V → N evaluasi skalar (3× lebih ringkas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika ditanya kuat medan di seluruh ruang dari distribusi rumit, prioritaskan mencari fungsi skalar V(x,y,z) terlebih dahulu lalu terapkan turunan parsial di Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bujur sangkar 4 muatan (+q di keempat sudut, sisi 10 cm, q = 2 nC), potensial di pusat cukup 4×k_eq/(0,05√2) = 1016,8 V tanpa menguraikan sudut 45°. Latihan: hitung V di titik tengah salah satu sisi bujur sangkar tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penurunan E dari V membutuhkan fungsi V(x,y,z) di seluruh lingkungan titik, bukan hanya nilai angka V di satu titik tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi teknik gradien pada Bab 10. <em>Sumber:</em> Griffiths (2024, Bab 2.3.1); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menurunkan nilai angka tunggal V = 1016,8 V terhadap ruang untuk mengklaim E = 0.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Numerik Potensial 2D pada Kisi Diskret</h3></summary>
  <p><strong>Catatan:</strong> Menyusun algoritma grid sederhana untuk memetakan kontur potensial dari sekumpulan muatan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprogram atau menabulasi nilai V(x_i, y_j) pada kisi 2D serta menangani pemotongan nilai di dekat singularitas.</p>
  <h4>Poin bahasan</h4><p>Pembentukan mesh koordinat (x, y); pencegahan pembagian nol menggunakan jarak lembut (softening length) ε; pencetakan nilai kontur berjarak tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>V_grid(x,y) = k_e Σ q_i / √[(x−x_i)² + (y−y_i)² + ε²] [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih batas domain plot dan resolusi Δx; tetapkan parameter potong ε ≈ 0,02·Δx; evaluasi V di tiap simpul kisi; simpan rentang nilai untuk menggambar garis ekuipotensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua muatan ±1 nC di (±1 m, 0) dengan titik amat di (0,5 m; 0,5 m) memiliki r₁ = √2,5 ≈ 1,581 m dan r₂ = √0,5 ≈ 0,707 m → V = −7,02 V. Latihan: hitung nilai V di titik simetris (−0,5 m; 0,5 m).</p>
  <h4>Batas Cakupan</h4><p>Bukan tutorial pustaka visualisasi tertentu; berfokus pada struktur perhitungan fisika dan stabilitas numerik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman peta kontur ekuipotensial Bab 11 dan metode relaksasi kisi Bab 17. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.5).</p>
  <h4>Kesalahan umum</h4><p>Menaruh simpul kisi tepat di atas posisi muatan sumber tanpa pemotongan sehingga menghasilkan nilai tak hingga (NaN/Inf).</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Multi-Muatan dalam Koordinat 3D</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan satu perhitungan lengkap 3D menggunakan koordinat Kartesian untuk empat muatan tak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung jarak Euklides 3D dan potensial neto di titik sembarang tanpa kekeliruan tanda.</p>
  <h4>Poin bahasan</h4><p>Penerapan teorema Pythagoras 3D untuk setiap pasangan titik; verifikasi konsistensi urutan magnitudo hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>r_i = √[(x−x_i)² + (y−y_i)² + (z−z_i)²]; V = k_e Σ q_i/r_i [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel ringkas berisi koordinat sumber, Δx, Δy, Δz, r_i, dan kontribusi V_i = k_e q_i/r_i; jumlahkan kolom V_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan +3 nC di (0,0,0), −2 nC di (0,3;0;0) m, dan +1 nC di (0;0,4;0) m diukur di titik (0;0;0,4) m memberi jarak 0,4 m; 0,5 m; 0,566 m → V = 67,41 − 35,95 + 15,89 = +47,35 V. Latihan: hitung usaha yang diperlukan memindahkan elektron dari titik asal ke titik (0;0;0,4) m.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk muatan diskret terisolasi di ruang hampa.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan muatan diskret dan menyiapkan energi perakitan sistem pada Bab 6. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3).</p>
  <h4>Kesalahan umum</h4><p>Membulatkan jarak antara terlalu dini (mis. 0,566 menjadi 0,6) sehingga menggeser nilai potensial akhir lebih dari beberapa persen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Energi Perakitan Sistem Muatan dan Interpretasi Fisis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas energi pasangan muatan menjadi energi total perakitan sistem N muatan beserta pembedaan energi perakitan diskret dan energi kontinu.</p>
  <details>
  <summary><h3>A. Energi Total Sistem Tiga Muatan dan Penghitungan Pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi potensial elektrostatik total dengan menjumlahkan setiap pasangan unik tanpa penghitungan ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung usaha luar total untuk menyusun tiga muatan dari posisi saling tak hingga menuju konfigurasi segitiga.</p>
  <h4>Poin bahasan</h4><p>Prosedur perakitan berurutan: muatan pertama gratis (W₁ = 0), muatan kedua melawan V₁, muatan ketiga melawan V₁ + V₂; jumlah pasangan unik N(N−1)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>U_tot = ½ Σ_{i=1}^N Σ_{j≠i} k_e q_i q_j / r_{ij} = Σ_{i&lt;j} k_e q_i q_j / r_{ij} [J].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh pasangan unik (1,2), (1,3), (2,3); hitung energi tiap pasangan beserta tandanya; jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: segitiga sama sisi sisi a = 10 cm berisi q₁ = +2 nC, q₂ = +3 nC, q₃ = −4 nC → U_tot = k_e(6 − 8 − 12)×10⁻¹⁸/0,10 = −1,258×10⁻⁶ J. Latihan: hitung energi tambahan bila muatan keempat +1 nC dibawa ke pusat segitiga tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk perakitan kuasi-statik tanpa emisi radiasi.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi energi pasangan Bab 2B menuju rumus umum N muatan Bab 6B. <em>Sumber:</em> Griffiths (2024, Bab 2.4.1); Purcell &amp; Morin (2013, Bab 2.4).</p>
  <h4>Kesalahan umum</h4><p>Menghitung kedua urutan pasangan (1,2) dan (2,1) tanpa faktor ½ sehingga hasil akhir dua kali lipat terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Umum N Muatan dalam Bentuk Potensial V_i</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan kembali energi total perakitan dalam bentuk kompak ½ Σ q_i V(r_i) dan menjelaskan asal faktor setengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan ekuivalensi bentuk pasangan unik dengan bentuk perkalian setengah q_i V_i.</p>
  <h4>Poin bahasan</h4><p>Definisi V(r_i) sebagai potensial akibat seluruh muatan lain selain q_i itu sendiri; asal faktor ½ untuk menghilangkan penghitungan ganda interaksi timbal-balik.</p>
  <h4>Definisi &amp; notasi</h4><p>U = ½ Σ_{i=1}^N q_i V_i(r_i) [J], dengan V_i(r_i) = Σ_{j≠i} k_e q_j / r_{ij}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung potensial lokal yang dirasakan setiap muatan dari semua tetangganya (tanpa diri sendiri); kalikan q_i; jumlahkan lalu bagi dua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga Subbab 6A, V₁ = k_e(3−4)×10⁻⁹/0,10 = −89,88 V, V₂ = −179,75 V, V₃ = +449,38 V → ½(2(−89,88)+3(−179,75)−4(449,38))×10⁻⁹ = −1,258×10⁻⁶ J. Latihan: verifikasi hasil ini pada bujur sangkar 4 muatan identik +q sisi a.</p>
  <h4>Batas Cakupan</h4><p>Syarat wajib j ≠ i mencegah munculnya suku energi diri tak hingga pada muatan titik.</p>
  <h4>Keterkaitan</h4><p>Menjadi bentuk langsung yang mudah diperluas ke distribusi kontinu Bab 6D. <em>Sumber:</em> Griffiths (2024, Bab 2.4.1); Jackson (1999, Bab 1.11).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan potensial diri muatan i ke dalam V_i atau melupakan faktor ½ di depan penjumlahan.</p>
  </details>
  <details>
  <summary><h3>C. Energi Kisi Kristal Ionik Sederhana (Gagasan Konstanta Madelung)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep energi perakitan untuk menaksir energi ikat pasangan ion 1D seperti rantai Na⁺Cl⁻.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung deret berganti tanda energi satu ion dalam rantai 1D tak hingga dan mengenali asal kestabilan kristal ionik.</p>
  <h4>Poin bahasan</h4><p>Interaksi ion pusat dengan tetangga pertama (−2/a), kedua (+2/2a), ketiga (−2/3a); deret ln(2) untuk konstanta Madelung 1D α₁ = 2 ln 2 ≈ 1,386.</p>
  <h4>Definisi &amp; notasi</h4><p>U_ion(1D) = −(2 ln 2) k_e e²/a ≈ −1,386 k_e e²/a [J]; jarak antar-ion tetangga a [m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis deret selang-seling sumbangan pasangan berdasarkan jarak integer k·a; kenali deret Mercator Σ(−1)^{k−1}/k = ln 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada jarak ionik khas a = 0,282 nm (NaCl), estimasi 1D memberi U ≈ −7,07 eV per pasangan ion. Latihan: jumlahkan tiga suku pertama deret 1D dan bandingkan persen selisihnya terhadap 2 ln 2.</p>
  <h4>Batas Cakupan</h4><p>Model elektrostatik murni tanpa gaya tolak jangka pendek Born–Mayer (prinsip eksklusi Pauli) maupun geometri 3D penuh.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan aplikasi nyata energi perakitan Bab 6A–B pada fisika zat padat. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.4).</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung tarikan dua tetangga terdekat (−2) lalu melupakan tolakan dari tetangga kedua (+1).</p>
  </details>
  <details>
  <summary><h3>D. Energi Distribusi Kontinu U = ½ ∫ ρ V dτ</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan perumuman integral energi perakitan bagi muatan kontinu tanpa merambah pembahasan rapat energi medan ½ε₀E².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung energi elektrostatik untuk merakit kulit bola maupun bola pejal bermuatan seragam.</p>
  <h4>Poin bahasan</h4><p>Penggantian Σ q_i → ∫ ρ dτ (atau ∫ σ dA); konfirmasi ketiadaan singularitas pada distribusi kontinu halus; hasil klasik U = 3k_eQ²/(5R) untuk bola pejal.</p>
  <h4>Definisi &amp; notasi</h4><p>U = ½ ∫ ρ(r) V(r) dτ = ½ ∫ σ(r) V(r) dA [J]; bola pejal seragam: U = (3/5) k_e Q²/R; kulit bola: U = ½ k_e Q²/R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan fungsi potensial V(r) di dalam/permukaan objek sumber; substitusikan ke ½∫ρVdτ; integralkan pada seluruh volume objek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kulit bola Q = 10 nC, R = 10 cm (V_permukaan = 898,76 V) memiliki energi perakitan U = ½QV = 4,494×10⁻⁶ J; bola pejal sama memiliki U = 5,393×10⁻⁶ J (20% lebih besar). Latihan: hitung selisih energi perakitan keduanya dalam joule.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus rapat energi ruang u = ½ε₀E² maupun kapasitansi (diserahkan penuh ke Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menjembatani perakitan diskret Bab 6B menuju aplikasi energi medan pada Buku 21. <em>Sumber:</em> Griffiths (2024, Bab 2.4.2); Purcell &amp; Morin (2013, Bab 2.4).</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai faktor ½ atau menggunakan V di permukaan luar untuk seluruh volume dalam bola pejal.</p>
  </details>
  <details>
  <summary><h3>E. Pembedaan Energi Interaksi Eksternal vs Energi Diri Sistem</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan usaha memindahkan muatan terhadap medan luar tetap dari energi internal untuk membentuk sumber medan itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghindari kesalahan pencampuran rumus qV (medan luar) dan ½Σq_iV_i (perakitan sistem).</p>
  <h4>Poin bahasan</h4><p>Kasus dua muatan di dalam medan luar tetap E_ext; total energi U_tot = U_int + U_ext; peranan penting pada interaksi dipol dalam medan luar.</p>
  <h4>Definisi &amp; notasi</h4><p>U_tot = U_12 + q₁ V_ext(r₁) + q₂ V_ext(r₂) [J] (tanpa faktor ½ pada suku eksternal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan komponen energi sumber tetap (dianggap sudah tersedia sebelumnya) dari energi perakitan antar-muatan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua muatan ±2 nC terpisah d = 1 cm dalam medan luar seragam E = 500 V/m; energi internal U_12 = −3,595×10⁻⁶ J sedangkan energi interaksi eksternal bergantung pada sudut orientasi dipol (−p·E). Latihan: jelaskan mengapa suku −p·E tidak memiliki faktor ½.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pendekatan medan eksternal kaku (sumber medan luar tidak berubah akibat kehadiran muatan uji).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan energi potensial dipol U = −p·E pada Bab 7D. <em>Sumber:</em> Griffiths (2024, Bab 2.4.1 &amp; Bab 4.1.3).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan faktor ½ pada suku energi eksternal qV_ext atau menghilangkan U_12 saat menghitung kerja penuh pembentukan dipol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Potensial Dipol Listrik dan Ekspansi Multipol Orde Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan kesederhanaan skalar V untuk menurunkan potensial dipol, kvadrupol, dan ekspansi polinomial Legendre orde awal tanpa aljabar vektor rumit.</p>
  <details>
  <summary><h3>A. Potensial Dipol Eksak dan Pendekatan Jauh (1/r²)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan potensial dipol listrik V(r, θ) = k_e p cos θ / r² pada jarak r ≫ d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung potensial dipol pada sudut sumbu, sudut miring, dan bidang ekuatorial.</p>
  <h4>Poin bahasan</h4><p>Ekspansi binomial jarak r₊ dan r₋ pada jarak r ≫ d; perbandingan peluruhan potensial dipol (1/r²) terhadap potensial monopol (1/r) dan medan dipol (1/r³).</p>
  <h4>Definisi &amp; notasi</h4><p>V_dip(r, θ) = (k_e p cos θ)/r² = (k_e p · r̂)/r² [V]; p = q d [C·m]; θ sudut antara vektor p dan r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hampiran r₋ − r₊ ≈ d cos θ dan r₊ r₋ ≈ r² untuk r ≫ d; substitusi ke V = k_e q(r₋ − r₊)/(r₊ r₋).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dipol p = 4,0×10⁻¹² C·m pada jarak r = 10 cm menghasilkan V = 3,60 V di sumbu (θ = 0°), V = 1,80 V di θ = 60°, dan V = 0 di ekuator (θ = 90°). Latihan: hitung galat relatif hampiran dipol bila d = 1 cm dan r = 10 cm.</p>
  <h4>Batas Cakupan</h4><p>Hampiran hanya sah bila r ≫ d; untuk r mendekati d wajib memakai superposisi dua suku Bab 5A.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan derivasi cepat medan vektor dipol melalui gradien polar pada Bab 10C. <em>Sumber:</em> Griffiths (2024, Bab 3.4.1); Ling, Moebs, &amp; Sanny (2016, Bab 7.3).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 1/r³ untuk potensial dipol akibat tertukar dengan rumus medan listrik dipol.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Kvadrupol Linear dan Peluruhan 1/r³</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan ekspansi binomial orde kedua untuk menghitung potensial sistem netral tak berdipol (+q, −2q, +q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung potensial aksial kvadrupol eksak maupun terpotong serta menilai akurasi hampiran 1/r³.</p>
  <h4>Poin bahasan</h4><p>Pembatalan momen monopol (Q = 0) dan dipol (p = 0); kemunculan suku dominan 1/r³ pada sumbu; pengenalan fungsi sudut P₂(cos θ) = ½(3cos²θ − 1).</p>
  <h4>Definisi &amp; notasi</h4><p>V_quad(z) = 2 k_e q a²/z³ [V] (pada sumbu z ≫ a); rumus sudut umum: V_2 = (k_e Q_zz/r³)·½(3cos²θ − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga suku eksak k_e q[1/(z−a) + 1/(z+a) − 2/z]; bandingkan terhadap rumus asimtotik 2k_e q a²/z³; hitung galat relatif ~(a/z)².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: q = 2,0 nC, a = 2,0 mm, z = 2,0 cm (z/a = 10) memberi V_eksak = 18,157 V dan V_asimtotik = 17,975 V (galat 1,00%). Latihan: tentukan sudut θ tempat potensial kvadrupol bernilai nol (54,7°).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada kvadrupol aksial simetris; tensor kvadrupol 3×3 penuh dibahas pada elektrodinamika lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hierarki multipol yang dipakai pada ekspansi Legendre Subbab 7C. <em>Sumber:</em> Jackson (1999, Bab 4.1); Griffiths (2024, Bab 3.4.1).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan potensial nol di seluruh ruang karena baik muatan neto maupun momen dipol sama-sama nol.</p>
  </details>
  <details>
  <summary><h3>C. Gagasan Ekspansi Multipol dan Polinomial Legendre</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan deret 1/r^{l+1} yang menyatukan monopol (l=0), dipol (l=1), dan kvadrupol (l=2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprediksi pangkat peluruhan potensial orde dominan hanya dari sifat simetri muatan dan dipol sistem.</p>
  <h4>Poin bahasan</h4><p>Peran 1/|r − r′| sebagai fungsi pembangkit polinomial Legendre P_l(cos γ); daftar P₀ = 1, P₁ = cos γ, P₂ = ½(3cos²γ − 1); ketergantungan momen terhadap pemilihan titik asal.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r) = (1/(4πε₀)) Σ_{l=0}^∞ r⁻^{l+1} ∫ r′^l P_l(cos γ) ρ(r′) dτ′ [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa berturut-turut: apakah Q ≠ 0 (l=0 dominan)? Jika Q = 0, apakah p ≠ 0 (l=1 dominan)? Jika p = 0, lanjut ke l=2 (kvadrupol).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada jarak r = 10d dari suatu distribusi, nisbah kontribusi l=2 terhadap l=0 berskala ~10⁻² (1%), menjelaskan keakuratan hampiran medan jauh. Latihan: tuliskan ekspresi P₀, P₁, P₂ untuk sudut γ = 0° dan 90°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian ortogonalitas Legendre atau harmonik bola Y_lm penuh.</p>
  <h4>Keterkaitan</h4><p>Menyediakan bahasa formal penghubung antara buku pengantar (Griffiths) dan pascasarjana (Jackson). <em>Sumber:</em> Griffiths (2024, Bab 3.4.1); Jackson (1999, Bab 4.1).</p>
  <h4>Kesalahan umum</h4><p>Mengira momen dipol selalu bebas dari pemilihan titik asal padahal hanya bebas asal bila muatan neto Q = 0.</p>
  </details>
  <details>
  <summary><h3>D. Energi Potensial Dipol dalam Medan Luar (U = −p·E)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan energi orientasi dipol U = −pE cos θ dalam medan listrik seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan kerja yang diperlukan memutar molekul polar dari posisi sejajar ke berlawanan arah medan.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan stabil (θ = 0°, U = −pE), netral energi (θ = 90°, U = 0), dan labil (θ = 180°, U = +pE); konsistensi dengan torsi τ = −dU/dθ = −pE sin θ.</p>
  <h4>Definisi &amp; notasi</h4><p>U = −p · E = −p E cos θ [J]; kerja luar memutar dari θ₁ ke θ₂: W_ext = p E (cos θ₁ − cos θ₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan sudut θ antara arah p dan E; evaluasi −pE cos θ; hitung selisih U(θ₂) − U(θ₁) untuk kerja putar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dipol p = 4,0×10⁻¹² C·m dalam medan E = 2000 V/m membutuhkan usaha luar W = 2pE = 1,60×10⁻⁸ J untuk berputar dari 0° ke 180°. Latihan: hitung usaha putar dari 0° ke 90°.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada medan seragam; dalam medan tak seragam timbul gaya translasi F = (p·∇)E.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan konsep torsi dipol dari Buku 18 ke kerangka energi penuh. <em>Sumber:</em> Griffiths (2024, Bab 4.1.3); Ling, Moebs, &amp; Sanny (2016, Bab 5.5).</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif pada U = −p·E sehingga menganggap posisi θ = 0° adalah energi tertinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan Potensial Molekul Polar dan Jangkauan Gaya</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi hubungan skala potensial dipol dengan interaksi antarmolekul dan energi termal k_B T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai kapan energi orientasi dipol cukup kuat mengalahkan pengacakan termal pada suhu ruang.</p>
  <h4>Poin bahasan</h4><p>Energi termal khas k_B T ≈ 0,0257 eV pada T = 298 K; perbandingan U_dip = pE terhadap k_B T; alasan polarisasi gas polar pada medan laboratorium lemah hanya menyelaraskan fraksi kecil molekul.</p>
  <h4>Definisi &amp; notasi</h4><p>k_B = 1,380649×10⁻²³ J/K (eksak); U_termal(298 K) = 4,11×10⁻²¹ J ≈ 0,0257 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi maksimum interaksi pE dalam joule; bagi dengan k_B T untuk memperoleh rasio nir-dimensi α = pE/(k_B T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: molekul HCl (p = 3,60×10⁻³⁰ C·m) dalam medan kuat laboratorium E = 1,0×10⁶ V/m memiliki pE = 3,60×10⁻²⁴ J, sehingga α = 8,75×10⁻⁴ ≪ 1 (pengacakan termal jauh mendominasi). Latihan: berapa kuat medan agar pE tepat menyamai k_B T?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi Langevin penuh maupun permitivitas dielektrik makroskopik (rumpun Bahan Dielektrik).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori dipol elektrostatik dengan termodinamika statistik molekuler. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 10.7); NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan medan laboratorium biasa 10³ V/m mampu menyejajarkan seluruh molekul air atau HCl secara sempurna pada suhu ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Potensial dari Distribusi Garis Bermuatan (Cincin, Busur, Batang, dan Kawat)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan kesederhanaan integral skalar V = ∫k_e dq/r untuk menurunkan potensial berbagai geometri 1D.</p>
  <details>
  <summary><h3>A. Formulasi Integral Skalar V(r) = ∫ k_e dq / |r − r′|</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prinsip integrasi potensial kontinu beserta perbedaan praktisnya dari integral vektor E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menuliskan integral potensial 1D, 2D, dan 3D tanpa menguraikan komponen basis vektor.</p>
  <h4>Poin bahasan</h4><p>Elemen dq = λ dl, σ dA, ρ dτ; ketiadaan vektor satuan di dalam integran; syarat konvergensi batas acuan V(∞) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r) = (1/(4πε₀)) ∫ dq(r′) / |r − r′| [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan jarak skalar positif |r − r′|; tulis dq dalam variabel sumber; periksa apakah distribusi terbatas agar acuan V(∞) = 0 valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: susunan integral skalar satu baris untuk batang lurus sumbu-x [−L/2, L/2] di (0,0,z): V = k_e λ ∫ dx′/√(x′²+z²). Latihan: bandingkan jumlah suku yang perlu diintegralkan dengan integral vektor Buku 18.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada distribusi muatan terbatas dengan V(∞) = 0.</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat utama seluruh derivasi Bab 8 dan Bab 9. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2); Ling, Moebs, &amp; Sanny (2016, Bab 7.3).</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan faktor cos θ atau pangkat 3/2 di penyebut akibat terbawa kebiasaan menghitung integral medan listrik E.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Cincin Bermuatan pada Sumbu Simetri</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan V(z) cincin bermuatan dalam satu baris karena seluruh elemen berjarak sama dari titik sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung potensial di pusat dan sepanjang sumbu cincin serta melihat puncak potensial di z = 0.</p>
  <h4>Poin bahasan</h4><p>Jarak seragam s = √(z² + R²); perbandingan perilaku V_maks di z = 0 terhadap E = 0 di z = 0; limit jauh z ≫ R kembali ke k_e Q/z.</p>
  <h4>Definisi &amp; notasi</h4><p>V(z) = k_e Q / √(z² + R²) [V]; V(0) = k_e Q / R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik konstanta 1/√(z²+R²) keluar dari integral ∫dq = Q; evaluasi nilai di z = 0 dan z ≫ R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cincin Q = 6,0 nC, R = 8,0 cm pada z = 6,0 cm (s = 10,0 cm) menghasilkan V = 539,25 V; di pusat (z = 0) V = 674,07 V. Latihan: cari jarak z tempat V turun menjadi setengah nilai pusatnya (z = √3 R = 13,86 cm).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku eksak pada sumbu simetri; titik di luar sumbu menghasilkan integral eliptik.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung sebagai elemen cincin konsentris untuk menurunkan potensial cakram pada Bab 9A. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira potensial di pusat cincin bernilai nol karena medan listrik di pusat bernilai nol.</p>
  </details>
  <details>
  <summary><h3>C. Potensial Busur Lingkaran di Pusat Kelengkungan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa potensial di pusat busur hanya bergantung pada muatan total Q dan jari-jari R, bebas dari sudut buka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung V di pusat seperempat, setengah, maupun lingkaran penuh dengan satu rumus sederhana.</p>
  <h4>Poin bahasan</h4><p>Invariansi jarak R sepanjang busur; sifat skalar membuat seluruh muatan menjumlah tanpa pembatalan sudut (berbeda jauh dari vektor E).</p>
  <h4>Definisi &amp; notasi</h4><p>V = k_e Q / R = k_e λ θ₀ [V]; dengan θ₀ [rad] sudut buka total busur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dq = λ R dθ; integralkan dV = k_e λ dθ dari 0 hingga θ₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setengah lingkaran R = 10 cm bermuatan Q = 6,0 nC memberi V = 539,25 V di pusat—identik dengan lingkaran penuh bermuatan Q sama! Latihan: bandingkan E dan V di pusat busur sudut 90° vs 180° dengan muatan total sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku di pusat kelengkungan busur.</p>
  <h4>Keterkaitan</h4><p>Mempertegas perbedaan sifat aditif skalar V dibanding pembatalan vektor E pada Buku 18. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan faktor sin(θ₀/2) ke dalam rumus potensial pusat busur.</p>
  </details>
  <details>
  <summary><h3>D. Potensial Batang Lurus Hingga di Bidang Tengah dan Ujung</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi logaritma/arsinh potensial batang bermuatan seragam dan mengecek limit jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung potensial di bisektor tegak lurus maupun di titik perpanjangan sumbu batang.</p>
  <h4>Poin bahasan</h4><p>Substitusi trigonometri/hiperbolik ∫dx/√(x²+z²) = arsinh(x/z) = ln(x+√(x²+z²)); perilaku asimtotik z ≫ L menuju k_e Q/z; bentuk di sepanjang perpanjangan sumbu.</p>
  <h4>Definisi &amp; notasi</h4><p>Bisektor tengah: V = 2 k_e λ arsinh(L/(2z)) = k_e λ ln[(√(L²+4z²)+L)/(√(L²+4z²)−L)] [V]; perpanjangan sumbu (jarak a dari ujung dekat): V = k_e λ ln[(L+a)/a].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang batas integrasi [−L/2, L/2] untuk bisektor tengah; pakai identitas arsinh(u) = ln(u + √(1+u²)); uji limit L ≪ z.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang L = 20 cm, λ = 3,0 nC/m pada z = 10 cm (bisektor tengah) memberi V = 2 k_e(3×10⁻⁹) arsinh(1) = 47,53 V. Latihan: hitung V di titik perpanjangan sumbu berjarak 10 cm dari ujung batang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku tepat pada garis batang (z = 0, |x| ≤ L/2) karena singularitas logaritmik.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas asal bagi beda potensial kawat tak hingga pada Subbab 8E. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.2); Griffiths (2024, Bab 2.3.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus muatan titik k_e(λL)/z pada jarak z yang sebanding dengan panjang batang L.</p>
  </details>
  <details>
  <summary><h3>E. Beda Potensial Kawat Lurus Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beda potensial antar-dua radius silinder r₁ dan r₂ menggunakan acuan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan ΔV = V(r₂) − V(r₁) di sekitar kawat panjang atau kabel koaksial tanpa jatuh ke divergensi.</p>
  <h4>Poin bahasan</h4><p>Integrasi E_r = λ/(2πε₀r) dari r₁ ke r₂; sifat logaritmik ΔV; penerapan langsung pada kabel koaksial.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r₂) − V(r₁) = −(λ/(2πε₀)) ln(r₂/r₁) [V]; konstanta 1/(2πε₀) = 2k_e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis rasio r₂/r₁ dengan satuan konsisten; evaluasi logaritma natural ln; perhatikan tanda negatif saat r₂ &gt; r₁ untuk λ &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat λ = 3,0 nC/m, r₁ = 2,0 cm ke r₂ = 10,0 cm memberi V(r₂) − V(r₁) = −86,79 V (nilai r₁ lebih tinggi +86,79 V). Latihan: hitung tegangan kerja kabel koaksial λ = 5,0 nC/m dengan jari-jari dalam 1 mm dan luar 5 mm.</p>
  <h4>Batas Cakupan</h4><p>Kapasitansi per satuan panjang kabel koaksial dibahas pada Buku 21, bukan di sini.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan konsep acuan berhingga Bab 4C dengan aplikasi praktis saluran silindris. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Memakai logaritma basis 10 (log₁₀) alih-alih logaritma natural (ln) sehingga hasil meleset faktor 2,303.</p>
  </details>
  <details>
  <summary><h3>F. Potensial Distribusi Garis Tak Seragam λ(x)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus rapat muatan linear fungsi aljabar sederhana seperti λ(x) = αx pada batang terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi integral potensial untuk distribusi dipol kontinu 1D dan memeriksa pembatalan potensial di bidang simetri.</p>
  <h4>Poin bahasan</h4><p>Integrasi x dx/√(x²+z²) = √(x²+z²); kemunculan potensial nol di seluruh bidang tengah (bisektor) untuk rapat ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>V(x₀, z) = k_e ∫_{−L/2}^{L/2} [λ(x′)/√((x₀−x′)²+z²)] dx′ [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji paritas fungsi λ(x′) terhadap titik x₀ = 0; bila ganjil maka V(0, z) = 0; untuk x₀ ≠ 0, pisahkan integral dengan substitusi u = (x₀−x′)² + z².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang L = 20 cm dengan λ(x′) = (4 nC/m)(x′/0,20) memiliki V(0, z) = 0 di seluruh sumbu tengah, namun E_x ≠ 0 (konsisten dengan Buku 18 Bab 12D). Latihan: buktikan bahwa V di sebelah kanan (x₀ &gt; 0) bernilai positif.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada fungsi λ yang dapat diintegralkan secara elementer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat simetri Bab 5B dengan distribusi kontinu Bab 8D. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap V(0, z) = 0 pada batang bermuatan ganjil berimplikasi bahwa medan listrik E_x di sumbu tengah juga nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Potensial dari Distribusi Permukaan dan Volume (Cakram, Bidang, dan Bola)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan profil potensial kontinu pada geometri 2D dan 3D: cakram, bidang tak hingga, kulit bola, dan bola isolator pejal.</p>
  <details>
  <summary><h3>A. Potensial Cakram Bermuatan Seragam di Sumbu Simetri</h3></summary>
  <p><strong>Catatan:</strong> Mengintegralkan potensial cincin konsentris 8B untuk memperoleh rumus tertutup potensial cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung V(z) cakram dan menguji perilakunya di pusat (z = 0) serta jarak jauh (z ≫ R).</p>
  <h4>Poin bahasan</h4><p>Elemen cincin dq = 2πσr′dr′; substitusi u = r′² + z²; kontinuitas V di z = 0 dengan kelengkungan tajam (turunan melompat).</p>
  <h4>Definisi &amp; notasi</h4><p>V(z) = (σ/(2ε₀))·[√(z² + R²) − |z|] [V]; di pusat V(0) = σR/(2ε₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi dq = 2πσr′dr′ ke rumus cincin 8B; integralkan r′ dari 0 ke R; gunakan √(z² + R²) − |z| agar simetris untuk z &lt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cakram σ = 5,0 nC/m², R = 10,0 cm memberi V(0) = 28,24 V di pusat dan V(5 cm) = 17,45 V. Latihan: gunakan ekspansi Taylor untuk membuktikan V(z) → k_e(σπR²)/z saat z ≫ R.</p>
  <h4>Batas Cakupan</h4><p>Berlaku eksak pada sumbu simetri; di luar sumbu memerlukan deret polinomial Legendre.</p>
  <h4>Keterkaitan</h4><p>Menjadi fungsi utama untuk menguji turunan E_z = −dV/dz di Bab 10B. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3); Griffiths (2024, Bab 2.3.2).</p>
  <h4>Kesalahan umum</h4><p>Menulis z alih-alih |z| sehingga potensial turun tak terbatas menjadi negatif untuk z &lt; 0.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Bidang Tak Hingga dan Konfigurasi Pelat Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis beda potensial linear terhadap jarak tegak lurus pada satu lembaran luas dan dua pelat paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan fungsi potensial piecewise linear di ruang dalam dan luar kapasitor keping sejajar.</p>
  <h4>Poin bahasan</h4><p>Hubungan V(z) − V(0) = −(σ/(2ε₀))|z| untuk satu lembar; profil konstan di luar dan ramp linear di antara dua pelat (+σ, −σ).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu lembar: V(z) = V₀ − (σ/(2ε₀))|z|; Dua pelat jarak d (+σ, −σ): ΔV = (σ/ε₀) d [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan bidang acuan V = 0 di pelat negatif; integralkan medan konstan σ/ε₀ dari pelat negatif ke positif; verifikasi nilai datar di kedua wilayah luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pelat paralel σ = ±10 nC/m² terpisah d = 2,0 cm memiliki E = 1129,41 V/m dan beda potensial ΔV = 22,59 V. Latihan: sketsa grafik V(z) dari z = −2 cm hingga z = +4 cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas C = Q/ΔV atau pengaruh dielektrik (seluruhnya milik Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ΔV = Ed Bab 3B dengan geometri sumber muatan permukaan. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda V(z) = −(σ/(2ε₀))z untuk kedua sisi lembaran sehingga arah gaya salah di sisi z &lt; 0.</p>
  </details>
  <details>
  <summary><h3>C. Potensial Kulit Bola Bermuatan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan profil potensial konstan di dalam rongga kulit bola dan peluruhan 1/r di luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan secara matematis mengapa potensial di dalam kulit bola tidak nol melainkan sama dengan potensial permukaannya.</p>
  <h4>Poin bahasan</h4><p>Integrasi medan E = 0 di dalam (r &lt; R) memberi dV/dr = 0 → V = konstan; kontinuitas V di batas r = R.</p>
  <h4>Definisi &amp; notasi</h4><p>r ≥ R: V(r) = k_e Q/r [V]; r ≤ R: V(r) = k_e Q/R = konstan [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan E dari ∞ ke r untuk r ≥ R; lanjutkan integral dari R ke r di dalam kulit (integral 0) sehingga V(r) tetap sama dengan V(R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kulit bola Q = 10,0 nC, R = 10,0 cm memiliki V = 898,76 V baik di permukaan (r = 10 cm), di r = 5 cm, maupun di pusat (r = 0). Latihan: bandingkan dengan kuat medan E pada ketiga posisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penataan muatan pada bola konduktor dibahas lebih mendalam pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pembedaan krusial E = 0 vs V ≠ 0 dan menjadi pembanding bola pejal di Subbab 9D. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.2); Griffiths (2024, Bab 2.3.2).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan V = 0 di dalam kulit bola hanya karena kuat medan listrik E di dalam kulit bernilai nol.</p>
  </details>
  <details>
  <summary><h3>D. Potensial Bola Isolator Pejal Bermuatan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan profil potensial parabolik di dalam bola pejal seragam yang menyambung mulus ke profil 1/r di luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung V(r) di pusat, di setengah jari-jari, dan di permukaan bola isolator pejal.</p>
  <h4>Poin bahasan</h4><p>Integrasi dua tahap: dari ∞ ke R (E ∝ 1/r²) dan dari R ke r (E = k_eQr/R³); nilai puncak di pusat tepat 1,5× nilai permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>r ≥ R: V(r) = k_e Q/r; r ≤ R: V(r) = (k_e Q/(2R))[3 − (r/R)²] [V]; V(0) = 1,5 k_e Q/R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi V(R) = k_e Q/R terlebih dahulu; tambahkan integral ∫_r^R (k_eQr′/R³)dr′ = (k_eQ/(2R))(1 − r²/R²); sederhanakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola isolator Q = 10,0 nC, R = 10,0 cm memberi V_permukaan = 898,76 V, V(R/2) = 1235,79 V, dan V(0) = 1348,13 V (1,5× permukaan). Latihan: verifikasi bahwa turunan −dV/dr tepat kontinu di r = R.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk isolator nonkonduktor bermuatan volume seragam ρ.</p>
  <h4>Keterkaitan</h4><p>Melengkapi profil medan bola pejal Buku 18 Bab 15B dan dipakai menghitung energi diri Bab 6D. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2); Ling, Moebs, &amp; Sanny (2016, Bab 7.3).</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan suku batas V(R) saat mengintegralkan medan dalam sehingga memperoleh V(R) = 0 di permukaan.</p>
  </details>
  <details>
  <summary><h3>E. Kontinuitas V dan Loncatan Turunan di Batas Permukaan Bermuatan</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat batas elektrostatik bahwa potensial V selalu kontinu melintasi lembaran bermuatan meskipun E melompat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa kelayakan kurva V(r) gabungan berdasarkan syarat kontinuitas dan loncatan kemiringan σ/ε₀.</p>
  <h4>Poin bahasan</h4><p>Syarat V_atas = V_bawah; hubungan loncatan turunan normal ∂V/∂n|_atas − ∂V/∂n|_bawah = −σ/ε₀; ketiadaan loncatan tangga (step) pada V.</p>
  <h4>Definisi &amp; notasi</h4><p>V_+ − V_− = 0; (∂V/∂n)_+ − (∂V/∂n)_− = −σ/ε₀ [V/m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kontinuitas fungsi V di batas r = R atau z = 0; evaluasi turunan kiri dan kanan lalu cocokkan selisihnya dengan −σ/ε₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kulit bola 9C, V(R⁺) = V(R⁻) = 898,76 V (kontinu), sedangkan kemiringan melompat dari −8987,6 V/m (luar) ke 0 (dalam) sesuai −σ/ε₀. Latihan: uji syarat yang sama pada cakram 9A tepat di z = 0.</p>
  <h4>Batas Cakupan</h4><p>Lapisan dipol permukaan (double layer) yang dapat menyebabkan loncatan potensial tidak dibahas di tingkat ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat batas penting bagi persamaan Laplace pada Bab 16. <em>Sumber:</em> Griffiths (2024, Bab 2.3.5); Jackson (1999, Bab 1.6).</p>
  <h4>Kesalahan umum</h4><p>Mengira grafik V(r) harus terputus melompat setiap kali melewati permukaan bermuatan σ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Menentukan Medan Listrik dari Potensial melalui Operator Gradien</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik arah perhitungan: setelah fungsi skalar V(r) diketahui, vektor medan listrik E diperoleh secara langsung lewat E = −∇V.</p>
  <details>
  <summary><h3>A. Operator Gradien dalam Koordinat Kartesian (E = −∇V)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna geometris gradien sebagai arah kenaikan V tercepat dan tanda negatif sebagai arah penurunan V tercepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan komponen (E_x, E_y, E_z) dari fungsi polinomial atau trigonometri V(x,y,z).</p>
  <h4>Poin bahasan</h4><p>Definisi turunan parsial ∂V/∂x; tafsir fisis vektor E selalu menunjuk tegak lurus kurva ekuipotensial menuju V lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>E = −∇V = −(∂V/∂x x̂ + ∂V/∂y ŷ + ∂V/∂z ẑ) [V/m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis masing-masing turunan parsial sambil menganggap dua variabel lainnya konstan; kalikan setiap hasil dengan −1; susun kembali menjadi vektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: V(x,y) = 100 − 200x² + 50y² V memberi E = (400x, −100y) V/m; di titik (0,2 m; 0,4 m) diperoleh E = (80,0; −40,0) V/m. Latihan: hitung besar |E| dan sudut arahnya di titik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fungsi V wajib terdiferensialkan kontinu di sekitar titik yang dihitung.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan janji penghematan aljabar dari Bab 5C. <em>Sumber:</em> Griffiths (2024, Bab 2.3.1); Ling, Moebs, &amp; Sanny (2016, Bab 7.4).</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif di depan turunan parsial sehingga arah E terbalik menuju potensial tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan Medan Cincin dan Cakram dari Rumus V(z)</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi konsistensi kalkulus dengan menurunkan rumus E_z Buku 18 dari V(z) Bab 8–9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan E_z(z) cincin dan cakram melalui aturan rantai 1D.</p>
  <h4>Poin bahasan</h4><p>Aplikasi −dV/dz untuk cincin k_eQ/√(z²+R²) dan cakram (σ/2ε₀)(√(z²+R²)−z); pemeriksaan titik maksimum dan limit jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>E_z = −∂V/∂z [V/m]; untuk z &gt; 0 pada cakram: E_z = (σ/(2ε₀))[1 − z/√(z²+R²)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan diferensiasi biasa terhadap z; pastikan faktor −½ dari pangkat −½ pada cincin saling meniadakan tanda negatif luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cakram σ = 5 nC/m², R = 10 cm, z = 5 cm, turunan −dV/dz memberi E_z = 156,08 V/m (identik dengan hasil integrasi vektor Buku 18). Latihan: turunkan V_ring(z) = k_eQ/√(z²+R²) terhadap z dan cocokkan dengan rumus Buku 18 Bab 13D.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan komponen aksial E_z karena V hanya diketahui pada sumbu z (tidak memberi informasi E_r di luar sumbu).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan verifikasi silang yang mengikat Buku 18 dan Buku 20. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.4); Purcell &amp; Morin (2013, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Mengira E_x = E_y = 0 dapat diturunkan hanya dari mengetahui rumus V(z) pada satu garis tanpa memeriksa simetri.</p>
  </details>
  <details>
  <summary><h3>C. Operator Gradien dalam Koordinat Silindris dan Sferis</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bentuk operator nabla pada koordinat kurvilinier standar beserta contoh derivasi medan dipol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung komponen radial dan polar (E_r, E_θ) dari potensial dipol V(r,θ) = k_ep cos θ/r².</p>
  <h4>Poin bahasan</h4><p>Rumus ∇V silindris (s, φ, z) dan sferis (r, θ, φ); faktor skala 1/s dan 1/r serta 1/(r sin θ); penurunan E_r dan E_θ dipol dalam dua baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Sferis: E = −[(∂V/∂r)r̂ + (1/r)(∂V/∂θ)θ̂ + (1/(r sinθ))(∂V/∂φ)φ̂]; Dipol: E_r = 2k_ep cosθ/r³, E_θ = k_ep sinθ/r³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih koordinat sesuai rumus V; jangan lupa faktor skala 1/r saat menurunkan terhadap sudut θ; cek satuan akhir V/m pada semua komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari V_dip = k_e p cos θ/r², turunan parsial langsung memberi E_r = 2k_ep cosθ/r³ dan E_θ = k_ep sinθ/r³; di θ = 0° (sumbu) tepat 2× nilai θ = 90° (ekuator). Latihan: hitung E_s dari V(s) = −(λ/2πε₀)ln(s/s₀) dalam koordinat silindris.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan faktor skala Jacobian koordinat kurvilinier ortogonal umum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan potensial dipol Bab 7A dengan medan dipol Buku 18 Bab 10. <em>Sumber:</em> Griffiths (2024, Bab 1.4 &amp; Bab 3.4.1); Jackson (1999, Bab 4.1).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi ∂V/∂θ dengan r sehingga komponen E_θ salah dimensi (berdimensi volt, bukan V/m).</p>
  </details>
  <details>
  <summary><h3>D. Beda Hingga Numerik untuk Mengestimasi E dari Data V</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan data potensial diskret hasil ukur atau simulasi untuk menaksir vektor E melalui metode beda pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung estimasi E_x dan E_y dari tabel nilai V pada kisi titik menggunakan rumus beda pusat.</p>
  <h4>Poin bahasan</h4><p>Perbandingan beda maju (orde O(Δx)) vs beda pusat (orde O(Δx²)); aturan tanda minus −(V_{i+1} − V_{i−1})/(2Δx).</p>
  <h4>Definisi &amp; notasi</h4><p>E_x(x_i) ≈ −[V(x_{i+1}) − V(x_{i−1})] / (2Δx) [V/m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua nilai tetangga simetris kiri dan kanan titik target; hitung selisih kanan minus kiri; bagi dengan −2Δx.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data potensial di x = 0,18; 0,20; 0,22 m masing-masing 93,52; 92,00; 90,32 V memberi E_x(0,20) ≈ −(90,32 − 93,52)/0,04 = +80,0 V/m. Latihan: cek galat jika menggunakan beda maju dari x = 0,20 ke 0,22 m.</p>
  <h4>Batas Cakupan</h4><p>Derau pengukuran besar pada V dapat teramplifikasi saat dibagi 2Δx yang sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada pengolahan hasil grid Laplace Bab 17. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.4).</p>
  <h4>Kesalahan umum</h4><p>Memakai Δx yang terlampau kecil pada data voltmeter berisik sehingga sinyal medan tenggelam oleh derau.</p>
  </details>
  <details>
  <summary><h3>E. Uji Balik Konsistensi: ∇×(−∇V) = 0</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara analitis bahwa setiap medan hasil gradien potensial mulus otomatis bebas curl (konservatif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi kebenaran komputasi medan listrik E(x,y,z) hasil turunan melalui teorema Schwarz turunan silang.</p>
  <h4>Poin bahasan</h4><p>Kesamaan turunan parsial kedua campuran ∂²V/(∂x∂y) = ∂²V/(∂y∂x); penggunaan identitas ini sebagai uji cek anti-salah-hitung.</p>
  <h4>Definisi &amp; notasi</h4><p>∇ × (−∇V) ≡ 0 untuk setiap fungsi skalar V berkelas C².</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh komponen (E_x, E_y, E_z) dari V, periksa ∂E_y/∂x = ∂E_x/∂y; jika berbeda, pasti ada salah tanda atau salah diferensiasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada hasil Subbab 10A E = (400x, −100y), ∂E_y/∂x = 0 dan ∂E_x/∂y = 0 (lulus uji). Latihan: uji apakah medan E = (2y, 2x) dapat berasal dari suatu fungsi potensial V dan temukan V-nya.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk fungsi V berkelas C² (turunan kedua kontinu).</p>
  <h4>Keterkaitan</h4><p>Menutup busur integral–turunan Bab 1D dan menyiapkan sifat ekuipotensial Bab 11. <em>Sumber:</em> Griffiths (2024, Bab 1.2.6 &amp; Bab 2.3.1); Purcell &amp; Morin (2013, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa turunan silang ketika hasil E(x,y) berasal dari turunan panjang sehingga salah koefisien tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Permukaan Ekuipotensial, Topografi Potensial, dan Sifat Ortogonalitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memvisualisasikan fungsi skalar V(r) melalui permukaan bernilai konstan, membuktikan ketegaklurusan garis medan listrik terhadap kontur ekuipotensial, serta menafsirkan bentuk topografi bukit, lembah, dan titik pelana potensial.</p>
  <details>
  <summary><h3>A. Definisi dan Persamaan Permukaan Ekuipotensial</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bentuk geometris lokus titik-titik berpotensial sama pada berbagai distribusi muatan simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan persamaan permukaan ekuipotensial untuk muatan titik, garis lurus tak hingga, dan pelat sejajar.</p>
  <h4>Poin bahasan</h4><p>Syarat V(x, y, z) = C dengan C konstanta; kulit bola sepusat pada muatan titik; silinder koaksial pada muatan garis; bidang datar sejajar pada medan seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r) = C [V]; ΔV = 0 untuk setiap pasangan titik pada permukaan sama sehingga usaha gaya listrik W_e = −qΔV = 0 [J].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis rumus potensial V(r) sistem; tetapkan sama dengan konstanta C; sederhanakan secara aljabar untuk mengidentifikasi bentuk permukaan tiga dimensi atau kurva kontur dua dimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan titik Q = +5,0 nC menghasilkan ekuipotensial V = 449,38 V pada bola berjari-jari r = 0,10 m dan V = 224,69 V pada r = 0,20 m. Latihan: tentukan jari-jari kulit ekuipotensial V = 100 V untuk muatan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Dua permukaan ekuipotensial berbeda nilai tidak pernah saling berpotongan karena fungsi potensial bernilai tunggal di setiap titik ruang.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hasil potensial muatan titik Bab 3 dan sifat usaha nol Bab 1. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.5); Griffiths (2024, Bab 2.3.1).</p>
  <h4>Kesalahan umum</h4><p>Mengira dua permukaan ekuipotensial dengan nilai berbeda dapat berpotongan, atau menyamakan permukaan ekuipotensial dengan permukaan Gaussian secara umum.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Ortogonalitas Garis Medan terhadap Ekuipotensial</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara vektor bahwa medan listrik selalu memotong tegak lurus setiap permukaan ekuipotensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan sifat E ⊥ dl pada permukaan ekuipotensial melalui diferensial total dV = −E·dl = 0.</p>
  <h4>Poin bahasan</h4><p>Vektor tangen dl pada permukaan V = konstan; perkalian titik E·dl = 0 berarti cos θ = 0 atau E tegak lurus permukaan; konsekuensi arah E menuju potensial lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>dV = ∇V · dl = −E · dl = 0 ⇒ E ⊥ dl pada setiap titik di mana |E| ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih perpindahan infinitesimal dl di dalam permukaan ekuipotensial; terapkan dV = 0; gunakan hubungan E = −∇V; simpulkan bahwa komponen tangensial medan E_t lenyap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bidang pelat sejajar V(x) = 100 − 500x, kontur V = 80 V adalah bidang x = 0,04 m (normal x̂), sedangkan E = 500 x̂ V/m sejajar normal tersebut. Latihan: buktikan garis medan dipol listrik memotong tegak lurus kontur ekuipotensial pada sumbu ekuator θ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Ketegaklurusan dapat menjadi tidak terdefinisi pada titik singular muatan titik atau titik sadel di mana E = 0.</p>
  <h4>Keterkaitan</h4><p>Menerapkan operator gradien Bab 10 pada geometri medan Buku 18. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.2); Griffiths (2024, Bab 2.3.1).</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis medan listrik memotong kontur ekuipotensial pada sudut lancip saat membuat sketsa kualitatif.</p>
  </details>
  <details>
  <summary><h3>C. Peta Kontur Potensial dan Kerapatan Garis sebagai Indikator Besar E</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan kekuatan lokal medan listrik dari jarak antar-garis ekuipotensial yang berurutan dengan selisih ΔV tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengestimasi besar medan listrik E dan membandingkan zona medan kuat vs lemah langsung dari peta kontur potensial.</p>
  <h4>Poin bahasan</h4><p>Hubungan pendekatan E ≈ |ΔV| / Δl_⊥ untuk selang kontur seragam; analogi garis kontur ketinggian peta topografi dengan kemiringan lereng.</p>
  <h4>Definisi &amp; notasi</h4><p>|E| ≈ |ΔV| / Δs [V/m] dengan Δs jarak tegak lurus antar-kontur berurutan berjarak potensial ΔV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur jarak terpendek tegak lurus Δs antara dua kontur berdekatan; bagi selisih tegangan ΔV dengan Δs; beri tanda arah dari nilai kontur tinggi ke nilai kontur rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada peta dengan interval ΔV = 20 V, jarak antar-kontur Δs = 4,0 mm memberi E ≈ 20 / 0,004 = 5000 V/m; di area renggang Δs = 40 mm memberi E ≈ 500 V/m. Latihan: taksir medan di antara kontur 120 V dan 100 V yang berjarak 2,5 cm.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan linear hanya akurat bila jarak antar-kontur jauh lebih kecil daripada jari-jari kelengkungan kontur tersebut.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembacaan kualitatif peta dengan diferensiasi numerik beda pusat Bab 10D. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.5).</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak Δs secara miring sepanjang lintasan sembarang alih-alih jarak tegak lurus terpendek antar-kontur.</p>
  </details>
  <details>
  <summary><h3>D. Potensial Konstan pada Volume Konduktor Seimbang dan Batas ke Buku 22</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat mengapa seluruh permukaan dan bagian dalam konduktor seimbang elektrostatik membentuk satu volume ekuipotensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan syarat E = 0 di dalam konduktor seimbang untuk menyimpulkan beda potensial ΔV = 0 antar-titik pada konduktor tersebut.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan arus bersih pada kesetimbangan elektrostatik; konsekuensi E_t = 0 di permukaan konduktor; konsentrasi muatan dan medan tinggi di sekitar ujung runcing.</p>
  <h4>Definisi &amp; notasi</h4><p>E = 0 di dalam konduktor ⇒ ΔV = −∫_a^b E · dl = 0 ⇒ V(a) = V(b) = konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah konduktor berada dalam kesetimbangan statis; gunakan fakta E_dalam = 0; tarik kesimpulan potensial homogen pada seluruh permukaan konduktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola konduktor terisolasi berjari-jari 0,10 m bermuatan 10 nC memiliki V = 898,76 V di permukaan sekaligus seragam 898,76 V di seluruh titik dalamnya. Latihan: jelaskan mengapa kawat penghantar tipis dapat dianggap ekuipotensial ketika tidak ada arus mengalir.</p>
  <h4>Batas Cakupan</h4><p>Rincian distribusi muatan permukaan, rongga Faraday, dan perisai elektrostatik dibahas tuntas pada Buku 22 (Konduktor dan Shielding), bukan di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil bola bermuatan Bab 6 dan menjadi pengantar langsung ke Buku 22. <em>Sumber:</em> Griffiths (2024, Bab 2.5.1); Purcell &amp; Morin (2013, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan potensial dalam konduktor bernilai nol hanya karena medan listrik di dalamnya bernilai nol.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi Topografi Bukit–Lembah Potensial dan Titik Pelana</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fitur topografi dua dimensi dari fungsi V(x, y) seperti puncak lokal, lembah lokal, dan titik pelana (sadel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi lokasi titik kritis E = 0 dan membedakan arah gerak stabil vs tidak stabil bagi muatan uji positif maupun negatif.</p>
  <h4>Poin bahasan</h4><p>Analogi medan potensial V(x, y) terhadap peta elevasi gravitasi; definisi titik pelana tempat gradien nol namun kurvatur berbeda tanda pada dua sumbu ortogonal.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kritis memenuhi ∂V/∂x = 0 dan ∂V/∂y = 0; untuk q &gt; 0, arah gaya menuju nilai V rendah, sedangkan untuk q &lt; 0 menuju nilai V tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari titik di mana seluruh komponen ∇V lenyap; uji tanda V di sekitar titik sepanjang sumbu x dan y; tentukan apakah titik berfungsi sebagai penghalang bukit atau pelana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua muatan identik +q di (±a, 0) membentuk titik pelana di asal (0, 0) dengan E = 0; muatan uji positif stabil sepanjang sumbu x tetapi tidak stabil sepanjang sumbu y. Latihan: deskripsikan bentuk kontur di dekat asal untuk fungsi V(x, y) = 10x² − 10y².</p>
  <h4>Batas Cakupan</h4><p>Penjelasan teoritis mengapa muatan bebas tidak memiliki minimum lokal sejati dalam ruang bebas dibahas formal melalui Teorema Earnshaw pada Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan visualisasi kontur Bab 11C dengan Persamaan Laplace dan Teorema Earnshaw Bab 16. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.10); Griffiths (2024, Bab 3.1.4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap titik dengan medan nol E = 0 otomatis merupakan posisi keseimbangan stabil bagi muatan uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Ketakbergantungan Lintasan dan Perancangan Jalur Perhitungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan sifat konservatif elektrostatik dalam praktik: memilih lintasan patahan yang paling mudah dihitung, menguji siklus tertutup, serta memahami implikasi laboratorium pada voltmeter impedansi tinggi.</p>
  <details>
  <summary><h3>A. Pemilihan Jalur Patahan Ortogonal untuk Integral Garis Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengganti lintasan lengkung rumit dengan rangkaian segmen lurus sejajar sumbu koordinat atau radial–tangensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi integral garis ∫E·dl secara cepat dengan memecah lintasan menjadi segmen di mana E·dl mudah dihitung atau bernilai nol.</p>
  <h4>Poin bahasan</h4><p>Prinsip kebebasan memilih jalur dalam medan elektrostatik; penggunaan koordinat Kartesian (Δx, Δy) dan polar (dr, r dθ) untuk meniadakan suku tangensial.</p>
  <h4>Definisi &amp; notasi</h4><p>∫_C1 E · dl = ∫_C2 E · dl = V(a) − V(b) untuk setiap kurva C1 dan C2 yang menghubungkan titik awal a ke titik akhir b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi koordinat titik awal a dan akhir b; bangun jalur pengganti terdiri atas segmen tegak lurus E (kontribusi nol) dan segmen sejajar E; jumlahkan hasil setiap segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung ΔV antara (r₁=0,10 m, θ₁=0°) dan (r₂=0,20 m, θ₂=60°) di medan muatan titik Q = +5 nC cukup dengan segmen busur (ΔV=0) lalu segmen radial: ΔV = k_e Q(1/0,20 − 1/0,10) = −224,69 V. Latihan: hitung ΔV sepanjang garis lurus di antara kedua titik tersebut sebagai uji.</p>
  <h4>Batas Cakupan</h4><p>Strategi penggantian jalur tidak sah apabila terdapat medan magnet berubah terhadap waktu (∂B/∂t ≠ 0) yang membuat ∇×E ≠ 0.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pembuktian sifat konservatif Bab 1 untuk mempercepat perhitungan di Bab 12B dan 12C. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2); Purcell &amp; Morin (2013, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Tetap menghitung komponen melingkar (r dθ) padahal medan murni radial sehingga memperpanjang aljabar tanpa perlu.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian Konsistensi Integral Tertutup pada Sistem Dipol dan Cincin</h3></summary>
  <p><strong>Catatan:</strong> Menguji hukum ∮E·dl = 0 secara kuantitatif pada kontur tertutup di sekitar sumber majemuk seperti dipol listrik dan cincin bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa jumlah aljabar seluruh kenaikan dan penurunan potensial sepanjang lintasan tertutup bernilai tepat nol.</p>
  <h4>Poin bahasan</h4><p>Pembagian lintasan tertutup menjadi empat segmen berturutan; pembatalan suku potensial ujung ke ujung; uji konsistensi tanda di kuadran berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>∮_C E · dl = V(a→b) + V(b→c) + V(c→d) + V(d→a) = 0 [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan simpul a, b, c, d pada kontur tertutup; hitung ΔV tiap ruas dari rumus potensial eksak sistem; jumlahkan seluruh ΔV dan periksa penyimpangan numerik terhadap nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk dipol p = 4,0×10⁻¹² C·m pada r = 0,10 m, lintasan (r=0,10 m, θ=0°) → (0,10 m, 60°) → (0,20 m, 60°) → (0,20 m, 0°) → awal menghasilkan ΔV segmen: −1,80 V, −1,35 V, +0,45 V, +2,70 V dengan jumlah tepat 0,00 V. Latihan: ulangi uji untuk cincin Q = 6 nC, R = 8 cm.</p>
  <h4>Batas Cakupan</h4><p>Uji hanya memvalidasi sifat konservatif fungsi medan; uji ini tidak memeriksa apakah konstanta normalisasi potensial V(∞) sudah tepat.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan rumus potensial dipol Bab 4 dan cincin Bab 5. <em>Sumber:</em> Griffiths (2024, Bab 2.2.4 &amp; Bab 3.4.2).</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan tanda negatif ketika bergerak dari simpul akhir kembali ke simpul awal sehingga jumlah siklus tidak nol.</p>
  </details>
  <details>
  <summary><h3>C. Energi Potensial Kerja Siklus dan Alasan Ketidakmungkinan Mesin Elektrostatik Abadi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan integral tertutup nol dengan hukum kekekalan energi mekanik dan menjelaskan batas fisis mesin elektrostatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan mengapa susunan muatan statis murni tidak dapat terus-menerus mengekstraksi energi bersih dari satu muatan yang bergerak melingkar.</p>
  <h4>Poin bahasan</h4><p>Usaha bersih siklus W_siklus = −q∮E·dl = 0; peran input energi mekanik luar pada generator elektrostatik seperti Van de Graaff.</p>
  <h4>Definisi &amp; notasi</h4><p>W_siklus = −q ∮ E · dl = 0 [J] untuk konfigurasi muatan diam (∂B/∂t = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi usaha yang diberikan medan pada paruh lintasan menuju energi potensial rendah; bandingkan dengan usaha yang diperlukan untuk mengembalikan muatan ke posisi semula melawan medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron yang dipercepat melalui beda potensial +100 V memperoleh energi kinetik 100 eV (1,602×10⁻¹⁷ J), tetapi untuk mengembalikannya ke pelat asal dibutuhkan usaha eksternal minimal 100 eV sehingga usaha bersih nol. Latihan: identifikasi sumber energi mekanik luar pada sabuk generator Van de Graaff.</p>
  <h4>Batas Cakupan</h4><p>Energi listrik kontinu pada generator industri berasal dari gaya gerak listrik induksi magnetik (∂B/∂t ≠ 0) atau reaksi kimia, bukan elektrostatika murni.</p>
  <h4>Keterkaitan</h4><p>Memperkuat konsep kekekalan energi Bab 2 dan menjadi dasar evaluasi generator Van de Graaff di Bab 19B. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.1); Jackson (1999, Bab 1.6).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan generator elektrostatik seperti Van de Graaff dengan mesin energi bebas tanpa menghitung daya motor penggerak sabuk.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Beda Potensial Laboratorium dengan Voltmeter Impedansi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja alat ukur beda potensial (voltmeter dan elektromer) agar tidak mengganggu distribusi potensial elektrostatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan syarat impedansi masukan alat ukur untuk mengukur tegangan pada sistem berarus sangat kecil atau bermuatan statis.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tegangan teori (rangkaian terbuka) dan tegangan terukur saat arus bocor mengalir melalui probe; mengapa elektromer dengan resistansi ≥10¹⁴ Ω diperlukan pada uji elektrostatik.</p>
  <h4>Definisi &amp; notasi</h4><p>V_ukur = V_sumber × R_in / (R_sumber + R_in) [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan resistansi ekivalen sumber R_sumber dengan resistansi dalam alat ukur R_in; hitung faktor pembebanan dan koreksi sistematis sebelum mencatat nilai ΔV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumber elektrostatik dengan R_sumber = 1,0×10⁷ Ω dan V = 500 V diukur voltmeter standar R_in = 1,0×10⁷ Ω hanya terbaca 250 V (galat −50%); dengan elektromer R_in = 10¹⁴ Ω terbaca 499,99995 V. Latihan: tentukan R_in minimum agar galat ukur di bawah 1%.</p>
  <h4>Batas Cakupan</h4><p>Kapasitansi parasitik kabel probe tidak dibahas rinci di sini karena materi kapasitansi menjadi fokus utama Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi teoritis ΔV Bab 2 dengan praktik eksperimen dan audit ketidakpastian Bab 18D. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.1).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan voltmeter digital biasa ke bola Van de Graaff tanpa menyadari efek pembebanan atau risiko loncatan bunga api.</p>
  </details>
  <details>
  <summary><h3>E. Audit Sifat Konservatif pada Data Medan Eksperimental</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur numerik sederhana untuk menguji apakah sekumpulan data vektor medan hasil pengukuran mengandung komponen non-konservatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung jumlah Riemann dari ∮E·dl sepanjang keliling kisi persegi tertutup dan menafsirkannya terhadap ketidakpastian alat ukur.</p>
  <h4>Poin bahasan</h4><p>Jumlah diskret sirkulasi Σ E_i·Δl_i; pembedaan residu akibat derau eksperimen dari pelanggaran fisis nyata seperti induksi magnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Γ_C = Σ_k E_k · Δl_k [V]; sistem lolos uji konservatif apabila |Γ_C| ≤ δΓ_C (ambang ketidakpastian gabungan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun titik ukur membentuk lup tertutup; hitung perkalian titik rata-rata medan per sisi dengan vektor sisi; bandingkan total sirkulasi dengan ketidakpastian pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bujur sangkar sisi 0,10 m dengan residu terukur Γ_C = +0,04 V dan ketidakpastian gabungan δΓ_C = ±0,10 V, data konsisten dengan medan elektrostatik konservatif. Latihan: tafsirkan kasus jika Γ_C = +2,50 V ± 0,10 V.</p>
  <h4>Batas Cakupan</h4><p>Uji sirkulasi pada satu lup kecil tidak cukup untuk mendeteksi adanya fluks non-konservatif di luar bidang lup tersebut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji turunan silang analitis Bab 10E dan mempersiapkan batas validitas hukum Faraday di Bab 18A. <em>Sumber:</em> Griffiths (2024, Bab 2.2.1 &amp; Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan medan melanggar sifat konservatif hanya karena nilai numerik Γ_C tidak persis nol tanpa menyertakan batas galat ukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Akselerasi Partikel Bermuatan dan Koreksi Relativistik Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi gerak partikel bermuatan yang dipercepat melalui beda potensial listrik, mulai dari pendekatan klasik hingga batas di mana koreksi relativitas khusus menjadi wajib.</p>
  <details>
  <summary><h3>A. Persamaan Energi Non-Relativistik dan Konversi Elektron-Volt</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan beda potensial percepatan secara langsung dengan energi kinetik akhir dan kelajuan klasik partikel bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengonversi energi dalam satuan elektron-volt (eV) ke joule (J) serta menghitung kelajuan klasik elektron dan ion.</p>
  <h4>Poin bahasan</h4><p>Definisi eksak 1 eV = 1,602176634×10⁻¹⁹ J sesuai SI 2019; neraca energi K = |q ΔV| = ½mv² untuk partikel yang berangkat dari keadaan diam.</p>
  <h4>Definisi &amp; notasi</h4><p>K = |q ΔV| = ½ m v² ⇒ v = √(2 |q ΔV| / m) [m/s]; e = 1,602176634×10⁻¹⁹ C (eksak, NIST CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis massa dan muatan partikel dalam SI; hitung energi kinetik K dalam joule atau eV; ekstrak kelajuan v; periksa rasio v/c untuk menguji validitas klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron (m_e = 9,1093837×10⁻³¹ kg) dipercepat ΔV = 100 V memperoleh K = 100 eV = 1,602×10⁻¹⁷ J dan v = 5,931×10⁶ m/s (1,98% c). Latihan: hitung kelajuan proton yang dipercepat beda potensial 1000 V.</p>
  <h4>Batas Cakupan</h4><p>Rumus klasik v = √(2|qΔV|/m) mengabaikan efek relativistik dan radiasi pengereman (bremsstrahlung) akibat percepatan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hubungan energi potensial–kinetik Bab 2 pada aplikasi berkas partikel. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2); NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi keV atau MeV ke joule saat menghitung kelajuan menggunakan massa partikel dalam kilogram.</p>
  </details>
  <details>
  <summary><h3>B. Ambang Koreksi Relativistik pada Berkas Elektron Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan praktis kapan rasio energi kinetik terhadap energi diam mc² membuat rumus klasik tidak lagi akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio K/(mc²) untuk memisahkan rezim non-relativistik dari rezim relativistik pada berbagai jenis partikel.</p>
  <h4>Poin bahasan</h4><p>Energi diam elektron m_e c² ≈ 511,0 keV vs energi diam proton m_p c² ≈ 938,3 MeV; batas galat 1% terjadi saat K ≈ 0,01 mc².</p>
  <h4>Definisi &amp; notasi</h4><p>γ = 1 + K / (m c²) = 1 + |q ΔV| / (m c²); galat klasik menjadi signifikan ketika v/c ≳ 0,1 atau K/(mc²) ≳ 0,005.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi kinetik K = |qΔV| dalam satuan eV; bagi dengan energi diam partikel mc² dalam satuan eV yang sama; tentukan apakah γ − 1 melampaui batas toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk elektron, ambang 1% energi diam adalah ΔV ≈ 5,11 kV (γ = 1,010); untuk proton pada tegangan sama, γ = 1,000005 sehingga masih sepenuhnya klasik. Latihan: tentukan tegangan percepatan agar proton mencapai γ = 1,05.</p>
  <h4>Batas Cakupan</h4><p>Analisis difokuskan pada kinematika energi satu partikel, belum mencakup efek ruang muatan (space-charge) berkas berarus tinggi.</p>
  <h4>Keterkaitan</h4><p>Memperluas kriteria validitas rumus klasik Subbab 13A menuju perhitungan eksak 13C. <em>Sumber:</em> Griffiths (2024, Bab 12.2.2); Jackson (1999, Bab 11.1).</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi relativistik selalu ditentukan oleh besar tegangan semata tanpa membandingkan dengan massa diam partikel.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Eksak Kelajuan Elektron 25 kV (Klasik vs Relativistik)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara kuantitatif kelajuan elektron pada tabung sinar-X atau CRT tegangan 25 kV menggunakan rumus klasik dan relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung nilai γ dan kelajuan relativistik eksak v_rel lalu membandingkannya dengan prediksi klasik v_cl.</p>
  <h4>Poin bahasan</h4><p>Persamaan energi total E = γmc² = mc² + |qΔV|; inversi faktor Lorentz v = c√(1 − 1/γ²); besar persentase selisih kedua model.</p>
  <h4>Definisi &amp; notasi</h4><p>v_rel = c √(1 − 1 / γ²) dengan γ = 1 + |q ΔV| / (m_e c²); c = 299 792 458 m/s (eksak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung γ dari tegangan ΔV = 25 kV dan energi diam m_e c² = 510,999 keV; substitusi ke rumus v_rel; hitung v_cl = √(2eΔV/m_e); evaluasi galat relatif (v_cl − v_rel)/v_rel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ΔV = 25 kV, γ = 1,04892; v_rel = 9,0490×10⁷ m/s (30,18% c), sedangkan rumus klasik memberi v_cl = 9,3777×10⁷ m/s (31,28% c), lebih tinggi 3,63%. Latihan: ulangi perhitungan untuk elektron 100 kV.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung panjang gelombang de Broglie atau difraksi elektron yang menjadi topik mekanika kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur numerik langsung atas ambang koreksi Bab 13B. <em>Sumber:</em> Jackson (1999, Bab 11.1); NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Membulatkan γ terlalu dini menjadi 1,05 sebelum mengkuadratkan sehingga menurunkan ketelitian v_rel secara mencolok.</p>
  </details>
  <details>
  <summary><h3>D. Laju Pertumbuhan Momentum dan Faktor Lorentz pada Akselerator Linier</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana momentum relativistik bertambah tajam meskipun kelajuan partikel mendekati batas asimtotik laju cahaya c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung momentum relativistik p = √(K² + 2Kmc²)/c untuk partikel bermuatan hasil percepatan elektrostatik.</p>
  <h4>Poin bahasan</h4><p>Hubungan energi–momentum E² = (pc)² + (mc²)²; sifat asimtotik v → c pada tegangan megavolt; mengapa satuan MeV/c lazim dipakai dalam fisika partikel.</p>
  <h4>Definisi &amp; notasi</h4><p>p = (1/c) √(K² + 2 K m c²) = γ m v [kg·m/s]; setara p c = √(K² + 2 K m c²) [eV].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan K = |qΔV|; hitung K² + 2Kmc² dalam satuan (keV)² atau (MeV)²; tarik akar kuadrat untuk memperoleh pc; bagi dengan c untuk momentum SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron 25 keV memiliki pc = √(25² + 2×25×511,0) = 161,8 keV (dibanding klasik √(2×25×511,0) = 159,8 keV). Latihan: hitung momentum elektron yang dipercepat melalui tegangan 1,0 MV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas percepatan berbasis gelombang mikro RF yang bekerja menggunakan medan listrik berubah terhadap waktu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi deskripsi kelajuan Bab 13C dengan variabel dinamika momentum untuk keperluan pembelokan magnetik. <em>Sumber:</em> Griffiths (2024, Bab 12.2.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus momentum klasik p = m_e v_rel tanpa faktor γ pada energi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Desain Tabung Akselerator Elektrostatik Multitahap</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pembagian beda potensial menjadi beberapa celah elektroda berurutan untuk mempercepat partikel tanpa memicu loncatan bunga api.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membagi tegangan total V_tot ke dalam N segmen celah elektroda dan memverifikasi medan lokal di tiap celah terhadap batas vakum.</p>
  <h4>Poin bahasan</h4><p>Prinsip pembagi tegangan resistor tinggi; keuntungan pemfokusan berkas oleh lensa elektrostatik antar-elektroda; kontrol gradien medan E = ΔV_tahap / d_celah.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV_tahap = V_tot / N; E_celah ≈ ΔV_tahap / d_celah ≤ E_aman [V/m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan energi akhir target (mis. 500 keV untuk proton) dan batas medan aman per celah; hitung jumlah tahap N minimum; periksa pertambahan energi tiap melewati satu celah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung 1,0 MV dibagi menjadi N = 10 celah identik setebal d = 2,0 cm menghasilkan ΔV_tahap = 100 kV dan medan celah E = 5,0 MV/m per tahap. Latihan: tentukan energi kinetik ion He²⁺ saat mencapai tahap keempat tabung tersebut.</p>
  <h4>Batas Cakupan</h4><p>Aspek perancangan pompa vakum dan proteksi radiasi sinar-X sekunder berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan prinsip percepatan Bab 13A–13C dengan batas dielektrik udara Bab 18C dan Generator Van de Graaff Bab 19B. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.5).</p>
  <h4>Kesalahan umum</h4><p>Menghitung percepatan ion bermuatan ganda He²⁺ memakai muatan 1e alih-alih 2e sehingga energi akhir meleset separuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Hamburan Elektrostatik dan Jarak Pendekatan Terdekat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana kekekalan energi elektrostatik memungkinkan fisikawan mengukur batas atas ukuran inti atom melalui eksperimen hamburan partikel bermuatan.</p>
  <details>
  <summary><h3>A. Neraca Energi Kinetik dan Potensial pada Tumbukan Kepala-Kepala</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kekekalan energi mekanik untuk menentukan titik balik gerak partikel bermuatan positif yang mendekati inti target tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun persamaan K_i + U_i = K_f + U_f dan menetapkan syarat v = 0 pada jarak pendekatan terdekat.</p>
  <h4>Poin bahasan</h4><p>Asumsi inti target jauh lebih masif sehingga dianggap diam (tanpa recoil); konversi seluruh energi kinetik awal K_i menjadi energi potensial tolak Coulomb.</p>
  <h4>Definisi &amp; notasi</h4><p>K_i + 0 = 0 + k_e (Z_1 Z_2 e²) / r_min [J].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi muatan proyektil q₁ = Z₁e dan target q₂ = Z₂e; konversikan energi kinetik awal K_i ke joule; selesaikan persamaan secara aljabar untuk r_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah proton (Z₁=1) dengan K_i = 1,0 MeV ditembakkan lurus ke inti aluminium (Z₂=13) mencapai titik balik saat U = 1,0 MeV. Latihan: nyatakan perubahan r_min jika energi kinetik proyektil digandakan menjadi dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Model mengabaikan recoil inti target; untuk tumbukan dengan target ringan (seperti proton menumbuk proton), koreksi massa tereduksi wajib dipakai.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan energi potensial pasangan muatan titik Bab 3 dalam konteks fisika inti. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3); Jackson (1999, Bab 1.1).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah muatan kedua partikel menjadi Z₁e dan Z₂e sehingga hasil keliru oleh faktor kuadrat muatan elementer.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Jarak Pendekatan Terdekat r_min dan Ketergantungan Nomor Atom</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan proporsionalitas antara r_min dengan nomor atom target Z₂, muatan proyektil Z₁, dan energi kinetik awal K_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung cepat r_min dalam satuan femtometer (fm) dan membandingkan daya tembus berbagai proyektil pada target berbeda.</p>
  <h4>Poin bahasan</h4><p>Proporsionalitas r_min ∝ Z₁ Z₂ / K_i; konversi praktis 1 fm = 10⁻¹⁵ m; nilai konstan k_e e² ≈ 1,43996 MeV·fm.</p>
  <h4>Definisi &amp; notasi</h4><p>r_min = (k_e Z_1 Z_2 e²) / K_i ≈ (1,440 MeV·fm × Z_1 Z_2) / K_i [fm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi Z₁, Z₂, dan K_i (dalam MeV) ke dalam bentuk praktis; periksa satuan hasil dalam femtometer (fm); cocokkan dengan perhitungan SI penuh untuk verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan konstanta 1,440 MeV·fm, proton 2,0 MeV terhadap karbon (Z₂=6) menghasilkan r_min = 1,440×1×6 / 2,0 = 4,32 fm. Latihan: hitung perbandingan r_min partikel alfa dan proton pada energi K_i identik.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini hanya berlaku untuk parameter tumbukan b = 0 (hamburan balik 180°); lintasan melenceng menghasilkan jarak terdekat lebih besar.</p>
  <h4>Keterkaitan</h4><p>Mengemas neraca energi Subbab 14A menjadi rumus siap pakai untuk studi kasus emas Bab 14C. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.5).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan partikel alfa (Z₁=2) memiliki muatan 1e seperti proton sehingga nilai r_min menjadi separuh dari nilai benar.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus Eksperimen Rutherford: Partikel Alfa 5 MeV pada Inti Emas-79</h3></summary>
  <p><strong>Catatan:</strong> Mengulang perhitungan historis Rutherford yang membuktikan keberadaan inti atom kecil padat bermuatan positif di pusat atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung secara tepat r_min partikel alfa 5,0 MeV pada inti emas (Z₂ = 79) dan menafsirkan skalanya terhadap jari-jari atom.</p>
  <h4>Poin bahasan</h4><p>Parameter historis alfa (⁴He, Z₁ = 2) dan emas (¹⁹⁷Au, Z₂ = 79); perbandingan jari-jari atom (~10⁻¹⁰ m) terhadap r_min (~10⁻¹⁴ m).</p>
  <h4>Definisi &amp; notasi</h4><p>r_min = (8,98755×10⁹ × 2 × 79 × (1,60218×10⁻¹⁹)²) / (5,0×10⁶ × 1,60218×10⁻¹⁹) = 4,550×10⁻¹⁴ m = 45,50 fm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan seluruh nilai SI CODATA 2022 ke persamaan r_min; nyatakan hasil dalam fm; bandingkan dengan ukuran atom emas (~1,44×10⁵ fm) untuk menampakkan ruang kosong atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: partikel alfa 5,0 MeV berhenti dan berbalik arah pada jarak 45,50 fm dari pusat inti emas—lebih dari 3000 kali lebih kecil daripada jari-jari atom emas. Latihan: hitung energi kinetik alfa agar mencapai jarak 20,0 fm dari inti emas.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung penampang lintang diferensial hamburan Rutherford dσ/dΩ(θ) maupun sudut hamburan umum.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 14B pada eksperimen klasik fisika modern. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3); NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan r_min = 45,50 fm adalah jari-jari fisik inti emas, padahal itu hanya batas atas sebelum gaya inti kuat berperan.</p>
  </details>
  <details>
  <summary><h3>D. Batas Validitas Model Titik: Membandingkan r_min dengan Jari-Jari Inti</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kapan gaya nuklir kuat jarak pendek mulai menyimpangkan lintasan dari prediksi potensial Coulomb murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memperkirakan jari-jari nuklir R = r₀ A¹/³ dan menilai apakah proyektil masih berada di luar jangkauan gaya inti.</p>
  <h4>Poin bahasan</h4><p>Rumus empiris jari-jari inti R ≈ 1,2 fm × A¹/³; syarat hamburan Coulomb murni r_min &gt; R + R_proyektil; makna deviasi hamburan pada energi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>R_inti ≈ 1,2 × A^{1/3} [fm] dengan A nomor massa nukleon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R_inti target dari nomor massa A; bandingkan dengan r_min hasil Bab 14B; nyatakan apakah asumsi potensial Coulomb murni aman dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inti emas ¹⁹⁷Au memiliki R_Au ≈ 1,2 × 197¹/³ = 6,98 fm, jauh lebih kecil dari r_min = 45,50 fm sehingga partikel alfa 5 MeV tidak pernah menyentuh inti. Latihan: estimasi energi minimum agar alfa mulai menyentuh permukaan inti emas (sekitar 32 MeV).</p>
  <h4>Batas Cakupan</h4><p>Pengabaian efek penerowongan kuantum (quantum tunneling) yang memungkinkan penetrasi penghalang Coulomb meski K_i di bawah puncak energi potensial.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis Rutherford Bab 14C dan menjadi jembatan kehati-hatian menuju model potensial atom Bab 15. <em>Sumber:</em> Griffiths (2024, Bab 2.3.2); Jackson (1999, Bab 1.1).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum Coulomb murni tanpa memeriksa apakah proyektil berenergi puluhan MeV sudah masuk ke wilayah gaya nuklir kuat.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Hamburan Balik Rutherford (RBS) dalam Analisis Material Tipis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pemanfaatan modern prinsip potensial elektrostatik hamburan untuk mengukur ketebalan dan komposisi lapisan tipis semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan secara kualitatif bagaimana energi puncak ion terhambur balik membedakan massa unsur pada film tipis.</p>
  <h4>Poin bahasan</h4><p>Penggunaan berkas ion He⁺ berenergi 1–3 MeV; faktor kinematik hamburan; penentuan ketebalan lapisan nanometer dari pelebaran spektrum energi.</p>
  <h4>Definisi &amp; notasi</h4><p>K_f = k_kin K_i dengan k_kin = [(√(M₂² − M₁² sin²θ) + M₁ cosθ)/(M₁ + M₂)]² (untuk M₂ &gt; M₁).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati puncak energi spektrum ion terhambur balik; identifikasi unsur berat (puncak energi tinggi) vs unsur ringan (puncak energi rendah); ukur lebar energi puncak untuk ketebalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: film tipis emas pada substrat silikon menghasilkan puncak hamburan balik emas pada energi lebih tinggi daripada tepi silikon karena M_Au (197 u) jauh lebih besar dari M_Si (28 u). Latihan: bandingkan posisi relatif puncak oksigen (16 u) dan tembaga (63,5 u).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan laju kehilangan energi elektronik (stopping power) dalam padatan berada di luar cakupan buku elektrostatika ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi modern konsep hamburan Bab 14A–14D pada karakterisasi material. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.3).</p>
  <h4>Kesalahan umum</h4><p>Mengira sinyal RBS yang tinggi berasal langsung dari ketebalan lapisan besar, padahal sensitivitasnya sebanding Z₂².</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Potensial Skalar pada Skala Atom Hidrogen dan Energi Ionisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa konsep potensial listrik dari skala makroskopis laboratorium ke dalam ukuran atom hidrogen, menghubungkan jari-jari Bohr dengan potensial ionisasi 13,6 eV.</p>
  <details>
  <summary><h3>A. Potensial Coulomb pada Jari-Jari Bohr dan Skala Tegangan Atomik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung potensial listrik yang dihasilkan oleh satu proton pada jarak jari-jari Bohr pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi V(a₀) dalam satuan volt dan membandingkan orde besarnya dengan baterai maupun catu daya laboratorium.</p>
  <h4>Poin bahasan</h4><p>Nilai jari-jari Bohr a₀ = 5,29177210903×10⁻¹¹ m (CODATA 2022); besar potensial V(a₀) = 27,21 V yang disebut skala potensial atomik (1 Hartree/e).</p>
  <h4>Definisi &amp; notasi</h4><p>V(a_0) = k_e e / a_0 ≈ 27,21 V [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan k_e, e, dan a₀ sesuai CODATA 2022; konversikan hasil ke volt; perhatikan bahwa medan listrik lokal di a₀ mencapai ~5,14×10¹¹ V/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada jarak a₀ = 52,92 pm dari inti hidrogen, potensial skalar proton adalah +27,21 V; elektron pada jarak itu merasakan energi potensial U = −eV = −27,21 eV. Latihan: hitung potensial listrik pada orbit kedua Bohr (r = 4a₀).</p>
  <h4>Batas Cakupan</h4><p>Model ini memperlakukan proton sebagai muatan titik diam tanpa memperhitungkan struktur kuark atau ukuran proton (~0,84 fm).</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus potensial titik Bab 3 pada skala konstanta fundamental SI. <em>Sumber:</em> NIST CODATA (2022); Purcell &amp; Morin (2013, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Mengira skala tegangan atomik bernilai jutaan volt karena membayangkan energi ionisasi atomik sebagai tegangan ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Energi Potensial, Kinetik, dan Total Sistem Proton–Elektron (Teorema Virial)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi energi kinetik dan potensial elektron dalam orbit terikat potensial Coulomb 1/r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan rasio klasik K = −½U dan E_tot = ½U untuk sistem terikat gaya invers kuadrat.</p>
  <h4>Poin bahasan</h4><p>Syarat kesetimbangan gaya sentripetal mv²/r = k_e e²/r²; konsekuensi K = ½ k_e e²/r = −½U; tanda negatif energi total sebagai tanda sistem terikat.</p>
  <h4>Definisi &amp; notasi</h4><p>U = −k_e e²/r; K = +k_e e²/(2r) = −U/2; E_tot = K + U = −k_e e²/(2r) [J atau eV].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis U(r) sebagai fungsi negatif dari r; tentukan K dari neraca gaya sentripetal; jumlahkan K dan U untuk memperoleh energi total E_tot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada r = a₀, U = −27,21 eV, K = +13,61 eV, dan energi total E_tot = −13,61 eV. Latihan: hitung perubahan K, U, dan E_tot bila elektron melompat ke orbit r = 4a₀ (keadaan n = 2).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan orbit melingkar Bohr bersifat semi-klasik; distribusi probabilitas fungsi gelombang orbital 1s adalah domain mekanika kuantum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan potensial Subbab 15A menuju perhitungan energi ionisasi Subbab 15C. <em>Sumber:</em> Griffiths (2024, Bab 2.4.1); NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan energi potensial U = −27,21 eV langsung sebagai energi ionisasi tanpa memasukkan energi kinetik orbital +13,61 eV.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Potensial Ionisasi 13,6 eV terhadap Potensial Kulit Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara jelas mengapa hanya diperlukan 13,6 eV untuk melepaskan elektron dari atom hidrogen meskipun U(a₀) = −27,21 eV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung energi ionisasi sebagai selisih E(∞) − E_tot(a₀) serta menentukan panjang gelombang foton pengion.</p>
  <h4>Poin bahasan</h4><p>Energi keadaan bebas diam di tak hingga E(∞) = 0; peran energi kinetik awal K = +13,61 eV dalam membantu melepaskan ikatan; hubungan E_ion = hc/λ.</p>
  <h4>Definisi &amp; notasi</h4><p>I = E(∞) − E_tot(a_0) = 0 − (−13,61 eV) = 13,61 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan energi total keadaan dasar E_tot dari energi nol di tak hingga; konversikan ke joule bila ingin menghitung frekuensi atau panjang gelombang foton UV pengion.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hidrogen dalam keadaan dasar dapat terionisasi oleh elektron bebas yang dipercepat minimal melalui ΔV = 13,61 V atau foton UV ekstrem berenergi 13,61 eV (λ ≈ 91,2 nm). Latihan: hitung energi ionisasi ion He⁺ (Z = 2) pada keadaan dasar.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan koreksi massa tereduksi proton–elektron (~0,05%) dan koreksi struktur halus relativistik.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan hasil Bab 15B dan mengaitkan dengan akselerasi elektron pada Bab 13A. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2); NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan potensial ionisasi pertama (13,61 V) dengan nilai absolut potensial inti V(a₀) = 27,21 V.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Skrining Muatan Efektif pada Atom Berelektron Banyak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep muatan inti efektif Z_eff akibat perisaian elektrostatik elektron-elektron kulit dalam terhadap elektron valensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memodelkan potensial efektif V_eff(r) = k_e Z_eff e / r untuk menaksir penurunan energi ikat elektron terluar pada atom alkali.</p>
  <h4>Poin bahasan</h4><p>Tolakan elektrostatik antar-elektron mengurangi tarikan bersih inti; contoh kontras energi ionisasi H (13,6 eV) vs Li (5,39 eV) dan Na (5,14 eV).</p>
  <h4>Definisi &amp; notasi</h4><p>V_eff(r) ≈ (k_e Z_eff e) / r [V] dengan 1 ≤ Z_eff &lt; Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi elektron kulit dalam yang memerisai inti; kurangkan kontribusi perisaian σ dari Z untuk memperkirakan Z_eff; bandingkan prediksi energi dengan data eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron 2s pada atom litium (Z = 3) mengalami skrining oleh dua elektron 1s sehingga Z_eff ≈ 1,26 dan energi ionisasinya jauh lebih rendah daripada prediksi hidrogenik Z = 3. Latihan: jelaskan tren menurun energi ionisasi dari Li ke Na ke K.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan akurat faktor skrining menggunakan metode Hartree–Fock tidak dibahas dalam buku elektrostatika dasar ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas model atom hidrogen Bab 15A–15C ke tren periodik kimia–fisika. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Menganggap elektron dalam kulit yang lebih dalam memberikan skrining sempurna sebesar tepat −1,0e per elektron.</p>
  </details>
  <details>
  <summary><h3>E. Batas Klasik Potensial Coulomb dan Transisi menuju Mekanika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan mengapa potensial elektrostatik klasik tidak mengalami divergensi bencana di r → 0 pada atom nyata berkat prinsip ketidakpastian kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan bagian model elektrostatika yang tetap dipakai dalam mekanika kuantum (bentuk fungsi V(r) = −k_e e²/r) dari prediksi klasik yang gugur.</p>
  <h4>Poin bahasan</h4><p>Ketidakstabilan orbit klasik akibat radiasi Larmor; penyelamatan atom oleh energi titik nol kuantum; peran V(r) dalam persamaan Schrödinger.</p>
  <h4>Definisi &amp; notasi</h4><p>V(r) = −k_e e² / r masuk langsung sebagai suku energi potensial dalam operator Hamiltonian Ĥ = −(ℏ²/2m)∇² + V(r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa besaran mana yang berubah (lintasan pasti menjadi rapat peluang |ψ|²) dan besaran mana yang bertahan (bentuk potensial Coulomb).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam orbital 1s atom hidrogen, nilai ekspektasi ⟨1/r⟩ tetap tepat 1/a₀ sehingga energi potensial rata-rata ⟨U⟩ tetap tepat −27,21 eV meski elektron tidak mengorbit pada lingkaran kaku. Latihan: sebutkan dua kegagalan atom klasik pada r → 0.</p>
  <h4>Batas Cakupan</h4><p>Derivasi penyelesaian persamaan Schrödinger menggunakan polinomial Laguerre dan harmonik bola bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup skala atomik Bab 15 dan menyiapkan transisi menuju persamaan diferensial potensial Bab 16. <em>Sumber:</em> Griffiths (2024, Bab 2.3.1); Jackson (1999, Bab 1.1).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hukum Coulomb gagal total di skala atom; padahal fungsinya tetap valid dalam Hamiltonian kuantum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Persamaan Poisson, Persamaan Laplace, dan Teorema Keunikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat formulasi potensial listrik menjadi persamaan diferensial parsial tingkat lanjut yang mendasari pemecahan masalah nilai batas di elektrostatika.</p>
  <details>
  <summary><h3>A. Penurunan Persamaan Poisson ∇²V = −ρ/ε₀ dari Hukum Gauss dan E = −∇V</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan bentuk diferensial hukum Gauss dengan definisi gradien potensial untuk memperoleh persamaan tunggal bagi V(r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan Persamaan Poisson dalam koordinat Kartesian dan mengidentifikasi suku sumber rapat muatan volume ρ.</p>
  <h4>Poin bahasan</h4><p>Bentuk diferensial ∇·E = ρ/ε₀; substitusi E = −∇V menghasilkan −∇·(∇V) = ρ/ε₀; definisi operator Laplacian ∇² = ∂²/∂x² + ∂²/∂y² + ∂²/∂z².</p>
  <h4>Definisi &amp; notasi</h4><p>∇²V = ∂²V/∂x² + ∂²V/∂y² + ∂²V/∂z² = −ρ / ε₀ [V/m²].</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari bentuk diferensial hukum Gauss; ganti E dengan −∇V; perhatikan tanda negatif sehingga Laplacian negatif di daerah bermuatan positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila V(x) = −1000 x² V (untuk medan 1D), maka ∇²V = d²V/dx² = −2000 V/m² sehingga ρ = −ε₀(−2000) = +1,77×10⁻⁸ C/m³. Latihan: hitung rapat muatan ruang ρ dari fungsi V(x,y) = 50x² + 50y² V.</p>
  <h4>Batas Cakupan</h4><p>Persamaan hanya sah dalam ruang vakum atau medium homogen linear isotropik tanpa variasi permitivitas ε(r).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi gradien Bab 10 dengan hukum Gauss diferensial dari Buku 19. <em>Sumber:</em> Griffiths (2024, Bab 2.3.3); Jackson (1999, Bab 1.7).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus pada persamaan Poisson sehingga rapat muatan positif tampak terbalik menjadi negatif.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Laplace di Ruang Bebas Muatan dan Interpretasi Nilai Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kasus khusus ρ = 0 yang mengatur distribusi potensial di ruang antar-elektroda atau di luar objek bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menuliskan Persamaan Laplace ∇²V = 0 dan menjelaskan sifat nilai rata-rata bola bagi setiap fungsi harmonik.</p>
  <h4>Poin bahasan</h4><p>Bentuk ∇²V = 0; nilai V di pusat bola sama dengan rata-rata V di seluruh permukaan bola; tidak adanya nilai maksimum atau minimum lokal di ruang bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>∇²V = 0; V(r) = (1 / 4πR²) ∮_S V da (teorema nilai rata-rata 3D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada rapat muatan ρ di dalam domain; terapkan ∇²V = 0; gunakan sifat rata-rata untuk menguji kelayakan sketsa distribusi potensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah bola kosong tanpa muatan di dalamnya dikelilingi permukaan berpotensial konstan 50 V, maka V di titik pusat tepat 50 V. Latihan: jelaskan mengapa kurva V(x) = x² tidak dapat menjadi solusi Laplace satu dimensi.</p>
  <h4>Batas Cakupan</h4><p>Sifat rata-rata hanya berlaku di titik dalam domain bebas muatan, tidak berlaku pada titik yang ditempati muatan sumber atau permukaan konduktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi teoritis metode relaksasi numerik 2D pada Bab 17. <em>Sumber:</em> Griffiths (2024, Bab 3.1.2 &amp; Bab 3.1.3); Purcell &amp; Morin (2013, Bab 2.10).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan Laplace pada daerah di dalam awan elektron atau dielektrik bermuatan ruang (ρ ≠ 0).</p>
  </details>
  <details>
  <summary><h3>C. Pengantar Teorema Keunikan Pertama untuk Kondisi Batas Dirichlet</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara konseptual bahwa solusi Persamaan Laplace yang memenuhi nilai potensial batas tetap adalah satu-satunya solusi yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan mengapa menebak satu solusi yang memenuhi ∇²V = 0 dan seluruh syarat batas sudah menjamin hasil eksak.</p>
  <h4>Poin bahasan</h4><p>Konsep fungsi selisih V₃ = V₁ − V₂; pembuktian V₃ memenuhi Laplace dengan nilai batas nol sehingga V₃ ≡ 0 di seluruh volume.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ∇²V₁ = ∇²V₂ = −ρ/ε₀ di Ω dan V₁ = V₂ pada batas ∂Ω, maka V₁ ≡ V₂ di seluruh Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan ada dua solusi berbeda V₁ dan V₂; definisikan V₃ = V₁ − V₂; tunjukkan ∇²V₃ = 0 dengan V₃ = 0 pada batas; terapkan sifat ekstremum untuk menyimpulkan V₃ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dua pelat sejajar dijaga pada 0 V dan 100 V terpisah d = 5 cm, solusi linear V(x) = 2000x memenuhi ∇²V = 0 dan kedua batas sehingga dipastikan satu-satunya solusi. Latihan: jelaskan mengapa metode bayangan (Buku 23) dibenarkan oleh teorema ini.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lanjutan syarat batas Neumann (turunan normal tetap) serta metode bayangan penuh diserahkan ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Memberi legitimasi matematis pada solusi numerik Bab 17 maupun pengenalan Buku 23. <em>Sumber:</em> Griffiths (2024, Bab 3.1.5); Jackson (1999, Bab 1.9).</p>
  <h4>Kesalahan umum</h4><p>Mengira dapat terdapat banyak profil potensial berbeda di dalam kotak logam kosong yang seluruh sisinya memiliki tegangan tetap.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Earnshaw: Mengapa Keseimbangan Statis Murni Tidak Stabil</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan akibat langsung dari ketiadaan ekstremum lokal Persamaan Laplace terhadap upaya menjebak muatan menggunakan medan listrik statis saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan mengapa perangkap ion modern wajib menggunakan medan listrik osilasi (Paul trap) atau kombinasi medan magnet (Penning trap).</p>
  <h4>Poin bahasan</h4><p>Syarat keseimbangan stabil menuntut minimum lokal U = qV; namun solusi Laplace tidak memiliki minimum atau maksimum sejati di ruang bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>∇²V = 0 ⇒ jika ∂²V/∂x² &gt; 0 dan ∂²V/∂y² &gt; 0, maka wajib ∂²V/∂z² &lt; 0 (arah tak stabil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda ketiga turunan kedua V di titik kritis E = 0; tunjukkan minimal ada satu arah dengan kelengkungan berlawanan yang mendorong muatan menjauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada titik pelana V = 10x² + 10y² − 20z², muatan positif terdorong kembali ke asal pada bidang xy (gaya pemulih), tetapi langsung melesat menjauh sepanjang sumbu z. Latihan: periksa perilaku muatan negatif pada fungsi potensial yang sama.</p>
  <h4>Batas Cakupan</h4><p>Teorema tidak berlaku untuk bahan diamagnetik, sistem dengan umpan balik aktif, atau medan bergantung waktu.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan pertanyaan stabilitas titik pelana yang diperkenalkan pada Bab 11E. <em>Sumber:</em> Griffiths (2024, Bab 3.1.4); Purcell &amp; Morin (2013, Bab 2.10).</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang jebakan statis untuk ion bebas hanya dengan menyusun bola-bola bermuatan tetap.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Analitis Fungsi Harmonik pada Tiga Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengecekan langsung apakah sebuah fungsi potensial kandidat merupakan fungsi harmonik (memenuhi ∇²V = 0) di luar titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji beberapa fungsi polinomial dan rasional 3D terhadap operator Laplacian.</p>
  <h4>Poin bahasan</h4><p>Turunan kedua parsial dalam Kartesian; uji fungsi kuadratik 10x²+10y²−20z² dan fungsi titik 1/r (untuk r ≠ 0).</p>
  <h4>Definisi &amp; notasi</h4><p>∇²(10x² + 10y² − 20z²) = 20 + 20 − 40 = 0 [V/m²].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing ∂²V/∂x², ∂²V/∂y², dan ∂²V/∂z²; jumlahkan ketiganya; periksa apakah hasil identik nol pada seluruh domain yang diuji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi V(x, y, z) = 10x² + 10y² − 20z² menghasilkan ∇²V = 20 + 20 − 40 = 0 sehingga valid sebagai potensial ruang bebas (medan quadrupole ideal). Latihan: uji apakah V(x, y, z) = x² + y² + z² harmonik atau bermuatan ruang.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian metode pemisahan variabel menggunakan deret Fourier atau fungsi Legendre tidak dibahas dalam bab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis diferensial Bab 16 dan menyiapkan skema kisi numerik Bab 17. <em>Sumber:</em> Griffiths (2024, Bab 3.1.1); Jackson (1999, Bab 1.7).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap fungsi potensial 3D yang memiliki nilai nol di asal otomatis memenuhi Persamaan Laplace.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Metode Relaksasi Numerik 2D untuk Estimasi Potensial Elektrostatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menyelesaikan Persamaan Laplace secara komputasional ketika geometri batas terlalu rumit untuk rumus analitis tertutup.</p>
  <details>
  <summary><h3>A. Diskretisasi Operator Laplacian pada Kisi Persegi 2D</h3></summary>
  <p><strong>Catatan:</strong> Mengubah turunan parsial kedua ∂²V/∂x² dan ∂²V/∂y² menjadi selisih hingga (finite difference) pada grid seragam berjarak h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan rumus selisih hingga orde kedua bagi Laplacian 2D dari ekspansi deret Taylor.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor V(x±h, y) hingga suku h³; pembatalan suku ganjil; penghapusan faktor 1/h² saat disamakan dengan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>∂²V/∂x² ≈ [V(i+1,j) − 2V(i,j) + V(i−1,j)] / h²; ∇²V = 0 ⇒ V(i,j) ≈ ¼[V(i+1,j) + V(i−1,j) + V(i,j+1) + V(i,j−1)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ekspansi Taylor kanan dan kiri; jumlahkan untuk mengisolasi turunan kedua; lakukan hal sama di sumbu y; setarakan jumlahnya dengan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada grid persegi h = 1 cm, seluruh faktor h² saling menghapus sehingga persamaan titik interior murni menjadi rata-rata aritmetika empat tetangga langsungnya. Latihan: turunkan rumus serupa jika spasi kisi Δx ≠ Δy.</p>
  <h4>Batas Cakupan</h4><p>Diskretisasi diasumsikan pada domain ruang bebas muatan (ρ = 0) dan spasi kisi seragam h.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan sifat nilai rata-rata Bab 16B menjadi algoritma komputasi konkret. <em>Sumber:</em> Griffiths (2024, Bab 3.1.3); Purcell &amp; Morin (2013, Bab 2.10).</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai kisi dari langkah iterasi lama dan baru tanpa membedakan skema Jacobi dari Gauss–Seidel.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Nilai Rata-Rata Empat Tetangga (Metode Jacobi)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pembaruan serentak setiap titik interior menggunakan nilai grid dari iterasi sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melakukan satu hingga dua siklus iterasi relaksasi manual pada titik kisi interior sederhana.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pembaruan serentak (Jacobi) vs pembaruan di tempat (Gauss–Seidel); penjagaan nilai konstan pada seluruh sel batas Dirichlet.</p>
  <h4>Definisi &amp; notasi</h4><p>V^{(k+1)}(i, j) = ¼ [ V^{(k)}(i+1, j) + V^{(k)}(i−1, j) + V^{(k)}(i, j+1) + V^{(k)}(i, j−1) ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan seluruh titik batas dengan tegangan tetap; inisialisasi titik interior dengan tebakan awal; hitung nilai iterasi k+1 hanya memakai nilai iterasi k; perbarui sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu titik interior dikelilingi batas 100 V (atas), 0 V (bawah), 40 V (kiri), dan 60 V (kanan) menghasilkan V_tengah = (100 + 0 + 40 + 60)/4 = 50,00 V tepat dalam satu langkah. Latihan: ulangi bila tepi kiri diubah menjadi 20 V.</p>
  <h4>Batas Cakupan</h4><p>Skema Jacobi konvergen lebih lambat dibanding metode over-relaxation (SOR), tetapi lebih mudah dianalisis dan diparalelkan.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan rumus diskretisasi Subbab 17A pada studi kisi multi-titik Bab 17C. <em>Sumber:</em> Griffiths (2024, Bab 3.1.3).</p>
  <h4>Kesalahan umum</h4><p>Secara tidak sengaja ikut merata-ratakan titik batas konduktor sehingga syarat batas Dirichlet rusak.</p>
  </details>
  <details>
  <summary><h3>C. Implementasi Iterasi Relaksasi pada Kotak Konduktor 2D dengan Syarat Batas Tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel evolusi nilai potensial pada grid 4×4 (dengan 2×2 titik interior) dari tebakan awal hingga stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menelusuri perambatan nilai tegangan batas masuk ke bagian tengah domain kosong selama beberapa iterasi.</p>
  <h4>Poin bahasan</h4><p>Kotak konduktor dengan satu sisi bertumpu pada +100 V dan tiga sisi lain dibumikan (0 V); simetri kiri–kanan mengurangi jumlah variabel bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>V_interior^(0) = 0 V; syarat batas: atas = 100 V, kiri = kanan = bawah = 0 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan simetri cermin antara dua titik kiri dan kanan; terapkan pembaruan rata-rata empat tetangga berulang kali; periksa pergerakan nilai menuju solusi keseimbangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada grid 4×4 dengan tebakan awal 0 V, pada iterasi 1 titik atas-interior melompat ke (100+0+0+0)/4 = 25,0 V; pada keseimbangan eksak (simetri) dua titik atas mencapai 33,33 V dan dua titik bawah mencapai 16,67 V. Latihan: verifikasi bahwa kedua nilai tersebut tepat memenuhi rata-rata empat tetangganya.</p>
  <h4>Batas Cakupan</h4><p>Simulasi 2D mewakili penampang melintang saluran sangat panjang (translasi simetri sumbu z).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teorema keunikan Bab 16C untuk menjamin hasil konvergensi adalah solusi tunggal. <em>Sumber:</em> Griffiths (2024, Bab 3.1.3 &amp; Bab 3.1.5).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi sudut terdefinisi atau mencampur batas terisolasi dengan batas tegangan nol.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Konvergensi, Galat Residu, dan Pemilihan Ukuran Kisi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kapan iterasi relaksasi boleh dihentikan secara objektif berdasarkan perubahan maksimum antar-iterasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung selisih maksimum |V^(k+1) − V^(k)| dan memahami kompromi antara ketelitian galat O(h²) dan waktu hitung.</p>
  <h4>Poin bahasan</h4><p>Definisi perubahan norm maksimum Δ_max; hubungan spasi kisi h terhadap ketelitian solusi; gejala konvergensi palsu saat tebakan awal bergerak lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ_max = max_{i,j} |V^{(k+1)}(i,j) − V^{(k)}(i,j)| &lt; ε_tol [V].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada akhir tiap iterasi, catat perubahan absolut terbesar di antara seluruh sel interior; bandingkan terhadap toleransi (mis. 0,01 V); bila memungkinkan ulangi dengan spasi h/2 untuk uji konvergensi kisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika Δ_max turun dari 4,2 V → 0,85 V → 0,09 V → 0,008 V, iterasi dihentikan pada toleransi ε_tol = 0,01 V. Latihan: hitung peningkatan jumlah sel interior bila resolusi kisi digandakan pada domain 2D (faktor 4×).</p>
  <h4>Batas Cakupan</h4><p>Penghentian terlalu dini menghasilkan residu Laplacian besar terutama di dekat sudut batas tajam.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil tabel numerik Bab 17C dengan pemetaan medan listrik Bab 17E. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.10).</p>
  <h4>Kesalahan umum</h4><p>Berhenti begitu nilai berubah di bawah 0,1 V pada satu iterasi tanpa memeriksa apakah residu di dekat batas masih besar.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Medan Listrik dan Garis Ekuipotensial dari Hasil Kisi Numerik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran skalar V(i, j) dari solver relaksasi kembali menjadi vektor medan E dan peta kontur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan rumus beda pusat pada hasil kisi untuk menentukan besar serta arah medan listrik di titik interior.</p>
  <h4>Poin bahasan</h4><p>Perhitungan E_x = −(V(i+1,j)−V(i−1,j))/(2h) dan E_y = −(V(i,j+1)−V(i,j−1))/(2h); interpolasi linear sederhana untuk menggambar garis ekuipotensial.</p>
  <h4>Definisi &amp; notasi</h4><p>E(i, j) ≈ −[V(i+1,j) − V(i−1,j)]/(2h) x̂ − [V(i,j+1) − V(i,j−1)]/(2h) ŷ [V/m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil hasil konvergen V(i, j); hitung turunan arah x dan y dengan beda pusat di tiap simpul interior; gunakan beda maju/mundur satu sisi khusus di tepi konduktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada titik tengah contoh Bab 17B (kiri=40 V, kanan=60 V, atas=100 V, bawah=0 V) dengan h = 0,05 m, diperoleh E_x = −(60−40)/0,10 = −200 V/m dan E_y = −(100−0)/0,10 = −1000 V/m. Latihan: hitung besar total |E| di titik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Nilai medan listrik di dekat sudut logam runcing pada kisi kasar bersifat sangat tidak akurat dan memerlukan penghalusan kisi lokal.</p>
  <h4>Keterkaitan</h4><p>Menyatukan diferensiasi numerik Bab 10D dengan metode relaksasi Bab 17B–17D. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.4 &amp; Bab 7.5).</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai faktor 2h pada penyebut beda pusat sehingga nilai medan menjadi dua kali lipat dari nilai benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Batas Validitas Potensial Skalar, Sistem SI 2019, dan Audit Perhitungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup aspek metodologis dengan menegaskan kapan potensial skalar tidak lagi cukup, mengaitkan standar satuan SI 2019 terbaru, membahas batas tegangan tembus udara, dan menyajikan daftar audit akhir.</p>
  <details>
  <summary><h3>A. Kapan Medan Listrik Tidak Lagi Dapat Ditulis sebagai E = −∇V (Hukum Faraday)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tepat batas akhir ranah elektrostatika ketika perubahan medan magnet menimbulkan medan listrik non-konservatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan situasi di mana E = −∇V eksak dari situasi induksi yang menuntut tambahan potensial vektor magnetik −∂A/∂t.</p>
  <h4>Poin bahasan</h4><p>Hukum Faraday bentuk diferensial ∇×E = −∂B/∂t; konsekuensi bahwa integral garis tertutup ∮E·dl ≠ 0 saat fluks magnet berubah; perlunya gauge Coulomb atau Lorenz di elektrodinamika.</p>
  <h4>Definisi &amp; notasi</h4><p>E = −∇V − ∂A/∂t [V/m] (umum); elektrostatika berlaku bila ∂B/∂t ≈ 0 dan ∂A/∂t ≈ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah terdapat arus berubah waktu atau magnet bergerak di dalam sistem; jika ada, jangan gunakan ΔV tunggal yang tidak bergantung lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kawat lilitan transformator dengan fluks magnet berubah 50/60 Hz, dua voltmeter yang terhubung ke titik sama lewat jalur kabel berbeda dapat menunjukkan bacaan berbeda. Latihan: jelaskan mengapa E = −∇V tetap sangat baik untuk baterai DC dan kapasitor stasioner.</p>
  <h4>Batas Cakupan</h4><p>Analisis penuh potensial terbelakang (retarded potentials) dan radiasi dibahas dalam cabang Elektrodinamika Klasik (Buku 02–09).</p>
  <h4>Keterkaitan</h4><p>Membatasi klaim sifat konservatif Bab 1 dan Bab 12 agar tidak disalahgunakan pada induksi elektromagnetik. <em>Sumber:</em> Griffiths (2024, Bab 7.2 &amp; Bab 10.1); Jackson (1999, Bab 6.2).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus potensial elektrostatik tunggal pada rangkaian AC berfrekuensi tinggi atau kumparan induktor berubah cepat.</p>
  </details>
  <details>
  <summary><h3>B. Standar SI 2019 dan Pengaruh Nilai Eksak e, c, serta ε₀ CODATA 2022</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan redefinisi satuan dasar ampere dan volt sejak 2019 serta dampaknya terhadap ketelitian konstanta Coulomb k_e.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan konstanta yang bernilai eksak tanpa ketidakpastian (e, c, k_B) dari konstanta hasil eksperimen terbaru (ε₀, k_e, m_e).</p>
  <h4>Poin bahasan</h4><p>Redefinisi SI 2019 berbasis konstanta fundamental; implikasi pada e = 1,602176634×10⁻¹⁹ C (eksak) dan nilai ε₀ = 8,8541878188(14)×10⁻¹² F/m menurut penyesuaian CODATA 2022.</p>
  <h4>Definisi &amp; notasi</h4><p>ε₀ = e² / (2 α h c) [F/m] dengan α konstanta struktur halus hasil eksperimen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengutip konstanta di laporan fisika presisi tinggi, pisahkan angka eksak dari nilai berketidakpastian dan cantumkan edisi CODATA yang dirujuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam SI 2019, nilai 1 eV = 1,602176634×10⁻¹⁹ J tidak lagi memiliki ketidakpastian eksperimen; sebaliknya ε₀ memiliki ketidakpastian relatif orde 1,6×10⁻¹⁰. Latihan: periksa apakah pembulatan k_e = 8,99×10⁹ N·m²/C² cukup untuk latihan kelas berketelitian 3 angka penting.</p>
  <h4>Batas Cakupan</h4><p>Standar SI 2019 tidak mengubah bentuk aljabar persamaan potensial apa pun, hanya cara penetapan numerik konstanta dasarnya.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi referensi konstanta di seluruh Bab 1–19. <em>Sumber:</em> NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Menganggap μ₀ dan ε₀ masih merupakan angka eksak definisional sebagaimana standar lama pra-2019.</p>
  </details>
  <details>
  <summary><h3>C. Batas Dielektrik Udara dan Tegangan Tembus pada Elektroda Berkelengkungan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan potensial listrik maksimum pada konduktor udara terbuka dengan kekuatan tembus dielektrik udara E_max ≈ 3 MV/m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprediksi batas tegangan korona dan loncatan bunga api pada elektroda bola serta menjelaskan bahaya ujung runcing.</p>
  <h4>Poin bahasan</h4><p>Kekuatan tembus udara kering tekanan atmosfer ≈ 3,0×10⁶ V/m; hubungan V_max = E_max R pada bola terisolasi; efek pelepasan korona pada jarum tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>V_max ≈ E_max × R [V] untuk konduktor bola berjari-jari R di udara bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur atau estimasi jari-jari kelengkungan terkecil R pada permukaan elektroda; kalikan dengan E_max udara (3 MV/m); bandingkan dengan tegangan operasi alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola terminal berjari-jari R = 0,50 m mampu menahan tegangan hingga V_max = (3×10⁶)(0,50) = 1,50 MV sebelum udara di permukaannya mulai mengalami tembus listrik. Latihan: hitung tegangan tembus jarum kecil berjari-jari ujung R = 0,1 mm.</p>
  <h4>Batas Cakupan</h4><p>Faktor kelembapan udara, tekanan atmosfer, debu, dan efek fotoionisasi memengaruhi nilai riil tegangan tembus hingga puluhan persen.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat batas fisis penting pada desain Generator Van de Graaff di Bab 19B. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.3); Ling, Moebs, &amp; Sanny (2016, Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira bola kecil dapat dinaikkan ke tegangan megavolt sama mudahnya dengan bola besar hanya dengan menambah muatan.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian Pengukuran Beda Potensial dan Perambatan Galat pada Energi Kinetik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh ketidakpastian bacaan tegangan terhadap akurasi energi kinetik dan kelajuan partikel bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan rumus perambatan galat standar untuk ΔK/K dan Δv/v pada eksperimen percepatan partikel.</p>
  <h4>Poin bahasan</h4><p>Galat relatif linear pada energi (δK/K = δV/V) vs galat setengah kali pada kelajuan (δv/v = ½ δV/V) di rezim klasik.</p>
  <h4>Definisi &amp; notasi</h4><p>δK / K = δV / V; δv / v = ½ (δV / V) (untuk rezim non-relativistik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan nilai terukur V dan ketidakpastiannya δV; hitung fraksi relatif δV/V; kalikan dengan faktor eksponen masing-masing besaran (1 untuk K, ½ untuk v).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tegangan percepatan elektron terukur V = 1000 ± 5 V (0,50%), maka energi kinetiknya K = 1000 ± 5 eV (0,50%) dan kelajuannya v = 1,8755×10⁷ m/s ± 0,25% (±4,69×10⁴ m/s). Latihan: hitung ketidakpastian relatif kelajuan jika δV = ±20 V.</p>
  <h4>Batas Cakupan</h4><p>Asumsi ketidakpastian massa m dan muatan e diabaikan karena keduanya jauh lebih kecil dari ketidakpastian voltmeter laboratorium.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik pengukuran tegangan impedansi tinggi Bab 12D. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Menyalin langsung persentase galat tegangan 0,5% sebagai galat kelajuan tanpa mengalikan faktor ½ dari operasi akar kuadrat.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Dimensional, Tanda, dan Syarat Batas</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan protokol lima langkah untuk memvalidasi setiap perhitungan potensial elektrostatik sebelum diterima sebagai hasil akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengaudit rumus dan angka akhir melalui pemeriksaan dimensi SI, konvensi titik acuan, simetri, batas jauh r→∞, dan konsistensi tanda.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan [V] = J/C = N·m/C = V; syarat batas lim_{r→∞} V = 0 untuk muatan terbatas; uji tanda E = −∇V; uji limit titik untuk distribusi simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>1 [V] = 1 [J/C] = 1 [kg·m²·s⁻³·A⁻¹]; |E| [V/m] = [N/C].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan urutan cek: (1) dimensi akhir, (2) titik acuan V=0, (3) tanda potensial sesuai muatan, (4) perilaku asimtotik r→∞ atau z→∞, (5) kecocokan turunan −dV/dr terhadap E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mengaudit rumus potensial cincin V(z) = k_e Q/√(R²+z²), uji z≫R mengembalikan V ≈ k_e Q/z (muatan titik) dan uji z=0 mengembalikan k_e Q/R. Latihan: audit rumus potensial cakram Bab 5 pada limit z→∞.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini menyaring kesalahan aljabar dan tanda dasar, namun tetap memerlukan verifikasi sumber jika parameter fisis diragukan.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar audit mandiri sebelum masuk ke sintesis kasus terpadu Bab 19. <em>Sumber:</em> Griffiths (2024, Bab 2.3.1 &amp; Bab 2.3.2).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji batas jauh (r→∞) sehingga kesalahan konstanta atau faktor ½ tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Kasus Terpadu: Dari Spektrometer Massa hingga Akselerator Elektrostatik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alat analisis potensial listrik—energi, percepatan, batas dielektrik, pemetaan ekuipotensial, dan perbandingan skala energi—ke dalam dua studi kasus rekayasa nyata serta jembatan menuju buku berikutnya dalam rumpun Elektrostatika.</p>
  <details>
  <summary><h3>A. Seleksi Kecepatan dan Energi Ion C-12 Tunggal pada Spektrometer Massa 2000 V</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kelajuan awal ion karbon-12 bermuatan tunggal yang dipercepat melalui sumber potensial 2000 V sebelum memasuki selektor kecepatan atau medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memadukan massa atomik terpadu (u), muatan elementer (e), dan tegangan percepatan untuk menghasilkan prediksi kelajuan ion.</p>
  <h4>Poin bahasan</h4><p>Konversi massa C-12 m = 12 u = 12 × 1,66053906660×10⁻²⁷ kg; energi kinetik sama bagi semua ion bermuatan tunggal tanpa memandang massa.</p>
  <h4>Definisi &amp; notasi</h4><p>v = √(2 q ΔV / m) [m/s]; 1 u = 1,66053906660×10⁻²⁷ kg (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung massa ion dalam kilogram; hitung energi kinetik K = eΔV; tentukan kelajuan v; periksa rasio v/c untuk memastikan validitas klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ion ¹²C⁺ yang dipercepat beda potensial 2000 V mencapai kelajuan v = 1,7934×10⁵ m/s (0,06% c). Latihan: hitung kelajuan ion ¹³C⁺ pada tegangan percepatan yang sama dan bandingkan selisihnya.</p>
  <h4>Batas Cakupan</h4><p>Pembelokan lintasan melingkar ion dalam medan magnetik spektrometer berada di luar cakupan buku elektrostatika ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus percepatan Bab 13A pada instrumentasi kimia–fisika nyata. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7.2); NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nomor massa 12 langsung sebagai massa dalam gram atau kilogram tanpa mengalikan konstanta massa atomik u.</p>
  </details>
  <details>
  <summary><h3>B. Desain Ruang Potensial dan Tegangan Puncak Generator Van de Graaff 0,5 m</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas muatan maksimum dan tegangan terminal puncak sebuah generator Van de Graaff berjari-jari kubah 0,50 m di udara kering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memadukan rumus potensial bola konduktor dengan batas kekuatan dielektrik udara 3 MV/m.</p>
  <h4>Poin bahasan</h4><p>Hubungan V = k_e Q / R dan E_perm = k_e Q / R² = V / R; implikasi pemilihan diameter kubah besar untuk mencapai tegangan megavolt.</p>
  <h4>Definisi &amp; notasi</h4><p>V_max = E_max R; Q_max = V_max R / k_e = E_max R² / k_e [C].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan jari-jari kubah R dan batas medan udara E_max = 3,0×10⁶ V/m; hitung V_max; tentukan muatan maksimum Q_max yang mampu ditampung sebelum korona terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kubah logam berjari-jari R = 0,50 m menghasilkan V_max = 1,50 MV dan muatan maksimum Q_max = 83,45 μC. Latihan: hitung tegangan puncak bila kubah dipasang di dalam tangki gas SF₆ bertekanan tinggi dengan batas medan 15 MV/m.</p>
  <h4>Batas Cakupan</h4><p>Aspek konstruksi sabuk pengangkut muatan, motor penggerak, dan proteksi pentanahan penuh dibahas pada Buku 24 (Studi Kasus Elektrostatika).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan potensial bola Bab 6, mesin elektrostatik Bab 12C, dan batas dielektrik udara Bab 18C. <em>Sumber:</em> Purcell &amp; Morin (2013, Bab 2.3); Ling, Moebs, &amp; Sanny (2016, Bab 7.2).</p>
  <h4>Kesalahan umum</h4><p>Melupakan kuadrat jari-jari saat menghitung muatan maksimum sehingga mengira Q_max berbanding lurus dengan R.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Integral Potensial terhadap Batas Medan Udara 3 MV/m</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan antara jarak aman antar-elektroda, geometri permukaan, dan profil kenaikan tegangan menggunakan integral garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengaudit apakah jarak aman suatu celah elektroda tegangan tinggi cukup untuk mencegah loncatan busur listrik.</p>
  <h4>Poin bahasan</h4><p>Hubungan ΔV = ∫E·dl; untuk medan tak seragam, medan puncak di permukaan melengkung jauh lebih besar dibanding rasio rata-rata V/d.</p>
  <h4>Definisi &amp; notasi</h4><p>E_rata = ΔV / d ≤ E_puncak ≤ E_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai rata-rata V/d dengan faktor penguatan kelengkungan lokal; pastikan E_puncak tidak melewati ambang 3 MV/m dengan margin keselamatan memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tegangan 1,50 MV melintasi celah pelat sejajar ideal butuh d ≥ 0,50 m; namun untuk kubah bola R = 0,50 m menuju dinding jauh, jarak ruang kosong perlu jauh lebih besar agar tonjolan penyangga tidak memicu tembus listrik. Latihan: estimasi jarak minimum pelat datar untuk tegangan 300 kV.</p>
  <h4>Batas Cakupan</h4><p>Model elektrostatik mengabaikan efek ionisasi awal (avalanche Townsend) dan distribusi kelembapan lokal.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan integral garis Bab 1 dengan batas dielektrik Bab 18C dan desain kubah Bab 19B. <em>Sumber:</em> Jackson (1999, Bab 1.6); Purcell &amp; Morin (2013, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Memakai jarak d = V/E_max hasil rumus pelat sejajar secara langsung untuk elektroda bola atau kawat silinder tipis.</p>
  </details>
  <details>
  <summary><h3>D. Pembandingan Energi Partikel: Termal (k_B T), Atomik (eV), dan Akselerator (MeV)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan seluruh perhitungan energi elektrostatik buku ini dalam satu tangga skala energi fisika modern dari milielektron-volt hingga megaelektron-volt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan secara cepat energi agitasi termal suhu ruang terhadap energi ikat atom dan energi akselerator inti.</p>
  <h4>Poin bahasan</h4><p>Konstanta Boltzmann k_B = 1,380649×10⁻²³ J/K (eksak, SI 2019); skala termal 300 K ≈ 25,85 meV; skala kimia/atomik ~1–15 eV; sinar-X/CRT ~25 keV; fisika inti ~1–10 MeV.</p>
  <h4>Definisi &amp; notasi</h4><p>k_B T / e [eV] pada T = 300 K ≈ 0,02585 eV (25,85 meV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi khas setiap rezim dalam satuan eV; susun dalam urutan logaritmik; identifikasi fenomena fisis dominan pada tiap orde besaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbandingan energi partikel alfa Rutherford (5 MeV) terhadap energi termal suhu ruang (25,85 meV) adalah hampir 2×10⁸ kali lipat, sedangkan energi ionisasi hidrogen (13,61 eV) sekitar 526 kali k_B T. Latihan: tentukan suhu T agar k_B T setara dengan 1,0 eV (sekitar 11.605 K).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan skala bersifat orde besaran untuk konteks konseptual, bukan pengganti distribusi Maxwell–Boltzmann penuh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan energi CRT (Bab 13C), Rutherford (Bab 14C), hidrogen (Bab 15C), dan Van de Graaff (Bab 19B). <em>Sumber:</em> NIST CODATA (2022).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan satuan joule, meV, eV, dan MeV ketika menyusun rasio skala energi antar-rezim.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Konseptual Menuju Kapasitansi (Buku 21), Konduktor (Buku 22), dan Metode Bayangan (Buku 23)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta kelanjutan resmi di dalam rumpun Elektrostatika agar pembaca mengetahui alat mana yang dibangun tepat di atas potensial listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan bagaimana beda potensial ΔV dipakai untuk mendefinisikan kapasitansi C = Q/ΔV, kondisi batas konduktor, dan solusi cermin.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi C = Q/ΔV di Buku 21; perisai elektrostatik &amp; sangkar Faraday di Buku 22; metode bayangan untuk syarat batas datar/bola di Buku 23; studi kasus petir di Buku 24.</p>
  <h4>Definisi &amp; notasi</h4><p>C = Q / |ΔV| [F] (diperkenalkan tuntas di Buku 21).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta cabang: mulai dari E (Buku 18) → Fluks/Gauss (Buku 19) → Potensial V (Buku 20 ini) → Kapasitansi &amp; energi medan (Buku 21) → Konduktor (Buku 22) → Metode bayangan (Buku 23) → Studi kasus petir (Buku 24).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menghitung kapasitansi dua pelat sejajar di Buku 21, langkah utamanya adalah mencari E, mengintegralkan ΔV = ∫E·dl dari buku ini, lalu membagi Q dengan ΔV. Latihan: jelaskan mengapa teorema keunikan Bab 16C menjadi prasyarat bagi metode bayangan di Buku 23.</p>
  <h4>Batas Cakupan</h4><p>Tidak memaparkan penurunan rumus kapasitor seri/paralel atau muatan bayangan karena keduanya menjadi materi inti buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan akhir Blueprint Buku 20 dalam rumpun Elektrostatika. <em>Sumber:</em> Griffiths (2024, Bab 2.5 &amp; Bab 3.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi medan listrik u = ½ε₀E² di Buku 21 menggantikan konsep potensial V; keduanya justru saling melengkapi.</p>
  </details>
  <details>
  <summary><h3>F. Protokol Verifikasi Terpadu dan Tugas Proyek Akhir Potensial Elektrostatik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh alur pemecahan masalah potensial listrik ke dalam satu tugas sintesis berbasis hitungan analitis sekaligus relaksasi numerik 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengintegrasikan perhitungan integral potensial, gradien E = −∇V, audit dimensional, dan perbandingan numerik pada satu studi kasus elektroda.</p>
  <h4>Poin bahasan</h4><p>Lima tahapan proyek akhir: (1) definisi sistem &amp; acuan V=0; (2) solusi analitis/integral; (3) verifikasi beda pusat &amp; Laplacian; (4) perhitungan gerak partikel uji; (5) audit galat &amp; batas dielektrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: galat antara metode analitis dan relaksasi kisi halus &lt; 2%, seluruh dimensi SI konsisten, dan batas E_max diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu konfigurasi elektroda simetris; hitung profil V(r) dan E(r) analitis; bangun grid relaksasi 2D untuk penampang yang sama; simulasikan kelajuan elektron pada beda potensial maksimum sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: merancang tabung lensa elektrostatik sederhana 1000 V dengan dua cincin koaksial, mengaudit medan di sumbu tengah terhadap hasil Bab 5, dan memverifikasi kelajuan elektron akhir v ≈ 1,88×10⁷ m/s. Latihan: susun laporan verifikasi satu halaman lengkap dengan tabel galat dan sketsa ekuipotensial.</p>
  <h4>Batas Cakupan</h4><p>Tugas proyek dibatasi pada elektrostatika vakum/udara kering tanpa pemodelan efek termal atau induksi magnetik.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan Bab 1–19 Blueprint Buku 20 dengan capaian terukur. <em>Sumber:</em> Ling, Moebs, &amp; Sanny (2016, Bab 7); Griffiths (2024, Bab 2 &amp; Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hasil akhir simulasi numerik tanpa menyertakan pembanding analitis pada satu titik uji atau tanpa pemeriksaan satuan SI.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ol>
<li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (5th ed.). Cambridge University Press. ISBN 978-1-009-39775-9. (Bab 2.3 Potensial Listrik, Bab 2.4 Usaha &amp; Energi, Bab 3.1 Persamaan Laplace &amp; Keunikan, Bab 3.4 Ekspansi Multipol).</li>
<li>Jackson, J. D. (1999). <em>Classical Electrodynamics</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-471-30932-1. (Bab 1.6–1.11 Elektrostatika, Bab 4.1 Ekspansi Multipol, Bab 6.2 Potensial Elektrodinamika, Bab 11.1 Relativitas Khusus).</li>
<li>Ling, S. J., Moebs, W., &amp; Sanny, J. (2016). <em>University Physics Volume 2</em>. OpenStax, Rice University. Bab 7: Electric Potential. <a href="https://openstax.org/books/university-physics-volume-2/pages/7-introduction">https://openstax.org/books/university-physics-volume-2/pages/7-introduction</a></li>
<li>NIST CODATA. (2022). <em>Fundamental Physical Constants — 2022 CODATA Recommended Values</em>. National Institute of Standards and Technology. <a href="https://physics.nist.gov/cuu/Constants/">https://physics.nist.gov/cuu/Constants/</a></li>
<li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (3rd ed., SI units). Cambridge University Press. ISBN 978-1-107-01402-2. (Bab 2: The Electric Potential).</li>
</ol>
</details>
