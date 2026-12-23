<h1>Hukum Kosinus dan Luas Segitiga</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> hukum kosinus serta luas segitiga melalui dua sisi dan sinus di antaranya beserta penerapannya; hukum sinus serta kasus ambigunya menjadi milik Buku 16, rumus dasar luas segitiga beserta rumus Heron sintetik menjadi milik cabang Geometri Buku 09, dan vektor bidang menjadi milik Buku 18.</p>

<p><strong>Rujukan Primer:</strong> Abramson, J. dkk. (2021). <em>Algebra and Trigonometry 2e</em>. OpenStax (Bab 10.2); Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021). <em>College Algebra and Trigonometry</em> (Ed. 7). Pearson (Bab 8.2); Stewart, J., Redlin, L., &amp; Watson, S. (2016). <em>Precalculus: Mathematics for Calculus</em> (Ed. 7). Cengage (Bab 6.6).</p>

<details>
<summary><h2>Bab 1: Gagasan hukum kosinus</h2></summary>

<p><em>Konteks bab:</em> Membuka kajian hubungan sisi dan sudut pada segitiga sembarang dengan memperluas teorema Pythagoras melalui suku koreksi sudut apit.</p>

  <details>
  <summary><h3>A. Sisi ketiga dari dua sisi dan sudut apit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa dua sisi dan sudut di antaranya menentukan satu segitiga tunggal (SAS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara geometris bahwa sisi ketiga bergantung tunggal pada panjang a, b, dan sudut apit γ.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika γ = 90°, segitiga bersifat siku-siku sehingga c^2 = a^2 + b^2. Bila γ lancip, sisi c lebih pendek dari √(a^2 + b^2); bila γ tumpul, sisi c lebih panjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga ABC dengan sisi a berhadapan sudut α, sisi b berhadapan β, dan sisi c berhadapan γ (γ sudut apit antara a dan b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>c^2 = a^2 + b^2 − 2ab cos γ, sehingga c = √(a^2 + b^2 − 2ab cos γ) untuk a, b &gt; 0 dan 0° &lt; γ &lt; 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = 5, b = 7, γ = 60° (cos 60° = 0,5), c^2 = 25 + 49 − 2(5)(7)(0,5) = 39 sehingga c = √39 ≈ 6,24. Latihan: hitung c bila a = 5, b = 7, γ = 120° (jawaban: √109 ≈ 10,44).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan intuisi geometris untuk kasus SAS di bidang Euclid; bukti formal ditaruh di Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep perbandingan segitiga dari Buku 01–04 dan memisahkan fokus dari hukum sinus Buku 16. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus di depan 2ab cos γ atau memakai sin γ alih-alih cos γ.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan tiga bentuk simetris hukum kosinus</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bentuk ekuivalen untuk mencari sisi a, b, maupun c sesuai pasangan sudut apitnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis ketiga bentuk simetris hukum kosinus dengan pasangan sisi dan sudut yang benar.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap sisi kuadrat sama dengan jumlah kuadrat dua sisi lain dikurangi dua kali hasil kali kedua sisi itu dan kosinus sudut di hadapan sisi yang dicari.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga bentuk standar: a^2 = b^2 + c^2 − 2bc cos α; b^2 = a^2 + c^2 − 2ac cos β; c^2 = a^2 + b^2 − 2ab cos γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi sudut apit yang diapit dua sisi diketahui; sisi di hadapan sudut tersebut selalu berdiri sendiri di ruas kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada segitiga dengan a = 8, c = 11, β = 37°, b^2 = 64 + 121 − 176 cos 37° ≈ 185 − 140,56 = 44,44 sehingga b ≈ 6,67. Latihan: tuliskan rumus untuk sisi a jika b, c, dan α diketahui (jawaban: a^2 = b^2 + c^2 − 2bc cos α).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas bentuk terbalik untuk mencari sudut dari tiga sisi (dibahas di Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan penerapan langsung pada Bab 3. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasangkan sudut α dengan sisi b atau c di ruas kiri.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Pythagoras sebagai kasus khusus</h3></summary>
  <p><strong>Catatan:</strong> Menautkan rumus baru dengan teorema yang sudah dikenal pembaca saat sudut apit bernilai siku-siku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa hukum kosinus tereduksi persis menjadi teorema Pythagoras ketika sudut apit 90°.</p>
  <h4>Poin bahasan</h4>
  <p>Karena cos 90° = 0, suku koreksi −2ab cos γ lenyap sehingga diperoleh c^2 = a^2 + b^2. Pada γ = 0° (degenerat), c = |a − b|; pada γ = 180°, c = a + b.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus batas: γ → 0° memberi c = |a − b|; γ = 90° memberi c = √(a^2 + b^2); γ → 180° memberi c = a + b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan γ = 90° ke c^2 = a^2 + b^2 − 2ab cos γ untuk memperoleh verifikasi cepat terhadap bentuk segitiga siku-siku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 6, b = 8, γ = 90° menghasilkan c^2 = 36 + 64 − 0 = 100 sehingga c = 10. Latihan: periksa nilai c untuk a = 6, b = 8 saat γ mendekati 180° (jawaban: c mendekati 14).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kasus batas sudut di interval [0°, 180°]; tidak membahas geometri non-Euclid.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri dasar dengan generalisasi trigonometri. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira teorema Pythagoras berlaku pada segitiga dengan sudut 89° atau 91° tanpa suku koreksi.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir panjang sisi sebelum menghitung</h3></summary>
  <p><strong>Catatan:</strong> Melatih intuisi numerik menggunakan ketaksamaan segitiga dan perbandingan terhadap sisi siku-siku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rentang batas bawah dan atas nilai c secara cepat sebelum menggunakan kalkulator.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap segitiga non-degenerat wajib memenuhi |a − b| &lt; c &lt; a + b. Jika γ &lt; 90°, maka c &lt; √(a^2 + b^2); jika γ &gt; 90°, maka c &gt; √(a^2 + b^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah |a − b|, batas tengah √(a^2 + b^2), dan batas atas a + b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sudut γ terhadap 90° untuk menentukan apakah c berada di interval (|a − b|, √(a^2 + b^2)) atau (√(a^2 + b^2), a + b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = 5, b = 7, √(25 + 49) = √74 ≈ 8,60. Karena γ = 60° &lt; 90°, pasti 2 &lt; c &lt; 8,60 (sesuai hasil c ≈ 6,24). Latihan: tentukan rentang untuk a = 5, b = 7, γ = 120° (jawaban: 8,60 &lt; c &lt; 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sebagai pemeriksaan kewajaran, bukan pengganti perhitungan eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemeriksaan hasil hitung Bab 19. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil perhitungan yang melanggar ketaksamaan segitiga karena salah tekan kalkulator.</p>
  </details>
  <details>
  <summary><h3>E. Tanda kosinus pada sudut lancip dan tumpul</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan perubahan tanda cos γ yang menentukan arah koreksi panjang sisi ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kuadran I dan II dengan tanda positif atau negatif suku −2ab cos γ.</p>
  <h4>Poin bahasan</h4>
  <p>Pada 0° &lt; γ &lt; 90°, cos γ &gt; 0 sehingga −2ab cos γ &lt; 0 (mengurangi a^2 + b^2). Pada 90° &lt; γ &lt; 180°, cos γ &lt; 0 sehingga −2ab cos γ &gt; 0 (menambah a^2 + b^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cos(180° − θ) = −cos θ untuk setiap θ ∈ (0°, 90°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda: negatif × positif = negatif (γ lancip); negatif × negatif = positif (γ tumpul).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos 120° = −cos 60° = −0,5 sehingga c^2 = 25 + 49 − 2(5)(7)(−0,5) = 74 + 35 = 109 (c ≈ 10,44). Latihan: bandingkan c^2 untuk sudut 45° dan 135° dengan a = 4, b = 5 (jawaban: 41 − 20√2 ≈ 12,72 vs. 41 + 20√2 ≈ 69,28).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sudut dalam segitiga (0° &lt; γ &lt; 180°).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan identitas sudut berelasi dari Buku 01–04. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan tanda negatif dari rumus dengan tanda negatif dari cosinus sudut tumpul.</p>
  </details>
  <details>
  <summary><h3>F. Posisi Buku 17 dalam kelompok Segitiga dan Aplikasi Bidang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembagian tugas antara Buku 16, 17, 18, dan cabang Geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan materi inti Buku 17 dan rujukan lintas buku untuk mencegah tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 17 fokus pada hukum kosinus, penyelesaian SAS dan SSS, rumus luas Δ = ½ab sin γ, dan aplikasi pemecahan bidang datar. Hukum sinus/kasus ambigu berada di Buku 16, vektor bidang di Buku 18.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SAS: dua sisi dan sudut apit; SSS: tiga sisi diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagram keputusan ringkas: SSA/ASA/AAS → hukum sinus (Buku 16); SAS/SSS → hukum kosinus (Buku 17).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal dengan sisi a = 5, b = 7, γ = 60° adalah SAS (Buku 17), sedangkan soal dengan a = 5, b = 7, α = 35° adalah SSA ambigu (Buku 16). Latihan: klasifikasikan kasus dengan tiga sisi 4, 5, 6 (jawaban: SSS, Buku 17).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian hukum sinus secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Batas Cakupan awal berkas ke Bab 5 dan Bab 18. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai istilah hukum sinus untuk rumus yang memuat suku cos γ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menurunkan hukum kosinus</h2></summary>

<p><em>Konteks bab:</em> Menyajikan tiga jalur pembuktian: koordinat Kartesius, proyeksi garis tinggi, dan aljabar titik pada segitiga lancip maupun tumpul.</p>

  <details>
  <summary><h3>A. Pembuktian melalui bidang koordinat Kartesius</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan sudut γ di titik asal dan sisi b sepanjang sumbu x positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan c^2 = a^2 + b^2 − 2ab cos γ menggunakan rumus jarak dua titik.</p>
  <h4>Poin bahasan</h4>
  <p>Letakkan C = (0, 0), A = (b, 0), dan B = (a cos γ, a sin γ). Jarak AB adalah c sehingga c^2 = (a cos γ − b)^2 + (a sin γ − 0)^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat titik: C(0, 0), A(b, 0), B(a cos γ, a sin γ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan kuadrat: c^2 = a^2 cos^2 γ − 2ab cos γ + b^2 + a^2 sin^2 γ = a^2(cos^2 γ + sin^2 γ) + b^2 − 2ab cos γ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji dengan a = 5, b = 7, γ = 60°: A(7, 0) dan B(2,5; 4,33), maka c^2 = (2,5 − 7)^2 + 4,33^2 = 20,25 + 18,75 = 39. Latihan: tuliskan koordinat B jika a = 4 dan γ = 120° (jawaban: (−2, 2√3)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membutuhkan pemisahan kasus lancip dan tumpul karena koordinat polar valid di (0°, 180°).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan identitas Pythagoras cos^2 γ + sin^2 γ = 1 dari cabang sebelumnya. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis koordinat B sebagai (a sin γ, a cos γ) sehingga suku −2ab cos γ keliru menjadi −2ab sin γ.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian geometris pada segitiga lancip</h3></summary>
  <p><strong>Catatan:</strong> Menarik garis tinggi dari titik B ke sisi b untuk membentuk dua segitiga siku-siku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan panjang proyeksi a cos γ dan sisa alas b − a cos γ.</p>
  <h4>Poin bahasan</h4>
  <p>Tarik tinggi h = a sin γ dari B ke D pada sisi AC. Maka CD = a cos γ dan DA = b − a cos γ; terapkan teorema Pythagoras pada segitiga ABD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi h = a sin γ; segmen CD = a cos γ; segmen DA = b − a cos γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>c^2 = h^2 + (b − a cos γ)^2 = a^2 sin^2 γ + b^2 − 2ab cos γ + a^2 cos^2 γ = a^2 + b^2 − 2ab cos γ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = 10, b = 12, γ = 53,13° (cos ≈ 0,6, sin ≈ 0,8): h = 8, CD = 6, DA = 6, sehingga c = √(8^2 + 6^2) = 10. Latihan: hitung h dan CD bila a = 5, b = 8, γ = 60° (jawaban: h = 2,5√3, CD = 2,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus kasus γ lancip (0° &lt; γ &lt; 90°) karena kaki tinggi D jatuh di dalam segmen AC.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pendekatan koordinat pada Bab 2.A. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kaki garis tinggi selalu jatuh di titik tengah sisi b.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian geometris pada segitiga tumpul</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ketika kaki garis tinggi jatuh di perpanjangan sisi AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan tanda positif muncul secara alami ketika γ &gt; 90°.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk γ tumpul, sudut luar ∠BCD = 180° − γ bersifat lancip. Panjang CD = a cos(180° − γ) = −a cos γ sehingga DA = b + CD = b − a cos γ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut pelurus: γ' = 180° − γ; cos γ' = −cos γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>c^2 = (a sin γ')^2 + (b + a cos γ')^2 = a^2 sin^2 γ + b^2 + 2ab(−cos γ) + a^2 cos^2 γ = a^2 + b^2 − 2ab cos γ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 5, b = 7, γ = 120° memberi γ' = 60°, CD = 2,5, h = 2,5√3 ≈ 4,33, DA = 9,5, c^2 = 9,5^2 + 18,75 = 109 (c ≈ 10,44). Latihan: hitung DA untuk a = 6, b = 5, γ = 120° (jawaban: 5 + 3 = 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus sudut tumpul 90° &lt; γ &lt; 180°.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah kasus geometris setelah Bab 2.B. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis DA = b + a cos γ padahal cos γ bernilai negatif sehingga justru memperpendek DA.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi aljabar dengan segitiga istimewa</h3></summary>
  <p><strong>Catatan:</strong> Menguji kebenaran rumus hasil penurunan pada segitiga sama sisi dan sama kaki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan rumus konsisten dengan segitiga yang panjang sisinya sudah diketahui tanpa kalkulator.</p>
  <h4>Poin bahasan</h4>
  <p>Pada segitiga sama sisi (a = b = s, γ = 60°), diperoleh c^2 = s^2 + s^2 − 2s^2(0,5) = s^2 ⇒ c = s. Pada sudut 120°, c = s√3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga sama sisi: a = b = c = s, α = β = γ = 60°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai eksak cos 60° = ½, cos 90° = 0, cos 120° = −½ untuk validasi cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = b = 4 dan γ = 120°, c^2 = 16 + 16 − 32(−0,5) = 48 sehingga c = 4√3 ≈ 6,93. Latihan: uji a = b = 6 dan γ = 60° (jawaban: c = 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian empiris ini melengkapi, bukan menggantikan, bukti umum Bab 2.A–C.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan nilai sudut istimewa Buku 01–04. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan √48 menjadi 2√3 alih-alih 4√3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan metode pembuktian</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi bukti koordinat, garis tinggi, dan vektor (preview Buku 18).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode pembuktian yang paling ringkas sesuai konteks audiens pembaca.</p>
  <h4>Poin bahasan</h4>
  <p>Metode koordinat paling seragam (satu rumus untuk lancip, siku-siku, tumpul). Metode garis tinggi lebih intuitif secara visual di jenjang sekolah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan: keseragaman aljabar, kejelasan visual, dan prasyarat materi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta bukti: koordinat → identitas Pythagoras; garis tinggi → pemisahan kasus; vektor (Buku 18) → ekspansi |u − v|^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam buku ajar kelas 10, bukti koordinat disarankan sebagai bukti utama diikuti ilustrasi garis tinggi. Latihan: sebutkan mengapa bukti koordinat tidak perlu memisah kasus sudut tumpul (jawaban: karena rumus jarak dan cos γ berlaku untuk seluruh γ ∈ (0°, 180°)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian vektor menggunakan produk titik ditunda ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 2 ke penerapan Bab 3 dan Buku 18. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan teorema produk titik secara melingkar untuk membuktikan hukum kosinus sebelum definisi vektor ditetapkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Menyelesaikan sisi ketiga</h2></summary>

<p><em>Konteks bab:</em> Menerapkan hukum kosinus secara sistematis pada konfigurasi SAS dengan sudut lancip, tumpul, dan bentuk desimal.</p>

  <details>
  <summary><h3>A. Langkah baku menyelesaikan kasus SAS</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan kerja tiga tahap: substitusi, penyederhanaan suku, dan penarikan akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang sisi ketiga pada segitiga SAS tanpa kesalahan urutan operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Prioritaskan perkalian 2ab cos γ terlebih dahulu sebelum mengurangkannya dari a^2 + b^2; lakukan penarikan akar di langkah paling akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masukan: dua sisi (a, b) dan sudut apit γ. Keluaran: sisi ketiga c &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap 1: hitung P = a^2 + b^2. Tahap 2: hitung Q = 2ab cos γ. Tahap 3: c = √(P − Q).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 9, b = 12, γ = 60° memberi P = 81 + 144 = 225, Q = 2(9)(12)(0,5) = 108, c = √117 ≈ 10,82. Latihan: hitung c untuk a = 3, b = 8, γ = 60° (jawaban: √49 = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku saat sudut yang diketahui berada tepat di antara dua sisi yang diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus yang diturunkan pada Bab 2. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung (a^2 + b^2 − 2ab) cos γ alih-alih (a^2 + b^2) − (2ab cos γ).</p>
  </details>
  <details>
  <summary><h3>B. Kasus sudut apit lancip dengan kalkulator</h3></summary>
  <p><strong>Catatan:</strong> Menangani sudut non-istimewa dengan mode derajat dan pembulatan antara yang terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sisi ketiga secara akurat hingga dua tempat desimal untuk sudut lancip sembarang.</p>
  <h4>Poin bahasan</h4>
  <p>Pertahankan setidaknya empat angka desimal pada nilai cos γ atau hitung langsung dalam satu ekspresi kalkulator agar galat pembulatan minimal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode sudut: DEG untuk derajat, RAD untuk radian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>c = √(a^2 + b^2 − 2ab cos γ) dievaluasi utuh sebelum dibulatkan ke 2 desimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 10, b = 14, γ = 42° memberi cos 42° ≈ 0,74314, c^2 ≈ 296 − 208,08 = 87,92, c ≈ 9,38. Latihan: hitung c untuk a = 7, b = 10, γ = 35° (jawaban: ≈ 5,86).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi sisi a, b diketahui eksak; perambatan galat dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas contoh sudut istimewa Bab 3.A. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Kalkulator masih berada pada mode RAD ketika memasukkan angka 42°.</p>
  </details>
  <details>
  <summary><h3>C. Kasus sudut apit tumpul</h3></summary>
  <p><strong>Catatan:</strong> Menekankan penjumlahan suku koreksi saat 90° &lt; γ &lt; 180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisi terpanjang di hadapan sudut tumpul tanpa keliru tanda.</p>
  <h4>Poin bahasan</h4>
  <p>Sisi yang berhadapan dengan sudut tumpul wajib menjadi sisi terpanjang segitiga dan lebih besar daripada √(a^2 + b^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk γ ∈ (90°, 180°), berlaku cos γ &lt; 0 sehingga −2ab cos γ &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa akhir: pastikan c &gt; max(a, b) dan c &gt; √(a^2 + b^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 6, b = 10, γ = 120° memberi c^2 = 36 + 100 − 120(−0,5) = 196 ⇒ c = 14. Latihan: hitung c untuk a = 3, b = 5, γ = 120° (jawaban: √49 = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Sudut γ selalu kurang dari 180°.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1.E pada kasus bilangan bulat rapi. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan 60 dari 136 (mendapat √76) padahal seharusnya menjumlahkan 60 (mendapat √196 = 14).</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan dua sudut sisa setelah sisi ketiga diperoleh</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hasil sisi c untuk mencari sudut α dan β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan segitiga secara lengkap dari informasi awal SAS tanpa jebakan sudut tumpul.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah c diperoleh, disarankan mencari sudut yang berhadapan dengan sisi lebih pendek memakai hukum sinus atau memakai hukum kosinus langsung agar aman dari ambiguitas tumpul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi aman: cari sudut terkecil terlebih dahulu bila memakai hukum sinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek penutup wajib: α + β + γ = 180° (toleransi ±0,02° akibat pembulatan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada segitiga a = 6, b = 10, γ = 120°, c = 14; maka cos α = (100 + 196 − 36)/280 = 260/280 ≈ 0,9286 ⇒ α ≈ 21,79°, sehingga β = 180° − 120° − 21,79° = 38,21°. Latihan: verifikasi β dengan hukum kosinus (jawaban: cos β = 11/14 ≈ 0,7857 ⇒ β ≈ 38,21°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian ulang untuk kasus awal SSA.</p>
  <h4>Keterkaitan</h4>
  <p>Bertransisi menuju Bab 4 (mencari sudut dari tiga sisi). Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arcsin untuk mencari sudut terbesar sehingga menghasilkan sudut lancip alih-alih sudut tumpul pelurusnya.</p>
  </details>
  <details>
  <summary><h3>E. Menyimpan nilai antara eksak dalam bentuk akar</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan akurasi saat hasil c dipakai untuk langkah selanjutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari perambatan galat akibat pembulatan terlalu dini pada c^2.</p>
  <h4>Poin bahasan</h4>
  <p>Saat mencari sudut tersisa, substitusi langsung nilai c^2 eksak ke rumus hukum kosinus tanpa menghitung √c^2 terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi eksak: simpan c^2 = 39 alih-alih membulatkan c ≈ 6,24 lalu mengkuadratkannya menjadi 38,94.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan c^2 langsung di pembilang dan c = √39 hanya saat menampilkan jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika a = 5, b = 7, c^2 = 39, gunakan 39 dalam cos α = (49 + 39 − 25)/(2·7·√39) = 63/(14√39) ≈ 0,7206 ⇒ α ≈ 43,90°. Latihan: hitung α jika c dibulatkan menjadi 6,2 (jawaban: ≈ 44,00°, galat 0,10°).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komputasi manual dan kalkulator ilmiah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin ketelitian untuk Bab 16 dan Bab 19. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan c ke satu angka desimal sebelum memasukkannya kembali ke persamaan sudut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menyelesaikan sudut dari tiga sisi</h2></summary>

<p><em>Konteks bab:</em> Membalik rumus hukum kosinus untuk menentukan ketiga sudut segitiga dari informasi SSS.</p>

  <details>
  <summary><h3>A. Menurunkan bentuk sudut cos γ</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi cos γ dari persamaan c^2 = a^2 + b^2 − 2ab cos γ secara aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis dan menggunakan rumus sudut hukum kosinus secara akurat untuk kasus SSS.</p>
  <h4>Poin bahasan</h4>
  <p>Pindahkan 2ab cos γ ke ruas kiri dan c^2 ke ruas kanan, lalu bagi kedua ruas dengan 2ab.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cos γ = (a^2 + b^2 − c^2) / (2ab); cos α = (b^2 + c^2 − a^2) / (2bc); cos β = (a^2 + c^2 − b^2) / (2ac).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda sisi di hadapan sudut yang dicari selalu negatif di pembilang, sementara dua sisi pengapitnya positif di pembilang dan muncul di penyebut 2ab.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 5, 7, 9 memiliki cos γ = (25 + 49 − 81)/(70) = −7/70 = −0,1 ⇒ γ ≈ 95,74°. Latihan: hitung sudut terbesar pada segitiga 4, 5, 6 (jawaban: cos C = 1/8 = 0,125 ⇒ ≈ 82,82°).</p>
  <h4>Batas Cakupan</h4>
  <p>Terlebih dahulu pastikan ketiga sisi memenuhi ketaksamaan segitiga a + b &gt; c.</p>
  <h4>Keterkaitan</h4>
  <p>Kebalikan langsung dari prosedur Bab 3. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis pembilang sebagai c^2 − a^2 − b^2 sehingga menghasilkan sudut pelurus 180° − γ.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa syarat keberadaan segitiga (ketaksamaan segitiga)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perhitungan arccos dari nilai di luar rentang [−1, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi himpunan tiga panjang sisi yang tidak dapat membentuk segitiga.</p>
  <h4>Poin bahasan</h4>
  <p>Urutkan sisi sebagai a ≤ b ≤ c. Segitiga terbentuk hanya bila a + b &gt; c; jika a + b ≤ c, rasio (a^2 + b^2 − c^2)/(2ab) ≤ −1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat SSS valid: a + b &gt; c (untuk a ≤ b ≤ c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: bandingkan jumlah dua sisi terpendek terhadap sisi terpanjang sebelum menghitung kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisi 3, 4, 8 gagal karena 3 + 4 = 7 &lt; 8; rasio cos γ = (9 + 16 − 64)/24 = −39/24 = −1,625 (MATH ERROR pada arccos). Latihan: uji kelayakan sisi 7, 10, 17 (jawaban: gagal/degenerat karena 7 + 10 = 17).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus degenerat (a + b = c) hanya menghasilkan garis lurus dengan sudut 180°, bukan segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.D untuk kasus SSS. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menganggap tiga bilangan positif sembarang selalu membentuk segitiga.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa memulai dari sudut terbesar paling aman</h3></summary>
  <p><strong>Catatan:</strong> Menghindari jebakan nilai tumpul bila sudut sisa dicari memakai hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan strategi penyelesaian SSS yang bebas ambiguitas sudut tumpul.</p>
  <h4>Poin bahasan</h4>
  <p>Satu segitiga paling banyak memiliki satu sudut tumpul, dan sudut itu pasti berada di hadapan sisi terpanjang. Fungsi arccos selalu mengembalikan nilai tunggal di [0°, 180°].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi arccos: [−1, 1] → [0°, 180°] bersifat bijektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman SSS: (1) cari sudut terbesar dengan arccos; (2) dua sudut sisa pasti lancip sehingga aman memakai hukum sinus atau arccos; (3) cek jumlah 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada segitiga 5, 7, 9, sudut terbesar γ ≈ 95,74° (tumpul), sedangkan α ≈ 33,56° dan β ≈ 50,70° (keduanya lancip). Latihan: sebutkan mengapa kedua sudut sisa dijamin lancip (jawaban: karena jumlahnya kurang dari 90° setelah sudut tumpul &gt; 90°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian cepat dengan hukum setengah sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan umum pada Bab 11. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari sudut terkecil dulu lalu memakai arcsin untuk sudut terbesar sehingga sudut tumpul terlewat.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan jenis segitiga dari tanda pembilang</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan segitiga lancip, siku-siku, atau tumpul tanpa menghitung arccos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan sifat sudut terbesar hanya dari tanda a^2 + b^2 − c^2.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan a ≤ b ≤ c: jika a^2 + b^2 &gt; c^2 maka segitiga lancip; jika a^2 + b^2 = c^2 maka siku-siku; jika a^2 + b^2 &lt; c^2 maka tumpul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator tanda: Δ_P = a^2 + b^2 − c^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Δ_P terlebih dahulu: positif (lancip), nol (siku-siku), negatif (tumpul).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisi 5, 7, 9 memiliki 25 + 49 − 81 = −7 &lt; 0 (tumpul); sisi 5, 7, 8 memiliki 25 + 49 − 64 = +10 &gt; 0 (lancip). Latihan: klasifikasikan segitiga 8, 15, 17 (jawaban: siku-siku karena 64 + 225 = 289).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku apabila sisi terpanjang c sudah teridentifikasi benar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas uji Pythagoras Bab 1.C. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah kuadrat dua sisi terbesar terhadap sisi terpendek.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi jumlah sudut dan konsistensi sinus</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tiga sudut hasil perhitungan SSS benar-benar konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan pemeriksaan silang memakai α + β + γ = 180° dan perbandingan a/sin α.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah eksak ketiga sudut harus 180°; selain itu rasio a/sin α = b/sin β = c/sin γ = 2R harus konstan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi pembulatan: |α + β + γ − 180°| ≤ 0,05° bila tiap sudut dibulatkan ke 2 desimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketiga sudut secara independen dengan arccos untuk pengujian paling kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 5, 7, 9 diperoleh 33,56° + 50,70° + 95,74° = 180,00°. Latihan: hitung rasio 5/sin(33,56°) dan bandingkan dengan 9/sin(95,74°) (jawaban: keduanya ≈ 9,05).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi numerik, bukan penurunan jari-jari lingkaran luar R.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Bab 5 dan Bab 19. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sudut ketiga dari 180° − α − β lalu menganggap pemeriksaan jumlah 180° sudah membuktikan kebenaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Membedakan kapan sinus dan kosinus dipakai</h2></summary>

<p><em>Konteks bab:</em> Membangun kriteria pemilihan hukum yang tegas antara hukum sinus (Buku 16) dan hukum kosinus (Buku 17).</p>

  <details>
  <summary><h3>A. Matriks keputusan AAS, ASA, SSA, SAS, dan SSS</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh lima konfigurasi data segitiga standar ke hukum pertama yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih hukum yang tepat dalam waktu singkat berdasarkan jenis pasangan sisi-sudut.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum sinus butuh satu pasangan lengkap sisi-sudut berhadapan (AAS, ASA, SSA). Hukum kosinus dipakai bila tidak ada pasangan lengkap (SAS, SSS).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan lengkap: diketahui (a, α), atau (b, β), atau (c, γ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek pertama: apakah ada sudut dan sisi di hadapannya? Ya → hukum sinus; Tidak → hukum kosinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diketahui b = 6, c = 9, β = 40° memiliki pasangan lengkap (b, β) → hukum sinus (SSA). Diketahui b = 6, c = 9, α = 40° tanpa pasangan lengkap → hukum kosinus (SAS). Latihan: tentukan hukum awal untuk α = 35°, β = 75°, c = 10 (jawaban: γ = 70°, lalu hukum sinus).</p>
  <h4>Batas Cakupan</h4>
  <p>Konfigurasi AAA tidak cukup menentukan ukuran sisi segitiga (hanya kesebangunan).</p>
  <h4>Keterkaitan</h4>
  <p>Berkoordinasi langsung dengan Buku 16. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hukum kosinus langsung untuk ASA meskipun mencari sisi ketiga dengan hukum sinus jauh lebih singkat.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa SAS tidak bisa langsung memakai hukum sinus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan struktural ketika tiap rasio pada hukum sinus mengandung variabel tak diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kebuntuan substitusi pada konfigurasi SAS jika dipaksakan ke hukum sinus.</p>
  <h4>Poin bahasan</h4>
  <p>Pada SAS (diketahui a, b, γ), persamaan a/sin α = b/sin β = c/sin γ menyisakan dua tak diketahui dalam setiap kesamaan sehingga tak dapat diselesaikan langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebuntuan sistem: 3 variabel tak diketahui (α, β, c) dalam 2 persamaan terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan: hukum kosinus mengisolasi c langsung dalam 1 persamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 5, b = 7, γ = 60° memberi 5/sin α = 7/sin β = c/sin 60° (tak ada rasio lengkap). Latihan: jelaskan mengapa SSS juga buntu di hukum sinus (jawaban: ketiga penyebut sin α, sin β, sin γ tidak diketahui).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk trigonometri sudut ganda untuk trik khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan kebutuhan Buku 17. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sin γ dapat menggantikan α sehingga salah memasangkan sisi a dengan sudut γ.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali jebakan SSA (kasus ambigu) dibanding SAS</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara visual posisi sudut apit terhadap sudut non-apit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari tertukarnya penyelesaian tunggal SAS dengan kasus ambigu SSA.</p>
  <h4>Poin bahasan</h4>
  <p>Pada SAS, huruf sudut berbeda dari kedua huruf sisi (misal a, b, γ). Pada SSA, huruf sudut sama dengan salah satu huruf sisi (misal a, b, α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi huruf: a ↔ α, b ↔ β, c ↔ γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tes huruf: jika sudut memiliki pasangan sisi senama → SSA (rujuk Buku 16); jika tidak → SAS (Buku 17).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (a = 7, b = 10, γ = 40°) → SAS tunggal; (a = 7, b = 10, α = 40°) → SSA (perlu uji tinggi h = 10 sin 40° ≈ 6,43, dua segitiga!). Latihan: klasifikasikan (b = 8, c = 12, γ = 50°) (jawaban: SSA).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis lengkap 0/1/2 segitiga SSA tetap menjadi milik Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari duplikasi dengan Buku 16. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum kosinus untuk SAS pada data SSA tanpa menyusun persamaan kuadrat.</p>
  </details>
  <details>
  <summary><h3>D. Menangani konfigurasi SSA memakai persamaan kuadrat hukum kosinus</h3></summary>
  <p><strong>Catatan:</strong> Alternatif aljabar ketika akar-akar hukum kosinus langsung menunjukkan jumlah segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kaitan diskriminan persamaan kuadrat hukum kosinus dengan banyaknya solusi SSA.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi (a, b, α) ke a^2 = b^2 + c^2 − 2bc cos α menghasilkan persamaan kuadrat c^2 − (2b cos α)c + (b^2 − a^2) = 0; jumlah akar positif sama dengan jumlah segitiga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diskriminan D = 4b^2 cos^2 α − 4(b^2 − a^2) = 4(a^2 − b^2 sin^2 α).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>D &lt; 0 → 0 segitiga; D = 0 → 1 segitiga siku-siku; D &gt; 0 dengan 2 akar positif → 2 segitiga; 1 akar positif → 1 segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 7, b = 10, α = 40° memberi c^2 − 15,32c + 51 = 0, akar c ≈ 4,89 dan c ≈ 10,43 (2 segitiga!). Latihan: periksa akar untuk a = 12, b = 10, α = 40° (jawaban: c^2 − 15,32c − 44 = 0, satu akar positif c ≈ 17,79).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai jembatan wawasan lintas Buku 16–17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar kuadrat dengan kasus ambigu Buku 16. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima akar negatif sebagai panjang sisi segitiga.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat memilih hukum pertama</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pembaca menentukan rute tersingkat sebelum menekan kalkulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan antara hukum sinus, hukum kosinus, atau Pythagoras pada lima tipe soal.</p>
  <h4>Poin bahasan</h4>
  <p>Cek sudut siku-siku lebih dulu (Pythagoras); jika tidak, cek pasangan lengkap (sinus); jika tidak, pakai hukum kosinus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki pilihan: Pythagoras → Hukum Sinus → Hukum Kosinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan 3 langkah pemeriksaan tanpa menulis angka panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal memiliki α = 90°, a = 13, b = 5 → Pythagoras (c = 12). Latihan: tentukan metode tercepat untuk (a = 4, b = 6, c = 8) (jawaban: hukum kosinus sudut terbesar γ).</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan lanjutan tersedia di Bab 12, 13, dan 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian hukum kosinus murni sebelum memasuki luas segitiga Bab 6. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai hukum kosinus pada segitiga siku-siku padahal teorema Pythagoras jauh lebih sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Luas dengan dua sisi dan sudut apit</h2></summary>

<p><em>Konteks bab:</em> Memperkenalkan rumus luas trigonometri L = ½ab sin γ beserta penurunannya dari luas dasar alas kali tinggi.</p>

  <details>
  <summary><h3>A. Penurunan L = ½ab sin γ dari alas kali tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengganti tinggi segitiga h dengan a sin γ pada rumus klasik L = ½bh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan rumus luas dua sisi dan sudut apit untuk segitiga lancip, siku-siku, maupun tumpul.</p>
  <h4>Poin bahasan</h4>
  <p>Ambil b sebagai alas; tinggi dari titik B ke garis alas adalah h = a sin γ (berlaku pula saat γ tumpul karena sin(180° − γ) = sin γ).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L = ½bc sin α = ½ac sin β = ½ab sin γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi dua sisi pengapit dan sudut di antara keduanya; selalu gunakan fungsi sinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 5, b = 7, γ = 60° memberi L = ½(5)(7)(√3/2) = 17,5√3/2 ≈ 15,16. Latihan: hitung luas segitiga dengan sisi 8 dan 10 dan sudut apit 135° (jawaban: 20√2 ≈ 28,28).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus dasar L = ½ × alas × tinggi diperlakukan sebagai prasyarat dari Geometri Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri dasar dengan fungsi sinus. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai cos γ alih-alih sin γ saat menghitung luas segitiga.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung luas saat sudut apit tumpul</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tanda sinus tetap positif pada kuadran II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luas segitiga tumpul tanpa menghasilkan angka negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Karena 0° &lt; γ &lt; 180°, nilai sin γ selalu positif; luas tidak pernah negatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sin(180° − θ) = sin θ &gt; 0 untuk θ ∈ (0°, 90°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sin γ langsung di kalkulator; jangan menambahkan tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 8, b = 10, γ = 135° memberi L = 40 sin 135° = 40(√2/2) = 20√2 ≈ 28,28. Latihan: bandingkan luas (a = 6, b = 9) untuk γ = 30° dan γ = 150° (jawaban: keduanya sama persis, 13,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sudut dalam segitiga (0° &lt; γ &lt; 180°).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan identitas sudut berelasi Buku 01–04. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sudut tumpul menghasilkan luas negatif karena menyamakan sifat sinus dengan kosinus.</p>
  </details>
  <details>
  <summary><h3>C. Mencari sudut apit dari luas dan dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Membalik rumus L = ½ab sin γ dan mewaspadai dua kemungkinan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sudut apit yang sesuai bila luas dan dua sisi pengapit diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Dari sin γ = 2L/(ab), selalu periksa dua kemungkinan sudut yang berjumlah 180° (lancip dan tumpul) kecuali ada syarat tambahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sin γ = 2L / (ab), syarat keberadaan: 2L ≤ ab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika 2L = ab, sudut tunggal γ = 90°. Jika 2L &lt; ab, ada dua solusi: γ_1 = arcsin(2L/(ab)) dan γ_2 = 180° − γ_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 6, b = 10, L = 15 memberi sin γ = 30/60 = 0,5 ⇒ γ = 30° atau γ = 150°. Latihan: periksa apakah segitiga ada jika a = 4, b = 5, L = 12 (jawaban: tidak mungkin karena 2L = 24 &gt; ab = 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Membutuhkan konteks soal (lancip/tumpul) untuk memilih solusi tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan ambiguitas sinus Buku 16. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan γ = 30° dan melupakan solusi tumpul γ = 150°.</p>
  </details>
  <details>
  <summary><h3>D. Luas maksimum untuk dua sisi tetap</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sudut siku-siku memaksimalkan luas bagi panjang a dan b tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nilai sudut apit optimal dan luas maksimum secara langsung tanpa turunan.</p>
  <h4>Poin bahasan</h4>
  <p>Karena nilai maksimum sin γ adalah 1 (dicapai tepat pada γ = 90°), maka L_maks = ½ab.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>0 &lt; L(γ) = ½ab sin γ ≤ ½ab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan γ = 90° ketika ditanya luas terbesar dari dua panjang sisi tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua sisi 9 m dan 12 m menghasilkan luas maksimum ½(9)(12) = 54 m^2 saat saling tegak lurus. Latihan: tentukan luas maksimum untuk sisi 7 cm dan 14 cm (jawaban: 49 cm^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi keliling tetap (segitiga sama sisi).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rentang fungsi sinus pada geometri bidang. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semakin besar sudut tumpul semakin besar pula luas segitiganya.</p>
  </details>
  <details>
  <summary><h3>E. Luas segitiga dari koordinat atau satu sisi dan dua sudut</h3></summary>
  <p><strong>Catatan:</strong> Perluasan ringan ke konfigurasi ASA/AAS sebelum dibandingkan dengan Heron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luas bila data awal berupa dua sudut dan satu sisi (bukan SAS).</p>
  <h4>Poin bahasan</h4>
  <p>Temukan sisi kedua lewat hukum sinus b = a sin β / sin α lalu substitusi ke L = ½ab sin γ sehingga L = a^2 sin β sin γ / (2 sin α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus ASA/AAS: L = a^2 sin β sin γ / (2 sin α).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sudut ketiga terlebih dahulu agar ketiga sudut tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: α = 30°, β = 60°, γ = 90°, a = 5 memberi L = 25(√3/2)(1)/(2·0,5) = 12,5√3 ≈ 21,65. Latihan: uji rumus dengan a = 10, α = β = 45°, γ = 90° (jawaban: 50).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai jembatan dari Bab 6 ke Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hukum sinus Buku 16 secara singkat. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasangkan sin α di pembilang alih-alih di penyebut pada rumus ASA/AAS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rumus Heron</h2></summary>

<p><em>Konteks bab:</em> Membahas rumus Heron secara ringkas sebagai jembatan antara hukum kosinus dan luas segitiga SSS, dengan detail historis/geometris penuh tetap di Geometri Buku 09.</p>

  <details>
  <summary><h3>A. Menurunkan rumus Heron dari L = ½ab sin γ dan hukum kosinus</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian trigonometris Heron memakai identitas sin^2 γ = 1 − cos^2 γ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan rumus Heron secara aljabar menggunakan hukum kosinus.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusikan cos γ = (a^2 + b^2 − c^2)/(2ab) ke L^2 = ¼a^2 b^2 (1 − cos γ)(1 + cos γ), faktorkan selisih kuadrat, dan kenalkan s = (a+b+c)/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semiperimeter: s = (a + b + c)/2; L = √(s(s − a)(s − b)(s − c)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kunci: 1 − cos γ = [c^2 − (a−b)^2]/(2ab) = (c−a+b)(c+a−b)/(2ab) = 2(s−a)(s−b)/(ab).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 13, 14, 15 memiliki s = 21, L = √(21·8·7·6) = √7056 = 84. Latihan: hitung luas segitiga 6, 8, 10 memakai Heron (jawaban: s = 12, L = 24).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan trigonometris; bukti klasik Euclid dibiarkan di Geometri Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dan Bab 6 secara langsung. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi keliling dengan 2 sehingga memasukkan a + b + c sebagai nilai s.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung luas segitiga dengan sisi desimal</h3></summary>
  <p><strong>Catatan:</strong> Prosedur rapi saat s menghasilkan pecahan atau desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi rumus Heron tanpa kesalahan pengurangan atau akar.</p>
  <h4>Poin bahasan</h4>
  <p>Selalu periksa jumlah (s − a) + (s − b) + (s − c) = s sebelum mengalikan keempat faktor di bawah tanda akar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas cek: (s − a) + (s − b) + (s − c) = 3s − (a + b + c) = s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis baris tabel kecil berisi s, s−a, s−b, s−c lalu verifikasi jumlah tiga faktor terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 5, 7, 9 memberi s = 10,5; faktor: 5,5; 3,5; 1,5 (jumlah 10,5!). L = √(10,5·5,5·3,5·1,5) ≈ 17,41. Latihan: hitung luas segitiga 5, 6, 7 (jawaban: s = 9, L = √216 = 6√6 ≈ 14,70).</p>
  <h4>Batas Cakupan</h4>
  <p>Sisi harus memenuhi a + b &gt; c agar semua faktor positif.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7.A untuk angka non-bulat. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan perkalian saat salah satu faktor s − a bernilai nol atau negatif.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan efisiensi Heron dan ½ab sin γ</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan Heron lebih cepat daripada mencari sudut terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode luas paling efisien pada data SSS tanpa banyak pembulatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada data SSS, Heron menghitung luas dalam satu langkah langsung tanpa fungsi trigonometri invers. Namun pada segitiga sangat tipis, rumus Kahan lebih stabil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan langkah: Heron (4 pengurangan + 3 perkalian + 1 akar) vs. kosinus+sinus (arccos + sin).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih Heron untuk SSS normal; pilih ½ab sin γ untuk SAS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 5, 7, 9, Heron memberi 17,41 langsung tanpa menghitung γ ≈ 95,74°. Latihan: bandingkan hasil ½(5)(7)sin(95,74°) (jawaban: ≈ 17,41, identik).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyinggung kestabilan numerik secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Tabel Pilihan Rumus Bab 10. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sudut dahulu dengan arccos dibulatkan lalu menghitung luas sehingga menambah galat.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung tinggi segitiga melalui luas Heron</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan Heron dengan L = ½ah_a untuk mendapatkan panjang garis tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jarak tegak lurus titik sudut ke sisi di hadapannya pada segitiga SSS.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah L didapat lewat Heron, tinggi ke sisi a adalah h_a = 2L / a.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_a = 2L/a, h_b = 2L/b, h_c = 2L/c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisi terpendek selalu memiliki garis tinggi terpanjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada segitiga 13, 14, 15 (L = 84), tinggi ke alas 14 adalah h_b = 168/14 = 12. Latihan: hitung tinggi ke sisi 13 dan 15 (jawaban: h_a = 168/13 ≈ 12,92; h_c = 168/15 = 11,2).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada geometri bidang segitiga sembarang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani luas ke aplikasi jarak tegak lurus. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 sehingga membagi L langsung dengan alas.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas cakupan terhadap Geometri Buku 09</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fokus buku pada sisi trigonometri tanpa mengulang seluruh teori Heron geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan pembagian topik luas segitiga antar buku dalam seri.</p>
  <h4>Poin bahasan</h4>
  <p>Geometri Buku 09 memuat pembuktian sintetik Heron, jari-jari lingkaran dalam r = L/s, dan variasi bentuk segitiga. Buku 17 memusatkan perhatian pada keterkaitan Heron dengan hukum kosinus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan rujukan silang: r = L/s dan R = abc/(4L) dibahas lengkap di Geometri Buku 09.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Heron sebagai pelengkap ketika data lapangan berupa tiga panjang sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: survei tanah dengan pita ukur saja menghasilkan data SSS cocok untuk Heron. Latihan: sebutkan mengapa buku ini tidak membuktikan Heron secara Euclid (jawaban: untuk menghindari duplikasi dengan Geometri Buku 09).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam jari-jari lingkaran dalam/luar di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan Batas Cakupan di kepala berkas. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang daftar teorema Geometri Buku 09 yang tidak dibutuhkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Luas segitiga sembarang</h2></summary>

<p><em>Konteks bab:</em> Mengintegrasikan ketiga metode luas (alas-tinggi, SAS, dan Heron) untuk berbagai pola data segitiga sembarang.</p>

  <details>
  <summary><h3>A. Memilih metode luas dari kombinasi data soal</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan data diketahui dengan rumus luas terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rumus luas yang tepat untuk SAS, SSS, ASA/AAS, dan segitiga siku-siku.</p>
  <h4>Poin bahasan</h4>
  <p>SAS → ½ab sin γ; SSS → Heron; siku-siku → ½ × alas × tinggi; ASA/AAS → a^2 sin β sin γ / (2 sin α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel cepat pasangan input → rumus luas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keberadaan sudut apit terlebih dahulu sebelum memilih Heron.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data a = 6, b = 8, γ = 30° memakai ½ab sin γ = 12. Latihan: tentukan luas segitiga siku-siku dengan sisi siku-siku 9 dan 12 (jawaban: 54).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas luas segitiga dari koordinat 3 titik determinan penuh (dibahas di Aljabar Linear/Geometri Analitik).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 6 dan Bab 7. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Heron untuk soal SAS dengan terlebih dulu menghitung sisi ketiga secara tidak efisien.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung luas bila satu sudut luar atau sudut refleksi diketahui</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi sudut luar menjadi sudut dalam apit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan sudut apit internal dari informasi sudut pelurus atau arah kompas.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut dalam segitiga γ = 180° − γ_luar; untuk arah bearing, kurangkan kedua arah sudut dari titik yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>γ_dalam = 180° − γ_luar atau γ = |θ_2 − θ_1| (bila ≤ 180°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan sudut yang dimasukkan ke sin γ berada pada rentang (0°, 180°).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua sisi 10 m dan 15 m bertemu dengan sudut luar 150° ⇒ sudut dalam 30°, L = 75 sin 30° = 37,5 m^2. Latihan: hitung luas jika sudut luar 120° (jawaban: 75√3/2 ≈ 64,95 m^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sudut tunggal di satu simpul.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan soal cerita navigasi dan lahan Bab 15. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan sudut &gt; 180° langsung ke rumus sinus sehingga menghasilkan luas negatif.</p>
  </details>
  <details>
  <summary><h3>C. Luas segitiga sama kaki dan sama sisi lewat sinus</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus ringkas khusus untuk segitiga simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luas segitiga sama kaki dan sama sisi secara cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sama sisi dengan sisi s: L = ½s^2 sin 60° = (s^2√3)/4. Untuk sama kaki dengan dua kaki r dan sudut puncak θ: L = ½r^2 sin θ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_samasisi = (s^2√3)/4; L_samakaki = ½r^2 sin θ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus khusus ini saat menghitung sektor juring dan tembereng lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tembereng berjari-jari r = 10 cm dan sudut pusat 60° memiliki segitiga sama sisi berluas 25√3 ≈ 43,30 cm^2. Latihan: hitung luas segitiga sama kaki dengan kaki 8 cm dan sudut puncak 120° (jawaban: 16√3 ≈ 27,71 cm^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Luas busur/juring penuh bukan fokus utama bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6.A ke bentuk simetris. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar memakai sudut alas sebagai sudut puncak θ pada rumus ½r^2 sin θ.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung luas segitiga tumpul dalam bingkai gabungan</h3></summary>
  <p><strong>Catatan:</strong> Teknik pengurangan luas segitiga besar dikurangi segitiga bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi hasil rumus trigonometri memakai dekomposisi geometris.</p>
  <h4>Poin bahasan</h4>
  <p>Jika segitiga ABC tumpul di C, tarik tinggi dari B ke perpanjangan AC di D sehingga L(ABC) = L(ABD) − L(CBD).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi selisih luas: L(ABC) = ½(b + CD)h − ½(CD)h = ½bh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan untuk pengecekan ganda pada soal survei penting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: b = 10, CD = 4, h = 6 memberi L(ABD) = 42, L(CBD) = 12, selisih 30 = ½(10)(6). Latihan: uji dengan b = 7, CD = 3, h = 8 (jawaban: 40 − 12 = 28).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai metode verifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.C dengan perhitungan luas. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan luas segitiga bantu di luar alih-alih mengurangkannya.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan dua segitiga dengan keliling sama</h3></summary>
  <p><strong>Catatan:</strong> Eksplorasi numerik hubungan bentuk segitiga terhadap luasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara kuantitatif bahwa segitiga lebih simetris memiliki luas lebih besar.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk keliling tetap K = 18 (s = 9), segitiga sama sisi (6, 6, 6) memiliki luas terbesar dibanding (5, 6, 7) atau (4, 6, 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan isoperimetrik segitiga: L ≤ (K^2√3)/36.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas beberapa tripel sisi dengan jumlah tetap menggunakan Heron.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk K = 18: (6,6,6) → L = 9√3 ≈ 15,59; (5,6,7) → L = 6√6 ≈ 14,70; (4,6,8) → L = 3√15 ≈ 11,62. Latihan: hitung luas (3, 7, 8) (jawaban: 6√3 ≈ 10,39).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ketaksamaan AM-GM secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju pemecahan segi banyak Bab 9. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua segitiga berkeliling sama pasti memiliki luas yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Luas segi banyak lewat pemecahan</h2></summary>

<p><em>Konteks bab:</em> Membagi segiempat dan poligon tak beraturan menjadi segitiga agar luasnya dapat dihitung memakai hukum kosinus dan rumus luas.</p>

  <details>
  <summary><h3>A. Memecah segiempat menjadi dua segitiga dengan diagonal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan satu diagonal sebagai sisi bersama dua segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luas segiempat cembung dari empat sisi dan satu sudut.</p>
  <h4>Poin bahasan</h4>
  <p>Jika sudut B diketahui di antara sisi a dan b, tarik diagonal d = AC dengan hukum kosinus. Luas total adalah L(ABC) + L(ACD) memakai ½ab sin B dan Heron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_segiempat = L_1 + L_2 dengan diagonal pemisah d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: pilih diagonal yang berhadapan dengan sudut diketahui. Langkah 2: hitung d dengan hukum kosinus. Langkah 3: hitung L_1 dan L_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segiempat ABCD dengan AB = 6, BC = 8, ∠B = 90° ⇒ d = 10, L_1 = 24; jika CD = 13, DA = 15 maka L_2 = √(19·9·6·4) = 6√114 ≈ 64,06; total ≈ 88,06. Latihan: hitung luas jika CD = 6, DA = 8 (jawaban: 24 + 24 = 48).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus segiempat sederhana yang tidak saling menyilang; diagonal harus berada di dalam poligon.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 3, Bab 6, dan Bab 7. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik diagonal yang tidak membelah segiempat melalui sudut yang diketahui sehingga sudut terpecah tak diketahui.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung luas segiempat cekung dengan hati-hati</h3></summary>
  <p><strong>Catatan:</strong> Membedakan diagonal dalam dan diagonal luar pada poligon cekung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih diagonal dalam yang sah agar luas kedua segitiga dapat dijumlahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada segiempat cekung dengan sudut refleksi (&gt; 180°) di titik B, hanya diagonal yang berawal dari B yang berada seluruhnya di dalam segiempat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut refleksi: 180° &lt; θ &lt; 360°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan diagonal dari simpul cekung, bukan diagonal penghubung dua simpul di sampingnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika simpul B masuk ke dalam, tarik diagonal BD; bila memakai diagonal AC yang di luar, luas menjadi selisih L(ACD) − L(ACB). Latihan: sebutkan mengapa menjumlahkan L(ACD) + L(ACB) pada diagonal luar salah (jawaban: karena menghitung dua kali area di luar poligon).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus poligon cekung lanjutan di luar fokus utama buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan ketelitian pemecahan bidang Bab 9.A. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan luas kedua segitiga pada diagonal luar sehingga hasilnya jauh terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Luas poligon beraturan n sisi dalam lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Membagi poligon beraturan menjadi n segitiga sama kaki kongruen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan memakai rumus L = ½ n R^2 sin(360°/n).</p>
  <h4>Poin bahasan</h4>
  <p>Hubungkan pusat lingkaran luar ke n simpul poligon; setiap sudut pusat adalah 360°/n dan dua kaki segitiga sama dengan jari-jari R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_n = ½ n R^2 sin(360°/n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sudut pusat θ = 360°/n lalu kalikan luas satu segitiga dengan n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: heksagon beraturan dengan R = 10 memiliki n = 6, θ = 60°, L = 3(100)(√3/2) = 150√3 ≈ 259,81. Latihan: hitung luas oktagon beraturan berjari-jari R = 10 (jawaban: 400 sin 45° = 200√2 ≈ 282,84).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk poligon beraturan (semua sisi dan sudut sama).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8.C ke banyak sisi. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sudut dalam poligon ((n−2)·180°/n) alih-alih sudut pusat 360°/n.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung luas segi lima dan segi enam tak beraturan</h3></summary>
  <p><strong>Catatan:</strong> Triangulasi bertahap menjadi n − 2 segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan pengukuran diagonal minimum untuk poligon tak beraturan.</p>
  <h4>Poin bahasan</h4>
  <p>Poligon n sisi selalu dapat dipecah menjadi n − 2 segitiga menggunakan n − 3 diagonal yang tidak saling berpotongan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah diagonal pemisah = n − 3; jumlah segitiga = n − 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari satu titik patokan (misal A), ukur semua sisi keliling dan diagonal ke titik-titik tak bertetangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segi lima (n = 5) butuh 2 diagonal (AC, AD) dan terbagi menjadi 3 segitiga (ABC, ACD, ADE). Latihan: berapa diagonal dan segitiga yang dibutuhkan untuk lahan segi tujuh (jawaban: 4 diagonal, 5 segitiga).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi seluruh titik sudut terbaca pada satu bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan studi kasus pembagian tanah Bab 20. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung luas lahan n sisi hanya dengan mengukur sisi kelilingnya saja (segiempat atau lebih tidak kaku tanpa diagonal!).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kewajaran luas total poligon</h3></summary>
  <p><strong>Catatan:</strong> Uji batas cepat memakai kotak pembatas dan pembagian alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan diagonal atau salah ketik sebelum hasil akhir dipakai.</p>
  <h4>Poin bahasan</h4>
  <p>Tarik diagonal alternatif lain bila tersedia data sudut kedua; kedua cara pemecahan harus memberi luas total yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Invariansi triangulasi: L_cara1 = L_cara2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil jumlah L_i dengan estimasi kotak persegi panjang pembungkus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebidang tanah berukuran kira-kira 20 m × 30 m (600 m^2), hasil 1.450 m^2 atau 95 m^2 langsung terdeteksi keliru. Latihan: sebutkan syarat minimal pengecekan silang dua cara pada segiempat (jawaban: diperlukan data sudut atau diagonal kedua).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pemeriksaan kewajaran operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 19. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak melakukan uji silang meskipun satu angka terketik terbalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel pilihan rumus</h2></summary>

<p><em>Konteks bab:</em> Merangkum seluruh rumus hukum kosinus dan luas segitiga dalam satu panduan referensi cepat yang siap cetak.</p>

  <details>
  <summary><h3>A. Tabel keputusan mencari sisi dan sudut</h3></summary>
  <p><strong>Catatan:</strong> Merangkum masukan, rumus utama, dan urutan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih rumus tepat untuk SAS, SSS, ASA, AAS, dan SSA dalam satu pandangan.</p>
  <h4>Poin bahasan</h4>
  <p>Susun kolom: Data Diketahui, Jumlah Solusi, Rumus Utama, Catatan Keamanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi konsisten: sisi a, b, c; sudut berhadapan α, β, γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kolom Catatan Keamanan untuk mengingatkan arccos sudut terbesar pada SSS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: SSS → 1 (jika a+b&gt;c) → cos γ = (a^2+b^2−c^2)/(2ab) → mulai dari sudut terbesar. Latihan: lengkapi baris SAS (jawaban: 1 solusi, c = √(a^2+b^2−2ab cos γ)).</p>
  <h4>Batas Cakupan</h4>
  <p>Berupa tabel ringkasan, tidak menambah pembuktian baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 1–5. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi sudut kapital dan huruf kecil tanpa penjelasan konsisten.</p>
  </details>
  <details>
  <summary><h3>B. Tabel perbandingan rumus luas segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan keempat rumus luas sesuai masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih rumus luas paling cepat tanpa langkah tak perlu.</p>
  <h4>Poin bahasan</h4>
  <p>Alas-tinggi (dasar), ½ab sin γ (SAS), Heron (SSS), dan a^2 sin β sin γ/(2 sin α) (ASA/AAS).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh rumus mengembalikan satuan luas kuadrat (misal m^2, cm^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan rumus yang memakai data asli soal secara langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: SAS → L = ½ab sin γ → sudut apit di antara dua sisi. Latihan: rumus mana untuk data dua sisi 5, 8 dan tinggi ke sisi 8 adalah 4? (jawaban: alas-tinggi, L = ½·8·4 = 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup segitiga bidang Euclid.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 6–9. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor ½ pada rumus ½ab sin γ.</p>
  </details>
  <details>
  <summary><h3>C. Tabel nilai kosinus dan sinus sudut istimewa pada [0°, 180°]</h3></summary>
  <p><strong>Catatan:</strong> Referensi cepat untuk perhitungan tanpa kalkulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca nilai eksak sin dan cos untuk kelipatan 30° dan 45° di kuadran I dan II.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kuadran II, sin tetap positif sementara cos berbalik tanda menjadi negatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut kunci: 30°, 45°, 60°, 90°, 120°, 135°, 150°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan cos(180° − θ) = −cos θ untuk mengisi baris tumpul dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: θ = 120° → sin = √3/2, cos = −1/2. Latihan: sebutkan sin dan cos untuk θ = 150° (jawaban: sin = 1/2, cos = −√3/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat sudut istimewa; sudut umum tetap memakai kalkulator.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 01–04 dengan Buku 17. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis cos 150° = +√3/2 akibat lupa kuadran II.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa sebelum dan sesudah menghitung</h3></summary>
  <p><strong>Catatan:</strong> Checklist operasional 5 poin untuk menghindari kekeliruan teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurangi galat tanda, mode kalkulator, dan ketaksamaan segitiga.</p>
  <h4>Poin bahasan</h4>
  <p>Lima cek: (1) mode DEG/RAD, (2) sketsa dan label, (3) syarat ketaksamaan segitiga, (4) tanda cos γ, (5) jumlah sudut 180°.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist biner: Ya / Belum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan cek 1–3 sebelum menghitung dan cek 4–5 sesudah menghitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: siswa menemukan c = 2 dari a = 5, b = 8 → gagal cek 3 karena 5 + 2 = 7 &lt; 8. Latihan: cek mode kalkulator bila sin 30° = −0,988 (jawaban: mode RAD, harus diubah ke DEG).</p>
  <h4>Batas Cakupan</h4>
  <p>Ditujukan untuk praktik pengerjaan soal dan tugas lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 11 dan Bab 19. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek mode DEG/RAD saat berganti dari soal kalkulus ke soal segitiga.</p>
  </details>
  <details>
  <summary><h3>E. Peta rujukan rumus lintas buku dalam cabang Trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas Buku 17 terhadap Buku 16, 18, dan Geometri Buku 09.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memudahkan pembaca menemukan materi prasyarat atau lanjutan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 16: hukum sinus &amp; ambigu; Buku 17: hukum kosinus &amp; luas SAS/SSS; Buku 18: vektor &amp; produk titik; Geometri Buku 09: luas dasar &amp; Heron sintetik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keterkaitan lintas bab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan buku ini bersama buku tetangga saat menghadapi proyek besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika soal meminta komponen gaya dari dua tarikan, lanjutkan ke Buku 18. Latihan: di buku mana dibahas kasus ambigu SSA secara menyeluruh? (jawaban: Buku 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup referensi internal seri.</p>
  <h4>Keterkaitan</h4>
  <p>Konsisten dengan Batas Cakupan awal berkas. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari penurunan proyeksi vektor penuh di Buku 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum hukum kosinus</h2></summary>

<p><em>Konteks bab:</em> Katalog kesalahan paling sering muncul pada aljabar, tanda, pembulatan, dan satuan beserta cara perbaikannya.</p>

  <details>
  <summary><h3>A. Salah urutan operasi a^2 + b^2 − 2ab cos γ</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan koefisien −2ab ke a^2 + b^2 sebelum dikalikan cos γ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dan memperbaiki kesalahan prioritas perkalian terhadap pengurangan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada ekspresi P − Q cos γ, nilai Q terikat erat dengan cos γ; tidak sah menulis (P − Q) cos γ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk salah: (a^2 + b^2 − 2ab) cos γ. Bentuk benar: (a^2 + b^2) − (2ab cos γ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda kurung pengaman pada (2ab cos γ) setiap kali melakukan substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 5, b = 7, γ = 60° → salah: (74 − 70)(0,5) = 2 ⇒ c = 1,41; benar: 74 − 35 = 39 ⇒ c ≈ 6,24. Latihan: perbaiki kesalahan (25 + 64 − 80) cos 60° = 4,5 (jawaban: 89 − 40 = 49 ⇒ c = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kalkulasi manual maupun kalkulator tanpa kurung.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat prosedur Bab 3.A. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pengurangan di kiri selalu dikerjakan lebih dulu daripada perkalian di kanan.</p>
  </details>
  <details>
  <summary><h3>B. Lupa tanda minus ganda pada sudut tumpul</h3></summary>
  <p><strong>Catatan:</strong> Menulis 74 − 35 alih-alih 74 − (−35) ketika γ &gt; 90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah hasil sisi ketiga terlalu pendek pada segitiga tumpul.</p>
  <h4>Poin bahasan</h4>
  <p>Bila γ &gt; 90°, sisi c wajib lebih panjang daripada √(a^2 + b^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda ganda: − (negatif) = + (positif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tanda kurung negatif eksplisit saat mensubstitusi nilai cos γ negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 5, b = 7, γ = 120° → salah: √(74 − 35) ≈ 6,24; benar: √(74 − (−35)) = √109 ≈ 10,44. Latihan: cek jawaban c = 8 untuk a = 6, b = 10, γ = 120° (jawaban: salah karena 8 &lt; √136; benar c = 14).</p>
  <h4>Batas Cakupan</h4>
  <p>Terjadi hanya saat γ ∈ (90°, 180°).</p>
  <h4>Keterkaitan</h4>
  <p>Berakar dari Bab 1.E. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda minus nilai cos γ agar tampak lebih mudah dihitung.</p>
  </details>
  <details>
  <summary><h3>C. Lupa menarik akar di langkah akhir</h3></summary>
  <p><strong>Catatan:</strong> Melaporkan nilai c^2 sebagai panjang sisi c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membiasakan pemeriksaan satuan (m^2 vs. m) untuk menangkap c^2 yang belum diakarkan.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai c^2 memiliki satuan kuadrat dan biasanya jauh melampaui batas atas a + b sehingga mudah dideteksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>c^2 = 39 m^2 ⇒ c = √39 m ≈ 6,24 m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jawaban akhir langsung dengan a + b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = 3, b = 4, γ = 90°, melapor c = 25 jelas mustahil karena 3 + 4 = 7. Latihan: deteksi kesalahan bila a = 5, b = 7, γ = 60° dijawab c = 39 (jawaban: belum diakarkan, seharusnya √39 ≈ 6,24).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada semua soal mencari sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemeriksaan Bab 19. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin hasil tampilan kalkulator langsung sebelum menekan tombol √.</p>
  </details>
  <details>
  <summary><h3>D. Salah memasangkan pembilang dan penyebut rumus sudut</h3></summary>
  <p><strong>Catatan:</strong> Menukar posisi c^2 dengan a^2 atau b^2 saat mencari γ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin konsistensi antara sisi yang dikurangkan dan sudut yang dihasilkan.</p>
  <h4>Poin bahasan</h4>
  <p>Sisi yang berada tepat di depan sudut yang dicari wajib berdiri sendirian dengan tanda minus di pembilang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>γ ↔ −c^2 di pembilang, dan 2ab di penyebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pasangan huruf (a, b, γ) sebelum substitusi angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencari γ pada 5, 7, 9 → salah: (49 + 81 − 25)/(2·7·9) menghasilkan sudut α = 33,56°; benar: (25 + 49 − 81)/(2·5·7) = −0,1 ⇒ γ = 95,74°. Latihan: periksa apakah sudut terbesar selalu berhadapan dengan sisi terpanjang (jawaban: ya).</p>
  <h4>Batas Cakupan</h4>
  <p>Terjadi terutama pada soal SSS.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4.A. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghafal bentuk c dan gagal memodifikasi huruf saat mencari α atau β.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan mode kalkulator (DEG vs. RAD) dan pembulatan dini</h3></summary>
  <p><strong>Catatan:</strong> Dua sumber galat komputasi paling umum dalam ujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah hasil menyimpang akibat satuan sudut salah atau pembulatan terlalu awal.</p>
  <h4>Poin bahasan</h4>
  <p>Misal cos(60) di mode RAD bernilai −0,9524 (seolah sudut tumpul!), bukan +0,5. Pembulatan dini pada cos γ atau c merusak ketelitian sudut akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DEG: satu putaran = 360°; RAD: satu putaran = 2π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat kalkulator: ketik cos 60; pastikan muncul 0,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 5, b = 7, γ = 60° pada mode RAD memberi c = √(74 − 70(−0,9524)) ≈ 11,86 (salah jauh dari 6,24!). Latihan: sebutkan hasil sin 90 di mode DEG vs. RAD (jawaban: 1 vs. ≈ 0,894).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika titik-ambang IEEE-754 mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis galat Bab 16. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa indikator kecil D/DEG/R/RAD pada layar kalkulator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan sisi ketiga</h2></summary>

<p><em>Konteks bab:</em> Kumpulan latihan bertingkat untuk memperkuat penguasaan kasus SAS mulai dari bilangan bulat hingga sudut tumpul dan radian.</p>

  <details>
  <summary><h3>A. Latihan SAS dengan sudut istimewa 60° dan 120°</h3></summary>
  <p><strong>Catatan:</strong> Soal tanpa kalkulator yang menghasilkan akar atau bilangan bulat bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih substitusi eksak dan penyederhanaan bentuk akar.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus pada kombinasi klasik seperti (3, 8, 60° → 7) dan (3, 5, 120° → 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas cepat: a^2 + b^2 − ab untuk γ = 60°; a^2 + b^2 + ab untuk γ = 120°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis jawaban dalam bentuk akar paling sederhana lalu taksir desimalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 5, b = 8, γ = 60° ⇒ c = √(25 + 64 − 40) = √49 = 7. Latihan: hitung c untuk a = 7, b = 8, γ = 120° (jawaban: √(49+64+56) = √169 = 13).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup sudut 60° dan 120°.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung dari Bab 3.A dan 3.C. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah tanda di depan ab antara kasus 60° dan 120°.</p>
  </details>
  <details>
  <summary><h3>B. Latihan SAS dengan sudut 30°, 45°, dan 135°</h3></summary>
  <p><strong>Catatan:</strong> Melibatkan bilangan irasional √2 dan √3 dalam bentuk akar bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai evaluasi numerik dengan pendekatan √2 ≈ 1,414 dan √3 ≈ 1,732.</p>
  <h4>Poin bahasan</h4>
  <p>Sederhanakan koefisien di depan √2 atau √3 sebelum mencari nilai desimal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cos 45° = √2/2; cos 135° = −√2/2; cos 30° = √3/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bentuk eksak terlebih dahulu lalu hitung nilai desimal 2 angka di belakang koma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 4, b = 6, γ = 45° ⇒ c^2 = 52 − 24√2 ≈ 18,06 ⇒ c ≈ 4,25. Latihan: hitung c untuk a = 4, b = 6, γ = 135° (jawaban: √(52 + 24√2) ≈ 9,27).</p>
  <h4>Batas Cakupan</h4>
  <p>Memperbolehkan kalkulator untuk tahap penarikan akar akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas variasi sudut istimewa Bab 12.A. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 52 − 24√2 ≈ 28√2 (mengurangkan suku rasional dengan suku irasional).</p>
  </details>
  <details>
  <summary><h3>C. Latihan SAS sudut sembarang (derajat)</h3></summary>
  <p><strong>Catatan:</strong> Latihan realistis menyerupai data survei lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang sisi dengan konsisten dalam satu ekspresi kalkulator.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan empat soal dengan variasi sudut lancip (28°, 73°) dan tumpul (108°, 146°).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan panjang harus seragam sebelum substitusi (misal semua dalam meter).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji batas |a − b| &lt; c &lt; a + b setelah setiap soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 12 m, b = 15 m, γ = 73° ⇒ c^2 = 369 − 360 cos 73° ≈ 263,75 ⇒ c ≈ 16,24 m. Latihan: hitung c untuk a = 12 m, b = 15 m, γ = 108° (jawaban: ≈ 21,91 m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak termasuk konversi derajat-menit-detik (DMS) lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani latihan kelas ke survei Bab 15. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan sentimeter untuk a dan meter untuk b.</p>
  </details>
  <details>
  <summary><h3>D. Latihan SAS dengan sudut dalam radian</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan penggunaan mode RAD pada masalah fisika dan kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi hukum kosinus saat sudut diberikan sebagai kelipatan π atau radian desimal.</p>
  <h4>Poin bahasan</h4>
  <p>π/3 rad = 60°, 2π/3 rad = 120°, 3π/4 rad = 135°.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi bila perlu: derajat = radian × 180°/π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan indikator kalkulator sesuai format sudut soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 6, b = 10, γ = π/3 ⇒ c = √(136 − 60) = √76 = 2√19 ≈ 8,72. Latihan: hitung c untuk a = 6, b = 10, γ = 2π/3 (jawaban: √196 = 14).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi trigonometri kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi ke mata kuliah kalkulus. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 1,2 rad ketika kalkulator dalam mode DEG.</p>
  </details>
  <details>
  <summary><h3>E. Latihan variasi mencari parameter a atau b terbalik</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan kuadrat bila sisi apit yang belum diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan panjang sisi b ketika a, c, dan γ diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Susun ulang menjadi b^2 − (2a cos γ)b + (a^2 − c^2) = 0 dan terapkan rumus kuadrat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus kuadrat: b = [2a cos γ ± √(4a^2 cos^2 γ − 4(a^2 − c^2))]/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil hanya akar positif; jika dua akar positif muncul, keduanya sah secara geometris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 5, c = 7, γ = 60° memberi b^2 − 5b − 24 = 0 ⇒ (b − 8)(b + 3) = 0 ⇒ b = 8. Latihan: selesaikan b untuk a = 3, c = 7, γ = 120° (jawaban: b^2 + 3b − 40 = 0 ⇒ b = 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Terkait langsung dengan kasus SSA pada Bab 5.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji fleksibilitas aljabar pembaca. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memfaktorkan salah tanda sehingga memperoleh sisi negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan sudut</h2></summary>

<p><em>Konteks bab:</em> Latihan terstruktur menentukan sudut dari tiga sisi (SSS), mengklasifikasikan segitiga, dan memecahkan soal sudut dengan perbandingan sisi.</p>

  <details>
  <summary><h3>A. Latihan SSS menghasilkan sudut istimewa</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tripel sisi dengan rasio kosinus ½, −½, 0, dan √2/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali sudut istimewa dari nilai pecahan sederhana arccos.</p>
  <h4>Poin bahasan</h4>
  <p>Sisi 3, 5, 7 selalu memberi sudut terbesar 120°; sisi 7, 8, 13 memberi sudut terbesar 120°.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio klasik: cos γ = −1/2 ⇒ γ = 120°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sederhanakan pecahan di pembilang dan penyebut sebelum memanggil arccos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 3, 5, 7 → cos γ = (9 + 25 − 49)/(30) = −15/30 = −1/2 ⇒ γ = 120°. Latihan: cari sudut terbesar pada segitiga 5, 7, 8 (jawaban: cos γ = (25 + 49 − 64)/70 = 1/7 ≈ 0,1429 ⇒ γ ≈ 81,79°; untuk rasio eksak 1/2 pada segitiga 3, 7, 8, sudut di hadapan sisi 7 memiliki cos β = (9 + 64 − 49)/48 = 24/48 = 1/2 ⇒ β = 60°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tepat untuk latihan tanpa kalkulator.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 4.A secara langsung. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyederhanakan −15/30 menjadi −1/2.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menentukan ketiga sudut segitiga sembarang</h3></summary>
  <p><strong>Catatan:</strong> Penyelesaian penuh SSS disertai pengecekan jumlah 180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung α, β, dan γ dari tiga panjang sisi tak istimewa secara teliti.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan hukum kosinus tiga kali secara independen untuk pembuktian diri bahwa jumlahnya tepat 180°.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembulatan standar: dua desimal derajat (misal 43,90°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hasil masing-masing arccos dan jumlahkan ketiganya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 5, 7, 9 memberi α ≈ 33,56°, β ≈ 50,70°, γ ≈ 95,74° (jumlah 180,00°). Latihan: tentukan ketiga sudut segitiga 6, 8, 11 (jawaban: 32,16°; 45,21°; 102,64°; jumlah = 180,01°).</p>
  <h4>Batas Cakupan</h4>
  <p>Toleransi pembulatan ±0,02° diperbolehkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4.C dan 4.E. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencari satu sudut lalu menebak dua sudut sisanya.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menentukan jenis segitiga dari rasio sisi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan skala k pada perbandingan sisi a : b : c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sudut dan jenis segitiga ketika hanya rasio sisi yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut segitiga tidak bergantung pada skala ukuran; ganti a : b : c = 5 : 7 : 9 menjadi panjang uji 5, 7, 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Invariansi kesebangunan: (ka, kb, kc) memiliki sudut sama dengan (a, b, c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih faktor skala k = 1 untuk kemudahan aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rasio 4 : 5 : 6 memiliki 16 + 25 − 36 = +5 &gt; 0 ⇒ segitiga lancip dengan sudut terbesar ≈ 82,82°. Latihan: tentukan jenis segitiga dengan rasio 5 : 12 : 14 (jawaban: 25 + 144 − 196 = −27 &lt; 0, tumpul).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak bisa digunakan untuk mencari luas tanpa panjang aktual.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep kesebangunan dengan Bab 4.D. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka variabel skala k harus dicari sebelum menghitung arccos.</p>
  </details>
  <details>
  <summary><h3>D. Latihan sudut pada dua segitiga yang menempel</h3></summary>
  <p><strong>Catatan:</strong> Menentukan sudut total atau selisih dari gabungan dua segitiga SSS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjumlahkan sudut dari dua segitiga bersebelahan secara geometris.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung sudut yang berhimpit di titik simpul sama pada masing-masing segitiga lalu jumlahkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∠DAB = ∠DAC + ∠CAB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar sketsa terpisah untuk tiap segitiga agar tidak salah memasangkan sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika segitiga pertama siku-siku (∠DAC = 36,87°) dan segitiga kedua sama sisi (∠CAB = 60°), maka ∠DAB = 96,87°. Latihan: jika segitiga 3-4-5 menempel pada sisi 5 dengan segitiga sama sisi 5-5-5, tentukan sudut total di ujung sisi 3 dan 5 (jawaban: 53,13° + 60° = 113,13°).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup segitiga pada satu bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan poligon Bab 9. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sudut yang tidak terletak di titik simpul yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyaring data SSS tidak valid</h3></summary>
  <p><strong>Catatan:</strong> Melatih kewaspadaan terhadap soal dengan data mustahil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menolak perhitungan sudut jika syarat ketaksamaan segitiga gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Masukkan satu atau dua kasus palsu di antara soal normal agar pembaca terbiasa menguji a + b &gt; c lebih dulu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji wajib: a + b &gt; c untuk a ≤ b ≤ c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika gagal, tulis simpulan 'tidak membentuk segitiga' tanpa menghitung arccos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisi 4, 5, 10 → 4 + 5 = 9 &lt; 10 (tidak valid). Latihan: uji (6, 9, 14) dan (6, 9, 15) (jawaban: pertama valid, kedua degenerat/gagal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian angka kompleks dari arccos(x) untuk |x| &gt; 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4.B. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menganggap hasil error kalkulator disebabkan kerusakan alat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan luas</h2></summary>

<p><em>Konteks bab:</em> Latihan bertingkat menghitung luas dengan ½ab sin γ, Heron, mencari parameter terbalik dari luas, dan perbandingan luas.</p>

  <details>
  <summary><h3>A. Latihan luas SAS sudut istimewa dan sembarang</h3></summary>
  <p><strong>Catatan:</strong> Variasi sisi bulat dan desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luas secara cepat dengan ketelitian dua desimal.</p>
  <h4>Poin bahasan</h4>
  <p>Sertakan kombinasi lancip, siku-siku, dan tumpul dalam satu paket latihan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L = ½ab sin γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan luas kuadrat ditulis di jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 12 cm, b = 15 cm, γ = 30° ⇒ L = 90(0,5) = 45 cm^2. Latihan: hitung luas untuk a = 12 cm, b = 15 cm, γ = 150° (jawaban: 45 cm^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sudut 0° &lt; γ &lt; 180°.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung dari Bab 6. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis satuan cm alih-alih cm^2.</p>
  </details>
  <details>
  <summary><h3>B. Latihan luas SSS memakai Heron</h3></summary>
  <p><strong>Catatan:</strong> Memakai tripel Heron bulat dan sisi desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luas dari tiga sisi dan memverifikasi jumlah faktor.</p>
  <h4>Poin bahasan</h4>
  <p>Tripel klasik: (13, 14, 15 → 84), (4, 13, 15 → 24), (5, 12, 13 → 30).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>s = (a + b + c)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa (s−a) + (s−b) + (s−c) = s sebelum mengalikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 4, 13, 15 memiliki s = 16; L = √(16·12·3·1) = √576 = 24. Latihan: hitung luas segitiga 10, 17, 21 (jawaban: s = 24, L = √(24·14·7·3) = √7056 = 84).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ulang tidak diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung dari Bab 7. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung s − a sehingga produk menjadi negatif.</p>
  </details>
  <details>
  <summary><h3>C. Latihan mencari sisi atau sudut dari luas yang diketahui</h3></summary>
  <p><strong>Catatan:</strong> Soal terbalik untuk memperkuat manipulasi aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan b atau γ jika L dan komponen lain diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Dari L = ½ab sin γ, diperoleh b = 2L/(a sin γ) dan sin γ = 2L/(ab) (waspadai dua sudut pelurus).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua solusi sudut bila 2L &lt; ab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kewajaran apakah segitiga hasil bersifat lancip atau tumpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L = 24, a = 8, γ = 30° ⇒ b = 48/(8·0,5) = 12. Latihan: cari dua kemungkinan sudut γ bila L = 12√3, a = 6, b = 8 (jawaban: sin γ = √3/2 ⇒ γ = 60° atau 120°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian b untuk Heron terbalik derajat empat.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 6.C. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan solusi kedua 120° saat memecahkan sin γ = √3/2.</p>
  </details>
  <details>
  <summary><h3>D. Latihan perbandingan luas dua segitiga berbagi sudut</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fakta bahwa sin γ saling meniadakan dalam rasio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio luas tanpa mencari nilai numerik sin γ.</p>
  <h4>Poin bahasan</h4>
  <p>Jika dua segitiga memiliki sudut γ sama (atau berpelurus), maka L_1 / L_2 = (a_1 b_1) / (a_2 b_2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio luas sudut sama: L_1 : L_2 = (a_1 b_1) : (a_2 b_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coret sin γ di pembilang dan penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_1 = 4, b_1 = 6, a_2 = 8, b_2 = 9 dengan sudut sama ⇒ L_1/L_2 = 24/72 = 1/3. Latihan: bila sisi a digandakan dan b dilipatgandakan tiga kali sementara γ tetap, berapa kali lipat luasnya? (jawaban: 6 kali lipat).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku apabila sudut apit identik atau berjumlah 180°.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar rasio dengan rumus Bab 6.A. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio luas sebanding dengan (a_1 + b_1)/(a_2 + b_2).</p>
  </details>
  <details>
  <summary><h3>E. Latihan luas poligon gabungan beraturan dan tak beraturan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pemecahan segitiga ke bentuk praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luas segiempat atau heksagon dalam satu alur rapi.</p>
  <h4>Poin bahasan</h4>
  <p>Gabungkan hasil dua atau lebih segitiga dan verifikasi terhadap ukuran persegi pembungkus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_total = ∑ L_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan nomor pada setiap segitiga bagian (L_1, L_2, ...) agar mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segiempat PQRS dipecah diagonal PR = 10 menjadi dua segitiga siku-siku (6, 8, 10) → total luas 24 + 24 = 48. Latihan: hitung luas pentagon beraturan dengan jari-jari lingkaran luar R = 10 (jawaban: 250 sin 72° ≈ 237,76).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan latihan studi kasus lahan Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjumlahkan seluruh potongan segitiga pada hasil akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita luas lahan tak beraturan</h2></summary>

<p><em>Konteks bab:</em> Mengubah data pengukuran lapangan menjadi model segitiga dan menghitung luas serta estimasi biaya.</p>

  <details>
  <summary><h3>A. Lahan segitiga dengan halangan kolam atau rawa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisi tak terjangkau dari titik patok dan menghitung luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan deskripsi naratif survei ke data SAS.</p>
  <h4>Poin bahasan</h4>
  <p>Ukur dua jarak dari patok aman ke kedua ujung batas (a dan b) dan sudut di antara keduanya (γ).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemodelan: patok pengamatan = simpul γ; jarak ukur = sisi a, b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lebar halangan c dengan hukum kosinus dan luas area dengan ½ab sin γ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak ke pohon A = 40 m, ke batu B = 55 m, sudut apit 68° ⇒ c ≈ 54,56 m, luas ≈ 1.019,90 m^2. Latihan: hitung jarak AB jika sudut apit 110° (jawaban: ≈ 78,29 m).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi lahan datar (tanpa kemiringan elevasi vertikal).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3 dan Bab 6. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar posisi patok bukan di sudut apit γ.</p>
  </details>
  <details>
  <summary><h3>B. Lahan segiempat dengan satu sudut pagar terukur</h3></summary>
  <p><strong>Catatan:</strong> Menghitung luas bidang tanah pekarangan tak beraturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah segiempat menjadi dua segitiga dari data empat panjang pagar dan satu sudut.</p>
  <h4>Poin bahasan</h4>
  <p>Diagonal di hadapan sudut terukur membagi lahan menjadi satu segitiga SAS dan satu segitiga SSS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan: meter → m^2; 1 hektare = 10.000 m^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diagonal d memakai hukum kosinus, lalu L_1 (SAS) + L_2 (Heron).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pagar berurutan 20 m, 30 m, 25 m, 28 m dengan sudut antara sisi 20 dan 30 adalah 90° ⇒ d = √1300 ≈ 36,06 m; L_1 = 300 m^2; s_2 ≈ 44,53 m; L_2 ≈ 348,94 m^2; total ≈ 648,94 m^2. Latihan: konversi luas tersebut ke are (1 are = 100 m^2) (jawaban: ≈ 6,49 are).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi kelengkungan bumi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 9.A pada konteks properti. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan panjang pagar yang tidak bersebelahan dengan sudut terukur.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung kebutuhan pagar dan biaya berdasarkan luas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran matematis ke keputusan anggaran nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung keliling pagar tambahan dan total biaya pembelian material.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya pagar proporsional terhadap keliling (m), sedangkan biaya pupuk/rumput proporsional terhadap luas (m^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya_pagar = K × harga/m; Biaya_lahan = L × harga/m^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan mencampur keliling dan luas saat mengalikan harga satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sisi hilang c ≈ 54,56 m dengan pagar Rp150.000/m, biaya tambahan ≈ Rp8.184.000. Latihan: hitung biaya rumput Rp25.000/m^2 untuk lahan 650 m^2 (jawaban: Rp16.250.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Harga hanya ilustrasi perhitungan; tidak membahas pajak/inflasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi soal cerita terapan Bab 15.A–B. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan luas terlalu kasar sebelum mengalikan tarif satuan besar.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung luas lahan dari dua sudut dan jarak antar-patok</h3></summary>
  <p><strong>Catatan:</strong> Survei garis pangkal (baseline) dengan teodolit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan hukum sinus untuk melengkapi satu sisi lalu menghitung luas.</p>
  <h4>Poin bahasan</h4>
  <p>Jika kedua sudut dari ujung garis pangkal a diketahui, sudut ketiga γ = 180° − α − β dan luas mengikuti rumus ASA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L = a^2 sin α sin β / (2 sin γ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar arah hadap kedua pengukur dari garis pangkal yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis pangkal 50 m, sudut 42° dan 63° ⇒ γ = 75°, L = 2500 sin 42° sin 63° / (2 sin 75°) ≈ 771,54 m^2. Latihan: hitung sudut puncak bila sudut pangkal 50° dan 55° (jawaban: 75°).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan triangulasi geodesi lanjutan ada di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6.E dengan praktik survei. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sudut luar alih-alih sudut dalam segitiga terhadap garis pangkal.</p>
  </details>
  <details>
  <summary><h3>E. Menyajikan laporan hasil ukur yang dapat diaudit</h3></summary>
  <p><strong>Catatan:</strong> Menulis asumsi datar, alat ukur, dan tingkat pembulatan pada jawaban akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun jawaban soal cerita secara terstruktur dan mudah diperiksa ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Sertakan sketsa berlabel, daftar asumsi, angka antara 4 desimal, dan simpulan lengkap dengan satuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format 4 baris: Diketahui, Model, Hitung, Simpulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah jawaban masuk akal secara fisik (misal tidak mungkin lahan pekarangan seluas 100 hektare).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jarak AB adalah 54,56 m dengan luas 1.019,90 m^2 (asumsi bidang datar).' Latihan: sebutkan dua asumsi utama pada perhitungan luas lahan memakai segitiga bidang (jawaban: permukaan datar dan garis batas lurus).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar hukum sertifikasi pertanahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani menuju analisis galat Bab 16. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka saja tanpa satuan atau konteks fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir galat pengukuran</h2></summary>

<p><em>Konteks bab:</em> Menilai dampak ketidakpastian panjang pita ukur dan sudut busur terhadap sisi c dan luas segitiga.</p>

  <details>
  <summary><h3>A. Pengaruh galat kecil pada panjang sisi terhadap c</h3></summary>
  <p><strong>Catatan:</strong> Menaksir seberapa besar perubahan c saat Δa atau Δb kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan nilai c nominal terhadap c maksimum dan c minimum dari batas toleransi ukur.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan metode interval ekstrem (menguji a ± Δa dan b ± Δb) sebagai cara intuitif sebelum kalkulus diferensial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi: a ∈ [a − Δa, a + Δa]; galat relatif = Δc / c × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung c_min dan c_max menggunakan nilai batas sisi yang ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 10 ± 0,1 m, b = 10 ± 0,1 m, γ = 60° memberi c_nom = 10, c_min = 9,9, c_max = 10,1 (galat ±1%). Latihan: hitung rentang sisi c jika γ = 90° dengan a = 3 ± 0,1 dan b = 4 ± 0,1 (jawaban: 4,86 hingga 5,14).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan pendekatan batas ekstrem tanpa turunan parsial penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ketelitian komputasi Bab 3.E. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira galat 1% pada kedua sisi selalu menghasilkan galat 2% tanpa melihat geometri sudut.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas sisi c terhadap galat sudut γ</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sudut sangat kecil atau sangat besar memiliki sensitivitas berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perubahan Δc ketika sudut γ meleset ±1°.</p>
  <h4>Poin bahasan</h4>
  <p>Karena turunan d(cos γ)/dγ = −sin γ, perubahan sudut ±1° paling terasa saat γ dekat 90° dan paling kecil saat γ dekat 0° atau 180°.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan sudut dalam radian: 1° = π/180 ≈ 0,01745 rad.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan c(γ + 1°) dan c(γ − 1°) secara langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 10, b = 10, γ = 60° ± 1° memberi c(59°) ≈ 9,85 dan c(61°) ≈ 10,15 (selisih ±0,15 m). Bandingkan γ = 170° ± 1°: c(169°) ≈ 19,91 vs. c(171°) ≈ 19,94 (±0,015 m). Latihan: uji sensitivitas pada γ = 90° ± 1° untuk a = b = 10 (jawaban: c(89°) ≈ 14,02, c(91°) ≈ 14,27, ±0,12 m).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan evaluasi numerik langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan dasar kualitas bagi survei lapangan Bab 15. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka Δγ = 1 dalam derajat langsung ke rumus diferensial tanpa mengonversi ke radian.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakstabilan arccos saat sudut dekat 0° atau 180°</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rumus sudut hukum kosinus kehilangan presisi untuk segitiga sangat pipih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi konfigurasi segitiga yang rentan terhadap galat pembulatan arccos.</p>
  <h4>Poin bahasan</h4>
  <p>Di dekat cos γ = ±1, kemiringan grafik kosinus sangat landai sehingga galat kecil 0,001 pada cos γ dapat menggeser sudut beberapa derajat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cos 0° = 1; cos 2° ≈ 0,9994 (selisih hanya 0,0006!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan banyak desimal (6+) pada rasio (a^2 + b^2 − c^2)/(2ab) ketika sudut diduga sangat lancip atau sangat tumpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih cos γ antara 1° dan 5° hanya 0,00365; pembulatan ke 2 desimal (1,00) menelan seluruh sudut menjadi 0°. Latihan: bandingkan cos 175° dan cos 179° (jawaban: −0,9962 vs. −0,9998).</p>
  <h4>Batas Cakupan</h4>
  <p>Alternatif rumus setengah sudut (haversine) dibahas pada trigonometri sferis Buku 20–24.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan komputasi numerik dengan Bab 4. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan rasio kosinus ke 2 angka desimal sebelum memanggil arccos.</p>
  </details>
  <details>
  <summary><h3>D. Galat luas pada rumus ½ab sin γ</h3></summary>
  <p><strong>Catatan:</strong> Menilai dampak toleransi pita ukur dan busur terhadap luas lahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir rentang luas minimum dan maksimum pada konfigurasi SAS.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sudut lancip, galat positif Δa, Δb, Δγ semuanya memperbesar luas. Pada sudut tumpul, Δγ positif justru memperkecil sin γ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_maks = ½(a+Δa)(b+Δb) sin(γ_ekstrem).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda perubahan sin γ terlebih dahulu (naik pada 0°–90°, turun pada 90°–180°).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 10 ± 0,2, b = 10 ± 0,2, γ = 90° ± 2° ⇒ L_nom = 50, L_min = ½(9,8)^2 sin 88° ≈ 47,99, L_maks = ½(10,2)^2 sin 90° = 52,02. Latihan: mengapa sin 92° tidak dipakai untuk L_maks? (jawaban: karena nilai sin maksimum adalah 1 pada tepat 90°).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi galat independen sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 6.D ke toleransi ukur. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memasukkan γ + Δγ untuk L_maks meskipun γ sudah berada di atas 90°.</p>
  </details>
  <details>
  <summary><h3>E. Angka penting (significant figures) dalam pelaporan</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jumlah digit jawaban akhir terhadap ketelitian data awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kesan presisi palsu dari tampilan 10 digit kalkulator.</p>
  <h4>Poin bahasan</h4>
  <p>Jika sisi diketahui hingga 2 angka penting (misal 5,0 m dan 7,0 m), jawaban akhir dibulatkan ke 2 angka penting (6,2 m), bukan 6,244997998 m.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi umum: 2 angka penting sisi ↔ sudut ke satuan derajat; 3 angka penting ↔ 0,1°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan digit penuh selama proses, bulatkan hanya pada baris hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisi 12 m dan 15 m (2 angka penting) dengan sudut 73° → tulis c ≈ 16 m (atau 16,2 m untuk tugas kelas). Latihan: bulatkan luas 1.019,8974 m^2 ke 3 angka penting (jawaban: 1.020 m^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyesuaikan konvensi buku ajar sains/teknik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju pemeriksaan akhir Bab 19. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan pada setiap langkah tengah sehingga menumpuk galat hingga 1–2%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Hukum kosinus dan vektor</h2></summary>

<p><em>Konteks bab:</em> Jembatan konseptual menuju Buku 18: menunjukkan hubungan antara penjumlahan/pengurangan vektor bidang dan hukum kosinus.</p>

  <details>
  <summary><h3>A. Panjang selisih dua vektor sebagai sisi ketiga segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menggambar vektor u, v, dan u − v membentuk segitiga dengan sudut apit θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan rumus |u − v|^2 menggunakan hukum kosinus.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika pangkal vektor u dan v dihimpitkan dengan sudut θ di antaranya, vektor u − v menghubungkan kedua ujungnya sehingga panjangnya persis c.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|u − v|^2 = |u|^2 + |v|^2 − 2|u||v| cos θ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi besar |u|, |v|, dan sudut θ di antara kedua pangkal vektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |u| = 5, |v| = 7, θ = 60° ⇒ |u − v| = √(25 + 49 − 35) = √39 ≈ 6,24. Latihan: hitung |u − v| bila |u| = 4, |v| = 9, θ = 120° (jawaban: √133 ≈ 11,53).</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi komponen vektor dan proyeksi penuh menjadi milik Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Pratinjau langsung menuju Buku 18. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan rumus |u − v| dengan |u + v| tanpa memeriksa tanda sudut θ.</p>
  </details>
  <details>
  <summary><h3>B. Panjang resultan penjumlahan dua gaya</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sudut pelurus 180° − θ pada aturan jajar genjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan asal tanda plus (+) pada rumus resultan gaya R^2 = F_1^2 + F_2^2 + 2F_1 F_2 cos θ.</p>
  <h4>Poin bahasan</h4>
  <p>Pada segitiga penjumlahan ujung-ke-pangkal, sudut di dalam segitiga adalah 180° − θ sehingga −2F_1 F_2 cos(180° − θ) = +2F_1 F_2 cos θ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R^2 = |u + v|^2 = |u|^2 + |v|^2 + 2|u||v| cos θ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan θ adalah sudut antara pangkal kedua gaya, bukan sudut dalam segitiga ujung-ke-pangkal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua gaya 5 N dan 7 N membentuk sudut 60° ⇒ R = √(25 + 49 + 35) = √109 ≈ 10,44 N. Latihan: hitung R bila kedua gaya tegak lurus (jawaban: √74 ≈ 8,60 N).</p>
  <h4>Batas Cakupan</h4>
  <p>Resultan lebih dari dua gaya dengan metode komponen dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri segitiga dengan mekanika dasar. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda minus saat menghitung resultan penjumlahan gaya dengan sudut apit pangkal θ.</p>
  </details>
  <details>
  <summary><h3>C. Intuisi awal produk titik dari hukum kosinus</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan u · v = |u||v| cos θ sebagai suku koreksi Pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami asal-usul geometris rumus produk titik sebelum mempelajarinya secara penuh di Buku 18.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan ekspansi |u − v|^2 = |u|^2 + |v|^2 − 2(u · v) dengan hukum kosinus |u|^2 + |v|^2 − 2|u||v| cos θ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>u · v = |u||v| cos θ (definisi geometris awal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika θ = 90°, cos θ = 0 sehingga u · v = 0 (dua vektor saling tegak lurus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika |u| = 4, |v| = 5, θ = 60°, maka u · v = 20(0,5) = 10. Latihan: berapa θ bila u · v = −20? (jawaban: 180°, berlawanan arah).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti studi lengkap produk titik dan proyeksi Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi mulus ke Buku 18. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil produk titik berupa vektor padahal berupa bilangan skalar.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan relatif dan arah tempuh pesawat/kapal</h3></summary>
  <p><strong>Catatan:</strong> Aplikasi dua vektor kecepatan dengan hukum kosinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju resultan pesawat terhadap tanah akibat angin silang.</p>
  <h4>Poin bahasan</h4>
  <p>Vektor kecepatan terhadap tanah adalah jumlah vektor kecepatan udara dan vektor kecepatan angin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v_tanah = v_udara + v_angin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah arah kompas (bearing) menjadi sudut dalam segitiga antara dua vektor kecepatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju udara 200 km/jam ke timur, angin 40 km/jam dari selatan ke utara (90°) ⇒ v_tanah = √(40000 + 1600) ≈ 203,96 km/jam. Latihan: jika angin bertiup ke timur laut (sudut 45° dari timur), hitung v_tanah (jawaban: √(41600 + 16000 cos 45°) ≈ 230,03 km/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan arah koreksi (crab angle) rinci memakai hukum sinus Buku 16 atau komponen Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis Bab 17.B. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara arah 'angin dari utara' dan 'angin menuju utara'.</p>
  </details>
  <details>
  <summary><h3>E. Kapan memakai hukum kosinus vs. komponen vektor</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan kepraktisan untuk 2 vektor dibanding 3+ vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode tersingkat sesuai banyaknya vektor pada soal.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk dua vektor saja, hukum kosinus cepat dan langsung. Untuk tiga vektor atau lebih, penguraian komponen (x, y) di Buku 18 jauh lebih rapi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>2 vektor → hukum kosinus/jajar genjang; ≥ 3 vektor → komponen i, j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi jumlah vektor sebelum memulai perhitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga gaya 10 N, 15 N, 20 N lebih mudah dijumlahkan via ΣF_x dan ΣF_y (Buku 18). Latihan: sebutkan mengapa 2 gaya berjumlah 15 N dan 20 N dengan sudut 72° nyaman memakai hukum kosinus (jawaban: cukup satu kali substitusi).</p>
  <h4>Batas Cakupan</h4>
  <p>Penguraian komponen lengkap dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup jembatan konseptual menuju Buku 18. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merangkai 4 gaya secara berulang memakai hukum kosinus sehingga rentan galat berantai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Gabungan hukum sinus kosinus</h2></summary>

<p><em>Konteks bab:</em> Menyelesaikan soal segitiga majemuk dan dua langkah yang memadukan Buku 16 dan Buku 17.</p>

  <details>
  <summary><h3>A. Pola klasik SAS → hukum kosinus → hukum sinus</h3></summary>
  <p><strong>Catatan:</strong> Rute standar menyelesaikan segitiga secara penuh dari data SAS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan alur dua tahap secara aman tanpa melupakan uji sudut tumpul.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan hukum kosinus untuk mencari sisi c; lalu gunakan hukum sinus untuk sudut yang berhadapan dengan sisi lebih pendek dari {a, b}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas sinus: pilih min(a, b) agar sudutnya dijamin lancip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akhiri dengan sudut ketiga = 180° − sudut_1 − sudut_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a = 7, b = 10, γ = 40° ⇒ c ≈ 6,46; cari α (hadap 7 &lt; 10) lewat sin α = 7 sin 40° / 6,46 ≈ 0,6965 ⇒ α ≈ 44,15°; maka β = 95,85° (tumpul!). Latihan: mengapa β tidak boleh dicari dulu memakai arcsin? (jawaban: karena arcsin akan mengembalikan 84,15° alih-alih 95,85°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus awal SSA ambigu.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Buku 16 dan Buku 17. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari sudut di hadapan sisi lebih besar memakai arcsin sehingga kehilangan sudut tumpul.</p>
  </details>
  <details>
  <summary><h3>B. Pola SSS → hukum kosinus → hukum sinus</h3></summary>
  <p><strong>Catatan:</strong> Mencari sudut terbesar dengan arccos sebelum beralih ke hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan segitiga SSS dengan beban hitung lebih ringan.</p>
  <h4>Poin bahasan</h4>
  <p>Begitu sudut terbesar didapat lewat arccos, kedua sudut sisa dijamin lancip sehingga hukum sinus aman dari ambiguitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah 1: arccos sudut terbesar; Langkah 2: arcsin sudut kedua; Langkah 3: selisih 180°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil akhir dengan uji kesebandingan sisi terhadap sudut (terbesar vs. terbesar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 5, 7, 9, cari γ ≈ 95,74° dulu; lalu sin α = 5 sin(95,74°)/9 ≈ 0,5528 ⇒ α ≈ 33,56°; β = 50,70°. Latihan: verifikasi apakah urutan sisi sesuai urutan sudut (jawaban: 5 &lt; 7 &lt; 9 dan 33,56° &lt; 50,70° &lt; 95,74°).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila ketaksamaan segitiga sudah lolos.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoptimalkan Bab 4.C. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mengabaikan aturan sudut terbesar saat beralih ke arcsin.</p>
  </details>
  <details>
  <summary><h3>C. Masalah dua segitiga berurutan (mencari sisi bersama)</h3></summary>
  <p><strong>Catatan:</strong> Menyambung satu segitiga ASA ke segitiga kedua SAS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meneruskan hasil sisi perantara tanpa membulatkan terlalu dini.</p>
  <h4>Poin bahasan</h4>
  <p>Segitiga pertama diselesaikan dengan hukum sinus untuk menemukan sisi bersama d; lalu d dipakai pada hukum kosinus segitiga kedua.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel jembatan: sisi bersama d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan d pada memori kalkulator sebelum masuk ke segitiga kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ΔABD (ASA) menghasilkan sisi bersama BD = 12,48 m; lanjut ΔBCD (SAS) dengan BC = 10 m, ∠CBD = 55° menghasilkan CD ≈ 10,61 m. Latihan: hitung luas ΔBCD dari data tersebut (jawaban: ≈ 51,12 m^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Semua titik tetap diasumsikan koplanar (satu bidang datar).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pemecahan bidang Bab 9. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sudut segitiga pertama langsung ke segitiga kedua tanpa memeriksa hubungannya.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung tinggi menara dari dua titik pengamatan segaris</h3></summary>
  <p><strong>Catatan:</strong> Masalah elevasi klasik yang memadukan sudut elevasi dan hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jarak miring dengan hukum sinus lalu tinggi vertikal dengan sinus siku-siku.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak antar-titik pengamat b, sudut elevasi dekat β dan jauh α menghasilkan sudut puncak β − α; selesaikan sisi miring d lalu h = d sin β.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus ringkas: h = b sin α sin β / sin(β − α).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua pengamat berada di sisi yang sama dan segaris dengan dasar menara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: b = 50 m, α = 30°, β = 45° ⇒ h = 50(0,5)(0,7071)/sin 15° ≈ 68,30 m. Latihan: hitung h jika b = 40 m, α = 30°, β = 60° (jawaban: 20√3 ≈ 34,64 m).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran astronomi dan survei lanjutan dibahas di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 18 dengan aplikasi teknik. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sudut puncak adalah α + β alih-alih β − α.</p>
  </details>
  <details>
  <summary><h3>E. Latihan integrasi memilih strategi tercepat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua rute berbeda untuk soal yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kombinasi hukum paling efisien sekaligus bebas ambiguitas.</p>
  <h4>Poin bahasan</h4>
  <p>Satu segitiga lengkap dapat diselesaikan dengan banyak urutan; pilih urutan dengan langkah invers trigonometri paling sedikit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran efisiensi: jumlah panggilan arccos/arcsin dan risiko ambiguitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rute murni hukum kosinus vs. gabungan kosinus+sinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk SAS, rute kosinus+sinus (aman) jauh lebih singkat dibanding tiga kali hukum kosinus. Latihan: sebutkan kapan rute tiga kali arccos tetap disukai (jawaban: saat mengaudit akurasi secara independen).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyelesaian tangan/kalkulator.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 19 dan kajian kasus Bab 20. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai cara paling panjang ketika solusi dua baris tersedia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pemeriksaan hasil hitung</h2></summary>

<p><em>Konteks bab:</em> Protokol audit mandiri menyeluruh untuk memastikan setiap sisi, sudut, dan luas yang dihasilkan bebas kesalahan.</p>

  <details>
  <summary><h3>A. Uji ketaksamaan segitiga dan batas urutan sisi-sudut</h3></summary>
  <p><strong>Catatan:</strong> Dua uji logika paling dasar yang langsung menangkap salah hitung besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kelayakan fisik hasil penyelesaian segitiga.</p>
  <h4>Poin bahasan</h4>
  <p>Sisi terpanjang wajib di hadapan sudut terbesar; sisi terpendek wajib di hadapan sudut terkecil; jumlah dua sisi kecil selalu lebih besar dari sisi terpanjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a &lt; b &lt; c ⇔ α &lt; β &lt; γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan kedua himpunan (sisi dan sudut) lalu cocokkan pasangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil a = 7, b = 10, c = 6 dengan α = 50°, β = 40°, γ = 90° langsung gagal karena sisi terpanjang b (10) memiliki sudut terkecil β (40°). Latihan: uji kelayakan (5, 8, 12) dengan sudut (20°, 35°, 125°) (jawaban: urutan sesuai).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji urutan ini perlu tetapi belum cukup tanpa uji rasio sinus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 1.D dan Bab 4. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontradiksi urutan sisi dan sudut karena yakin dengan langkah aljabar.</p>
  </details>
  <details>
  <summary><h3>B. Uji silang dengan hukum sinus pada hasil hukum kosinus</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan kuantitatif terkuat terhadap kesalahan tanda atau kalkulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan ketiga rasio a/sin α, b/sin β, c/sin γ sama hingga pembulatan.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung ketiga rasio diameter lingkaran luar 2R; perbedaan lebih dari 0,5% menandakan ada galat komputasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a / sin α ≈ b / sin β ≈ c / sin γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung semua tiga rasio memakai hasil sudut akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 5, 7, 9 diperoleh 5/sin(33,56°) ≈ 9,05; 7/sin(50,70°) ≈ 9,05; 9/sin(95,74°) ≈ 9,05. Latihan: deteksi kesalahan bila dua rasio memberi 9,05 dan satu memberi 11,4 (jawaban: pasangan sisi-sudut ketiga salah).</p>
  <h4>Batas Cakupan</h4>
  <p>Toleransi wajar bergantung pada angka penting soal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.E. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan dua rasio dan melewatkan sisi ketiga.</p>
  </details>
  <details>
  <summary><h3>C. Uji silang luas antara ½ab sin γ dan Heron</h3></summary>
  <p><strong>Catatan:</strong> Menguji kebenaran luas dan sudut sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi dua rumus luas yang secara struktural berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung luas dengan Heron (murni dari sisi) lalu bandingkan dengan ½ab sin γ (memakai sudut hasil arccos).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih relatif: |L_Heron − L_SAS| / L_Heron × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih kecil (&lt; 0,2%) berasal dari pembulatan; selisih besar menandakan sudut γ salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 5, 7, 9, Heron memberi 17,41 dan ½(5)(7)sin(95,74°) memberi 17,41. Latihan: uji bila γ salah dihitung sebagai 84,26° alih-alih 95,74° (jawaban: sin keduanya sama! Sehingga uji ini tetap perlu uji tanda a^2+b^2−c^2!).</p>
  <h4>Batas Cakupan</h4>
  <p>Waspadai kebutaan uji sinus terhadap sudut pelurus 180° − γ.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dan Bab 7. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan uji luas sinus saja untuk memastikan sudut sudah tumpul atau lancip.</p>
  </details>
  <details>
  <summary><h3>D. Uji identitas proyeksi a = b cos γ + c cos β</h3></summary>
  <p><strong>Catatan:</strong> Identitas pemeriksaan tambahan yang peka terhadap tanda lancip/tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sudut γ dengan pelurusnya 180° − γ secara langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Karena cos γ berubah tanda untuk sudut pelurus, identitas proyeksi a = b cos γ + c cos β akan langsung gagal jika sudut tumpul tertukar menjadi lancip.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a = b cos γ + c cos β; b = a cos γ + c cos α; c = a cos β + b cos α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sisi terpanjang di ruas kiri untuk pemeriksaan tanda paling sensitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 5, 7, 9, uji 9 = 5 cos(50,70°) + 7 cos(33,56°) = 5(0,6334) + 7(0,8333) ≈ 3,17 + 5,83 = 9,00! Latihan: periksa apa yang terjadi pada 5 = 7 cos(95,74°) + 9 cos(50,70°) (jawaban: −0,70 + 5,70 = 5,00, benar!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membutuhkan satu baris evaluasi kalkulator.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kebutaan uji sinus pada Bab 19.C. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda negatif cosinus sudut tumpul saat menjumlahkan proyeksi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir sebelum menyerahkan jawaban</h3></summary>
  <p><strong>Catatan:</strong> Protokol ringkas 4 langkah verifikasi untuk ujian maupun proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjadikan pemeriksaan akhir kebiasaan otomatis tanpa memakan banyak waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Cek 1: satuan dan angka penting. Cek 2: urutan sisi-sudut. Cek 3: jumlah sudut 180°. Cek 4: satu uji silang independen (proyeksi atau rasio sinus).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status audit: 4/4 LULUS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap poin setelah verifikasi langsung pada angka hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah menyelesaikan soal SAS, cek rasio sinus untuk ketiga pasangan dan uji 180°. Latihan: berapa waktu tambahan yang wajar untuk verifikasi? (jawaban: sekitar 30–60 detik per soal).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan penyelesaian kajian kasus utama Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh kendali mutu Buku 17. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menutup kertas soal segera setelah mendapat angka terakhir tanpa satu pun uji kewajaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Kajian kasus pembagian bidang tanah</h2></summary>

<p><em>Konteks bab:</em> Studi kasus terpadu penutup Buku 17: menghitung luas sebidang tanah segiempat tak beraturan, membaginya sama luas, dan mengaudit batas ukur.</p>

  <details>
  <summary><h3>A. Data survei lapangan dan pemodelan segiempat ABCD</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan data lengkap empat sisi pagar, satu sudut apit, dan asumsi datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar sketsa berlabel rapi dari data ukur lapangan.</p>
  <h4>Poin bahasan</h4>
  <p>Bidang tanah ABCD dengan AB = 40 m, BC = 30 m, CD = 35 m, DA = 25 m, dan sudut ∠B = 90°.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisi: a = AB = 40, b = BC = 30, c = CD = 35, d = DA = 25; diagonal AC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan bidang menjadi ΔABC (siku-siku) dan ΔACD (SSS).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diagonal AC = √(40^2 + 30^2) = 50 m tepat (tripel Pythagoras 3-4-5!). Latihan: pastikan ΔACD valid dengan ketaksamaan segitiga (jawaban: 25 + 35 = 60 &gt; 50, valid).</p>
  <h4>Batas Cakupan</h4>
  <p>Permukaan diasumsikan bidang datar tanpa kontur curam.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9.A dan Bab 15.B secara utuh. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih diagonal BD alih-alih AC sehingga tidak memanfaatkan sudut 90° di B.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung luas total lahan dan sudut-sudut batas</h3></summary>
  <p><strong>Catatan:</strong> Memakai rumus dasar untuk ΔABC, Heron untuk ΔACD, dan hukum kosinus untuk sudut batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendapatkan luas total lahan serta keempat sudut internal bidang tanah.</p>
  <h4>Poin bahasan</h4>
  <p>L(ABC) = ½(40)(30) = 600 m^2. Untuk ΔACD (25, 35, 50), s = 55; L(ACD) = √(55·30·20·5) = √165.000 ≈ 406,20 m^2. Total ≈ 1.006,20 m^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut di D: cos D = (25^2 + 35^2 − 50^2)/(2·25·35) = (625 + 1225 − 2500)/1750 = −650/1750 ≈ −0,3714.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah keempat sudut segiempat wajib tepat 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∠D ≈ 111,80°; ∠CAD ≈ 40,54°; ∠ACD ≈ 27,66°. Sudut ∠BAC = 36,87° dan ∠BCA = 53,13° ⇒ total ∠A = 77,41°, ∠B = 90,00°, ∠C = 80,79°, ∠D = 111,80° (jumlah = 360,00°!). Latihan: uji luas ΔACD memakai ½(25)(35)sin(111,80°) (jawaban: ≈ 406,20 m^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan koordinat GPS WGS84.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 4, 6, 7, dan 19. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan sudut dalam segiempat ke 180° alih-alih 360°.</p>
  </details>
  <details>
  <summary><h3>C. Membagi lahan menjadi dua bagian sama luas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan target luas tiap bagian dan mencari posisi patok bagi P pada sisi AB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang segmen BP agar garis CP membagi lahan tepat menjadi dua bagian sama luas.</p>
  <h4>Poin bahasan</h4>
  <p>Target tiap bagian = 1.006,20 / 2 = 503,10 m^2. Karena L(ABC) = 600 m^2 &gt; 503,10 m^2, patok bagi P harus terletak di dalam segmen AB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L(PBC) = ½ × BP × BC = 503,10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung BP = 2(503,10)/30 = 33,54 m dari titik B (atau AP = 6,46 m dari titik A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang pagar pemisah baru CP = √(33,54^2 + 30^2) ≈ 45,00 m. Latihan: verifikasi luas bagian kedua APCD = L(ACD) + L(APC) (jawaban: 406,20 + ½(6,46)(30) = 406,20 + 96,90 = 503,10 m^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau pembagian lurus dari simpul C ke sisi AB.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan perbandingan luas Bab 14.D. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus (Ed. 7), Cengage, Bab 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik tengah AB (20 m) otomatis membagi seluruh segiempat sama luas.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir biaya pagar pemisah dan dampak toleransi ukur</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan panjang pagar baru CP dengan estimasi anggaran dan batas toleransi ±0,1 m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun estimasi biaya pagar beserta rentang ketidakpastian wajarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pagar baru sepanjang 45,00 m dengan tarif Rp200.000/m memerlukan anggaran sekitar Rp9.000.000. Bila toleransi posisi BP ±0,1 m, perubahan luas tiap bagian hanya ±1,5 m^2 (±0,3%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔL = ½ × Δ(BP) × 30 = 15 × Δ(BP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan cadangan material ±5% untuk pemotongan di lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 45,00 m × 1,05 = 47,25 m kebutuhan pembelian material. Latihan: berapa perubahan luas jika Δ(BP) = 0,2 m? (jawaban: ±3,0 m^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ekonomi terbatas pada perkalian tarif dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 15.C dan Bab 16.D. Sumber: Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021), College Algebra and Trigonometry (Ed. 7), Pearson, Bab 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencantumkan toleransi ukur ketika membuat kesepakatan batas tanah.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan posisi Buku 17 menuju Buku 18</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh 20 bab dengan peta transisi ke vektor bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum capaian inti hukum kosinus dan luas segitiga sebelum beralih ke analisis vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Pembaca telah menguasai penyelesaian SAS/SSS, tiga rumus luas, triangulasi poligon, analisis galat, dan audit silang. Langkah berikutnya di Buku 18 memformalkan vektor bidang dan produk titik secara penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute kelanjutan: Buku 17 (segitiga bidang) → Buku 18 (vektor &amp; produk titik) → Buku 19 (fisika, teknik, astronomi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Bab 10 sebagai lembar referensi kerja dan Bab 19 sebagai protokol audit wajib.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada proyek penarikan benda di bidang miring (Buku 18 Bab 18), hukum kosinus dan penguraian sudut dari buku ini menjadi dasar perhitungan komponen gaya. Latihan: sebutkan perbedaan utama pendekatan segitiga Buku 17 dan komponen vektor Buku 18 (jawaban: segitiga cocok untuk 2 besaran/bangun tunggal, komponen vektor lebih efisien untuk 3+ gaya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan materi vektor lanjutan pada penutup ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 17 secara utuh menuju Buku 18. Sumber: Abramson, J. dkk. (2021), Algebra and Trigonometry 2e, OpenStax, Bab 10.2 (Non-right Triangles: Law of Cosines).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke trigonometri sferis (Buku 20–24) tanpa menuntaskan dasar vektor bidang.</p>
  </details>
</details>
