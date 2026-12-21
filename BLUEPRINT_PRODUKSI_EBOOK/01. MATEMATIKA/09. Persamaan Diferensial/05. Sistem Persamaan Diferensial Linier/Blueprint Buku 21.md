<h1>Stabilitas Sistem Linier dan Perilaku Asimptotik</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> stabilitas sistem linier koefisien konstan — kriteria nilai eigen, stabilitas asimptotik dan marginal, peta jejak-determinan, kriteria Routh-Hurwitz, laju peluruhan, respons keadaan tunak, serta penyetelan parameter aman; klasifikasi geometrik potret fase menjadi milik Buku 20, stabilitas sistem nonlinear dan kriteria Lyapunov menjadi milik Buku 23, dan interpretasi model populasi serta keseimbangannya menjadi milik cabang Matematika Terapan Buku 10.</p>

<details>
<summary><h2>Bab 1: Gagasan kestabilan sistem linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan fondasi definisi kestabilan untuk sistem linier otonom X' = AX di sekitar titik setimbang nol, dengan menekankan keterbatasan solusi terhadap gangguan awal. Seluruh uraian membedakan kestabilan dalam arti Lyapunov dari perilaku tak terbatas tanpa tumpang tindih dengan klasifikasi potret fase Buku 20 maupun teori nonlinear Buku 23.</p>

  <details>
  <summary><h3>A. Solusi tetap terbatas dan definisi kestabilan Lyapunov</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerangkan definisi formal kestabilan untuk titik setimbang X* = 0 pada sistem X' = AX melalui pasangan toleransi (ε, δ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keterbatasan solusi untuk setiap t ≥ 0 ketika kondisi awal berada di dalam bola berjari-jari δ.</li>
    <li>Perbedaan antara keterbatasan global untuk sistem linier homogen dan keterbatasan lokal di sekitar nol.</li>
    <li>Keterkaitan norma Euclidean ||X(t)|| dengan ukuran energi simpangan sistem fisis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik setimbang X* = 0 disebut stabil dalam arti Lyapunov apabila untuk setiap ε > 0 terdapat δ > 0 sedemikian sehingga ||X(0)|| ≤ δ berimplikasi ||X(t)|| ≤ ε untuk semua t ≥ 0 (Perko, 2001). Notasi X(t) ∈ R^n menyatakan vektor keadaan, A ∈ R^(n×n) matriks koefisien konstan, dan ||·|| norma Euclidean.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan norma awal ||X(0)||. 2) Cari batas atas ||e^(At)|| ≤ M untuk t ≥ 0. 3) Pilih δ = ε / M sehingga ||X(t)|| ≤ M·||X(0)|| ≤ ε untuk seluruh t ≥ 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem skalar x' = -2x, solusi x(t) = x₀·e^(-2t) memenuhi |x(t)| ≤ |x₀| untuk t ≥ 0 sehingga M = 1 dan δ = ε. Jika diinginkan |x(t)| ≤ 0,05, cukup pilih |x₀| ≤ 0,05. Latihan: tentukan δ untuk x' = -5x agar |x(t)| ≤ 0,02 sepanjang t ≥ 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji definisi keterbatasan Lyapunov pada sistem linier homogen; syarat asimptotik menuju nol dibahas di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada prasyarat dasar sistem persamaan diferensial linier dan nilai eigen. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Contoh sistem pegas-massa tanpa redaman yang terbatas) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Contoh sistem pegas-massa tanpa redaman yang terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterbatasan lintasan pada osilator harmonik sederhana dengan matriks koefisien skew-simetrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi persamaan orde dua x'' + ω²x = 0 ke bentuk sistem linier dua peubah.</li>
    <li>Kekekalan energi mekanik E = (1/2)v² + (1/2)ω²x² sebagai bukti keterbatasan solusi.</li>
    <li>Penentuan nilai δ terhadap ε yang bergantung pada frekuensi sudut ω.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem osilator harmonik x' = v, v' = -ω²x memiliki matriks A = [[0, 1], [-ω², 0]] dengan ω > 0 dan vektor keadaan X = [x, v]^T (Hirsch, Smale, & Devaney, 2012). Fungsi energi E(t) = (1/2)v(t)² + (1/2)ω²x(t)² bernilai konstan terhadap waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan dE/dt = 2v·v' + 2ω²x·x' = 2v(-ω²x) + 2ω²xv = 0. 2) Simpulkan E(t) = E(0). 3) Tentukan batas atas ||X(t)||² dalam fungsi E(0) dan ω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil ω = 2, sehingga x'' + 4x = 0 dan A = [[0, 1], [-4, 0]]. Dengan X(0) = [1, 0]^T, diperoleh x(t) = cos(2t) dan v(t) = -2 sin(2t), sehingga ||X(t)||² = cos²(2t) + 4 sin²(2t) ∈ [1, 4], selalu ≤ 2² = 4. Untuk ε = 0,5, pilih δ = ε/2 = 0,25. Latihan: ulangi perhitungan batas ||X(t)|| untuk ω = 3 dan X(0) = [0, 3]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggambar elips potret fase secara rinci karena kajian geometrik lengkap berada di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Solusi tetap terbatas dan definisi kestabilan Lyapunov). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Memeriksa keterbatasan melalui matriks fundamental e^(At)) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa keterbatasan melalui matriks fundamental e^(At)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah solusi sistem linier tetap terbatas dengan memeriksa norma matriks eksponensial e^(At) untuk t ≥ 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi solusi umum X(t) = e^(At)X(0) untuk matriks konstan A.</li>
    <li>Hubungan pertumbuhan suku t^k·e^(λt) terhadap keterbatasan norma matriks.</li>
    <li>Pengujian diagonal dan blok Jordan sederhana untuk melihat efek kelipatan eigen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks fundamental utama Φ(t) = e^(At) adalah deret pangkat matriks yang memenuhi Φ'(t) = AΦ(t) dan Φ(0) = I (Perko, 2001). Norma operator ||e^(At)|| didefinisikan sebagai sup ||e^(At)v|| untuk ||v|| = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung e^(At) dari dekomposisi eigen atau blok Jordan. 2) Ambil norma entri maksimum ||e^(At)||_∞. 3) Uji apakah sup untuk t ≥ 0 dari ||e^(At)||_∞ berhingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[0, 1], [0, 0]], e^(At) = [[1, t], [0, 1]]. Dengan X(0) = [0, 1]^T, solusi X(t) = [t, 1]^T memiliki ||X(t)|| = sqrt(t² + 1) → ∞ saat t → ∞ sehingga tidak terbatas meskipun nilai eigennya nol semua. Latihan: periksa keterbatasan e^(At) untuk A = [[-1, 2], [0, -1]].</p>

  <h4>Batas Cakupan</h4>
  <p>Metode umum komputasi eksponensial matriks n×n tidak diturunkan di sini melainkan dikutip sebagai alat uji stabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Contoh sistem pegas-massa tanpa redaman yang terbatas). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan sifat stabil dari batas solusi awal) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat stabil dari batas solusi awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum keputusan stabil atau tak stabil dari hasil pemeriksaan norma solusi pada selang t ≥ 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun argumen logika deduktif dari ketaksamaan norma menuju putusan stabil.</li>
    <li>Membedakan kegagalan syarat ε-δ akibat suku eksponensial positif vs suku polinomial t.</li>
    <li>Menyampaikan kesimpulan dengan bahasa yang tegas dan terukur tanpa klaim berlebih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem X' = AX dikatakan tak stabil jika terdapat minimal satu kondisi awal X(0) yang menghasilkan ||X(t)|| → ∞ saat t → ∞ (Boyce, DiPrima, & Meade, 2017). Kesimpulan harus menyebut kondisi awal atau norma penguji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa eksistensi suku e^(at) dengan a > 0. 2) Jika tidak ada, periksa eksistensi suku t^k·e^(iβt) dengan k ≥ 1. 3) Nyatakan putusan stabil atau tak stabil beserta alasannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X' = diag(-3, 0)X, solusi X(t) = [x₀e^(-3t), y₀]^T memenuhi ||X(t)|| ≤ ||X(0)|| untuk t ≥ 0, sehingga putusannya stabil (bukan asimptotik). Pada X' = diag(-3, 1)X, X(0) = [0, 0,01]^T tumbuh menjadi 0,01·e^t → ∞, sehingga tak stabil. Latihan: berikan putusan lengkap untuk X' = diag(0, 0, -2)X.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membedah desain pengendali umpan balik; perancangan parameter dibahas pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Memeriksa keterbatasan melalui matriks fundamental e^(At)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan memeriksa tanda bagian real solusi uji) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa tanda bagian real solusi uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi cepat faktor eksponensial e^(αt) dalam solusi eksplisit untuk mendeteksi stabilitas awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca eksponen real α dari suku e^(αt)cos(βt) dan e^(αt)sin(βt).</li>
    <li>Menentukan apakah suku polinomial pengali t^k mengubah status keterbatasan.</li>
    <li>Mengecek kombinasi linear beberapa mode sekaligus dalam satu vektor keadaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagian real Re(λ) = α menentukan selubung amplitudo e^(αt), sedangkan bagian imajiner Im(λ) = β hanya menentukan frekuensi osilasi (Hirsch, Smale, & Devaney, 2012). Notasi yang digunakan adalah λ = α + iβ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan setiap mode pada X(t) menjadi faktor t^k, e^(αt), dan fungsi trigonometri. 2) Catat tanda α untuk semua mode. 3) Tandai mode dominan dengan α terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan mode: (i) e^(-0,5t)cos(4t) memiliki α = -0,5 (meluruh); (ii) t·e^(-2t) memiliki α = -2 (meluruh karena eksponen mengalahkan polinomial); (iii) cos(3t) memiliki α = 0, k = 0 (terbatas); (iv) t·sin(3t) memiliki α = 0, k = 1 (tak terbatas). Latihan: klasifikasikan mode t²·e^(-0,1t)sin(t) dan e^(0,05t)cos(10t).</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan nilai eigen dari matriks koefisien secara aljabar dipusatkan pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan sifat stabil dari batas solusi awal). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa perilaku jauh saat waktu menuju tak hingga) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa perilaku jauh saat waktu menuju tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi limit sup dan perilaku asimptotik dari komponen solusi linier ketika t → ∞.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung limit lim X(t) saat t → ∞ untuk mode meluruh dan mengidentifikasi mode bertahan.</li>
    <li>Menjelaskan arti fisis amplitudo tunak pada sistem tanpa redaman.</li>
    <li>Mendeteksi mode yang memicu divergensi jangka panjang walaupun awal mula kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku jauh (long-term behavior) adalah sifat trajektori X(t) ketika t → ∞ (Boyce, DiPrima, & Meade, 2017). Sebuah sistem dikatakan bebas divergensi bila lim sup ||X(t)|| saat t → ∞ berhingga untuk setiap X(0) ∈ R^n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan mode dengan α = max Re(λ_j). 2) Jika α negatif, lim X(t) = 0. 3) Jika α = 0 dan sederhana, X(t) berosilasi atau menuju nilai tetap tak nol. 4) Jika α positif, ||X(t)|| divergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x(t) = 4e^(-t) + 2e^(-0,2t) - 3, suku transien 4e^(-t) menjadi 0,027 pada t = 5 dan 2e^(-0,2t) menjadi 0,736 pada t = 5, namun x(t) → -3 saat t → ∞. Pada t = 30, 2e^(-6) ≈ 0,005 sehingga jarak dari -3 kurang dari 0,01. Latihan: taksir waktu agar |5e^(-0,5t)| ≤ 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup respons paksaan eksternal periodik yang baru diulas pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan memeriksa tanda bagian real solusi uji). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 2: Kestabilan dari nilai eigen dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kestabilan dari nilai eigen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan persamaan karakteristik det(A - λI) = 0 langsung dengan kriteria kestabilan sistem linier konstan. Fokusnya adalah membaca bagian real seluruh nilai eigen dan menguji kasus akar kembar tanpa membuktikan teorema bentuk kanonik Jordan secara penuh.</p>

  <details>
  <summary><h3>A. Bagian real negatif sebagai syarat cukup dan perlu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dan menerapkan teorema kestabilan asimptotik berdasarkan kondisi Re(λ_j) < 0 untuk semua j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan polinom karakteristik p(λ) = det(A - λI) dengan eksponen solusi e^(λt).</li>
    <li>Teorema utama: semua nilai eigen di belahan kiri bidang kompleks menjamin stabilitas asimptotik.</li>
    <li>Pengertian spektral absis s(A) = max Re(λ_j) sebagai indikator tunggal stabilitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Absis spektral matriks A didefinisikan sebagai s(A) = max Re(λ) untuk seluruh λ ∈ σ(A), di mana σ(A) adalah spektrum nilai eigen A (Perko, 2001). Sistem X' = AX stabil asimptotik jika dan hanya jika s(A) negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun p(λ) = det(A - λI) = 0. 2) Cari seluruh akar λ_1, ..., λ_n di C. 3) Hitung s(A) = max Re(λ_j). 4) Simpulkan stabil asimptotik jika s(A) negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[-3, 1], [0, -2]], p(λ) = (-3-λ)(-2-λ) = 0 menghasilkan λ₁ = -3 dan λ₂ = -2. Karena s(A) = -2 < 0, sistem stabil asimptotik. Untuk A = [[-1, 2], [-2, -1]], p(λ) = (λ+1)² + 4 = 0 memberi λ = -1 ± 2i, sehingga s(A) = -1 < 0 dan tetap stabil asimptotik. Latihan: hitung s(A) untuk A = [[-4, 1], [2, -3]].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus umum penyelesaian polinomial derajat tiga atau empat secara tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 1: Gagasan kestabilan sistem linier. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Contoh penentuan nilai eigen matriks dua dan tiga peubah) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Contoh penentuan nilai eigen matriks dua dan tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung akar karakteristik secara sistematis pada matriks 2×2 dan 3×3 segitiga/blok untuk mengklasifikasi kestabilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan rumus kuadrat untuk matriks 2×2 dari jejak dan determinan.</li>
    <li>Memanfaatkan struktur matriks segitiga atas/bawah pada sistem 3×3.</li>
    <li>Memverifikasi hasil eigen dengan identitas jumlah eigen = jejak dan hasil kali eigen = determinan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks 2×2 A = [[a, b], [c, d]], persamaan karakteristiknya λ² - tr(A)λ + det(A) = 0 dengan tr(A) = a + d dan det(A) = ad - bc (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung tr(A) dan det(A). 2) Gunakan λ = (tr ± sqrt(tr² - 4det))/2. 3) Periksa λ₁ + λ₂ = tr(A) dan λ₁·λ₂ = det(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A = [[-2, 1], [-5, -4]]. Diperoleh tr(A) = -6, det(A) = 8 + 5 = 13, diskriminan = 36 - 52 = -16, sehingga λ = -3 ± 2i. Cek: λ₁+λ₂ = -6 = tr(A), λ₁λ₂ = 9 + 4 = 13 = det(A). Karena Re(λ) = -3 < 0, sistem stabil asimptotik. Latihan: cari nilai eigen matriks 3×3 segitiga atas dengan diagonal (-1, 0, -4) dan nyatakan stabilitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode numerik QR atau Jacobi untuk mencari nilai eigen matriks besar.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Bagian real negatif sebagai syarat cukup dan perlu). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Memeriksa akar kembar dan multiplisitas geometrik) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa akar kembar dan multiplisitas geometrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah nilai eigen berulang pada sumbu imajiner menyebabkan ketidakstabilan akibat kekurangan vektor eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan multiplisitas aljabar (m_a) dan multiplisitas geometrik (m_g).</li>
    <li>Aturan stabilitas ketika Re(λ) = 0: wajib m_a = m_g (semisimpel).</li>
    <li>Mengapa akar kembar dengan Re(λ) < 0 tetap stabil asimptotik meski ada suku t·e^(λt).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multiplisitas geometrik m_g(λ) adalah dim(ker(A - λI)), sedangkan m_a(λ) adalah orde akar λ pada polinom karakteristik (Hirsch, Smale, & Devaney, 2012). Sistem stabil (bukan asimptotik) bila s(A) = 0 dan m_g(λ) = m_a(λ) untuk setiap λ dengan Re(λ) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari semua akar λ dengan Re(λ) = 0 beserta m_a. 2) Hitung rank(A - λI) dan m_g = n - rank(A - λI). 3) Bandingkan m_g dengan m_a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A₁ = [[0, 0], [0, 0]], λ = 0 memiliki m_a = 2, rank(A₁) = 0 sehingga m_g = 2 (stabil). Untuk A₂ = [[0, 1], [0, 0]], λ = 0 memiliki m_a = 2, rank(A₂) = 1 sehingga m_g = 1 < 2 (tak stabil karena muncul suku t). Latihan: uji A₃ = [[-2, 1], [0, -2]] untuk λ = -2 dan jelaskan mengapa tetap stabil asimptotik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap teorema dekomposisi Jordan tidak diuraikan pada buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Contoh penentuan nilai eigen matriks dua dan tiga peubah). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan kestabilan spektral sistem linier) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan kestabilan spektral sistem linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan hasil perhitungan eigen dan pemeriksaan multiplisitas menjadi klasifikasi stabil asimptotik, stabil biasa, atau tak stabil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan tiga cabang dari spektrum σ(A): asimptotik, netral/marginal, dan tak stabil.</li>
    <li>Kesalahan klasik melupakan pengecekan m_g saat ada λ = 0 atau ±iω kembar.</li>
    <li>Format laporan kesimpulan yang ringkas dan dapat diaudit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi spektral membagi seluruh sistem otonom linier menjadi tiga kelas saling lepas: stabil asimptotik, stabil tidak asimptotik (marginal), dan tak stabil (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah ada Re(λ) positif, jika ya tak stabil. 2) Jika semua Re(λ) negatif, stabil asimptotik. 3) Jika s(A) = 0, cek m_g = m_a pada semua eigen berbagian real nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan tiga sistem: S1 punya σ = {-1, -2 ± i} → stabil asimptotik; S2 punya σ = {-3, 0} dengan m_a(0)=1 → stabil tidak asimptotik; S3 punya σ = {-4, 0,05} → tak stabil. Latihan: klasifikasikan sistem 4×4 dengan σ = {-1, -1, i, -i} bila m_g(-1) = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan geometrik simpul, pelana, spiral, dan pusat menjadi fokus Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Memeriksa akar kembar dan multiplisitas geometrik). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa perilaku jauh dari mode eigen dominan) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa perilaku jauh dari mode eigen dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan nilai eigen dengan bagian real terbesar untuk memprediksi arah dan laju perilaku solusi saat t membesar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi mode dominan yang paling lambat meluruh atau paling cepat tumbuh.</li>
    <li>Peran mode cepat yang menghilang jauh lebih awal dibanding mode lambat.</li>
    <li>Menaksir rasio besar mode dominan terhadap mode cepat pada waktu t tertentu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode dominan adalah mode e^(λ_d t) dengan Re(λ_d) = s(A) paling dekat ke atau melebihi nol (Ogata, 2010). Untuk sistem stabil asimptotik, waktu tanggap ditentukan oleh mode dominan ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan nilai eigen menurut bagian real menurun: Re(λ₁) ≥ Re(λ₂) ≥ ... ≥ Re(λ_n). 2) Bandingkan rasio peluruhan e^((Re(λ₂) - Re(λ₁))t). 3) Abaikan mode cepat saat rasio di bawah 0,01.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk σ = {-0,5, -5}, pada t = 1 rasio mode cepat terhadap dominan adalah e^(-4,5) ≈ 0,0111 (hampir 1%). Jadi setelah t = 1, solusi praktis mengikuti c₁·e^(-0,5t)·v₁. Latihan: tentukan waktu t agar mode e^(-4t) kurang dari 0,5% dari mode e^(-0,8t).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis komprehensif konstanta waktu dan waktu turun 2%/5% diperdalam di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan kestabilan spektral sistem linier). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 3: Kestabilan asimptotik dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kestabilan asimptotik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara khusus sistem linier yang seluruh solusinya konvergen menuju titik setimbang nol saat t → ∞. Penekanannya mencakup kriteria kuadratik, kontraksi jarak, dan verifikasi kuantitatif konvergensi untuk kondisi awal berbeda.</p>

  <details>
  <summary><h3>A. Solusi menuju nol dan pengertian atraktor linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat stabilitas asimptotik serta menjelaskan mengapa untuk sistem linier sifat lokal dan global identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua komponen definisi: stabil Lyapunov sekaligus bersifat menarik (lim X(t) = 0 saat t → ∞).</li>
    <li>Sifat penskalaan linier: jika X(t) → 0 untuk bola kecil, maka berlaku untuk seluruh R^n.</li>
    <li>Perbandingan atraktor titik pada sistem linier vs himpunan limit kompleks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik setimbang X* = 0 stabil asimptotik bila ia stabil Lyapunov dan terdapat δ₀ > 0 sehingga ||X(0)|| kurang dari δ₀ berimplikasi lim ||X(t)|| = 0 saat t → ∞ (Perko, 2001). Pada sistem linier, kestabilan asimptotik selalu bersifat global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buktikan semua Re(λ_j) negatif. 2) Pilih 0 < α < -s(A). 3) Gunakan batas ||e^(At)|| ≤ M·e^(-αt) untuk menyimpulkan lim ||X(t)|| = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[-1, 1], [0, -1]], e^(At) = e^(-t)[[1, t], [0, 1]]. Meski ada faktor t, memilih α = 0,5 memberi t·e^(-0,5t) ≤ 2/e ≈ 0,736 untuk t ≥ 0, sehingga ||X(t)|| → 0 secara global. Latihan: buktikan t·e^(-t) ≤ 1/e untuk t ≥ 0 dengan turunan pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan cekungan tarikan (basin of attraction) terbatas milik sistem nonlinear Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 2: Kestabilan dari nilai eigen. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Contoh konvergensi bertahap sistem dua peubah terkopel) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Contoh konvergensi bertahap sistem dua peubah terkopel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan secara eksplisit sistem 2×2 terkopel stabil asimptotik dan melacak nilai normanya pada beberapa titik waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung vektor eigen dan solusi umum X(t) = c₁e^(λ₁t)v₁ + c₂e^(λ₂t)v₂.</li>
    <li>Mengevaluasi X(t) dan ||X(t)|| pada t = 0, 0,5, 1, 2, dan 5.</li>
    <li>Mencatat kemungkinan lonjakan sementara (transient growth) sebelum meluruh ke nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan sementara terjadi pada matriks non-normal meskipun seluruh nilai eigennya negatif (Hirsch, Smale, & Devaney, 2012). Besar norma ||X(t)|| tetap menuju nol untuk t → ∞ tetapi tidak selalu turun secara monoton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung solusi dari X(0). 2) Substitusi nilai t diskrit. 3) Hitung ||X(t)|| = sqrt(x(t)² + y(t)²) dan bandingkan dengan ||X(0)||.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x' = -x + 4y, y' = -2y dengan X(0) = [0, 1]^T memberi y(t) = e^(-2t) dan x(t) = 4e^(-t) - 4e^(-2t). Pada t = 0: ||X|| = 1. Pada t = 0,5: x = 0,9546, y = 0,3679, ||X|| = 1,023 (naik sementara di atas 1). Pada t = 1: x = 0,9302, y = 0,1353, ||X|| = 0,940. Pada t = 5: x ≈ 0,0268, y ≈ 0,00005, ||X|| ≈ 0,0268. Latihan: hitung ||X(t)|| pada t = 2 untuk sistem tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus pseudospektrum atau norma Kreiss secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Solusi menuju nol dan pengertian atraktor linier). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Memeriksa ketaksamaan peluruhan eksponensial) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa ketaksamaan peluruhan eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi batas atas eksponensial menggunakan diagonalisasi atau ketaksamaan matriks untuk menjamin konvergensi seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran bilangan kondisi κ(P) = ||P||·||P⁻¹|| sebagai pengali batas M.</li>
    <li>Pemilihan α tepat pada matriks diagonalisasi vs pengurangan kecil α pada matriks Jordan.</li>
    <li>Evaluasi numerik batas atas terhadap solusi sebenarnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika A = P D P⁻¹ dapat didiagonalisasi dengan D = diag(λ₁, ..., λ_n), maka ||e^(At)|| ≤ ||P||·||P⁻¹||·e^(s(A)t) = κ(P)·e^(s(A)t) (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun matriks vektor eigen P dan inversnya P⁻¹. 2) Hitung batas M = ||P||·||P⁻¹||. 3) Verifikasi ketaksamaan ||X(t)|| ≤ M·e^(s(A)t)||X(0)|| pada t uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[-2, 0], [0, -5]], P = I sehingga M = 1 dan α = 2. Maka ||X(t)|| ≤ e^(-2t)||X(0)|| untuk setiap t ≥ 0. Untuk X(0) = [3, 4]^T (||X(0)|| = 5), pada t = 1 batas atas 5e^(-2) ≈ 0,6767, sedangkan nilai eksak sqrt((3e^(-2))² + (4e^(-5))²) ≈ 0,4069 ≤ 0,6767. Latihan: hitung batas atas M untuk A = [[-1, 1], [0, -3]] menggunakan norma Frobenius.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan fungsi Lyapunov kuadratik P sebagai alternatif tidak dibahas mendalam di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Contoh konvergensi bertahap sistem dua peubah terkopel). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan status atraktif vs sekadar terbatas) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan status atraktif vs sekadar terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan bukti yang cukup untuk stabil asimptotik dari bukti yang hanya menjamin keterbatasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek ulang apakah semua eigen memiliki bagian real tegas negatif.</li>
    <li>Waspadai kalimat keliru 'nilai eigen tidak positif' yang hanya menjamin stabil biasa.</li>
    <li>Mengonfirmasi independensi hasil terhadap perubahan besar vektor X(0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan 'stabil asimptotik' secara logis lebih kuat daripada 'stabil': setiap sistem stabil asimptotik pasti stabil, tetapi kebalikannya tidak berlaku (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi s(A) negatif secara tegas (bukan ≤ 0). 2) Pastikan tidak ada eigen nol atau imajiner murni. 3) Tulis kesimpulan lengkap termasuk jaminan global.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Matriks A = diag(-2, -0,01) memiliki s(A) = -0,01 < 0 sehingga tetap stabil asimptotik walaupun meluruh sangat lambat (konstanta waktu 100 satuan waktu). Sebaliknya diag(-2, 0) hanya stabil karena mode kedua menetap di y₀. Latihan: evaluasi klaim seorang mahasiswa yang menyebut diag(-3, 0) stabil asimptotik.</p>

  <h4>Batas Cakupan</h4>
  <p>Topik kekokohan terhadap gangguan matriks A+ΔA tidak dikaji pada bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Memeriksa ketaksamaan peluruhan eksponensial). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Mencatat hasil uji konvergensi secara terstruktur) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil uji konvergensi secara terstruktur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan tabel nilai eigen, absis spektral, batas peluruhan, dan waktu tempuh menuju toleransi ε.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib: matriks A, σ(A), s(A), jenis stabilitas, estimasi M dan α.</li>
    <li>Mencatat asumsi toleransi relatif ε/||X(0)|| = 0,05 atau 0,01.</li>
    <li>Menyimpan catatan mode tercepat dan terlambat agar mudah dipakai ulang di bab perancangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan audit stabilitas menyimpan pasangan (s(A), α) serta waktu pemantapan t_s untuk toleransi relatif ε (Ogata, 2010). Untuk peluruhan eksponensial sederhana, t_s ≈ ln(M/ε)/α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi data eigen dan s(A). 2) Tentukan target ε (misal 0,02). 3) Hitung t_s = ln(M/ε)/α dan dokumentasikan dalam tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = diag(-2, -5) dengan M = 1, α = 2, target 2% (ε = 0,02) memberi t_s = ln(50)/2 = 3,912 / 2 = 1,956 satuan waktu. Untuk target 5%, t_s = ln(20)/2 = 1,498 satuan waktu. Latihan: lengkapi catatan serupa untuk A = diag(-0,4, -3) dengan target 1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Format tabel uji gabungan lintas sistem dirinci secara khusus pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan status atraktif vs sekadar terbatas). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 4: Kestabilan tidak asimptotik dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kestabilan tidak asimptotik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada sistem stabil marginal (tidak asimptotik), seperti pusat linier dan sistem dengan nilai eigen nol sederhana. Tujuannya agar pembaca mengenali lintasan yang tetap dekat dengan titik setimbang tetapi tidak pernah menuju nol.</p>

  <details>
  <summary><h3>A. Pusat dengan lintasan tertutup dan eigen imajiner murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi eigen ±iω yang menghasilkan kestabilan netral dengan amplitudo osilasi konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat matriks 2×2 menjadi pusat: tr(A) = 0 dan det(A) > 0.</li>
    <li>Periode osilasi T = 2π/ω yang tidak bergantung pada amplitudo awal.</li>
    <li>Mengapa pusat linier bersifat rapuh terhadap gangguan kecil pada diagonal matriks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem linier planar memiliki titik pusat bila σ(A) = {+iω, -iω} dengan ω > 0 (Hirsch, Smale, & Devaney, 2012). Lintasan tertutup memenuhi bentuk kuadratik energi tetap dan mengelilingi titik asal dengan periode T = 2π/ω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek tr(A) = 0. 2) Cek det(A) positif. 3) Hitung ω = sqrt(det(A)) dan periode T = 2π/ω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A = [[1, 2], [-1, -1]]. Diperoleh tr(A) = 1 - 1 = 0 dan det(A) = -1 - (-2) = 1 > 0. Nilai eigen λ = ±i, sehingga ω = 1 dan periode T = 2π ≈ 6,283 satuan waktu. Latihan: buktikan A = [[2, -5], [1, -2]] adalah pusat dan tentukan periodenya.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi arah putar jarum jam vs berlawanan dan sumbu elips dipaparkan lebih jauh di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 3: Kestabilan asimptotik. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Contoh sistem osilator LC dan pegas tanpa redaman) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Contoh sistem osilator LC dan pegas tanpa redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan konsep kestabilan marginal pada rangkaian listrik LC ideal dan sistem massa-pegas bebas gesekan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan rangkaian LC: L q'' + q/C = 0 sebagai sistem dua peubah muatan dan arus.</li>
    <li>Kekekalan energi total 0,5 L i² + q²/(2C) sebagai bukti keterbatasan.</li>
    <li>Ketidakmampuan sistem kembali ke nol tanpa elemen peredam R.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian LC ideal memenuhi sistem linier q' = i, i' = -(1/(LC))q dengan frekuensi alami ω₀ = 1/sqrt(LC) (Boyce, DiPrima, & Meade, 2017). Notasi L adalah induktansi (H), C kapasitansi (F), q muatan (C), dan i arus (A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ω₀ = 1/sqrt(LC). 2) Tulis matriks A = [[0, 1], [-ω₀², 0]]. 3) Hitung amplitudo maksimum dari q(0) dan i(0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan L = 0,25 H dan C = 0,04 F. Maka LC = 0,01 sehingga ω₀ = 1/sqrt(0,01) = 10 rad/s dan T = 2π/10 ≈ 0,628 s. Jika q(0) = 0,5 C dan i(0) = 0 A, maka q(t) = 0,5 cos(10t) dan i(t) = -5 sin(10t), selamanya berosilasi tanpa menuju nol. Latihan: hitung ω₀ dan energi total jika L = 0,5 H, C = 0,02 F, q(0) = 0, i(0) = 2 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian RLC dengan hambatan R > 0 masuk kategori redaman asimptotik pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Pusat dengan lintasan tertutup dan eigen imajiner murni). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Memeriksa kasus eigen nol sederhana dan garis setimbang) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa kasus eigen nol sederhana dan garis setimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis sistem yang memiliki λ = 0 dengan multiplisitas satu serta seluruh eigen lain berbagian real negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur ruang nol ker(A) sebagai himpunan seluruh titik setimbang sistem.</li>
    <li>Proyeksi kondisi awal ke ruang nol yang tidak pernah meluruh.</li>
    <li>Membedakan sistem stabil tidak asimptotik dari sistem tak stabil saat det(A) = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika det(A) = 0 maka 0 ∈ σ(A) dan himpunan titik setimbang membentuk subruang ker(A) berdimensi minimal satu (Perko, 2001). Bila m_a(0) = 1 dan eigen lainnya memiliki Re(λ) negatif, sistem stabil tetapi tidak asimptotik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan Ax = 0 untuk mencari basis ker(A). 2) Periksa tanda eigen bukan nol. 3) Simpulkan kondisi konvergensi menuju titik pada garis setimbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A = [[-1, 1], [1, -1]]. Diperoleh tr(A) = -2 dan det(A) = 0, sehingga λ₁ = 0 dan λ₂ = -2. Ruang nol ker(A) = span([1, 1]^T). Solusi untuk X(0) = [2, 0]^T menuju [1, 1]^T saat t → ∞ (tetap terbatas, tak menuju [0, 0]^T). Latihan: cari σ(A) dan limit t → ∞ untuk A = [[-2, 4], [1, -2]] dengan X(0) = [3, 0]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem nonlinear dengan garis keseimbangan yang peka terhadap suku orde tinggi diulas di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Contoh sistem osilator LC dan pegas tanpa redaman). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan perbedaan stabil marginal dan asimptotik) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan perbedaan stabil marginal dan asimptotik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat keputusan tepat terkait keterbatasan dan ketiadaan konvergensi ke nol pada sistem netral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek dua syarat: keterbatasan untuk t ≥ 0 dan nilai limit lim X(t) saat t → ∞.</li>
    <li>Implikasi rekayasa: gangguan kecil tidak meledak tetapi juga tidak pernah hilang.</li>
    <li>Penyebab perubahan dari stabil marginal menjadi tak stabil jika terjadi sedikit geseran parameter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas marginal terjadi saat s(A) = 0 dan seluruh eigen dengan Re(λ) = 0 bersifat semisimpel (m_g = m_a) (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan s(A) = 0. 2) Periksa m_g = m_a pada semua λ di sumbu imajiner. 3) Berikan catatan kerentanan terhadap gangguan ε pada tr(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tambahkan gangguan kecil ε = 0,01 pada diagonal pusat A = [[0, 1], [-4, 0]] menjadi [[ε, 1], [-4, ε]]. Eigen bergeser dari ±2i menjadi 0,01 ± 2i, sehingga sistem langsung berubah dari stabil marginal menjadi tak stabil. Latihan: jelaskan efek bila ε = -0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis sensitivitas nilai eigen terstruktur pada teori kendali robust.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Memeriksa kasus eigen nol sederhana dan garis setimbang). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan memeriksa tanda bagian real pada sumbu imajiner) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa tanda bagian real pada sumbu imajiner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian membedakan Re(λ) = 0 dari Re(λ) kecil negatif atau kecil positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis ulang bilangan kompleks murni dalam bentuk 0 ± iω.</li>
    <li>Mendeteksi salah tafsir saat mahasiswa membaca ±2i seolah bernilai negatif.</li>
    <li>Menghitung selisih jarak spektrum terhadap sumbu imajiner.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang kompleks C, sumbu imajiner Re(λ) = 0 merupakan garis batas kritis antara daerah stabil (kiri) dan tak stabil (kanan) (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan λ = α + iβ. 2) Ekstrak α = Re(λ). 3) Tentukan letak relatif terhadap garis Re(λ) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji empat pasangan akar: (i) ±3i → α = 0 (garis kritis); (ii) -0,001 ± 3i → α = -0,001 (kiri, stabil asimptotik); (iii) 0,001 ± 3i → α = +0,001 (kanan, tak stabil); (iv) 0, -4 → max α = 0 (garis kritis). Latihan: tentukan posisi akar dari λ³ + 4λ = 0 pada bidang kompleks.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode Routh-Hurwitz untuk mendeteksi akar pada sumbu imajiner dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan perbedaan stabil marginal dan asimptotik). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa perilaku jauh lintasan tertutup dan konstan) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa perilaku jauh lintasan tertutup dan konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur amplitudo puncak dan rata-rata waktu dari solusi stabil marginal pada horizon waktu besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan nilai maksimum dan minimum osilasi tidak bergeser dari waktu ke waktu.</li>
    <li>Menghitung nilai lim X(t) untuk sistem eigen nol sederhana.</li>
    <li>Mengidentifikasi tidak adanya peluruhan energi jangka panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk solusi periodik murni X(t) dengan periode T, rata-rata satu periode adalah (1/T)∫₀^T X(t) dt = 0, namun nilai rata-rata kuadrat ||X(t)||² bernilai positif konstan (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan amplitudo puncak dari komponen cos dan sin. 2) Evaluasi batas atas dan bawah pada selang [0, T]. 3) Catat bahwa limit tidak ada untuk pusat tetapi ada (tak nol) untuk eigen nol sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x(t) = 3 cos(2t) - 4 sin(2t), amplitudo konstan R = sqrt(3² + (-4)²) = 5 untuk seluruh t ≥ 0. Pada t = 1000π, x(t) = 3 dan lim x(t) tidak ada. Latihan: tentukan amplitudo puncak dan nilai rata-rata kuadrat dari x(t) = 2 cos(5t) + 2 sin(5t).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan deret Fourier untuk sinyal periodik berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan memeriksa tanda bagian real pada sumbu imajiner). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 5: Ketidakstabilan dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Ketidakstabilan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme ketidakstabilan sistem linier baik akibat nilai eigen berbagian real positif maupun akibat blok Jordan tak semisimpel di sumbu imajiner. Pembaca diajak melacak pertumbuhan eksponensial dan sekuler dari kondisi awal sekecil apa pun.</p>

  <details>
  <summary><h3>A. Ada bagian real positif sebagai pemicu divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa satu saja nilai eigen dengan Re(λ) > 0 cukup membuat sistem linier tak stabil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksistensi minimal satu arah vektor eigen yang mengembang eksponensial.</li>
    <li>Fenomena pelana: ada arah menyusut stabil sekaligus arah mengembang tak stabil.</li>
    <li>Peran gangguan pembulatan atau derau awal pada arah tak stabil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat λ_u ∈ σ(A) dengan Re(λ_u) positif, maka sistem X' = AX tak stabil (Perko, 2001). Kondisi awal X(0) yang memiliki komponen tak nol pada ruang eigen λ_u akan tumbuh tanpa batas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Temukan minimal satu akar dengan Re(λ) positif. 2) Tentukan vektor eigen terkait v_u. 3) Pilih X(0) = δ·v_u dan tunjukkan ||X(t)|| = δ·e^(Re(λ_u)t)·||v_u|| → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[1, 0], [0, -5]], λ₁ = 1 dan λ₂ = -5. Walau ada arah sangat stabil e^(-5t), komponen sekecil x(0) = 10^(-6) tumbuh menjadi 10^(-6)·e^(20) ≈ 485,2 pada t = 20. Latihan: hitung nilai t agar x(0) = 0,001 tumbuh melampaui 1000 pada mode e^(0,5t).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis manifold stabil dan tak stabil global pada sistem nonlinear berada di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 4: Kestabilan tidak asimptotik. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Contoh ketidakstabilan eksponensial dan spiral mengembang) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Contoh ketidakstabilan eksponensial dan spiral mengembang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pertumbuhan monotonik dari akar real positif dengan osilasi mengembang dari akar kompleks berbagian real positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyelesaikan contoh pelana, simpul tak stabil, dan spiral tak stabil secara numerik.</li>
    <li>Menghitung waktu penggandaan amplitudo t_d = ln(2)/α.</li>
    <li>Memantau energi sistem yang naik pesat pada selang waktu singkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu penggandaan (doubling time) untuk mode e^(αt) dengan α positif adalah t_d = ln(2)/α ≈ 0,693/α (Boyce, DiPrima, & Meade, 2017). Untuk akar kompleks α ± iβ, selubung amplitudo berlipat ganda setiap t_d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung eigen λ = α ± iβ. 2) Tentukan t_d = ln(2)/α. 3) Evaluasi ||X(t)|| pada t = 0, t_d, 2t_d, dan 3t_d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[0,2, 3], [-3, 0,2]], λ = 0,2 ± 3i sehingga α = 0,2 dan t_d = ln(2)/0,2 ≈ 3,466 satuan waktu. Dengan X(0) = [1, 0]^T, ||X(0)|| = 1; pada t = 3,466, ||X|| = 2; pada t = 10,4, ||X|| = 8; pada t = 17,33, ||X|| = 32. Latihan: hitung waktu penggandaan untuk A = [[0,5, 2], [-2, 0,5]] dan taksir amplitudo pada t = 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan geometrik detail spiral mengembang dan simpul tak stabil ada di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Ada bagian real positif sebagai pemicu divergensi). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Memeriksa ketidakstabilan akibat suku sekuler t^k) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa ketidakstabilan akibat suku sekuler t^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kasus batas saat semua Re(λ) ≤ 0 tetapi tetap tak stabil akibat akar kembar tak semisimpel di sumbu imajiner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemunculan solusi t·cos(ωt) atau t·sin(ωt) pada resonansi internal.</li>
    <li>Analisis matriks blok 4×4 untuk dua osilator tergandeng resonan.</li>
    <li>Membedakan pertumbuhan linear t dari pertumbuhan eksponensial e^(αt).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku sekuler adalah faktor polinomial t^k (k ≥ 1) yang mengalikan mode eksponensial atau trigonometri (Hirsch, Smale, & Devaney, 2012). Bila dikalikan dengan e^(0·t), ia tetap divergen saat t → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari semua λ dengan Re(λ) = 0. 2) Jika m_a(λ) ≥ 2, hitung m_g(λ). 3) Jika m_g(λ) kurang dari m_a(λ), pastikan ada suku sekuler dan nyatakan tak stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks A = [[0, 1, 0, 0], [-1, 0, 1, 0], [0, 0, 0, 1], [0, 0, -1, 0]], akar karakteristiknya ±i masing-masing bermultiplisitas aljabar 2, tetapi rank(A - iI) = 3 sehingga m_g(i) = 1 < 2. Akibatnya solusi memuat suku t·cos(t) dan t·sin(t) sehingga sistem tak stabil. Latihan: periksa sistem x'' = 0 sebagai sistem orde satu dan tunjukkan suku sekulernya.</p>

  <h4>Batas Cakupan</h4>
  <p>Resonansi eksternal dari gaya pemaksa luar dibahas pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Contoh ketidakstabilan eksponensial dan spiral mengembang). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan ketidakstabilan tanpa kehilangan kasus batas) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan ketidakstabilan tanpa kehilangan kasus batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun checklist keputusan yang tidak hanya memeriksa Re(λ) > 0 tetapi juga akar kembar pada sumbu imajiner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua pintu menuju tak stabil: eksistensi Re(λ) > 0 atau kekurangan vektor eigen pada Re(λ) = 0.</li>
    <li>Membuktikan ketidakstabilan cukup dengan satu contoh kondisi awal divergen.</li>
    <li>Menjelaskan implikasi keselamatan pada sistem fisik nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan ketidakstabilan sah apabila terdapat minimal satu X(0) ∈ R^n dengan lim sup ||X(t)|| = ∞ saat t → ∞ (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek keberadaan Re(λ) positif. 2) Jika tidak ada, cek kelengkapan vektor eigen untuk semua λ dengan Re(λ) = 0. 3) Tulis satu solusi saksi yang divergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x' = 0, y' = x, matriks A = [[0, 0], [1, 0]] memiliki λ = 0 kembar dengan m_g = 1. Solusi saksi X(0) = [1, 0]^T memberi X(t) = [1, t]^T yang memenuhi ||X(t)|| → ∞, membuktikan sistem tak stabil. Latihan: tentukan solusi saksi untuk A = [[-1, 0, 0], [0, 0, 1], [0, 0, 0]].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup saturasi nonlinear yang dapat membatasi ledakan amplitudo di dunia nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Memeriksa ketidakstabilan akibat suku sekuler t^k). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa perilaku jauh saat dominasi mode tak stabil) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa perilaku jauh saat dominasi mode tak stabil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan laju pertumbuhan jangka panjang dan mengidentifikasi kapan model linier berhenti berlaku secara fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio mode tak stabil terhadap mode meluruh pada horizon waktu menengah.</li>
    <li>Konsep waktu ledak efektif saat keluaran melewati batas operasi.</li>
    <li>Mengapa arah gerak jangka panjang sejajar dengan vektor eigen dominan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks dengan satu nilai eigen real terbesar λ_max positif, arah vektor keadaan X(t)/||X(t)|| konvergen menuju arah vektor eigen ±v_max saat t → ∞ (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari λ_max = max Re(λ). 2) Hitung waktu melampaui ambang B: t_B ≈ ln(B/|c₁|)/λ_max. 3) Amati keselarasan arah X(t) dengan v_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x(t) = 0,01·e^(0,5t) + 10·e^(-2t), pada t = 0 mode stabil mendominasi (10 vs 0,01). Pada t = 3, mode tak stabil menjadi 0,045 dan stabil 0,025 (berbalik arah). Pada t = 14, mode tak stabil mencapai 10,97 sedangkan mode stabil tinggal 6,9×10^(-12). Latihan: hitung titik potong waktu saat 0,05·e^(0,4t) = 5·e^(-0,6t).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan batas saturasi atau batas fisik aktuator tidak termasuk cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan ketidakstabilan tanpa kehilangan kasus batas). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 6: Ukuran jejak dan determinan dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ukuran jejak dan determinan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan uji cepat kestabilan sistem 2×2 hanya bermodalkan jejak tr(A) dan determinan det(A) tanpa harus menghitung akar kuadrat. Seluruh contoh berfokus pada peta tanda (τ, Δ) sebagai jembatan menuju kriteria Routh-Hurwitz pada Bab 7.</p>

  <details>
  <summary><h3>A. Menurunkan syarat τ < 0 dan Δ > 0 untuk matriks 2×2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sistem linier planar stabil asimptotik jika dan hanya jika tr(A) < 0 dan det(A) > 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Vieta: λ₁ + λ₂ = τ = tr(A) dan λ₁·λ₂ = Δ = det(A).</li>
    <li>Pembuktian dua arah untuk kasus akar real dan akar kompleks konjugat.</li>
    <li>Ringkasan wilayah stabil asimptotik pada kuadran II bidang (τ, Δ).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan notasi τ = tr(A) = a + d dan Δ = det(A) = ad - bc, polinomial karakteristik matriks 2×2 berbentuk λ² - τλ + Δ = 0 (Boyce, DiPrima, & Meade, 2017). Syarat perlu dan cukup kestabilan asimptotik adalah τ negatif dan Δ positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung τ = a + d. 2) Hitung Δ = ad - bc. 3) Verifikasi kedua ketaksamaan τ negatif dan Δ positif secara bersamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji A = [[-3, 2], [-4, -1]]: τ = -4 < 0 dan Δ = 3 - (-8) = 11 > 0 → stabil asimptotik. Uji B = [[-3, 5], [2, -1]]: τ = -4 < 0 tetapi Δ = 3 - 10 = -7 < 0 → tak stabil (ada satu akar real positif). Latihan: uji kestabilan C = [[-1, 3], [-2, -4]] menggunakan (τ, Δ).</p>

  <h4>Batas Cakupan</h4>
  <p>Diskriminan τ² - 4Δ sebagai pemisah simpul vs spiral hanya disinggung seperlunya; kajian fase lengkap ada di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 5: Ketidakstabilan. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa kasus batas pada sumbu τ = 0 dan Δ = 0) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kasus batas pada sumbu τ = 0 dan Δ = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkategorikan seluruh kasus tepi di luar kuadran II pada bidang (τ, Δ) secara lengkap dan bebas celah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis Δ = 0 dengan τ < 0 menghasilkan satu eigen nol dan satu eigen negatif.</li>
    <li>Garis Δ = 0 dengan τ > 0 menghasilkan satu eigen nol dan satu eigen positif.</li>
    <li>Titik asal τ = 0, Δ = 0 memerlukan pemeriksaan matriks nol vs nilpoten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah kritis bidang (τ, Δ) terdiri atas setengah sumbu Δ positif dengan τ = 0 (pusat), setengah sumbu Δ = 0 dengan τ negatif (garis setimbang stabil), dan titik asal (0, 0) (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika Δ negatif, langsung tak stabil (pelana). 2) Jika Δ = 0, periksa tanda τ dan apakah A = 0. 3) Jika Δ positif dan τ = 0, pusat stabil marginal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan D₁ = [[0, 4], [-1, 0]] (τ=0, Δ=4 → pusat, stabil marginal), D₂ = [[-2, 1], [4, -2]] (τ=-4, Δ=0 → stabil tidak asimptotik), dan D₃ = [[0, 2], [0, 0]] (τ=0, Δ=0, A≠0 → tak stabil). Latihan: tentukan nilai k agar A = [[k, 2], [-3, -4]] tepat berada pada garis τ = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis bifurkasi Hopf untuk sistem nonlinear yang melewati τ = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Menurunkan syarat τ < 0 dan Δ > 0 untuk matriks 2×2). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan status kestabilan langsung dari peta (τ, Δ)) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan status kestabilan langsung dari peta (τ, Δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas parameter simbolik agar sistem 2×2 tetap berada di wilayah stabil asimptotik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun sistem pertidaksamaan τ(k) < 0 dan Δ(k) > 0 untuk parameter k.</li>
    <li>Mencari irisan interval parameter yang sah.</li>
    <li>Menentukan jenis peralihan stabilitas di titik ujung interval.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan himpunan nilai k dengan τ(k) negatif sekaligus Δ(k) positif mendefinisikan daerah stabilitas asimptotik dalam ruang parameter (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekspresikan τ(k) dan Δ(k) dalam k. 2) Selesaikan τ(k) negatif. 3) Selesaikan Δ(k) positif. 4) Ambil irisan kedua selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A(k) = [[k-2, 1], [-5, -1]], diperoleh τ(k) = k - 3 < 0 ⇒ k < 3, dan Δ(k) = -(k-2) + 5 = 7 - k > 0 ⇒ k < 7. Irisannya adalah k < 3. Pada k = 3, τ = 0 dan Δ = 4 > 0 sehingga terjadi pusat. Latihan: cari selang stabil asimptotik k untuk A(k) = [[k, 2], [3, -5]].</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan parameter sistem orde tiga atau lebih diselesaikan melalui kriteria Routh-Hurwitz di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa kasus batas pada sumbu τ = 0 dan Δ = 0). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil peta tanda pada sistem berparameter) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil peta tanda pada sistem berparameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan rumus τ(k), Δ(k), titik transisi, dan jenis kestabilan di setiap subselang parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuat tabel selang terurut berdasarkan akar-akar τ(k) = 0 dan Δ(k) = 0.</li>
    <li>Mencantumkan titik uji numerik pada tiap selang untuk verifikasi silang.</li>
    <li>Menandai titik batas kritis dengan jelas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel tanda parameter merupakan cara standar mendokumentasikan sensitivitas kestabilan terhadap perubahan koefisien fisik (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan nilai kritis k dari terkecil ke terbesar. 2) Isi tanda τ dan Δ pada tiap selang terbuka. 3) Verifikasi dengan satu titik uji per selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk contoh A(k) = [[k-2, 1], [-5, -1]], selang terbagi atas k < 3 (τ<0, Δ>0: stabil asimptotik), k = 3 (τ=0, Δ=4: marginal pusat), 3 < k < 7 (τ>0, Δ>0: tak stabil), k = 7 (τ=4, Δ=0: tak stabil), dan k > 7 (τ>0, Δ<0: pelana tak stabil). Latihan: susun tabel tanda lengkap untuk B(k) = [[-k, 1], [-2, k-4]].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memvisualisasikan diagram bifurkasi cabang tiga dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan status kestabilan langsung dari peta (τ, Δ)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan memeriksa tanda bagian real dari pasangan (τ, Δ)) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa tanda bagian real dari pasangan (τ, Δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah tanda Re(λ) negatif, nol, atau positif hanya dari informasi (τ, Δ) tanpa mengekstrak akar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan kasus τ < 0, Δ > 0 untuk memastikan kedua Re(λ) < 0.</li>
    <li>Mengetahui bahwa pada τ > 0, Δ > 0 kedua akar memiliki Re(λ) > 0.</li>
    <li>Mengetahui bahwa pada Δ < 0 terdapat tepat satu akar positif dan satu negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda jumlah dan hasil kali akar sepenuhnya mengatur jumlah akar di belahan kanan bidang kompleks untuk polinomial derajat dua (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca nilai τ dan Δ. 2) Tentukan apakah kedua akar di kiri, terbagi kiri-kanan, atau keduanya di kanan. 3) Pastikan apakah ada akar pada sumbu imajiner.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi: (i) τ = -5, Δ = 10 → 2 akar di kiri; (ii) τ = -5, Δ = -2 → 1 kiri, 1 kanan; (iii) τ = 4, Δ = 10 → 2 kanan; (iv) τ = 0, Δ = 9 → 2 di sumbu imajiner. Latihan: tentukan letak akar untuk pasangan (τ, Δ) = (-2, 1), (0, -4), dan (3, 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke polinomial orde tinggi dibahas pada bab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil peta tanda pada sistem berparameter). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 7: Kriteria Routh-Hurwitz sederhana dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kriteria Routh-Hurwitz sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas uji tanda dari sistem orde dua ke polinomial karakteristik orde tiga dan empat dengan menggunakan tabel Routh-Hurwitz. Fokusnya adalah menghitung baris tabel secara cermat, mendeteksi akar di belahan kanan, serta mencari batas penguatan parameter tanpa menghitung akar secara eksplisit.</p>

  <details>
  <summary><h3>A. Menyusun syarat orde tiga a₁a₂ > a₀a₃</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan syarat perlu dan cukup Routh-Hurwitz untuk polinomial kubik monik λ³ + b₂λ² + b₁λ + b₀ = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu: seluruh koefisien polinomial harus positif.</li>
    <li>Tabel Routh 4 baris untuk polinomial kubik dan asal usul syarat b₂b₁ > b₀.</li>
    <li>Interpretasi batas b₂b₁ = b₀ sebagai kemunculan sepasang akar imajiner murni.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polinomial karakteristik orde tiga p(λ) = a₃λ³ + a₂λ² + a₁λ + a₀ dengan a₃ positif, seluruh akar memiliki Re(λ) negatif jika dan hanya jika a₂, a₁, a₀ positif dan a₂a₁ melebihi a₃a₀ (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan a₃ positif. 2) Periksa tanda a₂, a₁, a₀ seluruhnya positif. 3) Hitung selisih Routh a₂a₁ - a₃a₀ dan cek apakah positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji p(λ) = λ³ + 4λ² + 5λ + 12: koefisien (1, 4, 5, 12) semua positif, dan b₂b₁ - b₀ = 4×5 - 12 = 8 > 0 → semua akar di belahan kiri (stabil asimptotik). Uji q(λ) = λ³ + 2λ² + 3λ + 10: b₂b₁ - b₀ = 2×3 - 10 = -4 < 0 → tak stabil (ada 2 akar di kanan). Latihan: uji p(λ) = λ³ + 5λ² + 8λ + 45 dan hitung selisih Routh-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian umum teorema Hurwitz menggunakan indeks Cauchy pada bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 6: Ukuran jejak dan determinan. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa tabel Routh pada polinomial orde empat) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa tabel Routh pada polinomial orde empat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun tabel Routh lima baris untuk sistem 4×4 dan menghitung jumlah perubahan tanda di kolom pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus determinan 2×2 terbalik untuk menghitung baris s² dan s¹.</li>
    <li>Aturan hitung jumlah akar berbagian real positif sama dengan jumlah perubahan tanda kolom pertama.</li>
    <li>Verifikasi kasus uji koefisien positif namun kolom pertama mengandung angka negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut kriteria Routh, jumlah akar polinomial karakteristik di belahan kanan terbuka bidang kompleks sama dengan banyaknya perubahan tanda pada kolom pertama tabel Routh (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun dua baris awal dari koefisien indeks genap dan ganjil. 2) Hitung baris berikutnya dengan b₁ = (a_{n-1}a_{n-2} - a_n a_{n-3})/a_{n-1}. 3) Hitung perubahan tanda di kolom pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ⁴ + 2λ³ + 3λ² + 4λ + 5: baris λ⁴ = [1, 3, 5]; baris λ³ = [2, 4, 0]; baris λ² = [(2·3-1·4)/2, (2·5-0)/2] = [1, 5]; baris λ¹ = [(1·4-2·5)/1] = -6; baris λ⁰ = [5]. Kolom pertama: [1, 2, 1, -6, 5] memiliki 2 perubahan tanda (1→-6 dan -6→5), sehingga terdapat tepat 2 akar di kanan (tak stabil). Latihan: susun tabel Routh untuk λ⁴ + 5λ³ + 10λ² + 10λ + 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus khusus baris nol seluruhnya hanya diulas singkat pada subbab C; tidak mencakup analisis tempat kedudukan akar.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Menyusun syarat orde tiga a₁a₂ > a₀a₃). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan batas kestabilan dan kasus baris nol) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan batas kestabilan dan kasus baris nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai kritis penguatan K pada sistem umpan balik serta frekuensi osilasi marginal saat baris pertama mencapai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi penguatan K ke syarat Routh untuk memperoleh selang K stabil.</li>
    <li>Menyusun polinomial bantu dari baris di atas baris nol untuk mencari ω kritis.</li>
    <li>Menghindari kesalahan mengganti angka nol di kolom pertama tanpa metode ε atau polinomial bantu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat satu baris tabel Routh seluruhnya nol, terdapat akar simetris terhadap titik asal seperti ±iω yang dicari lewat polinomial bantu A(λ) dari baris tepat di atasnya (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan pertidaksamaan kolom pertama positif untuk K. 2) Pada nilai kritis K_cr, bentuk polinomial bantu A(λ) dari baris genap di atasnya. 3) Selesaikan A(λ) = 0 untuk mendapatkan frekuensi osilasi marginal ω_cr.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ³ + 6λ² + 11λ + K = 0: syarat K > 0 dan 6×11 - K > 0 memberi 0 < K < 66. Pada K_cr = 66, baris λ¹ bernilai nol; polinomial bantu dari baris λ² adalah 6λ² + 66 = 0 ⇒ λ² = -11 ⇒ λ = ±i√11 ≈ ±3,317i. Latihan: tentukan batas K dan frekuensi marginal untuk λ³ + 5λ² + 9λ + (K+4) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode lokasi akar grafis (root locus) bukan topik utama buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa tabel Routh pada polinomial orde empat). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil uji Routh dan jumlah akar kanan) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil uji Routh dan jumlah akar kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan tabel Routh lengkap dengan jumlah perubahan tanda dan rentang parameter yang aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan setiap baris dengan label pangkat λ yang sejajar.</li>
    <li>Menyoroti kolom pertama beserta tanda (+) dan (−).</li>
    <li>Menyertakan pengecekan silang bahwa hasil kali semua koefisien positif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit tabel Routh harus membedakan syarat perlu (koefisien positif) dari syarat cukup (tidak ada perubahan tanda pada kolom pertama) (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek syarat koefisien positif. 2) Tulis tabel Routh lengkap hingga baris λ⁰. 3) Catat jumlah perubahan tanda dan putusan kestabilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ³ + 3λ² + 2λ + 6: baris λ³=[1, 2], λ²=[3, 6], λ¹=[0] (baris nol). Polinomial bantu 3λ² + 6 = 0 memberi λ = ±i√2. Sisa akar λ = -3. Kesimpulan: tidak ada akar di kanan, tetapi ada 2 akar di sumbu imajiner (stabil marginal). Latihan: buat catatan lengkap untuk λ³ + 4λ² + 4λ + 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian kestabilan polinomial diskrit dengan kriteria Jury berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan batas kestabilan dan kasus baris nol). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan memeriksa tanda bagian real dengan tabel Routh) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa tanda bagian real dengan tabel Routh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi cepat keberadaan akar kanan pada beberapa polinomial berkoefisien positif yang tampak menipu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali bahwa koefisien positif tidak menjamin stabilitas pada orde ≥ 3.</li>
    <li>Membandingkan polinomial serupa yang hanya berbeda satu koefisien konstanta.</li>
    <li>Mengecek jumlah perubahan tanda pada skema pergeseran sumbu λ = s - σ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran peubah λ = s - σ (σ positif) memungkinkan tabel Routh memeriksa apakah seluruh akar berada di sebelah kiri garis Re(λ) = -σ (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lakukan uji Routh standar untuk batas Re(λ) negatif. 2) Untuk menguji margin kestabilan σ, substitusi λ = s - σ dan ulangi tabel Routh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji margin σ = 1 untuk p(λ) = λ³ + 6λ² + 12λ + 10. Substitusi λ = s - 1 memberi (s-1)³ + 6(s-1)² + 12(s-1) + 10 = s³ + 3s² + 3s + 3. Karena 3×3 - 3 = 6 > 0 dan semua positif, seluruh akar memiliki Re(λ) < -1. Latihan: uji apakah semua akar λ³ + 7λ² + 16λ + 12 memiliki Re(λ) < -1.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan margin fasa dan margin penguatan Bode tidak dibahas di bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil uji Routh dan jumlah akar kanan). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa perilaku jauh akibat akar kanan terdeteksi) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa perilaku jauh akibat akar kanan terdeteksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan temuan perubahan tanda tabel Routh dengan bentuk umum respons waktu yang muncul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1 perubahan tanda menandakan jumlah ganjil akar kanan (paling sering 1 akar real positif).</li>
    <li>2 perubahan tanda umumnya menghasilkan sepasang spiral mengembang.</li>
    <li>Implikasi margin σ = 1 terhadap batas atas peluruhan e^(-t).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya akar di belahan kanan memberi informasi kualitatif langsung tentang pertumbuhan asimptotik meskipun nilai eksak akarnya tidak dihitung (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca jumlah perubahan tanda n_R. 2) Baca ada tidaknya baris nol. 3) Kaitkan dengan kemungkinan pertumbuhan monotonik, spiral mengembang, atau osilasi bertahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ³ + λ² + 2λ + 8: baris λ³=[1, 2], λ²=[1, 8], λ¹=[-6], λ⁰=[8]. Ada 2 perubahan tanda sehingga ada 2 akar kanan (karena ada akar real negatif tunggal untuk λ = -2, sisa faktor λ² - λ + 4 memberi akar 0,5 ± 1,936i). Perilaku jauhnya adalah osilasi mengembang e^(0,5t). Latihan: faktorkan λ³ + 3λ² + 2λ + 6 dan cocokkan perilaku jauhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mensimulasikan grafik numerik Runge-Kutta di bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan memeriksa tanda bagian real dengan tabel Routh). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 8: Laju peluruhan solusi dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Laju peluruhan solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi seberapa cepat sistem linier yang stabil asimptotik menuju titik setimbangnya melalui konsep absis spektral, konstanta waktu τ_w, waktu paruh, dan waktu pemantapan (settling time) 2% dan 5%.</p>

  <details>
  <summary><h3>A. Menghitung konstanta waktu dan waktu paruh peluruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi bagian real negatif nilai eigen menjadi ukuran waktu fisik yang mudah ditafsirkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konstanta waktu τ_w = 1/|Re(λ)| untuk mode eksponensial.</li>
    <li>Hubungan waktu paruh t_{1/2} = τ_w·ln(2) ≈ 0,693·τ_w.</li>
    <li>Arti fisis persentase peluruhan pada t = τ_w, 2τ_w, 3τ_w, 4τ_w, dan 5τ_w.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mode dominan dengan α = Re(λ) negatif, konstanta waktu didefinisikan sebagai τ_w = 1/|α| sehingga amplitudo selubung menjadi e^(-t/τ_w) (Ogata, 2010). Pada t = τ_w, tersisa e^(-1) ≈ 36,8% dari amplitudo awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari α = max Re(λ) negatif. 2) Hitung τ_w = 1/|α|. 3) Hitung t_{1/2} = 0,6931·τ_w dan tabel sisa amplitudo.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk σ = {-0,5, -4}, mode dominan α = -0,5 memberi τ_w = 2 s dan t_{1/2} = 1,386 s. Sisa amplitudo relatif: t=2 s → 36,79%; t=4 s → 13,53%; t=6 s → 4,98%; t=8 s → 1,83%; t=10 s → 0,67%. Latihan: hitung τ_w dan t_{1/2} untuk mode dominan sistem dengan λ = -0,25 ± 3i.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis waktu naik (rise time) dan lonjakan maksimum (overshoot) hanya disinggung sebatas keterkaitannya dengan rasio redaman.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 7: Kriteria Routh-Hurwitz sederhana. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa waktu pemantapan 2% dan 5%) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa waktu pemantapan 2% dan 5%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan waktu t_s saat selubung amplitudo turun permanen di bawah ambang 2% atau 5% dari nilai awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus praktis t_s(5%) ≈ 3/|α| dan t_s(2%) ≈ 4/|α|.</li>
    <li>Perhitungan eksak t_s(ε) = -ln(ε)/|α| dan selisihnya terhadap rumus pendekatan.</li>
    <li>Pengaruh faktor konstanta pengali c₁ pada waktu pemantapan nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pemantapan terhadap kriteria ε adalah t_s(ε) = ln(1/ε)/|α| (Ogata, 2010). Secara numerik, ln(20) ≈ 2,996 (dibulatkan 3τ_w) untuk kriteria 5% dan ln(50) ≈ 3,912 (dibulatkan 4τ_w) untuk kriteria 2%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan kriteria ε (0,05 atau 0,02). 2) Hitung nilai eksak -ln(ε)/|α|. 3) Bandingkan dengan pendekatan 3τ_w atau 4τ_w.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mode e^(-0,8t): τ_w = 1,25 s. Pendekatan t_s(5%) = 3×1,25 = 3,75 s (eksak: 2,996/0,8 = 3,745 s); t_s(2%) = 4×1,25 = 5,00 s (eksak: 3,912/0,8 = 4,890 s). Bila ada faktor awal M = 2, maka t_s(2%) = ln(2/0,02)/0,8 = ln(100)/0,8 = 5,756 s. Latihan: hitung t_s(5%) dan t_s(2%) eksak untuk mode 1,5·e^(-0,4t).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek nol (zeros) fungsi alih terhadap waktu pemantapan tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Menghitung konstanta waktu dan waktu paruh peluruhan). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan pengaruh redaman pada osilator teredam) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan pengaruh redaman pada osilator teredam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis hubungan antara koefisien redaman c, frekuensi alami ω₀, dan laju peluruhan pada sistem orde dua x'' + 2ζω₀x' + ω₀²x = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga rezim redaman: kurang teredam (0 < ζ < 1), teredam kritis (ζ = 1), dan lebih teredam (ζ > 1).</li>
    <li>Mengapa laju peluruhan maksimum untuk ω₀ tetap dicapai pada redaman kritis ζ = 1.</li>
    <li>Perhitungan rasio redaman ζ = -α / |λ| dari lokasi kutub kompleks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bentuk standar x'' + 2ζω₀x' + ω₀²x = 0, akar karakteristiknya λ = -ζω₀ ± ω₀·sqrt(ζ² - 1) (Boyce, DiPrima, & Meade, 2017). Parameter ζ adalah rasio redaman tak berdimensi dan ω₀ adalah frekuensi alami tak teredam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah persamaan ke bentuk monik dan baca 2ζω₀ serta ω₀². 2) Hitung ζ = koef_x' / (2ω₀). 3) Tentukan rezim dan nilai absis spektral s(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ω₀ = 4, bandingkan: (i) ζ = 0,5 → λ = -2 ± 3,464i, s(A) = -2; (ii) ζ = 1 → λ = -4, -4, s(A) = -4 (paling cepat); (iii) ζ = 1,25 → λ = -5 ± 3 = {-2, -8}, s(A) = -2 (kembali melambat akibat mode -2). Latihan: hitung ω₀, ζ, dan s(A) untuk x'' + 6x' + 25x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran persentase overshoot pada fungsi tangga tidak diulas panjang; fokus tetap pada laju peluruhan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa waktu pemantapan 2% dan 5%). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil perbandingan kecepatan pemantapan) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil perbandingan kecepatan pemantapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan metrik τ_w, t_{1/2}, t_s(5%), dan t_s(2%) secara konsisten bagi beberapa sistem uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatukan satuan waktu pada seluruh baris tabel.</li>
    <li>Menyertakan keterangan apakah ada osilasi atau meluruh monotonik.</li>
    <li>Menandai konstanta pengali M bila sistem tidak normal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan laju peluruhan antar sistem wajib menggunakan metrik waktu yang seragam, misalnya t_s(2%) dan s(A) (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung s(A), τ_w, t_s(5%), t_s(2%) untuk setiap kandidat. 2) Urutkan dari yang tercepat hingga terlambat. 3) Berikan catatan adanya faktor osilasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem A (λ = -4 ± 3i): τ_w = 0,25 s, t_s(2%) = 0,978 s (osilasi). Sistem B (λ = -3, -5): τ_w = 0,333 s, t_s(2%) = 1,304 s (monotonik). Sistem C (λ = -1, -20): τ_w = 1 s, t_s(2%) = 3,912 s (monotonik lambat). Latihan: susun metrik lengkap untuk Sistem D dengan λ = -2 ± 10i.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan bobot optimal energi vs waktu (LQR) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan pengaruh redaman pada osilator teredam). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa perilaku jauh akibat ketimpangan dua skala waktu) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa perilaku jauh akibat ketimpangan dua skala waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami sistem kaku (stiff) yang memiliki satu mode sangat cepat dan satu mode sangat lambat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio kekakuan r = |Re(λ_cepat)| / |Re(λ_lambat)|.</li>
    <li>Pemisahan perilaku awal (transien cepat) dan perilaku jauh (ekor lambat).</li>
    <li>Alasan mengapa mode cepat tidak mempercepat waktu pemantapan total.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem stabil disebut kaku (stiff) bila rasio skala waktu r = |Re(λ_n)|/|Re(λ_1)| sangat besar, misalnya r ≥ 10 (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio r. 2) Hitung waktu lenyap mode cepat t_cepat = 4/|Re(λ_n)|. 3) Bandingkan dengan waktu pemantapan total t_total = 4/|Re(λ_1)|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk σ = {-0,2, -20}, rasio r = 100. Mode cepat hilang dalam 4/20 = 0,2 s, sementara mode lambat butuh 4/0,2 = 20 s (100 kali lebih lama). Latihan: tentukan rasio kekakuan dan kedua waktu tersebut untuk σ = {-0,5, -15}.</p>

  <h4>Batas Cakupan</h4>
  <p>Skema integrasi numerik implisit untuk persamaan kaku dibahas pada kelompok komputasi terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil perbandingan kecepatan pemantapan). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 9: Respon jangka panjang sistem berpemaksa dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Respon jangka panjang sistem berpemaksa</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji perilaku sistem linier tak homogen X' = AX + F(t) ketika seluruh nilai eigen A memiliki bagian real negatif. Fokus utamanya adalah memisahkan bagian transien yang meluruh menuju nol dari solusi partikular (respons tunak) yang dikendalikan gaya luar F(t).</p>

  <details>
  <summary><h3>A. Pemisahan solusi transien dan respons keadaan tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk sistem stabil asimptotik, pengaruh kondisi awal menghilang sehingga perilaku jauh hanya bergantung pada F(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi X(t) = X_h(t) + X_p(t).</li>
    <li>Bukti bahwa lim ||X(t) - X_p(t)|| = 0 saat s(A) negatif.</li>
    <li>Arti fisis respons tunak untuk masukan konstan (step).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem tak homogen X' = AX + F(t) dengan s(A) negatif, solusi homogen X_h(t) disebut respons transien dan solusi khusus X_p(t) yang bertahan disebut respons keadaan tunak (steady-state) (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan s(A) negatif. 2) Cari X_p(t) sesuai bentuk F(t). 3) Tentukan konstanta transien dari X(0) - X_p(0) dan verifikasi X_h(t) → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X' = AX + b dengan A = [[-2, 1], [0, -1]] dan b = [3, 2]^T, keadaan tunak X_p = -A⁻¹b. Karena A⁻¹ = [[-0,5, -0,5], [0, -1]], diperoleh X_p = [2,5, 2]^T. Untuk kondisi awal mana pun, X(t) → [2,5, 2]^T saat t → ∞. Latihan: cari keadaan tunak untuk A = [[-3, 1], [2, -4]] dan b = [5, 10]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian X' = AX + F(t) dengan variasi parameter untuk fungsi F(t) sembarang tidak diulang panjang dari buku sebelumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 8: Laju peluruhan solusi. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa respons tunak terhadap pemaksa sinusoidal) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa respons tunak terhadap pemaksa sinusoidal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung amplitudo dan beda fasa tunak pada sistem stabil yang diberi masukan periodik F(t) = F₀ cos(ωt).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi tebakan kompleks X_p(t) = Re(Z e^(iωt)) dengan Z = (iωI - A)⁻¹F₀.</li>
    <li>Kapan matriks (iωI - A) selalu tak singular: terjamin saat s(A) < 0.</li>
    <li>Perhitungan penguatan amplitudo dan pergeseran fasa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Respons frekuensi sistem linier terhadap masukan sinusoidal e^(iωt) adalah vektor kompleks Z(iω) = (iωI - A)⁻¹F₀ (Ogata, 2010). Karena s(A) negatif, iω tidak pernah menjadi nilai eigen A sehingga invers selalu ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk M = iωI - A. 2) Hitung Z = M⁻¹F₀. 3) Ambil bagian real untuk memperoleh amplitudo dan fasa respons tunak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem skalar x' + 2x = 10 cos(3t), Z = 10/(2 + 3i) = 10(2 - 3i)/13 = (20 - 30i)/13. Amplitudo tunak |Z| = 10/√13 ≈ 2,774, fasa φ = -arctan(3/2) ≈ -0,983 rad (-56,3°). Jadi x_ss(t) ≈ 2,774 cos(3t - 0,983). Latihan: hitung amplitudo dan fasa tunak untuk x' + 4x = 20 cos(4t).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram Bode dan Nyquist skala logaritmik bukan pokok bahasan utama bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Pemisahan solusi transien dan respons keadaan tunak). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan efek ketidakstabilan terhadap gaya pemaksa) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan efek ketidakstabilan terhadap gaya pemaksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pemisahan transien-tunak gagal ketika sistem memiliki nilai eigen berbagian real ≥ 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika s(A) > 0, gaya sekecil apa pun tidak dapat mencegah ledakan X_h(t).</li>
    <li>Jika s(A) = 0 dan ω sama dengan frekuensi alami, muncul resonansi sekuler.</li>
    <li>Kontras antara masukan terbatas yang menghasilkan keluaran terbatas (BIBO).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kestabilan masukan-terbatas keluaran-terbatas (BIBO) pada sistem linier terjamin penuh ketika seluruh nilai eigen A memiliki Re(λ) negatif (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek s(A) terlebih dahulu sebelum memaknai X_p(t) sebagai keadaan tunak. 2) Jika s(A) ≥ 0, tandai respons tidak akan menetap pada X_p(t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x'' + 4x = cos(2t), frekuensi pemaksa ω = 2 tepat sama dengan frekuensi alami ω₀ = 2. Solusi khusus memuat suku (1/4)t·sin(2t) yang tumbuh tanpa batas sehingga tidak pernah mencapai keadaan tunak periodik. Latihan: jelaskan mengapa x' - x = 5 tidak pernah menuju konstanta x_p = -5 untuk x(0) ≠ -5.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan transformasi Laplace untuk menganalisis fungsi alih berada pada kelompok buku tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa respons tunak terhadap pemaksa sinusoidal). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil respons tunak dan waktu transien total) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil respons tunak dan waktu transien total</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan vektor keadaan tunak, amplitudo, fasa, dan waktu saat selisih ||X(t) - X_p(t)|| di bawah 2%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan nilai awal X(0), nilai tunak X_p, dan galat transien e(t) = X(t) - X_p(t).</li>
    <li>Menentukan waktu pemantapan berdasarkan eigen A, bukan frekuensi pemaksa ω.</li>
    <li>Mencatat pergeseran titik kerja akibat konstanta F₀.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu hilangnya transien e(t) = X(t) - X_p(t) tetap ditentukan sepenuhnya oleh persamaan homogen e' = Ae sehingga t_s ≈ 4/|s(A)| (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan X_p(t). 2) Hitung galat awal e(0) = X(0) - X_p(0). 3) Taksir waktu saat ||e(t)|| ≤ 0,02·||e(0)||.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x' + 0,5x = 3 dengan x(0) = 2, keadaan tunak x_p = 6, galat awal e(0) = -4, dan x(t) = 6 - 4e^(-0,5t). Pada t = 4/0,5 = 8 s, |e(8)| = 4e^(-4) = 0,073 (< 2% dari 4). Latihan: lengkapi analisis serupa untuk x' + 2x = 10 dengan x(0) = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan pada kendali PID dengan integral untuk menghilangkan galat tunak disinggung di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan efek ketidakstabilan terhadap gaya pemaksa). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan memeriksa tanda bagian real sistem berpemaksa) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa tanda bagian real sistem berpemaksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah suatu model berpemaksa memiliki keadaan tunak yang stabil atau justru mengalami resonansi/divergensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menganalisis matriks homogen A terlepas dari bentuk F(t).</li>
    <li>Mencocokkan frekuensi pemaksa ω terhadap nilai eigen imajiner bila ada.</li>
    <li>Memverifikasi keterbatasan keluaran saat masukan F(t) berupa tangga atau kosinus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status stabilitas keadaan tunak sistem X' = AX + F(t) ditentukan oleh spektrum σ(A), bukan oleh besar atau kecilnya amplitudo gaya luar F₀ (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekstrak matriks A dan abaikan sementara F(t). 2) Hitung s(A). 3) Bila s(A) negatif, simpulkan tunak tercapai; bila tidak, periksa resonansi atau divergensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji tiga model: (i) x'' + 2x' + 5x = 100 cos(2t) → σ = {-1 ± 2i}, tunak tercapai; (ii) x'' + 9x = 0,1 cos(3t) → σ = {±3i} dan ω=3, resonansi; (iii) x'' - x = 0,001 → σ = {±1}, divergen. Latihan: klasifikasikan x'' + 4x = 10 cos(3t) dan x'' + 0,2x' + 4x = 10 cos(2t).</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah pemaksa impuls Dirac dan fungsi diskontinu berat tidak menjadi bahasan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil respons tunak dan waktu transien total). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 10: Perbandingan dua sistem dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Perbandingan dua sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan secara berdampingan dua sistem linier yang berbeda nilai eigen, rasio redaman, maupun sensitivitas parameternya untuk menentukan mana yang lebih stabil dan lebih cepat mencapai titik setimbang.</p>

  <details>
  <summary><h3>A. Membandingkan dua matriks dengan jejak sama namun determinan berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi dua sistem planar dengan nilai τ = tr(A) identik untuk menunjukkan pengaruh Δ = det(A) pada stabilitas dan osilasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran determinan positif vs negatif saat jejak bernilai negatif.</li>
    <li>Pergeseran dari simpul stabil menjadi spiral stabil ketika Δ membesar melampaui τ²/4.</li>
    <li>Dampak langsung terhadap waktu pemantapan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua sistem planar dengan τ sama dan negatif, perubahan Δ melintasi ambang τ²/4 mengubah akar dari real berbeda menjadi pasangan kompleks konjugat berbagian real tetap τ/2 (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung τ, Δ, dan diskriminan D = τ² - 4Δ untuk kedua sistem. 2) Bandingkan s(A) masing-masing. 3) Pilih sistem dengan absis spektral lebih negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan S1 dengan A₁ = [[-4, 1], [0, -2]] (τ = -6, Δ = 8, D = 4, σ = {-4, -2}, s = -2) dan S2 dengan A₂ = [[-3, 2], [-2, -3]] (τ = -6, Δ = 13, D = -16, σ = {-3 ± 2i}, s = -3). S2 lebih cepat meluruh (t_s(2%) = 1,304 vs 1,956 s) meski berosilasi. Latihan: bandingkan A₃ (τ = -8, Δ = 12) dan A₄ (τ = -8, Δ = 20).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup indeks kinerja integral galat kuadratik (ISE/IAE).</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 9: Respon jangka panjang sistem berpemaksa. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa margin kestabilan relatif antar sistem) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa margin kestabilan relatif antar sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur jarak spektrum masing-masing sistem dari sumbu imajiner untuk menilai ketahanan terhadap gangguan parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi margin kestabilan spektral σ_m = -s(A).</li>
    <li>Perbandingan margin relatif sistem berorde tiga melalui uji pergeseran Routh.</li>
    <li>Trade-off antara kecepatan tanggap dan osilasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin kestabilan mutlak sebuah sistem stabil didefinisikan sebagai σ_m = min {-Re(λ) : λ ∈ σ(A)} = -s(A) (Ogata, 2010). Makin besar σ_m, makin jauh spektrum dari ambang ketidakstabilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung seluruh nilai eigen atau uji pergeseran s = λ + σ. 2) Bandingkan σ_m(S1) dan σ_m(S2). 3) Catat risiko ketidakstabilan saat ada galat pemodelan ΔA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>S1 punya σ = {-0,1, -10} sehingga σ_m = 0,1. S2 punya σ = {-1,5, -2,0} sehingga σ_m = 1,5. Walaupun S1 memiliki mode sangat cepat -10, S2 15 kali lebih jauh dari sumbu imajiner dan lebih aman terhadap gangguan. Latihan: tentukan sistem lebih aman antara σ = {-0,5, -0,6, -8} dan σ = {-1 ± 5i, -1,2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori nilai singular terstruktur μ untuk analisis robust tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Membandingkan dua matriks dengan jejak sama namun determinan berbeda). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan pilihan sistem berdasarkan kriteria waktu dan redaman) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan pilihan sistem berdasarkan kriteria waktu dan redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil keputusan akhir antara dua rancangan sistem ketika spesifikasi menuntut waktu pemantapan cepat dan osilasi kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan ambang batas maksimum t_s(2%) dan rasio redaman minimum ζ.</li>
    <li>Menyusun perbandingan biner lulus/gagal terhadap kriteria rancangan.</li>
    <li>Menghindari bias hanya melihat satu metrik saja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi multi-kriteria menggabungkan absis spektral s(A), waktu pemantapan t_s(2%), dan rasio redaman ζ = -α/sqrt(α² + β²) (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung s(A), t_s(2%), dan ζ kedua sistem. 2) Cek kecocokan terhadap batas spesifikasi. 3) Rekomendasikan sistem yang memenuhi seluruh syarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target spesifikasi: t_s(2%) ≤ 2 s dan ζ ≥ 0,6. Kandidat P (λ = -2 ± 2i) memberi t_s ≈ 1,956 s dan ζ = 2/√8 = 0,707 (LULUS). Kandidat Q (λ = -3 ± 6i) memberi t_s ≈ 1,304 s tetapi ζ = 3/√45 = 0,447 (GAGAL karena terlalu berosilasi). Latihan: evaluasi kandidat R (λ = -2,5 ± 3i) terhadap spesifikasi yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimalisasi Pareto multi-objektif berbantuan perangkat lunak berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa margin kestabilan relatif antar sistem). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil komparasi secara berimbang) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil komparasi secara berimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan ringkasan perbandingan dua sistem lengkap dengan kelebihan, kelemahan, dan angka terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format tabel bersebelahan: parameter, eigen, s(A), ζ, t_s(2%), status.</li>
    <li>Menuliskan alasan kuantitatif selisih performa dalam satuan persen atau detik.</li>
    <li>Menyertakan catatan kondisi uji yang identik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelaporan perbandingan teknis yang sah selalu mencantumkan selisih metrik terukur dan asumsi gangguan awal yang sama (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi baris metrik kedua sistem secara simetris. 2) Hitung selisih Δt_s dan rasio margin kestabilan. 3) Tulis satu kalimat putusan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih waktu pemantapan antara S1 (t_s = 1,956 s) dan S2 (t_s = 1,304 s) adalah 0,652 s (S2 33,3% lebih cepat), sedangkan margin σ_m S2 lebih besar 50% (3 vs 2). Latihan: hitung persentase penghematan waktu jika σ_m ditingkatkan dari 0,8 menjadi 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuat grafik perbandingan warna-warni melainkan fokus pada tabel angka.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan pilihan sistem berdasarkan kriteria waktu dan redaman). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan memeriksa tanda bagian real dua sistem paralel) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa tanda bagian real dua sistem paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perbandingan cepat dua polinomial karakteristik untuk menentukan mana yang memiliki akar di kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan uji Routh singkat pada kedua polinomial secara paralel.</li>
    <li>Membedakan sistem stabil lambat dari sistem tak stabil.</li>
    <li>Mencatat perubahan tanda kolom pertama masing-masing.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua polinomial karakteristik berorde sama dapat dibandingkan langsung dari selisih Routh dan jumlah perubahan tanda kolom pertamanya (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan uji tanda Routh pada p₁(λ) dan p₂(λ). 2) Catat jumlah akar kanan masing-masing. 3) Urutkan kestabilannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan p₁(λ) = λ³ + 3λ² + 4λ + 5 (3×4 - 5 = 7 > 0, stabil asimptotik) dan p₂(λ) = λ³ + 3λ² + 4λ + 15 (3×4 - 15 = -3 < 0, tak stabil dengan 2 akar kanan). Latihan: bandingkan q₁(λ) = λ³ + 2λ² + 5λ + 8 dan q₂(λ) = λ³ + 2λ² + 5λ + 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan sistem non-otonom dengan koefisien bergantung waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil komparasi secara berimbang). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa perilaku jauh kedua sistem pada horizon t besar) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa perilaku jauh kedua sistem pada horizon t besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memproyeksikan selisih amplitudo kedua sistem pada waktu t tertentu agar tampak efek perbedaan kecil pada s(A).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung rasio e^(α₁t) / e^(α₂t) = e^((α₁-α₂)t).</li>
    <li>Menjelaskan efek eksponensial pada perbedaan kecil bagian real saat t = 10 atau 20.</li>
    <li>Menunjukkan mengapa sistem tak stabil cepat mendominasi skala.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kecil δα = α₁ - α₂ pada eksponen membesar menjadi rasio amplitudo e^(δα·t) seiring bertambahnya waktu t (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung δα = α₁ - α₂. 2) Substitusi t uji. 3) Nyatakan rasio amplitudo sistem pertama terhadap sistem kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x₁(t) = e^(-0,5t) dan x₂(t) = e^(-0,8t), selisih δα = 0,3. Saat t = 10, rasionya e^(3) ≈ 20,09 (sistem 1 masih 20 kali lebih besar dari sistem 2). Saat t = 20, rasionya e^(6) ≈ 403,4. Latihan: hitung rasio pada t = 15 antara e^(-0,2t) dan e^(-0,4t).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik menggunakan deret Taylor untuk t sangat kecil di luar fokus subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan memeriksa tanda bagian real dua sistem paralel). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 11: Tabel uji kestabilan dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel uji kestabilan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membakukan format tabel audit kestabilan untuk memverifikasi banyak sistem linier sekaligus secara rapi, konsisten, dan mudah diperiksa silang.</p>

  <details>
  <summary><h3>A. Kolom sistem dan parameter koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kolom identitas sistem agar matriks, dimensi, dan parameter simbolik tercatat tanpa ambigu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib identitas: kode sistem, dimensi n, matriks A atau polinomial karakteristik p(λ).</li>
    <li>Pencatatan asumsi satuan waktu dan rentang parameter.</li>
    <li>Konsistensi tanda negatif pada koefisien persamaan karakteristik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi teknis sistem linier menuntut representasi tunggal p(λ) = det(λI - A) monik agar mudah dibandingkan antar baris (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Beri kode unik (mis. S-01). 2) Tulis dimensi n dan parameter aktif. 3) Konversi matriks A menjadi p(λ) monik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris S-01: n = 2, A = [[-2, 1], [-1, -2]], p(λ) = λ² + 4λ + 5. Contoh baris S-02: n = 3, p(λ) = λ³ + 5λ² + 6λ + 20. Latihan: tuliskan baris identitas untuk A = [[0, 1], [-9, -3]].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi basis data atau format JSON ekspor perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 10: Perbandingan dua sistem. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Kolom tanda eigen dan status multiplisitas) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Kolom tanda eigen dan status multiplisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat ringkasan tanda bagian real seluruh nilai eigen beserta status multiplisitas geometrik bila Re(λ) = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi tanda spektrum: (−, −) untuk dua kiri, (−, 0) untuk satu kiri dan satu nol.</li>
    <li>Menandai tanda kritis dengan catatan m_a vs m_g.</li>
    <li>Pencantuman absis spektral s(A) numerik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode tanda spektrum memadatkan informasi lokasi akar terhadap sumbu imajiner menjadi pasangan label cepat-baca (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung tanda setiap Re(λ_j). 2) Jika ada 0, tuliskan pasangan (m_a, m_g). 3) Catat nilai s(A) hingga 3 angka penting.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk σ = {-2 ± i}: kode tanda (−, −), s(A) = -2. Untuk σ = {0, 0, -3} dengan m_g(0) = 1: kode tanda (0*, 0*, −) dengan keterangan m_g < m_a, s(A) = 0. Latihan: buat kolom tanda eigen untuk σ = {-1, ±2i, 0,5}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas klasifikasi geometrik simpul bintang vs simpul tidak sempurna dari Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Kolom sistem dan parameter koefisien). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Contoh pengisian lima sistem uji sekaligus) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian lima sistem uji sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi tabel audit lengkap berisi lima sistem linier yang mewakili seluruh kategori stabilitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan satu contoh asimptotik, satu pusat, satu eigen nol stabil, satu nilpoten tak stabil, dan satu pelana.</li>
    <li>Mengisi nilai s(A), perubahan tanda Routh, dan t_s(2%) bila stabil asimptotik.</li>
    <li>Menunjukkan tanda strip untuk metrik yang tidak terdefinisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengisian tabel komprehensif menguji kemampuan membedakan seluruh kelas stabilitas dalam satu lembar kerja terpadu (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung eigen/Routh masing-masing sistem. 2) Lengkapi seluruh kolom secara konsisten. 3) Verifikasi kolom t_s hanya terisi untuk stabil asimptotik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima sistem uji: U1 (diag(-2, -3)) → stabil asimptotik, s=-2, t_s=1,956 s; U2 ([[0, 2], [-2, 0]]) → marginal pusat, s=0; U3 (diag(0, -4)) → marginal, s=0; U4 ([[0, 1], [0, 0]]) → tak stabil sekuler, s=0; U5 (diag(1, -5)) → tak stabil pelana, s=1. Latihan: tambahkan baris U6 untuk λ³ + 2λ² + 3λ + 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel tidak menggantikan bukti analitik penuh untuk sistem berdimensi besar.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Kolom tanda eigen dan status multiplisitas). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Memeriksa konsistensi hasil antar kolom tabel) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi hasil antar kolom tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan kesalahan hitung menggunakan aturan uji silang antara jejak, determinan, perubahan tanda Routh, dan nilai eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah Re(λ_j) = tr(A) untuk setiap baris.</li>
    <li>Cek hasil kali λ_j = det(A) pada matriks 2×2 dan 3×3.</li>
    <li>Pastikan sistem dengan s(A) > 0 tidak pernah berlabel stabil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji silang invarian matriks tr(A) dan det(A) menangkap mayoritas kekeliruan tanda saat menyusun tabel stabilitas (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan seluruh λ dan cocokkan dengan tr(A). 2) Kalikan seluruh λ dan cocokkan dengan det(A). 3) Pastikan label putusan konsisten dengan kolom s(A) dan m_g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang analis mencatat A = [[-1, 2], [-3, -4]] dengan σ = {-2, -3} dan s = -2. Uji silang: jumlah eigen = -5 = tr(A), tetapi hasil kali = 6 ≠ det(A) = 4 - (-6) = 10. Kesalahan terdeteksi; akar sebenarnya (-5 ± √(25-40))/2 = -2,5 ± 1,936i. Latihan: temukan inkonsistensi pada catatan A = [[2, 1], [0, -3]], λ = {2, 3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian numerik kondisi buruk (ill-conditioned) matriks tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Contoh pengisian lima sistem uji sekaligus). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa perilaku jauh dari kolom ringkasan tabel) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa perilaku jauh dari kolom ringkasan tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca tabel uji secara cepat untuk memprediksi kondisi akhir seluruh sistem saat t → ∞.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan kolom putusan dan s(A) untuk mengelompokkan nasib lintasan.</li>
    <li>Menandai sistem yang memerlukan pemantauan waktu pemantapan.</li>
    <li>Membedakan sistem yang tenang di nol vs tenang di garis setimbang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan perilaku jauh dapat dibaca langsung dari kolom status: menuju nol, berosilasi terbatas, berhenti pada konstanta tak nol, atau divergen (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca kolom putusan setiap baris. 2) Kelompokkan sistem berdasar batas limit t → ∞. 3) Prioritaskan sistem tak stabil untuk revisi desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari lima sistem U1–U5 pada subbab C: hanya U1 menuju nol (selesai dalam ≈ 2 s); U2 berosilasi periodik selamanya; U3 menuju titik pada sumbu x; U4 dan U5 menuju tak hingga. Latihan: buat catatan perilaku jauh untuk sistem dengan λ = {-0,2, -5} dan λ = {±3i, -2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi grafik lintasan fase bukan bagian dari format tabel ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Memeriksa konsistensi hasil antar kolom tabel). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 12: Kesalahan umum kestabilan linier dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kestabilan linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah jebakan konseptual yang paling sering terjadi saat menentukan kestabilan sistem linier, lengkap dengan contoh penyangkal dan cara koreksinya.</p>

  <details>
  <summary><h3>A. Hanya melihat determinan positif sebagai syarat stabil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa det(A) > 0 tidak pernah cukup menjamin kestabilan bahkan untuk matriks 2×2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua nilai eigen positif juga menghasilkan det(A) > 0.</li>
    <li>Dua akar kompleks dengan bagian real positif juga memberi det(A) > 0.</li>
    <li>Pasangan syarat lengkap: tr(A) < 0 sekaligus det(A) > 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Determinan det(A) = λ₁λ₂ hanya menunjukkan kesamaan tanda kedua akar real, bukan negatifnya masing-masing akar (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Berikan contoh penyangkal berdeterminan positif namun tr(A) > 0. 2) Hitung nilai eigennya. 3) Tambahkan selalu pengecekan tr(A) < 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[2, 1], [0, 3]], det(A) = 6 > 0 namun tr(A) = 5 > 0 dan σ(A) = {2, 3} sehingga jelas tak stabil. Demikian pula B = [[1, 2], [-2, 1]] punya det(B) = 5 > 0 tetapi λ = 1 ± 2i (spiral mengembang). Latihan: buat satu contoh matriks 2×2 dengan det = 10 yang tak stabil.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan pada uji tanda sistem nonlinear (determinan Jacobian) dibahas lanjut di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 11: Tabel uji kestabilan. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Tertukar antara stabil marginal dan stabil asimptotik) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Tertukar antara stabil marginal dan stabil asimptotik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahpahaman umum yang menyamakan syarat Re(λ) ≤ 0 dengan stabilitas asimptotik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus λ = ±iω: tetap terbatas tetapi gagal menuju nol.</li>
    <li>Kasus λ = 0 sederhana: kondisi awal tertentu tidak hilang saat t → ∞.</li>
    <li>Bahaya menganggap koefisien redaman nol sudah cukup stabil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas asimptotik mewajibkan pertidaksamaan tegas Re(λ) negatif untuk seluruh λ ∈ σ(A), bukan sekadar tak positif (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah ada λ tepat di sumbu imajiner. 2) Jika ada, cabut klaim asimptotik dan uji m_g = m_a. 3) Laporkan stabil marginal bila semisimpel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan x'' + 9x = 0 memiliki λ = ±3i. Meski amplitudo tidak meledak, gangguan kecil x(0) = 0,2 menghasilkan x(t) = 0,2 cos(3t) yang tak pernah mereda ke nol sehingga bukan stabil asimptotik. Latihan: periksa klaim bahwa x' = 0, y' = -2y stabil asimptotik dan jelaskan kesalahannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori stabilitas orbital untuk limit cycle nonlinear bukan bagian dari bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Hanya melihat determinan positif sebagai syarat stabil). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Lupa memeriksa kasus eigen nol kembar) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Lupa memeriksa kasus eigen nol kembar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan fatal menganggap semua eigen nol atau ±iω kembar otomatis stabil marginal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh blok Jordan 2×2 dan 3×3 dengan nilai eigen nol.</li>
    <li>Munculnya suku t dan t² yang menghancurkan keterbatasan.</li>
    <li>Pentingnya memeriksa rank(A) ketika det(A) = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eigen λ = 0 kembar menghasilkan sistem stabil hanya bila matriks A memiliki defisiensi rank yang sama dengan multiplisitas aljabarnya, yakni dim(ker(A)) = m_a(0) (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila m_a(0) ≥ 2, hitung rank(A). 2) Hitung m_g(0) = n - rank(A). 3) Jika m_g(0) < m_a(0), nyatakan tak stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[0, 1, 0], [0, 0, 1], [0, 0, 0]], λ = 0 bermultiplisitas 3, rank(A) = 2 sehingga m_g(0) = 1. Solusi mengandung t²/2 dan langsung tak stabil. Latihan: uji A = [[1, -1], [1, -1]] (cek nilai eigen, m_a, dan m_g!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan algoritma komputasi bentuk normal Jordan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Tertukar antara stabil marginal dan stabil asimptotik). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Cara memperbaiki pembuktian stabilitas yang keliru) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki pembuktian stabilitas yang keliru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyunting argumen yang kurang lengkap menjadi pembuktian stabilitas linier yang sah dan tahan audit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti klaim 'semua koefisien polinomial positif' pada orde ≥ 3 dengan tabel Routh.</li>
    <li>Menambahkan pemeriksaan multiplisitas saat s(A) = 0.</li>
    <li>Melengkapi uji silang numerik untuk setiap contoh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti kestabilan yang sah selalu memverifikasi syarat perlu sekaligus syarat cukup sesuai orde sistem (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca klaim awal dan temukan langkah loncatan logika. 2) Ganti langkah tersebut dengan teorema yang tepat (τ-Δ, Routh, atau eigen). 3) Verifikasi ulang putusan akhirnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim salah: 'p(λ) = λ³ + λ² + 2λ + 10 stabil karena semua koefisiennya positif.' Koreksi: syarat koefisien positif hanya syarat perlu; uji Routh memberi b₂b₁ - b₀ = 1×2 - 10 = -8 < 0, sehingga ada 2 akar kanan dan sistem tak stabil. Latihan: koreksi klaim bahwa A = [[-1, 2], [3, -1]] stabil karena tr(A) = -2 < 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian berbasis teori operator pada dimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Lupa memeriksa kasus eigen nol kembar). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Mencatat hasil koreksi kesalahan sebagai daftar periksa) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil koreksi kesalahan sebagai daftar periksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun checklist pra-submit singkat agar kesalahan tanda dan kasus tepi tidak terulang dalam ujian atau perancangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar 5 butir verifikasi cepat untuk sistem 2×2 dan n×n.</li>
    <li>Pengingat khusus membedakan a₂a₁ > a₀a₃ vs koefisien positif.</li>
    <li>Kolom tanda tangan atau catatan verifikasi numerik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa sistematis menurunkan risiko kekeliruan aljabar saat menganalisis kestabilan sistem orde tinggi (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek tanda koefisien awal monik. 2) Jalankan uji eigen/Routh. 3) Cek kasus batas s(A) = 0 dan m_g. 4) Cocokkan tr(A) dan det(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Checklist 5 butir berhasil menangkap galat tanda pada p(λ) = λ⁴ + 2λ³ + λ² + 4λ + 2: baris λ² memberi (2·1 - 1·4)/2 = -1 < 0 sehingga langsung terdeteksi tak stabil meski seluruh koefisien positif. Latihan: terapkan 5 butir tersebut pada λ³ + 2λ² + λ + 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi otomatis dengan perangkat lunak CAS dibahas terpisah di luar buku.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Cara memperbaiki pembuktian stabilitas yang keliru). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 13: Latihan kestabilan sederhana dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan kestabilan sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan terstruktur dua peubah, tiga peubah, dan campuran untuk mematangkan keterampilan menentukan kestabilan sistem linier secara mandiri.</p>

  <details>
  <summary><h3>A. Soal dua peubah dengan eigen real dan kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan enam soal sistem 2×2 meliputi simpul stabil, spiral stabil, pusat, pelana, dan sistem berparameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung (τ, Δ) dan nilai eigen untuk setiap matriks.</li>
    <li>Mengidentifikasi kategori kestabilan asimptotik, marginal, atau tak stabil.</li>
    <li>Menentukan t_s(2%) untuk soal stabil asimptotik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan planar memperkuat intuisi keterkaitan antara entri matriks, pasangan (τ, Δ), dan letak akar di bidang kompleks (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung τ dan Δ. 2) Tentukan λ₁,₂. 3) Nyatakan jenis kestabilan dan perilaku jauhnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: A = [[-5, 2], [-1, -3]] memberi τ = -8, Δ = 17, λ = -4 ± i → stabil asimptotik, t_s(2%) = 3,912/4 = 0,978 s. Soal latihan: (1) [[-2, 3], [1, -4]]; (2) [[1, -2], [1, -1]]; (3) [[2, 4], [-1, -2]]; (4) [[-3, 1], [3, -1]].</p>

  <h4>Batas Cakupan</h4>
  <p>Soal tidak meminta menggambar kurva trayektori lengkap di bidang fase.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 12: Kesalahan umum kestabilan linier. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Soal tiga peubah segitiga blok dan Routh kubik) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Soal tiga peubah segitiga blok dan Routh kubik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kestabilan sistem 3×3 menggunakan struktur matriks maupun kriteria Routh-Hurwitz orde tiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca nilai eigen langsung dari matriks segitiga atas/bawah dan blok 2×2.</li>
    <li>Menerapkan syarat a₂a₁ > a₃a₀ pada matriks pendamping (companion matrix).</li>
    <li>Memeriksa kasus akar nol dan sumbu imajiner.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem tiga peubah, struktur blok memungkinkan pemecahan karakteristik menjadi faktor linear dan kuadratik (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari faktor polinomial karakteristik derajat 3. 2) Gunakan rumus kuadrat atau tabel Routh. 3) Klasifikasikan kestabilannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[-2, 1, 4], [0, -1, 3], [0, -3, -1]] adalah segitiga blok dengan blok 1×1 (-2) dan blok 2×2 (-1 ± 3i). Karena seluruh Re(λ) negatif (-2 dan -1), stabil asimptotik dengan s(A) = -1. Latihan: uji B = [[0, 1, 0], [0, 0, 1], [-8, -6, -3]] dan C = [[0, 1, 0], [0, 0, 1], [-12, -5, -2]].</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem 4×4 penuh dengan komputasi tangan berat dihindari pada subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Soal dua peubah dengan eigen real dan kompleks). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Soal campuran deteksi kasus tepi dan parameter) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran deteksi kasus tepi dan parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketelitian dalam soal jebakan yang mencampurkan eigen nol kembar, pusat, dan parameter simbolik k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendeteksi apakah ada nilai k yang membuat sistem stabil marginal.</li>
    <li>Menghindari jebakan koefisien positif pada kubik.</li>
    <li>Menuliskan himpunan parameter dalam notasi interval.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variasi soal campuran melatih pemilihan metode paling efisien antara uji eigen, (τ, Δ), dan Routh-Hurwitz (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan metode tercepat untuk tiap soal. 2) Selesaikan secara berurutan. 3) Verifikasi dengan satu nilai uji numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cari nilai k agar p(λ) = λ³ + 3λ² + kλ + 12 stabil asimptotik. Syarat: k > 0 dan 3k > 12 ⇒ k > 4. Pada k = 4, muncul akar ±2i dan -3 (marginal). Latihan: cari selang k stabil untuk A(k) = [[k, 1], [-4, -2]] dan q(λ) = λ³ + kλ² + 4λ + 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup soal pemodelan fisik berdimensi lebih dari tiga.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Soal tiga peubah segitiga blok dan Routh kubik). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Pembahasan langkah demi langkah seluruh soal kunci) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan langkah demi langkah seluruh soal kunci</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan kunci jawaban beralasan lengkap agar pembaca dapat memverifikasi langkah aljabar dan kesimpulan mereka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan setiap baris perhitungan τ, Δ, Routh, dan eigen tanpa melompat.</li>
    <li>Menjelaskan alasan penolakan jawaban salah yang umum.</li>
    <li>Memberikan verifikasi ulang tr(A) dan det(A).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan bertahap menanamkan standar audit matematis yang bersih dan dapat dipertanggungjawabkan (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cocokkan persamaan karakteristik. 2) Cocokkan tanda setiap langkah. 3) Bandingkan putusan akhir dan nilai t_s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci contoh B = [[0, 1, 0], [0, 0, 1], [-8, -6, -3]]: p(λ) = λ³ + 3λ² + 6λ + 8. Selisih Routh: 3×6 - 8 = 10 > 0, semua koefisien positif → stabil asimptotik. Untuk C: p(λ) = λ³ + 2λ² + 5λ + 12; selisih 2×5 - 12 = -2 < 0 → tak stabil (2 akar kanan). Latihan: cocokkan pula solusi untuk keempat soal 2×2 subbab A.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memuat kode simulasi komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Soal campuran deteksi kasus tepi dan parameter). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan memeriksa tanda bagian real secara lisan cepat) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa tanda bagian real secara lisan cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih intuisi cepat menentukan tanda spektrum untuk 10 ekspresi aljabar sederhana dalam waktu singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca langsung faktor (λ + a), (λ² + bλ + c), dan λ^k.</li>
    <li>Mengecek tanda a, b, c dalam hitungan detik.</li>
    <li>Menandai kasus batas a = 0 atau b = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemfaktoran polinomial adalah jalan pintas tercepat untuk membaca lokasi akar relatif terhadap sumbu imajiner (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa tiap faktor secara terpisah. 2) Tulis tanda Re(λ) untuk masing-masing. 3) Gabungkan dengan aturan rantai terlemah (max Re).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (λ + 4)(λ² + 2λ + 10)(λ - 0,1) memiliki akar -4, -1 ± 3i, dan +0,1 → langsung tak stabil karena +0,1. Latihan: klasifikasikan cepat (λ + 2)²(λ² + 9) dan λ(λ² + 3λ + 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemfaktoran numerik polinomial tak terurai.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Pembahasan langkah demi langkah seluruh soal kunci). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa perilaku jauh setiap soal latihan utama) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa perilaku jauh setiap soal latihan utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan status stabilitas dari hasil latihan menjadi kalimat prediksi perilaku fisis jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebutkan apakah keluaran meluruh ke nol, menetap di konstanta, berosilasi, atau meledak.</li>
    <li>Menyebutkan estimasi skala waktu jika stabil asimptotik.</li>
    <li>Mengaitkan hasil dengan sifat sistem fisik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan matematis bernilai praktis saat diterjemahkan menjadi pernyataan perilaku waktu X(t) ketika t → ∞ (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil klasifikasi dan nilai s(A) dari pembahasan. 2) Tulis satu kalimat prediksi perilaku jauh. 3) Cantumkan batas waktu 2% bila relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p(λ) = (λ + 1)(λ² + 2λ + 5), s(A) = -1, sehingga seluruh lintasan berosilasi meluruh ke nol dan masuk pita 2% sekitar t ≈ 3,912 s. Latihan: tulis kalimat prediksi perilaku jauh untuk matriks B dan C pada subbab B.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi ekologi khusus berada di Matematika Terapan Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan memeriksa tanda bagian real secara lisan cepat). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 14: Latihan kriteria jejak determinan dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan kriteria jejak determinan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memusatkan latihan khusus pada penggunaan peta (τ, Δ) untuk memisahkan kasus stabil asimptotik, marginal, dan tak stabil pada sistem dua peubah secara cepat dan akurat.</p>

  <details>
  <summary><h3>A. Soal stabil di kuadran II bidang (τ, Δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi dan perancangan matriks 2×2 yang seluruhnya terletak pada wilayah τ < 0 dan Δ > 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung (τ, Δ) dari matriks penuh non-diagonal.</li>
    <li>Memilih entri matriks agar berada di kuadran II.</li>
    <li>Menentukan kapan diskriminan positif vs negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuadran II bidang (τ, Δ) adalah satu-satunya wilayah stabilitas asimptotik bagi seluruh sistem linier dua peubah (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung τ = a + d dan Δ = ad - bc. 2) Pastikan τ negatif dan Δ positif. 3) Cek diskriminan untuk mengetahui ada tidaknya osilasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Matriks A = [[-3, 4], [-2, -2]] memiliki τ = -5 < 0 dan Δ = 6 + 8 = 14 > 0, diskriminan = 25 - 56 = -31 < 0 → stabil asimptotik berosilasi. Latihan: periksa apakah B = [[-6, 5], [-1, -1]] dan C = [[-4, 3], [2, -2]] berada di kuadran II.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggambaran kurva elips/spiral detail berada di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 13: Latihan kestabilan sederhana. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Soal tak stabil di luar kuadran II) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Soal tak stabil di luar kuadran II</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola matriks tak stabil akibat Δ < 0 (pelana) maupun τ > 0 dengan Δ > 0 (sumber/spiral luar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan tanda Δ < 0 yang selalu tak stabil tanpa perlu melihat τ.</li>
    <li>Mendeteksi kasus τ > 0, Δ > 0 yang sering menipu.</li>
    <li>Menyertakan contoh akar kembar tak semisimpel di titik asal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik dengan Δ negatif atau τ positif pada bidang (τ, Δ) menjamin eksistensi minimal satu akar di belahan kanan (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji Δ terlebih dahulu; jika negatif, langsung tak stabil. 2) Jika Δ ≥ 0 dan τ positif, langsung tak stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>D = [[1, 3], [2, 1]] memberi Δ = 1 - 6 = -5 < 0 → pelana tak stabil. E = [[2, -5], [2, 1]] memberi τ = 3 > 0 dan Δ = 12 > 0 → spiral tak stabil. Latihan: tentukan penyebab ketidakstabilan F = [[-1, 5], [1, -1]] dan G = [[3, -1], [4, -1]].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis nonlinear titik pelana.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Soal stabil di kuadran II bidang (τ, Δ)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Soal campuran penentuan batas parameter dari (τ, Δ)) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran penentuan batas parameter dari (τ, Δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan interval parameter k atau pasangan (k, c) yang menjaga sistem planar tetap stabil asimptotik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun dua garis batas τ(k) = 0 dan Δ(k) = 0.</li>
    <li>Mencari titik potong dan daerah irisan aman.</li>
    <li>Menghitung titik peralihan menjadi pusat atau pelana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan garis τ(k) = 0 dan Δ(k) = 0 membagi bidang parameter menjadi daerah-daerah stabilitas yang saling lepas (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis τ(k) dan Δ(k). 2) Selesaikan τ(k) negatif dan Δ(k) positif. 3) Verifikasi titik batas secara eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A(k) = [[k-4, 2], [-3, k]], τ = 2k - 4 < 0 ⇒ k < 2; Δ = k² - 4k + 6 = (k-2)² + 2 > 0 selalu. Jadi sistem stabil asimptotik tepat untuk k < 2 dan menjadi pusat di k = 2 (Δ = 2). Latihan: cari selang stabil k untuk A(k) = [[k, 1], [-2, -3-k]].</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan ke tiga parameter untuk sistem orde tinggi diulas melalui Routh di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Soal tak stabil di luar kuadran II). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Pembahasan lengkap dan verifikasi silang akar) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap dan verifikasi silang akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan jawaban soal subbab A–C disertai pencocokan langsung dengan akar polinomial karakteristik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan prediksi peta (τ, Δ) dengan hasil rumus kuadrat.</li>
    <li>Menjelaskan sumber kesalahan hitung tanda pada ad - bc.</li>
    <li>Merangkum rasio soal lulus dan gagal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi dua jalur (metode τ-Δ dan rumus kuadrat) menghilangkan risiko kekeliruan tanda determinan (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis pasangan (τ, Δ) dan prediksi wilayah. 2) Hitung akar eksak λ₁,₂. 3) Pastikan kedua metode sepakat 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada latihan C subbab A: C = [[-4, 3], [2, -2]], τ = -6, Δ = 8 - 6 = 2 > 0 → prediksi kuadran II stabil asimptotik. Cek akar: λ = (-6 ± √(36-8))/2 = -3 ± √7 ≈ {-0,354, -5,646} (keduanya negatif, cocok). Latihan: lakukan verifikasi dua jalur serupa untuk matriks B dan G.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memuat solusi numerik langkah waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Soal campuran penentuan batas parameter dari (τ, Δ)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa perilaku jauh dari posisi kuadran (τ, Δ)) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa perilaku jauh dari posisi kuadran (τ, Δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan lokasi titik pada bidang (τ, Δ) secara instan dengan nasib lintasan pada horizon waktu jauh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadran II → seluruh solusi menuju nol.</li>
    <li>Sumbu τ = 0, Δ > 0 → osilasi terbatas selamanya.</li>
    <li>Kuadran I, III, IV → ledakan eksponensial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta (τ, Δ) berfungsi sebagai ringkasan visual sekaligus prediktor langsung perilaku asimptotik sistem linier planar (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan letak titik (τ, Δ). 2) Sebutkan nasib limit normanya saat t → ∞. 3) Taksir τ_w = 2/|τ| jika akar kompleks di kuadran II.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk titik (-4, 13), akar kompleks memiliki Re(λ) = -2 sehingga τ_w = 0,5 s dan menuju nol dalam t_s(2%) ≈ 1,956 s. Untuk titik (0, 16), periode osilasi T = 2π/4 = 1,571 s dan tidak menuju nol. Latihan: prediksi perilaku jauh untuk titik (-6, 9) dan (-2, -8).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup trajektori tertutup limit cycle pada sistem nonlinear.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Pembahasan lengkap dan verifikasi silang akar). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 15: Soal cerita sistem kendali sederhana dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita sistem kendali sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah fisik sederhana seperti pengendali suhu, kecepatan motor DC, dan suspensi kendaraan ke dalam model sistem linier untuk diuji kestabilan dan waktu responsnya.</p>

  <details>
  <summary><h3>A. Membaca model fisik kendali umpan balik proporsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah diagram blok atau deskripsi fisis sistem orde dua/tiga menjadi persamaan keadaan X' = AX + Bu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan variabel keadaan yang bermakna fisis (mis. posisi, kecepatan, galat integral).</li>
    <li>Memasukkan penguatan proporsional K_p dan redaman K_d ke entri matriks A.</li>
    <li>Memeriksa konsistensi satuan antar suku persamaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model ruang keadaan X' = AX + Bu merangkum dinamika plant dan pengendali umpan balik linier dalam satu matriks lup tertutup A_cl (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan vektor keadaan X. 2) Tulis persamaan turunan orde satu. 3) Masukkan hukum kendali u = -KX untuk memperoleh matriks lup tertutup A_cl = A - BK.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah motor beban inersia J = 1 kg·m², redaman b = 2 N·m·s/rad dikendalikan oleh u = -K_p θ - K_d θ'. Persamaan menjadi θ'' + (2 + K_d)θ' + K_p θ = 0, sehingga A_cl = [[0, 1], [-K_p, -(2 + K_d)]]. Latihan: susun matriks A_cl untuk sistem suspensi dengan m = 2, b = 4, k = 10 dan gaya kendali u = -K_p x.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi parameter sistem dari data sinyal lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 14: Latihan kriteria jejak determinan. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Menguji kestabilan lup tertutup dengan Routh dan eigen) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Menguji kestabilan lup tertutup dengan Routh dan eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria (τ, Δ) atau Routh-Hurwitz pada matriks lup tertutup A_cl untuk menentukan batas penguatan aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji kendali PI pada plant orde satu dan orde dua.</li>
    <li>Menemukan penguatan kritis K_max sebelum sistem mulai berosilasi tanpa redam.</li>
    <li>Memeriksa adanya galat tunak nol untuk masukan tangga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kendali proporsional-integral (PI) menaikkan orde polinomial karakteristik sehingga stabilitasnya wajib diuji ulang dengan Routh-Hurwitz (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Turunkan p_cl(λ) = det(λI - A_cl). 2) Terapkan syarat kestabilan (τ-Δ atau Routh). 3) Catat rentang penguatan aman K_p, K_i, K_d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plant orde dua G(s) = 1/(s² + 3s + 2) dengan pengendali integral murni K_i/s, polinomial lup tertutup menjadi λ³ + 3λ² + 2λ + K_i = 0. Syarat Routh: K_i > 0 dan 3×2 > K_i ⇒ 0 < K_i < 6. Latihan: cari batas K_i untuk plant 1/(s² + 4s + 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek saturasi aktuator dan anti-windup integral tidak dikaji di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Membaca model fisik kendali umpan balik proporsional). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan kelayakan rancangan pengendali) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kelayakan rancangan pengendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah suatu pilihan penguatan memenuhi batas keamanan stabilitas sekaligus target kecepatan pemantapan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan K_operasi terhadap K_kritis untuk menghitung rasio keamanan.</li>
    <li>Mengecek waktu pemantapan t_s(2%) dan rasio redaman ζ.</li>
    <li>Memberikan rekomendasi menaikkan atau menurunkan penguatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan operasional yang baik selalu menjaga jarak yang memadai dari batas kritis K_max agar tahan terhadap perubahan beban (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi K operasional ke p_cl(λ). 2) Hitung s(A_cl), ζ, dan t_s(2%). 3) Nyatakan layak atau perlu disetel ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem motor J=1, b=2 dengan K_p = 9 dan K_d = 2, diperoleh λ² + 4λ + 9 = 0 ⇒ λ = -2 ± √5i. Maka s = -2, t_s(2%) = 1,956 s, dan ζ = 2/3 = 0,667 (cukup tenang dan cepat). Latihan: uji kelayakan jika K_p = 25 dan K_d = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji robustness H-infinity atau LQG.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Menguji kestabilan lup tertutup dengan Routh dan eigen). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Memeriksa respons terhadap gangguan beban konstan) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa respons terhadap gangguan beban konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai keadaan tunak dan membuktikan hilangnya galat akibat penambahan suku integral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan galat tunak kendali P vs kendali PI.</li>
    <li>Menggunakan rumus X_ss = -A_cl⁻¹ B u_gangguan.</li>
    <li>Memastikan stabilitas terpenuhi sebelum memakai rumus X_ss.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem lup tertutup stabil dengan masukan tangga konstan d, pergeseran titik tunak berbanding terbalik terhadap penguatan lup (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan s(A_cl) negatif. 2) Set X' = 0 dan selesaikan A_cl X_ss = -d. 3) Hitung galat tunak terhadap target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem pemanas T' + 0,5T = K_p(T_ref - T) + d dengan T_ref = 10, K_p = 2, d = 1: T' + 2,5T = 21 ⇒ T_ss = 21/2,5 = 8,4 (galat tunak 1,6). Jika K_p dinaikkan menjadi 9,5, T_ss = 96/10 = 9,6 (galat turun menjadi 0,4). Latihan: hitung T_ss jika T_ref = 20, K_p = 4, d = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis derau frekuensi tinggi dari sensor.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan kelayakan rancangan pengendali). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Mencatat hasil pengujian model kendali) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil pengujian model kendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter plant, hukum kendali, rentang penguatan aman, metrik waktu, dan galat tunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format ringkasan satu halaman untuk setiap soal cerita.</li>
    <li>Menyatukan data satuan SI pada setiap angka.</li>
    <li>Menandai asumsi linierisasi di sekitar titik kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan pengujian kendali memuat batas stabilitas K, lokasi kutub dominan, t_s(2%), dan galat tunak e_ss (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis kembali model dan satuan. 2) Catat rentang aman K. 3) Dokumentasikan s(A_cl), ζ, t_s, dan e_ss untuk konfigurasi terpilih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ringkasan sistem pemanas (K_p = 9,5): kutub λ = -10, τ_w = 0,1 s, t_s(2%) = 0,391 s, galat tunak e_ss = 0,4°C pada gangguan d = 1. Latihan: susun catatan serupa untuk suspensi kendaraan pada subbab A.</p>

  <h4>Batas Cakupan</h4>
  <p>Laporan desain perangkat keras mikrokontroler berada di luar ruang lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Memeriksa respons terhadap gangguan beban konstan). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 16: Menaksir waktu redam dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir waktu redam</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat waktu redam tanpa harus menyelesaikan seluruh persamaan secara panjang, lengkap dengan pemeriksaan kewajaran angka terhadap parameter fisis sistem.</p>

  <details>
  <summary><h3>A. Contoh pembanding taksiran waktu redam 2% dan 5%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan taksiran kasar τ_w = 1/|α| dan aturan 3τ_w / 4τ_w terhadap nilai eksak beberapa sistem uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan rumus cepat t_s(5%) ≈ 3/|α| dan t_s(2%) ≈ 4/|α|.</li>
    <li>Menghitung galat relatif pendekatan terhadap ln(20)/|α| dan ln(50)/|α|.</li>
    <li>Membandingkan sistem teredam lemah vs kuat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis 4/|α| untuk pita 2% bersumber dari nilai ln(50) ≈ 3,912 sehingga selalu sedikit konservatif sebesar +2,25% (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekstrak α dari mode dominan. 2) Hitung taksiran 4/|α|. 3) Bandingkan dengan eksak 3,912/|α|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk α = -0,4: taksiran 4/0,4 = 10,0 s, eksak 3,912/0,4 = 9,78 s (selisih 0,22 s). Untuk pita 5%: taksiran 3/0,4 = 7,50 s, eksak 2,996/0,4 = 7,49 s (selisih 0,01 s). Latihan: hitung taksiran dan nilai eksak 2% serta 5% untuk α = -1,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran waktu redam untuk sistem dengan pengaruh nol (zeros) dekat titik asal dibahas di teori kendali lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 15: Soal cerita sistem kendali sederhana. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa kewajaran taksiran dari ukuran fisis) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran taksiran dari ukuran fisis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan hitung koma desimal atau satuan dengan membandingkan τ_w terhadap skala energi/redaman fisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan τ_w = 2m/c untuk osilator massa-pegas teredam lemah.</li>
    <li>Hubungan τ_w = RC untuk rangkaian RC dan L/R untuk rangkaian RL.</li>
    <li>Uji kewajaran ekstrem saat redaman mendekati nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada osilator massa-pegas m x'' + c x' + k x = 0 kurang teredam, bagian real eigen adalah α = -c/(2m) sehingga konstanta waktu peluruhan tepat τ_w = 2m/c (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung τ_w dari konstanta fisik (2m/c, RC, atau L/R). 2) Bandingkan dengan hasil perhitungan eigen. 3) Cek batas fisik bila c → 0 maka τ_w → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Massa m = 2 kg dengan peredam c = 0,8 N·s/m dan pegas k = 50 N/m memiliki α = -0,8/4 = -0,2 s⁻¹, sehingga τ_w = 5 s dan t_s(2%) ≈ 20 s. Bila perhitungan eigen memberi τ_w = 0,5 s, langsung terdeteksi salah faktor 10. Latihan: cek kewajaran τ_w untuk m = 0,5 kg, c = 2 N·s/m, k = 18 N/m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan redaman gesekan kering Coulomb.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh pembanding taksiran waktu redam 2% dan 5%). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan kapan osilasi dapat diabaikan atau dominan) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kapan osilasi dapat diabaikan atau dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir jumlah siklus osilasi N yang terlihat sebelum amplitudo meluruh ke bawah 2% dari nilai awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus jumlah siklus sebelum tenang: N ≈ t_s(2%) / T = 4ω_d / (2π|α|) ≈ 0,637·ω_d/|α|.</li>
    <li>Mengapa sistem dengan ζ ≥ 0,7 nyaris selesai dalam satu siklus.</li>
    <li>Kasus ζ = 0,05 yang berosilasi lebih dari 12 kali sebelum mereda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi osilasi teredam adalah ω_d = ω₀·sqrt(1 - ζ²) dengan periode T_d = 2π/ω_d (Boyce, DiPrima, & Meade, 2017). Banyaknya osilasi tampak selama t_s(2%) ≈ 4/(ζω₀) sebanding dengan sqrt(1-ζ²)/ζ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung α = -ζω₀ dan ω_d. 2) Hitung T_d = 2π/ω_d. 3) Hitung N = t_s(2%) / T_d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ζ = 0,1 dan ω₀ = 10 rad/s: α = -1, ω_d ≈ 9,95 rad/s, T_d ≈ 0,631 s, t_s(2%) ≈ 3,912 s, sehingga N ≈ 6,2 siklus. Untuk ζ = 0,7: t_s(2%) ≈ 0,559 s, T_d ≈ 0,880 s, sehingga N ≈ 0,64 siklus (sangat tenang). Latihan: hitung jumlah siklus N untuk ζ = 0,2 dan ω₀ = 5 rad/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran dekremen logaritmik eksperimen hanya disinggung secara singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa kewajaran taksiran dari ukuran fisis). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil taksiran dan batas ketidakpastiannya) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil taksiran dan batas ketidakpastiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan estimasi rentang waktu redam dengan memperhitungkan faktor lonjakan awal M pada matriks non-normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat nilai dasar 4/|α| sekaligus batas atas konservatif ln(M/0,02)/|α|.</li>
    <li>Menyertakan keterangan apabila ada mode kedua yang berdekatan dengan mode dominan.</li>
    <li>Menulis angka akhir dalam pembulatan yang wajar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem berkoefisien dua akar kembar atau sangat dekat, faktor polinomial t meningkatkan waktu pemantapan nyata dibanding sistem orde satu sederhana (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung taksiran standar 4/|α|. 2) Jika akar kembar atau non-normal dengan faktor M, hitung batas aman tambahan. 3) Laporkan rentang [t_min, t_max].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem teredam kritis x'' + 2x' + x = 0 (λ = -1 kembar), solusi x(t) = (1 + t)e^(-t) memenuhi (1+t)e^(-t) = 0,02 sekitar t ≈ 5,83 s, jauh lebih lama dari 4/|α| = 4 s. Latihan: cek nilai (1 + t)e^(-t) pada t = 4, 5, dan 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis ketidakpastian statistik berbasis Monte Carlo.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan kapan osilasi dapat diabaikan atau dominan). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Latihan memeriksa tanda bagian real dari taksiran cepat) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa tanda bagian real dari taksiran cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi sistem yang tidak memiliki waktu redam terhingga karena α ≥ 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menolak permintaan menghitung t_s bila sistem marginal atau tak stabil.</li>
    <li>Mengenali redaman negatif dari tanda koefisien c < 0.</li>
    <li>Mencatat peringatan segera apabila τ_w bernilai negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu peluruhan hanya bermakna fisik positif apabila bagian real mode dominan tegas negatif (α negatif) (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek tanda α sebelum membagi 4/|α|. 2) Jika α ≥ 0, tulis 'tidak terdefinisi (sistem tidak stabil asimptotik)'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga model: (i) x'' + 0,5x' + 9x = 0 → α = -0,25, t_s(2%) ≈ 16 s; (ii) x'' + 9x = 0 → α = 0, tidak terdefinisi (osilasi abadi); (iii) x'' - 0,5x' + 9x = 0 → α = +0,25, tidak terdefinisi (tumbuh eksponensial). Latihan: uji x'' + 4x' + 4x = 0 dan x'' + 0x' + 16x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengamatan waktu penggandaan sistem tak stabil berada di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil taksiran dan batas ketidakpastiannya). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (F. Memeriksa perilaku jauh pada sistem redaman sangat kecil) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa perilaku jauh pada sistem redaman sangat kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi berapa lama sistem nyaris tanpa redaman bertahan di atas ambang 10% atau 1% dari amplitudo awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung t_10% = ln(10)/|α| ≈ 2,303/|α| dan t_1% = ln(100)/|α| ≈ 4,605/|α|.</li>
    <li>Menjelaskan mengapa sistem dengan ζ = 0,01 tampak seperti pusat pada pengamatan singkat.</li>
    <li>Membandingkan durasi pengamatan T_obs dengan konstanta waktu τ_w.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat τ_w jauh lebih besar dari durasi pengamatan T_obs, penurunan amplitudo e^(-T_obs/τ_w) nyaris tak terlihat sehingga secara praktis menyerupai gerak harmonik murni (Hirsch, Smale, & Devaney, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio T_obs / τ_w. 2) Evaluasi e^(-T_obs/τ_w). 3) Tentukan waktu tunggu t_10% dan t_1%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bandul dengan α = -0,02 s⁻¹ (τ_w = 50 s), setelah T_obs = 5 s amplitudo masih e^(-0,1) = 90,5% dari awal. Untuk turun ke 10% butuh 2,303/0,02 = 115,1 s; ke 1% butuh 4,605/0,02 = 230,3 s. Latihan: hitung sisa amplitudo setelah 10 s dan waktu menuju 5% untuk α = -0,05 s⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan gesekan udara kuadratik nonlinear.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (E. Latihan memeriksa tanda bagian real dari taksiran cepat). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 17: Kestabilan dan rancangan parameter dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kestabilan dan rancangan parameter</h2></summary>

<p><strong>Catatan:</strong> Bab ini membalik masalah analisis menjadi masalah sintesis: memilih parameter sistem (koefisien redaman, kekakuan, atau penguatan kendali) agar sistem linier memenuhi batas stabilitas dan kecepatan respons yang ditentukan.</p>

  <details>
  <summary><h3>A. Contoh penempatan kutub sederhana pada orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan parameter pegas dan redaman (k, c) agar persamaan λ² + cλ + k = 0 memiliki kutub tepat di lokasi target.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus langsung dari target ζ dan ω₀: c = 2ζω₀ dan k = ω₀².</li>
    <li>Penentuan c dan k dari target waktu pemantapan t_s(2%) dan frekuensi osilasi.</li>
    <li>Verifikasi bahwa nilai parameter bernilai positif secara fisis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem orde dua monik λ² + a₁λ + a₀ = 0, setiap pasangan target kutub di belahan kiri menentukan secara tunggal parameter a₁ = -(λ₁ + λ₂) dan a₀ = λ₁λ₂ (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terjemahkan target t_s(2%) menjadi α = -4/t_s. 2) Tentukan pasangan kutub λ = α ± iω_d. 3) Hitung a₁ = -2α dan a₀ = α² + ω_d².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target: t_s(2%) ≤ 2 s dan ω_d = 3 rad/s. Pilih α = -2, sehingga kutub target λ = -2 ± 3i. Diperoleh a₁ = 4 dan a₀ = 4 + 9 = 13. Cek: t_s eksak = 3,912/2 = 1,956 s ≤ 2 s dan ζ = 2/√13 ≈ 0,555. Latihan: cari (a₁, a₀) untuk target t_s(2%) ≤ 1 s dan ζ = 0,707.</p>

  <h4>Batas Cakupan</h4>
  <p>Formula Ackermann untuk penempatan kutub orde tinggi tidak diturunkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 16: Menaksir waktu redam. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Memeriksa daerah aman dua parameter pada bidang (a, b)) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa daerah aman dua parameter pada bidang (a, b)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar secara aljabar irisan daerah stabilitas asimptotik dalam ruang dua parameter bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan seluruh pertidaksamaan Routh sebagai garis/kurva di bidang parameter.</li>
    <li>Mencari titik sudut daerah aman pada sistem orde tiga.</li>
    <li>Memastikan kendala fisik parameter positif ikut dimasukkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daerah stabilitas dua parameter didefinisikan oleh irisan seluruh pertidaksamaan kolom pertama tabel Routh bersama syarat fisik batas perangkat (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun tabel Routh dalam fungsi dua parameter (a, b). 2) Tuliskan tiap syarat positif. 3) Sederhanakan irisan menjadi batas b sebagai fungsi a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ³ + aλ² + bλ + 6 = 0 dengan a > 0, b > 0: syarat Routh tunggal adalah ab > 6, yakni daerah di atas hiperbola b = 6/a di kuadran I. Jika spesifikasi menuntut margin Re(λ) < -1, pergeseran λ = s - 1 (ekuivalen dengan s = λ + 1) menghasilkan batas baru yang jauh lebih ketat. Latihan: tentukan syarat (a, b) agar λ³ + 4λ² + aλ + b = 0 stabil asimptotik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi konveks LMI (Linear Matrix Inequalities).</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Contoh penempatan kutub sederhana pada orde dua). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Menyimpulkan pilihan parameter dengan margin aman) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan pilihan parameter dengan margin aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih titik kerja di bagian dalam daerah stabil, bukan tepat di tepi batas kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa titik di dekat garis batas rentan gagal akibat toleransi manufaktur ±10%.</li>
    <li>Memeriksa empat sudut kotak toleransi (a ± Δa, b ± Δb).</li>
    <li>Memprioritaskan keseimbangan kecepatan dan keterbatasan daya aktuator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji sudut toleransi memeriksa stabilitas pada nilai ekstrem rentang variasi parameter untuk menjamin keamanan rancangan (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih kandidat tengah (a₀, b₀) dalam daerah stabil. 2) Uji titik sudut ekstrem ±10%. 3) Terima rancangan hanya jika semua titik sudut stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada syarat ab > 6 dengan toleransi ±10%, kandidat (a₀, b₀) = (2, 3,5) memiliki ab = 7 > 6, tetapi di sudut bawah (1,8, 3,15) hasil kali menjadi 5,67 < 6 (gagal!). Naikkan menjadi (2,5, 3,5): sudut bawah (2,25, 3,15) memberi 7,09 > 6 (lulus!). Latihan: uji toleransi ±10% untuk kandidat (3, 3) pada syarat ab > 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis stokastik toleransi produksi berada di luar ruang lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Memeriksa daerah aman dua parameter pada bidang (a, b)). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Mencatat hasil sintesis parameter dan uji verifikasi) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil sintesis parameter dan uji verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan paket keputusan parameter final lengkap dengan bukti stabilitas dan metrik respons.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat nilai nominal, rentang toleransi, nilai eigen nominal, dan margin σ_m.</li>
    <li>Menyertakan bukti uji Routh pada kasus terburuk.</li>
    <li>Menjelaskan alasan membuang kandidat lain.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi rancangan parameter yang lengkap memudahkan audit ulang apabila spesifikasi sistem berubah di kemudian hari (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis spesifikasi awal. 2) Sajikan tabel kandidat dan sudut toleransi. 3) Verifikasi ulang eigen final.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kandidat terpilih (a=2,5, b=3,5) pada λ³ + aλ² + bλ + 6 = 0 memberi ab = 8,75 > 6; pada toleransi -10% (2,25, 3,15) tetap aman (7,09 > 6). Nilai eigen nominal dapat diverifikasi dengan mudah. Latihan: buat catatan sintesis untuk λ³ + 5λ² + aλ + 10 dengan target ab > 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Skematik implementasi rangkaian analog penguat operasional tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Menyimpulkan pilihan parameter dengan margin aman). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Memeriksa perilaku jauh akibat pilihan parameter akhir) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa perilaku jauh akibat pilihan parameter akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan bahwa parameter yang terpilih benar-benar menghasilkan peluruhan cepat dan bebas osilasi liar saat t besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan perilaku jauh nominal terhadap kasus terburuk toleransi -10%.</li>
    <li>Memastikan tidak ada mode lambat tersembunyi yang mendekati sumbu imajiner.</li>
    <li>Mengecek besar sinyal tunak untuk masukan tangga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi perilaku jauh menjamin bahwa rancangan nominal tetap berkinerja memadai bahkan pada kondisi batas toleransi komponen (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung s(A) nominal dan kasus terburuk. 2) Bandingkan t_s(2%) kedua kondisi. 3) Pastikan keduanya berada di bawah target maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem orde dua dengan target λ = -2 ± 3i, penurunan redaman 10% mengubah a₁ dari 4 menjadi 3,6, sehingga α menjadi -1,8 dan t_s(2%) naik dari 1,956 s menjadi 2,173 s (+11,1%). Bila batas tegas adalah 2 s, α nominal perlu digeser ke -2,3. Latihan: hitung t_s(2%) kasus terburuk bila ω₀ tetap dan ζ turun 10% dari 0,8.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji kelelahan komponen jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Mencatat hasil sintesis parameter dan uji verifikasi). Ke depan, hasil analisis ini dipakai langsung pada pembuka Bab 18: Kajian kasus penyetelan parameter sistem dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penyetelan parameter sistem</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh perangkat analisis buku dalam satu kajian kasus terpadu: membaca data sistem, menguji kestabilan, memilih penyetelan parameter terbaik, memverifikasi perilaku jauh, dan menyusun laporan akhir.</p>

  <details>
  <summary><h3>A. Membaca data spesifikasi sistem orde tiga berparameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak model linier, batasan fisik aktuator, dan target kinerja dari narasi kajian kasus lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis ulang persamaan keadaan dan polinomial karakteristik p(λ).</li>
    <li>Mencatat batas atas/bawah penguatan K dan redaman tambahan d.</li>
    <li>Menetapkan kriteria lulus eksplisit: stabilitas asimptotik, t_s(2%), dan margin σ_m.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama kajian kasus adalah membekukan asumsi model linier, satuan besaran, dan batas spesifikasi lulus/gagal (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi variabel keadaan dan parameter penyetelan. 2) Tulis p(λ) dalam bentuk monik. 3) Buat daftar seluruh kendala desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kajian kasus: sistem penggerak presisi dimodelkan oleh p(λ) = λ³ + (4 + d)λ² + (5 + 2d)λ + K dengan batas fisik 0 ≤ d ≤ 4 dan 0 < K ≤ 30. Target: stabil asimptotik dengan margin σ_m ≥ 0,5 (yakni seluruh Re(λ) < -0,5) dan tahan variasi K sebesar ±10%. Latihan: identifikasi seluruh koefisien p(λ) saat d = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Data pengukuran sensor lapangan mentah diasumsikan sudah terkalibrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada penutup Bab 17: Kestabilan dan rancangan parameter. Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (B. Menganalisis daerah stabilitas dan margin σ_m = 0,5) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>B. Menganalisis daerah stabilitas dan margin σ_m = 0,5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan uji Routh standar serta uji pergeseran λ = s - 0,5 (ekuivalen dengan s = λ + 0,5) untuk memperoleh daerah kerja yang sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung batas stabilitas dasar K < (4 + d)(5 + 2d).</li>
    <li>Melakukan substitusi λ = s - 0,5 untuk memperoleh polinomial geser q(s).</li>
    <li>Mengecek apakah syarat q(s) mempersempit batas atas K secara signifikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian pergeseran λ = s - σ menghasilkan polinomial baru yang menguji langsung keterpenuhan syarat absis spektral s(A) kurang dari -σ (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung batas dasar untuk d = 0, 2, dan 4. 2) Substitusi λ = s - 0,5 ke p(λ). 3) Terapkan syarat Routh pada q(s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 0: batas dasar 0 < K < 20. Untuk d = 2: p(λ) = λ³ + 6λ² + 9λ + K, batas dasar 0 < K < 54. Dengan pergeseran λ = s - 0,5 pada d = 2: q(s) = (s-0,5)³ + 6(s-0,5)² + 9(s-0,5) + K = s³ + 4,5s² + 3,75s + (K - 3,125). Syarat q(s): K > 3,125 dan 4,5×3,75 > K - 3,125 ⇒ K < 20,0. Latihan: turunkan q(s) untuk d = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis berbasis grafik tempat kedudukan akar kompleks tidak digunakan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (A. Membaca data spesifikasi sistem orde tiga berparameter). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (C. Memutuskan titik penyetelan parameter terbaik) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>C. Memutuskan titik penyetelan parameter terbaik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih pasangan (d*, K*) yang memaksimalkan ketahanan terhadap variasi ±10% sekaligus menjaga daya kendali tetap rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan tiga titik kandidat pada d = 0, d = 2, dan d = 4.</li>
    <li>Menguji variasi K sebesar ±10% terhadap batas aman q(s).</li>
    <li>Menilai keseimbangan antara penguatan K besar (galat tunak kecil) dan risiko osilasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan penyetelan akhir memilih nilai parameter yang memberi margin paling lapang terhadap semua batas kendala sekaligus (Ogata, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun kandidat (d, K). 2) Uji toleransi ±10% pada K. 3) Pilih kandidat dengan ruang aman terbesar dan biaya redaman wajar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 2, batas aman σ_m = 0,5 adalah 3,125 < K < 20,0. Memilih K* = 10 memberi rentang ±10% yaitu [9, 11], sangat jauh dari kedua batas kritis (jarak bawah 5,875; jarak atas 9,0). Sebagai pembanding, K = 19 gagal saat naik +10% (20,9 > 20,0). Latihan: uji kelayakan kandidat (d = 2, K = 15) terhadap toleransi ±10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi numerik nonlinear otomatis berada di luar bahasan bab penutup.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (B. Menganalisis daerah stabilitas dan margin σ_m = 0,5). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (D. Menyimpulkan hasil verifikasi perilaku jauh) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan hasil verifikasi perilaku jauh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengecek langsung bahwa titik terpilih (d* = 2, K* = 10) memenuhi seluruh kriteria stabilitas dan waktu pemantapan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memverifikasi bahwa p(λ) = λ³ + 6λ² + 9λ + 10 memiliki seluruh Re(λ) < -0,5.</li>
    <li>Menghitung selisih Routh nominal dan tergeser.</li>
    <li>Memperkirakan batas atas waktu pemantapan t_s(2%) ≤ 4/0,5 = 8 s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi akhir menutup lingkaran antara analisis teoretis, uji pergeseran margin, dan proyeksi waktu pemantapan nyata (Boyce, DiPrima, & Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung selisih Routh p(λ) pada (2, 10). 2) Hitung selisih Routh q(s) untuk K = 9, 10, dan 11. 3) Nyatakan jaminan t_s(2%) ≤ 4/σ_m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (d=2, K=10): batas dasar 6×9 - 10 = 44 > 0 (sangat aman). Pada q(s): konstanta K - 3,125 = 6,875 > 0 dan 4,5×3,75 - 6,875 = 16,875 - 6,875 = 10,0 > 0 (margin 0,5 terpenuhi). Bahkan pada K = 11, selisih Routh tergeser masih 9,0 > 0. Waktu pemantapan dijamin t_s(2%) < 8 s. Latihan: cek nilai p(-0,5) untuk K = 10 dan pastikan bernilai positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian simulasi perangkat keras dalam lingkaran (HIL) bukan cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (C. Memutuskan titik penyetelan parameter terbaik). Ke depan, hasil analisis ini dipakai langsung pada subbab berikutnya (E. Mencatat hasil kajian kasus sebagai laporan penutup) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil kajian kasus sebagai laporan penutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan eksekutif satu halaman yang merangkum seluruh perjalanan buku menuju keputusan penyetelan parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatukan tabel perbandingan kandidat, keputusan final, dan verifikasi margin.</li>
    <li>Menghubungkan kompetensi Buku 21 menuju Buku 23 (stabilitas nonlinear dan Lyapunov).</li>
    <li>Menutup dengan daftar periksa audit mandiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan akhir sistem linier menautkan model, kriteria kestabilan, batas toleransi, dan prediksi perilaku jauh dalam satu dokumen utuh (Perko, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis tujuan dan parameter terpilih (d*=2, K*=10). 2) Cantumkan bukti margin dan rentang toleransi. 3) Berikan rekomendasi tindak lanjut untuk menguji efek nonlinearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan penutup: sistem penggerak presisi pada d* = 2 dan K* = 10 lulus uji kestabilan asimptotik, margin spektral σ_m > 0,5, toleransi variasi K ±10%, dan jaminan t_s(2%) < 8 s. Rekomendasi lanjutan: evaluasi apakah saturasi torsi memicu osilasi pada model nonlinear (lihat Buku 23). Latihan: susun satu paragraf laporan akhir untuk kasus alternatif d* = 2, K* = 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup seri sistem linier Buku 21; topik kestabilan nonlinear dan Lyapunov dimulai pada kelompok 06.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini bertumpu pada subbab sebelumnya (D. Menyimpulkan hasil verifikasi perilaku jauh). Ke depan, hasil analisis ini dipakai langsung pada jembatan ke stabilitas sistem nonlinear dan metode Lyapunov (Buku 23) dalam rangkaian kajian stabilitas sistem linier Buku 21.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). Wiley. ISBN 978-1-119-16978-9.</li>
  <li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2012). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (3rd ed.). Academic Press / Elsevier. ISBN 978-0-12-382010-5.</li>
  <li>Ogata, K. (2010). <em>Modern Control Engineering</em> (5th ed.). Prentice Hall. ISBN 978-0-13-615673-4.</li>
  <li>Perko, L. (2001). <em>Differential Equations and Dynamical Systems</em> (3rd ed.). Springer. ISBN 978-0-387-95116-4.</li>
</ul>
