<h1>Teori Fungsi Green untuk Persamaan Linier</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> fungsi Green untuk persamaan diferensial linier orde dua dan orde tinggi — konstruksi dari pasangan solusi homogen, syarat sambung titik sumber, syarat batas Dirichlet, Neumann termodifikasi, campuran, sifat simetri, ekspansi spektral, perbandingan dengan variasi parameter, tafsiran fisis, latihan bertahap, serta kajian kasus balok dan pelat satu dimensi; teori nilai batas umum menjadi milik Buku 28, teori Sturm-Liouville penuh menjadi milik Buku 30, transformasi Laplace untuk masalah nilai awal menjadi milik rumpun 04, dan perluasan PDE dua/tiga dimensi dimulai pada rumpun 08 (Buku 32).</p>

<details>
<summary><h2>Bab 1: Gagasan fungsi Green</h2></summary>

<p><em>Konteks bab:</em> Bab 1 membahas <strong>Gagasan fungsi Green</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Motivasi Respons Satuan pada Masalah Nilai Batas</h3></summary>

  <p><strong>Catatan:</strong> Bab pembuka menjembatani teori Sturm-Liouville pada Buku 30 menuju representasi integral solusi menggunakan kernel respons impuls.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa respons sistem linier terhadap gaya terpusat satuan dapat membentuk solusi untuk sembarang gaya kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep superposisi gaya; analogi kawat tegang dengan beban titik; perbedaan solusi partikular tunggal dan operator invers integral; kaitan dengan Buku 30.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator diferensial linier L[u] = -(p(x)u')' + q(x)u; beban impuls δ(x − ξ); fungsi Green G(x, ξ) sebagai solusi L_x[G(x, ξ)] = δ(x − ξ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang gaya kontinu f(x) = ∫_a^b f(ξ)δ(x − ξ) dξ; manfaatkan kelinieran L untuk memperoleh u(x) = ∫_a^b G(x, ξ)f(ξ) dξ; verifikasi syarat batas homogen pada kedua ujung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat satuan [0, 1] dengan ujung terikat u(0) = u(1) = 0 ditarik beban satuan di ξ = 0,5 membentuk segitiga dengan puncak G(0,5; 0,5) = 0,25. Latihan: hitung puncak defleksi bila beban satuan dipindah ke ξ = 0,2 (hasil 0,16) dan interpretasikan luas segitiga di bawah G.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas gagasan dasar dan kerangka superposisi satu dimensi; pembuktian konstruksi formal dibahas di Bab 2–3 dan perluasan PDE dibahas di cabang 08.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep operator swa-adjoin dari Buku 30 (Teori Sturm-Liouville) dan menjadi fondasi seluruh Bab 2–18 Buku 31. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi Green bergantung pada suku sumber f(x), padahal G(x, ξ) hanya ditentukan oleh operator L, domain [a, b], dan syarat batas homogen.</p>

  </details>

  <details>
  <summary><h3>B. Delta Dirac sebagai Model Beban Titik Ideal</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan intuisi distribusi delta Dirac yang ringkas tanpa menuntut teori distribusi Schwartz tingkat pascasarjana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sifat penyaringan (sifting) delta Dirac dan aproksimasi barisan fungsi lonceng secara benar pada integral.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan aproksimasi delta (kotak dan Gaussian); sifat penyaringan ∫ φ(ξ)δ(x − ξ) dξ = φ(x); keterkaitan dengan fungsi tangga Heaviside H(x − ξ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tangga H(x − ξ) bernilai 0 untuk x < ξ dan 1 untuk x > ξ; turunan distributif H'(x − ξ) = δ(x − ξ); ∫_a^b δ(x − ξ) dx = 1 untuk a < ξ < b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi integral bertanda delta dengan memeriksa apakah titik sumber ξ berada di dalam interval integrasi (a, b); gunakan integrasi parsial untuk mendefinisikan turunan δ secara lemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk aproksimasi kotak δ_ε(x − 0,5) = 1/(2ε) pada [0,5−ε, 0,5+ε] dengan ε = 0,05, tinggi kotak adalah 10 dan luasnya 1; integral ∫_0^1 (3x + 1)δ(x − 0,5) dx = 2,5. Latihan: hitung ∫_0^1 x² δ(x − 0,4) dx dan ∫_0^0,3 x² δ(x − 0,4) dx.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan operasional untuk ODE orde dua dan empat; tidak membahas ruang distribusi tempered S'(ℝ^n) atau transformasi Fourier distribusi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan langsung pada syarat loncatan turunan di Bab 3 dan tafsiran fisis di Bab 11. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai δ(x − ξ) sebagai fungsi biasa bernilai tak hingga di x = ξ sehingga keliru saat mengevaluasi integral di luar interval [a, b].</p>

  </details>

  <details>
  <summary><h3>C. Dari Sistem Aljabar Linier ke Operator Integral</h3></summary>

  <p><strong>Catatan:</strong> Menarik analogi langsung antara invers matriks A⁻¹ pada Ax = b dan kernel Green G(x, ξ) pada L[u] = f.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan fungsi Green sebagai versi kontinu dari entri matriks invers A⁻¹_{ij} yang menghubungkan input di titik ξ ke output di titik x.</p>

  <h4>Poin bahasan</h4>
  <p>Diskretisasi selang [a, b] dengan N titik; matriks tridiagonal beda hingga untuk -u'' = f; kolom ke-j matriks invers sebagai profil respons terhadap vektor basis e_j.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u_i ≈ Σ_j G_{ij} f_j Δξ; kondisi invertibilitas det(A) ≠ 0 setara dengan λ = 0 bukan nilai eigen operator L dengan syarat batas homogen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun sistem tridiagonal untuk N = 3 titik interior dengan h = 1/4: (-u_{i-1} + 2u_i - u_{i+1})/h² = f_i; inverskan matriks A untuk membandingkan kolom tengah dengan nilai eksak G(x_i, 0,5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk h = 0,25 dan beban satuan diskret di simpul tengah i = 2, solusi eksak memberikan u = [0,125; 0,25; 0,125] pada x = [0,25; 0,5; 0,75], tepat sama dengan irisan G(x, 0,5). Latihan: bentuk vektor kolom untuk beban satuan di x = 0,25 dan verifikasi kesimetrian G_{ij} = G_{ji}.</p>

  <h4>Batas Cakupan</h4>
  <p>Analogi diskret terbatas pada grid seragam untuk intuisi; tidak membahas analisis galat skema beda hingga atau metode elemen hingga (FEM).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat jembatan antara Buku 17 (formulasi matriks) dan konsep spektrum pada Bab 9. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor lebar langkah Δξ = h saat mengonversi matriks invers A⁻¹ menjadi hampiran nilai kontinu G(x_i, ξ_j).</p>

  </details>

  <details>
  <summary><h3>D. Operator Swa-Adjoin dan Bentuk Sturm-Liouville</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bentuk standar Sturm-Liouville sebagai latar alamiah tempat fungsi Green memiliki sifat simetri dan eksistensi yang rapi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persamaan linier orde dua umum a₂(x)u'' + a₁(x)u' + a₀(x)u = f(x) ke bentuk Sturm-Liouville sebelum mencari G.</p>

  <h4>Poin bahasan</h4>
  <p>Faktor pengali μ(x) = exp(∫(a₁/a₂) dx)/a₂(x); identitas Lagrange uL[v] − vL[u] = d/dx[p(uv' − vu')]; syarat p(x) > 0 pada [a, b].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(x) = exp(∫ a₁/a₂ dx), q(x) = (a₀/a₂)p(x) dengan tanda disesuaikan pada L[u] = -(p u')' + q u = f_SL(x), di mana f_SL(x) = -(p/a₂)f(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan persamaan dengan faktor integrasi μ(x); gabungkan suku turunan kedua dan pertama menjadi -(p(x)u')'; catat bahwa p(ξ) muncul pada kondisi loncatan turunan G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persamaan x²u'' + 2xu' − 2u = g(x) pada [1, 2] mempunyai a₁/a₂ = 2/x sehingga p(x) = x²; bentuk Sturm-Liouville menjadi -(x²u')' + 2u = -g(x). Latihan: ubah u'' + 3u' + 2u = h(x) ke bentuk Sturm-Liouville dan tentukan p(x) serta q(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan masalah reguler (p(x) > 0 dan kontinu pada [a, b]); kasus singular di tepi dibahas ringkas pada Bab 9 sebagai pengayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara eksplisit prasyarat Buku 30 ke seluruh konstruksi Bab 2–7. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak ikut mengalikan ruas kanan f(x) dengan faktor pengali yang sama saat mengonversi ke bentuk Sturm-Liouville sehingga skala solusi u(x) meleset.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria Eksistensi dan Alternatif Fredholm</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan fungsi Green klasik ada dan tunggal serta apa yang terjadi ketika λ = 0 menjadi nilai eigen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah masalah homogen L[u] = 0 dengan syarat batas homogen hanya memiliki solusi trivial sebelum mengonstruksi fungsi Green.</p>

  <h4>Poin bahasan</h4>
  <p>Alternatif Fredholm untuk masalah nilai batas linier; peran Wronskian dua solusi homogen; makna fisis resonansi statis atau modus gerak benda tegar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika L[u] = 0 bersyarat batas homogen hanya mempunyai solusi u ≡ 0, maka G(x, ξ) ada dan tunggal; jika mempunyai solusi tak trivial φ₀(x), maka f harus ortogonal terhadap φ₀: ∫_a^b f(x)φ₀(x) dx = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan L[u] = 0 dengan syarat batas homogen; terapkan syarat batas untuk membentuk determinan karakteristik; bila determinan ≠ 0 lanjutkan konstruksi G klasik, bila = 0 siapkan fungsi Green termodifikasi (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: -u'' = 0 dengan u(0) = u(1) = 0 menghasilkan u(x) = c₁x + c₂ = 0 (c₁ = c₂ = 0), sehingga G klasik ada. Sebaliknya, dengan syarat Neumann u'(0) = u'(1) = 0 diperoleh u(x) = c₂ ≠ 0 sehingga G klasik tidak ada. Latihan: uji eksistensi G klasik untuk -u'' = 0 dengan u(0) = 0, u'(1) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup operator swa-adjoin reguler; versi umum operator tak swa-adjoin pada ruang Banach tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk langsung menuju perbedaan fungsi Green Dirichlet (Bab 4) dan Neumann termodifikasi (Bab 5). Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus fungsi Green klasik pada masalah Neumann murni yang menghasilkan pembagian dengan nol pada konstanta Wronskian.</p>

  </details>

  <details>
  <summary><h3>F. Peta Jalan Buku dan Kaitan dengan Masalah Fisis</h3></summary>

  <p><strong>Catatan:</strong> Memberi panduan alur belajar 18 bab agar pembaca dapat menavigasi teori, tabel, latihan, dan studi kasus rekayasa secara terstruktur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi setiap bab buku ini dalam siklus perumusan model, konstruksi kernel, verifikasi sifat, dan penerapan numerik-fisis.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga jalur belajar: jalur teori (Bab 1–9), jalur komparasi &amp; interpretasi (Bab 10–13), serta jalur latihan &amp; kajian kasus (Bab 14–18).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai komputasi standar: model fisik → bentuk Sturm-Liouville → uji eksistensi → konstruksi G(x, ξ) → integrasi solusi → pengecekan batas dan simetri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jalur sesuai kebutuhan pembaca: pembaca rekayasa dapat mengutamakan Bab 1–6, 11–12, dan 16–18 sambil merujuk Bab 7–9 untuk pembuktian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menghitung lendutan batang sepanjang L = 4 m akibat beban terpusat, pembaca cukup menerapkan pola konstruksi Bab 2–3, syarat batas Bab 4, dan rumus orde empat Bab 8 pada studi kasus Bab 16. Latihan: susun daftar periksa 5 langkah sebelum mulai menghitung fungsi Green untuk soal baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab orientasi tanpa pembuktian teorema baru; seluruh detail teknis dijalankan pada bab-bab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menautkan keseluruhan alur ke Buku 30 (sebelum) serta Buku 32 (pengantar PDE). Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal tabel fungsi Green pada Bab 12 tanpa memahami syarat batas dan tanda operator yang mendasarinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Konstruksi dari solusi homogen</h2></summary>

<p><em>Konteks bab:</em> Bab 2 membahas <strong>Konstruksi dari solusi homogen</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Memilih Solusi Homogen Kiri u₁(x) dan Kanan u₂(x)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun bahan baku utama konstruksi fungsi Green berupa dua solusi bebas linier yang masing-masing memenuhi satu syarat batas ujung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun pasangan solusi homogen u₁(x) yang memenuhi syarat batas kiri x = a dan u₂(x) yang memenuhi syarat batas kanan x = b.</p>

  <h4>Poin bahasan</h4>
  <p>Kombinasi linier solusi umum L[u] = 0; syarat batas terpisah tipe Robin αu + βu' = 0; kebebasan linier sebagai prasyarat eksistensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u₁(x) memenuhi B_a[u₁] = 0 dan u₂(x) memenuhi B_b[u₂] = 0; ansatz potongan G(x, ξ) = A(ξ)u₁(x) untuk a ≤ x ≤ ξ dan B(ξ)u₂(x) untuk ξ ≤ x ≤ b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari dua solusi dasar φ₁, φ₂ dari L[u] = 0; bentuk u₁ = c₁φ₁ + c₂φ₂ agar B_a[u₁] = 0 dan u₂ = d₁φ₁ + d₂φ₂ agar B_b[u₂] = 0; pastikan keduanya tidak saling berkelipatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = 0 pada [0, 1] dengan u(0) = 0 dan u(1) = 0, solusi dasar adalah 1 dan x; diperoleh u₁(x) = x dan u₂(x) = 1 − x. Latihan: tentukan u₁(x) dan u₂(x) untuk -u'' + u = 0 pada [0, 1] dengan syarat u(0) = 0 dan u'(1) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat batas terpisah (separated boundary conditions); syarat batas periodik dibahas ringkas sebagai catatan perbandingan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan struktur potongan yang akan disambung pada Bab 3 menggunakan syarat kontinuitas dan loncatan turunan. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih u₁(x) dan u₂(x) yang keduanya memenuhi syarat batas kiri saja, atau menukar daerah berlaku x ≤ ξ dan x ≥ ξ.</p>

  </details>

  <details>
  <summary><h3>B. Peran Wronskian dan Identitas Abel</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa penyebut fungsi Green konstan di seluruh interval [a, b] ketika operator sudah berada dalam bentuk Sturm-Liouville.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Wronskian W(u₁, u₂)(x) dan membuktikan hasil kali p(x)W(x) bernilai konstan C.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi Wronskian orde dua; penurunan identitas Abel dari L[u₁] = 0 dan L[u₂] = 0; implikasi W(x) ≠ 0 terhadap ketunggalan G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>W(u₁, u₂)(x) = u₁(x)u₂'(x) − u₁'(x)u₂(x); identitas Abel: p(x)W(u₁, u₂)(x) = C (konstan tak nol jika u₁, u₂ bebas linier).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan p(u₁u₂' − u₁'u₂) terhadap x; substitusikan (pu₁')' = qu₁ dan (pu₂')' = qu₂ sehingga turunannya 0; evaluasi konstanta C di titik paling mudah (misalnya x = 0 atau x = a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = 0 dengan p(x) = 1, u₁(x) = x, dan u₂(x) = 1 − x, diperoleh W = x(−1) − 1(1 − x) = −1, sehingga C = pW = −1 di seluruh [0, 1]. Latihan: hitung p(x)W(x) untuk -(x²u')' = 0 dengan u₁(x) = 1 − 1/x dan u₂(x) = 1 pada [1, 2] (hasil konstan −1).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada interval tempat p(x) > 0 dan kontinu; identitas Abel orde tinggi diulas ringkas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan secara langsung untuk menentukan koefisien A(ξ) dan B(ξ) di Bab 2C dan memeriksa tanda di Bab 3. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira W(x) selalu konstan meskipun persamaan belum diubah ke bentuk Sturm-Liouville (melupakan faktor pengali p(x)).</p>

  </details>

  <details>
  <summary><h3>C. Rumus Tertutup Koefisien A(ξ) dan B(ξ)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus tertutup klasik G(x, ξ) dari sistem aljabar dua persamaan hasil syarat sambung di x = ξ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan rumus lengkap fungsi Green Sturm-Liouville orde dua dengan tanda yang tepat dan bebas kekeliruan.</p>

  <h4>Poin bahasan</h4>
  <p>Sistem linier untuk A(ξ) dan B(ξ) dari kontinuitas G dan loncatan G'; substitusi konstanta C = p(ξ)W(u₁, u₂)(ξ); bentuk kompak menggunakan x_< dan x_>.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan x_< = min(x, ξ) dan x_> = max(x, ξ), untuk L[u] = -(p u')' + q u: G(x, ξ) = −u₁(x_<)u₂(x_>) / [p(ξ)W(u₁, u₂)(ξ)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis A u₁(ξ) = B u₂(ξ) dan B u₂'(ξ) − A u₁'(ξ) = −1/p(ξ); selesaikan dengan aturan Cramer sehingga A = −u₂(ξ)/(pW) dan B = −u₁(ξ)/(pW); perhatikan tanda negatif untuk operator -(p u')' + q u.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = f(x) pada [0, 1], u₁ = x, u₂ = 1 − x, dan pW = −1, maka G(x, ξ) = −x_<(1 − x_>)/(−1) = x_<(1 − x_>). Uji nilai x = 0,25, ξ = 0,5: G = 0,25 × 0,5 = 0,125. Latihan: susun rumus tertutup G(x, ξ) untuk -u'' + u = f(x) dengan u(0) = u(1) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanda di depan rumus sangat bergantung pada konvensi tanda L[u] = −(pu')' + qu versus L[u] = +(pu')' − qu; konvensi harus selalu ditulis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus rujukan utama yang diterapkan pada Bab 4 (Dirichlet), Bab 6 (integrasi), dan Tabel Bab 12. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda karena memakai rumus untuk +(pu')' padahal persamaan yang dikerjakan berbentuk −(pu')'.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Penskalaan dan Normalisasi Solusi Homogen</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa mengalikan u₁ atau u₂ dengan konstanta tak nol tidak mengubah fungsi Green akhir karena faktor tersebut saling menghilangkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih normalisasi termudah bagi u₁ dan u₂ sehingga konstanta Wronskian C bernilai ±1 atau bilangan bulat sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Invariansi G(x, ξ) terhadap penskalaan u₁ ↦ k₁u₁ dan u₂ ↦ k₂u₂; penyederhanaan pada interval [0, L] dan masalah berkoefisien konstanta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ; k₁u₁, k₂u₂) = −(k₁u₁)(k₂u₂) / [k₁k₂ p W(u₁, u₂)] = G(x, ξ; u₁, u₂) untuk setiap k₁, k₂ ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah koordinat lokal bila perlu (misalnya s = L − x untuk u₂); gunakan fungsi sinh(k(L − x)) alih-alih kombinasi eksponensial e^{kx} dan e^{-kx} agar syarat batas langsung terlihat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' + k²u = f(x) pada [0, L] dengan syarat Dirichlet, memilih u₁ = sinh(kx) dan u₂ = sinh(k(L − x)) langsung memberi pW = −k sinh(kL) tanpa menghitung koefisien eksponensial. Latihan: buktikan bahwa mengganti u₁ dengan 5sinh(kx) tetap menghasilkan G(x, ξ) yang identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Penskalaan hanya sah untuk konstanta k₁, k₂ yang tidak bergantung pada x maupun ξ.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat perhitungan pada latihan Dirichlet Bab 14 dan penyusunan tabel Bab 12. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil G salah hanya karena berbeda bentuk penulisan aljabar (misalnya bentuk eksponensial vs. hiperbolik) sebelum memeriksa kesamaan nilainya.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi Aljabar Langsung terhadap Solusi Homogen</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan protokol cek cepat untuk memastikan G(x, ξ) yang baru selesai dibangun benar-benar memenuhi definisi operator dan syarat batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi empat syarat wajib fungsi Green secara mandiri tanpa menunggu jawaban akhir integral.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar periksa empat titik: (1) L_x[G] = 0 untuk x ≠ ξ; (2) B_a[G] = 0 dan B_b[G] = 0; (3) kontinuitas di x = ξ; (4) loncatan G' sebesar −1/p(ξ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔG'(ξ) ≡ G'(ξ⁺, ξ) − G'(ξ⁻, ξ) = −1/p(ξ) untuk operator L[u] = −(pu')' + qu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan masing-masing cabang potongan ke L_x[G], hitung nilai di kedua ujung, samakan limit kiri-kanan di x = ξ, dan kurangkan turunan kanan dengan turunan kiri di x = ξ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada G(x, ξ) = x_<(1 − x_>), cabang kiri x(1 − ξ) memenuhi -G'' = 0 dan G(0) = 0; cabang kanan ξ(1 − x) memenuhi -G'' = 0 dan G(1) = 0; di x = ξ keduanya sama-sama ξ(1 − ξ); loncatan G'(ξ⁺) − G'(ξ⁻) = −ξ − (1 − ξ) = −1. Latihan: verifikasi keempat syarat pada G(x, ξ) = min(x, ξ) untuk -u'' = f, u(0) = 0, u'(1) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecekan ini berlaku untuk masalah reguler orde dua; untuk orde empat di Bab 8, loncatan berada pada turunan ketiga.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai jaring pengaman wajib bagi Bab 13 (kesalahan umum) dan seluruh soal latihan Bab 14–15. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek kontinuitas G dan syarat batas, tetapi lupa memeriksa tanda serta besar loncatan turunan di x = ξ.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Syarat sambung di titik sumber</h2></summary>

<p><em>Konteks bab:</em> Bab 3 membahas <strong>Syarat sambung di titik sumber</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Kontinuitas Nilai Fungsi di Titik Sumber x = ξ</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara matematis dan fisis mengapa nilai G(x, ξ) tidak boleh melompat di titik sumber untuk ODE orde dua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan syarat kontinuitas G(ξ⁺, ξ) = G(ξ⁻, ξ) dari tuntutan bahwa turunan keduanya tidak mengandung suku turunan delta δ'(x − ξ).</p>

  <h4>Poin bahasan</h4>
  <p>Kekontinuitas fungsi vs. loncatan turunan; hubungan dengan kontinuitas simpangan tali atau suhu batang pada sumber kalor titik; eliminasi singularitas tak terintegralkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(ξ⁺, ξ) − G(ξ⁻, ξ) = 0; apabila terdapat loncatan γ ≠ 0 maka G' memuat γδ(x − ξ) dan G'' memuat γδ'(x − ξ) yang tidak ada di ruas kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan L_x[G] = δ(x − ξ) dua kali melewati interval sempit [ξ − ε, ξ + ε]; tunjukkan bahwa suku p(x)G'(x) tetap terbatas sehingga integralnya menuju 0 saat ε → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kawat [0, 1] dengan beban titik di ξ = 0,4, nilai G dari kiri x → 0,4⁻ adalah 0,4 × 0,6 = 0,24 dan dari kanan x → 0,4⁺ adalah 0,4 × 0,6 = 0,24; kawat tidak putus. Latihan: uji kontinuitas fungsi kandidat G_uji(x, ξ) = x(1 − ξ) + 0,1 untuk x < ξ dan ξ(1 − x) untuk x > ξ, lalu tunjukkan mengapa ditolak.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada operator orde dua dengan koefisien kontinu; untuk kasus antarmuka koefisien tak kontinu (p₁ ≠ p₂) syarat fluks −pG' yang harus kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari penentuan koefisien A(ξ), B(ξ) di Bab 2C dan dikontraskan dengan syarat orde empat di Bab 8. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai turunan G' dari kiri dan kanan karena kebiasaan menyambung kurva licin, padahal justru G' harus memiliki patahan.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Kondisi Loncatan Turunan Pertama</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan secara tegas besar dan tanda loncatan G' di titik sumber melalui integrasi sempit pada [ξ − ε, ξ + ε].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lompatan turunan pertama [G']_{ξ⁻}^{ξ⁺} untuk sembarang operator Sturm-Liouville -(p(x)u')' + q(x)u = δ(x − ξ).</p>

  <h4>Poin bahasan</h4>
  <p>Integral pada pita sempit [ξ − ε, ξ + ε]; limit ε → 0; sifat kontinu q(x)G(x, ξ) menyebabkan integralnya lenyap; peran pembagi p(ξ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_{ξ−ε}^{ξ+ε} [−(pG')' + qG] dx = 1 ⇒ −p(ξ)[G'(ξ⁺, ξ) − G'(ξ⁻, ξ)] = 1 ⇒ G'(ξ⁺, ξ) − G'(ξ⁻, ξ) = −1/p(ξ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan setiap suku pada [ξ − ε, ξ + ε]; terapkan teorema dasar kalkulus pada −(pG')'; gunakan kontinuitas G untuk menyimpulkan ∫ qG dx → 0; bagi kedua ruas dengan −p(ξ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -(e^x u')' + u = δ(x − ξ), di ξ = 0 diperoleh p(0) = 1 sehingga loncatan adalah −1; di ξ = ln 2 diperoleh p(ln 2) = 2 sehingga loncatan adalah −0,5. Latihan: tentukan besar dan tanda loncatan G' di ξ = 2 untuk -(x²u')' + 3u = δ(x − ξ) (hasil −0,25).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika persamaan ditulis dalam bentuk tak standar a₂(x)u'' + a₁(x)u' + a₀(x)u = δ(x − ξ), maka loncatan adalah +1/a₂(ξ).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk memvalidasi setiap rumus di Bab 4, Bab 5, Bab 8, dan Bab 12. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Terbalik tanda menjadi +1/p(ξ) atau lupa membagi dengan p(ξ) ketika p(x) bukan fungsi konstan.</p>

  </details>

  <details>
  <summary><h3>C. Antarmuka Material dengan Koefisien p(x) Melompat</h3></summary>

  <p><strong>Catatan:</strong> Memperluas syarat sambung ke batang komposit dua bahan berbeda dengan konduktivitas atau kekakuan tak kontinu di titik antarmuka x = c.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kontinuitas nilai fungsi dan kontinuitas fluks p(x)G'(x, ξ) di titik perubahan material x = c yang berbeda dari titik sumber ξ.</p>

  <h4>Poin bahasan</h4>
  <p>Kondisi transmisi di antarmuka: [G]_c = 0 dan [pG']_c = 0; pembagian domain menjadi tiga potongan ketika c ≠ ξ; interpretasi hukum konservasi fluks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada x = c (dengan c ≠ ξ): G(c⁺) = G(c⁻) dan p(c⁺)G'(c⁺) = p(c⁻)G'(c⁻); pada x = ξ: [G]_ξ = 0 dan [pG']_ξ = −1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi [a, b] menjadi [a, c], [c, ξ], dan [ξ, b] (misal c < ξ); tulis solusi homogen pada tiap subinterval; terapkan dua syarat batas ujung plus dua pasang syarat sambung di c dan ξ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batang [0, 2] dengan konduktivitas p = 1 pada [0, 1] dan p = 2 pada [1, 2], suhu ujung 0, sumber satuan di ξ = 1,5. Rasio kemiringan di antarmuka memenuhi G'(1⁻) = 2G'(1⁺). Latihan: tuliskan sistem 4 persamaan linier untuk konstanta potongan batang komposit tersebut dan periksa kontinuitas fluks di x = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas satu antarmuka diskret satu dimensi; media berlapis banyak atau homogenisasi dibahas dalam kajian PDE lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan formulasi Sturm-Liouville dibanding bentuk u'' + au' biasa dalam masalah teknik heterogen. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan G'(c⁺) = G'(c⁻) pada antarmuka dua bahan, yang melanggar kekekalan fluks kalor atau gaya dalam.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Syarat Sambung untuk Masalah Nilai Awal</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan syarat sambung fungsi Green BVP (dua ujung) dengan fungsi respons impuls IVP (fungsi Green kausal).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa fungsi Green kausal g(x, ξ) bernilai 0 untuk x < ξ sementara G(x, ξ) BVP bernilai tak nol di kedua sisi ξ.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat kausalitas pada sistem waktu (t ≥ t₀); loncatan dari 0 ke 1/p(ξ) pada g'(ξ⁺, ξ); keterkaitan dengan respons impuls transformasi Laplace.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk IVP L[u] = f, u(0) = u'(0) = 0: g(x, ξ) = 0 untuk x < ξ, g(ξ⁺, ξ) = 0, dan g'(ξ⁺, ξ) = 1/a₂(ξ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dua syarat awal di t = 0 sehingga solusi untuk t < ξ identik nol; terapkan syarat sambung di t = ξ untuk menentukan koefisien solusi t > ξ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk u'' + u = δ(t − ξ) dengan u(0) = u'(0) = 0, fungsi Green kausalnya adalah g(t, ξ) = sin(t − ξ)H(t − ξ) yang bernilai 0 sebelum t = ξ dan memiliki kemiringan kanan +1. Latihan: bandingkan g(t, ξ) dengan fungsi Green BVP untuk u'' + u = δ(x − ξ) pada [0, π/2] dengan u(0) = u(π/2) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Berperan sebagai pembanding konseptual terhadap metode transformasi Laplace dan variasi parameter (Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi cabang 04 (Transformasi Laplace) dan Bab 10 (perbandingan variasi parameter). Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat G = 0 untuk x < ξ pada masalah nilai batas ruang, sehingga syarat batas kanan gagal dipenuhi.</p>

  </details>

  <details>
  <summary><h3>E. Rekonstruksi Kurva dan Interpretasi Sudut Patahan</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembaca membaca grafik fungsi Green dengan mengenali lokasi sumber dari puncak patahan tajam serta kemiringan kedua cabangnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan posisi titik sumber ξ, besar koefisien p(ξ), dan jenis syarat batas ujung hanya dari sketsa grafik G(x, ξ).</p>

  <h4>Poin bahasan</h4>
  <p>Lokasi patahan tajam sebagai penanda x = ξ; kelengkungan antara patahan untuk q = 0 (garis lurus) vs. q > 0 (melengkung); kemiringan di ujung untuk Dirichlet vs. Neumann.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut patahan dikontrol oleh selisih gradien ΔG' = −1/p(ξ); untuk -u'' = f, grafik terdiri atas dua ruas garis lurus yang bertemu di x = ξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik tak diferensiabel pada grafik G untuk membaca ξ; hitung selisih gradien kanan minus kiri untuk menaksir p(ξ); periksa nilai ujung (nol = Dirichlet, datar = Neumann).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika grafik fungsi Green terdiri atas ruas lurus dari (0, 0) ke (0,2; 0,16) dan turun ke (1, 0), maka ξ = 0,2, kemiringan kiri = +0,8, kemiringan kanan = −0,2, sehingga loncatan = −0,2 − 0,8 = −1 (berarti p = 1) dengan syarat Dirichlet. Latihan: identifikasi ξ dan p(ξ) dari grafik yang naik dari (0, 0) ke (0,6; 0,3) lalu turun lurus ke (1, 0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Penaksiran grafis difokuskan pada operator orde dua; grafik balok orde empat tampak halus pada turunan pertama dan kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi visual yang berguna pada Bab 11 (tafsiran fisis) dan Bab 17 (menaksir lendutan di satu titik). Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira puncak maksimum grafik G(x, ξ) selalu berada tepat di titik sumber ξ; pada operator tak simetris atau syarat batas campuran, puncak dapat bergeser dari ξ.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Fungsi Green dengan syarat Dirichlet</h2></summary>

<p><em>Konteks bab:</em> Bab 4 membahas <strong>Fungsi Green dengan syarat Dirichlet</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Kasus Dasar -u'' = f(x) pada [0, L]</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan secara lengkap fungsi Green paling ikonik dalam matematika terapan untuk persamaan Poisson satu dimensi berujung tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun dan menggunakan G(x, ξ) untuk -u'' = f(x) pada [0, L] dengan u(0) = u(L) = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi homogen u₁ = x dan u₂ = L − x; konstanta Wronskian C = −L; bentuk simetris G(x, ξ) = x_<(L − x_>)/L; nilai maksimum pada x = ξ = L/2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = x(L − ξ)/L untuk 0 ≤ x ≤ ξ, dan ξ(L − x)/L untuk ξ ≤ x ≤ L; sifat nonnegatif G(x, ξ) ≥ 0 di seluruh persegi [0, L]².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan rumus Bab 2C; periksa G(0, ξ) = G(L, ξ) = 0; verifikasi puncak G(L/2, L/2) = L/4; uji integrasi terhadap f(x) = 1 untuk memulihkan parabola u(x) = x(L − x)/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L = 2 dan f(x) = 1, diperoleh u(1) = ∫_0^1 (ξ·1/2) dξ + ∫_1^2 (1·(2−ξ)/2) dξ = 0,25 + 0,25 = 0,5, tepat sama dengan 1·(2−1)/2 = 0,5. Latihan: hitung u(1) bila f(x) = x pada [0, 2] menggunakan integral fungsi Green.</p>

  <h4>Batas Cakupan</h4>
  <p>Menangani syarat Dirichlet homogen; syarat tak homogen u(0) = α, u(L) = β ditangani di subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur bagi semua fungsi Green Dirichlet lainnya di bab ini dan di tabel Bab 12. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis penyebut 1 alih-alih L pada interval umum [0, L] karena terbawa rumus khusus interval satuan [0, 1].</p>

  </details>

  <details>
  <summary><h3>B. Operator Helmholtz -u'' − k²u = f(x) dan Bahaya Resonansi</h3></summary>

  <p><strong>Catatan:</strong> Membahas persamaan osilasi ruang dengan syarat Dirichlet dan menunjukkan secara tegas nilai k yang menyebabkan fungsi Green meledak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fungsi Green untuk -u'' − k²u = f(x) bersyarat u(0) = u(L) = 0 dan mengidentifikasi kondisi tak resonansi.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi homogen u₁ = sin(kx) dan u₂ = sin(k(L − x)); syarat kL ≠ nπ; penyebut Wronskian −k sin(kL); perilaku perubahan tanda G ketika k melewati eigen pertama π/L.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = sin(kx_<) sin(k(L − x_>)) / [k sin(kL)] untuk k > 0 dan kL ≠ nπ (n = 1, 2, 3, ...).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah k = nπ/L; jika ya, nyatakan G klasik tidak ada dan periksa syarat ortogonalitas Fredholm; jika tidak, hitung C = pW = −k sin(kL) dan bentuk G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, π] dengan k = 0,5, sin(kL) = sin(π/2) = 1, sehingga G(x, ξ) = 2 sin(0,5x_<) sin(0,5(π − x_>)). Nilai di x = ξ = π/2 adalah 2·(√2/2)² = 1. Latihan: tentukan nilai k terkecil agar G klasik tidak ada pada [0, 4] dan hitung G(1, 1) untuk k = π/8.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus k = nπ/L (resonansi) hanya dijelaskan kriteria eksistensinya; konstruksi pseudo-Green pada resonansi tidak didalami penuh di bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung struktur kutub fungsi Green dengan spektrum nilai eigen pada Bab 9. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor k di penyebut sehingga satuan dimensi fungsi Green salah, atau memakai sin(k(L − x)) tanpa menguji sin(kL) = 0.</p>

  </details>

  <details>
  <summary><h3>C. Operator Reaksi-Difusi -u'' + k²u = f(x)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan padanan hiperbolik untuk masalah difusi dengan peluruhan linier, di mana fungsi Green selalu ada dan selalu bernilai positif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun fungsi Green untuk -u'' + k²u = f(x) pada [0, L] dengan u(0) = u(L) = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi homogen u₁ = sinh(kx) dan u₂ = sinh(k(L − x)); ketiadaan nilai eigen nol karena q = k² > 0; perbandingan peluruhan eksponensial terhadap kasus k = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = sinh(kx_<) sinh(k(L − x_>)) / [k sinh(kL)] untuk semua k > 0; selalu ada dan positif di interior (0, L)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan p = 1, u₁ = sinh(kx), u₂ = sinh(k(L − x)); hitung C = pW = −k sinh(kL) memakai identitas sinh(a + b); periksa limit k → 0 kembali ke x_<(L − x_>)/L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L = 1, k = 1, sinh(1) ≈ 1,1752, dan sinh(0,5) ≈ 0,5211, diperoleh G(0,5; 0,5) = 0,5211² / 1,1752 ≈ 0,2310, lebih kecil daripada 0,25 saat k = 0 karena adanya suku serapan +u. Latihan: hitung G(0,5; 0,5) untuk k = 2 dan bandingkan penurunannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada domain berhingga [0, L]; domain tak hingga ℝ dicontohkan ringkas sebagai limit L → ∞.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan penting pada kasus difusi-reaksi dalam Bab 14 (latihan Dirichlet) dan kajian Buku 32. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis sin/sinh tertukar tanda karena mengira +k²u juga menghasilkan solusi trigonometrik.</p>

  </details>

  <details>
  <summary><h3>D. Operator Berkoefisien Variabel: Contoh Euler-Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca menangani p(x) ≠ 1 dengan contoh bersih persamaan Euler-Cauchy pada selang yang menjauhi singularitas x = 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persamaan Euler-Cauchy ke bentuk Sturm-Liouville dan mengonstruksi fungsi Green Dirichlet pada [1, b].</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi -(x²u')' = f(x) atau -x²u'' - 2xu' = f(x); solusi homogen x^r; pentingnya batas bawah a > 0 agar p(x) > 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk -(x²u')' = f(x) pada [1, 2] dengan u(1) = u(2) = 0: u₁(x) = 1 − 1/x, u₂(x) = 1/x − 1/2, dan p(x)W(x) = −1/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah ke bentuk Sturm-Liouville untuk membaca p(x) = x²; selesaikan u₁, u₂ dari x⁻¹ dan 1; hitung konstanta p(x)W(x) di x = 1; bentuk G(x, ξ) = 2(1 − 1/x_<)(1/x_> − 1/2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji x = 1,5, ξ = 1,5: u₁ = 1/3, u₂ = 1/6, sehingga G(1,5; 1,5) = 2 × (1/3) × (1/6) = 1/9 ≈ 0,1111. Cek loncatan di ξ = 1,5: G'(ξ⁺) − G'(ξ⁻) = −4/9 = −1/1,5² = −1/p(1,5). Latihan: bangun G(x, ξ) untuk -(xu')' = f(x) pada [1, e] dengan u(1) = u(e) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Interval harus menghindari titik singular x = 0; kasus domain [0, 1] termasuk Sturm-Liouville singular di luar lingkup utama.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat penguasaan konversi Sturm-Liouville dari Bab 1D dan syarat loncatan -1/p(ξ) dari Bab 3B. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi loncatan dengan p(ξ) = ξ² sehingga koefisien konstanta di depan G meleset.</p>

  </details>

  <details>
  <summary><h3>E. Menangani Syarat Batas Dirichlet Tak Homogen</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara lengkap menyelesaikan -u'' = f(x) ketika u(0) = α ≠ 0 atau u(L) = β ≠ 0 tanpa mengubah fungsi Green homogen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah Dirichlet tak homogen dengan metode pengangkatan batas (lifting) maupun identitas Green kedua.</p>

  <h4>Poin bahasan</h4>
  <p>Metode lifting v(x) = u(x) − [α(L−x)/L + βx/L]; rumus integral batas melalui turunan normal G'(x, ξ) di ξ = 0 dan ξ = L.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u(x) = ∫_0^L G(x, ξ)f(ξ) dξ + p(a)α G_ξ(x, a) − p(b)β G_ξ(x, b); untuk -u'' = f pada [0, L] suku batas menjadi α(L−x)/L + βx/L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk fungsi linear pengangkat w(x) yang memenuhi syarat batas ujung; substitusikan u = v + w ke operator untuk memperoleh masalah v homogen; selesaikan v dengan G yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = 1 pada [0, 1] dengan u(0) = 2 dan u(1) = 4, bagian homogen adalah x(1−x)/2 dan bagian batas adalah 2(1−x) + 4x = 2 + 2x, sehingga u(0,5) = 0,125 + 3 = 3,125. Latihan: selesaikan -u'' = 2 pada [0, 2] dengan u(0) = 1 dan u(2) = −1 menggunakan fungsi Green.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk syarat batas skalar konstan pada ujung; syarat batas tergantung parameter waktu berada pada Bab PDE Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku juga untuk syarat campuran dan Neumann tak homogen serta menjadi teknik standar di Bab 6. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada suku batas hasil integrasi parsial identitas Green sehingga nilai u(0) atau u(L) melenceng.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Fungsi Green dengan syarat Neumann</h2></summary>

<p><em>Konteks bab:</em> Bab 5 membahas <strong>Fungsi Green dengan syarat Neumann</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Mengapa Fungsi Green Klasik Gagal pada Neumann Murni</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara transparan mengapa -u'' = f(x) dengan u'(0) = u'(L) = 0 tidak memiliki fungsi Green biasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kegagalan eksistensi G klasik dan menurunkan syarat konsistensi (kompatibilitas) ∫_0^L f(x) dx = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Nilai eigen nol λ₀ = 0 dengan fungsi eigen konstan φ₀(x) = 1; bukti langsung dari integrasi -u'' = f pada [0, L]; analogi kesetimbangan fluks kalor pada batang terisolasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_0^L (−u'') dx = −[u'(L) − u'(0)] = 0 ⇒ wajib ∫_0^L f(x) dx = 0 agar solusi u ada; jika ada, u tidak tunggal (u + c juga solusi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah solusi konstan u(x) = c memenuhi L[u] = 0 dan syarat Neumann; integralkan persamaan terhadap x dari 0 sampai L untuk memperoleh syarat ortogonalitas f terhadap fungsi eigen nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: -u'' = 1 pada [0, 1] dengan u'(0) = u'(1) = 0 memberi ∫_0^1 1 dx = 1 ≠ 0 sehingga tidak ada solusi; suhu batang terisolasi terus naik tanpa kesetimbangan. Sebaliknya, f(x) = cos(πx) memberi ∫_0^1 cos(πx) dx = 0 sehingga solusi ada. Latihan: uji kelayakan solusi untuk f(x) = x − 0,5 pada [0, 1].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada operator -u'' tanpa suku serapan q(x); kasus dengan q(x) > 0 dibahas di subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung alternatif Fredholm dari Bab 1E dan menjadi dasar konstruksi fungsi Green termodifikasi di subbab B–C. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menginverskan masalah Neumann murni dengan fungsi Green klasik dan terjebak pembagian dengan nol.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Fungsi Green Termodifikasi (Pseudo-Green)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teknik standar mengubah ruas kanan delta menjadi δ(x − ξ) − 1/L agar syarat kompatibilitas terpenuhi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun fungsi Green termodifikasi G_M(x, ξ) untuk -u'' = f(x) dengan syarat u'(0) = u'(L) = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Pergeseran sumber δ(x − ξ) − 1/L sehingga integralnya 0; syarat normalisasi ortogonalitas ∫_0^L G_M(x, ξ) dx = 0 agar solusi unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>-∂²G_M/∂x² = δ(x − ξ) − 1/L, G_M'(0, ξ) = G_M'(L, ξ) = 0, dan ∫_0^L G_M(x, ξ) dx = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan -G_M'' = −1/L pada [0, ξ) dan (ξ, L] secara terpisah; terapkan syarat Neumann di kedua ujung; samakan nilai di x = ξ dan tentukan konstanta aditif c(ξ) dari syarat rata-rata nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L = 1, diperoleh G_M(x, ξ) = ½(x² + ξ²) − max(x, ξ) + 1/3. Uji di x = 0, ξ = 0: G_M = 1/3; integral terhadap x pada [0, 1] adalah (1/6 + 0) − 1/2 + 1/3 = 0. Latihan: verifikasi syarat loncatan G_M'(ξ⁺) − G_M'(ξ⁻) = −1 dan kesimetrian G_M(x, ξ) = G_M(ξ, x).</p>

  <h4>Batas Cakupan</h4>
  <p>Normalisasi ∫ G_M dx = 0 dipilih agar G_M simetris; alternatif normalisasi titik G_M(0, ξ) = 0 dibahas singkat sebagai pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Memulihkan solusi unik ber-rata-rata nol di Bab 6 dan menjadi bahan utama latihan Neumann Bab 15. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi 1/L di ruas kanan sehingga syarat batas di x = 0 dan x = L tidak mungkin terpenuhi secara bersamaan.</p>

  </details>

  <details>
  <summary><h3>C. Solusi Unik Bersyarat Rata-rata Nol</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara memakai G_M(x, ξ) untuk menghitung solusi spesifik yang memenuhi ∫_0^L u(x) dx = 0 dan menambahkan konstanta bebas c bila diperlukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegralkan f(x) yang memenuhi kompatibilitas terhadap G_M(x, ξ) untuk memperoleh solusi umum u(x) = u_0(x) + c.</p>

  <h4>Poin bahasan</h4>
  <p>Peran konstanta c sebagai suhu rata-rata awal atau posisi referensi; ketepatan hasil bahkan jika pembaca melupakan suku yang ortogonal terhadap f.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u(x) = ∫_0^L G_M(x, ξ)f(ξ) dξ + c, dengan ∫_0^L f(ξ) dξ = 0 dan c = (1/L)∫_0^L u(x) dx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dulu ∫_0^L f(ξ) dξ = 0; hitung integral ∫_0^L G_M(x, ξ)f(ξ) dξ; tambahkan konstanta c sesuai informasi rata-rata atau nilai di satu titik acuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1] dengan f(x) = π² cos(πx), ∫ f dx = 0; solusi ber-rata-rata nol adalah u(x) = cos(πx). Jika diinginkan u(0) = 5, maka c = 4 sehingga u(x) = cos(πx) + 4. Latihan: hitung solusi ber-rata-rata nol untuk -u'' = 1 − 2x pada [0, 1] memakai G_M.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus f(x) tak kompatibel yang membutuhkan penyelesaian masalah parabolik bergantung waktu (Bab PDE Buku 32).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah antara teori abstrak Fredholm dan perhitungan praktis pada Bab 15. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan G_M terhadap fungsi f yang tidak memenuhi ∫ f dx = 0 lalu melaporkan hasilnya sebagai solusi, padahal turunan ujungnya tidak lagi nol.</p>

  </details>

  <details>
  <summary><h3>D. Syarat Batas Campuran Dirichlet-Neumann</h3></summary>

  <p><strong>Catatan:</strong> Membahas kasus praktis ketika satu ujung tetap (Dirichlet) dan ujung lain bebas/terisolasi (Neumann), di mana fungsi Green klasik langsung ada.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi fungsi Green klasik untuk -u'' = f(x) pada [0, L] dengan u(0) = 0 dan u'(L) = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi homogen u₁ = x dan u₂ = 1; Wronskian C = pW = −1; bentuk sangat sederhana G(x, ξ) = min(x, ξ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk -u'' = f(x), u(0) = 0, u'(L) = 0: G(x, ξ) = min(x, ξ) = x untuk x ≤ ξ dan ξ untuk x ≥ ξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih u₁(x) = x agar u₁(0) = 0 dan u₂(x) = 1 agar u₂'(L) = 0; hitung W(x, 1) = x(0) − 1(1) = −1; bentuk G(x, ξ) = −x_<·1/(−1) = x_<.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L = 2 dan f(x) = 1, u(x) = ∫_0^x ξ dξ + ∫_x^2 x dξ = x²/2 + x(2 − x) = 2x − x²/2; cek u(0) = 0, u'(2) = 2 − 2 = 0, dan -u'' = 1. Latihan: bangun G(x, ξ) untuk syarat terbalik u'(0) = 0 dan u(L) = 0 (hasil L − max(x, ξ)).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup campuran satu ujung Dirichlet satu ujung Neumann; syarat Robin αu + βu' = 0 dirangkum dalam tabel Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 (Dirichlet) dan Bab 5 (Neumann) sekaligus menyiapkan analogi balok kantilever di Bab 8. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta L atau memakai penyebut L padahal G(x, ξ) = min(x, ξ) tidak bergantung pada L.</p>

  </details>

  <details>
  <summary><h3>E. Neumann dengan Suku Reaksi q(x) > 0</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa menambahkan suku serapan +k²u menghapus nilai eigen nol sehingga fungsi Green Neumann klasik kembali ada dan tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun fungsi Green klasik untuk -u'' + k²u = f(x) pada [0, L] dengan syarat u'(0) = u'(L) = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi homogen u₁ = cosh(kx) dan u₂ = cosh(k(L − x)); konstanta Wronskian C = −k sinh(kL) ≠ 0; limit k → 0 memunculkan singularitas 1/(k²L).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = cosh(kx_<) cosh(k(L − x_>)) / [k sinh(kL)] untuk setiap k > 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk u₁ = cosh(kx) (u₁'(0) = 0) dan u₂ = cosh(k(L − x)) (u₂'(L) = 0); hitung W = −k sinh(kL); terapkan rumus Bab 2C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L = 1, k = 1, diperoleh G(0, 0) = cosh(1)/sinh(1) = coth(1) ≈ 1,3130 dan G(1, 0) = 1/sinh(1) ≈ 0,8509. Latihan: integralkan G(x, ξ) terhadap f(x) = 1 dan verifikasi bahwa solusi konstan u(x) = 1/k² = 1 tercapai tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada q(x) = k² > 0 konstan; kasus Helmholtz -u'' − k²u bersyarat Neumann dibahas spektrumnya pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana suku q(x) menggeser spektrum menjauhi λ = 0 dan memulihkan eksistensi G klasik. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar memakai sinh alih-alih cosh pada syarat batas Neumann sehingga turunan di ujung tidak bernilai nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Menyelesaikan masalah tak homogen dengan fungsi Green</h2></summary>

<p><em>Konteks bab:</em> Bab 6 membahas <strong>Menyelesaikan masalah tak homogen dengan fungsi Green</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Memecah Integral pada Titik x karena Definisi Potongan</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan prosedur paling penting saat mengevaluasi integral fungsi Green agar batas integrasi sesuai dengan cabang x_< dan x_>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis ulang ∫_a^b G(x, ξ)f(ξ) dξ sebagai jumlah dua integral terpisah pada [a, x] dan [x, b].</p>

  <h4>Poin bahasan</h4>
  <p>Peran x sebagai parameter tetap saat mengintegralkan terhadap variabel boneka ξ; daerah ξ ≤ x (menggunakan cabang u₁(ξ)u₂(x)) dan daerah ξ ≥ x (menggunakan cabang u₁(x)u₂(ξ)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u(x) = [−u₂(x)/C]∫_a^x u₁(ξ)f(ξ) dξ + [−u₁(x)/C]∫_x^b u₂(ξ)f(ξ) dξ, dengan C = pW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarkan semua faktor yang hanya bergantung pada x ke luar tanda integral; integralkan cabang kiri dari a ke x dan cabang kanan dari x ke b; jumlahkan kedua hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = 1 pada [0, 1] dengan G = x_<(1 − x_>), diperoleh u(x) = (1−x)∫_0^x ξ dξ + x∫_x^1 (1−ξ) dξ = (1−x)x²/2 + x(1−x)²/2 = x(1−x)/2. Latihan: selesaikan -u'' = x pada [0, 1] dengan langkah pecahan dua integral yang sama (hasil x(1−x²)/6).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk fungsi f(x) kontinu atau kontinu potongan; kasus beban titik delta dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Bab 2C dan Bab 4–5 secara operasional serta menjadi dasar seluruh soal Bab 14–16. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi x dan ξ di dalam G(x, ξ) sehingga faktor u₂(x) ikut masuk ke dalam integral atau batas integral tidak dipecah di titik x.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Solusi dengan Aturan Leibniz</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara langsung bahwa hasil u(x) = ∫ G(x, ξ)f(ξ) dξ benar-benar memenuhi L[u] = f dan kedua syarat batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiferensialkan bentuk dua integral u(x) memakai aturan Leibniz untuk menunjukkan kemunculan suku sumber f(x).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan diferensiasi integral dengan batas variabel; pembatalan suku batas pada turunan pertama; kemunculan f(x) dari loncatan turunan G pada turunan kedua.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u'(x) = −(u₂'(x)/C)∫_a^x u₁f dξ − (u₁'(x)/C)∫_x^b u₂f dξ; suku batas saling meniadakan karena u₁(x)u₂(x) − u₂(x)u₁(x) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan u(x) sekali untuk memperoleh u'(x); turunkan lagi untuk memperoleh u''(x); kelompokkan suku integral menjadi (1/p)(qu − f) atau langsung -(pu')' + qu = f.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada u(x) = (1−x)∫_0^x ξ dξ + x∫_x^1 (1−ξ) dξ, turunan pertama adalah u'(x) = −∫_0^x ξ dξ + ∫_x^1 (1−ξ) dξ (suku batas 0); turunan kedua adalah u''(x) = −x − (1−x) = −1, jadi -u'' = 1. Latihan: verifikasi hasil u(x) = x(1−x²)/6 dengan menurunkan dua kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal mengasumsikan f kontinu pada [a, b]; untuk f tak kontinu, persamaan dipenuhi di luar titik lompatan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi hubungan timbal balik antara konstruksi G di Bab 2–3 dan penyelesaian masalah di Bab 6. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan isi integral tanpa menyertakan suku batas Leibniz sehingga f(x) tidak pernah muncul saat verifikasi.</p>

  </details>

  <details>
  <summary><h3>C. Gaya Terkonsentrasi dan Beban Titik Majemuk</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kemudahan luar biasa metode fungsi Green ketika gaya berupa jumlah beberapa beban titik P_i δ(x − x_i).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung solusi langsung tanpa memecah integral untuk kombinasi beban titik maupun campuran beban merata dan titik.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat penyaringan delta Dirac; prinsip superposisi linier; kombinasi beban kontinu f_c(x) dan beban diskret Σ P_i δ(x − x_i).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f(x) = f_c(x) + Σ_{i=1}^m P_i δ(x − x_i), maka u(x) = ∫_a^b G(x, ξ)f_c(ξ) dξ + Σ_{i=1}^m P_i G(x, x_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kontribusi setiap beban titik cukup dengan mengalikan besar beban P_i dengan nilai fungsi Green G(x, x_i); jumlahkan bersama hasil integral beban kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kawat [0, 1] ujung tetap dengan P₁ = 2 di x₁ = 0,25 dan P₂ = 4 di x₂ = 0,75, nilai di tengah x = 0,5 adalah u(0,5) = 2G(0,5; 0,25) + 4G(0,5; 0,75) = 2(0,125) + 4(0,125) = 0,75. Latihan: hitung u(0,25) untuk konfigurasi beban yang sama (hasil 0,625).</p>

  <h4>Batas Cakupan</h4>
  <p>Bebas menghitung beban titik di interior (a, b); beban tepat di ujung x = a atau x = b diserap langsung oleh reaksi tumpuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi soal cerita balok beban terpusat (Bab 16) dan penaksiran lendutan di satu titik (Bab 17). Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan ulang fungsi δ(x − x_i) secara berbelit-belit atau salah mengambil argumen x dan x_i.</p>

  </details>

  <details>
  <summary><h3>D. Beban Potongan (Piecewise) dan Diskontinuitas Sumber</h3></summary>

  <p><strong>Catatan:</strong> Melatih kehati-hatian batas integrasi ketika gaya f(x) hanya bekerja pada sebagian interval [c, d] ⊂ [a, b].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah dengan beban merata sebagian (misal beban kotak pada [c, d]) tanpa salah memilih cabang fungsi Green.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga posisi relatif x terhadap [c, d]: x < c, c ≤ x ≤ d, dan x > d; penyambungan nilai dan turunan solusi di titik c dan d.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(ξ) = q₀ pada [c, d] dan 0 di luarnya, u(x) = q₀ ∫_c^d G(x, ξ) dξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis posisi x relatif terhadap [c, d]; jika x < c gunakan cabang x < ξ untuk seluruh [c, d]; jika c ≤ x ≤ d pecah di x; jika x > d gunakan cabang x > ξ untuk seluruh [c, d].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1] dengan beban q₀ = 4 hanya pada [0, 0,5], untuk x = 0,75 seluruh sumber berada di kiri x sehingga u(0,75) = 4∫_0^{0,5} ξ(1 − 0,75) dξ = 4(0,25)(0,125) = 0,125. Latihan: hitung u(0,25) untuk beban yang sama menggunakan pemecahan di x = 0,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup sumber potongan satu dimensi dengan beberapa segmen berhingga; sumber periodik tak hingga dibahas di teori deret Fourier.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan pemecahan integral Bab 6A dengan analisis kasus nyata pada Bab 16–17. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu cabang rumus G(x, ξ) untuk semua x ∈ [0, 1] tanpa memeriksa apakah x berada di kiri, tengah, atau kanan [c, d].</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Numerik Sederhana Integral Fungsi Green</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menaksir u(x_0) dengan cepat ketika integral G(x_0, ξ)f(ξ) tidak memiliki antiturunan elementer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan trapesium atau Simpson pada integral fungsi Green sambil memperhatikan patahan di titik ξ = x_0.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan trapesium komposit; pentingnya menempatkan titik sumber ξ = x_0 sebagai salah satu simpul grid agar orde galat tidak jatuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi f yang licin, integrand G(x_0, ξ)f(ξ) hanya C⁰ di ξ = x_0; pisahkan integrasi numerik menjadi [a, x_0] dan [x_0, b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih partisi yang memuat x_0 sebagai simpul; terapkan aturan trapesium pada tiap subinterval; tambahkan hasil kiri dan kanan untuk menaksir u(x_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: taksir u(0,5) untuk -u'' = e^{−x²} pada [0, 1] dengan Δξ = 0,5 (simpul 0; 0,5; 1). Karena G = 0 di 0 dan 1 serta G(0,5; 0,5) = 0,25, aturan trapesium memberi u(0,5) ≈ 0,5 × 0,25 × e^{−0,25} ≈ 0,0974. Latihan: perhalus ke Δξ = 0,25 dan bandingkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya metode kuadratur dasar untuk penaksiran satu titik; tidak membahas kuadratur Gauss adaptif atau analisis galat tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat hitung praktis bagi Bab 17 (menaksir lendutan di satu titik). Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan aturan Simpson tunggal melewati titik patahan ξ = x_0 sehingga asumsi kelicinan C⁴ dilanggar dan galat membesar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sifat simetri fungsi Green</h2></summary>

<p><em>Konteks bab:</em> Bab 7 membahas <strong>Sifat simetri fungsi Green</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Bukti Simetri Melalui Identitas Green Kedua</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara elegan mengapa G(x, ξ) = G(ξ, x) selalu berlaku untuk operator Sturm-Liouville swa-adjoin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan teorema simetri G(x, ξ) = G(ξ, x) menggunakan identitas Lagrange-Green kedua dan syarat batas homogen.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas Green ∫_a^b (uL[v] − vL[u]) dx = [−p(uv' − vu')]_a^b; substitusi u(t) = G(t, x) dan v(t) = G(t, ξ); lenyapnya suku batas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk operator swa-adjoin L dengan syarat batas terpisah homogen (Dirichlet, Neumann, atau Robin): G(x, ξ) = G(ξ, x) untuk semua x, ξ ∈ [a, b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis identitas Green pada variabel t dengan u = G(t, x) dan v = G(t, ξ); evaluasi ruas kiri menjadi G(ξ, x) − G(x, ξ) memakai sifat sifting; tunjukkan ruas kanan 0 karena kedua fungsi memenuhi syarat batas homogen yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada fungsi Green Dirichlet -u'' = f di [0, 1], G(0,2; 0,7) = 0,2(0,3) = 0,06 dan G(0,7; 0,2) = 0,2(0,3) = 0,06. Latihan: buktikan bahwa suku batas [p(uv' − vu')]_a^b bernilai 0 untuk syarat batas Robin αu(a) + βu'(a) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk operator swa-adjoin; kasus tak swa-adjoin dibahas di subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil konstruksi Bab 2–5 dan memiliki makna timbal balik mekanis pada Bab 11. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi Green selalu simetris untuk sembarang ODE orde dua termasuk persamaan dengan suku redaman u' yang belum dinormalisasi ke bentuk Sturm-Liouville.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Timbal Balik Maxwell-Betti pada Struktur</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan sifat simetri abstrak G(x, ξ) = G(ξ, x) dengan prinsip timbal balik yang terkenal dalam mekanika struktur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan kesamaan lendutan di titik x akibat gaya di ξ dengan lendutan di ξ akibat gaya yang sama di x.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip resiprositas pada kawat, pegas kontinu, dan balok lentur; penerapan untuk menghemat pengujian eksperimental struktur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gaya P dipasang di ξ menghasilkan simpangan y_1 di x, maka gaya P yang dipasang di x menghasilkan simpangan y_2 = y_1 di ξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi titik pengamatan dan titik beban; tukar keduanya menggunakan G(x, ξ) = G(ξ, x); verifikasi kesamaan energi regangan timbal balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada balok tumpuan sederhana sepanjang L = 4 m, lendutan di x = 1 m akibat beban 10 kN di ξ = 3 m tepat sama dengan lendutan di x = 3 m akibat beban 10 kN di ξ = 1 m. Latihan: jelaskan mengapa hal ini tetap berlaku meskipun ketebalan balok EI(x) tidak seragam sepanjang bentang.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada struktur linier elastis dengan tumpuan konservatif tanpa gesekan tak linier.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju tafsiran fisis (Bab 11) dan studi kasus balok (Bab 16). Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira prinsip timbal balik gagal pada balok tak seragam (EI(x) berubah-ubah), padahal operator (EI(x)y'')'' tetap swa-adjoin.</p>

  </details>

  <details>
  <summary><h3>C. Operator Tak Swa-Adjoin dan Fungsi Green Adjoin</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan apa yang terjadi bila persamaan mengandung suku konveksi u' dan belum diubah ke bentuk Sturm-Liouville.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan hubungan simetri tergeneralisasi G(x, ξ) = G*(ξ, x) antara operator asli L dan operator adjoin L*.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi operator adjoin L*[v] = (a₂v)'' − (a₁v)' + a₀v; perbedaan bentuk dengan L; syarat batas adjoin yang menghilangkan suku batas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika L[G(·, ξ)] = δ(· − ξ) dan L*[G*(·, x)] = δ(· − x) dengan syarat batas adjoin berpasangan, maka G(x, ξ) = G*(ξ, x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan integrasi parsial untuk memperoleh L* dari L; turunkan syarat batas untuk v agar suku batas lenyap; verifikasi bahwa contoh adveksi-difusi memenuhi G(x, ξ) ≠ G(ξ, x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada -u'' + 2u' = f(x) dengan u(0) = u(1) = 0, faktor pengali Sturm-Liouville adalah p(x) = e^{−2x} sehingga fungsi Green baku G_raw(x, ξ) = e^{2ξ} G_SL(x, ξ) jelas tidak simetris! Cek rasio G_raw(0,5; 0,2) / G_raw(0,2; 0,5) = e^{0,4}/e^{1,0} = e^{−0,6}. Latihan: turunkan operator adjoin L* dari L[u] = u'' + 3u' + u.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; tidak membahas teori lengkap ruang Hilbert untuk operator tak terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tajam mengapa konversi ke bentuk Sturm-Liouville pada Bab 1D sangat menguntungkan. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap G_raw(x, ξ) harus simetris meskipun terdapat suku konveksi +2u'.</p>

  </details>

  <details>
  <summary><h3>D. Menguji Simetri sebagai Detektor Kesalahan Hitung</h3></summary>

  <p><strong>Catatan:</strong> Menjadikan pemeriksaan simetri G(x, ξ) = G(ξ, x) sebagai tes diagnostik cepat untuk menangkap kekeliruan aljabar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tes tukar variabel x ↔ ξ untuk mendeteksi kesalahan cabang, faktor ξ, atau salah tulis indeks.</p>

  <h4>Poin bahasan</h4>
  <p>Tes substitusi titik uji tak simetris (misal x = 0,2, ξ = 0,7); tes kesamaan ekspresi simbolik x_< dan x_>.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika operator swa-adjoin menghasilkan G(x₁, ξ₁) ≠ G(ξ₁, x₁) untuk suatu pasangan (x₁, ξ₁), maka konstruksi dipastikan salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua angka berbeda yang tidak berada di titik tengah (hindari x = ξ atau x + ξ = L); hitung nilai dari cabang kiri dan tukar nilainya untuk cabang kanan; periksa apakah kedua angka identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang mahasiswa memperoleh G_salah = x(1 − ξ)/2 untuk x < ξ dan x(1 − ξ) untuk x > ξ; uji (0,2; 0,7) memberi 0,03 sedangkan (0,7; 0,2) memberi 0,56 sehingga langsung ketahuan salah. Latihan: uji simetri pada rumus Dirichlet berkoefisien variabel di Bab 4D.</p>

  <h4>Batas Cakupan</h4>
  <p>Tes ini perlu tetapi tidak cukup sendirian (tidak mendeteksi kesalahan pengali konstanta global seperti 2×G).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi empat titik pada Bab 2E dan daftar kesalahan umum Bab 13. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji pasangan titik simetris seperti (0,5; 0,5) atau (0,2; 0,8) yang dapat menyembunyikan kekeliruan pertukaran variabel.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Positivitas dan Prinsip Maksimum Sederhana</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan implikasi langsung dari tanda G(x, ξ) ≥ 0 terhadap arah respon solusi saat gaya f(x) ≥ 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan nonnegativitas fungsi Green untuk menyimpulkan tanda solusi u(x) tanpa menghitung integral secara eksak.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi sifat positivitas G(x, ξ) ≥ 0; perbandingan dengan kasus Helmholtz di mana G berubah tanda; hubungan dengan prinsip maksimum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G(x, ξ) ≥ 0 pada [a, b]² dan f(x) ≥ 0 pada [a, b], maka u(x) = ∫_a^b G(x, ξ)f(ξ) dξ ≥ 0 di seluruh [a, b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda u₁(x), u₂(x), dan penyebut C = pW; bila G selalu ≥ 0, gunakan batas atas u(x) ≤ M ∫ G(x, ξ) dξ untuk f(x) ≤ M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = f(x) pada [0, 1] dengan 0 ≤ f(x) ≤ 4, karena G ≥ 0 dan ∫ G(0,5; ξ) dξ = 0,125, langsung dijamin 0 ≤ u(0,5) ≤ 0,5 tanpa mengetahui bentuk f(x). Latihan: tentukan batas atas lendutan kawat di x = 0,25 bila 0 ≤ f(x) ≤ 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas batas global sederhana berbasis tanda G; teorema perbandingan Sturm dan prinsip maksimum PDE penuh berada di Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penaksiran cepat pada Bab 17 (menaksir lendutan di satu titik). Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan G ≥ 0 berlaku juga pada persamaan Helmholtz -u'' − k²u untuk k besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Fungsi Green untuk orde tinggi</h2></summary>

<p><em>Konteks bab:</em> Bab 8 membahas <strong>Fungsi Green untuk orde tinggi</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Syarat Sambung untuk Operator Orde n</h3></summary>

  <p><strong>Catatan:</strong> Memperluas kerangka loncatan turunan dari orde dua ke persamaan diferensial linier orde n (terutama n = 4).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat kontinuitas turunan ke-0 sampai ke-(n−2) dan loncatan turunan ke-(n−1) untuk operator orde n.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk umum L[u] = a_n(x)u^{(n)} + ... + a_0(x)u = δ(x − ξ); kontinuitas G, G', ..., G^{(n−2)}; loncatan tunggal pada turunan ke-(n−1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada x = ξ: [G^{(k)}]_ξ = 0 untuk k = 0, 1, ..., n − 2, dan [G^{(n−1)}]_ξ = 1/a_n(ξ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan L_x[G] = δ(x − ξ) pada [ξ − ε, ξ + ε]; gunakan alasan bahwa turunan orde lebih rendah harus tetap berhingga sehingga tak boleh melompat; isolasi loncatan pada turunan tertinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk operator balok Euler-Bernoulli EI y'''' = δ(x − ξ) (n = 4), G, G', dan G'' semuanya kontinu di x = ξ, sedangkan G'''(ξ⁺) − G'''(ξ⁻) = +1/EI. Latihan: tuliskan syarat sambung lengkap di x = ξ untuk operator orde tiga u''' − u = δ(x − ξ).</p>

  <h4>Batas Cakupan</h4>
  <p>Menangani kasus satu dimensi dengan koefisien a_n(x) tak nol dan kontinu pada [a, b].</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan generalisasi langsung dari Bab 3B ke masalah balok di subbab B–D dan Bab 16. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin kebiasaan orde dua dengan membuat loncatan pada G' atau G'', bukan pada G^{(n−1)}.</p>

  </details>

  <details>
  <summary><h3>B. Model Balok Euler-Bernoulli EI y'''' = q(x)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan persamaan orde empat terpenting di bidang teknik sipil dan mesin serta arti fisis setiap turunannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan empat tingkat turunan fungsi Green balok dengan lendutan, kemiringan, momen lentur, dan gaya geser.</p>

  <h4>Poin bahasan</h4>
  <p>Defleksi y, rotasi θ = y', momen lentur M = EI y'', dan gaya geser V = −(EI y'')' = −EI y'''; alasan fisis loncatan gaya geser di titik beban P.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L[y] = (EI y'')'' = q(x); untuk EI konstan, EI G''''(x, ξ) = δ(x − ξ) dengan syarat sambung [G] = [G'] = [G''] = 0 dan [G'''] = 1/EI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan jenis tumpuan ke syarat batas: sendi/engsel (y = 0, y'' = 0), jepit (y = 0, y' = 0), ujung bebas (y'' = 0, y''' = 0); susun polinomial kubik di kiri dan kanan ξ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah beban titik satuan di ξ pada balok menyebabkan gaya geser V melompat sebesar −1 melewati x = ξ, sedangkan lendutan, kemiringan, dan momen lentur tetap kontinu. Latihan: tuliskan pasangan syarat batas untuk balok kantilever yang dijepit di x = 0 dan bebas di x = L.</p>

  <h4>Batas Cakupan</h4>
  <p>Model teori balok ramping Euler-Bernoulli (lendutan kecil, mengabaikan deformasi geser Timoshenko).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus teknis bagi Bab 16 (soal cerita balok beban terpusat) dan Bab 18 (lendutan pelat satu dimensi). Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara syarat ujung sendi (M = 0 ⇒ y'' = 0) dan ujung jepit (θ = 0 ⇒ y' = 0).</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi Fungsi Green Balok Tumpuan Sederhana</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan secara eksplisit kernel lendutan balok tumpuan sederhana (simply supported) yang sangat sering dipakai dalam desain struktur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun G(x, ξ) untuk EI y'''' = q(x) dengan y(0) = y''(0) = y(L) = y''(L) = 0 dan menguji rumus klasik PL³/(48EI).</p>

  <h4>Poin bahasan</h4>
  <p>Polinomial kubik potongan; sifat simetri G(x, ξ) = G(ξ, x); pemeriksaan turunan keempat = 0 di kedua segmen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ x ≤ ξ ≤ L: G(x, ξ) = x(L − ξ)(L² − x² − (L − ξ)²) / (6 EI L); untuk x ≥ ξ tukar x dan ξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan y_L(x) = a₁x + a₃x³ (memenuhi y(0) = y''(0) = 0) dan y_R(x) = b₁(L−x) + b₃(L−x)³; selesaikan 4 persamaan sambung di x = ξ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk beban titik P = 12 kN di tengah L = 4 m dengan EI = 1600 kN·m², x = ξ = 2 memberi G(2, 2) = 2·2·(16 − 4 − 4)/(6·1600·4) = 32/38400 = 1/1200, sehingga y(2) = 12/1200 = 0,01 m = 10 mm, tepat sama dengan PL³/(48EI). Latihan: verifikasi G'' kontinu dan G'''(ξ⁺) − G'''(ξ⁻) = 1/EI di x = ξ = L/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk EI konstan sepanjang bentang [0, L]; untuk EI(x) berubah-ubah perlu integrasi numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 16 dan tabel referensi Bab 12. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktor 6 EI L atau salah tanda pada suku x² + (L − ξ)².</p>

  </details>

  <details>
  <summary><h3>D. Konstruksi Fungsi Green Balok Kantilever</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan fungsi Green balok kantilever (jepit di x = 0, bebas di x = L) yang sangat sederhana dan elegan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun G(x, ξ) kantilever serta memverifikasi lendutan maksimum di ujung bebas PL³/(3EI).</p>

  <h4>Poin bahasan</h4>
  <p>Syarat jepit y(0) = y'(0) = 0; syarat ujung bebas y''(L) = y'''(L) = 0; sifat bahwa ruas kanan (x ≥ ξ) adalah garis lurus tanpa momen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ x ≤ ξ: G(x, ξ) = x²(3ξ − x) / (6 EI); untuk ξ ≤ x ≤ L: G(x, ξ) = ξ²(3x − ξ) / (6 EI).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa untuk x > ξ tidak ada gaya atau momen di ujung bebas, sehingga G'' = 0 dan G''' = 0; integralkan mundur dari ξ ke 0 dengan syarat y(0) = y'(0) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila beban satuan dipasang di ujung bebas ξ = L, lendutan di x = L adalah G(L, L) = L²(2L)/(6EI) = L³/(3EI). Untuk L = 3 m, EI = 900 kN·m², P = 10 kN: y(3) = 10 × 27 / 2700 = 0,1 m. Latihan: hitung lendutan di ujung bebas x = 3 m jika beban 10 kN dipindah ke tengah bentang ξ = 1,5 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan beban statis transversal; tidak membahas getaran bebas atau tekuk Euler balok kantilever.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan betapa sederhananya struktur G ketika salah satu ujung bebas sehingga beban tak merambat balik. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus y_maks = PL³/(3EI) padahal beban dipasang di titik tengah ξ = L/2, bukan di ujung bebas.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Faktorisasi Operator Orde Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teknik cerdas memecah operator orde empat menjadi dua masalah orde dua berurutan bila syarat batasnya mengizinkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung solusi balok tumpuan sederhana dengan dua kali penerapan fungsi Green Dirichlet orde dua.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi EI y'''' = q menjadi −M'' = q dan −EI y'' = M; komposisi kernel G_4(x, ξ) = (1/EI) ∫_0^L G_2(x, s) G_2(s, ξ) ds.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika syarat batas sama-sama Dirichlet pada y dan M = −EI y'', maka operator orde empat adalah kuadrat operator orde dua: L_4 = L_2 ∘ L_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan −M'' = q dengan M(0) = M(L) = 0 menggunakan G_2; lalu selesaikan −EI y'' = M dengan y(0) = y(L) = 0 menggunakan G_2 lagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan q(x) = q_0 konstan, tahap 1 memberi M(x) = q_0 x(L − x)/2; tahap 2 memberi y(L/2) = 5 q_0 L⁴ / (384 EI). Latihan: uji bahwa y(x) tersebut memenuhi y(0) = y''(0) = 0 dan EI y'''' = q_0.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik faktorisasi langsung ini gagal untuk balok jepit-jepit atau kantilever karena syarat batas M tidak homogen di ujung jepit.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara erat seluruh teori Bab 4 ke Bab 8 dan mengurangi beban aljabar pada Bab 16 &amp; 18. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktorisasi M(0) = M(L) = 0 pada ujung jepit, padahal di ujung jepit justru momen lentur tidak bernilai nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Green dan spektrum</h2></summary>

<p><em>Konteks bab:</em> Bab 9 membahas <strong>Fungsi Green dan spektrum</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Ekspansi Fungsi Green dalam Deret Fungsi Eigen</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan konstruksi potongan tertutup (Bab 2–5) dengan representasi spektral deret Sturm-Liouville dari Buku 30.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis fungsi Green sebagai deret bilinear fungsi eigen ortonormal G(x, ξ) = Σ φ_n(x)φ_n(ξ) / λ_n.</p>

  <h4>Poin bahasan</h4>
  <p>Basis ortonormal {φ_n} dengan L[φ_n] = λ_n w φ_n; ekspansi delta δ(x − ξ) = w(x) Σ φ_n(ξ)φ_n(x); syarat semua λ_n ≠ 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = Σ_{n=1}^∞ φ_n(x)φ_n(ξ) / λ_n (untuk berat w(x) = 1); bentuk dua representasi (tertutup dan deret) menghasilkan identitas jumlah deret menarik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pasangan (λ_n, φ_n) ter-normalisasi; ekspansikan G(x, ξ) = Σ c_n(ξ)φ_n(x); substitusi ke L_x[G] = δ(x − ξ) dan gunakan ortonormalitas untuk memperoleh c_n(ξ) = φ_n(ξ)/λ_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = f pada [0, 1] Dirichlet, λ_n = n²π² dan φ_n(x) = √2 sin(nπx), sehingga G(x, ξ) = (2/π²) Σ_{n=1}^∞ [sin(nπx)sin(nπξ)/n²]. Di x = ξ = 0,5, suku pertama saja memberi 2/π² ≈ 0,2026 (mendekati nilai eksak 0,25). Latihan: tambahkan suku n = 3 dan lihat konvergensinya ke 0,25 (0,2252).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas masalah reguler dengan spektrum diskret; spektrum kontinu pada domain tak hingga berada di luar ruang lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis Buku 30 (Sturm-Liouville) dan Bab 4–5 Buku 31 menjadi satu gambaran spektral utuh. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi fungsi eigen (melupakan faktor √(2/L)) sehingga seluruh deret meleset oleh faktor konstanta.</p>

  </details>

  <details>
  <summary><h3>B. Resolvens (L − λI)⁻¹ dan Kutub di Nilai Eigen</h3></summary>

  <p><strong>Catatan:</strong> Memandang fungsi Green berparameter λ sebagai kernel integral resolvens yang meledak tepat ketika λ mendekati nilai eigen λ_n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan lokasi singularitas (kutub sederhana) dari G(x, ξ; λ) secara langsung dengan nilai eigen operator L.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi resolvens R_λ = (L − λI)⁻¹; bentuk deret G(x, ξ; λ) = Σ φ_n(x)φ_n(ξ)/(λ_n − λ); residu di kutub λ = λ_n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada λ → λ_k: G(x, ξ; λ) ≈ φ_k(x)φ_k(ξ) / (λ_k − λ) + bagian reguler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk fungsi Green untuk operator tergeser L − λw; periksa akar penyebut Wronskian terhadap λ; setiap akar sederhana adalah satu nilai eigen λ_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Bab 4B, G(x, ξ; k²) = sin(kx_<)sin(k(L − x_>)) / [k sin(kL)]; penyebut nol tepat saat k = nπ/L atau λ = n²π²/L². Latihan: identifikasi seluruh nilai eigen positif dari penyebut fungsi Green Neumann -u'' − k²u bersyarat u'(0) = u'(L) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kutub difokuskan pada nilai eigen sederhana satu dimensi tanpa teori variabel kompleks mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara mendalam mengapa resonansi terjadi pada Bab 4B dan Bab 5A. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira k = 0 pada rumus sin(kx_<)sin(k(L−x_>))/[k sin(kL)] adalah kutub (nilai eigen); padahal limit k → 0 adalah terhingga x_<(L − x_>)/L.</p>

  </details>

  <details>
  <summary><h3>C. Inversi Operator Kompak dan Kesetaraan Nilai Eigen</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan sudut pandang aljabar fungsional ringan: menyelesaikan L[u] = λu setara dengan persamaan integral Fredholm u = λ ∫ G u dξ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah masalah nilai eigen diferensial menjadi masalah nilai eigen integral dengan kernel simetris kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Operator integral K[u](x) = ∫_a^b G(x, ξ)u(ξ) dξ; hubungan nilai eigen μ_n = 1/λ_n; sifat swa-adjoin dan kekompakan intuitif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L[u] = λu ⇔ u = λ K[u] ⇔ K[u] = μu dengan μ = 1/λ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan L[u] = λu dengan operator invers K (integrasi terhadap G); perhatikan bahwa syarat batas homogen otomatis terkandung di dalam definisi kernel G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk G Dirichlet pada [0, 1], nilai eigen terbesar operator integral K adalah μ₁ = 1/π² ≈ 0,1013 dengan fungsi eigen sin(πx). Latihan: gunakan jejak (trace) ∫_0^1 G(x, x) dx = 1/6 untuk memeriksa identitas Σ 1/(n²π²) = 1/6.</p>

  <h4>Batas Cakupan</h4>
  <p>Disajikan secara operasional untuk mahasiswa S1 tanpa membuktikan teorema spektral operator kompak penuh di ruang L².</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam intuisi spektral Buku 30 dan menautkan teori nilai eigen ke metode numerik integral. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai eigen μ dari operator integral K sama dengan λ, alih-alih kebalikannya 1/λ.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Jumlah Deret Eksak dengan Identitas Jejak</h3></summary>

  <p><strong>Catatan:</strong> Menampilkan salah satu aplikasi paling memuaskan dari fungsi Green: menurunkan rumus jumlah deret klasik seperti masalah Basel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kesamaan bentuk tertutup dan deret eigen G(x, ξ) untuk mengevaluasi jumlah deret trigonometrik dan aljabar.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi G(x, x) dan integrasi jejak ∫_a^b G(x, x) dx = Σ 1/λ_n; identitas Parseval untuk ∫∫ G²(x, ξ) dx dξ = Σ 1/λ_n².</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_a^b G(x, x) dx = Σ_{n=1}^∞ 1/λ_n (selama deret konvergen dan w(x) = 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung G(x, x) dari rumus potongan Bab 4–5; integralkan terhadap x dari a ke b; samakan hasilnya dengan jumlah kebalikan nilai eigen 1/λ_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = f Dirichlet pada [0, 1], ∫_0^1 x(1 − x) dx = 1/6 = Σ_{n=1}^∞ 1/(n²π²), langsung membuktikan identitas terkenal Basel Σ 1/n² = π²/6. Latihan: gunakan G(x, ξ) = min(x, ξ) pada [0, 1] untuk membuktikan Σ_{n=0}^∞ 1/(2n+1)² = π²/8.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat konvergensi mutlak deret jejak terpenuhi otomatis untuk operator reguler orde dua satu dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan verifikasi silang yang tak terbantahkan antara representasi tertutup dan representasi deret eigen. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor w(x) ketika menghitung jejak pada masalah Sturm-Liouville dengan fungsi berat tak konstan.</p>

  </details>

  <details>
  <summary><h3>E. Catatan Singkat Masalah Singular dan Domain Tak Hingga</h3></summary>

  <p><strong>Catatan:</strong> Memberi gambaran ringkas bagaimana teori spektrum dan fungsi Green bertransformasi pada selang tak hingga (−∞, ∞).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bentuk fungsi Green ruang bebas (free-space) untuk operator -u'' + k²u = δ(x − ξ) pada garis riil.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat peluruhan u(x) → 0 saat |x| → ∞; fungsi Green ruang bebas G(x, ξ) = e^{−k|x−ξ|}/(2k); pergeseran dari deret eigen menjadi integral Fourier.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk -u'' + k²u = δ(x − ξ) pada ℝ dengan k > 0 dan u(±∞) = 0: G(x, ξ) = e^{−k|x − ξ|} / (2k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih u₁ = e^{kx} (meluruh di −∞) dan u₂ = e^{−kx} (meluruh di +∞); hitung W = −2k; terapkan rumus Bab 2C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk k = 1 dan ξ = 0, G(x, 0) = 0,5 e^{−|x|}; puncak di x = 0 adalah 0,5 dan loncatan turunan adalah −0,5 − (+0,5) = −1. Latihan: verifikasi bahwa limit L → ∞ dari G Dirichlet pada [−L/2, L/2] menuju e^{−k|x−ξ|}/(2k).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya satu pengantar transisi menuju cabang 08 (PDE); transformasi Fourier dan distribusi tidak diulas penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 31 dengan kajian gelombang dan difusi ruang bebas pada Buku 32–34. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis syarat batas u(±∞) = 0 untuk Helmholtz -u'' − k²u tanpa syarat radiasi Sommerfeld sehingga solusi tak tunggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Membandingkan dengan variasi parameter</h2></summary>

<p><em>Konteks bab:</em> Bab 10 membahas <strong>Membandingkan dengan variasi parameter</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Kesetaraan Aljabar antara Variasi Parameter dan Fungsi Green</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kedua metode menggunakan dua solusi bebas linier dan pembagi Wronskian yang persis sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah rumus solusi partikular variasi parameter menjadi representasi integral fungsi Green.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi partikular u_p(x) = −u₁∫(u₂f/W)dx + u₂∫(u₁f/W)dx; pengubahan batas tak tentu menjadi batas tentu [a, x] dan [x, b].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memilih batas bawah integral pada a dan b sehingga u_p otomatis memenuhi B_a[u_p] = B_b[u_p] = 0, variasi parameter tereduksi tepat menjadi u(x) = ∫_a^b G(x, ξ)f(ξ) dξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari rumus variasi parameter standar; ganti integral tak tentu dengan ∫_a^x untuk u₁ dan −∫_x^b untuk u₂; gabungkan di bawah satu tanda integral untuk mengekstrak kernel G(x, ξ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = f(x) pada [0, 1] dengan u₁ = x, u₂ = 1 − x, dan W = −1, variasi parameter batas tentu langsung memberi u(x) = (1 − x)∫_0^x ξf(ξ) dξ + x∫_x^1 (1 − ξ)f(ξ) dξ. Latihan: turunkan kesetaraan yang sama untuk -u'' + u = f(x) pada [0, L].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk operator linier satu dimensi; variasi parameter tidak langsung diperluas ke PDE multidimensi seperti halnya fungsi Green.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi sistem &amp; ODE orde dua (Buku 10 dan Buku 19) dengan konstruksi Bab 2 Buku 31. Sumber: Boyce, DiPrima, &amp; Meade (2017); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi Green dan variasi parameter menghasilkan jawaban akhir berbeda untuk soal yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan Batas Integrasi: Masalah Nilai Awal vs. Nilai Batas</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara tajam perbedaan struktur integral antara IVP (satu titik pangkal) dan BVP (dua titik ujung).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih batas integrasi yang tepat sesuai apakah syarat yang diberikan adalah syarat awal atau syarat batas.</p>

  <h4>Poin bahasan</h4>
  <p>Batas [x₀, x] pada IVP vs. [a, x] dan [x, b] pada BVP; peran u_h(x) pada IVP vs. pengangkatan batas pada BVP.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>IVP: u_p(x) = ∫_{x₀}^x [u₂(x)u₁(ξ) − u₁(x)u₂(ξ)] / [a₂(ξ)W(ξ)] f(ξ) dξ; BVP: dua cabang potongan dengan u₁ memenuhi batas kiri dan u₂ batas kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi lokasi syarat yang diketahui; jika keduanya di x₀ gunakan variasi parameter IVP; jika terbagi di a dan b gunakan fungsi Green BVP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk u'' + u = f(t) dengan u(0) = u'(0) = 0, kernel IVP adalah sin(t − ξ) pada [0, t]. Jika syaratnya u(0) = u(π/2) = 0, kernel BVP berubah menjadi sin(x_<)cos(x_>). Latihan: hitung solusi untuk f = 1 pada kedua kasus dan bandingkan nilainya di titik tengah π/4.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada masalah orde dua satu dimensi; tidak membahas masalah nilai batas tiga titik.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali perbedaan kausalitas yang diperkenalkan di Bab 3D. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas [0, x] saat menyelesaikan masalah nilai batas dua ujung, lalu terkejut ketika u(L) ≠ 0.</p>

  </details>

  <details>
  <summary><h3>C. Kapan Memilih Variasi Parameter vs. Fungsi Green</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan panduan keputusan praktis berdasarkan apakah pembaca menghadapi satu suku f(x) atau banyak skenario beban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan metode yang paling hemat waktu untuk soal satu beban tunggal versus soal banyak beban uji atau beban titik.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria biaya hitung; keunggulan fungsi Green pada analisis sensitivitas beban (load sweep); keunggulan variasi parameter pada satu f(x) sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika N skenario beban f₁, ..., f_N diuji pada operator L yang sama: fungsi Green hanya dibangun 1 kali lalu diintegralkan N kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung apakah soal menuntut solusi umum untuk banyak f(x), memuat delta Dirac, atau membutuhkan sifat simetri/estimasi batas; jika ya, utamakan fungsi Green.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila teknisi ingin membandingkan lendutan akibat 10 posisi beban titik berbeda pada satu balok, cukup evaluasi 10 kali G(x, ξ_k) tanpa mengulang variasi parameter 10 kali. Latihan: pilih metode terbaik untuk menyelesaikan u'' + u = sec(x) tunggal versus -u'' = Σ P_k δ(x − x_k).</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan efisiensi analitis dan konseptual, bukan tolok ukur komputasi numerik skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca menyusun strategi ujian dan rekayasa sebelum masuk ke Bab 14–18. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu membangun fungsi Green lengkap hanya untuk satu soal koefisien tak tentu sederhana seperti -u'' + u = e^{2x}.</p>

  </details>

  <details>
  <summary><h3>D. Menangani Faktor Pembagi Koefisien Utama a₂(x)</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti sumber kekeliruan paling sering saat membandingkan rumus variasi parameter buku teks dengan rumus Sturm-Liouville.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari hilangnya faktor pembagi a₂(ξ) atau p(ξ) saat berpindah antara dua formulasi.</p>

  <h4>Poin bahasan</h4>
  <p>Konvensi a₂(x)u'' + a₁(x)u' + a₀(x)u = f(x) vs. -(p(x)u')' + q(x)u = f_SL(x); faktor konversi f_SL = −(p/a₂)f.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G_SL dibangun untuk −(pu')' + qu = δ, maka solusi untuk a₂u'' + a₁u' + a₀u = f adalah u(x) = ∫_a^b [−p(ξ)/a₂(ξ)] G_SL(x, ξ) f(ξ) dξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa koefisien di depan u''; bagi kedua ruas dengan a₂(x) sebelum memakai rumus variasi parameter biasa, atau konversikan seluruh ruas termasuk f(x) ke bentuk Sturm-Liouville.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x²u'' + 2xu' = −f(x) pada [1, 2], karena sudah setara −(x²u')' = f(x), tidak ada faktor pengali tambahan pada f(x). Sebaliknya untuk x²u'' + 2xu' = g(x), harus dipakai f = −g(x). Latihan: selesaikan 2u'' = −1 pada [0, 1] dengan u(0) = u(1) = 0 (hasil x(1−x)/4).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku selama a₂(x) ≠ 0 pada seluruh selang [a, b].</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan Bab 1D (konversi Sturm-Liouville) dengan Bab 10A dan daftar kesalahan umum Bab 13. Sumber: Boyce, DiPrima, &amp; Meade (2017); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan angka pembagi 2 pada persamaan -2u'' = f sehingga seluruh solusi bernilai dua kali lipat terlalu besar.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Tiga Metode Klasik</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 10 dengan matriks perbandingan tegas antara koefisien tak tentu, variasi parameter, dan fungsi Green.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketiga metode dari aspek cakupan operator, dukungan delta Dirac, penanganan syarat batas, dan keterpakaian ulang.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan terstruktur 4 kriteria; posisi masing-masing metode dalam alur belajar Persamaan Diferensial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien tak tentu: terbatas pada f polinomial/eksponensial/trigonometri; Variasi parameter: umum untuk satu f; Fungsi Green: kernel reusable, alami untuk BVP dan δ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiga pertanyaan cepat: (1) Apakah koefisien konstan? (2) Apakah f mengandung δ atau berubah-ubah? (3) Apakah masalah berupa BVP? Gunakan jawabannya untuk memilih metode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk u'' − u = 3e^{2x} (IVP), koefisien tak tentu selesai 3 baris; untuk −u'' = δ(x − 0,3) (BVP), fungsi Green langsung selesai 1 baris. Latihan: klasifikasikan 4 soal campuran ke dalam metode tercepat masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan komparatif tanpa menurunkan rumus baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup jembatan metodologis menuju tafsiran fisis (Bab 11) dan tabel (Bab 12). Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi Green menggantikan sepenuhnya metode lain di semua situasi sehingga membuat soal sederhana menjadi bertele-tele.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tafsiran fisis fungsi Green</h2></summary>

<p><em>Konteks bab:</em> Bab 11 membahas <strong>Tafsiran fisis fungsi Green</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Fungsi Green sebagai Fungsi Pengaruh (Influence Function)</h3></summary>

  <p><strong>Catatan:</strong> Menghidupkan simbol G(x, ξ) menjadi konsep mekanika dan fisika yang sangat konkret dan mudah dibayangkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan nilai, tanda, dan satuan fisik dari G(x, ξ) dalam berbagai sistem satu dimensi.</p>

  <h4>Poin bahasan</h4>
  <p>Arti dua argumen: x sebagai titik pengamatan (respon) dan ξ sebagai titik pembebanan (sumber); fungsi pengaruh lendutan, suhu, dan tegangan listrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u(x) = ∫_a^b G(x, ξ) f(ξ) dξ ⇒ satuan [G] = [u] / ([f]·[x]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan analisis dimensi pada persamaan L[u] = δ(x − ξ) dengan mengingat satuan [δ(x − ξ)] = 1/[x]; cocokkan hasilnya dengan satuan mekanika sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kawat tegang −T u'' = f(x) (satuan f: N/m, u: m), satuan G(x, ξ) adalah m/N (lendutan per satuan gaya titik). Untuk T = 100 N dan L = 1 m, puncak G(0,5; 0,5) = 0,25/100 = 0,0025 m/N = 2,5 mm/N. Latihan: tentukan satuan G(x, ξ) pada persamaan balok EI y'''' = q(x) (hasil m/N).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rezim linier (gaya sebanding dengan respon); respon tak linier tidak memenuhi superposisi fungsi pengaruh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman intuitif sebelum memasuki soal cerita balok Bab 16 dan pelat Bab 18. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satuan δ(x − ξ) tidak berdimensi; padahal ∫ δ dx = 1 mewajibkan [δ] = 1/[x].</p>

  </details>

  <details>
  <summary><h3>B. Konduksi Kalor Tunak pada Batang dengan Sumber Titik</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan masalah Poisson 1D −(k u')' = Q(x) dengan profil suhu segitiga akibat pemanas titik di dalam batang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan kemiringan kiri dan kanan grafik fungsi Green sebagai arah dan besar aliran fluks kalor ke kedua ujung batang.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum Fourier q_fluks = −k u'(x); loncatan fluks sebesar 1 W tepat di pemanas titik ξ; ujung Dirichlet sebagai bak kalor suhu tetap vs. Neumann sebagai ujung terisolasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk −k u'' = δ(x − ξ), fluks ke kanan adalah −k G'(ξ⁺) dan ke kiri adalah +k G'(ξ⁻); jumlah keduanya tepat 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung gradien kiri dan kanan dari fungsi Green Dirichlet; kalikan dengan k untuk memperoleh pembagian daya kalor yang keluar di ujung kiri vs. ujung kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batang [0, 1] dengan k = 1 dan ujung suhu 0 diberi pemanas 1 W di ξ = 0,2. Gradien kiri = +0,8 dan kanan = −0,2, sehingga 0,8 W (80%) mengalir ke ujung dekat x = 0 dan 0,2 W (20%) ke ujung jauh x = 1. Latihan: jelaskan pembagian aliran kalor bila pemanas diletakkan di ξ = 0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kondisi tunak (steady-state); evolusi suhu sementara menuju tunak dibahas di cabang 08 (PDE parabolik).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi makna fisis bagi syarat sambung fluks Bab 3C dan syarat kompatibilitas Neumann Bab 5A. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira panas terbagi rata 50%–50% ke kedua ujung meskipun pemanas diletakkan sangat dekat ke salah satu ujung.</p>

  </details>

  <details>
  <summary><h3>C. Tali dan Membran 1D di Bawah Beban Terpusat</h3></summary>

  <p><strong>Catatan:</strong> Menerangkan mengapa bentuk profil tali bertegangan T di bawah gaya titik membentuk sudut tajam sementara balok lentur melengkung halus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keseimbangan gaya transversal pada tali (lompatan kemiringan) dan balok (lompatan gaya geser).</p>

  <h4>Poin bahasan</h4>
  <p>Keseimbangan gaya vertikal tali T(u'(ξ⁺) − u'(ξ⁻)) = −P; keseimbangan sudut; ketidakadaan kekakuan lentur pada tali ideal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk −T u'' = P δ(x − ξ), perubahan kemiringan tepat Δu' = −P/T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar diagram benda bebas potongan kecil tali di sekitar x = ξ; proyeksikan gaya tegangan T ke arah vertikal untuk memulihkan syarat loncatan turunan Bab 3B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat tegang L = 2 m, T = 50 N ditarik beban P = 5 N di tengah ξ = 1 m; sudut patahan memenuhi Δu' = −5/50 = −0,1 rad sehingga kemiringan kiri +0,05 dan kanan −0,05, serta lendutan tengah 0,05 m. Latihan: hitung lendutan tengah bila tegangan T digandakan menjadi 100 N.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan sudut kecil (sin θ ≈ tan θ ≈ u'); tegangan kawat diasumsikan tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik mengapa syarat loncatan berada di turunan pertama untuk tali dan turunan ketiga untuk balok. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 1/T sehingga menaksir lendutan kawat terlalu besar atau terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Potensial Elektrostatik Satu Dimensi dan Muatan Lembaran</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan fungsi Green −ε₀ φ'' = δ(x − ξ) dengan potensial listrik di antara dua pelat konduktor paralel yang dibumikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan loncatan turunan G' sebagai diskontinuitas medan listrik E = −φ' melintasi bidang bermuatan tipis.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan Poisson elektrostatik 1D; hubungan medan listrik E = −dφ/dx; kondisi batas pelat konduktor φ(0) = φ(d) = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang muatan rapat σ di x = ξ: E(ξ⁺) − E(ξ⁻) = σ/ε₀ ⇔ −[φ'(ξ⁺) − φ'(ξ⁻)] = σ/ε₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi p(x) = ε₀ dan beban sumber f(x) = ρ(x); manfaatkan G(x, ξ) = x_<(d − x_>)/(ε₀ d) untuk mencari profil potensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua pelat berjarak d = 0,02 m dengan selembar muatan di tengah ξ = 0,01 m menghasilkan puncak potensial G·σ = σd/(4ε₀) = 0,005σ/ε₀. Latihan: tentukan nilai medan listrik di sebelah kiri dan kanan lembaran muatan jika ξ = 0,005 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Geometri ideal satu dimensi (pelat tak hingga); efek tepi (fringing) dua dimensi berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan universalitas satu fungsi Green yang sama untuk mekanika, kalor, dan elektrostatika. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda medan listrik E = −φ' saat membaca kemiringan grafik potensial G.</p>

  </details>

  <details>
  <summary><h3>E. Superposisi Energi dan Makna Kestabilan Sifat Positif</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan makna energi potensial elastis dari integral u(x)f(x) dan sifat positif definit kernel G(x, ξ).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan energi kerja luar W = ½ ∫∫ G(x, ξ)f(x)f(ξ) dx dξ dengan tanda positif nilai eigen operator L.</p>

  <h4>Poin bahasan</h4>
  <p>Kerja luar W = ½ ∫ f(x)u(x) dx; bentuk kuadratik kernel Green; syarat kestabilan statis ketika seluruh λ_n > 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>W = ½ ∫_a^b ∫_a^b G(x, ξ) f(x) f(ξ) dx dξ > 0 untuk setiap f ≢ 0 bila semua nilai eigen L positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan representasi integral u ke ekspresi energi ½ ∫ f u dx; tafsirkan positivity G sebagai jaminan sistem menyerap energi positif saat dibebani.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kawat [0, 1] dengan beban tunggal P = 2 di ξ = 0,5, energi elastisnya adalah W = ½ P² G(0,5; 0,5) = ½(4)(0,25) = 0,5 J. Latihan: hitung kerja luar untuk dua beban titik P₁ = 2 di 0,25 dan P₂ = 2 di 0,75 dengan memasukkan suku silang G(0,25; 0,75).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar intuisi energi; formulasi variasional penuh (Rayleigh-Ritz) berada di cabang analisis lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan mengaitkan sifat spektral Bab 9 dan simetri Bab 7 ke prinsip energi mekanika. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan suku interaksi silang 2P₁P₂G(x₁, x₂) saat menghitung energi total dua beban titik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel fungsi Green sederhana</h2></summary>

<p><em>Konteks bab:</em> Bab 12 membahas <strong>Tabel fungsi Green sederhana</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Tabel Kasus Operator -u'' = f(x) pada [0, L]</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun empat kombinasi syarat batas terpenting untuk operator Poisson 1D dalam satu rujukan siap pakai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tabel fungsi Green -u'' = f(x) secara akurat tanpa keliru memilih syarat batas ujung.</p>

  <h4>Poin bahasan</h4>
  <p>Rangkuman 4 kasus: Dirichlet-Dirichlet, Dirichlet-Neumann, Neumann-Dirichlet, dan Neumann-Neumann termodifikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D-D: x_<(L−x_>)/L; D-N: x_<; N-D: L − x_>; N-N (termodifikasi): (x²+ξ²)/(2L) − x_> + L/3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan syarat batas di x = 0 dan x = L terlebih dahulu; baca rumus G(x, ξ) yang sesuai; selalu verifikasi satu titik uji untuk memastikan tidak salah salin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L = 4 dan N-D (u'(0) = 0, u(4) = 0), uji (x, ξ) = (1, 3): G = 4 − 3 = 1; cek batas di x = 4: G(4, 3) = 4 − 4 = 0 dan di x = 0: G'(0, 3) = 0. Latihan: hitung nilai G(1, 3) pada keempat kasus untuk L = 4 dan susun dalam urutan membesar.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh rumus memakai konvensi -u'' = f(x) pada [0, L] dengan koefisien p = 1.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum hasil penurunan lengkap Bab 4 dan Bab 5 menjadi alat kerja cepat untuk Bab 14–17. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus D-N (x_<) untuk soal N-D atau memakai rumus N-N termodifikasi tanpa memeriksa syarat kompatibilitas ∫ f dx = 0.</p>

  </details>

  <details>
  <summary><h3>B. Tabel Kasus Reaksi-Difusi -u'' + k²u = f(x)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan padanan tabel untuk operator Helmholtz termodifikasi (+k²u) pada berbagai syarat batas homogen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih dan memeriksa fungsi Green -u'' + k²u = f(x) pada [0, L] dan domain tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Rangkuman D-D, N-N, D-N, dan ruang bebas ℝ; verifikasi limit k → 0 untuk setiap entri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D-D: sinh(kx_<)sinh(k(L−x_>))/[k sinh(kL)]; N-N: cosh(kx_<)cosh(k(L−x_>))/[k sinh(kL)]; D-N: sinh(kx_<)cosh(k(L−x_>))/[k cosh(kL)]; ℝ: e^{−k|x−ξ|}/(2k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keberadaan parameter k > 0; pilih pasangan sinh/cosh yang sesuai dengan ujung Dirichlet (sinh) atau Neumann (cosh); cek penyebut k sinh(kL) atau k cosh(kL).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk D-N pada [0, 1] dengan k = 1, G(0, 0,5) = 0 dan G'(1, 0,5) = −sinh(0,5)sinh(0)/cosh(1) = 0; nilai puncak G(1, 1) = tanh(1) ≈ 0,7616. Latihan: ambil limit k → 0 pada rumus D-N dan buktikan hasilnya menuju min(x, ξ).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk k > 0 riil; tidak memuat kasus k kompleks (gelombang teredam).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4C, Bab 5E, dan Bab 9E sebagai rujukan kilat. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar penyebut sinh(kL) dan cosh(kL) pada kasus campuran D-N sehingga syarat batas di x = L meleset.</p>

  </details>

  <details>
  <summary><h3>C. Tabel Kasus Helmholtz -u'' − k²u = f(x) dan Syarat Larangan</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan rumus osilator ruang beserta daftar eksplisit nilai k terlarang (nilai eigen resonansi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tabel Helmholtz sekaligus otomatis mencantumkan pengecualian resonansi di setiap barisnya.</p>

  <h4>Poin bahasan</h4>
  <p>Rangkuman D-D (kL ≠ nπ), N-N (kL ≠ nπ, termasuk k ≠ 0), dan D-N (kL ≠ (n−½)π); perilaku perubahan tanda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D-D: sin(kx_<)sin(k(L−x_>))/[k sin(kL)]; N-N: −cos(kx_<)cos(k(L−x_>))/[k sin(kL)]; D-N: sin(kx_<)cos(k(L−x_>))/[k cos(kL)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah wajib pertama: uji syarat penyebut sin(kL) ≠ 0 atau cos(kL) ≠ 0; bila terpenuhi baru evaluasi rumus; bila gagal nyatakan resonansi Fredholm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk D-N pada [0, π], nilai k terlarang pertama adalah k = 0,5. Untuk k = 1, cos(π) = −1 sehingga G(x, ξ) = −sin(x_<)cos(π − x_>) = sin(x_<)cos(x_>). Latihan: periksa syarat loncatan G'(ξ⁺) − G'(ξ⁻) = −1 pada rumus D-N tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup k > 0 pada domain terbatas [0, L]; radiasi gelombang bebas di ℝ berada pada buku PDE.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 4B dan teori kutub resolvens Bab 9B. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif di depan rumus N-N sehingga loncatan turunan menjadi +1 bukan −1.</p>

  </details>

  <details>
  <summary><h3>D. Tabel Kasus Balok Orde Empat dan Operator Euler-Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun formula siap pakai untuk balok tumpuan sederhana, balok kantilever, serta operator variabel -(x²u')' dan -(xu')'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengakses rumus fungsi Green orde empat dan variabel yang paling sering muncul di teknik tanpa menurunkan ulang dari nol.</p>

  <h4>Poin bahasan</h4>
  <p>Balok tumpuan sederhana; balok kantilever; -(x²u')' Dirichlet pada [a, b]; -(xu')' Dirichlet pada [a, b] (a > 0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>-(xu')' D-D pada [a, b]: ln(x_</a)·ln(b/x_>) / ln(b/a); -(x²u')' D-D pada [a, b]: (1/a − 1/x_<)(1/x_> − 1/b) / (1/a − 1/b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tanda operator cocok (−(pu')' atau +(EI y'')''); periksa domain menjauhi x = 0 untuk operator Euler-Cauchy; uji satu pasangan titik tak simetris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada -(xu')' dengan [a, b] = [1, e], ln(b/a) = 1 sehingga G(x, ξ) = ln(x_<)·(1 − ln(x_>)). Uji x = ξ = √e: G = 0,5 × 0,5 = 0,25. Latihan: uji loncatan turunan di x = ξ = √e dan verifikasi besarnya sama dengan −1/p(√e) = −1/√e.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus balok hanya berlaku untuk kekakuan lentur EI konstan; Euler-Cauchy hanya berlaku untuk 0 < a < b.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 4D dan Bab 8C–8D untuk keperluan studi kasus Bab 16 dan Bab 18. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus -(xu')' pada interval yang dimulai dari a = 0 sehingga ln(x/a) tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Sebelum Memakai Rumus dari Tabel</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan protokol lima detik agar pengguna tabel tidak pernah keliru menyalin konvensi tanda atau parameter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap pengambilan rumus dari tabel melewati verifikasi konvensi, syarat eksistensi, dimensi, dan batas.</p>

  <h4>Poin bahasan</h4>
  <p>Lima cek wajib: (1) tanda operator; (2) interval [a, b]; (3) syarat batas kiri &amp; kanan; (4) syarat non-resonansi; (5) satu titik uji numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji cepat minimal: B_a[G(a, ξ)] = 0, B_b[G(b, ξ)] = 0, dan tanda puncak G untuk operator positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan persamaan soal baris demi baris terhadap kepala tabel sebelum melakukan integrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika soal berbunyi u'' = f(x) (tanda positif di depan u''), maka semua entri tabel -u'' = f harus dikalikan −1 terlebih dahulu. Latihan: sesuaikan rumus tabel -u'' = f D-D untuk menyelesaikan u'' = 2 pada [0, 1] dengan u(0) = u(1) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa praktis tanpa derivasi baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman terakhir sebelum masuk ke bab kesalahan umum (Bab 13) dan latihan (Bab 14–18). Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengintegralkan rumus dari tabel tanpa memperhatikan tanda minus di depan u''.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum fungsi Green</h2></summary>

<p><em>Konteks bab:</em> Bab 13 membahas <strong>Kesalahan umum fungsi Green</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Kekeliruan Tanda Operator dan Loncatan Turunan</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi jebakan paling umum dalam ujian dan komputasi: salah antara +1/p(ξ) dan −1/p(ξ).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi serta memperbaiki kekeliruan tanda global pada fungsi Green secara cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan konvensi L[u] = -(pu')' + qu vs. L[u] = +(pu')' − qu; uji pada fungsi uji positif f(x) = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika -u'' = 1 dengan u(0) = u(1) = 0, kurva u(x) melengkung cekung ke bawah (u'' = −1) sehingga u(x) > 0; maka G harus positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji intuitif dengan f(x) = 1 dan evaluasi u(x_mid); bila tanda berlawanan dengan kelengkungan yang diminta persamaan, balik tanda G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mahasiswa yang lupa tanda negatif pada -u'' = 1 memperoleh u(0,5) = −0,125, padahal −u'' = 1 berarti u'' = −1 (parabola terbuka ke bawah dari 0 ke 0) sehingga harus +0,125. Latihan: identifikasi tanda yang tepat untuk persamaan u'' − u = 1 dengan u(0) = u(1) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan tanda operator skalar; tidak membahas kesalahan tanda pada sistem matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 2C dan Bab 3B. Sumber: Boyce, DiPrima, &amp; Meade (2017); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal satu rumus loncatan (+1/p atau −1/p) tanpa mengecek apakah koefisien turunan kedua bernilai positif atau negatif.</p>

  </details>

  <details>
  <summary><h3>B. Melupakan Faktor Pembagi p(ξ) atau a₂(ξ)</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kekeliruan ketika persamaan berkoefisien variabel atau konstanta tak satu tidak dikonversi ke bentuk Sturm-Liouville.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani koefisien depan p(x) atau a₂(x) secara konsisten di rumus Wronskian maupun syarat loncatan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan G untuk -(pu')' vs. -u''; hilangnya faktor skala 1/EI pada balok atau 1/T pada kawat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada L[u] = -(pu')' + qu, pembagi wajib selalu p(ξ)·W(u₁, u₂)(ξ), bukan W saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghitung G, sorot koefisien di depan u'' atau bentuk -(pu')'; tulis eksplisit nilai p(x) di baris pertama pengerjaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -3u'' = 6 pada [0, 1] Dirichlet, memakai G = x_<(1 − x_>) menghasilkan u(0,5) = 0,75 (salah 3×), sedangkan memakai G = x_<(1 − x_>)/3 menghasilkan u(0,5) = 0,25 (benar: -3u'' = 6 ⇔ -u'' = 2). Latihan: temukan dan perbaiki faktor hilang pada penyelesaian -(x²u')' = 1 di [1, 2].</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus p(x) yang melompat di antarmuka ditangani sesuai Bab 3C.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali prosedur normalisasi Bab 1D dan Bab 10D. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan p(ξ) karena pada contoh paling populer (-u'' = f) kebetulan p(x) = 1.</p>

  </details>

  <details>
  <summary><h3>C. Salah Memilih Cabang atau Batas Integrasi x_< dan x_></h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kesalahan mekanis paling sering saat mahasiswa mengevaluasi ∫ G(x, ξ)f(ξ) dξ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah tertukarnya cabang kiri dan kanan saat memecah integral pada titik x.</p>

  <h4>Poin bahasan</h4>
  <p>Uji batas ξ = a (harus berlaku cabang u₁(ξ)u₂(x)) dan ξ = b (harus berlaku cabang u₁(x)u₂(ξ)); uji nilai G = 0 di tepi Dirichlet.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ∫_a^x, variabel ξ ≤ x sehingga x_< = ξ dan x_> = x; untuk ∫_x^b, variabel ξ ≥ x sehingga x_< = x dan x_> = ξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis secara eksplisit ketaksamaan '0 ≤ ξ ≤ x' di sebelah integral pertama dan 'x ≤ ξ ≤ L' di sebelah integral kedua sebelum mengganti simbol x_< dan x_>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kesalahan menuliskan u(x) = x∫_0^x (1−ξ)f dξ + (1−x)∫_x^1 ξf dξ langsung ketahuan salah karena saat x → 0, nilai f di dekat ξ = 1 ikut terkalikan dengan (1−x) yang mendekati 1! Latihan: perbaiki ekspresi integral yang salah untuk u(x) pada beban f(x) = ξ di [0, 1].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada integral satu dimensi; untuk beban potongan [c, d], tambahkan pemeriksaan Bab 6D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penangkal utama kesalahan pengerjaan pada Bab 6A dan Bab 14–15. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti G(x, ξ) dengan satu cabang saja pada seluruh [a, b] karena terburu-buru.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan Resonansi dan Syarat Kompatibilitas Fredholm</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahaya memaksa perhitungan rumus ketika penyebut bernilai nol atau λ = 0 merupakan nilai eigen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi lebih awal kapan masalah tidak memiliki solusi atau memiliki tak hingga banyak solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Penyebut sin(kL) = 0 pada Helmholtz; syarat ∫ f φ₀ dx = 0 pada Neumann murni; tafsir fisik resonansi statis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kali penyebut C = pW mendekati atau sama dengan 0, fungsi Green klasik berhenti ada dan digantikan uji alternatif Fredholm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek nilai parameter terhadap daftar nilai eigen sebelum mengintegralkan; jika tepat resonansi, uji ortogonalitas ∫ f(x)φ₀(x) dx.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada -u'' − π²u = sin(πx) di [0, 1] dengan u(0) = u(1) = 0, integral ∫_0^1 sin²(πx) dx = 0,5 ≠ 0 sehingga tidak ada solusi sama sekali. Sebaliknya bila f(x) = cos(πx), integralnya 0 sehingga solusi ada dan tak tunggal. Latihan: uji kelayakan solusi untuk -u'' = 2x − 1 bersyarat u'(0) = u'(1) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada resonansi sederhana dengan satu fungsi eigen φ₀.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung Bab 1E, Bab 4B, Bab 5A, dan Bab 9B. Sumber: Boyce, DiPrima, &amp; Meade (2017); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap mengintegralkan G_M Neumann terhadap f yang rata-ratanya tak nol dan melaporkannya sebagai solusi sah.</p>

  </details>

  <details>
  <summary><h3>E. Salah Menangani Syarat Batas Tak Homogen</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kebiasaan keliru memakai u(x) = ∫ G f dx saja padahal u(a) atau u(b) tidak bernilai nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan suku batas (lifting atau suku turunan batas Green) dengan tepat ketika syarat ujung tidak homogen.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi u = v + w (homogen + pengangkat batas); pemeriksaan nilai akhir u(a) dan u(b) secara numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk -u'' = f pada [0, L] dengan u(0) = α, u(L) = β: wajib tambahkan w(x) = α(1 − x/L) + β(x/L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah selesai menghitung u(x), selalu substitusikan x = a dan x = b untuk memastikan syarat batas terpenuhi persis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = 0 dengan u(0) = 3 dan u(1) = 5, rumus integral homogen saja memberi u ≡ 0 (gagal); dengan w(x) = 3 + 2x diperoleh jawaban tepat. Latihan: temukan suku pengangkat w(x) yang memenuhi syarat campuran u(0) = 2 dan u'(1) = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk syarat batas skalar konstan di ujung.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali teknik Bab 4E pada situasi ujian cepat. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek persamaan diferensial -u'' = f saja tanpa pernah memeriksa ulang u(0) dan u(1) di akhir jawaban.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Dirichlet</h2></summary>

<p><em>Konteks bab:</em> Bab 14 membahas <strong>Latihan Dirichlet</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Latihan Bertahap: Kasus Dasar -u'' = f(x)</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan paket latihan terstruktur untuk menguasai manipulasi integral Dirichlet paling fundamental.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih konstruksi, integrasi pecahan, dan verifikasi langsung untuk berbagai bentuk fungsi sumber f(x).</p>

  <h4>Poin bahasan</h4>
  <p>Soal sumber polinomial f(x) = 1, x, x²; sumber trigonometrik f(x) = sin(πx); verifikasi dua arah (integrasi vs. turunan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = x_<(L − x_>)/L; sasaran hasil untuk L = 1 dan f(x) = sin(πx) adalah u(x) = sin(πx)/π².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua integral [0, x] dan [x, L]; hitung antiturunan secara teratur; sederhanakan faktor bersama; uji u(0), u(L), dan −u''.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: selesaikan -u'' = 6x pada [0, 1], u(0) = u(1) = 0. Diperoleh u(x) = x(1 − x²), puncak di x = 1/√3 ≈ 0,5774 bernilai 2/(3√3) ≈ 0,3849. Latihan mandiri: (1) f(x) = 12x² (hasil x(1 − x³)); (2) f(x) = sin(2πx) pada [0, 1].</p>

  <h4>Batas Cakupan</h4>
  <p>Soal tingkat dasar hingga menengah pada interval berhingga [0, L].</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan secara langsung materi Bab 4A dan Bab 6A. Sumber: Boyce, DiPrima, &amp; Meade (2017); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pemeriksaan −u'' = f pada akhir perhitungan sehingga kesalahan aljabar kecil lolos.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Helmholtz -u'' − k²u = f(x) dengan Variasi Parameter k</h3></summary>

  <p><strong>Catatan:</strong> Menguji keterampilan menangani solusi trigonometrik dan deteksi nilai k resonansi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun G(x, ξ) untuk nilai k tak resonansi dan menganalisis perubahan tanda solusi saat k mendekati π/L.</p>

  <h4>Poin bahasan</h4>
  <p>Variasi k = 1, k = 2, k = π/2 pada [0, 1]; latihan deteksi k = π; perbandingan hasil terhadap deret eigen satu suku.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = sin(kx_<)sin(k(L − x_>)) / [k sin(kL)], valid selama kL ≠ nπ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dulu kL/π bukan bilangan bulat; hitung penyebut k sin(kL); integralkan dua segmen untuk sumber konstan f(x) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk -u'' − u = 1 pada [0, π/2] dengan u(0) = u(π/2) = 0, diperoleh u(x) = cos(x) + sin(x) − 1; nilai tengah u(π/4) = √2 − 1 ≈ 0,4142. Latihan mandiri: selesaikan -u'' − 4u = 1 pada [0, π/4] dan uji apakah G positif di seluruh domain.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak meminta konstruksi pseudo-Green pada k = nπ/L.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji materi Bab 4B, Bab 9B, dan Tabel Bab 12C. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti k = π pada [0, 1] tanpa memeriksa bahwa sin(π) = 0.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Reaksi-Difusi -u'' + k²u = f(x) dan Peluruhan Termal</h3></summary>

  <p><strong>Catatan:</strong> Melatih manipulasi fungsi hiperbolik sinh dan cosh pada masalah difusi dengan penyerapan linier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi integral fungsi Green hiperbolik untuk beban seragam dan beban terpusat.</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan G(x, ξ) pada k = 1 dan k = 2; efek lapisan batas (boundary layer) saat k membesar; sumber delta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = sinh(kx_<)sinh(k(L − x_>)) / [k sinh(kL)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sinh dalam bentuk eksponensial bila mempermudah integrasi, atau gunakan antiturunan langsung ∫ sinh(ku) du = cosh(ku)/k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk -u'' + u = 1 pada [0, 2] dengan u(0) = u(2) = 0, solusi eksak adalah u(x) = 1 − cosh(x − 1)/cosh(1); di x = 1, u(1) = 1 − 1/1,5431 ≈ 0,3519. Latihan mandiri: hitung u(1) bila beban diganti gaya titik tunggal δ(x − 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Domain terbatas [0, L]; kasus domain tak hingga disisipkan sebagai pengayaan perbandingan.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan pemahaman Bab 4C dan persiapan aplikasi PDE Buku 32. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menurunkan sinh(k(L − x)) terhadap x karena lupa tanda minus dari aturan rantai.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Koefisien Variabel -(p(x)u')' = f(x)</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembaca agar tidak hanya terampil pada koefisien konstan melainkan juga nyaman dengan p(x) = x dan p(x) = x².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi ODE ke bentuk Sturm-Liouville, membentuk G(x, ξ), dan memverifikasi loncatan −1/p(ξ).</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan Euler-Cauchy pada [1, 2] dan [1, e]; verifikasi simetri pada titik uji tak simetris; integrasi sumber f(x) = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>-(xu')' = f pada [1, e] ⇒ G(x, ξ) = ln(x_<)(1 − ln(x_>)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi p(x); cari solusi homogen dari integrasi ganda 1/p(x); hitung C = pW; cek loncatan G' dan simetri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada -(xu')' = 1/x di [1, e], u(x) = ½ ln(x)(1 − ln(x)); pada x = √e, u = 0,125. Latihan mandiri: selesaikan -(x²u')' = 2 pada [1, 2] dengan u(1) = u(2) = 0 memakai G dari Bab 4D.</p>

  <h4>Batas Cakupan</h4>
  <p>Interval selalu dipilih pada daerah reguler p(x) > 0.</p>

  <h4>Keterkaitan</h4>
  <p>Mengasah kembali keterampilan Bab 1D dan Bab 4D. Sumber: Boyce, DiPrima, &amp; Meade (2017); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung Wronskian tanpa mengalikannya dengan p(x) sehingga konstanta C terlihat berubah-ubah terhadap x.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Campuran Beban Titik dan Batas Tak Homogen</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan tiga teknik sekaligus dalam satu soal lengkap agar pembaca siap menghadapi soal dunia nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah Dirichlet tak homogen dengan gabungan beban merata dan beban titik delta.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi solusi: u = u_merata + u_titik + u_batas; verifikasi nilai ujung dan loncatan kemiringan di titik beban.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u(x) = ∫_0^L G(x, ξ)f_c(ξ) dξ + Σ P_i G(x, x_i) + α(1 − x/L) + β(x/L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan beban kontinu, beban diskret, dan syarat batas tak homogen; selesaikan masing-masing secara independen; jumlahkan ketiganya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: -u'' = 2 + 4δ(x − 0,5) pada [0, 1] dengan u(0) = 1, u(1) = 3 memberi u(0,5) = 0,25 + 4(0,25) + 2 = 3,25. Latihan mandiri: hitung u(0,25) dan u(0,75) serta verifikasi loncatan kemiringan u'(0,5⁺) − u'(0,5⁻) = −4.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kombinasi linier sumber kontinu dan diskret berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan menjembatani latihan Neumann (Bab 15) serta studi kasus balok (Bab 16). Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kontribusi batas tak homogen dua kali (di dalam u_merata dan lagi di u_batas).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Neumann</h2></summary>

<p><em>Konteks bab:</em> Bab 15 membahas <strong>Latihan Neumann</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Latihan Uji Kompatibilitas Fredholm</h3></summary>

  <p><strong>Catatan:</strong> Melatih refleks penting memeriksa ∫_a^b f(x) dx = 0 sebelum menyentuh rumus fungsi Green Neumann.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keberadaan solusi serta mencari parameter konstan c agar masalah Neumann murni memiliki solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi syarat ∫_0^L f(x) dx = 0; penentuan konstanta penyeimbang pada sumber f(x) = x − c atau f(x) = e^x − c.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah -u'' = f(x), u'(0) = u'(L) = 0 layak diselesaikan jika dan hanya jika ∫_0^L f(x) dx = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan ruas kanan dari 0 sampai L; samakan dengan nol untuk memecahkan parameter yang belum diketahui; jelaskan arti fisik kesetimbangannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: cari c agar -u'' = x² − c pada [0, 1] bersyarat Neumann memiliki solusi. ∫_0^1 (x² − c) dx = 1/3 − c = 0 ⇒ c = 1/3. Latihan mandiri: tentukan c untuk f(x) = e^x − c pada [0, 2] dan f(x) = sin(x) − c pada [0, π].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup operator -u'' tanpa suku reaksi q(x).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung teori alternatif Fredholm pada Bab 5A. Sumber: Boyce, DiPrima, &amp; Meade (2017); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai fungsi Green termodifikasi tanpa memverifikasi nilai rata-rata sumber sama dengan nol.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Fungsi Green Termodifikasi G_M(x, ξ)</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca menggunakan pseudo-Green simetris untuk menghitung solusi unik ber-rata-rata nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi u_0(x) = ∫_0^L G_M(x, ξ)f(ξ) dξ dan memverifikasi syarat rata-rata nol serta syarat Neumann ujung.</p>

  <h4>Poin bahasan</h4>
  <p>Aplikasi G_M(x, ξ) = (x² + ξ²)/(2L) − max(x, ξ) + L/3; normalisasi solusi dan penambahan konstanta referensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∫_0^L G_M(x, ξ)f(ξ) dξ memenuhi -u_0'' = f, u_0'(0) = u_0'(L) = 0, dan ∫_0^L u_0(x) dx = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ∫ f dx = 0; pecah integral di titik x; periksa kembali ∫ u_0 dx = 0 sebagai verifikasi bebas salah hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk -u'' = 1 − 2x pada [0, 1] dengan G_M, diperoleh u_0(x) = x³/3 − x²/2 + 1/12; cek u_0'(x) = x² − x = 0 di x = 0 dan x = 1, serta ∫_0^1 u_0 dx = 1/12 − 1/6 + 1/12 = 0. Latihan mandiri: selesaikan -u'' = cos(2πx) pada [0, 1] memakai G_M dan tambahkan konstanta agar u(0) = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Normalisasi yang dipakai adalah rata-rata nol; varian G_M(0, ξ) = 0 dicatat sebagai perbandingan opsional.</p>

  <h4>Keterkaitan</h4>
  <p>Melaksanakan prosedur Bab 5B–5C dalam bentuk latihan konkret. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan suku +L/3 pada G_M sehingga syarat rata-rata nol tidak terpenuhi.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Syarat Batas Campuran Dirichlet-Neumann</h3></summary>

  <p><strong>Catatan:</strong> Melatih perhitungan cepat menggunakan kernel sederhana G(x, ξ) = min(x, ξ) dan L − max(x, ξ).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah campuran u(0) = 0, u'(L) = 0 maupun u'(0) = 0, u(L) = 0 untuk beban merata dan titik.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan rumus pendek Bab 5D; pemeriksaan fluks nol di ujung terisolasi; perbandingan profil suhu terhadap Dirichlet-Dirichlet.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D-N: G(x, ξ) = min(x, ξ); N-D: G(x, ξ) = L − max(x, ξ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi ujung mana yang Dirichlet dan ujung mana yang Neumann; pecah integral di x; verifikasi turunan 0 di ujung Neumann.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: batang [0, 2] dengan u(0) = 0, u'(2) = 0 dan pemanas f(x) = 3x memberi u(x) = ∫_0^x 3ξ² dξ + x∫_x^2 3ξ dξ = x³ + x(6 − 1,5x²) = 6x − 0,5x³; cek u'(2) = 6 − 6 = 0. Latihan mandiri: selesaikan masalah yang sama bila ujung terisolasi berada di x = 0 dan suhu 0 di x = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat homogen; kasus u'(L) = β ≠ 0 ditambahkan di subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan efisiensi kasus D-N dibanding N-N murni. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus D-N (x_<) dengan N-D (L − x_>).</p>

  </details>

  <details>
  <summary><h3>D. Latihan Neumann dengan Suku Reaksi +k²u</h3></summary>

  <p><strong>Catatan:</strong> Melatih pemakaian fungsi Green klasik cosh untuk membuktikan bahwa suku serapan menghilangkan syarat kompatibilitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan -u'' + k²u = f(x) bersyarat u'(0) = u'(L) = 0 untuk sumber konstan dan beban titik.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi integral cosh; verifikasi solusi konstan u(x) = 1/k² untuk f(x) = 1; perbandingan nilai u di ujung vs. tengah untuk beban titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G(x, ξ) = cosh(kx_<)cosh(k(L − x_>)) / [k sinh(kL)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung konstanta k sinh(kL); evaluasi integral dengan memecah di titik x; cek kembali u'(0) = u'(L) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk -u'' + u = δ(x − 0) pada [0, 1] dengan ujung terisolasi, diperoleh u(x) = cosh(1 − x)/sinh(1); nilai u(0) = coth(1) ≈ 1,3130 dan u(1) = csch(1) ≈ 0,8509. Latihan mandiri: hitung profil suhu jika sumber titik dipindah ke tengah ξ = 0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada k > 0 konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 5E dan Tabel Bab 12B. Sumber: Boyce, DiPrima, &amp; Meade (2017); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis sin/sinh sebagai pengganti cosh sehingga turunan di x = 0 tidak bernilai nol.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Fluks Batas Tak Homogen u'(a) = α, u'(b) = β</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan masalah nyata ketika kalor masuk dari salah satu ujung terisolasi dengan laju fluks tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan syarat kompatibilitas yang telah dimodifikasi untuk syarat Neumann tak homogen dan membangun fungsi pengangkat kuadratik.</p>

  <h4>Poin bahasan</h4>
  <p>Integrasi -u'' = f ⇒ ∫_0^L f dx = α − β; fungsi pengangkat kuadratik w(x) untuk α ≠ β.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk -u'' = f(x) pada [0, L] dengan u'(0) = α, u'(L) = β: syarat ada solusi adalah ∫_0^L f(x) dx = α − β.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keseimbangan fluks total; konstruksi polinomial derajat dua w(x) = αx + (β − α)x²/(2L); selesaikan sisanya v = u − w memakai G_M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada [0, 1] dengan u'(0) = 2, u'(1) = 0, haruslah ∫_0^1 f dx = 2; untuk f(x) = 2 konstan, w(x) = 2x − x² langsung memenuhi -w'' = 2, w'(0) = 2, w'(1) = 0. Latihan mandiri: tentukan solusi untuk f(x) = 2 + cos(πx) dengan syarat batas yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada persamaan -u'' = f; kasus dengan reaksi +k²u selalu memiliki solusi tanpa syarat keseimbangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan melengkapi penanganan batas tak homogen Bab 4E. Sumber: Haberman (2012); Strauss (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira syarat kompatibilitas masih ∫ f dx = 0 padahal u'(0) ≠ u'(L).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita balok dengan beban terpusat</h2></summary>

<p><em>Konteks bab:</em> Bab 16 membahas <strong>Soal cerita balok dengan beban terpusat</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Merumuskan Masalah Balok Jembatan Mini dari Cerita Fisik</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan deskripsi teknik sehari-hari menjadi model Euler-Bernoulli EI y'''' = q(x) beserta satuan yang konsisten.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah data bentang, kekakuan lentur EI, tumpuan, dan posisi beban titik menjadi formulasi matematika siap hitung.</p>

  <h4>Poin bahasan</h4>
  <p>Konversi satuan (kN, m, mm, GPa, m⁴); identifikasi jenis tumpuan (sendi-sendi vs. kantilever); penulisan beban q(x) = P δ(x − ξ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan standar SI: E dalam N/m² (Pa), I dalam m⁴, sehingga EI dalam N·m²; P dalam N; L dan x dalam m; hasil y dalam m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca soal cerita untuk mengekstrak L, E, I, posisi ξ, dan besar P; konversi semua ke satuan dasar SI (atau kN–m); tuliskan persamaan beserta 4 syarat batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok kayu bentang L = 4 m, E = 10 GPa = 10⁷ kN/m², I = 1,6 × 10⁻⁴ m⁴ (maka EI = 1600 kN·m²), tumpuan sederhana, memikul beban titik P = 12 kN di tengah ξ = 2 m. Persamaan: 1600 y'''' = 12 δ(x − 2). Latihan: ubah soal cerita papan loncat kolam renang panjang 3 m dengan peloncat 750 N di ujung bebas ke bentuk PDB.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan berat sendiri balok diabaikan kecuali disebut secara eksplisit sebagai beban merata q₀.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 8B dan menyiapkan perhitungan numerik di subbab B–D. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan cm untuk dimensi penampang I dengan m untuk panjang bentang L sehingga hasil meleset 10⁴ sampai 10⁸ kali.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Lendutan Balok Tumpuan Sederhana di Titik Uji</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan fungsi Green orde empat dari Bab 8C untuk menghitung lendutan di titik beban maupun di titik lain sepanjang balok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lendutan y(x) secara eksak akibat satu beban titik dan akibat beban titik eksentrik (ξ ≠ L/2).</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi cabang kiri x ≤ ξ dan kanan x ≥ ξ; perbandingan lendutan di bawah beban vs. lendutan maksimum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ x ≤ ξ ≤ L: y(x) = P x(L − ξ)(L² − x² − (L − ξ)²) / (6 EI L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah titik pengamatan x berada di kiri atau kanan titik beban ξ; substitusi ke cabang yang sesuai; ubah meter ke milimeter agar mudah dinilai secara rekayasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggunakan data balok subbab A (L = 4 m, EI = 1600 kN·m², P = 12 kN), bila beban digeser ke ξ = 1 m, maka lendutan di x = 1 m adalah y(1) = 12·1·3·(16 − 1 − 9)/(6·1600·4) = 216/38400 = 0,005625 m = 5,63 mm. Latihan: hitung lendutan di x = 3 m untuk posisi beban ξ = 1 m (hasil 0,004375 m).</p>

  <h4>Batas Cakupan</h4>
  <p>Lendutan kecil linier elastis (y/L ≪ 1).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus Bab 8C dan menguji teorema timbal balik Maxwell-Betti (Bab 7B). Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap beban di ξ = 1 m menghasilkan lendutan di tengah x = 2 m yang sama besarnya dengan beban di tengah ξ = 2 m.</p>

  </details>

  <details>
  <summary><h3>C. Superposisi Dua Beban Titik pada Balok</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan efisiensi luar biasa fungsi Green ketika sebuah balok jembatan memikul dua roda kendaraan sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lendutan gabungan dari dua atau lebih beban titik melalui penjumlahan langsung P₁G(x, ξ₁) + P₂G(x, ξ₂).</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip superposisi beban; lokasi kritis lendutan; perbandingan terhadap beban ekuivalen tunggal P₁ + P₂ di tengah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>y(x) = P₁ G(x, ξ₁) + P₂ G(x, ξ₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kontribusi setiap beban secara terpisah di titik pengamatan x menggunakan cabang x ≤ ξ_i atau x ≥ ξ_i yang benar; jumlahkan hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada balok L = 4 m, EI = 1600 kN·m², pasang P₁ = 6 kN di ξ₁ = 1 m dan P₂ = 6 kN di ξ₂ = 3 m. Di x = 2 m (tengah), karena simetri y(2) = 2 × 6 × G(2, 1) = 12 × [1·2·(16 − 1 − 4)/(6·1600·4)] = 264/38400 = 0,006875 m = 6,88 mm (lebih kecil dari 10 mm saat 12 kN terkumpul di tengah). Latihan: hitung lendutan di x = 1 m akibat dua beban tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Beban statis; efek dinamis kendaraan bergerak (moving load) berada di luar lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep superposisi beban titik Bab 6C dan kernel balok Bab 8C. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggabungkan P₁ + P₂ di titik tengah geometrisnya tanpa memeriksa bahwa fungsi Green tidak linier terhadap posisi ξ.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Gaya Geser dan Momen Lentur dari Fungsi Green</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa satu rumus fungsi Green y(x) sekaligus menyediakan diagram momen lentur M(x) dan gaya geser V(x) untuk pemeriksaan kekuatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiferensialkan fungsi Green balok dua dan tiga kali untuk membaca momen lentur maksimum dan loncatan gaya geser.</p>

  <h4>Poin bahasan</h4>
  <p>M(x) = EI y''(x) (konvensi tanda dijelaskan); V(x) = −EI y'''(x); puncak momen lentur tepat di lokasi beban titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk beban tunggal P di ξ pada balok tumpuan sederhana: M_maks = P ξ(L − ξ) / L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan y(x) dua kali untuk memperoleh M(x) pada masing-masing segmen kiri dan kanan; pastikan M(0) = M(L) = 0 dan M kontinu di x = ξ; turunkan sekali lagi untuk memeriksa V(ξ⁺) − V(ξ⁻) = −P.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L = 4 m, P = 12 kN di ξ = 2 m, M_maks = 12 × 2 × 2 / 4 = 12 kN·m; geser di kiri adalah +6 kN dan di kanan −6 kN (loncatan −12 kN). Latihan: hitung momen maksimum dan loncatan geser bila beban 12 kN dipindah ke ξ = 1 m (M_maks = 9 kN·m).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi tanda mekanika teknik selalu dituliskan eksplisit karena sebagian buku memakai M = −EI y''.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus desain balok lengkap dari lendutan hingga gaya dalam. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor pengali EI saat menghitung M(x) dari y''(x) sehingga satuannya keliru.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Kelayakan Lendutan Izin (Serviceability Check)</h3></summary>

  <p><strong>Catatan:</strong> Menutup soal cerita dengan keputusan teknik nyata: membandingkan lendutan maksimum terhadap batas izin L/240 atau L/360.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah penampang balok lulus syarat layanan atau perlu diperbesar nilai momen inersianya I.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria batas layan y_maks ≤ L/360 (untuk lantai/langit-langit) atau L/240 (atap); hitung balik EI minimum yang diperlukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat aman: y_maks ≤ y_izin ⇒ I_min = I × (y_maks / y_izin).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil lendutan maksimum dari subbab B–C; hitung batas izin y_izin dalam mm; simpulkan lulus atau perlu revisi dimensi balok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bentang L = 4000 mm, batas izin L/360 = 11,11 mm. Karena lendutan 12 kN di tengah (10 mm) ≤ 11,11 mm, balok lulus. Bila beban meningkat menjadi 15 kN (y = 12,5 mm > 11,11 mm), maka EI harus dinaikkan minimal 12,5/11,11 ≈ 1,125 kali lipat (EI ≥ 1800 kN·m²). Latihan: periksa kelayakan papan kantilever L = 3 m dengan batas L/180 untuk beban ujung 10 kN pada data Bab 8D.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup kriteria kekakuan lendutan; pemeriksaan tegangan lentur izin dan tekuk lateral berada pada mata kuliah mekanika bahan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan penutup praktis yang bermakna pada studi kasus Bab 16 dan menjadi tolok ukur estimasi cepat di Bab 17. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan y_maks dalam meter dengan y_izin dalam milimeter.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir lendutan di satu titik</h2></summary>

<p><em>Konteks bab:</em> Bab 17 membahas <strong>Menaksir lendutan di satu titik</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Estimasi Cepat Menggunakan Batas Atas Positif</h3></summary>

  <p><strong>Catatan:</strong> Melatih keterampilan insinyur untuk menaksir batas atas dan bawah lendutan di satu titik tanpa menghitung integral rumit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan nonnegativitas fungsi Green G(x, ξ) ≥ 0 untuk memagari nilai u(x₀) dari bawah dan atas.</p>

  <h4>Poin bahasan</h4>
  <p>Ketidaksamaan m ∫ G(x₀, ξ) dξ ≤ u(x₀) ≤ M ∫ G(x₀, ξ) dξ untuk m ≤ f(ξ) ≤ M; kegunaan untuk verifikasi kewajaran jawaban komputer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G(x₀, ξ) ≥ 0 dan m ≤ f(ξ) ≤ M pada [a, b], maka u(x₀) terjepit di antara m·I₀ dan M·I₀ dengan I₀ = ∫_a^b G(x₀, ξ) dξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari nilai minimum m dan maksimum M dari beban f(x) pada bentang; kalikan keduanya dengan luas di bawah grafik G(x₀, ξ) (segitiga atau polinomial baku).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat [0, 1] dengan beban f(x) = 3 + sin(πx) (jadi 3 ≤ f ≤ 4) di titik x₀ = 0,5. Luas segitiga G(0,5; ξ) adalah I₀ = ½ × 1 × 0,25 = 0,125; langsung dijamin 0,375 ≤ u(0,5) ≤ 0,5. (Nilai eksak: 0,375 + 1/π² ≈ 0,4763). Latihan: perketat batas tersebut dengan membagi [0, 1] menjadi dua subinterval [0, 0,5] dan [0,5, 1].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku ketika G(x₀, ξ) tidak berubah tanda pada [a, b].</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan secara langsung sifat positivitas dari Bab 7E. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas atas m·I₀ ≤ u ≤ M·I₀ pada persamaan Helmholtz yang fungsi Green-nya berganti tanda.</p>

  </details>

  <details>
  <summary><h3>B. Penaksiran Satu Titik dengan Beban Terkonsentrasi Ekuivalen</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menaksir pengaruh beban merata yang tidak seragam dengan menggantikannya menjadi beban titik di titik berat beban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hasil beban ekuivalen P_tot = ∫ f(ξ) dξ pada pusat beban ξ̄ terhadap nilai eksak integral.</p>

  <h4>Poin bahasan</h4>
  <p>Pusat beban ξ̄ = ∫ ξ f(ξ) dξ / P_tot; ketimpangan Jensen untuk fungsi G yang cekung (konkaf); batas konservatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena ξ ↦ G(x₀, ξ) bersifat cekung (G'' < 0) pada sebagian besar kasus Poisson dan balok, berlaku ∫ G(x₀, ξ)f(ξ) dξ ≤ P_tot G(x₀, ξ̄) (taksiran konservatif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total gaya P_tot dan titik berat ξ̄ beban f(x); evaluasi P_tot·G(x₀, ξ̄) sebagai taksiran cepat sisi aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = 1 pada [0, 1], P_tot = 1 dan ξ̄ = 0,5; taksiran titik tengah memberi 1 × G(0,5; 0,5) = 0,25 dibanding nilai eksak 0,125 (aman, terlalu besar faktor 2× karena beban merata tersebar ke tepi). Latihan: uji taksiran yang sama pada beban segitiga f(x) = 2x di [0, 1] (ξ̄ = 2/3).</p>

  <h4>Batas Cakupan</h4>
  <p>Cocok untuk pemeriksaan awal desain (sizing) bukan hasil sertifikasi akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri kurva segitiga Bab 3E dan analisis kasus Bab 16. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira taksiran beban ekuivalen di titik berat sama akuratnya dengan integrasi penuh saat beban tersebar merata.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Trapesium dan Simpson pada Integrand Berpatahan</h3></summary>

  <p><strong>Catatan:</strong> Mengasah ketelitian numerik saat menaksir u(x₀) dengan membagi domain tepat di titik patahan ξ = x₀.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hampiran numerik u(x₀) secara akurat dengan sedikit simpul tanpa terpengaruh patahan turunan G.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan integral [a, x₀] dan [x₀, b]; evaluasi aturan trapesium/Simpson pada tiap paruh; perbandingan galat terhadap solusi eksak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(ξ) = √(1 + ξ²) pada [0, 1] dan x₀ = 0,5: pecah pada [0, 0,5] dan [0,5, 1] dengan h = 0,25 atau h = 0,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu masukkan x₀ ke dalam daftar simpul; hitung tabel nilai ξ_i, G(x₀, ξ_i), f(ξ_i), dan hasil kalinya; terapkan bobot trapesium secara terpisah di kiri dan kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: taksir u(0,5) untuk -u'' = 1/(1 + x²) pada [0, 1] dengan simpul {0; 0,25; 0,5; 0,75; 1} (h = 0,25). Nilai G·f berturut-turut: [0; 0,1176; 0,2; 0,08; 0]. Trapesium kiri: 0,25(0,1176 + 0,1) = 0,0544; kanan: 0,25(0,08 + 0,1) = 0,0450; total u(0,5) ≈ 0,0994. Latihan: bandingkan hasil bila x₀ = 0,5 tidak dijadikan simpul.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode numerik dasar untuk satu titik evaluasi; untuk seluruh profil u(x) gunakan skema beda hingga atau elemen hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan konsep kuadratur terpisah yang diperkenalkan pada Bab 6E. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu aturan Simpson dengan batas [0, 1] tanpa memecah di x₀ sehingga orde konvergensi turun drastis.</p>

  </details>

  <details>
  <summary><h3>D. Pendekatan Satu Suku Deret Fungsi Eigen</h3></summary>

  <p><strong>Catatan:</strong> Menampilkan cara tercepat menaksir u(x₀) untuk beban berbentuk mendekati gelombang sinus pertama dengan akurasi sangat tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan suku pertama ekspansi spektral Bab 9A untuk memperoleh taksiran analitis singkat di satu titik.</p>

  <h4>Poin bahasan</h4>
  <p>Proyeksi beban c₁ = ∫_0^L f(ξ)φ₁(ξ) dξ; hampiran u(x₀) ≈ (c₁/λ₁)φ₁(x₀); persentase galat pada beban simetris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk -u'' = f pada [0, L] Dirichlet: u(x₀) ≈ [2 / (π²/L)] sin(πx₀/L) ∫_0^L f(ξ)sin(πξ/L) dξ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung koefisien Fourier pertama dari beban f(x); bagi dengan nilai eigen pertama λ₁ = π²/L²; evaluasi pada x₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk -u'' = 1 pada [0, 1], c₁ = 2√2/π dan λ₁ = π², sehingga suku pertama memberi u(0,5) ≈ 4/π³ ≈ 0,1290 dibanding eksak 0,1250 (galat hanya 3,2%!). Latihan: tambahkan suku n = 3 dan lihat galat turun di bawah 0,3%.</p>

  <h4>Batas Cakupan</h4>
  <p>Paling akurat untuk beban yang tidak terlalu tajam/lokal; kurang akurat untuk beban titik delta tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan pendekatan numerik lokal (subbab C) dengan pendekatan spektral global (Bab 9A). Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu suku sinus saja untuk beban yang sangat tidak simetris (misalnya beban titik di dekat ujung x = 0,05).</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan Akurasi Empat Metode Penaksiran</h3></summary>

  <p><strong>Catatan:</strong> Merangkum hasil dari subbab A–D untuk satu masalah uji yang sama agar pembaca tahu kapan harus memakai masing-masing teknik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan trade-off antara kecepatan hitung, batas aman, dan akurasi dari keempat cara penaksiran satu titik.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan pada soal uji -u'' = 1 di [0, 1], x₀ = 0,5: batas positif, beban ekuivalen, trapesium, dan 1 suku eigen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tolok ukur eksak: u(0,5) = 0,1250.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat pendekatan pada satu soal uji yang sama; hitung galat relatif masing-masing; pilih metode sesuai ketersediaan waktu dan kebutuhan desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada -u'' = 1 di [0, 1], batas positif memberi [0,125; 0,125] (eksak untuk f konstan), beban ekuivalen memberi 0,25 (+100% konservatif), trapesium 3 titik memberi 0,125 (eksak untuk f linier), dan 1 suku eigen memberi 0,1290 (+3,2%). Latihan: ulangi perbandingan yang sama untuk f(x) = e^{−x} pada [0, 1].</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan terbatas pada operator orde dua Dirichlet; untuk balok orde empat, rasio galat berbeda karena peluruhan 1/n⁴ jauh lebih cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi numerik-analitis menuju kajian kasus terakhir Bab 18. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka pendekatan tanpa mencatat arah bias (konservatif di atas atau tak aman di bawah nilai eksak).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus lendutan pelat satu dimensi</h2></summary>

<p><em>Konteks bab:</em> Bab 18 membahas <strong>Kajian kasus lendutan pelat satu dimensi</strong> dalam buku <em>Teori Fungsi Green untuk Persamaan Linier</em> (Bidang 01. Matematika, cabang 09. Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville) dengan penekanan pada penurunan rumus tertutup, verifikasi syarat sambung, contoh numerik terhitung, dan tafsiran fisis-rekayasa.</p>

  <details>
  <summary><h3>A. Reduksi Pelat Lentur Panjang Menjadi Masalah Satu Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Menutup buku dengan jembatan nyata menuju dunia PDE pelat Kirchhoff-Love melalui asumsi strip tak hingga (silindris).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan D w''''(x) = q(x) dari geometri pelat tipis yang lebarnya jauh melampaui bentang L.</p>

  <h4>Poin bahasan</h4>
  <p>Kekakuan lentur pelat D = E h³ / [12(1 − ν²)]; perbedaan konstanta D terhadap EI balok akibat efek rasio Poisson ν; kondisi tepi sepanjang y.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D = E h³ / [12(1 − ν²)] dengan satuan N·m; persamaan lendutan D w''''(x) = q(x) pada 0 ≤ x ≤ L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio lebar terhadap bentang (B/L ≥ 3 cukup baik didekati sebagai strip 1D); hitung nilai D dari E, ketebalan h, dan ν; terapkan syarat tumpuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat baja tipis E = 200 GPa (2 × 10⁸ kN/m²), tebal h = 0,05 m, ν = 0,3 menghasilkan D = (2 × 10⁸ × 0,000125) / (12 × 0,91) ≈ 2289,38 kN·m per meter lebar. Latihan: hitung ulang kekakuan jika ketebalan pelat dinaikkan menjadi h = 0,10 m (meningkat 8× karena pangkat tiga).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori pelat tipis Kirchhoff-Love untuk lendutan kecil (w_maks < h/2); efek regangan membran tak linier diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi klimaks terapan yang menghubungkan Bab 8 (orde empat), Bab 16 (balok), dan pengantar PDE cabang 08. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai EI = E h³/12 tanpa faktor 1/(1 − ν²) sehingga mengabaikan pengekangan regangan lateral pada pelat.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi Green Strip Pelat Tumpuan Sederhana dan Beban Garis</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan langsung fungsi Green orde empat Bab 8C dengan mengganti EI → D untuk menghitung lendutan akibat beban garis seragam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun G_pelat(x, ξ) untuk beban garis q₀ δ(x − ξ) (satuan N/m) dan menghitung lendutan tengah akibat tekanan merata.</p>

  <h4>Poin bahasan</h4>
  <p>Substitusi EI ↦ D; interpretasi beban garis per meter lebar; profil lendutan maksimum akibat tekanan merata 5 q₀ L⁴ / (384 D).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ x ≤ ξ ≤ L: G_pelat(x, ξ) = x(L − ξ)(L² − x² − (L − ξ)²) / (6 D L); tekanan merata: w(L/2) = 5 q₀ L⁴ / (384 D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung D dalam satuan kN·m; substitusi bentang L dan posisi garis beban ξ atau integralkan terhadap tekanan merata q₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggunakan pelat baja subbab A (D ≈ 2289,38 kN·m) dengan bentang L = 2 m dan tekanan merata q₀ = 10 kN/m², lendutan tengahnya adalah w(1) = 5 × 10 × 16 / (384 × 2289,38) ≈ 0,000910 m = 0,91 mm. Latihan: hitung lendutan bila beban diganti beban garis P_line = 20 kN/m tepat di tengah bentang ξ = 1 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada strip satu dimensi di jauh dari tepi bebas samping.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan portabilitas langsung formula fungsi Green dari balok ke pelat. Sumber: Haberman (2012); Duffy (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur beban tekanan luas (kN/m²) dengan beban garis (kN/m) tanpa menjaga konsistensi lebar satuan 1 m.</p>

  </details>

  <details>
  <summary><h3>C. Uji Sensitivitas Ketebalan h dan Rasio Poisson ν</h3></summary>

  <p><strong>Catatan:</strong> Melakukan analisis parametrik kuantitatif tentang faktor mana yang paling dominan mengendalikan lendutan pelat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur elastisitas lendutan terhadap perubahan ketebalan h, bentang L, dan rasio Poisson ν.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum skala w ∝ L⁴ / h³; pengaruh kecil ν pada rentang 0,2–0,4; strategi efisiensi material (tebal vs. lebar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika L digandakan, w melonjak 16×; jika h dinaikkan 20%, w turun sebesar 1 − 1/1,2³ ≈ 42,1%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus analitis untuk menghitung turunan logaritmik atau rasio perbandingan langsung tanpa perlu mengulang seluruh integrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan ketebalan pelat baja dari 50 mm menjadi 60 mm menurunkan lendutan dari 0,91 mm menjadi 0,91 / 1,2³ ≈ 0,53 mm (hemat 42%). Sebaliknya, mengganti ν dari 0,3 ke 0,25 hanya menaikkan lendutan sekitar 2,9%. Latihan: hitung berapa ketebalan minimum h agar pelat baja bentang L = 3 m tetap memiliki lendutan ≤ 3 mm di bawah q₀ = 10 kN/m².</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas linier untuk material isotropik homogen; pelat komposit ortotropik berada di luar lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi cara berpikir desain struktur pada Bab 16E. Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Memfokuskan optimasi biaya pada modulus E alih-alih ketebalan h ketika bentang panjang membuat faktor L⁴/h³ jauh lebih dominan.</p>

  </details>

  <details>
  <summary><h3>D. Validasi Silang dengan Deret Sinus Navier 1D</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi hasil fungsi Green tertutup terhadap pendekatan deret eigen sinus satu dimensi (kasus khusus teori pelat Navier).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kesamaan hasil antara integral G_pelat tertutup dan deret Fourier sinus Σ q_n / (D (nπ/L)⁴).</p>

  <h4>Poin bahasan</h4>
  <p>Ekspansi q(x) = Σ q_n sin(nπx/L); kecepatan konvergensi luar biasa cepat karena penyebut n⁴; perbandingan 1 suku vs. eksak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk q₀ merata: w(x) = (4 q₀ L⁴ / (D π⁵)) Σ_{n ganjil} sin(nπx/L) / n⁵.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku n = 1 di titik tengah x = L/2: 4 q₀ L⁴ / (D π⁵); bandingkan terhadap faktor eksak 5/384.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai koefisien suku pertama adalah 4/π⁵ ≈ 0,013071, sedangkan nilai eksak 5/384 ≈ 0,013021; satu suku saja sudah akurat hingga 0,38%! Untuk data subbab B, suku pertama memberi 0,914 mm vs. eksak 0,910 mm. Latihan: tambahkan suku n = 3 dan periksa akurasinya hingga 5 angka desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode Navier 1D ini hanya berlaku untuk tumpuan sederhana di kedua ujung.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara memuaskan teori spektral Bab 9A dengan kajian kasus akhir Bab 18. Sumber: Strauss (2008); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa penyebut naik menjadi n⁵ (n⁴ dari operator ditambah n dari koefisien Fourier tekanan merata) sehingga salah menghitung galat pemotongan.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan Menuju Fungsi Green Dua Dimensi dan PDE</h3></summary>

  <p><strong>Catatan:</strong> Menutup buku dengan pandangan ke depan menuju cabang 08: bagaimana konsep fungsi Green hidup dalam ruang dua dan tiga dimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perbedaan utama fungsi Green 1D (kontinu di ξ) terhadap fungsi Green 2D/3D (singularitas logaritmik dan 1/r).</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan peta jalan menuju Buku 32 (Pengantar PDE); singularitas fundamental ln(r)/(2π) untuk Poisson 2D dan 1/(4πr) untuk Poisson 3D; prasyarat metode pemisahan variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℝ²: −ΔG = δ(x − ξ) ⇒ G = −(1/2π) ln|x − ξ|; pada ℝ³: G = 1/(4π|x − ξ|).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kembali tiga pilar Buku 31 (solusi homogen/fundamental, syarat loncatan/singularitas, dan ekspansi spektral) yang seluruhnya akan muncul kembali dalam bentuk integral permukaan pada PDE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak seperti G 1D yang bernilai terbatas di x = ξ (seperti 0,25), G 2D dan 3D bernilai tak hingga saat |x − ξ| → 0 namun tetap terintegralkan terhadap luas/volume. Latihan: identifikasi tiga prasyarat dari Buku 31 yang paling dibutuhkan saat memasuki Persamaan Panas dan Persamaan Gelombang di Buku 32.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup dan transisi konseptual; tidak menurunkan solusi fundamental 2D atau 3D secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan cabang 07 (Masalah Nilai Batas dan Sturm-Liouville) dan menyerahkan estafet langsung ke cabang 08 (Buku 32). Sumber: Duffy (2001); Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi Green 2D juga bernilai kontinu dan terbatas di titik sumber seperti fungsi Green ODE 1D.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: Wiley.</li>
  <li>Duffy, D. G. (2001). <em>Green's Functions with Applications</em>. Boca Raton, FL: CRC Press.</li>
  <li>Haberman, R. (2012). <em>Applied Partial Differential Equations with Fourier Series and Boundary Value Problems</em> (Edisi ke-5). Boston, MA: Pearson / Prentice Hall.</li>
  <li>Strauss, W. A. (2008). <em>Partial Differential Equations: An Introduction</em> (Edisi ke-2). Hoboken, NJ: Wiley.</li>
</ul>
